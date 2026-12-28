#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Set up, check, build and publish a book that lives in a repository's docs/ folder.

    uv run book.py init --title "..." --author "..."   # create the files, never overwriting any
    uv run book.py check [01-slug ...]                 # problems a script can find
    uv run book.py build                               # the reading site
    uv run book.py publish                             # build, then push it to gh-pages

Run it from the repository's root.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

SITE = Path(__file__).resolve().parent.parent / "assets" / "site"
CHAPTERS, BOOK = Path("docs/chapters"), Path("book")
PLACEHOLDER = re.compile(r"\[(?:Author|Verify):[^\]]*\]?|\bTODO\b|\bTKTK\b")
LINK = re.compile(r"(!?)\[[^\]]*\]\(<?([^)\s>]+)>?[^)]*\)")


class BookError(Exception):
    """Something the author or agent can fix."""


def run(*command: str, cwd: Path | None = None, **options) -> str:
    result = subprocess.run(command, cwd=cwd, text=True, capture_output=True, **options)
    if result.returncode:
        detail = (result.stderr or result.stdout).strip()[-1500:]
        raise BookError(f"{' '.join(command[:3])} failed:\n{detail}")
    return result.stdout.strip()


def settings() -> dict:
    path = BOOK / "book.yml"
    if not path.is_file():
        raise BookError("book/book.yml is missing. Run `book.py init` from the repository's root")
    return yaml.safe_load(path.read_text("utf-8")) or {}


def split(path: Path) -> tuple[dict, str]:
    text = path.read_text("utf-8").replace("\r\n", "\n")
    found = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    return ((yaml.safe_load(found[1]) or {}) if found else {},
            (text[found.end():] if found else text).strip())


def words(text: str) -> list[str]:
    return re.findall(r"[^\W_]+(?:['’][^\W_]+)*", text)


# --- init --------------------------------------------------------------------------

def init(title: str, author: str) -> None:
    if Path("docs/.vitepress").exists() and not (BOOK / "book.yml").exists():
        raise BookError("this repository already has a VitePress site. Add the book to it by hand "
                        "(see the publish-book skill), or use a separate repository")
    made = []
    for source in sorted(p for p in SITE.rglob("*") if p.is_file()):
        target = source.relative_to(SITE)
        if str(target) == ".gitignore" and target.exists():
            have = target.read_text().splitlines()
            extra = [x for x in source.read_text().splitlines() if x not in have]
            if extra:
                target.write_text("\n".join([*have, *extra]) + "\n")
                made.append(".gitignore (added lines)")
        elif not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            made.append(str(target))
    files = {
        BOOK / "book.yml": yaml.safe_dump(
            {"title": title, "author": author, "description": "", "kind": "", "status": "draft"},
            sort_keys=False, allow_unicode=True),
        BOOK / "reference.md": "# Reference\n\nWhat must stay true across chapters.\n",
        BOOK / "back-cover.md": f"# {title}\n\n*by {author}*\n",
    }
    for path, text in files.items():
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, "utf-8")
            made.append(str(path))
    CHAPTERS.mkdir(parents=True, exist_ok=True)
    print("\n".join(made) or "nothing to create")


def heading(stem: str, title: str, meta: dict | None = None) -> str:
    """The heading of a chapter everywhere it appears: `Chapter 2: Title`, numbered by file name.

    A closing coda marked `epilogue: true` is `Epilogue: Title`.
    """
    if (meta or {}).get("epilogue"):
        return f"Epilogue: {title}"
    number = re.match(r"(\d+)-", stem)
    return f"Chapter {int(number[1])}: {title}" if number else str(title)


def pictures_wanted() -> bool:
    return (BOOK / "book.yml").is_file() and settings().get("pictures", True) is not False


# --- check -------------------------------------------------------------------------

def avoided() -> list[str]:
    """Quoted phrases in the voice guide's Avoid section."""
    path = BOOK / "voice.md"
    if not path.is_file():
        return []
    found = re.search(r"^#+ Avoid\b.*?\n(.*?)(?=^#|\Z)", path.read_text("utf-8"), re.S | re.M)
    return re.findall(r"[\"“]([^\"”\n]{3,80})[\"”]", found[1]) if found else []


def check(names: list[str]) -> tuple[list[str], list[str]]:
    everything = sorted(CHAPTERS.glob("*.md"))
    chosen = [p for p in everything if not names or p.stem in names]
    missing = set(names) - {p.stem for p in chosen}
    if missing:
        raise BookError(f"no such chapter: {', '.join(sorted(missing))}")
    if not everything:
        raise BookError(f"no chapters in {CHAPTERS}")
    errors, warnings = [], []
    openings: dict[str, str] = {}
    numbers: dict[str, str] = {}
    phrases = avoided()
    for path in everything:
        meta, text = split(path)
        mine = path in chosen
        number = re.match(r"(\d+)-", path.name)
        if number and number[1] in numbers and mine:
            errors.append(f"{path.stem}: same number as {numbers[number[1]]}")
        elif number:
            numbers[number[1]] = path.stem
        elif mine:
            errors.append(f"{path.stem}: the file name must start with a number, like 01-")
        prose = re.sub(r"^#.*$", "", text, flags=re.M)
        opening = " ".join(words(prose)[:3]).lower()
        if mine and opening and opening in openings:
            warnings.append(f"{path.stem}: opens with the same words as {openings[opening]}")
        openings.setdefault(opening, path.stem)
        if not mine:
            continue
        if not meta.get("title"):
            errors.append(f"{path.stem}: no title in the front matter")
        elif number:
            wanted = f"# {heading(path.stem, meta['title'], meta)}"
            if text.split("\n", 1)[0].strip() != wanted:
                errors.append(f"{path.stem}: the text must start with the heading “{wanted}”")
        if not words(prose):
            errors.append(f"{path.stem}: has no text")
        cover = meta.get("cover")
        if cover:
            src = str(cover.get("src") or "") if isinstance(cover, dict) else ""
            if not src.startswith("/") or not (Path("docs/public") / src[1:]).is_file():
                errors.append(f"{path.stem}: chapter picture not found: {src or cover}")
            elif not str(cover.get("alt") or "").strip():
                errors.append(f"{path.stem}: the chapter picture needs `alt` text")
        elif pictures_wanted():
            errors.append(f"{path.stem}: no `cover:` picture in the front matter "
                          "(or set `pictures: false` in book/book.yml)")
        for alt, target in re.findall(r"!\[([^\]]*)\]\(<?([^)\s>]+)", text):
            if not alt.strip():
                errors.append(f"{path.stem}: image without a description: {target}")
            if target.lower().endswith(".svg") and (path.parent / target).is_file():
                try:
                    ET.parse(path.parent / target)
                except ET.ParseError as error:
                    errors.append(f"{path.stem}: broken SVG {target}: {error}")
        for line, content in enumerate(text.splitlines(), 1):
            for hit in PLACEHOLDER.finditer(content):
                errors.append(f"{path.stem}: placeholder left: {hit[0][:70]}")
            for image, target in LINK.findall(content):
                if re.match(r"[a-z][a-z0-9+.-]*:|#", target, re.I):
                    continue
                target = target.split("#")[0]
                place = (Path("docs/public") / target[1:] if target.startswith("/")
                         else path.parent / target)
                options = [place, place.with_name(place.name + ".md"),
                           Path("docs") / (target.lstrip("/") + ".md")]
                if not any(p.is_file() for p in options):
                    errors.append(f"{path.stem}: {'image' if image else 'link'} not found: {target}")
        for phrase in phrases:
            count = len(re.findall(rf"(?<!\w){re.escape(phrase)}(?!\w)", text, re.I))
            if count:
                warnings.append(f"{path.stem}: uses “{phrase}” {count}×, which the voice guide avoids")
        goal, length = meta.get("target_words"), len(words(prose))
        if goal and not 0.6 * goal <= length <= 1.4 * goal:
            warnings.append(f"{path.stem}: {length} words, target {goal}")
    return errors, warnings


def report(names: list[str]) -> None:
    errors, warnings = check(names)
    for line in warnings:
        print(f"warning: {line}")
    if errors:
        raise BookError("\n".join(errors))
    print("ok")


# --- build and publish -------------------------------------------------------------

def base() -> str:
    url = run("git", "remote", "get-url", "origin")
    return f"/{re.sub(r'[.]git$', '', url.rstrip('/')).rsplit('/', 1)[-1]}/"


def published() -> bool:
    return bool(run("git", "ls-remote", "--heads", "origin", "gh-pages"))


def recordings(fetch: bool) -> None:
    """Gather audio: what is already published, then anything newly recorded here."""
    target = Path("docs/public/audio")
    if fetch and published():
        run("git", "fetch", "-q", "origin", "gh-pages")
        if run("git", "ls-tree", "--name-only", "FETCH_HEAD", "audio"):
            with tempfile.TemporaryDirectory() as tmp:
                run("git", "archive", "-o", f"{tmp}/a.tar", "FETCH_HEAD", "audio")
                shutil.unpack_archive(f"{tmp}/a.tar", tmp)
                shutil.copytree(f"{tmp}/audio", target, dirs_exist_ok=True)
    kept = {p.stem for p in CHAPTERS.glob("*.md")}
    if (BOOK / "back-cover.md").is_file():
        kept.add("back-cover")  # the title page's recording
    for source in (BOOK / "audio/out").glob("*.*"):
        if source.is_file() and source.stem in kept and source.suffix in {".mp3", ".json", ".txt"}:
            target.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target / source.name)
    for old in target.glob("*") if target.is_dir() else ():
        if old.stem not in kept:
            old.unlink()


def build(site_base: str, fetch: bool = False) -> Path:
    import os

    settings()
    report([])
    recordings(fetch)
    if not Path("node_modules/vitepress").is_dir():
        run("npm", "ci" if Path("package-lock.json").is_file() else "install", "--no-fund",
            "--no-audit")
    run("npm", "run", "docs:build", env={**os.environ, "VITEPRESS_BASE": site_base})
    dist = Path("docs/.vitepress/dist")
    print(f"built {dist} for {site_base}")
    return dist


def publish(site_base: str | None) -> None:
    if settings().get("public_site") is not True:
        raise BookError("the author has not agreed to a public site. Ask, then set "
                        "`public_site: true` in book/book.yml")
    if run("git", "status", "--porcelain", "--untracked-files=no"):
        raise BookError("commit or stash your changes first, so the site matches a commit")
    run("git", "fetch", "-q", "origin")
    main = run("git", "rev-parse", "--abbrev-ref", "origin/HEAD").split("/", 1)[-1]
    head = run("git", "rev-parse", "HEAD")
    if head != run("git", "rev-parse", f"origin/{main}"):
        raise BookError(f"publish from the merged {main} branch, not from {head[:7]}")
    dist = build(site_base or base(), fetch=True)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "site"
        if published():
            run("git", "fetch", "-q", "origin", "gh-pages")
            run("git", "worktree", "add", "-q", "--detach", str(work), "FETCH_HEAD")
        else:
            run("git", "worktree", "add", "-q", "--detach", str(work), "HEAD")
            run("git", "checkout", "-q", "--orphan", f"gh-pages-{head[:7]}", cwd=work)
        try:
            run("git", "rm", "-rfq", "--ignore-unmatch", ".", cwd=work)
            shutil.copytree(dist, work, dirs_exist_ok=True)
            (work / ".nojekyll").touch()
            run("git", "add", "-A", "-f", cwd=work)
            if not run("git", "status", "--porcelain", cwd=work):
                print("already up to date")
                return
            run("git", "commit", "-qm", f"Publish site built from {main} {head[:7]}", cwd=work)
            run("git", "push", "-q", "origin", "HEAD:refs/heads/gh-pages", cwd=work)
        finally:
            run("git", "worktree", "remove", "--force", str(work))
            subprocess.run(["git", "branch", "-qD", f"gh-pages-{head[:7]}"], capture_output=True)
    print("pushed to gh-pages. Open the live page and check it: a push is not proof")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    start = sub.add_parser("init")
    start.add_argument("--title", required=True)
    start.add_argument("--author", required=True)
    sub.add_parser("check").add_argument("chapters", nargs="*")
    for name in ("build", "publish"):
        sub.add_parser(name).add_argument("--base", help="site base, such as /my-book/")
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            init(args.title, args.author)
        elif args.command == "check":
            report(args.chapters)
        elif args.command == "build":
            build(args.base or "/")
        else:
            publish(args.base)
    except (BookError, OSError, yaml.YAMLError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
