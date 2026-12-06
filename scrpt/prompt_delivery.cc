#include <atomic>
#include <cerrno>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <stdexcept>
#include <thread>
#include <vector>
#include <pthread.h>
#include <sched.h>
#include <signal.h>
#include <sys/select.h>
#include <time.h>

static volatile sig_atomic_t received = 0;
static volatile sig_atomic_t entry_seconds = 0;
static volatile sig_atomic_t entry_nanoseconds = 0;

static void on_signal(int)
{
  const int saved_errno = errno;
  timespec value;
  if (clock_gettime(CLOCK_MONOTONIC, &value) == 0 && value.tv_sec <= SIG_ATOMIC_MAX) {
    entry_seconds = static_cast<sig_atomic_t>(value.tv_sec);
    entry_nanoseconds = static_cast<sig_atomic_t>(value.tv_nsec);
    received = 1;
  } else {
    received = -1;
  }
  errno = saved_errno;
}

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

int main(int argc, char **argv)
{
  try {
    if (argc != 5)
      throw std::invalid_argument("usage: prompt_delivery RECEIVER_CPU SENDER_CPU SAMPLES WARMUP");
    const unsigned receiver_cpu = number(argv[1], CPU_SETSIZE - 1);
    const unsigned sender_cpu = number(argv[2], CPU_SETSIZE - 1);
    const unsigned samples = number(argv[3], 10000000);
    const unsigned warmup = number(argv[4], 10000000);
    if (receiver_cpu == sender_cpu || !samples || samples > 10000000 - warmup)
      throw std::invalid_argument("invalid CPUs or sample counts");
    cpu_set_t allowed;
    if (sched_getaffinity(0, sizeof(allowed), &allowed) != 0 ||
        !CPU_ISSET(receiver_cpu, &allowed) || !CPU_ISSET(sender_cpu, &allowed))
      throw std::invalid_argument("CPUs must be in the allowed affinity mask");
    if (!pin(receiver_cpu))
      throw std::runtime_error("receiver affinity failed");

    struct sigaction previous, action = {};
    action.sa_handler = on_signal;
    sigemptyset(&action.sa_mask);
    if (sigaction(SIGUSR1, nullptr, &previous) != 0 ||
        (previous.sa_handler != SIG_DFL && previous.sa_handler != SIG_IGN))
      throw std::runtime_error("SIGUSR1 is already in use");
    sigset_t block, old_mask;
    sigemptyset(&block);
    sigaddset(&block, SIGUSR1);
    if (pthread_sigmask(SIG_BLOCK, &block, &old_mask) != 0 ||
        sigaction(SIGUSR1, &action, nullptr) != 0)
      throw std::runtime_error("signal setup failed");
    sigset_t wait_mask = old_mask;
    sigdelset(&wait_mask, SIGUSR1);

    const unsigned total = warmup + samples;
    std::vector<uint64_t> starts(total), entries(total), timer_costs(total);
    std::atomic<unsigned> ready(0), sent(0);
    std::atomic<bool> stop(false), sender_failed(false);
    std::atomic<int> sender_observed(-1);
    const pthread_t receiver = pthread_self();
    std::thread sender([&] {
      if (!pin(sender_cpu)) {
        sender_failed.store(true);
        return;
      }
      for (unsigned i = 0; i < total && !stop.load(); ++i) {
        while (ready.load(std::memory_order_acquire) < i + 1 && !stop.load())
          std::this_thread::yield();
        if (stop.load()) break;
        const uint64_t timer_start = now_ns();
        starts[i] = now_ns();
        timer_costs[i] = starts[i] - timer_start;
        if (!timer_start || !starts[i] || pthread_kill(receiver, SIGUSR1) != 0) {
          sender_failed.store(true);
          break;
        }
        sent.store(i + 1, std::memory_order_release);
      }
      sender_observed.store(sched_getcpu());
    });

    bool valid = true;
    for (unsigned i = 0; i < total; ++i) {
      received = 0;
      ready.store(i + 1, std::memory_order_release);
      while (!received && !sender_failed.load()) {
        timespec timeout = {2, 0};
        const int result = pselect(0, nullptr, nullptr, nullptr, &timeout, &wait_mask);
        if (result == 0 || (result < 0 && errno != EINTR)) {
          valid = false;
          break;
        }
      }
      if (!valid || received != 1 || sender_failed.load()) {
        valid = false;
        break;
      }
      entries[i] = uint64_t(entry_seconds) * 1000000000ULL + entry_nanoseconds;
      while (sent.load(std::memory_order_acquire) < i + 1 && !sender_failed.load())
        std::this_thread::yield();
      if (sender_failed.load() || entries[i] < starts[i]) {
        valid = false;
        break;
      }
    }
    stop.store(true);
    sender.join();
    timespec no_wait = {0, 0};
    for (;;) {
      if (sigtimedwait(&block, nullptr, &no_wait) >= 0) {
        valid = false;
      } else if (errno == EAGAIN) {
        break;
      } else if (errno != EINTR) {
        valid = false;
        break;
      }
    }
    const int action_result = sigaction(SIGUSR1, &previous, nullptr);
    const int mask_result = pthread_sigmask(SIG_SETMASK, &old_mask, nullptr);
    if (action_result != 0 || mask_result != 0)
      valid = false;
    if (!valid || sender_failed.load() || sender_observed.load() != int(sender_cpu) ||
        sched_getcpu() != int(receiver_cpu))
      throw std::runtime_error("signal delivery failed or timed out");

    std::cerr << "mode=prompt-delivery receiver_cpu=" << receiver_cpu
              << " sender_cpu=" << sender_cpu << " warmup=" << warmup
              << " receiver_observed=" << sched_getcpu()
              << " sender_observed=" << sender_observed.load()
              << " samples=" << samples << " sent=" << total << " received=" << total
              << " clock=CLOCK_MONOTONIC unit=ns\n";
    std::cout << "sample\tsend_ns\thandler_ns\telapsed_ns\ttimer_pair_ns\n";
    for (unsigned i = warmup; i < total; ++i)
      std::cout << i - warmup << '\t' << starts[i] << '\t' << entries[i] << '\t'
                << entries[i] - starts[i] << '\t' << timer_costs[i] << '\n';
    return std::cout ? 0 : 1;
  } catch (const std::exception &error) {
    std::cerr << error.what() << '\n';
    return 1;
  }
}
