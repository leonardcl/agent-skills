"""List, show or install the skills of one team role, using the existing profile helper."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "integrations" / "roles.json").read_text())
ROLES = DATA["roles"]


def skills(role):
    return list(dict.fromkeys(DATA["common"] + ROLES[role]["skills"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["list", "show", "install", "status", "uninstall"])
    parser.add_argument("role", nargs="?", choices=list(ROLES))
    parser.add_argument("--profile", type=Path, help="skill discovery directory, or a folder of its own for one agent")
    args = parser.parse_args()
    if args.action == "list":
        for name, role in ROLES.items():
            print(f"{name:18} {role['summary']}")
        return
    if args.role is None:
        parser.error("name a role; `list` shows them")
    if args.action == "show":
        print((ROOT / "roles" / f"{args.role}.md").read_text().rstrip())
        print("\nSkills:", ", ".join(skills(args.role)))
        return
    if args.profile is None:
        parser.error("select a discovery directory with --profile")
    profile = args.profile.expanduser().resolve()
    if args.action == "install":
        profile.mkdir(parents=True, exist_ok=True)
        for name in skills(args.role):
            entry = profile / name
            if (entry.exists() or entry.is_symlink()) and not (entry.is_symlink() and entry.resolve() == ROOT / "skills" / name):
                parser.exit(1, f"Existing entry preserved: {entry}. Nothing was installed.\n")
    for name in skills(args.role):
        result = subprocess.run([sys.executable, ROOT / "tools/profile.py", args.action, "--profile", profile, name])
        if result.returncode:
            parser.exit(result.returncode)


if __name__ == "__main__":
    main()
