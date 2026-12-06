#include "../benchmarks/signal_backend.h"
#include <cerrno>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include <sched.h>
#include <time.h>

static uint64_t now_ns()
{
  timespec value;
  if (clock_gettime(CLOCK_MONOTONIC, &value) != 0)
    throw std::runtime_error("clock_gettime failed");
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

struct Controls {
  const std::string mode;
  const unsigned warmup;
  const unsigned samples;
  SignalBackend signal;
  std::vector<uint64_t> elapsed;
  std::vector<uint64_t> timer_cost;
  uint64_t service_count = 0;

  Controls(const std::string &mode, unsigned warmup, unsigned samples)
    : mode(mode), warmup(warmup), samples(samples), elapsed(samples), timer_cost(samples) {}

  static void run(WorkerContext &context, void *argument)
  {
    Controls &control = *static_cast<Controls *>(argument);
    for (unsigned i = 0; i < control.warmup + control.samples; ++i) {
      const uint64_t start = now_ns();
      if (control.mode == "window")
        control.signal.window(context, false);
      else
        context.yield();
      const uint64_t end = now_ns();
      if (i >= control.warmup) {
        const uint64_t timer_start = now_ns();
        const uint64_t timer_end = now_ns();
        control.elapsed[i - control.warmup] = end - start;
        control.timer_cost[i - control.warmup] = timer_end - timer_start;
      }
    }
  }
};

int main(int argc, char **argv)
{
  try {
    if (argc != 5)
      throw std::invalid_argument("usage: overhead_controls window|voluntary CPU SAMPLES WARMUP");
    const std::string mode = argv[1];
    if (mode != "window" && mode != "voluntary")
      throw std::invalid_argument("mode must be window or voluntary");
    const unsigned cpu = number(argv[2], CPU_SETSIZE - 1);
    const unsigned samples = number(argv[3], 10000000);
    const unsigned warmup = number(argv[4], 10000000);
    if (!samples || samples > 10000000 - warmup)
      throw std::invalid_argument("invalid sample and warmup counts");
    cpu_set_t allowed, selected;
    if (sched_getaffinity(0, sizeof(allowed), &allowed) != 0 || !CPU_ISSET(cpu, &allowed))
      throw std::invalid_argument("CPU is outside the allowed affinity mask");
    CPU_ZERO(&selected);
    CPU_SET(cpu, &selected);
    if (sched_setaffinity(0, sizeof(selected), &selected) != 0)
      throw std::runtime_error("failed to set CPU affinity");

    Controls control(mode, warmup, samples);
    WorkerContext context(Controls::run, &control);
    while (context.resume())
      ++control.service_count;
    if (!control.signal.continuation_ok() || control.signal.captures() != 0 ||
        control.service_count != (mode == "voluntary" ? warmup + samples : 0))
      throw std::runtime_error("control accounting or continuation failed");
    std::cerr << "mode=" << mode << " cpu=" << cpu << " observed_cpu=" << sched_getcpu()
              << " warmup=" << warmup << " samples=" << samples
              << " service_count=" << control.service_count
              << " captures=" << control.signal.captures()
              << " clock=CLOCK_MONOTONIC unit=ns window_rounds=256\n";
    std::cout << "sample\telapsed_ns\ttimer_pair_ns\n";
    for (unsigned i = 0; i < samples; ++i)
      std::cout << i << '\t' << control.elapsed[i] << '\t' << control.timer_cost[i] << '\n';
    return std::cout ? 0 : 1;
  } catch (const std::exception &error) {
    std::cerr << error.what() << '\n';
    return 1;
  }
}
