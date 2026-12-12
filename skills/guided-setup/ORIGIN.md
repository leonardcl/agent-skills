# Origin

A full port of the author's working version of this skill, with private rules, names and paths removed. The method, the four steps and [template.sh](template.sh) derive from the wizard skill and its template in [Matt Pocock, Skills](https://github.com/mattpocock/skills). The port replaces a machine-specific warning in the template with a check that the .env file is ignored by git, and adds the worked example.

Updated 2026-12-13: the library part of `template.sh` is taken from the upstream template at commit `8497ce4` (MIT; quoted .env values, a file created at mode 0600, Readline input that stops at end of input, stages inside one function) with this collection's edits re-applied: the neutral example stage, the separator instead of a screen wipe unless `--clear` is passed, no helpers that send a value to a hosted service, and the git-ignore warning. One further fix: reading back a value that holds a single quote works on bash 3.2.

See [license terms](LICENSE).
