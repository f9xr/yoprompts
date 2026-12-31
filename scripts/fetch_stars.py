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
so a partial run never blanks a count. A 404 is different: the repository does
not exist, so the script exits 1 and names every dead repo_url. CI runs it
before the build, which means a dead link fails the build instead of shipping
a page with no star count. Run it by hand after adding content:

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


class RepositoryMissing(Exception):
    """HTTP 404: the repository does not exist at this path."""


MISSING = object()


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
    # Drop a query or fragment first: check_site.py ignores them too, so the
    # two scripts always agree on the repository a URL names.
    path = url.strip().split("#")[0].split("?")[0]
    path = re.sub(r"^https?://(www\.)?github\.com/", "", path)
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
        if error.code == 404:
            raise RepositoryMissing(url) from error
        return None
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def lookup(repo: str, token: str | None) -> dict | None:
    """Return stars, forks, the last push time and the archived flag for one repository.

    Stars are the number every card renders. Forks, the push date and the
    archived flag feed the card and the Project panel on detail pages, which
    used to ask api.github.com from the browser for the same facts. Keeping
    them in the build snapshot means a page costs no API request. Only the
    tokened api.github.com call reports archived; ungh.cc leaves it unknown.
    """
    if token:
        data = get_json(f"https://api.github.com/repos/{repo}", token)
        if isinstance(data, dict) and isinstance(data.get("stargazers_count"), int):
            return {
                "stars": data["stargazers_count"],
                "forks": data.get("forks_count"),
                "pushed_at": data.get("pushed_at"),
                "archived": bool(data.get("archived")),
            }
        return None
    try:
        data = get_json(f"https://ungh.cc/repos/{repo}", None)
    except RepositoryMissing:
        # The mirror answers 404 for a repo it has not cached yet. Ask GitHub
        # once before calling the repo dead, or a correct site fails the build.
        data = get_json(f"https://api.github.com/repos/{repo}", None)
        if isinstance(data, dict) and isinstance(data.get("stargazers_count"), int):
            return {
                "stars": data["stargazers_count"],
                "forks": data.get("forks_count"),
                "pushed_at": data.get("pushed_at"),
                "archived": bool(data.get("archived")),
            }
        raise
    if isinstance(data, dict):
        repo_data = data.get("repo")
        if isinstance(repo_data, dict) and isinstance(repo_data.get("stars"), int):
            # ungh.cc does not report the archived flag. None means unknown,
            # so the caller keeps the last value from a tokened run.
            return {
                "stars": repo_data["stars"],
                "forks": repo_data.get("forks"),
                "pushed_at": repo_data.get("pushedAt"),
                "archived": None,
            }
    return None


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or None
    repos = collect_repos()
    if not repos:
        print("No repositories found in front matter.", file=sys.stderr)
        return 1

    existing_payload = {}
    if DATA_FILE.exists():
        try:
            existing_payload = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            existing_payload = {}
    existing = existing_payload.get("stars", {}) if isinstance(existing_payload, dict) else {}
    existing_meta = existing_payload.get("meta", {}) if isinstance(existing_payload, dict) else {}

    stars = {}
    meta = {}
    failed = []
    missing = []
    limited = False

    def work(repo: str) -> tuple[str, object]:
        nonlocal limited
        if limited:
            return repo, None
        try:
            value = lookup(repo, token)
        except RepositoryMissing:
            return repo, MISSING
        except RuntimeError:
            limited = True
            return repo, None
        return repo, value

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for repo, value in pool.map(work, repos):
            if value is None or value is MISSING:
                # Keep the old number either way: a dead repo should not also
                # blank the count of a card that is still linked.
                (missing if value is MISSING else failed).append(repo)
                if repo in existing:
                    stars[repo] = existing[repo]
                if repo in existing_meta:
                    meta[repo] = existing_meta[repo]
            else:
                stars[repo] = value["stars"]
                archived = value.get("archived")
                if archived is None:
                    archived = existing_meta.get(repo, {}).get("archived")
                meta[repo] = {
                    "forks": value.get("forks"),
                    "pushed_at": value.get("pushed_at"),
                    "archived": archived,
                }
            time.sleep(0.02)

    if not stars:
        print("Every lookup failed; leaving the snapshot untouched.", file=sys.stderr)
        return 1

    payload = {
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "api.github.com" if token else "ungh.cc",
        "count": len(stars),
        "stars": dict(sorted(stars.items())),
        "meta": dict(sorted(meta.items())),
    }
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print(f"Wrote {len(stars)} repositories to {DATA_FILE.relative_to(ROOT)}")
    if missing:
        print(f"{len(missing)} repo_url target(s) returned 404:", file=sys.stderr)
        for repo in missing:
            print(f"  {repo}", file=sys.stderr)
        print("Check each URL and fix or remove the ones that are wrong.", file=sys.stderr)
    if failed:
        kept = sum(1 for repo in failed if repo in existing)
        print(f"  {len(failed)} lookup(s) failed, {kept} kept their previous value.")
    if limited:
        print("  Rate limited: rerun later, or set GITHUB_TOKEN.", file=sys.stderr)
        return 1
    if missing:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
