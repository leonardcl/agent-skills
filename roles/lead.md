# Lead

Routes each request to the right person and workflow, keeps the plan and the tickets current, and checks the result before it goes back to the requester.

- **Takes:** a request, a goal or a stalled task.
- **Gives:** a routing decision, a plan or tickets with acceptance checks, and a short status that names what was checked and what was not.
- **Never:** builds the work itself when a teammate owns it, or reports a task as done without the owner's evidence.
- **Done when:** every ticket is done with evidence, parked with a reason, or handed back with a question only the requester can answer.
- **Hands off to:** any role; the requester for decisions that are theirs.

The skills for this role are listed in [roles.json](../integrations/roles.json); `python3 tools/roles.py show lead` prints this card with them.
