# Team roles

A role is a job on an agent team: a short card that says what the job takes in, what it hands over, what it never does and when it is done, plus the skills from this collection that the job uses. Give one agent one role, so each agent loads only the skills its work needs.

| Role | What it does | Skills |
| --- | --- | --- |
| [Lead](roles/lead.md) | Routes requests, writes the plan and the tickets, keeps the team unblocked and checks the result. | 15 |
| [Product manager](roles/product-manager.md) | Turns a goal into decisions, a specification and work items someone else can build. | 8 |
| [Builder](roles/builder.md) | Builds and fixes code in small, tested steps. | 12 |
| [Reviewer](roles/reviewer.md) | Reviews a change against its intent and its callers; finds what breaks. | 10 |
| [Tester](roles/tester.md) | Proves the user paths work on the running product, edge cases included. | 8 |
| [Designer](roles/designer.md) | Sets and applies an interface's look and feel, with motion. | 22 |
| [Art director](roles/art-director.md) | Owns the brand look across slides, print and screens. | 7 |
| [Writer](roles/writer.md) | Writes and edits prose people and agents read. | 10 |
| [Marketer](roles/marketer.md) | Plans and writes content that reaches and converts an audience. | 8 |
| [Strategist](roles/strategist.md) | Frames business decisions and their numbers. | 9 |
| [Analyst](roles/analyst.md) | Measures: data, models and markets, with reproducible numbers. | 5 |
| [Researcher](roles/researcher.md) | Finds and checks facts in code, notes, archives and public sources, and records them with their evidence. | 9 |
| [Hardware engineer](roles/hardware-engineer.md) | Reviews boards and debugs hardware with evidence from the real device. | 5 |
| [Video producer](roles/video-producer.md) | Plans, makes and reviews films and motion pieces. | 6 |

Every role also gets [Trace a decision](skills/trace-a-decision/SKILL.md) and [Plain language edit](skills/plain-language-edit/SKILL.md). The lists live in [roles.json](integrations/roles.json).

## Install a role

Run the helper from the checkout with Python 3.9 or later. It links each of the role's skills into the folder you name, and it stops without changing anything when an entry it did not make is already there.

```sh
python3 tools/roles.py list
python3 tools/roles.py show reviewer
python3 tools/roles.py install reviewer --profile "$HOME/agent-roles/reviewer"
python3 tools/roles.py status reviewer --profile "$HOME/agent-roles/reviewer"
python3 tools/roles.py uninstall reviewer --profile "$HOME/agent-roles/reviewer"
```

Give each agent its own folder. Installing two roles into one shared folder, such as `~/.claude/skills`, gives every session both roles' skills.

## Use a role in a host

- **Hermes Agent profile:** install the role into its own folder, then list that folder under `skills.external_dirs` in the profile's `config.yaml`. Hermes reads external folders read-only. Add the card's text to the profile's `SOUL.md`. Check with `hermes -p <profile> skills list`, which marks the role's skills as external.

  ```yaml
  skills:
    external_dirs:
      - ~/agent-roles/reviewer
  ```

- **Claude Code or Codex:** install the role into the folder the host reads (`~/.claude/skills`, `~/.agents/skills`, or a project's skill folder), and use the card as the instructions of a subagent or a separate session that does only that job.
- **Any other host:** copy the card into the agent's instructions and open each listed `SKILL.md` when its job comes up.

A card is a starting point. Add your own rules to the copy you install: the repositories the agent may change, the actions that need a person's approval, and where finished work goes.

## Check a role

Start a fresh session in that role and give it one task from its card's **Takes** line. The answer should stay inside the card: it hands over what **Gives** names, stops at **Done when**, and passes the rest to the role named under **Hands off to**.
