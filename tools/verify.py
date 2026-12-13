"""Validate the release layout, local links and executable examples in scratch."""
import argparse
import ast
import json
import os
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


def guided_setup(scratch):
    """The wizard refuses an unsafe ENV_FILE before its first prompt and leaves tracked bytes alone."""
    template = (SKILLS / "guided-setup/template.sh").read_text()
    lib = scratch / "wizard-lib.sh"
    lib.write_text(template[:template.index("\n# STAGES:")] + "\n")
    env = {k: v for k, v in os.environ.items() if k not in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")

    def git(repo, *args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args],
                              cwd=repo, env=env, check=True, capture_output=True, text=True).stdout

    def wizard(cwd, name, expected, extra=None, script='ask_secret K Paste; write_env K "$K"'):
        proc = subprocess.run(["bash", "-c", 'source "$1"; ' + script, "sh", lib],
                              cwd=cwd, env={**env, **(extra or {}), "ENV_FILE": str(name)}, input="synthetic\n",
                              capture_output=True, text=True)
        out = proc.stdout + proc.stderr
        require(proc.returncode == expected, f"guided-setup ENV_FILE={name!r} {extra or script}: exit {proc.returncode}\n{out}")
        require(expected == 0 or "Paste" not in out, f"guided-setup ENV_FILE={name!r} prompted before refusing\n{out}")

    repo = scratch / "wizard-repo"
    repo.mkdir()
    git(repo, "init", "-q")
    (repo / "SECRET.env").write_text("OLD=one\n")
    git(repo, "add", "SECRET.env")
    (repo / ".gitignore").write_text("secret.env\n.env2\n.env3\n.env\n")
    # A case variant of a tracked file, a name ending in a line feed and a leading colon are refused.
    for name in ("secret.env", ".env2\n", ":.env3"):
        wizard(repo, name, 1)
    require((repo / "SECRET.env").read_text() == "OLD=one\n", "guided-setup changed a tracked file")
    require(sorted(p.name for p in repo.iterdir()) == [".git", ".gitignore", "SECRET.env"], "guided-setup left a file")
    wizard(repo, ".env", 0)
    require((repo / ".env").read_text() == "K='synthetic'\n", "guided-setup did not write the ignored .env")
    # A git error (here a malformed config) is a refusal, never permission to write.
    (repo / "tracked.env").write_text("OLD=1\n")
    git(repo, "add", "tracked.env")
    with open(repo / ".git/config", "a") as config:
        config.write("[unclosed\n")
    wizard(repo, "tracked.env", 1)
    require((repo / "tracked.env").read_text() == "OLD=1\n", "guided-setup wrote a tracked file after a git error")
    plain = scratch / "wizard-plain"
    plain.mkdir()
    wizard(plain, ".env", 0)
    # A CRLF line (a Windows editor) still decodes, so Enter keeps the saved value.
    (plain / ".env").write_bytes(b"K='synthetic'\r\n")
    proc = subprocess.run(["bash", "-c", 'source "$1"; ask_secret K Paste; write_env K "$K"', "sh", lib],
                          cwd=plain, env={**env, "ENV_FILE": ".env"}, input="\n", capture_output=True, text=True)
    require(proc.returncode == 0, f"guided-setup CRLF rerun: exit {proc.returncode}\n{proc.stdout}{proc.stderr}")
    require((plain / ".env").read_text() == "K='synthetic'\n", "guided-setup lost a CRLF value on Enter: %r" % (plain / ".env").read_text())

    # A work tree whose git directory is a separate folder stages beside the file, so it refuses until git ignores
    # .env-wizard.*. Every other refusal is checked after that, so the staging rule cannot hide a missing guard.
    tree, gitdir = scratch / "wizard work tree", scratch / "wizard separate git dir"
    tree.mkdir()
    git(tree, "init", "-q", "--separate-git-dir", gitdir)
    git(tree, "config", "core.ignorecase", "true")  # as on macOS and Windows, wherever this runs
    (tree / "tracked.env").write_text("OLD=one\n")
    git(tree, "add", "tracked.env")
    (tree / ".gitignore").write_text("*.env\n.env\n")
    wizard(tree, tree / ".env", 1)
    with open(tree / ".gitignore", "a") as ignore:
        ignore.write(".env-wizard.*\n")
    for name in (tree / ".env", "a.ENV"):
        wizard(tree, name, 0)
    require((tree / ".env").read_text() == "K='synthetic'\n", "guided-setup did not write beside a separate git dir")
    for name in ("tracked.env", "other"):
        wizard(tree, name, 1)
    for extra in ({"GIT_DIR": str(gitdir)}, {"GIT_DIR": ""}, {"GIT_WORK_TREE": str(tree)},
                  {"GIT_INDEX_FILE": str(gitdir / "index")}):
        wizard(tree, "x.env", 1, extra)
    for answer in ("return 128", "echo /path-does-not-exist", "return 0"):
        stub = 'git() { if [[ "$4" = --absolute-git-dir ]]; then %s; else command git "$@"; fi; }; ' % answer
        wizard(tree, "x.env", 1, script=stub + 'ask_secret K Paste; write_env K "$K"')
    stub = 'git() { if [[ "$3 $4" = "ls-files -z" ]]; then return 128; else command git "$@"; fi; }; '
    wizard(tree, "x.env", 1, script=stub + 'ask_secret K Paste; write_env K "$K"')  # a failed listing refuses
    git(tree, "config", "core.ignorecase", "false")
    wizard(tree, "b.ENV", 1)
    git(tree, "config", "core.ignorecase", "true")
    if os.geteuid() != 0:  # root writes through 0555
        readonly = tree / "readonly"
        readonly.mkdir()
        (readonly / ".env").write_text("OLD=yes\n")
        readonly.chmod(0o555)
        try:
            for name in ("readonly/.env", "readonly/custom.env"):
                wizard(tree, name, 1)
        finally:
            readonly.chmod(0o755)
        require((readonly / ".env").read_text() == "OLD=yes\n", "guided-setup replaced a file in a read-only folder")
    # Git folds letter case for ASCII only: a non-ASCII name is refused, and an ASCII case variant still is.
    for tracked in ("\u00c9COLE.env", "TEST.env"):
        (tree / tracked).write_text("OLD=one\n")
        git(tree, "add", "-f", "--", tracked)
        wizard(tree, tracked.lower(), 1)
        git(tree, "add", "-u", "--", tracked)
        require(git(tree, "show", ":" + tracked) == "OLD=one\n", f"guided-setup let git stage a new {tracked}")
    wizard(tree, "e\u0301cole.env", 1)
    wizard(tree, ".env", 1)  # a tracked non-ASCII name in the folder may fold onto any name there
    require(not list(gitdir.glob(".env-wizard.*")), "guided-setup left a staging file in the git directory")

    # An ASCII name can be the same file as a tracked non-ASCII one (U+017F long s, U+212A Kelvin, U+FB00 ff).
    for tracked, name in (("\u017fecret.env", "secret.env"), ("\u212a.env", "K.env"), ("\ufb00.env", "ff.env")):
        alias = scratch / f"wizard-alias-{name}"
        alias.mkdir()
        git(alias, "init", "-q")
        (alias / tracked).write_text("OLD=one\n")
        git(alias, "add", "--", tracked)
        (alias / ".gitignore").write_text("*.env\n")
        wizard(alias, name, 1)
        git(alias, "add", "-u", "--", tracked)
        require(git(alias, "show", ":" + tracked) == "OLD=one\n", f"guided-setup let git stage {tracked!r}")
    ascii_only = scratch / "wizard-ascii-only"
    (ascii_only / "docs").mkdir(parents=True)
    git(ascii_only, "init", "-q")
    (ascii_only / "README.md").write_text("x\n")
    (ascii_only / "docs/\u017f.md").write_text("x\n")
    git(ascii_only, "add", "--", "README.md", "docs/\u017f.md")
    (ascii_only / ".gitignore").write_text("*.env\n")
    wizard(ascii_only, "secret.env", 0)  # only ASCII names are tracked in this folder

    # An outer repository can track a file the inner one ignores: more than one repository is refused.
    outer = scratch / "wizard-outer"
    (outer / "app").mkdir(parents=True)
    git(outer, "init", "-q")
    (outer / "app/.env").write_text("OLD=one\n")
    git(outer, "add", "app/.env")
    git(outer / "app", "init", "-q")
    (outer / "app/.gitignore").write_text(".env\n")
    wizard(outer, "app/.env", 1)
    git(outer, "add", "-u", "--", "app/.env")
    require(git(outer, "show", ":app/.env") == "OLD=one\n", "guided-setup let an outer repository stage app/.env")

    # A separate git directory inside another work tree: an interrupted save leaves nothing that repository lists.
    storage, project = scratch / "wizard-storage", scratch / "wizard-project"
    storage.mkdir()
    project.mkdir()
    git(storage, "init", "-q")
    git(project, "init", "-q", "--separate-git-dir", storage / "metadata")
    (project / ".gitignore").write_text(".env\n")
    (project / ".env").write_text("OLD=yes\n")
    wizard(project, ".env", 1, script='mv() { kill -KILL $$; }; write_env K synthetic')
    require((project / ".env").read_text() == "OLD=yes\n", "guided-setup changed .env before refusing")
    require("env-wizard" not in git(storage, "status", "--short", "-uall"), "guided-setup staged inside another work tree")

    # A linked work tree beside the main one stages in .git/worktrees/ and writes. One inside the main work tree
    # is refused: its own index differs, and the main index can track the same path.
    main = scratch / "wizard-main"
    main.mkdir()
    git(main, "init", "-q")
    (main / ".gitignore").write_text(".worktrees/\n")
    git(main, "add", ".gitignore")
    git(main, "commit", "-qm", "init")
    linked, inside = scratch / "wizard-linked", main / ".worktrees/inside"
    for tree_path in (linked, inside):
        git(main, "worktree", "add", "-q", "--detach", tree_path)
        (tree_path / ".gitignore").write_text(".env\n")
    wizard(linked, ".env", 0)
    require((linked / ".env").read_text() == "K='synthetic'\n", "guided-setup did not write in a linked work tree")
    wizard(inside, ".env", 1)
    require(git(main, "status", "--short", "-uall") == "", "guided-setup left a file the main work tree lists")
    # The main index tracks release/.env before release becomes a linked work tree that ignores .env.
    release = main / "release"
    release.mkdir()
    (release / ".env").write_text("OLD=one\n")
    git(main, "add", "--", "release/.env")
    release.rename(scratch / "wizard-release-before")
    git(main, "worktree", "add", "-q", "--detach", release)
    (release / ".env").write_text("OLD=one\n")
    (release / ".gitignore").write_text(".env\n")
    for cwd, name in ((release, ".env"), (main, "release/.env")):
        wizard(cwd, name, 1)
    git(main, "add", "-u", "--", "release/.env")
    require(git(main, "show", ":release/.env") == "OLD=one\n", "guided-setup let the main index stage release/.env")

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
        require("8 findings" in slides, slides)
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
        guided_setup(scratch)
        count = "seven"
        if shutil.which("ffmpeg") and shutil.which("ffprobe"):
            film = run(python, SKILLS / "motion-edit-review/film_check.py", "--self-test")
            require("frame 60 of 123" in film, film)
            count = "eight"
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
