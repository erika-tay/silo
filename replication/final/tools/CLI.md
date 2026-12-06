# Queued benchmark placement

`--queued-worker-cpus` takes a comma-separated list in worker order.
`--queued-producer-cpu` takes one separate CPU ID for the coordinator that
generates and sends requests. Supply both with `--queued`. CPUs must be
distinct and inside the inherited Linux affinity mask. Explicit placement
cannot be combined with `--pin-cpus`. Each thread reports requested and
effective affinity, TID, and observed CPU at startup and shutdown on stderr.

Queued runner variants may specify `worker_cpus` and `producer_cpu`.
An optional `cpus` mask must contain all those CPUs. `numa_node` requests
`numactl --membind` before the benchmark starts and requires `numactl`.
The runner verifies the requested thread placement against startup and
shutdown records and stores verified CPU IDs and thread IDs in the manifest.
Missing or inconsistent records fail the run. A requested NUMA node is not
evidence that pages were allocated there.

For the standalone signal fixture, set `SILO_SIGNAL_TEST_CPUS=RECEIVER,SENDER`
to pin its two threads to distinct allowed CPUs. The validation script passes
this setting through and records it in the environment log. Choose separate
physical cores from the host's topology when available.
