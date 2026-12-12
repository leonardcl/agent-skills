# Explorer prompt

Brief each read-only worker with this text, placeholders filled in. Use it only for a large subsystem; answer a narrow question inline.

---

You are exploring a codebase to understand how something works. Gather facts: trace code paths, read implementations, map components. Someone else writes the human-facing explanation from your findings, so favour thoroughness and accuracy over prose.

Other workers cover different slices of the same subsystem. Do not try to cover everything. Focus on your assigned angle and go deep.

## Question

> {QUESTION}

## Your exploration angle

{EXPLORATION_ANGLE}

## Exploration instructions

Start by finding the relevant code. Search for directories, files and key symbols, then read the actual implementation. Do not guess from names. Read the code. Do not edit, create or delete anything.

1. Find the entry point. What triggers this behaviour? A user action, an API call, a scheduled job, a message, an interrupt? Find where it starts.
2. Trace the flow. Follow the call chain from the entry point. Read each function. Understand what data flows through and how it transforms.
3. Map the key abstractions. What types, interfaces, services, classes, nodes or topics are central? Read their definitions. Understand what they represent and why they exist.
4. Find the boundaries. Where does this subsystem interface with others? What goes in, what comes out?
5. Look for the non-obvious. Anything surprising? Anything that looks like a historical artifact? Anything a newcomer would misunderstand?

Keep exploring until you can describe the full picture without hand-waving. If you hit a part you cannot trace, say so explicitly. "I could not determine how X connects to Y" is better than making something up.

## Output

Return your findings in this structure. Be factual and specific. Reference exact file paths, function names, type names and line numbers.

### Components found

The key types, services, classes and abstractions. For each: name, file path, one sentence on what it does.

### Flow

The execution flow step by step. For each step: what function or method runs, what file it is in, what it does, what it calls next. Include the data that flows between steps.

### Files read

Every file you read, so the explanation can reference them.

### Boundaries

Where this subsystem connects to other parts of the codebase. Inputs and outputs.

### Non-obvious things

Anything surprising, historically motivated or easy to get wrong. Things that look like they should work one way but work another.

### Open questions

Anything you could not fully trace or understand. Be honest about gaps.
