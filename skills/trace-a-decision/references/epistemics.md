# Epistemics

Code does not carry its own motivation. You can read what code does; you cannot read why it exists. That lives in commits, pull requests, notes and conversations, all incomplete and sometimes missing. Pretending otherwise produces confident-sounding guesses that the user will act on.

## Confidence tiers

Every claim sits in one tier. The tier decides which output section it goes in and how it is phrased.

### 1. Direct

An explicit, textual citation that answers the question. Something an author actually wrote that says why, not "the code does X so the author must have wanted X".

Examples: a pull request description saying "fixes the bug where users with more than 1000 items could not paginate"; a code comment "clamp to 100 because the upstream API rejects larger values"; a status-file line "payments stay in test mode until the refund webhook is verified"; a design note "chose A over B because we need persistence across restarts"; a device's own log showing which component raised an alarm.

Phrasing: confident, present tense. "This exists because X." Cite the source.

### 2. Supported

Several pieces of indirect evidence converge. No single source states it, but the pattern makes it likely.

Examples: the pull request title says "improve performance", the ticket is labelled perf, and the surrounding commits all touch the same hot path; tests added alongside the change all exercise very large inputs.

Phrasing: confident but clearly derived. "The evidence points strongly to X: [the pieces]." Cite each piece.

### 3. Inferred

A reasonable reading of the context with nothing explicit behind it. The reader must see that this is your interpretation.

Examples: the pull request does not say why, but the fix merged the same day an incident note was written, so it was likely a hotfix; the retry count is 3, matching the convention seen elsewhere in the repo.

Phrasing: hedged. "Appears", "likely", "suggests", "is consistent with", "one reading is". Make the chain explicit: "Given A and B, C seems likely because D."

### 4. Speculative

A plausible hypothesis with thin evidence, where other explanations fit equally well. Worth presenting, clearly marked as a guess.

Phrasing: "One possibility is X, but there is no direct evidence." Lives in the Hypotheses section next to its rivals.

### 5. Unknown

You looked and could not find out. A valid and important outcome. Say what you searched: "searched the status file and `docs/adr/`, the 6 commits touching this file since 2025, and the repo for the literal threshold; none surfaced a rationale" is useful. "Could not find out" is not.

## Words that carry confidence

These imply Direct or Supported. A citation must sit right next to them.

- "because", "the reason is"
- "was designed to"
- "fixes", "addresses", "solves"
- "the team decided", "we decided"

## Words that hedge

Use these for Inferred and Speculative claims: "appears to", "seems to", "likely", "suggests", "is consistent with", "one reading is", "plausibly", "may have been", "the evidence points toward".

## Words to avoid

- "obviously", "clearly", "of course": if it were obvious, nobody would be asking.
- "just" ("it is just for performance"): dismissive and usually hides uncertainty.
- "I think", "I believe": you are weighing evidence, not giving an opinion; say "the evidence suggests".

## Code is not evidence for its own intent

Code that makes sense today may have been written for reasons that no longer apply, or that were wrong at the time. Do not retrofit a clean rationale onto messy history. Do not assume the author did the right thing and work backward. Do not assume a repeated pattern was intentional when it may be copy-paste. Do not turn absence of evidence into evidence of absence ("nobody mentioned security, so it was not a concern"). "The function is named retryWithBackoff" is mechanics, not motivation.

## Claims about human decisions

When the scope of a human ruling matters (a user instruction, a partner or customer constraint), find the original attributable words and keep the pointer, the speaker and enough wording to establish scope. A note saying "the user permanently forbids that endpoint" and the original "avoid that endpoint during this migration" are different claims; report both separately. Copies of one summary in several notes are one dependent evidence chain, not independent confirmations. If the original is unavailable, say so and leave the scope uncertain.

## The sycophancy trap

Users often embed a hypothesis: "why do we do it this way, I assume it is for performance?" Do not simply confirm it. Treat it as one candidate, check the evidence independently, and report what the evidence supports, with citations either way. The user's guess is a prompt for investigation, not a conclusion to validate.

## When evidence contradicts

Two sources disagree (the pull request says tech debt, the ticket says a customer compliance need): surface both with their citations. Both may be true, or one may be wrong. Do not pick the tidier narrative.

## When evidence is missing

An honest "we don't know" is one of the most valuable outputs. The user then knows the answer is not in the obvious places, that a person (the author, the partner, the product owner) must be asked, or that the question is not worth more time. Filling the gap with a confident guess actively harms them. Name the gap concretely: the question, the sources searched, the terms used, what came back.

## Calibration check before finalizing

1. Does every Found claim have a citation? If not, add one or move it to Inferred or Hypotheses.
2. Is the phrasing matched to the tier? Direct may say "because"; Inferred may not.
3. Is any claim citing the code as evidence of its own intent? Remove or reclassify it.
4. Is there a Don't know section with specific gaps? None mentioned means either unusually complete evidence or something swept under the rug.
5. Was the user's embedded hypothesis tested rather than rubber-stamped?
6. Would a reader taking this to the original author be positioned to ask the right follow-up? Optimise for useful, not decisive.
