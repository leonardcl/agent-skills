# Writing for human readers

The goal is writing that a tired engineer understands on the first read. Four layers get you there, with one question each: what kind of document is this, how do the sentences address the reader, how much does each sentence carry, and can any sentence be read two ways? Apply all four, then run the [review checklist](#review-checklist) at the end.

Three rules sit above the layers:

- Cut every word that does no work. If the sentence survives without a word, the word goes.
- Use the short, everyday word: "use", not "utilize"; "do", not "perform". A long word has to buy its length with precision.
- When a rule makes a sentence worse, fix the sentence another way or leave it alone. A sentence that follows every rule and sounds like a machine wrote it has failed.

The codebase is the word list. Write the real symbol, file, flag or command name, not a synonym or a description of it. Do not invent jargon: write "move", "delete", "a budget that only decreases", not "evacuate", "ratchet", "endgame". A named pattern is fine when the doc says what it means the first time.

## Vary the rhythm

A doc can obey every layer and still read as machine-written: every sentence clipped short, no view anywhere, nothing specific. Mix sentence lengths on purpose. Short sentences land a point, and longer ones carry a fact with its condition or consequence. Split the sentence that carries two thoughts, and keep the long one that carries one. Have a view where the mode allows it (an explanation weighs trade-offs, a reference stays dry). Be specific rather than sterile: not "schema changes can cause issues" but "a column rename fails the build". Clipped fragments and dropped articles are over-compression, rule 31 in the [AI tells catalogue](ai-tells.md).

## Pick the mode first

Use the four modes of the Diataxis framework. One document, one mode. Two questions pick it: does the content inform action (doing) or understanding (thinking), and does it serve learning or work? Action plus learning is a tutorial. Action plus work is a how-to guide. Understanding plus work is reference. Understanding plus learning is explanation. Ask the two questions of a whole document or of one sentence.

- **Tutorial: learning by doing.** You are the teacher, and the learner's success is your job. Open by saying what the learner will build, not what they will "learn". Every step produces a visible result, early and often, and you tell them what they should see: the expected output, the prompt change, the log line. Cut explanation to one clause and a link. Write as "we", in commands: "First, do x. Now, do y."
- **How-to guide: steps to a goal.** Solve a problem a person has, not an operation the machine can perform. Assume competence and skip teaching. Leave out background and completeness for its own sake, and link to them instead. Allow forks: "If you want x, do y." Name the guide by the task: "How to rotate an API key", not "API key rotation".
- **Reference: facts for lookup.** State what is there and nothing else: no instruction, persuasion or opinion. Be dry, complete and certain about facts, options, limits and errors, with no hedging. Mirror the structure of the thing described, so the code and the docs can be navigated together. Generate reference from code where possible.
- **Explanation: understanding and why.** One bounded topic, readable away from the product. A good test: the title still reads well with "About" in front of it. Anchor on a real "why" question. Give design decisions, history, constraints and alternatives. Opinion is allowed here and nowhere else.

Do not mix modes: no reference tables inside a tutorial, no hand-holding inside reference, no arguing inside a how-to guide. Split the document and link the parts instead.

## Write sentences to the reader

- Talk to the reader as "you", in the present tense ("will" only for things that really happen later), and say who does what: "the compiler checks", not "is checked".
- Write instructions as commands: "Click Save." State facts plainly. Never write "should be done".
- Put the condition before the instruction: "To export the report, click Export." Give the common case first and the exceptions after.
- Sound like a knowledgeable friend. No buzzwords, no figurative language, no "please" in instructions, and never "simply", "easy" or "quickly" in a procedure. If it were simple, the reader would not be here. Do not pre-announce features ("we will soon support..."), and do not start consecutive sentences with the same phrase.
- Link text says where the link goes (the page title or a short description), never "click here". Prefer a sentence of context on the page over a link off it.
- Headings carry the point, not just the topic: "Pick the mode first", not "Modes". Use sentence case. A task heading is a bare verb phrase and a concept heading is a noun phrase. One h1 per page, and no skipped levels.
- Use numbered lists for sequences and bullets for everything else. Introduce a list with a complete sentence and keep its items parallel. Put code in code font and UI elements in bold, and use serial commas. Drop "etc." and say up front when a list is partial.

## Make statements load one at a time

- One instruction per sentence, and one thought per sentence everywhere else. Split instructions longer than about 20 words and other sentences longer than about 25.
- Put the warning or condition before the step it guards: "If the pump is running, switch it off before you open the cover."
- Keep "the" and "a". "Remove backup file" reads two ways; "Remove the backup file" reads one way.
- Give each word one meaning and one job, then keep it. If "run" means execute a script, do not also use it for "manage a project". Pick one word per action: "start", not "start" here and "initiate" there.
- Write procedures as direct commands, never as narration and never in the passive: "Install the component", not "the component must be installed". Avoid "-ing" words where you can. They take too many grammatical jobs and breed misreadings.

## Leave no sentence open to two readings

- Keep "only" and "not" next to the word they change: "only fails on growth" and "fails only on growth" say different things.
- Break up long noun strings: "the proto import budget check script" becomes "the script that checks the proto-import budget". Do not drop verbs: "Phase 1 moves the converters and Phase 2 the runtime" leaves Phase 2 without one.
- Make every "it", "they" and "this" point at one obvious thing. Repeat the noun when in doubt. Never use "this" or "which" to point at a whole clause.
- Keep the small words that show structure. "Check that the cable is unplugged" keeps "that" because it makes the sentence parse one way. Never trade clarity for word count. Repeat the article in a series when it prevents a misreading: "the client and the server" when they are two things.
- Say which parts "and" or "or" joins when a sentence can group two ways. "Both... and", "either... or" and "if... then" are free disambiguators.
- Use periods, not semicolons. Replace an em dash with a new sentence. Text in parentheses is a full grammatical unit or its own sentence. Never form plurals with "(s)". No slashes: write "a, b, or both", not "a/b" or "and/or".
- Call each thing by one name, everywhere. A doc that says "the gate", "the ratchet" and "the budget check" for one thing teaches three things. Do not reword a sentence that did not change.
- Skip idioms, colloquialisms, Latin abbreviations and metaphors. A non-native reader, a translator and an agent all parse plain constructions best.

## PR bodies, commit messages and reports

Every layer except the mode choice applies. A PR body is a briefing a reviewer reads in under a minute: do not paste run logs, commit lists or metric tables; link them. Write real paths and real symbols. Make every count or file-tree claim true at the commit that lands it, and include the command that regenerates it. Product UI strings are not documentation, so use the product's own copy guidelines for those.

## Worked example

Before: "Configuration of the proto import ratchet budget script parameters is performed via budget.json. Note that it's important to remember that running with --write, which updates the committed budget to reflect the current count, should only be done when lowering it. If exceeded, CI fails."

After: "`budget.mjs` reads the committed budget from `budget.json` and counts the files that import protos. If the count exceeds the budget, CI fails. Run `budget.mjs --write` only to lower the budget."

## Lessons and articles

Every concept must be grounded before a block leans on it. Either the reader walked in knowing it (a prerequisite, fixed before the opening) or met it in an earlier block (introduced, and grounded from then on). The unit is the concept, not the word. A block can lean on an idea the reader lacks with no jargon in sight, and where a concept has a term, ground the idea and the term together. Keep a running list of what is grounded. When the next block needs an ungrounded concept, ground it first, or you cannot make the move. Demand too much up front and you shut readers out; ground too much inside and the opening drowns in definitions. So settle the prerequisite list before drafting. For each block, choose the format on purpose:

- Prose or list. Prose carries an argument; a list carries parallel items. Items that are not truly parallel go in prose.
- Inline or callout. Tips, warnings and asides go in a callout only if they would derail the main argument inline.
- Table or repeated structure. The same shape with the same fields three or more times is a table; otherwise use prose with bold leads.
- Quote or paraphrase. Quote when the original wording is the point; paraphrase when only the idea matters.
- Code block or inline code. Multi-line, runnable or illustrative code is a block; a single token or identifier is inline.

## Review checklist

Apply it to any prose this file covers. Item 1 applies only to a set of documents.

1. Is each file one mode, with links where modes meet?
2. Is every instruction written as a command, with its condition in front?
3. Does any sentence carry two instructions or two thoughts? Split it.
4. Can any word be cut without losing meaning? Cut it.
5. Is "only" next to the word it changes? Does every "it" point at one thing? Does every clause keep its verb?
6. Does each thing have exactly one name across the docs?
7. Would a developer say these words out loud? Replace invented metaphors and fancy synonyms with the plain word or the real symbol name.
8. Are all symbols, paths and counts real at this commit, with the commands that regenerate the counts?

## Further reading

The rules above are written in this skill's own words, drawing on these standards: [Diataxis](https://diataxis.fr), the [Google developer documentation style guide](https://developers.google.com/style), [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org) and The Global English Style Guide (SAS Press).
