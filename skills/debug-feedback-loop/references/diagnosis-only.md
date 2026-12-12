# Diagnosis from a capture

Use this when the deliverable is a cited diagnosis, not a fix: explain a spin, a leak, a hang or a glitch from evidence, then hand back to the debug phases for the fix.

## Steps

1. Capture a real signal on the matching surface: a CPU profile for a spin, a heap snapshot for a leak, a stack sample for a hang (on macOS `sample` or `spindump`), a trace for a glitch. Or load the artifact the user already has; read it, do not rerun it. Done when the artifact is saved and its path written down.
2. Dump a large capture to SQLite, one row per sample, frame or node, and query it before reading. Done when a query answers "where does the time or memory go" in a few rows.
3. Narrow to the smoking gun: the hot frame, the retainer chain to a garbage-collection root, the thread and its wait reason.
4. Prove the mechanism before believing it. On a local copy, prove it by live instrumentation: inject a probe or hot-patch the running process. On a live host, do that only with the user's go; otherwise prove it against a paired capture.
5. Map the finding to a file, symbol and line. A frame with no source mapping is not yet a diagnosis: resolve the symbols, or say the artifact lacks them.
6. Without a paired before-and-after capture, report the strongest hypothesis the artifact supports, not a confirmed cause.

Reply with the signal, the reduced finding, the proof, the source location and the artifact paths.

## Measure the live process, not the theory

A frequent trap: several fixes for a freeze after long sessions each assume the same mechanism (for example, that the renderer died), and none holds. Measure the running process instead: a stack sample, a memory summary, then a heap histogram by class (on macOS `sample`, `vmmap -summary` and `heap <pid>`). In one such case the histogram showed hundreds of thousands of animation objects alive and hundreds of megabytes swapped out: an animation restarted on every state change while the scene was paused, so none ever finished.

A leak checker reported almost nothing in that case, because every object was still referenced. A leak checker finds unreachable memory; a heap histogram by class names the type that is growing while still reachable, which code reading can miss for months.
