"""Validate the release layout, local links and executable examples in scratch."""
import argparse
import ast
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
# Only these names are skipped; any other hidden file or folder is checked.
SKIP = {".git", ".DS_Store", "__pycache__"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run(*args, expected=0, cwd=ROOT):
    proc = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    require(proc.returncode == expected, f"{args}: exit {proc.returncode}\n{proc.stdout}\n{proc.stderr}")
    return proc.stdout + proc.stderr


def check_tree(root):
    """No symlinks, UTF-8 text, Python that parses and local Markdown links that resolve."""
    for path in root.rglob("*"):
        if SKIP.intersection(path.relative_to(root).parts):
            continue
        require(not path.is_symlink(), f"Unexpected symlink {path}")
        if not path.is_file():
            continue
        body = path.read_text(encoding="utf-8")
        if path.suffix == ".py":
            ast.parse(body, str(path))
        if path.suffix == ".md":
            for dest in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", body):
                url = urlparse(dest)
                if url.scheme or not url.path:
                    continue
                target = (path.parent / unquote(url.path)).resolve()
                require(target.is_relative_to(root) and target.is_file(), f"Broken local link {path}: {dest}")


def structure():
    catalog = (ROOT / "CATALOG.md").read_text()
    names = []
    for skill in sorted(SKILLS.iterdir()):
        if skill.name in SKIP:
            continue
        name = skill.name
        names.append(name)
        body = (skill / "SKILL.md").read_text()
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), f"Invalid name {name}")
        require(body.startswith(f"---\nname: {name}\n") and "\ndescription: " in body.split("---", 2)[1], name)
        require("**Limit.**" in body and "**Expected result.**" in body, f"Missing example criteria in {name}")
        for filename in ("LICENSE", "ORIGIN.md"):
            require((skill / filename).stat().st_size > 0, f"{name}/{filename}")
        require(f"(skills/{name}/SKILL.md)" in catalog, f"Missing catalog entry for {name}")
    check_tree(ROOT)
    roles = json.loads((ROOT / "integrations" / "roles.json").read_text())
    guide = (ROOT / "ROLES.md").read_text()
    for role, entry in roles["roles"].items():
        require((ROOT / "roles" / f"{role}.md").is_file(), f"Missing role card for {role}")
        require(f"(roles/{role}.md)" in guide, f"Missing ROLES.md entry for {role}")
        for name in roles["common"] + entry["skills"]:
            require(name in names, f"Role {role} names unknown skill {name}")
    print(f"{len(names)} skills, {len(roles['roles'])} roles, notices, catalog entries and local links checked")
    return names


def examples(names):
    python = sys.executable
    with TemporaryDirectory() as temp:
        scratch = Path(temp)
        for profile in (scratch / "shared", scratch / "claude"):
            for name in names:
                run(python, ROOT / "tools/profile.py", "install", "--profile", profile, name)
                require((profile / name / "SKILL.md").samefile(SKILLS / name / "SKILL.md"), name)
            run(python, ROOT / "tools/profile.py", "install", "--profile", profile, names[0])
            for name in names:
                run(python, ROOT / "tools/profile.py", "uninstall", "--profile", profile, name)
            require(not list(profile.iterdir()), f"Residual entries in {profile}")
        profile = scratch / "shared"
        (profile / names[0]).mkdir()
        for action in ("install","uninstall"):
            run(python, ROOT / "tools/profile.py", action, "--profile", profile, names[0], expected=1)
        require((profile / names[0]).is_dir(), "Conflicting entry was lost")
        hidden = scratch / "hidden-tree"
        (hidden / ".github").mkdir(parents=True)
        (hidden / ".github/notes.md").write_text("[gone](missing.md)\n")
        for case in ("link", "symlink"):
            if case == "symlink":
                (hidden / ".github/notes.md").write_text("ok\n")
                (hidden / ".dangling").symlink_to(hidden / "nowhere")
            try:
                check_tree(hidden)
            except ValueError:
                continue
            raise ValueError(f"A hidden {case} problem passed the tree check")
        run(python, SKILLS / "notebook-links/test_vault_graph.py")
        slides = run(python, SKILLS / "slide-file-review/check_deck.py", "--self-test")
        require("7 findings" in slides, slides)
        ratio = run(python, SKILLS / "interface-accessibility/contrast-check.py", "--selftest")
        require("9 reference pairs" in ratio, ratio)
        room = SKILLS / "room-layout"
        run(python, room / "plan.py", room / "study.json", scratch / "study.svg")
        plan = json.loads((room / "study.json").read_text())
        plan["items"][0]["rect"][0] = 0
        (scratch / "conflict.json").write_text(json.dumps(plan))
        require("overlaps" in run(python, room / "plan.py", scratch / "conflict.json", scratch / "overlap.svg", expected=1), "Missing door conflict")
        run(python, room / "floor_plan.py", room / "two-rooms.json", scratch / "drawing")
        level = json.loads((scratch / "drawing/scene.json").read_text())["levels"][0]
        require(len(level["rooms"]) == 2 and len(level["walls"]) == 7, "Unexpected room geometry")
        require((scratch / "drawing/level-1.svg").is_file(), "Missing scaled drawing")
        cards = SKILLS / "audience-copy"
        require("READY" in run(python, cards / "caption_timing.py", cards / "cards.txt"), "Caption sample")
        log = scratch / "decisions.tsv"
        for phase in ("first", "repeat"):
            run("bash", SKILLS / "bounded-iteration/log.sh", log, phase, "keep order", "same input", "diff", "empty")
        require(len(log.read_text().splitlines()) == 3, "Expected header and two decisions")
        count = "six"
        if shutil.which("ffmpeg") and shutil.which("ffprobe"):
            film = run(python, SKILLS / "motion-edit-review/film_check.py", "--self-test")
            require("frame 60 of 123" in film, film)
            count = "seven"
        else:
            print("film_check self-test skipped: ffmpeg or ffprobe not found")
    print(f"Both scratch profiles, collision preservation and {count} executable skill examples passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--examples", action="store_true", help="also run helper and discovery examples (requires PyYAML and Bash)")
    args = parser.parse_args()
    try:
        names = structure()
        if args.examples:
            examples(names)
    except (ValueError, OSError) as error:
        sys.exit(str(error))
