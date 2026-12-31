#!/usr/bin/env python3
"""Regenerate all-urls.txt, llms.txt and llms-full.txt from a finished Jekyll build.

None of the three files is produced by Jekyll: all-urls.txt is in `exclude`,
while llms.txt and llms-full.txt are served as static files. That made them easy
to forget, so they drifted from the site whenever prompts or skills were added.
This script reads the build in `_site` and rewrites all three from what the site
actually publishes.

- all-urls.txt: every published page, one URL per line, excluding the tag hubs
  that the sitemap covers. It is a repository inventory only: `_config.yml`
  excludes it, so it never lands in `_site` and /all-urls.txt returns 404 on the
  live site. Use sitemap.xml for the public URL list.
- llms.txt: the index agents read first, one line per entry.
- llms-full.txt: the same entries, each with the readable text of its page, so
  an agent can read the whole library without crawling the site.

The DESIGN.md and AGENTS.md bodies live in `_data/agent_files/<slug>.yml`, so
Jekyll renders them into the pages and this script reads them from the same
build. A normal run refetches them from the publisher's repository first;
`--check` never opens a socket, so CI needs no network. A body is a snapshot,
so a refresh run is what picks up an upstream edit.

Usage (after `bundle exec jekyll build`):

    python3 scripts/refresh_inventories.py            # rewrite the three files
    python3 scripts/refresh_inventories.py --check    # fail if they are stale

`--check` is what runs in CI. It exits 1 and prints the first differences when
a tracked file no longer matches the build, so a forgotten regeneration fails
the build instead of shipping a stale inventory.
"""

from __future__ import annotations

import argparse
import html
import os
import re
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD_DIR = os.path.join(ROOT, "_site")
ALL_URLS = os.path.join(ROOT, "all-urls.txt")
LLMS_TXT = os.path.join(ROOT, "llms.txt")
LLMS_FULL = os.path.join(ROOT, "llms-full.txt")
# The agent-file bodies, one file per page slug. Jekyll reads them as
# `site.data.agent_files` and renders each into its page, so the text reaches
# both the site and llms-full.txt without a browser fetch.
DATA_DIR = os.path.join(ROOT, "_data", "agent_files")
# The agent-files collection. Its front matter says where each body comes from;
# reading that instead of the build keeps a refetch independent of how old the
# build is.
AGENT_DIR = os.path.join(ROOT, "_agent_files")

# The tag hub and its per-tag pages are deliberately left out of the URL
# inventory: they are generated from prompt tags and change on their own.
TAGS_DIR = "tags"

# Ordered sections of llms.txt and llms-full.txt: heading, collection
# directory, and the sub-hubs to leave out (category and tool pages are
# navigation, not entries, and have their own indexes).
SECTIONS = [
    ("Prompts", "prompts", {"category", "tool"}),
    ("AI agent skills", "ai-agent-skills", {"category"}),
    ("MCP servers", "mcp-server-index", set()),
    ("DESIGN.md & AGENTS.md files", "agent-files", set()),
]

OG_TITLE = re.compile(r'<meta property="og:title" content="(.*?)"')
DESCRIPTION = re.compile(r'<meta name="description" content="(.*?)"')

# Page furniture inside <main>: navigation, repeated metadata and controls.
# Removed before the text of a page goes into llms-full.txt, because it would
# be repeated on every one of several hundred entries without adding anything.
SKIP_TAGS = {
    "script", "style", "svg", "template", "iframe", "noscript", "form",
    "nav", "aside", "header", "footer", "button",
}
SKIP_IDS = {
    "related-title", "related-skills-title", "related-mcp-title",
    "related-category-title", "related-files-title",
    "project-meta-title",
    "use-cases-title", "features-title", "comments-title",
}
SKIP_CLASSES = {
    "page-head__header", "detail-side", "prompt-actions", "skill-actions",
    "detail-section__actions", "prompt-body-shell__bar", "related-grid",
    "author-box", "share-box", "comments-section", "archive__footer",
}
# Containers whose text is escaped markdown rather than rendered markup, like
# the prompt body itself. Fenced for the same reason.
VERBATIM_CLASSES = {"output-block"}
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr",
}
HEADINGS = {f"h{level}": level for level in range(1, 7)}
BLOCK_TAGS = {
    "p", "div", "section", "article", "ul", "ol", "blockquote", "details",
    "summary", "table", "thead", "tbody", "tr", "figure", "figcaption",
    "dl", "dt", "dd", "pre", "li",
}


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
- [For AI agents]({base}/for-agents/): point an agent at the library and let it choose the resource a task needs.
- [Agent catalog]({base}/agent-catalog.json): every item with title, summary, tags, category and install data, generated from the build.
- [Agent guide]({base}/agent-guide.txt): the selection protocol and fetch order as plain text.
- [Full text]({base}/llms-full.txt): this whole library in one file, every entry here with the readable text of its page.
- [All prompts]({base}/prompts/): searchable and filterable index of the whole library.
- [AI agent skills]({base}/ai-agent-skills/): installable skills that extend what an AI agent can do.
- [MCP servers]({base}/mcp-server-index/): Model Context Protocol servers that connect agents to tools and data.
- [Agent files]({base}/agent-files/): DESIGN.md and AGENTS.md files published by real projects, with licences.
- [Categories]({base}/categories/): browse by the job a prompt does.
- [Prompting basics]({base}/resources/#prompting-basics): the five techniques that fix most bad output.
"""


def llms_full_header(base: str) -> str:
    """Return the intro for llms-full.txt.

    The entry list is identical to llms.txt, so this only has to explain the
    difference: same order, same entries, page text included.
    """
    return f"""\
# YoPrompts: full text

> The whole library in one file. Every entry in {base}/llms.txt appears here in
> the same order, with the readable text of its page underneath, so an agent
> can read the library without crawling the site.

Generated from the build by `scripts/refresh_inventories.py`. Do not edit by
hand: run the script after `bundle exec jekyll build` and commit the result.

Headings inside an entry start at level four, so `##` is always a section and
`###` is always an entry. The DESIGN.md and AGENTS.md bodies were fetched from
GitHub when this file was generated, so they are a snapshot of the publisher's
file rather than a live copy. Anything else behind a script is still missing.
"""


def yaml_scalar(text: str, key: str) -> str:
    """Read a single-line `key: value` scalar without needing a YAML parser."""
    found = re.search(rf'^{key}:[ \t]*"?([^"\n]+?)"?[ \t]*$', text, re.M)
    return found.group(1) if found else ""


def read_site_base() -> str:
    """Join `url` and `baseurl` from _config.yml."""
    with open(os.path.join(ROOT, "_config.yml"), encoding="utf-8") as handle:
        config = handle.read()
    url = yaml_scalar(config, "url")
    if not url:
        raise SystemExit("_config.yml is missing a `url:` value")
    return (url.rstrip("/") + yaml_scalar(config, "baseurl").rstrip("/")).rstrip("/")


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
    keeps out of the index. Both are excluded from the inventories.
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


class PageText(HTMLParser):
    """Collect readable text from the body of a built page.

    Only the pieces that carry the page's own words are kept. Everything in
    SKIP_TAGS, SKIP_IDS and SKIP_CLASSES is page furniture that repeats across
    entries or duplicates the title and URL already printed above the text.
    """

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[tuple[bool, str]] = []
        self.verbatim_tag: str | None = None
        self.verbatim_depth = 0
        self.verbatim_text: list[str] = []
        self.skip_tag: str | None = None
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if self.skip_tag:
            if tag == self.skip_tag:
                self.skip_depth += 1
            return
        if tag in VOID_TAGS:
            if tag == "br":
                self.parts.append((False, "\n"))
            return
        values = dict(attrs)
        classes = set(values.get("class", "").split())
        if (
            tag in SKIP_TAGS
            or values.get("aria-labelledby") in SKIP_IDS
            or classes & SKIP_CLASSES
        ):
            self.skip_tag, self.skip_depth = tag, 1
            return
        if self.verbatim_tag:
            if tag == self.verbatim_tag:
                self.verbatim_depth += 1
            return
        if tag == "pre" or classes & VERBATIM_CLASSES:
            self.verbatim_tag, self.verbatim_depth = tag, 1
            self.verbatim_text = []
            return
        if tag in HEADINGS:
            # Two levels deeper than the page, so a heading in the text of an
            # entry can never be mistaken for an entry or a section heading.
            self.parts.append((False, "\n\n" + "#" * min(6, HEADINGS[tag] + 2) + " "))
        elif tag == "li":
            self.parts.append((False, "\n- "))
        elif tag in ("td", "th"):
            self.parts.append((False, " | "))
        elif tag in BLOCK_TAGS:
            self.parts.append((False, "\n\n"))

    def handle_endtag(self, tag):
        if self.skip_tag:
            if tag == self.skip_tag:
                self.skip_depth -= 1
                if not self.skip_depth:
                    self.skip_tag = None
            return
        if self.verbatim_tag:
            if tag == self.verbatim_tag:
                self.verbatim_depth -= 1
                if not self.verbatim_depth:
                    self.parts.append((True, fenced("".join(self.verbatim_text))))
                    self.verbatim_tag = None
            return
        if tag in HEADINGS:
            self.parts.append((False, "\n\n"))
        elif tag == "li":
            self.parts.append((False, "\n"))
        elif tag in BLOCK_TAGS:
            self.parts.append((False, "\n\n"))

    def handle_data(self, data):
        if self.skip_tag:
            return
        if self.verbatim_tag:
            self.verbatim_text.append(data)
            return
        self.parts.append((False, data))


def fenced(text: str) -> str:
    """Return text as a fenced block long enough to hold its own backticks.

    Prompt bodies and SKILL.md are preformatted: fencing them keeps their
    indentation and line breaks and stops their markdown headings from reading
    like headings of this file.
    """
    text = text.strip("\n")
    if not text:
        return ""
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"\n\n{fence}\n{text}\n{fence}"


def page_text(path: str) -> str:
    """Return the readable body text of a built page, furniture removed.

    Fenced blocks keep their own indentation and line breaks, every other line
    is collapsed to single spaces.
    """
    with open(path, encoding="utf-8") as handle:
        page = handle.read()
    opening = re.search(r"<main\b[^>]*>", page)
    if not opening:
        raise SystemExit(f"{path}: no <main> element to read text from")
    body = page[opening.end(): page.rfind("</main>")]

    parser = PageText()
    parser.feed(body)
    parser.close()

    # Adjacent pieces are joined before lines are split, so a prefix written by
    # one start tag ("## ", "- ") stays on the same line as the text that
    # follows it in the next piece.
    merged: list[tuple[bool, str]] = []
    for is_pre, chunk in parser.parts:
        if merged and merged[-1][0] == is_pre:
            merged[-1] = (is_pre, merged[-1][1] + chunk)
        else:
            merged.append((is_pre, chunk))

    lines: list[str] = []
    for is_pre, chunk in merged:
        for line in chunk.splitlines():
            line = line.rstrip() if is_pre else " ".join(line.split())
            lines.append(line)

    text: list[str] = []
    for line in lines:
        if line or (text and text[-1]):
            text.append(line)
    return "\n".join(text).strip()


FRONT_MATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.S)


def agent_source(slug: str) -> dict[str, str] | None:
    """Return where an agent file's body comes from, or None if it names no repo."""
    with open(os.path.join(AGENT_DIR, f"{slug}.md"), encoding="utf-8") as handle:
        match = FRONT_MATTER.match(handle.read())
    block = match.group(1) if match else ""
    repo_url = yaml_scalar(block, "repo_url")
    if not repo_url:
        return None
    return {
        "repo_url": repo_url,
        "branch": yaml_scalar(block, "repo_branch") or "main",
        "source_file": yaml_scalar(block, "source_file") or "AGENTS.md",
    }


def fetch_agent_file(source: dict[str, str]) -> str | None:
    """Return the publisher's copy of an agent file, or None if it cannot be read.

    Resolves `repo_url` the way _layouts/agent-file.html builds its GitHub link,
    then takes the file from raw.githubusercontent: no token and no API quota.
    """
    rest = re.sub(r"^https?://github\.com/", "", source["repo_url"]).removesuffix(".git")
    parts = [part for part in rest.split("/") if part]
    if len(parts) < 2:
        return None
    owner, repo, branch = parts[0], parts[1], source["branch"]
    subpath = ""
    if len(parts) > 3 and parts[2] == "tree":
        branch = parts[3]
        subpath = "/".join(parts[4:])
    path = urllib.parse.quote("/".join(filter(None, [subpath, source["source_file"]])))
    request = urllib.request.Request(
        f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{path}",
        headers={"User-Agent": "yoprompts-inventory"},
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            text = response.read().decode("utf-8", "replace")
    except OSError:
        return None
    return text.replace("\r\n", "\n").strip("\n") + "\n"


def agent_data_path(slug: str) -> str:
    return os.path.join(DATA_DIR, f"{slug}.yml")


def read_agent_body(slug: str) -> str | None:
    """Return the stored body of an agent file, or None if it has none.

    write_agent_body puts the whole file in one `text: |2` block indented two
    spaces, so reading it back is a dedent, not a YAML parse.
    """
    try:
        with open(agent_data_path(slug), encoding="utf-8") as handle:
            stored = handle.read()
    except FileNotFoundError:
        return None
    _header, marker, block = stored.partition("\ntext: |2\n")
    if not marker:
        raise SystemExit(f"{agent_data_path(slug)}: missing a `text: |2` block")
    return "\n".join(line.removeprefix("  ") for line in block.splitlines()) + "\n"


def write_agent_body(slug: str, text: str) -> None:
    indented = "\n".join("  " + line if line else "" for line in text.rstrip("\n").split("\n"))
    with open(agent_data_path(slug), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(
            "# Fetched from the publisher's repository by\n"
            "# scripts/refresh_inventories.py. Do not edit by hand.\n"
            # `|2` sets the indent explicitly, so a body that starts with a
            # space keeps it instead of shifting the whole block.
            "text: |2\n" + indented + "\n"
        )


def refresh_agent_files() -> list[str]:
    """Fetch every agent-file body into _data/agent_files and return the changed slugs.

    The pages render their body from that data, so a changed file only reaches
    the site, and llms-full.txt, after another build.
    """
    changed: list[str] = []
    for name in sorted(os.listdir(AGENT_DIR)):
        if not name.endswith(".md"):
            continue
        slug = name.removesuffix(".md")
        source = agent_source(slug)
        if source is None:
            continue
        text = fetch_agent_file(source)
        if text is None:
            print(f"_data/agent_files/{slug}.yml: could not fetch", file=sys.stderr)
            continue
        if text == read_agent_body(slug):
            continue
        write_agent_body(slug, text)
        changed.append(slug)
    return changed


def render_all_urls(pages: dict[str, str], base: str) -> str:
    urls = []
    for rel, path in pages.items():
        if rel == TAGS_DIR or rel.startswith(TAGS_DIR + "/"):
            continue
        # Redirect stubs and noindex pages are not part of the published
        # inventory; the sitemap leaves them out for the same reason.
        if extract_meta(path) is None:
            continue
        urls.append(f"{base}/{rel}/" if rel else f"{base}/")
    return "\n".join(sorted(urls)) + "\n"


def section_entries(
    pages: dict[str, str], base: str, heading: str, directory: str,
    excluded: set[str],
) -> list[tuple[str, str, str, str]]:
    """Return (title, url, description, file) per page, sorted by title.

    Shared by llms.txt and llms-full.txt so the two always list the same
    entries in the same order; only the rendering differs.
    """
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
        entries.append((meta[0], f"{base}/{rel}/", meta[1], path))
    if not entries:
        raise SystemExit(f"no pages found for the {heading} section")
    entries.sort(key=lambda entry: entry[0].lower())
    return entries


def render_llms(pages: dict[str, str], base: str) -> str:
    blocks = [llms_header(base)]
    for heading, directory, excluded in SECTIONS:
        entries = section_entries(pages, base, heading, directory, excluded)
        lines = [f"## {heading}", ""]
        lines += [f"- [{title}]({url}): {desc}" for title, url, desc, _path in entries]
        blocks.append("\n".join(lines) + "\n")
    return "\n".join(blocks)


def render_llms_full(pages: dict[str, str], base: str) -> str:
    blocks = [llms_full_header(base)]
    for heading, directory, excluded in SECTIONS:
        entries = section_entries(pages, base, heading, directory, excluded)
        chunks = [f"## {heading}"]
        for title, url, desc, path in entries:
            chunks.append(f"### {title}\n{url}\n\n> {desc}\n\n{page_text(path)}")
        blocks.append("\n\n".join(chunks) + "\n")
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

    # Refetch the agent-file bodies first: they are page data, so a changed one
    # reaches the build only with the next `jekyll build`. Stop rather than
    # write an inventory that build would contradict.
    if not args.check:
        changed = refresh_agent_files()
        if changed:
            print(
                f"_data/agent_files: updated {', '.join(changed)}\n"
                "Run `bundle exec jekyll build` again, then rerun this script.",
                file=sys.stderr,
            )
            return 1

    pages = page_dirs(args.build_dir)
    base = read_site_base()
    outputs = [
        (ALL_URLS, render_all_urls(pages, base)),
        (LLMS_TXT, render_llms(pages, base)),
        (LLMS_FULL, render_llms_full(pages, base)),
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
            "\nRun `python3 scripts/refresh_inventories.py` and commit the inventories.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
