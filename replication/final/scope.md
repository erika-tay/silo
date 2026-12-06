# Final study scope

Compare Wait, Cooperative, and Linux-signal scheduling in the same Silo build
on a verified native x86-64 Linux host. The project plan records professor
approval of the signal substitution and an offered 12-core-per-socket host.
Host access and topology remain to be verified.

| Question | Evidence to collect | Limitations |
| --- | --- | --- |
| How does short-request tail latency change? | Matched New-Order and Payment latency distributions across all three policies. | Report rejections and outstanding work alongside latency. |
| What happens to throughput and Q2 progress? | Completions, Q2 progress, aborts, rejections and drain counts from the same runs. | Fixed routing and bounded admission can cause head-of-line delay and rejection. |
| What does signal-assisted scheduling cost? | Native signal delivery and scheduling overhead distributions with capture and fallback counts. | Signal cost cannot be converted into UINTR performance by subtraction. |
| How much does checkpoint frequency contribute? | Matched-boundary control and recorded checkpoint intervals. | Captures occur only in the audited windows following completed Q2 reads. |

The implementation uses Silo rather than the ERMIA-based PreemptDB reference.
Its `q2_min_stock_v1` corrects the reference minimum selection and empty-list
behavior. Existing VM results support functional development only. The public
reference revision is pinned in [provenance](../docs/provenance.md), but its
correspondence to the published executable is unknown. The
[source map](../docs/source-map.md) documents workload differences and sources.

The signal backend does not establish arbitrary-instruction interruption or
support for unvalidated AVX, AVX-512, AMX, or CET state. See the
[signal contract](../docs/linux-signal-backend.md).

Required project outputs are implementation and correctness evidence, native
three-policy results, native overhead and matched-boundary measurements, and a
reproducible source, data, analysis and report package. Course-specific extras
remain to be confirmed.
