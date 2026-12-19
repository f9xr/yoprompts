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

Ruby and Jekyll **are** installed in this environment, pinned to the exact
versions GitHub Pages uses (`jekyll 3.10.0`, `liquid 4.0.4`), so a local build
matches CI. On a fresh machine:

```powershell
winget install RubyInstallerTeam.Ruby.3.2
# restart the shell, then:
gem install jekyll -v 3.10.0 --no-document
gem install jekyll-seo-tag -v 2.8.0 jekyll-sitemap -v 1.4.0
jekyll serve
```

`jekyll 3.10.0` pulls `em-websocket` → `eventmachine`, a C++ extension, which
needs a compiler on Windows. If that fails, install the MSYS2 devkit
(`winget install RubyInstallerTeam.RubyWithDevKit.3.2`, then `ridk install 1 2 3`).

The site then runs at <http://127.0.0.1:4000/yoprompts/> - note the `/yoprompts`
base path, which comes from `baseurl` in `_config.yml`.

`Gemfile` and `Gemfile.lock` pin the same versions CI uses, so
`bundle exec jekyll serve` and `bundle exec jekyll build` match the workflow.
GitHub Pages' own build ignores the Gemfile and runs in safe mode, which is why
`_plugins/` only runs in CI and in local builds (see Deploying).

If you only need the design system and do not want to install Ruby, open the
generated specimen page instead (see [Validating changes](#validating-changes)).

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
_plugins/                tag_pages.rb, skill_risk.rb (local and CI only)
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

```powershell
$env:PATH = "C:\Ruby32-x64\bin;$env:PATH"
jekyll build
```

A clean build takes about 0.3s and should print `done in ...` with no
`Liquid Exception`. Two supporting scripts live outside the repo in
`%LOCALAPPDATA%\Temp\opencode\`:

| Script | Purpose |
|---|---|
| `validate_yoprompts.py` | Front matter YAML, include and layout resolution, Liquid block balance, HTML tag balance, `site.*` keys, prompt required fields, taxonomy slug integrity, internal link targets, CSS classes used but never defined, compound `where_exp` conditions, and the long-dash rule |
| `build_specimen.py` | Regenerates a standalone design-system specimen HTML from the live `main.css` |
| `seo_audit_yoprompts.py` | Walks `_site/` after a build: one `<h1>` per page, title and meta description length, canonical and Open Graph tags, JSON-LD validity, heading level order, `alt` text, internal link targets, sitemap coverage, `robots.txt`, and long dashes in the rendered output |

```powershell
jekyll build
python "$env:LOCALAPPDATA\Temp\opencode\validate_yoprompts.py"
python "$env:LOCALAPPDATA\Temp\opencode\seo_audit_yoprompts.py"
python "$env:LOCALAPPDATA\Temp\opencode\build_specimen.py"
```

Both site-level scripts should report **0 errors**. Warnings mean one of:

- an internal link points at a page that does not exist yet (expected until the
  remaining pages are built)
- a CSS class appears in HTML but is not defined in `main.css` or `main.js`
- a homepage row does not have enough prompts to fill it
- a title or meta description is shorter or longer than the search snippet
  budget, which is worth a look but not a failure

The validator's `sitemap.xml` and `robots.txt` link warnings are expected.
Those two files are generated by `jekyll-sitemap` at build time, so they do
not exist in the source tree the validator reads.

The specimen page is a way to *see* the design without a server. Open
`%LOCALAPPDATA%\Temp\opencode\yoprompts-specimen.html` in a browser, and resize
past 1024px and 767px to check the breakpoints. Note it renders `main.css` only,
so it will not exercise Liquid.

None of these scripts are committed, deliberately.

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

That build runs in safe mode and skips `_plugins/`. Tag hubs
(`_plugins/tag_pages.rb`) and skill risk grades (`_plugins/skill_risk.rb`)
therefore exist in local builds and in CI, but not on the deployed site.
`.github/workflows/site.yml` builds and validates the site yet ships no deploy
job by default. A guarded deploy job (`upload-pages-artifact` plus
`deploy-pages`) is now in the workflow behind the repository variable
`PAGES_DEPLOY=true`; set **Settings → Pages → Source → GitHub Actions** and
that variable together to switch production to the CI artifact. Until both are
changed, treat anything produced by `_plugins/` as preview-only.

The custom 404 page works because `404.html` has an explicit
`permalink: /404.html`.

---

## Known gaps

Honest list of what is not finished.

**Blocking launch:**

- **Production does not run `_plugins/`.** GitHub Pages builds in safe mode, so
  tag hubs and skill risk grades are missing from the deployed site while CI
  validates them. See [Deploying](#deploying).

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
