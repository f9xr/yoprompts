# YoPrompts

**Ready-made AI prompts by [F9XR Team](https://github.com/f9xr).**
Copy a prompt, paste it into ChatGPT, Claude, Gemini, or whatever you are
already using, and get a better result than you would have got by writing the
request from scratch.

> Think. Prompt. Create. Copy. Paste. Repeat.

---

## Contents

- [What this is](#what-this-is)
- [Stack](#stack)
- [Running it locally](#running-it-locally)
- [Project structure](#project-structure)
- [Design system](#design-system)
- [Adding a prompt](#adding-a-prompt)
- [Adding a guide](#adding-a-guide)
- [How the front page is assembled](#how-the-front-page-is-assembled)
- [Validating changes](#validating-changes)
- [Security headers](#security-headers)
- [Deploying](#deploying)
- [Known gaps](#known-gaps)

---

## What this is

A prompt library, not a blog. The unit of content is a **prompt**, and each
prompt ships with:

- the full prompt text, ready to copy
- the category it is filed under, and how many prompts exist in that category
- which AI models it was tested against
- a difficulty level and an honest read-time estimate
- how to use it, what to change for better results, and what the output looks like
- an FAQ, which doubles as `FAQPage` structured data

Everything is a static page. There is no database, no login, and no build-time
JavaScript framework. Search and filtering happen in the browser against data
attributes already in the HTML, so they work instantly and work offline.

---

## Stack

| Concern | Choice |
|---|---|
| Generator | Jekyll 3.10.0 (GitHub Pages native) |
| Layouts / templates | Liquid, custom - **no theme gem** |
| Styling | One hand-written stylesheet, `assets/css/main.css` |
| Behaviour | Four dependency-free scripts: `clipboard.js`, `main.js`, `enhancements.js`, and `lab.js` on the Lab page |
| Content | `_prompts`, `_skills`, `_mcp_servers` and `_agent_files` collections |
| Search & filter | Client-side, over `data-*` attributes plus a build-time `search.json` index |
| Fonts | Inter + IBM Plex Mono via Google Fonts |

Plugins, pinned in `Gemfile` so local and CI builds resolve the same versions:

- `jekyll-seo-tag` - canonical URLs, Open Graph, Twitter cards, `WebSite` JSON-LD
- `jekyll-sitemap` - `/sitemap.xml`

`feed.xml` is a small Liquid template listing the latest 30 prompts, so the
feed carries entries without needing a posts collection or `jekyll-feed`.

`DESIGN.md` in the repository root is the authoritative design document. Read it before changing
anything visual.

---

## Running it locally

Local Ruby does **not** work on the current Windows machine: Application
Control blocks Ruby from loading `monitor.so`. Build in Docker instead. The
image pins Ruby 3.2 and the gems live in a named volume, so the versions match
CI (`jekyll 3.10.0`, `liquid 4.0.4`):

```bash
tar --exclude=.git --exclude=_site --exclude=.jekyll-cache --exclude=vendor --exclude=node_modules -cf "$TEMP/yprepo.tar" .
MSYS2_ARG_CONV_EXCL='*' docker run -d --name ypflow -v yoprompts-gems:/gems -e BUNDLE_PATH=/gems ruby:3.2 sleep 3600
docker cp "$(cygpath -w "$TEMP/yprepo.tar")" ypflow:/tmp/repo.tar
docker exec ypflow bash -lc 'rm -rf /repo && mkdir -p /repo && tar -xf /tmp/repo.tar -C /repo && rm -rf "/repo/C:" /repo/.bundle && cd /repo && bundle install --quiet && bundle exec jekyll build'
docker cp ypflow:/repo/_site ./_site
docker rm -f ypflow
```

The build runs outside safe mode, so `_plugins/` is active. The site uses the
`/yoprompts` base path from `baseurl` in `_config.yml`, so the built pages sit
under `_site/yoprompts/`.

On a machine with a working Ruby 3.2, `bundle install` then
`bundle exec jekyll serve` does the same and serves the site at
<http://127.0.0.1:4000/yoprompts/>. `Gemfile` and `Gemfile.lock` pin the
versions CI uses. `jekyll serve` pulls `eventmachine`, a C++ extension, so it
needs a compiler on Windows; `jekyll build` does not.

If you only need the design system and do not want to run a build, read
`DESIGN.md` and `assets/css/main.css` instead.

### Two Liquid traps this site has already hit

Both of these break the **build**, not just the output, and neither is caught by
reading the template. They are the reason a real `jekyll build` matters.

**Never put `{{ }}` inside an `{% include %}` tag.** Jekyll's
`VARIABLE_SYNTAX` (`lib/jekyll/tags/include.rb`) matches *any* markup containing
`{{ ... }}`, then treats the whole tag as a filename and fails validation:

```liquid
{% include prompt-card.html delay="reveal--{{ forloop.index }}" %}
{%- assign reveal_class = "reveal--" | append: forloop.index -%}
{% include prompt-card.html delay=reveal_class %}
```

Assign first, then pass the value as a **bare variable**. Note the second form
has no quotes - `delay="{{ reveal_class }}"` reintroduces the bug.

**Never use a compound condition in `where_exp`.** Its parser accepts one
comparison only; `and` or `or` fails with
`Expected end_of_string but found id`. Use a plain Liquid `if` loop instead.

### Domain and base URL

The site is live at `https://f9xr.org/yoprompts/`:

```yaml
url: "https://f9xr.org"
baseurl: "/yoprompts"
```

`CNAME` at the repository root must contain the same hostname. Change both
values together, because they drive every canonical URL, the sitemap and all
Open Graph images.

---

## Project structure

```
_config.yml              site config, collections, defaults, plugin list
_data/                   ai_tools, categories, nav, skill_categories, faqs, github_stars
_includes/               head, header, footer, nav, cards, search, consent, FAQ
_layouts/                default, prompt, skill, skill-category, mcp-server,
                         agent-file, tag, prompt-hub, redirect
_plugins/                tag_pages.rb, skill_risk.rb (skipped by the legacy Pages build)
_prompts/                the prompt library (collection)
_skills/                 AI Agent Skills collection
_mcp_servers/            MCP server collection
_agent_files/            AGENTS.md and DESIGN.md collection
ai-agent-skills/         skills directory and category pages
prompts/                 full searchable library
assets/                  css, js, img, downloads
scripts/                 check_site.py, refresh_inventories.py, fetch_stars.py,
                         normalize_tags.py
index.html               homepage
```

### Data files

`_data/categories.yml` and `_data/ai_tools.yml` are the source of truth for
taxonomy. The `slug` in each entry is the value a prompt document uses in
`category:` and `tools:`. The archive page only renders filters that would
return at least one prompt, so adding a category here with no prompts yet
breaks nothing - it just does not appear.

Adding a tool to `_data/ai_tools.yml` automatically gives it a filter pill and
an "Open {label}" button on every prompt page that lists it.

---

## Design system

`DESIGN.md` (repository root) defines the whole system. The rules that actually
constrain day-to-day work:

- **`#0a0a0a` is the page, `#111111` is every panel.** Ink `#e8e8e8` carries
  headings and body; ink-muted `#7a7a7a` is metadata.
- **Display type is weight 400 at monumental scale with negative tracking.**
  Body sits at 400 on neutral tracking.
- **Panels are square; every action is a pill.** Surfaces use `0` radius, inline
  tokens `2px`, buttons `100px`.
- **Decoration is two things:** wireframe arcs and a dotted grid. The single
  warm accent, `#f5a623`, marks interaction and nothing else.
- **Depth is a value step** (canvas, surface, surface-elevated), never a shadow.

`assets/css/main.css` maps these to CSS custom properties in section `01`. Every
other section references those tokens, so changing a token in `:root` propagates
everywhere.

The two families are **Inter** for interface and display text and **IBM Plex
Mono** for code, both loaded from Google Fonts. There is one dark identity, with
no light theme and no toggle.

---

## Adding a prompt

Prompt documents live in `_prompts/`. Name the file `YYYY-MM-DD-your-slug.md` -
Jekyll takes `date` from the filename.

**Required front matter.** Every field below is read by a layout or an include,
and a missing one breaks the page or its structured data:

| Field | Type | Notes |
|---|---|---|
| `title` | string | The headline. Aim for the outcome, not the mechanism. |
| `slug` | string | Must be unique. Drives `/prompts/<slug>/`. |
| `category` | string | Must exist in `_data/categories.yml`. |
| `category_label` | string | Printed on the card and page. |
| `difficulty` | string | `beginner`, `intermediate`, or `advanced`. |
| `tools` | list | Slugs from `_data/ai_tools.yml`. |
| `read_time` | int | Minutes. Be honest; 8 is not a default. |
| `excerpt` | string | One or two sentences. Shown on cards and in meta descriptions. Keep it under 160 characters so it is not truncated in the search snippet. |
| `prompt` | block | **The prompt itself**, as a YAML block scalar. |
| `workflow` | list | Short strings, one per step. Rendered as "What the prompt does" on the page, and drives the featured panel. |
| `art` | string | `workflow`, `terminal`, `chart`, or `palette`. |
| `how_to_use` | list | Ordered steps. Also becomes `HowTo` schema - must not be empty. |
| `tags` | list | Search keywords. Include terms a user would actually type. |
| `faq` | list | `q:`/`a:` maps. Also becomes `FAQPage` schema - must not be empty. |

**Optional front matter:**

| Field | Type | Notes |
|---|---|---|
| `featured` | bool | Exactly one. Becomes the prompt of the week. |
| `picks` | list | `essential` fills the 4-up row; `weekly` fills the 3-up picks. |
| `tips` | list | "Tips for better results". |
| `example_output` | block | Rendered as a prose panel. |

Sketch of the shape:

```yaml
---
title: "Turn any idea into a detailed action plan"
slug: idea-to-action-plan
category: productivity
category_label: Productivity
difficulty: beginner
tools: [chatgpt, claude]
read_time: 4
picks: [essential]
art: workflow
tags: [planning, goals, execution]
excerpt: "One paragraph in, a sequenced plan with owners, dates, and a first step out."
prompt: |
  You are an execution coach...

  ## Context
  - What I want to achieve:

  ## Rules
  - Never invent a deadline I did not give you.
how_to_use:
  - "Describe the goal in two sentences, not a list."
tips:
  - "If it produces a 12-step plan, you gave it too much."
faq:
  - q: "How long does this take?"
    a: "Two minutes of input, one generation pass."
---
```

Writing guidance for the prompt body: give the model a role, state the task in
order, and end with hard rules. The strongest prompts here all forbid the model
from inventing things - no fabricated sources, no guessed owners, no
unrequested metadata. That constraint is what makes the output usable.

**No long dashes.** Use plain hyphens. Do not type an em dash (U+2014), an en
dash (U+2013), a horizontal bar (U+2015), or the matching HTML entities in any
prompt document, guide, page, or data file. Keep them out of anything you add.

---

## Editing guides

Guides are sections of `resources/index.html`, a single page with anchored
headings (`#prompting-basics`, `#context-files`). Add a section there rather
than a new file, and link it from `_data/nav.yml` if it deserves a nav entry.

---

## How the front page is assembled

`index.html` is hand-authored markup in section order. Content comes from the
collection, never hardcoded:

| Section | Source |
|---|---|
| Hero | static |
| Prompt of the week | `site.prompts` where `featured == true`, falling back to the newest |
| Essential prompts (4-up) | `picks` contains `essential` |
| Categories | `_data/categories.yml` |
| Prompt picks (3-up) | `picks` contains `weekly` |
| Stories | static - checkable claims about what the prompts refuse to do |
| Brand statement | static |
| Latest prompts (12) | `_includes/archive.html` with `limit=12` |

`_includes/archive.html` is shared by the homepage and `/prompts/`, and takes
`limit`, `heading`, `heading_tag`, `eyebrow`, `lede`, and `more_href`. The only
difference between the two pages is whether the grid is capped.

To reorder the front page, edit `index.html`. To change what a section pulls,
change the Liquid at the top of the file - there are four `assign` lines that
control all content selection.

---

## Validating changes

Run the real build first. It catches Liquid and include-tag errors that no
static check will, and it is now the authority:

```bash
bundle exec jekyll build
python3 scripts/check_site.py _site
```

A clean build takes about 30 seconds and prints `done in ...` with no
`Liquid Exception`. `.github/workflows/site.yml` runs the same script on every
push and pull request, so a local pass means CI will pass.

`scripts/check_site.py` reads the built `_site/` and fails on any problem. It
checks:

- front matter and required fields for every collection document, unique
  slugs and unique `title_tag` values
- the `related` link graph for prompts and MCP servers, and `related_files` for
  agent files
- that every `repo_url` has a count in `_data/github_stars.json`
- one `<h1>` per page, unique ids, valid JSON-LD, internal link targets, and
  that the desktop nav matches the drawer at the same URLs
- SEO: `<title>` length, meta description length, one canonical URL under the
  site base path, Open Graph and Twitter meta tags, sitemap coverage, and
  `robots.txt`
- accessibility: `lang` on `<html>`, image `alt` text, no skipped heading
  level, link text or an `aria-label`, iframe `title`, no positive `tabindex`,
  and `rel="noopener"` on links that open a new tab

Redirect stubs, which carry a meta refresh, are skipped by the page checks.
Pages marked noindex are not expected in the sitemap.

`python3 scripts/check_site.py _site --network` also checks every upstream
source URL, the reproduced file and the branch name. It is off by default so a
normal build stays offline.

Two more scripts support the build:

| Script | Purpose |
|---|---|
| `scripts/fetch_stars.py` | Refreshes `_data/github_stars.json`. It fails when a `repo_url` returns 404 |
| `scripts/refresh_inventories.py` | Rewrites `all-urls.txt`, `llms.txt` and `llms-full.txt`; `--check` fails when they differ from the build |

The workflow runs both before the checks.

---

## Security headers

`_headers` carries HSTS, CSP, `X-Content-Type-Options`, `Referrer-Policy`,
`Permissions-Policy` and `X-Frame-Options` for hosts that read that file
(Netlify, Cloudflare Pages). GitHub Pages ignores it and this site is proxied
through Cloudflare, so copy the same values into a Cloudflare **Transform Rule
→ Modify Response Header** on the `f9xr.org` zone (or a Worker) for the
`/yoprompts/*` path. The meta referrer tag in `_includes/head.html` is already
active on GitHub Pages; the rest only takes effect once the edge rule is set.
The CSP permits inline scripts because pages ship inline JSON-LD and
bootstraps, so treat it as a guard against third-party injection, not as a
nonce-based policy.

## Deploying

Push to `main`. In the repository settings, **Pages → Source** is
*Deploy from a branch*, branch `main`, directory `/ (root)`, so GitHub Pages
builds the site itself with Jekyll.

That branch build runs in safe mode and skips `_plugins/`, so it serves no tag
hubs (`_plugins/tag_pages.rb`) and no skill risk grades
(`_plugins/skill_risk.rb`).

`.github/workflows/site.yml` builds with `_plugins/` and has a guarded deploy
job (`upload-pages-artifact` plus `deploy-pages`) behind the repository variable
`PAGES_DEPLOY=true`. Set **Settings → Pages → Source → GitHub Actions** and set
that variable to `true`, and production serves the workflow build with tag hubs
and risk grades. Both settings must change together. Until then the live site
skips `_plugins/`: `/tags/seo/` returns 404 and skill cards carry
`data-risk=""`.

The workflow also runs on a weekly schedule (Mondays, 04:23 UTC). The run
refreshes `_data/github_stars.json`, runs every check, and commits the snapshot
only when it changed. It uses `GITHUB_TOKEN`, so it needs no setup.

The custom 404 page works because `404.html` has an explicit
`permalink: /404.html`.

---

## Known gaps

Honest list of what is not finished.

**Blocking launch:**

- **Tag hubs and risk grades wait on the Pages settings.** The workflow build
  runs `_plugins/`, but production serves the branch build until **Pages →
  Source** is set to *GitHub Actions* and `PAGES_DEPLOY=true` is set. See
  [Deploying](#deploying).

**Not yet built:**

- Guides now live in the resources section; the standalone blog was removed.

`robots.txt` is committed at the repository root and served as a static file.
It allows everything and points at `sitemap.xml`; `jekyll-sitemap` generates the
sitemap itself from `url` and `baseurl`.

**Known limitations:**

- **`jekyll serve` needs a working C++ toolchain on Windows** (live-reload pulls
  `eventmachine`). `jekyll build` does not, and is the command to rely on.
- **Plain-text front matter fields are HTML-escaped when rendered.** `prompt`,
  `example_output`, `workflow`, `how_to_use`, `tips`, `faq` and `excerpt` are
  printed as text, so angle brackets in them show up correctly on the page
  instead of being parsed as markup. The one exception is the hidden
  `application/x-prompt` script that backs the Copy button, which is raw text
  by design and must not contain `</script>`.
- **Client-side search means no server-rendered results.** Filters do not
  produce indexable URLs, so deep-linking to a filtered view is not possible
  beyond `?q=`.
- **No auth, no saved prompts, no user accounts.** Static hosting cannot do
  these without a backend.
