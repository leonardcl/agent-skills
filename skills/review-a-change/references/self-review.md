# Self-review

Use when the reviewer also built the change and no independent reviewer is available. A second reviewer catches what the builder explains away because it does not share the builder's reasons. No procedure removes that, so the verdict always says it was a self-review. These steps make the builder harder on its own work in ways the review notes can show.

Done when the notes hold a seat line, at least five suspicions each closed with proof and a result, findings with severities written before any fix, every rejection answered as the opponent, a recheck from a second seat if nothing broke, and a finished "I would not ship this because..." line.

1. **Freeze the subject.** Note the exact revision or file set under review. What is judged must not change while you judge it.
2. **Take a seat.** The first line is `Seat: <who>`: someone who did not build this and owes its maker nothing. Examples are the engineer paged when it breaks, a tester paid per bug who starts with the inputs nobody expected, a newcomer on a fresh checkout, or a user with ten seconds and no manual. Read what that person reads: the specification, the diff, the running product. Do not reread your own commit messages or notes to decide something is fine; those are the reasons that blind you.
3. **Suspect before running anything.** Write at least five suspicions, `S1`, `S2` and on, each a sentence that could be false. "A second save while the first is in flight writes two rows" is a suspicion; "check concurrency" is not.
4. **Prove each one.** Close every suspicion with `Proof:` (a command and its output, a file location, a screenshot path or a revision) and `Result: holds` or `Result: broken`. "I remember handling that" and "it looks fine" are not proof. Check an important number by a second route that shares no code with the project.
5. **Findings before fixes.** Record every finding with a severity (blocker, major, minor, nit) before changing anything. A fix made mid-review is a finding nobody saw.
6. **Answer as the opponent.** Before rejecting a finding, write the best case that it is right, then the command, location or number that beats it. If you reject more than a third of your findings, reread the rejections.
7. **Treat a clean look as suspect.** When nothing broke, write what each probe would have shown if the work were broken. Then recheck from a different seat with harder inputs: at least three more suspicions, `R1` and on, under the same rules. The review is clean only when the recheck is clean too.
8. **Finish the sentence.** Before a ready verdict, complete "I would not ship this because...". If the answer describes something that reproduces, the change is not ready.

For example, a tester's seat on a patch that retries failed uploads might write `S1: a retry after a timeout that actually succeeded stores the file twice`. The proof is a local run with a server stub that delays its success response past the client timeout, followed by a count of stored files.
