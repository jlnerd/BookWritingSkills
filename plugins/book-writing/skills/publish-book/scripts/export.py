#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6", "weasyprint>=66", "epubcheck>=5"]
# ///
"""Make the final files once the whole book is signed off. Needs pandoc.

    uv run export.py epub [--cover cover.jpg]
    uv run export.py pdf  [--size 6x9]

Run it from the repository's root. Files go to book/export/.
"""

from __future__ import annotations

import argparse
import html
import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from book import BOOK, CHAPTERS, BookError, heading, report, run, settings, split  # noqa: E402

OUT = BOOK / "export"
PRINT = """
@page { size: %(w)sin %(h)sin; margin: .75in .6in .8in; }
@page :left { margin-right: .85in; @bottom-left { content: counter(page); font-size: 9pt; } }
@page :right { margin-left: .85in; @bottom-right { content: counter(page); font-size: 9pt; } }
@page front { @bottom-left { content: none } @bottom-right { content: none } }
@page :blank { @bottom-left { content: none } @bottom-right { content: none } }
html { font: 10.5pt/1.45 Literata, 'Source Serif 4', 'DejaVu Serif', Georgia, serif; }
body { margin: 0; hyphens: auto; }
.front { page: front; }
.title { break-after: right; text-align: center; padding-top: 2.4in; }
.title h1 { font-size: 26pt; line-height: 1.15; margin: 0 0 .3in; }
nav ol { list-style: none; padding: 0; }
nav a { color: inherit; text-decoration: none; }
nav a::after { content: leader(' . ') target-counter(attr(href), page); }
nav .part { margin-top: 1em; font-weight: bold; }
.chapter { break-before: right; }
.chapter > h1 { font-size: 20pt; line-height: 1.2; margin: 1.1in 0 .5in; string-set: none; }
.chapter > .byline { font-style: italic; text-indent: 0; margin: -.35in 0 .4in; }
.chapter > .part { margin: 0; font-size: 10pt; }
h1, h2, h3 { break-after: avoid; hyphens: none; }
p { margin: 0; text-align: justify; orphans: 2; widows: 2; }
p + p { text-indent: 1.4em; }
.art { text-indent: 0; break-after: avoid; }
.label { text-indent: 0; font-size: 8pt; font-style: italic; }
img, table, pre, blockquote { max-width: 100%%; break-inside: avoid; margin: 1em 0; }
"""


def ready() -> tuple[dict, list[tuple[str, dict, str]]]:
    info = settings()
    if info.get("status") != "final":
        raise BookError("the book is still a draft. Make these files after the whole-book review, "
                        "when book/book.yml says `status: final`")
    report([])
    chapters = [(p.stem, *split(p)) for p in sorted(CHAPTERS.glob("*.md"))]
    OUT.mkdir(parents=True, exist_ok=True)
    return info, chapters


def without_title(text: str, title: str) -> str:
    """Drop a leading `# Title`, which the export adds itself."""
    return re.sub(rf"\A#\s+{re.escape(title)}\s*\n", "", text).strip()


def picture(info: dict, meta: dict) -> tuple[str, str, str] | None:
    """The chapter picture as (path under docs/public, description, AI label)."""
    cover = meta.get("cover")
    if not cover:
        return None
    return (cover["src"].lstrip("/"), " ".join(str(cover.get("alt", "")).split()),
            info.get("picture_label") or "An AI-made illustration.")


def pandoc(text: str, *options: str) -> str:
    # raw_html is off so that a stray < in the prose stays text.
    result = subprocess.run(
        ["pandoc", "-f", "markdown-raw_html-raw_tex-implicit_figures+smart", *options], input=text, text=True,
        capture_output=True)
    if result.returncode:
        raise BookError(f"pandoc failed: {result.stderr.strip()}")
    return result.stdout


def epub(cover: Path | None) -> Path:
    info, chapters = ready()
    parts, last = [], None
    for stem, meta, text in chapters:
        if meta.get("part") and meta["part"] != last:
            last = meta["part"]
            parts.append(f"# {last}")
        title = heading(stem, meta["title"], meta)
        text = without_title(text, title)
        text = re.sub(r"^(#{2,5}) ", r"#\1 " if last else r"\1 ", text, flags=re.M)
        art = picture(info, meta)
        if art:
            src, alt, label = art
            alt = alt.replace("\\", "\\\\").replace('"', '\\"')
            text = f'![]({src}){{alt="{alt}"}}\n\n*{label}*\n\n{text}'
        parts.append(f"{'##' if last else '#'} {title}\n\n*by {info['author']}*\n\n{text}")
    data = {k: info[k] for k in ("title", "author", "description") if info.get(k)}
    data["lang"] = info.get("language", "en")
    if info.get("isbn"):
        data["identifier"] = [{"scheme": "ISBN-13", "text": str(info["isbn"])}]
    header = "---\n" + yaml.safe_dump(data, allow_unicode=True) + "---\n\n"
    target = OUT / "book.epub"
    options = ["-t", "epub3", "-o", str(target), "--toc", "--toc-depth=2",
               f"--split-level={2 if last else 1}", f"--resource-path={CHAPTERS}:docs/public"]
    default = Path("docs/public/cover.jpg")
    cover = cover or (default if default.exists() else None)
    if cover:
        options.append(f"--epub-cover-image={cover}")
    pandoc(header + "\n\n".join(parts), *options)

    from epubcheck import EpubCheck

    result = EpubCheck(str(target))
    problems = [f"{m.level}: {m.message}" for m in result.messages if m.level in {"ERROR", "FATAL"}]
    if not result.valid or problems:
        raise BookError("EPUBCheck found problems:\n" + "\n".join(problems[:20]))
    print(f"{target}: EPUBCheck passed")
    return target


def pdf(size: str) -> Path:
    info, chapters = ready()
    found = re.fullmatch(r"(\d+(?:\.\d+)?)x(\d+(?:\.\d+)?)", size)
    if not found:
        raise BookError("--size looks like 6x9, in inches")
    from weasyprint import HTML

    contents, pages, last = [], [], None
    for stem, meta, text in chapters:
        label_text = heading(stem, meta["title"], meta)
        title, part = html.escape(label_text), html.escape(str(meta.get("part") or ""))
        if part and part != last:
            contents.append(f'<li class="part">{part}</li>')
        contents.append(f'<li><a href="#c-{stem}">{title}</a></li>')
        label = f'<p class="part">{part}</p>' if part and part != last else ""
        prose = pandoc(without_title(text, label_text), "-t", "html5", f"--id-prefix={stem}-")
        prose = re.sub(r"<p>(<img [^>]*>)</p>", r'<p class="art">\1</p>', prose)
        art, top = picture(info, meta), ""
        if art:
            src, alt, note = art
            top = (f'<p class="art"><img src="../public/{html.escape(src)}" alt="{html.escape(alt)}"></p>'
                   f'<p class="label">{html.escape(note)}</p>')
        pages.append(f'<section class="chapter" id="c-{stem}">{label}<h1>{title}</h1><p class="byline">by {html.escape(info["author"])}</p>{top}{prose}</section>')
        last = part
    page = (f'<!doctype html><html lang="{info.get("language", "en")}"><head><meta charset="utf-8">'
            f'<title>{html.escape(info["title"])}</title><meta name="author" '
            f'content="{html.escape(info["author"])}"><style>'
            f'{PRINT % {"w": found[1], "h": found[2]}}</style></head><body>'
            f'<div class="front title"><h1>{html.escape(info["title"])}</h1>'
            f'<p style="text-align:center">{html.escape(info["author"])}</p></div>'
            f'<nav class="front"><h1>Contents</h1><ol>{"".join(contents)}</ol></nav>'
            f'{"".join(pages)}</body></html>')
    target = OUT / f"book-{size}.pdf"
    document = HTML(string=page, base_url=str(CHAPTERS.resolve()) + "/").render()
    document.write_pdf(target)
    print(f"{target}: {len(document.pages)} pages. Look at them before sending it to a printer")
    return target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("epub").add_argument("--cover", type=Path)
    sub.add_parser("pdf").add_argument("--size", default="6x9")
    args = parser.parse_args(argv)
    try:
        epub(args.cover) if args.command == "epub" else pdf(args.size)
    except (BookError, OSError, yaml.YAMLError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
