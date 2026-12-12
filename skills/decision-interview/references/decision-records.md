# Decision records and glossary

Both files are created lazily, inside the project, the first time one is needed.

## Decision record

Write `<project>/docs/adr/<YYYY-MM-DD>-<slug>.md`, creating the directory if needed, as one paragraph:

```md
# <Short title of the decision>

<1 to 3 sentences: the context, what we decided, and why.>
```

Add Considered options or Consequences only when they carry something the paragraph cannot.

When the code moves on from a decision record, write a new record for the new decision, name the old approach under Considered options with the reason it was dropped, and delete the old file; version control keeps it.

Write a record only when all three tests hold:

- **Hard to reverse.** Changing your mind later costs real effort.
- **Surprising without context.** A future reader would wonder why.
- **A real trade-off.** There were genuine alternatives.

Any one missing, skip the record; the chat list is enough.

## Glossary

Append settled terms to `<project>/GLOSSARY.md` (or the glossary file the project already uses; with several contexts, the one a root `GLOSSARY-MAP.md` points to) the moment they land. The file is a glossary and nothing else.

```md
# <Context name>

<One or two sentences on what this context is and why it exists.>

## Language

**Term**:
<One or two sentences: what it is, not what it does.>
_Avoid_: synonym, synonym
```

Rules:

- One canonical word per concept; the rest go under Avoid.
- When a definition mentions another glossary term, bold it (`**Order**`) and let the sentence say how the two relate.
- Only terms specific to this project. General programming concepts do not belong.
- Read the existing file silently before the interview and call out any term the user uses that conflicts with it.
