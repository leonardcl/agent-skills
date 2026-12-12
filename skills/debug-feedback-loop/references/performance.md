# Performance

Read this when the bug is slowness, a metric to tune or a performance regression, and before you report or compare a performance number. The debug phases still hold: the baseline trace is the feedback loop, and every fix ties to a measurement.

## Slow is a bug

Own the measurement. Never read source instead of measuring; never claim a ceiling without running it.

1. Take a baseline trace on the real surface with a named tool: py-spy or cProfile (Python), perf (Linux), Instruments or spindump (macOS), the Chrome DevTools performance panel (web), `ros2 topic hz` and `ros2 trace` (ROS 2), `micros()` timestamps printed over serial (microcontrollers). Save the artifact. Done when the artifact path is written down.
2. Ground hypotheses in the trace. Eight strategy families cover most fixes; use them to generate ideas, not as a checklist. A family earns an attempt only when the trace shows the signal it names.
   - Elimination: does the hot path need to exist? A computation nobody consumes, a gate that is always off, a redundant sync, a legacy path. The trace shows what is slow, never that it is deletable; this one needs reading, not the profiler.
   - Divide and conquer: cost scales with input size. Chunk, shard, prune, run independent pieces in parallel.
   - Caching: the same computation or fetch repeats on identical inputs. Name what invalidates the cache before claiming the win.
   - Indirection: an index instead of a scan, a queue off the interactive thread. Add the hop only when it removes more from the critical path than it adds.
   - Batching: many small operations each pay a fixed overhead (an RPC, a query, a syscall, a draw call). Coalesce them.
   - Redundancy: the wait hangs on one slow instance. Hedge or replicate and take the fastest; the trace must show that the wait dominates and that there is headroom.
   - Lazy evaluation: cost lands on results never used or not needed yet. Defer until first use.
   - Scheduling: the work must happen, but not now. Idle callbacks, warm-up after boot, precomputation, cleanup after the frame. Measure the interactive path, not total work.
3. Fix from the trace, one attempt at a time, verifying each before the next. Capture a trace after the fix. Done when the after-trace exists beside the baseline.
4. Compare the artifacts (dump JSON traces to SQLite and diff the queries) and vet the comparison ([Vet the number](#vet-the-number)). Reply with the baseline, the after value, the delta and the artifact paths.

## Vet the number

Run this before you report a performance number, compare options with one, or act on one. The number is vetted when you can name what limits it and have ruled out what else it could be measuring: errors, skipped or cached work, code that never ran, an untuned side, noise. Answer each question from a run, not from the code. A stricter protocol for the domain wins where one exists, such as a fixed count of timed runs on the target device for a model.

Before running, write the claim you expect to ship ("p50 30 percent faster on the 60k-row set"). Read what the script times, counts and ignores. Check the machine's load (`uptime`) and core count; on a busy machine stop only expendable processes this task started; otherwise wait, alternate the sides, isolate the run, or report the competing load.

1. Why not double: name the limiter from a profile taken in a run you do not report, and check that the load generator did not saturate first. A change that did not move the number has a limiter that explains why; find it before calling the change useless.
2. Tuned: run every side as production runs it (release build, flags, pools, batching, warm or cold caches, the same data and versions). An untuned side means there is no winner.
3. Limits: compare the result with disk and network bandwidth and the core count. Name the metric: removing 10 ms from a 100 ms run saves 10 percent of the time and raises throughput by about 11 percent. A result past a physical limit measured a cache, a no-op or a bug.
4. Errors: count failures, wrong outputs and dropped frames on both sides; rejections are fast.
5. Reproduces: at least 5 runs per side, alternating A B A B, under the same conditions. Report the median and range; when the ranges overlap, the result is "no clear win under this test", not "equal".
6. Matters: measure the end-to-end path a user waits on next to any micro result, and give the micro result as its share of that path.
7. Happened: both sides completed the same work inside the timed region (requests reached the server, rows were written, frames were processed, lazy results were consumed).

Report the verdict first (faster, slower, no measurable difference, inconclusive), then the number with its unit, run count, range, limiter and end-to-end share. The verdict is inconclusive when the limiter is unknown, a side ran untuned, or questions 4 and 7 were not checked. A number someone else measured is unconfirmed until you rerun it or learn its run count, range, limiter, errors and tuning; label it unconfirmed and do not plan from it as if it were vetted. Done when every question has an answer from a run, or the verdict says inconclusive and names the open question.

## Hillclimb

For sustained tuning of one metric against a target, rather than a one-off fix. One change, one measurement, keep or revert. Never stack untested changes; never claim a win from inspection.

1. Pick a workload that reproduces the complaint; if none does, fix the reproduction first. Fix one metric, its direction, and a stop predicate that pairs a target with a minimum attempt count ("at least 50 percent better and at least 10 iterations"). Use the user's numbers when given; otherwise state yours and proceed. Never relax the predicate. Done when the predicate is written as the first log row.
2. Build the harness, prove it separates easy cases from the target case, vet it ([Vet the number](#vet-the-number)), then freeze it: one command that reports the median and range of at least 5 runs and prints the error and work counts, so every attempt checks questions 4 and 7. Record the baseline and a green run of the regression checks before any change.
3. Log every attempt: hypothesis, change, before, after, delta, tests, kept or reverted. Use the decision log and helper from [bounded-iteration](../../bounded-iteration/SKILL.md); borrow only its log and wake mechanism, not its stop rule. Read the log before each attempt.
4. Loop, one hypothesis per iteration, each naming a mechanism ("defer X off the boot path because it blocks first paint"). Accept only when the metric moves past the run-to-run range and the regression checks stay green; otherwise revert in full. Make one commit per accepted win, staging only the files you touched, by path.
5. On a stall, switch strategy family, combine near-misses, reread the source or try something radical before declaring the hill climbed. Correctness and simplicity outrank the number: revert a win that breaks behavior, and keep a simplification that holds the metric.
6. Stop when the predicate is met or the remaining ideas are marginal. Reply with the metric and target, the baseline and final value with the percent delta, the iterations kept and reverted, each accepted fix on one line, the log path and the next idea you would try.
