#!/usr/bin/env python3
"""Refresh _data/github_stars.json from the repositories the site links to.

The site used to ask api.github.com for a star count in every visitor's
browser. A directory page links to a hundred-odd repositories, GitHub allows
60 unauthenticated requests per hour per IP, so most first-time visitors got
"--" for everything past the sixtieth card.

Star counts are build data now. This script writes one snapshot file that the
templates render, so a page load costs the API nothing.

Sources, in order of preference:

  GITHUB_TOKEN set  -> api.github.com, 5000 requests/hour, authoritative.
  no token          -> ungh.cc, a cached public mirror of the same numbers,
                       so a laptop build never burns the anonymous quota.

A repository that cannot be read keeps whatever value the file already has,
so a partial run never blanks a count. Run it by hand after adding content:

    python3 scripts/fetch_stars.py
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "_data" / "github_stars.json"
COLLECTIONS = ("_skills", "_mcp_servers", "_agent_files")
USER_AGENT = "yoprompts-star-snapshot (+https://f9xr.org/yoprompts/)"
WORKERS = 6


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fields = {}
    for line in text[3:end].splitlines():
        match = re.match(r"^(repo_url|title)\s*:\s*(.+?)\s*$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip("\"'")
    return fields


def normalize(url: str) -> str:
    path = re.sub(r"^https?://(www\.)?github\.com/", "", url.strip())
    path = re.sub(r"\.git$", "", path).strip("/")
    parts = [part for part in path.split("/") if part]
    if len(parts) < 2:
        return ""
    return f"{parts[0]}/{parts[1]}"


def collect_repos() -> list[str]:
    repos = set()
    for folder in COLLECTIONS:
        directory = ROOT / folder
        if not directory.is_dir():
            continue
        for path in directory.glob("*.md"):
            repo = normalize(front_matter(path).get("repo_url", ""))
            if repo:
                repos.add(repo)
    return sorted(repos)


def get_json(url: str, token: str | None) -> dict | None:
    request = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": USER_AGENT,
    })
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        if error.code in (403, 429):
            raise RuntimeError("rate limited") from error
        return None
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def lookup(repo: str, token: str | None) -> int | None:
    if token:
        data = get_json(f"https://api.github.com/repos/{repo}", token)
        if isinstance(data, dict) and isinstance(data.get("stargazers_count"), int):
            return data["stargazers_count"]
        return None
    data = get_json(f"https://ungh.cc/repos/{repo}", None)
    if isinstance(data, dict):
        repo_data = data.get("repo")
        if isinstance(repo_data, dict) and isinstance(repo_data.get("stars"), int):
            return repo_data["stars"]
    return None


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or None
    repos = collect_repos()
    if not repos:
        print("No repositories found in front matter.", file=sys.stderr)
        return 1

    existing = {}
    if DATA_FILE.exists():
        try:
            existing = json.loads(DATA_FILE.read_text(encoding="utf-8")).get("stars", {})
        except (json.JSONDecodeError, OSError):
            existing = {}

    stars = {}
    failed = []
    limited = False

    def work(repo: str) -> tuple[str, int | None]:
        nonlocal limited
        if limited:
            return repo, None
        try:
            value = lookup(repo, token)
        except RuntimeError:
            limited = True
            return repo, None
        return repo, value

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for repo, value in pool.map(work, repos):
            if value is None:
                failed.append(repo)
                if repo in existing:
                    stars[repo] = existing[repo]
            else:
                stars[repo] = value
            time.sleep(0.02)

    if not stars:
        print("Every lookup failed; leaving the snapshot untouched.", file=sys.stderr)
        return 1

    payload = {
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "api.github.com" if token else "ungh.cc",
        "count": len(stars),
        "stars": dict(sorted(stars.items())),
    }
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print(f"Wrote {len(stars)} repositories to {DATA_FILE.relative_to(ROOT)}")
    if failed:
        kept = sum(1 for repo in failed if repo in existing)
        print(f"  {len(failed)} lookup(s) failed, {kept} kept their previous value.")
    if limited:
        print("  Rate limited: rerun later, or set GITHUB_TOKEN.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
