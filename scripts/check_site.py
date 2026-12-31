"""Validate the built site: front matter integrity, internal links, headings,
duplicate ids, meta descriptions, JSON-LD, prompt required fields, the
related-link graph for both the MCP and prompt collections, that every
repository a page links to has a star count in the snapshot, and that every
desktop-bar entry also exists in the drawer at the same URL.

The SEO and accessibility checks used to live in scratch scripts outside the
repo. They run here now, on every page of the built site:

  SEO             one descriptive <title> up to 60 characters, a meta
                  description of 70 to 160 characters, one canonical URL under
                  the site base path, Open Graph and Twitter meta tags, and
                  sitemap.xml plus robots.txt, with every indexable page in
                  the sitemap.
  Accessibility   lang on <html>, image alt text, no skipped heading level,
                  link text or an aria-label, iframe titles, no positive
                  tabindex, and rel="noopener" on links that open a new tab.

Pages with a meta refresh are redirect stubs. They are skipped by these
checks, and noindex pages are not expected in the sitemap.

Run after `jekyll build`:

    python3 scripts/check_site.py _site            # fail on any related-link problem
    python3 scripts/check_site.py _site --report   # full list of prompts with no inbound link
    python3 scripts/check_site.py _site --network  # also verify upstream source URLs

`--network` is off by default so a normal build stays offline and fast. When
enabled it checks, for every entry in the four collections, that the declared
source URL resolves, that the file an entry reproduces exists at the source,
and that a branch named in `repo_url` or `repo_branch` is the repository's
default branch. That last one is what turns into a broken "View file on
GitHub" link and a page that cannot load its SKILL.md, because the layouts
default to `main` when the URL names no branch.

Default-branch lookups use ungh.cc unless GITHUB_TOKEN is set, the same
no-quota path as scripts/fetch_stars.py. File existence is checked against
raw.githubusercontent.com, which is not rate limited.

The star snapshot is checked without the network, so it runs on every build:
a repo_url with no entry in _data/github_stars.json would render a card with
no count. scripts/fetch_stars.py fails the same way when the repository itself
returns 404.
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from html.parser import HTMLParser

# AGENTS.md and DESIGN.md entries are editorial picks, not generated prose, so
# the fields the card, the meta row and the licence claim depend on are checked.
REQUIRED_AGENT_FILE_FIELDS = [
    'title', 'slug', 'file_type', 'date', 'excerpt', 'creator', 'license',
    'repo_url', 'source_file', 'tags', 'related_files',
]

REQUIRED_PROMPT_FIELDS = [
    'title', 'slug', 'category', 'category_label', 'difficulty', 'tools',
    'read_time', 'excerpt', 'prompt', 'workflow', 'art', 'how_to_use', 'tags',
    'faq',
]

BASEURL = '/yoprompts'

NETWORK_COLLECTIONS = ('_prompts', '_skills', '_mcp_servers', '_agent_files')
NETWORK_WORKERS = 8
NETWORK_TIMEOUT = 25
NETWORK_USER_AGENT = 'yoprompts-check-site (+https://f9xr.org/yoprompts/)'
GITHUB_URL = re.compile(r'^https?://(?:www\.)?github\.com/([^/]+)/([^/#?]+)(.*)$')

# Written by scripts/fetch_stars.py before the build, so every repository a
# page links to must be a key here. A missing key renders no star count.
STAR_SNAPSHOT = os.path.join('_data', 'github_stars.json')

# Canonical URLs and the sitemap must stay under this prefix.
SITE_URL = 'https://f9xr.org'
SEO_TITLE_MAX = 60
SEO_DESCRIPTION_MIN = 70
SEO_DESCRIPTION_MAX = 160
SEO_META_TAGS = ('og:title', 'og:description', 'og:url', 'og:image', 'og:type',
                 'twitter:card', 'twitter:title')


def read(path):
    with open(path, encoding='utf-8', errors='ignore') as handle:
        return handle.read()


def html_pages(root):
    for dirpath, _, names in os.walk(root):
        for name in names:
            if name.endswith('.html'):
                yield os.path.join(dirpath, name)


VOID_ELEMENTS = {
    'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
    'meta', 'param', 'source', 'track', 'wbr',
}


class NavLinks(HTMLParser):
    """Collect the bar's links and the drawer's links from one built page.

    The bar is a filtered view of the same nav data the drawer renders, so
    every bar entry (including dropdown children) must also appear in the
    drawer at the same URL. The panel's "All <section>" row is a shortcut to
    the section page rather than a drawer entry, and is skipped.
    """

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.bar = []
        self.drawer = []
        self.seen = set()
        self._scope = None
        self._depth = 0
        self._href = None
        self._classes = ()
        self._text = []

    def handle_starttag(self, tag, attrs):
        if tag in VOID_ELEMENTS:
            return

        attributes = dict(attrs)
        classes = (attributes.get('class') or '').split()

        if self._scope is None:
            # Matched on class alone, not tag. The drawer's wrapper became a
            # <nav> once already, and a tag test would have switched this
            # drift check off silently instead of failing.
            if 'nav-bar__links' in classes:
                scope = 'bar'
            elif 'nav-drawer' in classes:
                scope = 'drawer'
            else:
                return
            self._scope = scope
            self.seen.add(scope)
            return

        if tag == 'a':
            self._href = attributes.get('href') or ''
            self._classes = classes
            self._text = []
        self._depth += 1

    def handle_endtag(self, tag):
        if self._scope is None or tag in VOID_ELEMENTS:
            return

        if tag == 'a' and self._href is not None:
            text = ' '.join(''.join(self._text).split())
            if text and self._href:
                if self._scope == 'bar':
                    if 'nav-menu__link--all' not in self._classes:
                        self.bar.append((text, self._href))
                elif 'nav-link' in self._classes:
                    self.drawer.append((text, self._href))
            self._href = None
            self._text = []

        self._depth -= 1
        if self._depth < 0:
            self._scope = None
            self._depth = 0

    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data)


def nav_drift(html):
    """Return one description per bar entry missing from, or changed in, the drawer."""
    page = NavLinks()
    page.feed(html)

    if not page.seen:
        return []  # a page without the site nav, such as a redirect stub
    if page.seen == {'bar'}:
        return ['the desktop bar is present but the drawer is not']
    if page.seen == {'drawer'}:
        return ['the drawer is present but the desktop bar is not']
    if not page.bar or not page.drawer:
        return ['the nav is present but no links were found in %s'
                % ('both navs' if not page.bar and not page.drawer
                   else 'the desktop bar' if not page.bar else 'the drawer')]

    drawer_by_label = {}
    for text, href in page.drawer:
        drawer_by_label.setdefault(text, set()).add(href)

    problems = []
    for text, href in page.bar:
        hrefs = drawer_by_label.get(text)
        if hrefs and href in hrefs:
            continue
        if hrefs:
            problems.append('bar link %r points at %s but the drawer has %s'
                            % (text, href, ', '.join(sorted(hrefs))))
        else:
            problems.append('bar link %r is missing from the drawer' % text)
    return problems


def resolve(root, page, link):
    link = link.split('#')[0].split('?')[0]
    if not link:
        return True

    if link.startswith(BASEURL):
        target = os.path.join(root, link[len(BASEURL):].lstrip('/'))
    elif link.startswith('/') or re.match(r'^[a-z]+:', link):
        return True  # outside this site, or root-absolute without baseurl
    else:
        target = os.path.normpath(os.path.join(os.path.dirname(page), link))

    candidates = [target, os.path.join(target, 'index.html'), target.rstrip('/') + '.html']
    return any(os.path.exists(candidate) for candidate in candidates)


def front_matter(path):
    text = read(path)
    match = re.match(r'^---\r?\n(.*?)\r?\n---', text, re.S)
    return match.group(1) if match else None


def front_matter_list(fm, key):
    """Read a front matter list in either inline or block form.

    Both `related: [a, b]` and the indented `- a` form are valid YAML, so the
    checker accepts either rather than forcing one style on future entries.
    """
    inline = re.search(r'^%s:\s*\[(.*?)\]\s*$' % re.escape(key), fm, re.M)
    if inline:
        return [value.strip().strip('"\'')
                for value in inline.group(1).split(',')
                if value.strip().strip('"\'')]

    block = re.search(r'^%s:\s*\r?\n((?:[ \t]*-[ \t]*\S.*(?:\r?\n|$))+)' % re.escape(key), fm, re.M)
    if block:
        return [line.strip().lstrip('-').strip().strip('"\'')
                for line in block.group(1).splitlines()
                if line.strip().lstrip('-').strip()]

    return []


def scalar_fields(fm):
    """Read single-line front matter scalars into a dict.

    Only the keys the network checks use are read, so block scalars and inline
    lists are ignored rather than parsed.
    """
    fields = {}
    for match in re.finditer(r'^([a-z_]+):[ \t]*(\S.*?)[ \t]*$', fm, re.M):
        value = match.group(2).strip().strip('"\'')
        if value[:1] in ('|', '>', '[', '{'):
            continue
        fields[match.group(1)] = value
    return fields


def http_status(url, method='GET'):
    """Return an int status, or a short string when the request never ran."""
    request = urllib.request.Request(url, method=method, headers={
        'Accept': '*/*',
        'User-Agent': NETWORK_USER_AGENT,
    })
    try:
        with urllib.request.urlopen(request, timeout=NETWORK_TIMEOUT) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        reason = getattr(error, 'reason', error)
        return str(reason) or 'unreachable'


def github_parts(url):
    """Split a GitHub URL into its repository, named branch and subpath."""
    match = GITHUB_URL.match(url or '')
    if not match:
        return None
    repo = '%s/%s' % (match.group(1), re.sub(r'\.git$', '', match.group(2)))
    segments = [part for part in match.group(3).split('/') if part]
    branch, subpath, names_file = '', '', False
    if len(segments) >= 2 and segments[0] in ('tree', 'blob'):
        branch = segments[1]
        names_file = segments[0] == 'blob'
        subpath = '/'.join(segments[2:])
    return {'repo': repo, 'branch': branch, 'subpath': subpath, 'blob': names_file}


def get_json(url, token=None):
    request = urllib.request.Request(url, headers={
        'Accept': 'application/vnd.github+json',
        'User-Agent': NETWORK_USER_AGENT,
    })
    if token:
        request.add_header('Authorization', 'Bearer %s' % token)
    try:
        with urllib.request.urlopen(request, timeout=NETWORK_TIMEOUT) as response:
            return json.loads(response.read().decode('utf-8'))
    except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError):
        return None


def default_branch(repo, token):
    """Resolve a repository's default branch without spending API quota."""
    urls = ['https://api.github.com/repos/%s' % repo] if token \
        else ['https://ungh.cc/repos/%s' % repo, 'https://api.github.com/repos/%s' % repo]
    for url in urls:
        data = get_json(url, token)
        if not isinstance(data, dict):
            continue
        payload = data.get('repo') if isinstance(data.get('repo'), dict) else data
        branch = payload.get('defaultBranch') or payload.get('default_branch')
        if isinstance(branch, str) and branch:
            return branch
    return None


def audit_star_snapshot():
    """Return every front matter repo_url that has no star count in the snapshot.

    This is offline on purpose: the snapshot is committed, and CI refreshes it
    just before the build, so a gap means the lookup failed or a new entry was
    never refreshed. Both would ship a card with "--" instead of a count.
    """
    try:
        with open(STAR_SNAPSHOT, encoding='utf-8') as handle:
            snapshot = json.load(handle)
    except (OSError, json.JSONDecodeError) as error:
        return ['%s: cannot read the star snapshot (%s)' % (STAR_SNAPSHOT, error)]
    stars = snapshot.get('stars') if isinstance(snapshot, dict) else None
    if not isinstance(stars, dict) or not stars:
        return ['%s: the star snapshot has no repository counts' % STAR_SNAPSHOT]

    problems = []
    for folder in NETWORK_COLLECTIONS:
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            if not name.endswith('.md'):
                continue
            path = os.path.join(folder, name)
            fm = front_matter(path)
            if fm is None:
                continue
            parsed = github_parts(scalar_fields(fm).get('repo_url') or '')
            if parsed and parsed['repo'] not in stars:
                problems.append('%s: repo_url %s has no entry in %s, so the page shows no star count'
                                % (path, parsed['repo'], STAR_SNAPSHOT))
    return problems


def reproduced_file(folder, fields, parsed):
    """The file an entry publishes under its licence, if it publishes one.

    Skills and agent files render the upstream file on the page, so a missing
    file is a broken page even when the repository URL itself resolves. MCP
    entries link the repository and reproduce nothing.
    """
    if folder == '_skills':
        name = fields.get('source_file') or 'SKILL.md'
    elif folder == '_agent_files':
        name = fields.get('source_file') or 'AGENTS.md'
    else:
        return ''
    if parsed and parsed['blob']:
        return ''  # the URL already names the file
    return name


def audit_network():
    """Verify upstream sources for every entry in the four collections."""
    entries = []
    for folder in NETWORK_COLLECTIONS:
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            if not name.endswith('.md'):
                continue
            path = os.path.join(folder, name)
            fm = front_matter(path)
            if fm is None:
                continue
            fields = scalar_fields(fm)
            entries.append((folder, path, fields, fields.get('repo_url') or fields.get('source_url') or ''))

    problems = []
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN') or None

    repos = sorted({github_parts(url)['repo'] for _, _, _, url in entries if github_parts(url)})
    with ThreadPoolExecutor(max_workers=NETWORK_WORKERS) as pool:
        branches = dict(zip(repos, pool.map(lambda repo: default_branch(repo, token), repos)))

    def check(entry):
        folder, path, fields, url = entry
        found = []
        if not url:
            return found

        status = http_status(url)
        if isinstance(status, str) or status >= 400:
            found.append('%s: source URL %s does not resolve (%s)' % (path, url, status))
            return found

        parsed = github_parts(url)
        if not parsed:
            return found  # a non-GitHub source: resolving is the whole check

        declared = parsed['branch'] or fields.get('repo_branch', '')
        default = branches.get(parsed['repo'])
        if declared and default and declared != default:
            found.append('%s: declares branch %r but %s defaults to %r'
                         % (path, declared, parsed['repo'], default))

        filename = reproduced_file(folder, fields, parsed)
        if filename:
            branch = declared or default
            if not branch:
                found.append('%s: cannot verify %s, no branch known for %s'
                             % (path, filename, parsed['repo']))
                return found
            subpath = parsed['subpath']
            file_path = '/'.join(part for part in (subpath, filename) if part)
            raw = 'https://raw.githubusercontent.com/%s/%s/%s' % (parsed['repo'], branch, file_path)
            raw_status = http_status(raw, 'HEAD')
            if isinstance(raw_status, str) or raw_status >= 400:
                found.append('%s: %s file %s missing on branch %r (%s)'
                             % (path, fields.get('license', 'licensed'), file_path, branch, raw_status))
        return found

    with ThreadPoolExecutor(max_workers=NETWORK_WORKERS) as pool:
        for found in pool.map(check, entries):
            problems.extend(found)

    checked = sum(1 for entry in entries if entry[3])
    unverified = [repo for repo, branch in branches.items() if not branch]
    print('Network checks: %d entries, %d with a source URL, %d repositories.'
          % (len(entries), checked, len(repos)))
    if unverified:
        print('  no default branch returned for: %s' % ', '.join(unverified))
    return problems


def is_redirect(html):
    """True for a moved-URL stub, which renders none of the page metadata."""
    return 'http-equiv="refresh"' in html


def meta_content(html, key):
    """Return the content of a <meta> tag by name or property, or None."""
    match = re.search(r'<meta\s+(?:name|property)="%s"\s+content="([^"]*)"'
                      % re.escape(key), html)
    return unescape(match.group(1)) if match else None


def audit_page_seo_and_a11y(page, html):
    """Return the SEO and accessibility problems of one built page."""
    problems = []

    title = re.search(r'<title>(.*?)</title>', html, re.S)
    if not title or not title.group(1).strip():
        problems.append('%s: missing <title>' % page)
    else:
        text = unescape(title.group(1).strip())
        if len(text) > SEO_TITLE_MAX:
            problems.append('%s: <title> is %d characters and will truncate (max %d): %r'
                            % (page, len(text), SEO_TITLE_MAX, text))

    description = meta_content(html, 'description')
    if description is not None:
        length = len(description.strip())
        if length > SEO_DESCRIPTION_MAX:
            problems.append('%s: meta description is %d characters and will truncate (max %d)'
                            % (page, length, SEO_DESCRIPTION_MAX))
        elif length < SEO_DESCRIPTION_MIN:
            problems.append('%s: meta description is only %d characters (min %d)'
                            % (page, length, SEO_DESCRIPTION_MIN))

    canonical = re.findall(r'<link\s+rel="canonical"\s+href="([^"]*)"', html)
    if len(canonical) != 1:
        problems.append('%s: expected one canonical link, found %d' % (page, len(canonical)))
    elif not canonical[0].startswith('%s%s/' % (SITE_URL, BASEURL)):
        problems.append('%s: canonical URL %s is not under %s%s/'
                        % (page, canonical[0], SITE_URL, BASEURL))

    for key in SEO_META_TAGS:
        value = meta_content(html, key)
        if value is None:
            problems.append('%s: missing meta tag %s' % (page, key))
        elif not value.strip():
            problems.append('%s: meta tag %s is empty' % (page, key))

    if '<html' in html and not re.search(r'<html\b[^>]*\slang="[^"]+"', html):
        problems.append('%s: <html> has no lang attribute' % page)

    previous = 0
    for match in re.finditer(r'<h([1-6])[\s>][^>]*>(.*?)</h\1>', html, re.S):
        level = int(match.group(1))
        text = re.sub(r'<[^>]+>', '', match.group(2)).strip()
        if previous and level > previous + 1:
            problems.append('%s: heading jumps from h%d to h%d at %r'
                            % (page, previous, level, text[:40]))
            break
        previous = level

    for match in re.finditer(r'<img\b([^>]*)>', html):
        if not re.search(r'\salt=', match.group(1)):
            problems.append('%s: <img> has no alt text: %s' % (page, match.group(1)[:60]))

    for match in re.finditer(r'<a\b([^>]*)>(.*?)</a>', html, re.S):
        attrs, inner = match.group(1), match.group(2)
        text = re.sub(r'<[^>]+>', '', inner).strip()
        if (not text and not re.search(r'\saria-label(?:ledby)?=', attrs)
                and '<img' not in inner and '<svg' not in inner):
            problems.append('%s: link has no text or aria-label: %s' % (page, attrs[:60]))
        if 'target="_blank"' in attrs and 'noopener' not in attrs and 'noreferrer' not in attrs:
            problems.append('%s: target="_blank" link has no rel="noopener": %s'
                            % (page, attrs[:60]))

    for match in re.finditer(r'<iframe\b([^>]*)>', html):
        if not re.search(r'\stitle=', match.group(1)):
            problems.append('%s: <iframe> has no title: %s' % (page, match.group(1)[:60]))

    if re.search(r'tabindex="[1-9]\d*"', html):
        problems.append('%s: positive tabindex moves focus out of page order' % page)

    return problems


def audit_seo_files(root):
    """Check robots.txt, sitemap.xml and that every indexable page is in it."""
    problems = []
    expected_sitemap = '%s%s/sitemap.xml' % (SITE_URL, BASEURL)

    robots_path = os.path.join(root, 'robots.txt')
    if not os.path.isfile(robots_path):
        problems.append('robots.txt is missing from %s' % root)
    else:
        robots = read(robots_path)
        if expected_sitemap not in robots:
            problems.append('robots.txt does not point at %s' % expected_sitemap)

    sitemap_path = os.path.join(root, 'sitemap.xml')
    if not os.path.isfile(sitemap_path):
        problems.append('sitemap.xml is missing from %s' % root)
        return problems
    locs = set(re.findall(r'<loc>\s*([^<]+?)\s*</loc>', read(sitemap_path)))

    for page in html_pages(root):
        html = read(page)
        if is_redirect(html) or 'name="robots" content="noindex' in html:
            continue
        rel = os.path.relpath(page, root).replace(os.sep, '/')
        if rel == 'index.html':
            url = '%s%s/' % (SITE_URL, BASEURL)
        elif rel.endswith('/index.html'):
            url = '%s%s/%s' % (SITE_URL, BASEURL, rel[:-len('index.html')])
        else:
            url = '%s%s/%s' % (SITE_URL, BASEURL, rel)
        if url not in locs:
            problems.append('%s: page is not in sitemap.xml (%s)' % (page, url))

    return problems


def main(root, report=False, network=False):
    errors = []

    # Collection documents: required fields, unique slugs, usable title tags.
    slugs = {}
    title_tags = {}
    mcp_docs = []
    prompt_docs = []
    agent_docs = []
    for folder in ('_prompts', '_skills', '_mcp_servers', '_agent_files'):
        if not os.path.isdir(folder):
            continue
        for name in os.listdir(folder):
            if not name.endswith('.md'):
                continue
            path = os.path.join(folder, name)
            fm = front_matter(path)
            if fm is None:
                errors.append('%s: missing front matter' % path)
                continue
            slug = re.search(r'^slug:\s*(.+)$', fm, re.M)
            slug = slug.group(1).strip().strip('"\'') if slug else ''
            if not slug:
                errors.append('%s: missing slug' % path)
            elif (folder, slug) in slugs:
                errors.append('%s: duplicate slug %r (also %s)' % (path, slug, slugs[(folder, slug)]))
            else:
                slugs[(folder, slug)] = path

            # `title` is the visible H1; `title_tag` is what head.html puts in
            # <title>. A tag that is only the bare title ("PDF") carries no
            # page-type keyword and is the exact regression this check exists
            # to catch, so it fails the build rather than shipping quietly.
            title = re.search(r'^title:\s*(.+)$', fm, re.M)
            title = title.group(1).strip().strip('"\'') if title else ''
            tag = re.search(r'^title_tag:\s*(.+)$', fm, re.M)
            tag = tag.group(1).strip().strip('"\'') if tag else ''
            if not tag:
                errors.append('%s: missing title_tag, so <title> falls back to %r' % (path, title))
            elif tag == title:
                errors.append('%s: title_tag is the bare page title %r, with no page-type keyword' % (path, tag))
            elif len(tag) > 60:
                errors.append('%s: title_tag is %d characters and will truncate' % (path, len(tag)))
            if tag:
                if tag in title_tags:
                    errors.append('%s: duplicate title_tag %r (also %s)' % (path, tag, title_tags[tag]))
                else:
                    title_tags[tag] = path

            if folder == '_prompts':
                for field in REQUIRED_PROMPT_FIELDS:
                    if not re.search(r'^%s:\s*\S' % field, fm, re.M):
                        errors.append('%s: missing required field %r' % (path, field))

            if folder == '_mcp_servers' and slug:
                mcp_docs.append((path, slug, fm))

            if folder == '_prompts' and slug:
                prompt_docs.append((path, slug, fm))

            if folder == '_agent_files':
                for field in REQUIRED_AGENT_FILE_FIELDS:
                    if not re.search(r'^%s:\s*\S' % field, fm, re.M):
                        errors.append('%s: missing required field %r' % (path, field))
                if slug:
                    agent_docs.append((path, slug, fm))

    # `related` is the only internal graph each collection has. Both layouts
    # resolve it with a `where` lookup, so a slug that does not exist does not
    # error at build time — the section simply disappears. Self-links,
    # duplicates and a missing pair all read the same way: a page with nothing
    # linking to it.
    def audit_related(docs, label, key='related'):
        """Return the rule violations, per-slug paths and inbound counts."""
        paths = {slug: path for path, slug, _ in docs}
        inbound = {slug: 0 for slug in paths}
        problems = []

        for path, slug, fm in docs:
            related = front_matter_list(fm, key)

            if len(related) < 2:
                problems.append('%s: %d related %s entr%s, at least 2 are required'
                                % (path, len(related), label,
                                   'y' if len(related) == 1 else 'ies'))
            if len(related) > 3:
                problems.append('%s: %d related %s entries, at most 3 are shown'
                                % (path, len(related), label))

            seen = set()
            for target in related:
                if target == slug:
                    problems.append('%s: related entry %r links to itself' % (path, target))
                elif target not in paths:
                    problems.append('%s: related entry %r is not a %s slug' % (path, target, label))
                elif target in seen:
                    problems.append('%s: related entry %r is listed twice' % (path, target))
                else:
                    seen.add(target)
                    inbound[target] += 1

        return problems, paths, inbound

    mcp_problems, mcp_paths, mcp_inbound = audit_related(mcp_docs, 'MCP')
    prompt_problems, _, prompt_inbound = audit_related(prompt_docs, 'prompt')
    agent_problems, agent_paths, agent_inbound = audit_related(
        agent_docs, 'agent file', 'related_files')
    errors.extend(mcp_problems)
    errors.extend(prompt_problems)
    errors.extend(agent_problems)

    # Unlike prompts, every entry here is hand-picked and expected to be part
    # of the graph from the first commit, so an unreachable page is an error.
    if len(agent_paths) >= 3:
        errors.extend('%s: no other agent file links here, so the page has no inbound related link'
                      % agent_paths[slug]
                      for slug, count in sorted(agent_inbound.items()) if count == 0)

    # A page can pass the rules and still be unreachable, which is what happened
    # to ElevenLabs. The MCP collection refuses that outright; prompts only
    # report it, because a new page legitimately lands with no inbound links
    # until another page names it. Both skip the check on a collection too small
    # for reciprocal links to be possible.
    if len(mcp_paths) >= 3:
        errors.extend('%s: no other MCP entry links here, so the page has no inbound related link'
                      % mcp_paths[slug]
                      for slug, count in sorted(mcp_inbound.items()) if count == 0)

    prompt_orphans = sorted(slug for slug, count in prompt_inbound.items() if count == 0)

    errors.extend(audit_star_snapshot())

    if network:
        network_problems = audit_network()
        if network_problems:
            print('%d source URL problem(s):' % len(network_problems))
            for problem in network_problems:
                print('  ' + problem)
        errors.extend(network_problems)

    # Rendered pages. The nav is one include rendered into every page, so a
    # drift shows up on all of them; it is recorded once, with the first page
    # that showed it, instead of once per page.
    titles = {}
    nav_problems = {}
    for page in html_pages(root):
        html = read(page)

        main_start = html.find('<main')
        for problem in nav_drift(html[:main_start] if main_start != -1 else html[:60000]):
            nav_problems.setdefault(problem, page)

        h1s = len(re.findall(r'<h1[\s>]', html))
        if h1s != 1:
            errors.append('%s: %d <h1> elements' % (page, h1s))

        if '<meta name="description"' not in html:
            errors.append('%s: missing meta description' % page)

        ids = re.findall(r'\sid="([^"]+)"', html)
        duplicates = sorted({value for value in ids if ids.count(value) > 1})
        if duplicates:
            errors.append('%s: duplicate ids %s' % (page, ', '.join(duplicates[:5])))

        title = re.search(r'<title>(.*?)</title>', html, re.S)
        if title:
            key = title.group(1).strip()
            titles.setdefault(key, []).append(page)

        if not is_redirect(html):
            errors.extend(audit_page_seo_and_a11y(page, html))

        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                json.loads(block)
            except json.JSONDecodeError as error:
                errors.append('%s: invalid JSON-LD (%s)' % (page, error))

        for match in re.finditer(r'(?:href|src)="(' + BASEURL + r'[^"#?]*)"', html):
            if not resolve(root, page, match.group(1)):
                errors.append('%s: broken internal link %s' % (page, match.group(1)))

    errors.extend(audit_seo_files(root))

    for problem, page in nav_problems.items():
        errors.append('%s: %s' % (page, problem))

    for title, pages in titles.items():
        if len(pages) > 1:
            errors.append('duplicate <title> %r on %s' % (title, ', '.join(pages[:3])))

    if prompt_orphans:
        shown = prompt_orphans if report else prompt_orphans[:10]
        print('%d prompt(s) have no inbound related link:' % len(prompt_orphans))
        print('  ' + ', '.join(shown) + (' ...' if len(shown) < len(prompt_orphans) else ''))
        print('  Informational only. Run with --report to see the full list.\n')

    if errors:
        print('\n'.join(errors[:80]))
        print('\n%d problem(s) found' % len(errors))
        return 1

    print('Site checks passed.')
    return 0


if __name__ == '__main__':
    flags = {arg for arg in sys.argv[1:] if arg.startswith('--')}
    paths = [arg for arg in sys.argv[1:] if not arg.startswith('--')]

    # Prompt related rules used to sit behind --strict-prompts. They are now
    # unconditional, so the flag is tolerated rather than silently ignored: a
    # caller passing it should not be left believing enforcement is optional.
    unknown = flags - {'--report', '--strict-prompts', '--network'}
    if unknown:
        print('unknown flag(s): %s\n'
              '  --report           list every prompt with no inbound related link\n'
              '  --network          verify upstream source URLs, files and branches\n'
              '  --strict-prompts   accepted for compatibility; prompt rules always apply'
              % ', '.join(sorted(unknown)))
        sys.exit(2)

    sys.exit(main(paths[0] if paths else '_site', report='--report' in flags,
                  network='--network' in flags))
