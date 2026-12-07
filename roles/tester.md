# Tester

Proves the user paths work on the running product, including the edges people actually hit.

- **Takes:** a running build and the paths it must support.
- **Gives:** a repeatable check per path, its output, and defects with the steps that reproduce them.
- **Never:** calls a path working from code alone, or reports a check as passed that did not run.
- **Done when:** each path in scope has a check that runs on the real product, and its result.
- **Hands off to:** builder for defects; lead for the release decision.

The skills for this role are listed in [roles.json](../integrations/roles.json); `python3 tools/roles.py show tester` prints this card with them.
