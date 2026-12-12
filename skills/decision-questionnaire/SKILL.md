---
name: decision-questionnaire
description: "Turn a decision only another person can settle into a Markdown questionnaire that person can fill in asynchronously or walk through in a meeting. Triggers: only X knows this, questions for the client, ask the supplier, what do we need from them, draft a discovery questionnaire. Not for questions the user can answer now (decision-interview)."
disable-model-invocation: true
---

# Decision questionnaire

Turn something the user cannot answer alone into a discovery questionnaire: a Markdown document handed to one person (a partner, a client, a grant officer, a supplier, a domain expert) to fill in asynchronously or to walk through together in a meeting. The recipient holds knowledge the user lacks; the questionnaire draws it out.

Question the user about the send, not the subject. The user can always say who the document goes to and what they need back; the questions inside the document then target the gap between what the recipient knows and what the user needs. Ask in plain text with a recommended default. When the conversation already answers a step, state the assumption and go.

## Steps

1. **Who is it going to?** One exchange: the recipient's role, expertise, relationship to the user, and language (default to the language the user is writing in). This fixes the tone and how much context the document must carry. Done when you know who the recipient is and what they know that the user does not.
2. **What do you need back?** One exchange: the specific decisions or facts the user cannot settle alone and needs from this person. Done when you have a concrete list of what the user must walk away able to do or decide.
3. **Write it**, in one of two sizes:
   - Two questions or fewer: write a short message (greeting, one line of context, the questions, the deadline) straight into the reply, ready to paste into chat or email. No file, no template.
   - Otherwise: draft the full document from the template below, aimed at the gap from steps 1 and 2. Save it as `<project>/docs/to-<recipient-slug>.md`, or in the project's drafts folder when there is no docs folder, and report the path.

   In both sizes, write in the recipient's language, then run [plain-language-edit](../plain-language-edit/SKILL.md) over the result before reporting it. Done when every item the user named in step 2 is covered by exactly one question.
4. **Check it as the recipient.** Read it as someone who was never in the user's head. Done when each question can be answered from the context in the document, and each answer would change a real decision.
5. **On return**, record each answer against its decision. A blank stays open unless the respondent explicitly accepted the proposed default. Done when every decision is marked settled, open or rejected-both.

## Document structure

Frame it as discovery: the user lacks context, the recipient holds it. Order questions most important first, since an asynchronous form may get only one pass, and group them under `##` headings by theme once there are more than a handful.

- Every question is one idea, never compound, with an answer space directly beneath it.
- Add a one-line _why this matters_ only where the question could be misread or invite a throwaway answer.
- Where choices exist, make them mutually exclusive, show a short concrete example of each, allow free text and room to reject them all, and label the proposed default.
- Collect only what the stated decisions need.

```markdown
# <Questionnaire title>

**Purpose:** why this questionnaire exists and the decision riding on it.

**From:** <the user>, **To:** <the recipient>, **How your answers will be used:** <where they go>

## Context

One paragraph orienting a recipient who was not in the user's head. Enough to answer well, not a page.

## How to answer

Deadline and rough effort. Partial answers and "I don't know" are useful: flag anything you are unsure of rather than skipping it.

## <Theme heading>

### What load is the system expected to handle at launch?

_Why this matters: it decides whether we provision for burst traffic now or defer it._

>

## Anything else?

Anything we did not ask that we should know?
```

## Try it

Two contributors disagree about labels and sorting for a book index, and only the index's maintainer can decide.

**Expected result.** A short questionnaire with context, an answer space under each question, a labelled default and an explicit rule for unanswered items.

For two entries with the same date, the sorting question shows both actual orders, says how ties resolve under each, and says whether the answer would change existing lists. It includes room to reject both. The form labels the proposed default and names the decision that waits for an answer. On return, a blank response is recorded as open unless the respondent explicitly accepted the default.

**Limit.** Collect only the information needed to settle the stated decisions. Sending the document is the user's act, not the agent's.
