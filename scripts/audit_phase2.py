import os, glob, re, urllib.request, urllib.error, concurrent.futures, collections

BASE = '_site'

def page_url(f):
    rel = os.path.relpath(f, BASE).replace('\\', '/')
    if rel == 'index.html':
        return '/yoprompts/'
    if rel.endswith('/index.html'):
        return '/yoprompts/' + rel[:-10] + '/'
    return '/yoprompts/' + rel

html_files = glob.glob(BASE + '/**/*.html', recursive=True)

# --- 1. Do canonical mismatch target pages exist in the build? ---
print("=== CANONICAL TARGET EXISTENCE ===")
mismatches = [
    ('/yoprompts/prompts/api-docs-writer/', 'https://f9xr.org/yoprompts/prompts/api-reference-docs/'),
    ('/yoprompts/prompts/podcast-show-notes/', 'https://f9xr.org/yoprompts/prompts/podcast-episode-notes/'),
    ('/yoprompts/prompts/prompt-optimizer/', 'https://f9xr.org/yoprompts/prompts/prompt-rewrite/'),
]
existing = set()
for f in html_files:
    existing.add(page_url(f).rstrip('/'))
for page, can in mismatches:
    target = can.replace('https://f9xr.org', '').rstrip('/')
    print(f"  {page} -> {can} : target {'EXISTS in build' if target in existing else 'MISSING from build (404 risk!)'}")

# --- 2. Title / description length consistency ---
print("\n=== TITLE & DESCRIPTION LENGTHS ===")
tlens = []
dlens = []
too_long_titles = []
too_long_descs = []
short_descs = []
for f in html_files:
    with open(f, encoding='utf-8', errors='ignore') as fp:
        html = fp.read()
    t = re.search(r'<title>([^<]*)</title>', html)
    d = re.search(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']*)["\']', html)
    if t:
        tlens.append(len(t.group(1)))
        if len(t.group(1)) > 60:
            too_long_titles.append((page_url(f), len(t.group(1)), t.group(1)))
    if d:
        dlens.append(len(d.group(1)))
        if len(d.group(1)) > 160:
            too_long_descs.append((page_url(f), len(d.group(1))))
        elif len(d.group(1)) < 70:
            short_descs.append((page_url(f), len(d.group(1))))
import statistics
print(f"Titles: n={len(tlens)}, min={min(tlens)}, max={max(tlens)}, median={statistics.median(tlens)}")
print(f"Descriptions: n={len(dlens)}, min={min(dlens)}, max={max(dlens)}, median={statistics.median(dlens)}")
print(f"Titles >60 chars: {len(too_long_titles)}")
for p, l, t in too_long_titles[:5]:
    print(f"  {p} ({l} chars): {t}")
print(f"Descriptions >160 chars: {len(too_long_descs)}")
for p, l in too_long_descs[:5]:
    print(f"  {p} ({l} chars)")
print(f"Descriptions <70 chars: {len(short_descs)}")
for p, l in short_descs[:5]:
    print(f"  {p} ({l} chars)")

# --- 3. OG image coverage ---
print("\n=== OG/TWITTER CARD COVERAGE ===")
no_og_image = []
no_tw_card = []
for f in html_files:
    with open(f, encoding='utf-8', errors='ignore') as fp:
        html = fp.read()
    if 'property="og:image"' not in html and "property='og:image'" not in html:
        no_og_image.append(page_url(f))
    if 'name="twitter:card"' not in html and "name='twitter:card'" not in html:
        no_tw_card.append(page_url(f))
print(f"Pages without og:image: {len(no_og_image)} {no_og_image[:3]}")
print(f"Pages without twitter:card: {len(no_tw_card)} {no_tw_card[:3]}")

# --- 4. External link live check (exclude social share templates) ---
print("\n=== EXTERNAL LINK LIVE CHECK ===")
urls = set()
for f in html_files:
    with open(f, encoding='utf-8', errors='ignore') as fp:
        html = fp.read()
    for u in re.findall(r'href=["\'](https?://[^"\'>]+)["\']', html):
        d = u.split('//')[1].split('/')[0]
        if d in ('www.linkedin.com', 'twitter.com', 'www.facebook.com'):
            continue  # share templates, not destinations
        urls.add(u)
print(f"Unique non-social external URLs to test: {len(urls)}")

def check(u):
    req = urllib.request.Request(u, method='HEAD', headers={'User-Agent': 'Mozilla/5.0 yoprompts-audit'})
    try:
        r = urllib.request.urlopen(req, timeout=15)
        return (u, r.status)
    except urllib.error.HTTPError as e:
        return (u, e.code)
    except Exception:
        # retry with GET for servers that reject HEAD
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 yoprompts-audit'})
            r = urllib.request.urlopen(req, timeout=15)
            return (u, r.status)
        except urllib.error.HTTPError as e:
            return (u, e.code)
        except Exception:
            return (u, 'ERR')

results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
    for res in ex.map(check, sorted(urls)):
        results.append(res)

bad = [(u, s) for u, s in results if s not in (200, 301, 302, 303, 307, 308, 405, 429, 999)]
print(f"Checked {len(results)} URLs. Non-OK statuses:")
for u, s in bad:
    print(f"  {s}  {u}")
