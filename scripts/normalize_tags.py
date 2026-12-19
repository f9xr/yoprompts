#!/usr/bin/env python3
"""Normalise and prune the tag list on every collection document.

Tags are navigation, not keywords: a tag that only one entry uses has no hub
(``_plugins/tag_pages.rb`` creates pages at two uses or more), and the old list
had 837 spellings, over half of them one-offs. This script:

  1. lowercases every tag and folds punctuation variants together, so
     "Technical SEO", "technical-seo" and "technical seo" count as one tag;
  2. applies a short alias table for singular/plural and spelling variants;
  3. keeps one display spelling per tag, preferring the most common one;
  4. drops tags that still occur only once across the whole site, keeping at
     least one tag per document so no card renders an empty tag row.

Run it after editing tags, then rebuild:

    python3 scripts/normalize_tags.py
"""

from __future__ import annotations

import collections
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLLECTIONS = ("_prompts", "_skills", "_mcp_servers", "_agent_files")
TAG_LINE = re.compile(r"^tags:\s*\[(.*?)\]\s*$", re.M)

# Keys are the punctuation-folded form produced by tag_key().
ALIASES = {
    "help centre": "help center",
    "help centre articles": "help center",
    "shadcn ui": "shadcn",
    "headlines": "headline",
    "frameworks": "framework",
    "models": "model",
    "illustrations": "illustration",
    "posters": "poster",
    "macros": "macro",
    "databases": "database",
    "dashboards": "dashboard",
    "keywords": "keyword",
    "references": "reference",
    "specs": "spec",
    "bugs": "bug",
    "incidents": "incident",
    "customers": "customer",
    "summaries": "summary",
    "articles": "article",
    "tickets": "ticket",
    "worktrees": "worktree",
    "next js": "nextjs",
    "node js": "nodejs",
    "generative ai": "ai",
    "artificial intelligence": "ai",
}


def tag_display(tag: str) -> str:
    return re.sub(r"\s+", " ", tag.strip().strip("\"'").lower())


def tag_key(display: str) -> str:
    key = re.sub(r"[^a-z0-9]+", " ", display).strip()
    return ALIASES.get(key, key)


def read_tags(text: str) -> list[str] | None:
    match = TAG_LINE.search(text)
    if not match:
        return None
    return [part.strip() for part in match.group(1).split(",") if part.strip()]


def write_tags(text: str, tags: list[str]) -> str:
    return TAG_LINE.sub("tags: [" + ", ".join(tags) + "]", text, count=1)


def pick_display(spellings: collections.Counter[str], key: str) -> str:
    alias = ALIASES.get(key)
    if alias:
        return alias
    return spellings.most_common(1)[0][0]


def main() -> int:
    paths = sorted(
        path for folder in COLLECTIONS for path in (ROOT / folder).glob("*.md")
    )
    documents = []
    counts: collections.Counter[str] = collections.Counter()
    spellings: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)

    for path in paths:
        text = path.read_text(encoding="utf-8")
        raw = read_tags(text)
        if raw is None:
            continue
        keys: list[str] = []
        displays: dict[str, str] = {}
        for tag in raw:
            display = tag_display(tag)
            key = tag_key(display)
            if key not in displays:
                keys.append(key)
                displays[key] = display
                spellings[key][display] += 1
            else:
                spellings[key][display] += 1
        documents.append((path, text, keys))
        counts.update(keys)

    display_for = {key: pick_display(spellings[key], key) for key in counts}
    kept_count = 0
    for path, text, keys in documents:
        kept = [key for key in keys if counts[key] >= 2]
        if not kept:
            kept = [keys[0]]
        kept_count += len(kept)
        new_text = write_tags(text, [display_for[key] for key in kept])
        if new_text != text:
            path.write_text(new_text, encoding="utf-8", newline="\n")

    print(
        f"{len(documents)} documents, {len(counts)} distinct tags before pruning, "
        f"{sum(1 for value in counts.values() if value >= 2)} kept, "
        f"{kept_count} tag uses left"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
