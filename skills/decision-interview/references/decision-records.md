# Decision records and glossary

Both files are created lazily, inside the project, the first time one is needed.

## Decision record

Write `<project>/docs/adr/<YYYY-MM-DD>-<slug>.md`, creating the directory if needed, as one paragraph:

```md
# <Short title of the decision>

<1 to 3 sentences: the context, what we decided, and why.>
```

Add Status, Considered options or Consequences only when they carry something the paragraph cannot.

Write a record only when all three tests hold:

- **Hard to reverse.** Changing your mind later costs real effort.
- **Surprising without context.** A future reader would wonder why.
- **A real trade-off.** There were genuine alternatives.

Any one missing, skip the record; the chat list is enough.

## Glossary

Append settled terms to `<project>/CONTEXT.md` (or the glossary file the project already uses) the moment they land. The file is a glossary and nothing else.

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
- Only terms specific to this project. General programming concepts do not belong.
- Read the existing file silently before the interview and call out any term the user uses that conflicts with it.
