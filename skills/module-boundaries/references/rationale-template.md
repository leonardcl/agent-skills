# Rationale template

The prose that ships alongside the type sketch. One page. Sentence-case headings, no boilerplate. Replace each italic note with the actual content.

## Problem

*One paragraph. What we are trying to do, and what about the existing system or constraints makes the shape non-obvious. If grounding surfaced constraints the design must honor (existing types to interoperate with, callers we cannot break, invariants that cross our boundary), name them here so the reader sees the same constraints you saw.*

## Usage (caller's view)

*Write this first, before the type sketch. Show the README or quickstart the consumer reads, plus two or three realistic call sites in their own code: what they import, what they call, what comes back. The type sketch in [Shape](#shape) is derived from this. The two must agree; when they diverge, reconcile the sketch to the usage, not the reverse. The caller's experience is the spec, and the types serve it.*

## Shape

*The recommended architecture. Data structures first, then how data flows through the signatures. Name the load-bearing decisions. State which invariants are encoded in types, where validation lives, and what the system deliberately does not do. Judge interface depth explicitly: what complexity the public surface hides, what remains exposed to callers, and why the interface is no larger than needed. Cite the rule behind each decision (for example, validate at boundaries) instead of restating it.*

## Synthesis decision

*Filled in by the design-it-twice step. Records which candidate became the base and why, what was adapted from each of the others, and what was rejected and why.*

## Trade-offs accepted

*One bullet per trade-off the chosen shape makes, in the form "we accept X in exchange for Y". Name anything a future reader might mistake for an oversight, including things that look like premature optimization or premature simplification.*

## Alternatives considered

*Required. Name at least one concrete alternative shape, with one line on why it lost. Judge each alternative on interface depth, not on implementation simplicity alone: name the complexity it exposes to callers and the complexity it hides. Two or three alternatives belong here when the design space had real contenders. One is fine when the constraints forced the answer, with the conclusion phrased as "this was the only viable shape because...". Avoid listing flavors of the same shape. This section covers design alternatives the chosen shape beat; the competing sketches from the design-it-twice step and any parallel agents belong in Synthesis decision.*

## Implementation reconciliation

*During implementation, record each accepted deviation and who or what accepted it, and update the affected usage, outcome contracts, signatures and ownership in this design. Record why a local deviation leaves the shared contract valid. Keep unaccepted changes marked unresolved. Reconcile before closing a unit of work or handing its contract to the next person.*

## Open questions and risks

*Things you noticed during the sketch that a person needs to weigh in on, and risks worth flagging before implementation starts. Phrase them as questions, not assertions, so the answer is the resolution rather than a comment.*

## Next implementation step

*The first thing to build against the sketch, in one sentence: what you would start writing immediately after synthesis, or after sign-off when the shape was irreversible.*
