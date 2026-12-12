# Skill mechanics

What changes when the document is a skill: frontmatter, the invocation choice, the Codex metadata, dependency phrasing, the file layout, and the first fix when a skill fails to fire. Everything else about writing it is in the [main skill](../SKILL.md).

## Invocation

One axis splits every skill: who can reach it.

| | Model-invoked (default) | User-invoked |
|---|---|---|
| Who fires it | the agent, another skill, or the human typing its name | only the human typing `/name` (Claude Code) or `$name` (Codex) |
| Frontmatter | `name` and `description` only | add `disable-model-invocation: true` |
| `agents/openai.yaml` | `interface` block only | add `policy.allow_implicit_invocation: false` and an `interface.default_prompt` mentioning `$name` |
| Description | model-facing: situation, 4 to 8 triggers, one negative | human-facing one-line summary, no trigger list |
| Cost | permanent context load (the description is always loaded) | zero context load, cognitive load on the human |

Keep the two harness flags in sync: a skill is user-invoked in both harnesses or in neither. The test for staying model-invoked: could the agent usefully reach for this on its own, or must another skill reach it? Reuse is the reason to extract a skill, not the test. If it only ever fires by hand, make it user-invoked and pay no context load.

Model invocation always includes user reach; a description only adds agent discovery and never removes the human's.

Shared reference that two user-invoked skills both need can live in neither, since nothing but the human can fire either. Put it in a plain file both can point at by path.

## Splitting by invocation

Split off a model-invoked skill when you have a distinct leading word that should trigger it on its own (a word you actually use in prompts), or when another skill must reach it. The new description is permanent context load, so the independent reach has to be worth it.

## Router skills

A router names the other skills and when to reach for each, so the human has one skill to remember instead of many ([task-routing](../../task-routing/SKILL.md) is a small one). A model-invoked router can fire model-invoked skills. A user-invoked router can invoke model-invoked skills but can only name user-invoked ones: they have no model-facing description, so nothing but the human reaches them.

## Codex metadata

Codex reads `agents/openai.yaml` beside `SKILL.md`; Claude Code ignores it, so carrying it costs nothing there:

```yaml
interface:
  display_name: "Title Case Name"
  short_description: "Hand-written, 25 to 64 characters"
  default_prompt: "Run $name on ..."   # user-invoked skills only
policy:
  allow_implicit_invocation: false     # user-invoked skills only
```

`short_description` is written by hand for the skill picker; it is not the first sentence of the description.

## Dependencies

An operative step that needs another skill says exactly `invoke the <name> skill (read ../<name>/SKILL.md)`. Claude Code fires it through its native skill invocation; Codex reads that file, or the user types `$name`. Never name a harness's tool. Use one skill per invocation line; a step that needs two skills writes two lines.

This works only for model-invoked targets. A user-invoked skill cannot be reached by any other skill; phrase it as a label for the human: "tell the user to run /name or $name".

Router prose and catalogues that list skills for a human are not invoking anything; plain names are fine there.

Reading a doc for vocabulary is a one-line prose pointer, not a skill invocation. Only the active discipline a skill encodes is that skill.

## Layout

One shared tree that both Claude Code and Codex read:

```
<skills>/<name>/SKILL.md            source of truth
<skills>/<name>/agents/openai.yaml  Codex metadata
<skills>/<name>/references/*.md     optional, reached by relative path
<skills>/<name>/scripts/*           optional, POSIX sh, bash 3.2 or Python 3 stdlib, executable
.claude/skills/<name> -> <skills>/<name>   symlink for Claude Code discovery
```

Put `<skills>` where your Codex version discovers repository skills (see its skill guide), and link each skill into `.claude/skills/` so Claude Code finds the same files. `name` in the frontmatter equals the directory name.

Two small scripts pay for themselves: one that creates or refreshes every symlink, and a lint that checks the frontmatter, `openai.yaml`, the paired invocation flags, the symlinks, em dashes and the forbidden tokens from [portability](portability.md). Most such lints do not check that referenced paths exist or that scripts are executable; check those by hand.

## When a skill fails to fire

Tune the description first. Lead with the situation, add the trigger phrases the user actually typed, and end with the negative that separates it from its neighbour. Restructure the body only when the description is already sharp. A skill that fires when it should not gets the same fix in the other direction: collapse synonym triggers and add the negative.
