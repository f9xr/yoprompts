# Codebase audit, December 2026

Read-only audit of the YoPrompts Jekyll site, followed by a small set of fixes
listed under "Changes in this pass". The audit compared the source, a local
build in `_site`, and the live deployment at `https://f9xr.org/yoprompts/`.

`jekyll build` cannot run on the audit machine because Device Guard blocks
`ruby.exe`, so build claims come from `_site`, `scripts/check_site.py`, and
measurements of the live site.

## Headline

The content and markup layer is sound. The deployment layer is not: GitHub Pages
builds in safe mode, so `_plugins/` never runs in production, and CI validates a
build that is not the build users see.

| | Local build with plugins | Live site |
| --- | --- | --- |
| Sitemap URLs | 682 | 372 |
| Tag hubs | 309 | 0 |
| Skill risk grades | present | absent |
| `DESIGN.html` | absent (stays `.md`) | published and indexed |
| `auth.html` | absent | published and indexed |

## Findings

### Critical

**1. `_plugins/` does not run in production.** Live `/tags/` renders an empty
list with `numberOfItems: 0`, `/tags/seo/` returns 404, and every skill card
carries `data-risk=""` with no risk pill or panel. The local build produces 309
tag hubs and graded skills. `.github/workflows/site.yml` builds and validates,
but has no deploy step, so Pages builds from `main` itself and skips local
plugins. Fix: deploy the CI artifact with `upload-pages-artifact` and
`deploy-pages`, or move tag generation and risk grading out of `_plugins/`.

**2. `DESIGN.md` is published and indexed.** Live `/DESIGN.html` is a 48 KB
rendered page inside the site chrome, canonical to itself, listed in the
sitemap. GitHub Pages enables `jekyll-optional-front-matter`, which renders
front-matter-less Markdown to `.html`; the local build leaves it as a static
`.md`, so the validator never sees it. `auth.md` is rendered the same way as
`auth.html`.

### High

**3. Privacy claims are false.** `cookies/index.html` said no third-party script
runs and no iframes exist. Measured over 683 non-redirect pages: 309 load the
Utterances iframe, 683 load Google Fonts, 2 load `diff` from jsDelivr. Only the
fonts were disclosed.

**4. The "Guides" nav item left the site.** `_data/nav.yml` pointed it at
`https://f9xr.org/dev9b/tags/ai-tools`, which rendered in the header on every
page.

**5. Browser code depends on the unauthenticated GitHub API.**
`assets/js/enhancements.js` makes two requests per repo page (122 pages), and
`_layouts/skill.html` fetches `contents` from the API before falling back to
`raw.githubusercontent.com`. The limit is 60 requests per hour per IP and
failures are silent.

### Medium

**6. Templated FAQ duplication.** 343 pages emit `FAQPage`; 122 skill pages share
the same three questions verbatim, as do 62 MCP pages. 924 distinct questions
across 1,718 total. FAQ rich results are restricted to government and health
sites, so the schema earns nothing.

**7. Local `_site` is stale and is what the validator reads.** It holds 686 HTML
files, mixed builds (some pages pre-date the risk plugin), and makes
`refresh_inventories.py --check` report false staleness. `check_site.py` passes
on it anyway.

**8. SEO length overruns.** 145 of 683 titles exceed 60 characters (max 71); 32
descriptions exceed 160 (max 265); 18 skill category pages share the site
fallback description.

**9. Tag bloat.** 479 distinct tags across 125 prompts, 347 used once, and hubs
only exist at two uses or more, so most chips can never link.

**10. PWA manifest mismatch.** `background_color` and `theme_color` were
`#fafafa` against a `#0a0a0a` site, and the only icon is an SVG.

**11. No security headers.** The live response carries no CSP, HSTS,
`X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options` or
`Permissions-Policy`. `_headers` is ignored by GitHub Pages, but the site is
behind Cloudflare, so the headers can be set at the edge.

**12. Empty feed.** `feed.xml` has no entries because the site has no posts.

### Low

- README described a different design system (light `#fafafa`, Geist, 12px
  cards), claimed there is no Gemfile or CI, and said `robots.txt` was
  generated.
- `_includes/partner-tools.html`, `_data/tool_icons.yml` and
  `_data/ai_directory_categories.yml` have no references.
- `/ai-agent-skills/` ships 773 KB of HTML with 244 cards for 119 skills.
- `sw.js` precaches `lab.js` for every visitor.
- 22 `!important` declarations across 4,685 lines of CSS.
- Do Not Track hides the banner but a stored `granted` still loads GA.
- Every page carried a `{{ "now" }}` build-date comment, so every rebuild
  changed every file and no page could stay cached.
- `all-urls.txt` includes the 10 redirect stubs that the sitemap excludes.

## What is sound

- `check_site.py` passes: no broken internal links, one `h1` and a unique
  `title` per page.
- 1,583 JSON-LD blocks parse cleanly, 0 errors.
- Accessibility measured clean: no duplicate IDs, no heading skips, 1,501 images
  with `alt` and dimensions, titled iframes, no positive `tabindex`, skip link
  on every page.
- Consent Mode denies every storage type before any script loads, and GA is
  injected only after acceptance.
- Redirect stubs are correct: `noindex, follow`, canonical to the target, meta
  refresh, JS fallback, `sitemap: false`, targets verified.
- JS escaping is consistent; no XSS found in search, the Lab, or the diff view.
- Content integrity is clean: no duplicate slugs, no missing titles or tags,
  every `category` and `tools` value resolves.

## Changes in this pass

1. `_config.yml`: exclude `DESIGN.md`; mark `auth.md` `noindex` and
   `sitemap: false` so the optional-front-matter HTML copy stays out of search.
2. `_data/nav.yml`: "Guides" now points at `/resources/`.
3. `cookies/index.html` and `privacy/index.html`: disclose Utterances, Google
   Fonts and jsDelivr truthfully; update the revision date.
4. `manifest.webmanifest`: theme and background colours now match the dark site.
5. `_includes/head.html`: removed the build-date comment; added a referrer
   policy meta tag.
6. `README.md`: rewrote the stale stack table, project structure, domain,
   guide, deployment, known-gaps and design-system sections, removed the claim
   that a dash check runs before push, and corrected the font names.

## Open work, in priority order

1. Deploy the artifact CI builds, or remove the tag and risk UI from templates.
2. Rewrite the generated FAQs so each entry carries specific questions.
3. Move repo metadata and skill file loading off the browser GitHub API.
4. Trim overlong titles and descriptions; give skill category pages their own.
5. Prune one-off tags or move to a controlled vocabulary.
6. Add security headers at Cloudflare and a CSP with hashes or nonces.
7. Decide the feed: remove `jekyll-feed` or publish entries.
8. Add 192 px and 512 px PNG icons to the manifest.

## Verification

- `python scripts/refresh_inventories.py --check` fails against the current
  stale `_site`; rebuild before trusting it.
- `python scripts/check_site.py _site` passes on the same stale tree, which is
  why it did not catch the live-only artifacts.
- Live checks used in this audit: sitemap URL count, `/tags/` and `/tags/seo/`,
  `/DESIGN.html`, `/auth.html`, skill card `data-risk` values, and response
  headers.

## Second pass: fixes applied

1. **Deploy gap prepared, not switched.** `.github/workflows/site.yml` now
   has an opt-in deploy job (`upload-pages-artifact` + `deploy-pages`) gated on
   the repository variable `PAGES_DEPLOY=true`. Flipping that without switching
   **Settings -> Pages -> Source** to **GitHub Actions** would fail the deploy,
   so both must change together. Until then production still builds from the
   branch and skips `_plugins/`.
2. **FAQs deduplicated.** Every generated skill, MCP and category question now
   includes the page title or category label, so no two pages share a question
   verbatim. Also fixed a Liquid JSON-LD bug where a missing repo/homepage emitted
   an unquoted answer.
3. **Browser GitHub API calls removed.** `scripts/fetch_stars.py` now records
   `forks` and `pushed_at` beside `stars`; the detail Project panel renders
   stars, forks and last-commit age server-side. `initRepoMeta()` and
   `relativeDate()` are gone from `assets/js/enhancements.js`.
   `_layouts/skill.html` reads `raw.githubusercontent.com` first (with a
   `HEAD`-branch fallback) instead of the rate-limited contents API.
4. **SEO lengths fixed.** Titles longer than 48 characters now drop the
   ` | YoPrompts` suffix so none exceed 60. Thirteen collection excerpts, two
   page descriptions and the Homestay prompt description were rewritten under
   160 characters; all 18 skill category pages got unique descriptions.
5. **Category pages repaired.** `_layouts/skill-category.html` and
   `_includes/faq.html` read the nonexistent `page.skill_category`; they now
   read `page.category`, which is what the 18 category pages actually set.
6. **Tag bloat pruned.** New `scripts/normalize_tags.py` lowercases tags,
   folds punctuation variants, merges aliases (case, plural, spelling), and
   drops tags used only once. 837 spellings fell to 321 distinct tags; the four
   single-use tags left are the only tag on their document and are kept so no
   card has an empty tag row.
7. **PWA icons added.** `assets/img/icon-192.png`, `icon-512.png` and
   `icon-512-maskable.png` were generated from the favicon geometry, listed in
   `manifest.webmanifest`, and `apple-touch-icon` was added to `head.html`.
8. **Feed now has entries.** `jekyll-feed` was removed (config, Gemfile, lock);
   `feed.xml` is a Liquid Atom feed of the newest 30 prompts. Head links to it.
9. **Security headers prepared.** `_headers` now includes HSTS and a CSP with
   the exact third-party origins used (Google Fonts, gtag, Utterances, jsDelivr,
   Hugging Face for the local WebLLM plugin). GitHub Pages still ignores the
   file; the README explains copying the values into a Cloudflare Transform Rule.
10. **Low items.** Do Not Track now blocks gtag even when `granted` is stored;
    `sw.js` no longer precaches `lab.js`; unused `_includes/partner-tools.html`,
    `_data/tool_icons.yml` and `_data/ai_directory_categories.yml` were deleted;
    `refresh_inventories.py` omits redirect/noindex pages from `all-urls.txt`;
    `/ai-agent-skills/` renders the trending row from six clones of the
    directory cards instead of a second 119-card grid.

## Remaining, requiring repo settings or a real build

- **Switch Pages to GitHub Actions** and set `PAGES_DEPLOY=true` to close the
  plugin gap (item 1 above). Needs repo admin; `gh` is not installed here.
- **Apply the headers at Cloudflare.** `_headers` is inert on GitHub Pages and
  Cloudflare Pages; the zone is proxied Cloudflare, so a Transform Rule or
  Worker is required. The CSP keeps `'unsafe-inline'` for inline scripts.
- **Regenerate `llms-full.txt` / `llms.txt` with a real build.**
  `refresh_inventories.py --check` compares them to the built pages, and this
  machine's Device Guard blocks `ruby.exe`, so the FAQ rewrites could not be
  re-rendered into `llms-full.txt`. Excerpt lines were patched by hand; run
  `bundle exec jekyll build && python3 scripts/refresh_inventories.py` in CI or
  locally once Ruby runs.
- `_site/` in the working tree is still stale and should be rebuilt before
  running `check_site.py`.
