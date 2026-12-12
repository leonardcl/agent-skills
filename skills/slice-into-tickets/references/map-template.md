# Map template

`<project>/.scratch/<effort>/map.md` is an index, not a store. Load it once per session; open questions are the ticket files in `issues/`, found by scanning for `Status: ready`. A decision lives in exactly one place, its ticket; the map gives the gist and links to it.

```markdown
# Map: <effort>

## Destination

What reaching the end looks like: the spec, decision or change this effort is finding its way to. One or two lines. Every session orients to it before choosing a ticket.

## Notes

The domain, the skills every session should read first, standing preferences for this effort.

## Decisions so far

- <ticket title> (`issues/NN-slug.md`, as a Markdown link): one-line gist of the answer

## Not yet specified

In-scope fog: questions you can see coming but cannot phrase precisely yet. Coarser than a ticket. Graduates into tickets as the frontier advances; delete the line when it does.

## Out of scope

Work consciously ruled beyond the destination, one line each with why. Never graduates; it returns only as a fresh effort if the destination is redrawn.
```

A question ticket sits in the same directory with the same header lines as a build ticket:

```markdown
# NN: <Question title>

Blocked by: <NN or None>
Status: ready
Type: research | prototype | discuss | task

## Question

The decision or investigation this ticket resolves, sized to one session.

## Answer

Appended on resolution. Assets made along the way are linked, not pasted.
```

Types:

- **research** needs a fact from outside the working directory; run it inline with [trace-a-decision](../../trace-a-decision/SKILL.md).
- **prototype** needs a cheap concrete artifact to react to; see [test-a-prototype](../../test-a-prototype/SKILL.md).
- **discuss** is a decision the user makes; ask in plain text with a recommended default.
- **task** is manual work that unblocks a decision (provisioning access, moving data so its shape can be seen). Its answer records what was done and the facts later tickets depend on.
