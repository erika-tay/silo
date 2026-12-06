# Final-project replication plan: tasks an AI can execute

Project: reproduce the scheduling question from PreemptDB in Silo using the existing Linux-signal backend, on native x86 Linux. The professor approved this substitution because a usable UINTR machine was unavailable. Final performance evidence must come from bare-metal x86 Linux. UINTR's hardware overhead advantage is outside the measured scope.

## How to use this plan

In this project conversation, say **“Complete step 1”**, then **“Complete step 2”**, and so on. For an AI starting without this conversation, use:

> Read `replication/NATIVE_SIGNAL_REPLICATION_PLAN.md` and work on Step N. Implement the requested changes and run the tests, benchmarks, and reruns, including long runs. Review the results, fix failures, and update the step record against its completion criteria. Preserve unrelated local changes.

Replace N with a step number. Numbers below are permanent within version 2. A request to complete one step does not request execution of every later step. Prerequisite repairs needed to finish that step are in scope; record them.

This is an execution specification, not a claim that the proposed helper tools already exist. Steps 1–15 create the local workflow and missing implementation. Steps 16–26 acquire/validate the native environment and collect measurements. Steps 27–35 turn that evidence into the final submission and retained project.

## Implementation and testing

The AI implements the work and runs the tests, benchmarks, validation,
replays, and reruns, including long-running commands. It monitors execution,
records the results, diagnoses failures, and fixes them. If a required host,
credential, external action, or other prerequisite is unavailable, record
the exact blocker and continue independent work.

| Steps | Implementation work | What the AI runs or reviews |
| --- | --- | --- |
| 1–3 | Inventory the checkout, record the agreed scope, and scaffold the report. | Review the inventory, requirements, and scope against available checkout and course materials. |
| 4–9 | Prepare the build, thread placement, signal counters, overhead probes, and run-acceptance checks. | Exercise the debug, optimized, and sanitizer cases. Check observed CPU placement and signal counters. Confirm the acceptance tool rejects the deliberately invalid fixtures specified in Step 9. |
| 10–15 | Connect configuration generation, resumable execution, analysis, plotting, and packaging. | Run the small three-policy batch, interrupt and resume the runner, and replay the package. Check that each expected run is counted once and that regenerated tables agree with their inputs. |
| 16–20 | Prepare host inventory, source staging, build identification, and native validation commands. | On bare-metal x86 Linux, record topology and the candidate binary hash, then run the Step 20 matrix. Resolve required failures before collecting performance data. |
| 21–26 | Prepare matched pilot configurations, freeze the study design after the pilot, and generate collection commands. | Run pilots, then the first frozen Wait/Cooperative/Linux-signal triplet. Check matching inputs and run health before collecting the remaining triplets, boundary comparison, and overhead samples. |
| 27–35 | Analyze accepted evidence, produce figures and course deliverables, and prepare replay and retention instructions. | Review exclusions and claims against raw runs, execute the independent package replay, and follow the submission conditions in Step 34. |

For each run, record the working directory, prerequisites, commands, exit
statuses, output or log paths, host and source revision in
`replication/final/steps/NN.md`. Also record binary and config identifiers
for benchmark runs. Preserve failure evidence and apply the numbered step's
completion criteria to the observed results.

For every future manual command handoff, place a runnable script in the
repository-root `scrpt/` directory. The script captures
standard output and standard error in `res.txt`. Include each command's exit
status in that file and preserve failures through the script's exit status.
State the working directory and whether a subsequent run overwrites or appends
to the file. The user can return `res.txt` for review.

## Execution contract for every step

The AI executing any step must:

1. Read this contract, the named step, applicable repository instructions, `replication/final/STATE.json`, and its prerequisite records. If state is absent, bootstrap the records described in Step 1 before continuing. Inspect actual source rather than assuming old status documents describe the current implementation.
2. Read the inputs named by the step; locate definitions with `rg`/`rg --files`. Resolve routine engineering choices autonomously and document them. Reuse completed work after checking its hashes and relevance; do not duplicate valid measurements.
3. Do the implementation or analysis requested. A design note alone does not finish an implementation task. Do not claim execution on a machine that was not accessible. Local/VM tests can validate development behavior but never satisfy a native measurement task.
4. Run the checks appropriate to the change, including long tests and benchmarks. Record observed results, preserve failed attempts, and fix relevant failures.
5. Update `replication/final/steps/NN.md` and `replication/final/STATE.json` atomically. Record inputs, changed files, actual commands, results, artifact locations/hashes, limitations, status, and the next executable step. Distinguish code implemented, locally tested, and natively validated.
6. Mark a step `complete` only when its completion criteria are met. Use `in_progress` while execution or review remains. Use `blocked` for a missing prerequisite such as native-host access, and record what would unblock it. Continue independent authorized preparation where useful.
7. End with a concise report of what changed, checks actually run, completion/blocker, and the next step. Link the important created files.

Status values: `pending`, `in_progress`, `blocked`, `complete`, `not_applicable`. A conditional requirement is `not_applicable` only with evidence that it does not apply. Initial steps may record unknown administrative requirements; those unknowns block final compliance/submission, not independent coding.

### Files and state conventions

All paths below are relative to the repository root. Preserve historical `replication/midpoint/` and `replication/results/` evidence. New source/tools belong in the repository; large measurements may live in a durable external directory recorded by state. Do not leave the only copy in `/tmp` or on the lab host. Keep credentials and private keys out of artifacts.

| Location | Purpose |
| --- | --- |
| `replication/final/STATE.json` | Versioned step statuses, dependency results, host/evidence paths, source/build/config references, blockers and artifact index |
| `replication/final/steps/01.md` through `35.md` | Per-step execution records; create records as steps run |
| `replication/final/requirements.md` | Actual rubric, deadlines/time zone, submission destination, authors, required deliverables; unknowns explicitly marked |
| `replication/final/scope.md` | Questions, supported claims, implementation restrictions and paper differences |
| `replication/final/host.json` | Verified host/topology/CPU/NUMA selection and environment evidence |
| `replication/final/study.json` | Frozen study design, seeds, policy orders, load, statistical rules and source/binary/config hashes |
| `replication/final/configs/` | Generated executable pilot/main/control configurations |
| `replication/final/project_final.tex`, `ref.bib` | Editable final report and verified references |
| `scrpt/` | New runnable workflow, verification, analysis, plotting and packaging scripts |
| `replication/final/generated/` | Reproducible tables/figures and metric-to-evidence index |
| `output/final/` | Compiled report, any required presentation/demo, submission package and checksum manifest |

These paths are **proposed outputs** until their creating steps run. Initialize schema versions and use paths resolved from the repository root, not the shell's current directory. Resolve remote paths explicitly. Save durable state so a new chat/session does not depend on shell variables from an earlier task.

For readability, step bodies use these path shorthands: `tools/` means the repository-root `scrpt/` directory; `steps/`, `configs/`, and `generated/` mean the corresponding directories inside `replication/final/`; `docs/`, `experiments/`, `tests/`, `midpoint/`, and `pace-baseline/` mean the corresponding directories inside `replication/`. Unqualified final-project filenames such as `scope.md`, `build.json`, `preregistration.md`, and `completion.md` belong inside `replication/final/`, unless a different location is explicitly given. `benchmarks/`, `Makefile`, and `config.mk` refer to the repository root. Expand these shorthands before opening or writing files.

### Scientific rules that apply throughout

- Compare Wait, Cooperative, and `linux-signal` within one Silo build. Current signal capture is confined to audited assembly windows at completed Q2 reads; a voluntary fallback also exists. Call this **signal-assisted scheduling at safe windows** and count capture/fallback paths separately.
- Use actual signals, not the software `notification_checkpoint` test policy, for signal measurements. Do not generalize to arbitrary Silo/libc interruption or unvalidated AVX/AVX-512/AMX/CET state.
- Keep workload semantics, datasets, queue limits, offered arrivals, seeds, binary, logging and placement matched within comparisons. Preserve original request timestamps and inputs across retries.
- Show latency with throughput, Q2 progress, rejection and outstanding-work counts. Faster committed requests with more rejections do not by themselves establish better service.
- Measure signal delivery and scheduling cost directly. Do not infer hypothetical UINTR results by subtracting signal overhead from transaction latency, or use another machine's published measurements as a matched comparison.
- Negative or partial results are valid findings. Do not tune after seeing final results to force the paper's trend.

## Step index

| Step | Task | Prerequisites | Execution location |
| --- | --- | --- | --- |
| 1 | Initialize project state and audit the checkout | None | Local |
| 2 | Establish research scope and implementation audit | 1 | Local |
| 3 | Capture course requirements and create report scaffold | 1–2 | Local |
| 4 | Implement reproducible native build/validation commands | 2 | Local development |
| 5 | Implement individual worker/sender CPU placement | 2, 4 | Local development; Linux checks |
| 6 | Integrate placement and NUMA policy into the runner | 5 | Local development; Linux checks |
| 7 | Complete signal/fallback and run-health instrumentation | 2, 5 | Local development; Linux checks |
| 8 | Implement signal overhead microbenchmarks | 4–7 | Local development; Linux checks |
| 9 | Implement general final-run acceptance checks | 6–8 | Local |
| 10 | Implement deterministic study/config generation | 6, 9 | Local |
| 11 | Implement resumable study orchestration | 9–10 | Local; Linux lifecycle checks |
| 12 | Implement study aggregation and statistical summaries | 7–11 | Local |
| 13 | Implement final plots and evidence-linked tables | 12 | Local |
| 14 | Implement packaging and independent replay | 3, 10–13 | Local |
| 15 | Complete integrated development readiness checks | 4–14 | Local/VM functional only |
| 16 | Obtain and verify native-host access | 1–3; can run early | Accessible host or user handoff |
| 17 | Inventory native topology and select placement | 6, 16 | Native host |
| 18 | Stage exact source and native dependencies | 4, 16–17 | Native host |
| 19 | Build the native candidate reproducibly | 18 | Native host |
| 20 | Complete native correctness and lifecycle validation | 15, 19 | Native host |
| 21 | Run matched native pilots and diagnose bottlenecks | 9–11, 20 | Native host |
| 22 | Freeze final workload, build and analysis rules | 3, 21 | Local + native |
| 23 | Collect and validate the first main triplet | 22 | Native host |
| 24 | Collect the remaining main triplets | 23 | Native host |
| 25 | Collect the matched-boundary comparison | 24 | Native host |
| 26 | Collect native signal overhead distributions | 8, 20, 22 | Native host |
| 27 | Accept/reject runs and produce final numerical analysis | 24–26 | Local/native evidence replay |
| 28 | Generate final figures, tables and claim index | 13, 27 | Local |
| 29 | Write the complete evidence-based final report | 3, 28 | Local |
| 30 | Complete any required presentation, demo and other rubric items | 3, 28–29 | Local; native demo if required |
| 31 | Audit and visually inspect final deliverables | 29–30 | Local |
| 32 | Build the final package and replay from a fresh extraction | 14, 31 | Local; native rebuild if required |
| 33 | Prepare the exact submission and compliance handoff | 3, 32 | Local |
| 34 | Submit to the specified course destination and verify receipt | 33 + submission authorization/access | Course interface or user handoff |
| 35 | Retain the final evidence and close the project | 34 | Local + durable team storage |

## Step 1 — Initialize project state and audit the checkout

**Goal:** make later short prompts resumable without relying on conversation memory.

**Read:** this file, applicable `AGENTS.md` instructions, `replication/README.md`, `replication/IMPLEMENTATION_STATUS.md`, `replication/LOCAL_REPLICATION_PLAN.md`, and `git status --short`.

**Do:**

1. Record the repository path, branch/HEAD, submodule status, existing changes, available tools, and current execution environment in `steps/01.md`. Preserve existing uncommitted work; do not reset, stash, commit, or overwrite it merely to tidy the checkout.
2. Create `replication/final/`, `steps/`, `configs/`, `tools/`, and `generated/` as needed. Create `STATE.json` with `schema_version`, `plan_version: 2`, all 35 step IDs/statuses/dependencies, `artifacts`, `environment`, `blockers`, and `updated_at` fields. Only completed work gets `complete` status.
3. Record which requirements/evidence exist versus remain unknown. Identify a durable evidence location if one is already available; otherwise record it as unresolved rather than assuming temporary storage is retained.
4. Add a short workflow entry to `replication/README.md` explaining this plan, state location, and the “Complete step N” prompt.

**Verify:** JSON parses; all 35 IDs are unique; every dependency points to a valid ID; all existing changes remain preserved. **Complete when:** state and the audit record exist, and the next AI can determine what to execute from files alone.

## Step 2 — Establish research scope and audit current code

**Read:** `docs/linux-signal-backend.md`, `docs/experiment-contract.md`, `docs/source-map.md`, `docs/provenance.md`, `benchmarks/{request_driver,signal_backend,worker_context}.{h,cc}`, `benchmarks/bench.cc`, `benchmarks/tpcc_q2.h`, and the pinned paper/reference evidence.

**Do:**

1. Trace the producer, worker, queue publication, protected read checkpoint, actual signal capture/return, voluntary fallback, high-service loop, Q2 resume, and teardown paths. Save an implementation map with file/symbol references and actual gaps.
2. Write `scope.md` containing the four questions: high-priority tail latency, throughput/Q2 progress, signal-path cost, and checkpoint-frequency versus signal contribution. Include a claim/evidence/limitation matrix.
3. Record the professor's approved native signal pivot, offered 12-core/socket host, Silo versus ERMIA difference, corrected Q2, bounded rejection/fixed routing, and unsupported-state restrictions. Inspect a source before making precise paper claims; retain citations and any uncertain source-revision correspondence.
4. Define the minimum deliverables: implementation/correctness evidence; native three-policy results; native overhead; matched-boundary control; reproducible source/data/analysis/report package; actual course-required extras.

**Verify:** each proposed claim has a feasible measurement and no statement treats existing VM results as native performance. **Complete when:** scope and the source audit are concrete enough to guide Steps 4–14.

## Step 3 — Capture requirements and create the final-report scaffold

**Read:** accessible current assignment/proposal/template files, `replication/midpoint/{project_milestone.tex,ref.bib,README.md}`, and `scope.md`. The milestone is a formatting/reference input, not proof of final requirements.

**Do:**

1. Search available project files and authorized connected course context for the final rubric, deadline/time zone, page/file-size limits, template, author/group metadata, submitter, destination/assignment, AI-use disclosure, and any presentation/demo/code/data requirements. Do not invent these. Ask for only missing details; record unresolved fields and continue independent work.
2. Create `requirements.md` with each actual requirement, source, proposed artifact, responsible role, and verification condition. Distinguish confirmed course requirements from this plan's experimental recommendations.
3. Create `project_final.tex` and `ref.bib`, preserving verified metadata/style requirements. Add sections for scope, implementation, native methods, correctness, latency/throughput, overhead/control, limitations, contributions and any rubric-mandated sections.
4. Use explicit result placeholders and a buildable draft; include no invented numbers or contribution claims. Add a report build recipe and record missing LaTeX dependencies.

**Verify:** scaffold compiles where dependencies are available; otherwise save the exact dependency failure. Missing administrative inputs remain tracked and must be resolved before Steps 31–34. **Complete when:** the requirements search and report scaffold are implemented, with unknowns clearly tracked rather than assumed satisfied.

## Step 4 — Implement reproducible native build and validation commands

**Read:** `Makefile`, `config.mk` if present, `replication/tests/validate_signal_backend.sh`, `replication/tests/verify_signal_records.py`, archived `build-compatibility.diff`, and `pace-baseline/stock-silo.sbatch`.

**Do:**

1. Implement `scrpt/build_native.sh` and `scrpt/validate_native.sh` with help/usage, explicit source/output paths, Linux/x86-64 checks, logged commands/exit status, timeouts, source/binary hashes and effective environment/build metadata. Validation must run in an isolated build copy.
2. Initialize/check pinned Masstree and build bundled LZ4 serially before engine targets. Build `dbtest`, `tpcc_mixed_test`, `silo_context_test`, and the upstream suite as appropriate, using `MYSQL=0 USE_MALLOC_MODE=0 WORKER_CONTEXTS=1` and an explicit build mode.
3. Inspect compatibility changes before applying them; avoid double application. Preserve flags and patches. Parameterize actual environment labels so native evidence never says “emulated Linux.” Keep all historical evidence/scripts intact.
4. Preserve the existing debug/optimized/UBSan state tests, 20 optimized repeats, checkpoint regressions, driver tests, batching/starvation/cleanup probes, and tool tests. Check fixed fixture assumptions before reusing the old record verifier.
5. Add a supported way to choose and record optimization, debug/invariant settings and allocation-aware upstream test adaptation. Prevent stale object reuse when changing compile-time settings.

**Verify:** shell syntax, failure/cleanup paths, and build/validation on accessible x86 Linux; label emulated execution as functional only. If no Linux is available, finish scripts/static checks and record native execution pending; Step 20 remains mandatory. **Complete when:** there is a documented repeatable build/validation entry point, without claiming the later native pass.

## Step 5 — Implement individual CPU placement inside the benchmark

**Read:** `benchmarks/{bench.cc,bench.h,dbtest.cc,request_driver.h,request_driver.cc}`, thread/RCU initialization and existing CPU-pinning behavior.

**Do:**

1. Add queued-mode options for an explicit ordered worker CPU list and a distinct producer/sender CPU. Choose consistent names, document them in `tools/CLI.md`, and use them in every later tool.
2. Trace the actual sender: queued production currently occurs on the coordinator calling `produce()`. Pin the real producer/sender rather than creating an unused “sender” thread or confusing logical Silo worker IDs with Linux CPU IDs.
3. Validate CPU counts, inherited allowed mask, duplicate IDs, producer/worker overlap and affinity failures. Pin before each thread's measured activity, respecting Silo's thread registration and barriers. Apply identical placement to all compared policies.
4. Log requested and effective per-thread affinity, TID/worker identity, and start/end CPU observations outside signal handlers. Leave stock/default behavior unchanged unless explicitly selected.
5. Add meaningful Linux tests for valid nonconsecutive IDs, invalid masks/overlap, startup failure, and consistent policies. Use mock topology for validation logic and actual allowed CPUs where available.

**Verify:** a Linux smoke shows each worker and producer on its assigned CPU and fails clearly on impossible placement. **Complete when:** placement code/options/tests are implemented and evidence separates local testing from native qualification.

## Step 6 — Integrate placement and NUMA policy into the runner

**Read:** `experiments/run.py`, its tests, `tools/CLI.md`, and Step 5's implementation.

**Do:**

1. Extend config validation and argument construction to carry explicit worker/producer placement and NUMA memory policy. Preserve compatibility with archived configs. Reject unsupported/contradictory fields; do not write metadata for a policy the process did not apply.
2. Use a supported external `numactl` invocation or an equivalent explicit mechanism to bind allocation consistently before dataset load. Record the wrapper and full command. Handle unavailable tools/permissions as errors for final runs.
3. Save requested topology, actual thread-placement output, actual memory-placement evidence, binary/source/config hashes, effective flags, host ID, and all input files in manifests. Unknown observations stay unknown and fail the final acceptance gate.
4. Ensure aggregate `taskset` affinity is never represented as proof of individual thread placement. Record the inherited allowed CPU mask and keep loaders inside the intended socket policy.

**Verify:** meaningful tests cover config parsing, argv/manifest consistency, allowed-mask checks, malformed input, and missing binding tools; actual Linux smoke verifies effective settings. **Complete when:** the runner can express and prove one-socket placement for all policies.

## Step 7 — Complete signal-path and run-health instrumentation

**Read:** `NotificationStats`, `SignalBackend`, `Driver::on_record_read`, terminal TSV/phase-summary writers, and analyzer parser contracts.

**Do:**

1. Audit sends, handler entries, captures, deferrals, rearms, queue-hint fallbacks, explicit voluntary handoffs, total switches and resumes. A `queue_fallbacks` hint counter is not automatically a voluntary-switch count. Implement directly attributable counters where current fields are insufficient.
2. Preserve separate modeled notification events and real signal events. Standard signals can coalesce; do not demand one handler per send or equate a signal with a transaction.
3. Expose phase/worker counters and supported trace evidence of intervening short commits plus same-attempt Q2 continuation. Use controlled fixtures for detailed overlap proof if production tracing would distort performance; record what production counters establish.
4. Preserve request IDs/inputs across retries, all terminal outcomes, cutoffs, generation lateness, timestamps and Q2 checksum rules. Do not require Q2 checksums to match between differing concurrent schedules; use deterministic fixture oracles appropriately.
5. Keep handler instrumentation signal-safe and allocation/logging-free. Prevent counter saturation/overflow from silently corrupting results. Keep detailed microbenchmark instrumentation separate or explicitly switchable and consistent across main policies.

**Verify:** controlled async-capture, no-capture fallback, deferred/protected, coalescing, empty-notification and cleanup cases produce the expected distinct counters; existing parsers/regressions remain valid. **Complete when:** later analysis can identify actual signal activity and cannot mislabel voluntary work.

## Step 8 — Implement native signal-overhead microbenchmarks

**Read:** `signal_backend.{h,cc}`, `worker_context.{h,cc}`, `tests/signal_backend_test.cc`, and the state/safe-window contract.

**Do:** implement a build target plus `tools/run_overhead.py` with at least these modes:

| Mode | Work and timing endpoints |
| --- | --- |
| Prompt receiver delivery | Sender timestamp immediately before send; promptly unblocked receiver records handler-entry timestamp |
| Production safe-window delivery | Publication/send through the next eligible window and actual capture, preserving production masking/rearm behavior |
| Full signal round trip | Before send through capture, fixed minimal high-service work, and low-context resumption |
| Voluntary switch control | Matched low/high/low contexts and fixed high-service work, without a signal |
| Window control | Matched arithmetic/masking/syscalls without an actual capture; report work per window |

1. Use a documented timer safe at the measurement endpoints, a validated cross-thread time base, preallocated buffers and no handler-side output. Quantify timestamp overhead; do not subtract unrelated percentile values to claim isolated signal cost.
2. Use one acknowledged notification at a time for delivery measurements, bounded timeouts, warm-up, and deterministic resumed-computation checks. Define equivalent work per control and separate standalone signal delivery from the full backend path.
3. Accept actual sender/receiver CPU IDs, sample count, repetition seed/order, output path and build/environment metadata. Save raw samples, sent/received/captured/resumed counts, timer method, failures and full invocation.
4. Start with 10,000 measured events per mode/repetition and five independent repetitions. Retain elapsed-time ns and optional validated cycle measurements separately; never mix units.

**Verify:** sample/accounting correctness, timestamp ordering, timeout/cleanup, invalid CPU handling, and resumption oracles on Linux; local timings remain functional checks. **Complete when:** the native-ready microbenchmark is implemented and documented, with measured overhead deferred to Step 26.

## Step 9 — Implement a general final-run acceptance gate

**Read:** `experiments/{analyze.py,report.py}`, `tests/check_cooperative_batch.py`, `tests/verify_signal_records.py`, and Steps 5–8 outputs.

**Do:** create `scrpt/verify_study.py` with a documented CLI and machine-readable findings. Check:

- successful exit; expected run/config/binary/host identity; actual native provenance; effective thread/NUMA placement;
- unique logical records, legal timestamps/outcomes, attempts/aborts, exact terminal accounting, warm-up/measurement/drain separation and outstanding cutoff work;
- matched high inputs and relative deadlines across a triplet, reproducible low-input prefixes, and no accidental configuration differences;
- Wait/Cooperative/signal behavioral evidence, actual signal captures, fallback accounting and controlled-fixture continuation checks;
- tail sample counts, generation lateness, rejected/cancelled requests, and missing/incomplete evidence.

Separate hard invalidity from warnings such as low sample count or a real zero-yield Cooperative result. Retain rejected runs; never silently discard them. Test deliberate missing records, mismatches, false native labels, wrong affinity, bad units and incomplete processes. Do not bake three-second/fixed-two-worker fixture assumptions into this validator.

**Complete when:** valid synthetic/archived fixture inputs pass their appropriate gates and deliberately broken inputs fail for the intended reasons. Historical VM inputs may test accounting but must fail native-performance acceptance.

## Step 10 — Implement deterministic configuration generation

**Read:** runner schema, placement schema, `scope.md`, and the main-design table below. Create `tools/make_study.py` with schema-versioned outputs and validation.

**Do:**

1. Generate local synthetic topology fixtures for tests and executable native configs only from a verified `host.json`. Missing real CPU IDs must produce planning-only output or a clear error, never an accidentally runnable final config.
2. Generate 1/2/8-worker pilots, main configs and matched-boundary configs. Pair warehouses with workers. Store shared loader/input seeds, source/build/host links and exact configs in an index.
3. Use six single-repetition triplets per series, `repeats: 1`, `first_seed: 1–6`, with these policy orders. Signal means `linux-signal`; C is Cooperative.

| Seed | Order |
| --- | --- |
| 1 | Wait, C, Signal |
| 2 | C, Signal, Wait |
| 3 | Signal, Wait, C |
| 4 | Wait, Signal, C |
| 5 | Signal, C, Wait |
| 6 | C, Wait, Signal |

4. Main C interval is 10,000; matched-boundary C interval is 1. Plan **18 main invocations and 18 fresh control invocations**, providing matched Wait/signal comparators for each control triplet. Do not assume main-series measurements are valid contemporaneous controls for a later series.
5. Generate a proposed `study.json`; mark it unfrozen until Step 22. Record config hashes and do not let generation overwrite frozen studies.

**Verify:** all outputs validate against the real runner, seeds match within triplets, every order is present, and only the intended interval differs between series. **Complete when:** generation is deterministic and can materialize final configs once host/pilot inputs are available.

### Proposed main design, subject to the native pilot

| Setting | Planned value |
| --- | --- |
| Machine | Native x86 Linux; professor's offered machine has 12 physical cores/socket |
| Placement | 8 distinct physical worker cores + separate physical producer/sender core, one socket; SMT siblings unused by this experiment |
| Memory | Dataset on that socket's NUMA node(s), with effective placement verified |
| Engine | One Silo/Masstree context-enabled binary; in-memory; durability logging disabled |
| High requests | 50% New-Order / 50% Payment, independent scheduled arrivals |
| Low requests | Demand-driven corrected `q2_min_stock_v1`, 100 suppliers scanned per Q2 |
| Warehouses | 8 |
| High arrivals | Four/worker every 1 ms: nominal 32,000/s; actual count and lateness retained |
| Queues | Global high 32 total; pending local high 4/worker; pending low 1/worker |
| Retries/budget | Retry limit 100; starvation threshold 100%, consistently recorded |
| Phases | 5 s warm-up, warm-up drain, 30 s measurement, up to 30 s measurement drain |
| Wall timeout | Initially 900 s including load and phases; adjust from pilot with recorded rationale |
| Repetitions | Six triplets in each series; seeds 1–6 and independent dataset reloads |
| Overhead | Five repetitions/mode; initially 10,000 measured events each |

The old `experiments/plans/figure10.json` is a 16-worker UINTR planning artifact, not the final runnable configuration. An 8-worker plan fits the offered socket without pretending to reproduce the paper's hardware setup.

## Step 11 — Implement resumable study orchestration

**Do:** create `tools/run_study.py`, reusing the existing runner rather than duplicating its engine logic. Support a dry run, selected series/block, first incomplete block, explicit native host/source/binary/evidence paths, and a stable study index.

1. Execute invocations sequentially in recorded order, with fresh dataset loads, per-run wall timeouts and immediate evidence persistence. Use the exact supported placement/NUMA path from Step 6.
2. Run acceptance checks after each triplet; stop collection on hard validation failure while preserving all outputs. A valid scientific outcome, such as low signal throughput, is not a process failure.
3. Resume from saved outcomes without overwriting prior data. A rerun has a new ID, a reason, a link to the failed/original attempt, and an explicit selection policy. Handle partial blocks as partial; do not silently mix their surviving members with later runs.
4. Kill/reap only owned process groups on timeout/interruption and preserve cancellation/teardown evidence. Never leave runaway benchmarks or free live contexts to make a run appear finished.
5. Save launched argv, return code, timestamps, source/build/config hashes and transfer status. Scripts must function across sessions without inherited shell variables.

**Verify:** fixture/mock runs exercise failure, interruption, rerun and resume; a Linux smoke tests actual child cleanup. **Complete when:** an interrupted collection can resume with a faithful audit trail.

## Step 12 — Implement final numerical aggregation

**Read:** analyzer/report schemas, metric definitions, study index, and acceptance results. Create `tools/analyze_study.py`.

**Do:**

1. Run/reuse `experiments/analyze.py` and `report.py --require-complete` on each batch and join only through explicit study/run IDs, not guessed folder order. Preserve original analysis outputs.
2. Produce per-run and per-type CSV/JSON for p50/p90/p99/p99.9 end-to-end, scheduled and queue latency; sample counts; window commits/s; attempts/aborts; all terminal outcomes; cutoff outstanding work; drain commits; signal path counts; placement/run-health status.
3. Keep failed/incomplete runs and acceptance reasons in separate health rows. Summarize successful **matched triplets**, recording eligible/planned denominators and paired baseline differences.
4. Use nearest-rank per-run quantiles; summarize run quantiles with median/range and throughput with mean/sample SD. Do not describe averaged quantiles as a pooled percentile or average unequal runs without an explicit method.
5. Flag p99.9 below 1,000 samples; prefer at least 10,000 committed requests per type/run for descriptive p99.9. Report warnings even above that count. Generation-to-completion latency includes drain commits; throughput counts commits strictly before cutoff divided by measurement duration.
6. Aggregate overhead modes independently with correct units, repetitions and raw-sample links. Distinguish promptly unblocked delivery, safe-window delay, and full scheduling cost.

**Verify:** independent hand-computed fixtures cover quantiles, units, paired deltas, incomplete triplets, drain denominators and zero/missing samples. **Complete when:** numerical outputs can be regenerated without manually editing CSVs.

## Step 13 — Implement final tables and plotting

**Do:** create `tools/plot_study.py` and table-generation support, consuming Step 12's schema rather than parsing report prose. Use standard plotting tools with recorded dependencies; export shareable PDF/SVG and preview PNG where useful.

Produce Figure A (New-Order/Q2 percentiles; Payment panel/table), Figure B (total/per-type throughput and Q2 progress, with rejection/backlog context), Figure C (signal/control overhead distributions), Figure D (Cooperative 10,000 versus interval 1 with their matched comparators), and run-health/configuration tables. Label units, policies, sample counts, repetitions, variation and native environment. Use per-run ranges/points faithfully; do not hide negative results with axis choices.

Generate TeX-ready tables and `generated/claims.json`, linking every numeric table/figure entry to source runs/metrics. Verify outputs on deterministic fixtures and inspect rendering for legibility/units. **Complete when:** final-quality artifacts can be generated automatically from the schema; Step 28 later supplies actual final evidence.

## Step 14 — Implement packaging and independent replay

**Read:** `midpoint/{package.py,replay.py,README.md}` as patterns; do not reuse hard-coded midpoint revisions, authors, counts or dates.

**Do:** create `tools/package_final.py`, `tools/replay_final.py`, and a reproduction README template. Package exact source plus patches/untracked required inputs, pinned Masstree bytes/revision/license, configs, build/validation tooling, environment/dependency records, raw evidence or durable verified data attachment, analysis/figures/report sources, and manifest/checksums.

Make the package relocatable; replay must not depend on absolute paths from the producer's machine, network downloads of unavailable data, hidden local files, credentials, or Git objects omitted from the package. Capture actual report/plot/Python/LaTeX dependencies and build instructions. Separate offline analysis replay from native engine rebuild/benchmark reproduction. Use clean extraction directories and safe archive paths. Validate archive integrity and hashes.

**Verify:** a small fixture package extracts and reproduces its numerical outputs, with a deliberate missing/tampered input causing failure. **Complete when:** packaging/replay are implemented; the actual final package is deferred to Step 32.

## Step 15 — Complete integrated development readiness checks

**Do:** run the new workflow end-to-end using fixtures plus accessible x86 Linux for functional build, per-thread pinning, signal/engine checks, tiny three-policy and interval-1 batches, overhead sample collection, aggregation, plotting and package replay.

Save `development-readiness.md` with actual environments/commands/hashes and a feature-to-evidence checklist. Diagnose and fix integration failures, then rerun affected checks. If no x86 Linux is accessible, complete local tests, prepare an exact native smoke command set, and record the runtime block rather than marking the full integration complete. Development timings are never native final results.

**Complete when:** the tools integrate successfully on Linux, or the exact pending runtime validation is transparently blocked. Steps 18–20 must resolve all required runtime checks before final measurements.

If Linux availability is the blocker, Steps 16–19 may proceed without Step 15 being complete. After the native checkout/build exists, finish Step 15's runtime checks there, then execute Step 20. This avoids making access to Linux depend on a prior Linux pass.

## Step 16 — Obtain and verify native-host access

**Can run early** after Steps 1–3 while development continues.

**Do:** inspect already authorized connection details and available remote-execution tools. If equivalent native x86 Linux access exists, verify it. Otherwise draft `access-request.md` requesting the professor's offered machine, login route, allowed socket/cores/memory, experiment window, package availability and permitted evidence transfer. Do not send messages to others without explicit instructions.

Ask the user only for missing connection/access information; never invent a hostname, use guessed credentials, or change SSH trust settings blindly. Save the chosen supported execution/transfer route, provisioning confirmation, resource-sharing constraints and host identity in state, keeping secrets out.

**Complete when:** an actual login/remote command succeeds and native provisioning/allocation is confirmed. A drafted email or offered-but-inaccessible machine means `blocked`, not complete.

## Step 17 — Inventory native topology and select placement

**Do:** implement/run `tools/inventory_host.py` or an equivalent reproducible helper on the actual host. Capture:

```bash
uname -a
cat /etc/os-release
lscpu
lscpu -e=CPU,CORE,SOCKET,NODE,ONLINE
numactl --hardware
taskset -pc "$$"
c++ --version
getconf GNU_LIBC_VERSION
```

Also record virtualization detector output plus provisioning confirmation, allowed mask/cgroup limits, available memory, governor/turbo/SMT, sibling topology, current load and swap. Missing tools are explicit gaps, not successful observations.

Write `host.json` with real host identity, evidence hashes, eight ordered distinct physical worker cores and one separate physical producer core on a socket, unused SMT siblings, and corresponding NUMA node(s). Do not assume CPU IDs are consecutive or socket equals NUMA-node ID. If fewer cores are actually available, select a named reduced configuration and record the departure. If memory binding is restricted, resolve it or record a scoped deviation before freeze.

**Verify:** chosen CPUs are allowed/distinct/same-socket; no selected SMT siblings collide; local memory can hold the dataset without swapping. **Complete when:** topology and the real placement are verified and saved durably.

## Step 18 — Stage the exact source and native dependencies

**Do:** select a durable native working/evidence location agreed with the user/host policy. Stage a source snapshot with required current changes and pinned submodule contents, using the established authorized transfer route. A plain Git clone omits uncommitted changes; verify file hashes after transfer rather than assuming the native copy matches.

Record source HEAD/diffs, exact overlay files, submodule HEAD, tool/config hashes, native paths and transfer verification. Check required compiler/build/NUMA/Python libraries and report/plot tools used on that host. Install only through available authorized mechanisms; if administrative access is required, prepare the exact dependency request and record the block. No UINTR driver/patched kernel installation is needed.

**Complete when:** the exact candidate and required dependencies are accessible on the native host, hashes match, and state contains durable evidence paths.

## Step 19 — Build and identify the native candidate

**Do:** run the Step 4 build helper in an isolated native build directory, retaining all output. Freeze one common context-enabled performance binary for every measured policy and separate debug/invariant/sanitizer binaries for correctness.

Record compiler/linker/glibc, all flags, Make/config options, compatibility diffs, enabled CPU features, source/tool/submodule hashes and executable hashes in `build.json`. Do not enable unsupported CPU-state use casually with `-march=native`. Select optimization now; any later change requires rebuild/revalidation and a new candidate.

**Verify:** expected targets exist, identify as native x86-64 executables, launch, and match recorded hashes. **Complete when:** native builds succeed reproducibly and candidate identity is unambiguous.

## Step 20 — Complete native correctness and lifecycle validation

**Do:** run the full Step 4 validation matrix against the Step 19 candidate and the updated placement/instrumentation code. Include state preservation/corruption controls; 20 optimized repeats; voluntary context tests; deterministic actual captures and same-attempt continuation; protected deferral; queue/batching/starvation reset/threshold behavior; real engine rollback/cleanup; driver/parser tests; upstream invariants; shutdown/timeout/repeated registration cleanup.

Resolve fixture-specific verifier assumptions honestly. Re-run any fixture-only improvements and verify source/binary continuity for every result. Verify host-supported state matches the backend's contract. Save raw logs, native labels, exit codes, summaries and a correctness-to-claim index.

**Complete when:** all required native correctness/lifecycle checks pass. If a required case fails or unsupported state is exercised, diagnose/fix and rebuild/revalidate affected paths before advancing; do not downgrade the failure to a performance limitation silently.

## Step 21 — Run matched native pilots and choose a credible workload

**Do:** generate/run short pilots for 1, 2 and 8 workers, each with matching warehouses and separate producer core. Include main three policies and Cooperative interval 1. Fresh-load and match inputs/settings within comparisons; exclude loading/warm-up from measurement.

Inspect effective CPU/memory placement, sender deadline lateness, high-input/deadline matching, reproducible Q2 prefixes, eligible read counts, actual Cooperative yields, actual signal captures/fallbacks, Q2 progress, rejections, retries, drain time, memory/swap, sample counts and logging cost. Zero Cooperative yields at 10,000 may be a valid outcome for short Q2; retain it.

Start at the proposed arrival rate. If every policy is overloaded, pilot lower common rates by doubling `interval_us` until a useful lower-load comparison exists, retaining the overload evidence. If necessary adjust duration for tail samples or setup timeout. Change Q2 semantics only with a named version, deterministic correctness validation and all comparators rerun. Save `pilot-decision.md` explaining selection without choosing settings merely to favor signals.

**Complete when:** matched native pilots pass acceptance and establish final load/duration/memory/timeout feasibility. An absent signal capture blocks a signal-driven interpretation until diagnosed.

## Step 22 — Freeze the final study and analysis rules

**Do:** finalize `study.json`, executable configs and `preregistration.md` from pilot findings. Record host/core/socket/NUMA, source/build hashes, workload/rates/queues, phase lengths, retries/budget, seed/orders, control design, timer/overhead modes, tail rules, acceptance/rerun policy and planned 18+18 invocations.

Define the primary endpoints before final collection: New-Order/Payment p99 and descriptive p99.9; total/per-type window throughput; Q2 completion/latency; rejection/backlog. Choose and justify a practical throughput-loss margin before viewing final results; if the team has no required value, document a provisional 5% descriptive margin. Report uncertainty and do not treat falling inside a margin as proof of statistical equivalence.

If pilot evidence demands a lower-load condition, freeze it as a named main condition, retaining the nominal-load pilot as such; optional full additional conditions are explicitly budgeted. Fixed offered load measures achieved throughput, not maximum sustainable capacity.

Hash the full frozen index/config/build inputs. Save the source bytes/patches that generated the binary; an unavailable Git commit cannot be the only source record. Mark changes after this point as a new candidate/study version, with all affected comparisons rerun.

**Complete when:** the study is complete, executable, immutable and scientifically interpretable without unstated choices.

## Step 23 — Collect and validate the first main triplet

**Do:** dry-run the frozen main seed-1 block, verify full argv/placement/hash identities, then run Wait → Cooperative → Signal sequentially on native hardware. Reload data per invocation and use frozen warm-up/measurement/drain rules. Persist raw evidence immediately.

Run the existing analyzer/report gate plus `verify_study.py`; inspect captures/fallbacks, policy behavior, actual arrivals, Q2 progress, placement, samples and accounting. Preserve failures with their IDs; use the recorded rerun policy. Do not change the experiment because a valid performance result is unfavorable.

**Complete when:** the first complete native main triplet passes acceptance, or a documented blocker is fixed and a clearly identified replacement triplet passes.

## Step 24 — Collect the remaining main triplets

**Do:** use resumable orchestration for seeds 2–6 in the frozen orders. Before every block verify source/build/config/host identity and comparable load/placement; run no competing study simultaneously. Record every invocation, failure, interruption and replacement. Copy evidence to durable team storage incrementally and verify transfer hashes.

Run block acceptance after each triplet; investigate hard failures without overwriting valid evidence. Do not pool surviving policies from incomplete blocks as matched comparisons. Save the full main run index and planned/successful counts.

**Complete when:** all 18 planned main invocations have outcomes and six valid matched triplets exist, or a documented shortfall is explicitly carried into the final claims rather than concealed.

## Step 25 — Collect the matched-boundary comparison

**Do:** execute six fresh native Wait/Cooperative-interval-1/Signal triplets using the frozen control configs, same candidate, placement, load, phase durations and seeds. Use the balanced orders and fresh datasets just as for main collection. Validate boundary comparability in source plus counters/fixtures; interval 1 is a fair checkpoint-frequency control, not a proof that all runtime work is identical.

Retain contemporaneous Wait/signal controls rather than automatically reusing earlier main runs. Verify high inputs, health/captures/fallbacks and per-type outcomes. Save the 18-invocation index and any replacements.

**Complete when:** the control series supports comparison of frequent Cooperative checks with signal-assisted scheduling; if it cannot be collected, mark the missing mechanism-attribution evidence and narrow conclusions explicitly.

## Step 26 — Collect native overhead distributions

**Do:** run every Step 8 mode with the frozen build and documented same-socket sender/receiver relationship. Collect five repetitions per mode, at least 10,000 successful measured events/repetition initially, after separate warm-up. Vary/record mode order to avoid one mode always receiving the same run position.

Save raw timing samples, timer calibration, exact endpoints, masks/rearms, acknowledgments, sends/handlers/captures/resumes, oracle checks, outliers, failures and host load/placement. Verify no counter saturation, negative intervals, dropped acknowledgments or unrecorded timeout. Keep promptly unblocked delivery, production safe-window delay and full scheduling overhead distinct.

Do not replace a failed actual-capture measurement with a voluntary switch and preserve its original label. Archive/copy with hashes. **Complete when:** valid native per-mode distributions and their controls can be independently reproduced from raw samples.

## Step 27 — Accept runs and produce final numerical analysis

**Do:** run the frozen validators/aggregator across main, control and overhead evidence. Record every accepted/rejected attempt and reason; review complete triplets and matched input/config identities. Recompute key quantiles/counts independently on a sample of actual runs to check the analysis path.

Generate final CSV/JSON, paired percentage/absolute differences against each baseline, per-type throughput/Q2 progress, rejections/backlog, generation lateness, signal captures/fallbacks, overhead summaries and successful/planned denominators. Keep scheduled and generated latency distinct. Do not include drain commits in window throughput or claim throughput preservation based on low-priority starvation.

If a hard evidence error is repairable from raw data, fix/replay with a recorded analysis revision. If source/build/config must change or recollection is necessary, create a new candidate/version and follow affected prerequisites. If access/time prevents completion, preserve the explicit missing evidence and narrow conclusions; do not fabricate a completed comparison.

**Complete when:** actual native numerical outputs pass accounting/identity checks and every missing/low-sample result is visible.

## Step 28 — Generate final figures, tables and evidence-to-claim index

**Do:** run Step 13's plot/table generator on accepted actual evidence. Produce Figures A–D and configuration/run-health tables, with per-run variability and sample warnings. Explain that the main and interval-1 series have their own matched baselines; compare paired effects appropriately across them.

Create `generated/claims.json` and a readable `evidence-index.md` mapping every reportable result to run IDs, source metric/units, analysis version and output hash. Inspect rendered plots for clipped labels, unreadable text, misleading axes, missing data and mistaken VM/native grouping. Recreate any plot after fixes using source scripts, not manual edits to values.

**Complete when:** all report figures/tables are final, interpretable and traceable to archived native evidence.

## Step 29 — Write the complete final report

**Do:** replace the Step 3 scaffold with an evidence-based paper in the actual final template. Include motivation/questions, paper claims and pivot, implementation/source attribution, native methods/differences, correctness, latency/throughput/Q2 progress, overhead, matched-boundary result, limitations, contributions and rubric-required sections.

Use generated tables/figures and verified bibliography. State actual safe-window/capture/fallback behavior and unsupported states. Keep VM work as developmental correctness evidence. State that UINTR was not measured. Treat losses, noisy effects, insufficient samples and an interval-1 Cooperative win as findings. Claim statistical equivalence only with an appropriate prespecified analysis, not visual similarity.

Populate contributions from actual records/team input; record unresolved authorship rather than invent it. Compile and remove result placeholders where evidence exists; mark unsupported required results as missing with explanation. **Complete when:** a complete, compilable final draft answers the revised questions and accurately reports remaining limitations.

## Step 30 — Complete presentation, demo and other course-required outputs

**Read:** the confirmed requirement matrix. If presentation/demo/extra artifacts are required, create them in the mandated format, grounded in the final results. Cover question/pivot, implementation, native setup, principal figures, signal costs, limitations and takeaways.

For a required live/demo recording, prepare bounded commands using a tested candidate, label demonstration versus measured experiment, rehearse the actual steps, and save outputs/video only as required. Create required code README, AI-use log, contribution form, appendices or data documentation not already covered. If none of these outputs are required, mark each conditional item `not_applicable` with the rubric source. An unknown rubric is a blocker, not evidence of non-applicability.

**Complete when:** all applicable non-report course deliverables exist and have their own verification evidence.

## Step 31 — Audit requirements, correctness of claims and visual quality

**Do:** resolve outstanding Step 3 requirements, author metadata and submission details. Compare every rubric row to an actual deliverable/evidence item. Audit numeric claims against the generated index and conclusions against scope. Inspect implementation descriptions against the frozen code, not the latest unrelated working tree.

Build the final PDF with the recorded toolchain, render/inspect every page, and fix overflow, captions, references, missing assets, inconsistent units, unreadable graphs, template/page-limit violations and draft placeholders. Inspect any required slides/demo similarly. Check privacy/credentials in distributable evidence without altering scientific measurements or silently rewriting originals.

Record page count, artifact sizes, build/visual checks, unresolved limitations and actual contributions in `final-review.md`. Fix relevant issues and rerun affected checks. **Complete when:** final deliverables satisfy confirmed course requirements and every material claim is supported or explicitly qualified.

## Step 32 — Build the final package and independently replay it

**Do:** use Step 14 tooling to produce the actual final package(s) in `output/final/`. Include final PDF/editable sources, exact implementation snapshot/submodule/license/build recipe, frozen configs, raw evidence, environment/validation records, analysis/plot scripts/dependencies, claim index, reproduction README, and required extras.

If course upload limits prevent one archive, produce a compliant submission archive plus a documented separate durable evidence attachment with checksums/access verified. Keep the full reproducibility set retained; do not silently omit raw data. Validate archive paths/CRC/hash manifest and check for missing transitive inputs.

Extract into a fresh location, replay numerical analysis/figures without original-machine paths, rebuild the report where supported and compare normalized numerical outputs and deterministic artifacts. Document expected nondeterministic PDF timestamps rather than ignoring numerical differences. If offline replay or required native rebuild fails, fix packaging and repeat. Record the exact tested package SHA-256 and replay log.

**Complete when:** the exact final package passes integrity and fresh-extraction reproduction checks.

## Step 33 — Prepare the concrete submission handoff

**Do:** create `output/final/SUBMISSION_CHECKLIST.md` listing exact filenames, sizes/hashes, assignment/destination, group identity/submitter, deadline/time zone, required fields, extra attachments/links and replay status. Confirm file-size/page limits and that links point to accessible retained data. Record any portal restrictions found through authorized read-only access.

Present the exact finalized artifacts for review. Prepare upload steps or a ready-to-upload form when accessible; save drafts where appropriate. Preparing the package does not mean it was submitted. Resolve any missing destination/team identity before an external submission action.

**Complete when:** all files are concretely ready for the known destination and there is no unresolved compliance/identity ambiguity. State whether submission authorization/access is present or missing.

## Step 34 — Submit and verify a receipt

**Do:** perform the actual course submission only when the user has explicitly authorized submitting the named final artifacts to the known destination and the interface is accessible. A prompt to execute an earlier coding/analysis step does not authorize submission. If “Complete step 34” clearly instructs submission to the already specified destination, use that authorization without asking again unnecessarily.

Upload the exact Step 32/33 files, confirm selected group/assignment, complete required fields, finalize submission and verify the resulting receipt, timestamp and listed files. If the interface supports downloading the submitted copy, compare its hash/contents. Save `submission-receipt.md` with actual destination/ID/time and evidence; do not include session tokens.

If authorization, login, MFA or a human-only course action is missing, hand off the exact files and remaining action, mark `blocked`, and obtain the user's receipt/confirmation before calling the project submitted. Do not fabricate a receipt or equate a successful local build with course completion.

**Complete when:** the destination confirms receipt of the intended final deliverables and the record is saved.

## Step 35 — Retain final evidence and close the project

**Do:** verify durable copies of the tested submission package, native raw data/failed attempts, exact source/build inputs, report sources, analysis/replay tooling, final hashes and course receipt are accessible to the team. Verify transfer hashes and document recovery/replay instructions. Do not delete lab data or terminate unrelated jobs; clean only owned temporary processes/files when authorized and after retained copies are verified.

Update `STATE.json`, the final step records and relevant current-status documentation to reflect actual completion, conditional non-applicability and any limitations. Leave historical milestone evidence intact. Save `completion.md` linking the submitted artifacts, key findings, durable evidence, replay verification and receipt. Record any genuinely unfulfilled requirement honestly.

**Complete when:** course submission is verified, all applicable requirements are met, and the entire evidence chain can be recovered without relying on an active chat, temporary directory or continued lab-machine access.

## Existing source references

- [Implementation status](IMPLEMENTATION_STATUS.md)
- [Signal contract](docs/linux-signal-backend.md)
- [Experiment contract](docs/experiment-contract.md)
- [Current runner/analyzer documentation](experiments/README.md)
- [Earlier host workflow](experiments/HOST_WORKFLOW.md): useful implementation background; its UINTR gate and 16-worker target are superseded here.
- [Historical signal correctness evidence](results/mac09-signal/README.md)
- [PreemptDB paper](https://www.cs.sfu.ca/~tzwang/preemptdb.pdf)
- [Public PreemptDB implementation](https://github.com/sfu-dis/preemptdb)
