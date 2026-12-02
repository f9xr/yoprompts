#!/usr/bin/env python3
"""Regenerate all-urls.txt and llms.txt from a finished Jekyll build.

Neither file is produced by Jekyll: all-urls.txt is in `exclude` and llms.txt
is served as a static file. That made both easy to forget, so they drifted from
the site whenever prompts or skills were added. This script reads the build in
`_site` and rewrites both from what the site actually publishes.

Usage (after `bundle exec jekyll build`):

    python3 scripts/refresh_inventories.py            # rewrite the two files
    python3 scripts/refresh_inventories.py --check    # fail if they are stale

`--check` is what runs in CI. It exits 1 and prints the first differences when
the tracked files no longer match the build, so a forgotten regeneration fails
the build instead of shipping a stale inventory.
"""

from __future__ import annotations

import argparse
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD_DIR = os.path.join(ROOT, "_site")
ALL_URLS = os.path.join(ROOT, "all-urls.txt")
LLMS_TXT = os.path.join(ROOT, "llms.txt")

# The tag hub and its per-tag pages are deliberately left out of the URL
# inventory: they are generated from prompt tags and change on their own.
TAGS_DIR = "tags"

# Ordered sections of llms.txt: heading, collection directory, and the
# sub-hubs to leave out (category and tool pages have their own indexes).
SECTIONS = [
    ("Prompts", "prompts", {"category", "tool"}),
    ("AI agent skills", "ai-agent-skills", {"category"}),
    ("MCP servers", "mcp-server-index", set()),
    ("DESIGN.md & AGENTS.md files", "agent-files", set()),
]

OG_TITLE = re.compile(r'<meta property="og:title" content="(.*?)"')
DESCRIPTION = re.compile(r'<meta name="description" content="(.*?)"')


def llms_header(base: str) -> str:
    """Return the fixed intro and Core links for llms.txt.

    Kept here rather than in the tracked file so llms.txt stays wholly
    generated: `--check` is then a plain whole-file comparison, and a rewrite
    cannot swallow a hand edit. Everything after the Core block comes from the
    build, so the only thing that needs maintaining by hand is this prose.
    """
    return f"""\
# YoPrompts

> Ready-made AI prompts by F9XR Team. Copy a prompt, paste it into ChatGPT,
> Claude, Gemini, or any tool that follows them, and get a better result than
> writing the request from scratch. Public, free to use, no login.

YoPrompts is a library of tested, ready-to-copy prompts. Each prompt page
documents the full prompt text, the category it belongs to, the AI models it
was checked against, a difficulty level, how to use it, tips for better
results, an example of the output shape, and an FAQ.

## Core

- [Resource catalog]({base}/catalog/): one directory for prompts, skills, MCP servers, and agent files, with prompt and skill category indexes.
- [All prompts]({base}/prompts/): searchable and filterable index of the whole library.
- [AI agent skills]({base}/ai-agent-skills/): installable skills that extend what an AI agent can do.
- [MCP servers]({base}/mcp-server-index/): Model Context Protocol servers that connect agents to tools and data.
- [Agent files]({base}/agent-files/): DESIGN.md and AGENTS.md files published by real projects, with licences.
- [Categories]({base}/categories/): browse by the job a prompt does.
- [Prompting basics]({base}/resources/#prompting-basics): the five techniques that fix most bad output.
"""


def read_site_base() -> str:
    """Join `url` and `baseurl` from _config.yml without needing a YAML parser."""
    with open(os.path.join(ROOT, "_config.yml"), encoding="utf-8") as handle:
        config = handle.read()

    def value(key: str) -> str:
        found = re.search(rf'^{key}:[ \t]*"?([^"\n]+?)"?[ \t]*$', config, re.M)
        return found.group(1) if found else ""

    url = value("url")
    if not url:
        raise SystemExit("_config.yml is missing a `url:` value")
    return (url.rstrip("/") + value("baseurl").rstrip("/")).rstrip("/")


def page_dirs(build_dir: str) -> dict[str, str]:
    """Map each built page's project-relative path (no trailing slash) to its file."""
    pages: dict[str, str] = {}
    for dirpath, _dirnames, filenames in os.walk(build_dir):
        if "index.html" not in filenames:
            continue
        rel = os.path.relpath(dirpath, build_dir).replace(os.sep, "/")
        pages["" if rel == "." else rel] = os.path.join(dirpath, "index.html")
    return pages


def extract_meta(path: str) -> tuple[str, str] | None:
    """Return (title, description) from the built page, or None if it is not an entry.

    Two signals are checked because they mean different things: a meta refresh
    is a URL that moved, and a noindex robots tag is a page the site deliberately
    keeps out of the index. Both are excluded from llms.txt.
    """
    with open(path, encoding="utf-8") as handle:
        page = handle.read()
    if 'http-equiv="refresh"' in page or 'name="robots" content="noindex' in page:
        return None
    title = OG_TITLE.search(page)
    desc = DESCRIPTION.search(page)
    if not title or not desc:
        raise SystemExit(f"{path}: missing og:title or meta description")
    clean = lambda text: " ".join(html.unescape(text).split())
    return clean(title.group(1)), clean(desc.group(1))


def render_all_urls(pages: dict[str, str], base: str) -> str:
    urls = []
    for rel in pages:
        if rel == TAGS_DIR or rel.startswith(TAGS_DIR + "/"):
            continue
        urls.append(f"{base}/{rel}/" if rel else f"{base}/")
    return "\n".join(sorted(urls)) + "\n"


def render_llms(pages: dict[str, str], base: str) -> str:
    blocks = [llms_header(base)]
    for heading, directory, excluded in SECTIONS:
        prefix = directory + "/"
        entries = []
        for rel, path in pages.items():
            if not rel.startswith(prefix):
                continue
            tail = rel[len(prefix):]
            if not tail or "/" in tail or tail in excluded:
                continue
            meta = extract_meta(path)
            if meta is None:
                continue  # moved URL or unlisted page, not a live entry
            title, desc = meta
            entries.append((title, f"{base}/{rel}/", desc))
        if not entries:
            raise SystemExit(f"no pages found for the {heading} section")
        entries.sort(key=lambda entry: entry[0].lower())
        lines = [f"## {heading}", ""]
        lines += [f"- [{title}]({url}): {desc}" for title, url, desc in entries]
        blocks.append("\n".join(lines) + "\n")
    return "\n".join(blocks)


def first_difference(tracked: str, generated: str) -> str:
    old = tracked.splitlines()
    new = generated.splitlines()
    for index, (was, now) in enumerate(zip(old, new), start=1):
        if was != now:
            return f"  line {index}\n    tracked:   {was}\n    generated: {now}"
    return f"  line counts differ: tracked {len(old)}, generated {len(new)}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="report drift instead of rewriting")
    parser.add_argument("--build-dir", default=BUILD_DIR, help="Jekyll output (default: _site)")
    args = parser.parse_args()

    if not os.path.isdir(args.build_dir):
        raise SystemExit(
            f"{args.build_dir} does not exist. Run `bundle exec jekyll build` first."
        )

    pages = page_dirs(args.build_dir)
    base = read_site_base()
    outputs = [
        (ALL_URLS, render_all_urls(pages, base)),
        (LLMS_TXT, render_llms(pages, base)),
    ]

    stale = []
    for path, generated in outputs:
        name = os.path.relpath(path, ROOT)
        try:
            with open(path, encoding="utf-8", newline="") as handle:
                tracked = handle.read().replace("\r\n", "\n")
        except FileNotFoundError:
            tracked = ""
        if tracked == generated:
            print(f"{name}: up to date")
            continue
        if args.check:
            stale.append(f"{name} is stale\n{first_difference(tracked, generated)}")
            continue
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(generated)
        print(f"{name}: rewritten ({len(generated.splitlines())} lines)")

    if stale:
        print("\n" + "\n".join(stale), file=sys.stderr)
        print(
            "\nRun `python3 scripts/refresh_inventories.py` and commit both files.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
