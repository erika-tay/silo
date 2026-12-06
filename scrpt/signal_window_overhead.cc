#include "../benchmarks/signal_backend.h"
#include <atomic>
#include <cerrno>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
#include <sched.h>
#include <time.h>

static uint64_t now_ns()
{
  timespec value;
  if (clock_gettime(CLOCK_MONOTONIC, &value) != 0)
    return 0;
  return uint64_t(value.tv_sec) * 1000000000ULL + value.tv_nsec;
}

static unsigned number(const char *value, unsigned maximum)
{
  char *end = nullptr;
  errno = 0;
  const unsigned long result = std::strtoul(value, &end, 10);
  if (*value < '0' || *value > '9' || *end || errno || result > maximum)
    throw std::invalid_argument("invalid numeric argument");
  return static_cast<unsigned>(result);
}

static bool pin(unsigned cpu)
{
  cpu_set_t mask;
  CPU_ZERO(&mask);
  CPU_SET(cpu, &mask);
  return sched_setaffinity(0, sizeof(mask), &mask) == 0 && sched_getcpu() == int(cpu);
}

struct Measurement {
  SignalBackend signal;
  const unsigned total;
  std::vector<uint64_t> starts, captures, window_returns, timer_costs;
  std::vector<uint64_t> windows;
  std::atomic<unsigned> ready{0}, sent{0};
  std::atomic<bool> stop{false}, sender_failed{false};
  std::atomic<int> sender_observed{-1};
  uint64_t services = 0;

  explicit Measurement(unsigned count)
    : total(count), starts(count), captures(count), window_returns(count), timer_costs(count), windows(count) {}

  static void run(WorkerContext &context, void *argument)
  {
    Measurement &measurement = *static_cast<Measurement *>(argument);
    for (unsigned i = 0; i < measurement.total; ++i) {
      const unsigned before = measurement.signal.captures();
      const uint64_t deadline = now_ns() + 2000000000ULL;
      measurement.ready.store(i + 1, std::memory_order_release);
      while (measurement.signal.captures() == before && !measurement.sender_failed.load()) {
        ++measurement.windows[i];
        measurement.signal.window(context, true);
        const uint64_t current = now_ns();
        if (!current || current >= deadline)
          throw std::runtime_error("signal window timed out");
      }
      while (measurement.sent.load(std::memory_order_acquire) < i + 1 &&
             !measurement.sender_failed.load())
        std::this_thread::yield();
      measurement.window_returns[i] = now_ns();
      measurement.captures[i] = measurement.signal.capture_timestamp_ns();
      if (measurement.sender_failed.load() || !measurement.signal.continuation_ok() ||
          !measurement.captures[i] || measurement.captures[i] < measurement.starts[i] ||
          measurement.window_returns[i] < measurement.captures[i])
        throw std::runtime_error("signal timing or continuation failed");
    }
  }
};

int main(int argc, char **argv)
{
  try {
    if (argc != 6)
      throw std::invalid_argument("usage: signal_window_overhead safe-window|round-trip RECEIVER_CPU SENDER_CPU SAMPLES WARMUP");
    const std::string mode = argv[1];
    if (mode != "safe-window" && mode != "round-trip")
      throw std::invalid_argument("invalid mode");
    const unsigned receiver_cpu = number(argv[2], CPU_SETSIZE - 1);
    const unsigned sender_cpu = number(argv[3], CPU_SETSIZE - 1);
    const unsigned samples = number(argv[4], 10000000);
    const unsigned warmup = number(argv[5], 10000000);
    if (receiver_cpu == sender_cpu || !samples || samples > 10000000 - warmup)
      throw std::invalid_argument("invalid CPUs or sample counts");
    cpu_set_t allowed;
    if (sched_getaffinity(0, sizeof(allowed), &allowed) != 0 ||
        !CPU_ISSET(receiver_cpu, &allowed) || !CPU_ISSET(sender_cpu, &allowed))
      throw std::invalid_argument("CPUs must be in the allowed affinity mask");
    if (!pin(receiver_cpu))
      throw std::runtime_error("receiver affinity failed");

    const unsigned total = samples + warmup;
    Measurement measurement(total);
    WorkerContext context(Measurement::run, &measurement);
    std::thread sender([&] {
      if (!pin(sender_cpu)) {
        measurement.sender_failed.store(true);
        return;
      }
      try {
        for (unsigned i = 0; i < total && !measurement.stop.load(); ++i) {
          while (measurement.ready.load(std::memory_order_acquire) < i + 1 &&
                 !measurement.stop.load())
            std::this_thread::yield();
          if (measurement.stop.load()) break;
          const uint64_t timer_start = now_ns();
          measurement.starts[i] = now_ns();
          if (!timer_start || !measurement.starts[i])
            throw std::runtime_error("sender clock failed");
          measurement.timer_costs[i] = measurement.starts[i] - timer_start;
          measurement.signal.send();
          measurement.sent.store(i + 1, std::memory_order_release);
        }
      } catch (...) {
        measurement.sender_failed.store(true);
      }
      measurement.sender_observed.store(sched_getcpu());
    });
    bool valid = true;
    try {
      while (context.resume())
        ++measurement.services;
    } catch (...) {
      valid = false;
    }
    measurement.stop.store(true);
    sender.join();
    if (!valid || measurement.sender_failed.load() ||
        measurement.sender_observed.load() != int(sender_cpu) || sched_getcpu() != int(receiver_cpu) ||
        measurement.services != total || measurement.signal.captures() != total ||
        measurement.signal.sends() != total)
      throw std::runtime_error("signal accounting, affinity or continuation failed");

    std::cerr << "mode=" << mode << " receiver_cpu=" << receiver_cpu
              << " sender_cpu=" << sender_cpu << " receiver_observed=" << sched_getcpu()
              << " sender_observed=" << measurement.sender_observed.load()
              << " warmup=" << warmup << " samples=" << samples
              << " sent=" << measurement.signal.sends() << " captured=" << measurement.signal.captures()
              << " resumed=" << measurement.services << " handlers=" << measurement.signal.handlers()
              << " deferred=" << measurement.signal.deferred() << " rearms=" << measurement.signal.rearms()
              << " clock=CLOCK_MONOTONIC unit=ns"
              << " capture_timestamp=instrumented_handler"
              << " round_trip_endpoint=window_return_after_resume window_rounds=256\n";
    std::cout << "sample\tsend_ns\tcapture_ns\twindow_return_ns\telapsed_ns\ttimer_pair_ns\twindows\n";
    for (unsigned i = warmup; i < total; ++i) {
      const uint64_t endpoint = mode == "safe-window" ? measurement.captures[i] : measurement.window_returns[i];
      std::cout << i - warmup << '\t' << measurement.starts[i] << '\t'
                << measurement.captures[i] << '\t' << measurement.window_returns[i] << '\t'
                << endpoint - measurement.starts[i] << '\t' << measurement.timer_costs[i]
                << '\t' << measurement.windows[i] << '\n';
    }
    return std::cout ? 0 : 1;
  } catch (const std::exception &error) {
    std::cerr << error.what() << '\n';
    return 1;
  }
}
