#!/usr/bin/env python3
"""Regenerate all-urls.txt, llms.txt and llms-full.txt from a finished Jekyll build.

None of the three files is produced by Jekyll: all-urls.txt is in `exclude`,
while llms.txt and llms-full.txt are served as static files. That made them easy
to forget, so they drifted from the site whenever prompts or skills were added.
This script reads the build in `_site` and rewrites all three from what the site
actually publishes.

- all-urls.txt: every published page, one URL per line.
- llms.txt: the index agents read first, one line per entry.
- llms-full.txt: the same entries, each with the readable text of its page, so
  an agent can read the whole library without crawling the site.

The DESIGN.md and AGENTS.md bodies are not in the build: the pages load them
from GitHub in the browser. A normal run fetches them and caches them in
`_cache/agent_files.json`; `--check` reads that cache and never opens a socket,
so CI needs no network. The cached text is a snapshot, so a refresh run is what
picks up an upstream edit.

Usage (after `bundle exec jekyll build`):

    python3 scripts/refresh_inventories.py            # rewrite the three files
    python3 scripts/refresh_inventories.py --check    # fail if they are stale

`--check` is what runs in CI. It exits 1 and prints the first differences when
a tracked file no longer matches the build, so a forgotten regeneration fails
the build instead of shipping a stale inventory.
"""

from __future__ import annotations

import argparse
import base64
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD_DIR = os.path.join(ROOT, "_site")
ALL_URLS = os.path.join(ROOT, "all-urls.txt")
LLMS_TXT = os.path.join(ROOT, "llms.txt")
LLMS_FULL = os.path.join(ROOT, "llms-full.txt")
# Snapshot of the agent-file bodies, which the pages fetch from GitHub. Written
# by a normal run so `--check` can rebuild llms-full.txt without a network.
CACHE = os.path.join(ROOT, "_cache", "agent_files.json")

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
        if tag == "pre" and "data-repo-url" in values:
            # The agent-file page with no bundled body: its text is fetched in
            # the browser, so the build only holds a "Fetching from GitHub..."
            # placeholder. The real file comes from the cache instead.
            self.skip_tag, self.skip_depth = tag, 1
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


# The agent-file page carries what it needs to fetch its body in data
# attributes on the placeholder <pre>, so the built page is enough and no YAML
# parsing is needed.
SKILL_CONTENT = re.compile(r'<pre\b[^>]*\bid="skill-md-content"[^>]*>')
HTML_ATTR = re.compile(r'([a-z-]+)="([^"]*)"')


def agent_file_source(path: str) -> dict[str, str] | None:
    """Return where an agent-file page loads its body from, or None.

    None means the build already contains the file text (a page with
    `file_content` in its front matter), so there is nothing to fetch.
    """
    with open(path, encoding="utf-8") as handle:
        page = handle.read()
    found = SKILL_CONTENT.search(page)
    if not found:
        return None
    attrs = dict(HTML_ATTR.findall(found.group(0)))
    repo_url = html.unescape(attrs.get("data-repo-url", ""))
    if not repo_url:
        return None
    return {
        "repo_url": repo_url,
        "branch": html.unescape(attrs.get("data-repo-branch", "")) or "main",
        "source_file": html.unescape(attrs.get("data-source-file", "")) or "AGENTS.md",
    }


def github_location(repo_url: str, branch: str, source_file: str) -> tuple[str, str, str, str] | None:
    """Return (owner, repo, branch, path) for a GitHub URL, following tree links.

    Same reading of `repo_url` as _layouts/agent-file.html, so the cached text
    is the file the page would have loaded.
    """
    rest = re.sub(r"^https?://github\.com/", "", repo_url).removesuffix(".git")
    parts = [part for part in rest.split("/") if part]
    if len(parts) < 2:
        return None
    owner, repo = parts[0], parts[1]
    subpath = ""
    if len(parts) > 3 and parts[2] == "tree":
        branch = parts[3]
        subpath = "/".join(parts[4:])
    return owner, repo, branch, (subpath + "/" + source_file).lstrip("/")


def http_text(url: str) -> str | None:
    """Return the body of a GET request, or None when it cannot be read."""
    request = urllib.request.Request(
        url, headers={"User-Agent": "yoprompts-inventory"}
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.read().decode("utf-8", "replace")
    except (urllib.error.URLError, OSError, ValueError):
        return None


def fetch_agent_file(owner: str, repo: str, branch: str, file_path: str) -> str | None:
    """Fetch one file from GitHub, raw first and the contents API second."""
    quoted = urllib.parse.quote(file_path)
    raw = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{quoted}"
    text = http_text(raw)
    if text:
        return text
    payload = http_text(f"https://api.github.com/repos/{owner}/{repo}/contents/{quoted}")
    if not payload:
        return None
    try:
        data = json.loads(payload)
    except json.JSONDecodeError:
        return None
    if not isinstance(data, dict) or data.get("encoding") != "base64":
        return None
    content = data.get("content")
    if not isinstance(content, str) or not content:
        return None
    return base64.b64decode(content).decode("utf-8", "replace")


def load_agent_cache() -> dict:
    """Return the cached agent-file snapshot, keys are page slugs."""
    try:
        with open(CACHE, encoding="utf-8") as handle:
            data = json.load(handle)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print(f"{CACHE}: not valid JSON, ignoring the cache", file=sys.stderr)
        return {}
    files = data.get("files") if isinstance(data, dict) else None
    return files if isinstance(files, dict) else {}


def collect_agent_files(
    pages: dict[str, str], allow_network: bool
) -> dict[str, tuple[str, str]]:
    """Return slug -> (file name, text) for agent-file pages with a remote body.

    Only a normal run fetches: `--check` runs on every push and has to work
    without a network, so it reads the committed snapshot in `_cache` and stays
    silent about upstream edits until someone refreshes the cache.
    """
    prefix = "agent-files/"
    stored = load_agent_cache()
    texts: dict[str, tuple[str, str]] = {}
    missing: list[str] = []
    fresh: dict[str, dict] = {}
    changed = False

    for rel in sorted(pages):
        if not rel.startswith(prefix) or "/" in rel[len(prefix):]:
            continue
        source = agent_file_source(pages[rel])
        if source is None:
            continue
        slug = rel[len(prefix):]
        basename = source["source_file"].rsplit("/", 1)[-1]
        key = f"{source['repo_url']} {source['branch']} {source['source_file']}"
        cached = stored.get(slug) if isinstance(stored.get(slug), dict) else {}
        text = None

        if allow_network:
            location = github_location(source["repo_url"], source["branch"], source["source_file"])
            if location:
                text = fetch_agent_file(*location)
            if text:
                text = text.replace("\r\n", "\n").strip("\n") + "\n"
                if cached.get("text") != text or cached.get("source") != key:
                    changed = True
                fresh[slug] = {"source": key, "text": text}
                print(f"{os.path.relpath(CACHE, ROOT)}: fetched {slug}")
            else:
                print(
                    f"{os.path.relpath(CACHE, ROOT)}: could not fetch {slug}, using the cached copy",
                    file=sys.stderr,
                )

        if text is None:
            text = cached.get("text") if isinstance(cached.get("text"), str) else None
        if text:
            texts[slug] = (basename, text)
            if slug not in fresh:
                fresh[slug] = dict(cached, source=cached.get("source", key))
        else:
            missing.append(slug)

    if allow_network and (changed or set(fresh) != set(stored)):
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        with open(CACHE, "w", encoding="utf-8", newline="\n") as handle:
            json.dump({"files": fresh}, handle, indent=1, sort_keys=True)
            handle.write("\n")
        print(f"{os.path.relpath(CACHE, ROOT)}: rewritten ({len(fresh)} files)")

    if missing:
        print(
            f"{os.path.relpath(CACHE, ROOT)}: no text for {len(missing)} agent file(s): "
            + ", ".join(missing),
            file=sys.stderr,
        )
    return texts


def render_all_urls(pages: dict[str, str], base: str) -> str:
    urls = []
    for rel in pages:
        if rel == TAGS_DIR or rel.startswith(TAGS_DIR + "/"):
            continue
        urls.append(f"{base}/{rel}/" if rel else f"{base}/")
    return "\n".join(sorted(urls)) + "\n"


def section_entries(
    pages: dict[str, str], base: str, heading: str, directory: str,
    excluded: set[str],
) -> list[tuple[str, str, str, str, str]]:
    """Return (title, url, description, file, path) per page, sorted by title.

    Shared by llms.txt and llms-full.txt so the two always list the same
    entries in the same order; only the rendering differs. The last item is the
    page's project-relative path, which llms-full.txt uses to find its agent
    file body.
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
        entries.append((meta[0], f"{base}/{rel}/", meta[1], path, rel))
    if not entries:
        raise SystemExit(f"no pages found for the {heading} section")
    entries.sort(key=lambda entry: entry[0].lower())
    return entries


def render_llms(pages: dict[str, str], base: str) -> str:
    blocks = [llms_header(base)]
    for heading, directory, excluded in SECTIONS:
        entries = section_entries(pages, base, heading, directory, excluded)
        lines = [f"## {heading}", ""]
        lines += [f"- [{title}]({url}): {desc}" for title, url, desc, *_ in entries]
        blocks.append("\n".join(lines) + "\n")
    return "\n".join(blocks)


def render_llms_full(pages: dict[str, str], base: str, agent_files: dict[str, tuple[str, str]]) -> str:
    blocks = [llms_full_header(base)]
    for heading, directory, excluded in SECTIONS:
        entries = section_entries(pages, base, heading, directory, excluded)
        chunks = [f"## {heading}"]
        for title, url, desc, path, rel in entries:
            body = page_text(path)
            # The agent-file bodies are fetched in the browser, so print the
            # cached copy under its own heading to keep it apart from the page
            # prose above it. The page already has a heading named after the
            # file, hence the different wording here.
            agent = agent_files.get(rel[len(directory) + 1:])
            if agent:
                body += f"\n\n#### The {agent[0]} file\n\n{fenced(agent[1]).strip(chr(10))}"
            chunks.append(f"### {title}\n{url}\n\n> {desc}\n\n{body}")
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

    pages = page_dirs(args.build_dir)
    base = read_site_base()
    agent_files = collect_agent_files(pages, allow_network=not args.check)
    outputs = [
        (ALL_URLS, render_all_urls(pages, base)),
        (LLMS_TXT, render_llms(pages, base)),
        (LLMS_FULL, render_llms_full(pages, base, agent_files)),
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
