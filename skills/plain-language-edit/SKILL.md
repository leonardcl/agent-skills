---
name: plain-language-edit
description: "Edit prose a person will read so it is clear on first read and does not sound machine-written: cut AI tells, pick one document mode, keep the facts. Triggers: sounds like AI, make it human, unslop this, say it plainly, wait what, tidy this README or PR body. Not for marketing copy (audience-copy) or agent instructions (write-agent-instructions)."
---

# Plain language edit

Edit text so a tired reader understands it on the first pass and nobody can tell a model wrote it. Preserve the meaning and the claims. Match the intended tone. Run this pass when prose is about to leave the conversation (a post, a README, an email, a report), not as a standing rule on every reply.

## Pick the reference by audience

- Public prose (a blog post, an email, an agreement, grant text, a client report, website copy): read [the AI tells catalogue](references/ai-tells.md).
- A README, lesson, runbook, internal report, commit message or PR body: read [writing for human readers](references/writing-for-readers.md) first, then the tells catalogue.
- An agent instruction file, a skill file, hook text or a brief for a worker agent: an agent reads those, not a person. Use [write-agent-instructions](../write-agent-instructions/SKILL.md) instead and stop here.

## Process

1. **Scan.** Mark every tell with its rule number from the tells catalogue. For a doc, first answer the one question per layer in the human-readers guide: which mode, who is addressed, how much each sentence carries, which sentence reads two ways. Done when every marked span has a rule number.
2. **Rewrite.** Fix each mark in place. Keep the author's facts, names and numbers, and change nothing that is not a tell. Keep the original language: a text in another language stays in that language. Done when every mark is fixed or left alone on purpose.
3. **Self-audit.** Re-read the result and ask "what still makes this obviously AI generated?" Fix what you find. For a doc, run the checklist at the end of the human-readers guide. Report the rule numbers you applied in one line, so the author can disagree by number. Done when the report line is written.

## Keep claims grounded

- Remove or qualify any claim the text cannot support. A speed claim with no measurement becomes the observable change, or a question for the author.
- If a thing was never run on the real hardware, device or production system, the text says so.
- A measured number carries the command or the date it came from.
- A count or a file list is true at the commit that lands it, with the command that regenerates it.

## Say it plainly

Triggers: say it plainly, wait what, I do not follow, explain that again. The last message did not land. Restate it as one person talking to another. Open with the one or two sentences of context the reader is missing, then give the point in short, whole sentences with no jargon. Use the vocabulary of the project's glossary or domain notes if it has them, otherwise the names in the code. Add no new information and no apology. The shorter version is the whole answer.

## Stop conditions

- The user says the text is fine, or asks for a warmer or more personal register. Stop. The rules serve the reader, and a warm email is not a tell.
- A rule makes a sentence worse. Fix the sentence another way, or leave it alone.

## Judge by the reader, not the count

A team writing in plain, explicit English as a second language asked for an edit of a technical paper. A dense rewrite that removed every tell read to them as harder to understand. The version that worked kept each sentence that was already correct, defined each term in its own short sentence, and held sentences to about 20 to 25 words. Judge the pass by whether its intended reader follows the text on the first read, not by the number of tells removed.

## Worked example

Rewrite a release note that promises faster search with no measurement behind it:

> We're excited to announce that search has been significantly enhanced, delivering a faster and more seamless experience. This update not only improves speed but also showcases our commitment to users.

The scan marks rule 23 (filler: "We're excited to announce"), rule 8 (hidden actor: "search has been enhanced"), rule 24 (propped-up verb: "significantly"), rule 3 (superficial -ing phrase: "delivering a faster..."), rule 7 ("enhanced", "seamless", "showcases"), rule 9 ("not only... but also") and rule 25 (generic close: "our commitment to users"). The changelog says the index now covers chapter titles, and nobody timed a search. The rewrite states the observable change:

> Search now matches chapter titles as well as book titles.

The report line reads "Applied 3, 7, 8, 9, 23, 24, 25. Removed the speed claim: no timing data. Ask the team for a before-and-after measurement before promising faster results."

**Expected result.** A concise release note that states what changed, with the unsupported speed claim removed or qualified, and a one-line report of the rule numbers applied.

**Limit.** Text alone cannot establish measured performance. The edit can remove an unsupported claim, but only a measurement can add a supported one.
