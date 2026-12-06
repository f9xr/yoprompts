import glob
import os
import re
from collections import Counter

# 1. Investigate Broken Links
print("=== INVESTIGATING BROKEN LINKS ===")
with open('scripts/deep_audit.py', 'r') as f:
    pass

# Read deep_audit broken links by pattern
# Let's re-run link checking and categorize
html_files = glob.glob('_site/**/*.html', recursive=True)
url_set = set()
for f in html_files:
    rel = f.replace('_site\\', '').replace('_site/', '').replace('\\', '/')
    if rel == 'index.html':
        url_set.add('/yoprompts/')
    elif rel.endswith('/index.html'):
        url_set.add('/yoprompts/' + rel[:-10] + '/')
    else:
        url_set.add('/yoprompts/' + rel)

broken_links_by_target = Counter()
broken_sources = {}

for f in html_files:
    rel = f.replace('_site\\', '').replace('_site/', '').replace('\\', '/')
    page_u = '/yoprompts/' + ('' if rel == 'index.html' else (rel[:-10] + '/' if rel.endswith('/index.html') else rel))
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        html = fp.read()
    hrefs = re.findall(r'href=[\"\']([^\"\'>]+)[\"\']', html)
    for h in hrefs:
        if h.startswith('/yoprompts'):
            clean_h = h.split('#')[0]
            base_clean = clean_h.split('?')[0]
            # normalize trailing slash check
            exists = (base_clean in url_set) or ((base_clean + '/') in url_set) or (base_clean.rstrip('/') in url_set)
            # check asset
            if not exists:
                asset_p = '_site' + base_clean.replace('/yoprompts', '')
                if os.path.exists(asset_p):
                    exists = True
            if not exists:
                broken_links_by_target[h] += 1
                if h not in broken_sources:
                    broken_sources[h] = page_u

print(f"Unique broken internal link targets: {len(broken_links_by_target)}")
for target, count in broken_links_by_target.most_common(20):
    print(f"  Target: {target} (linked {count} times, e.g. from {broken_sources[target]})")

# 2. Investigate Canonical Mismatches
print("\n=== INVESTIGATING CANONICAL MISMATCHES ===")
mismatched_files = [
    '_prompts/api-docs-writer.md',
    '_prompts/podcast-show-notes.md',
    '_prompts/prompt-optimizer.md',
]
for mf in mismatched_files:
    if os.path.exists(mf):
        with open(mf, 'r', encoding='utf-8') as fp:
            print(f"--- {mf} ---")
            lines = [l.strip() for l in fp.readlines()[:15]]
            print("\n".join(lines))

# 3. Investigate the 18 pages with duplicate description
print("\n=== INVESTIGATING DUPLICATE DESCRIPTIONS ===")
import json
with open('_config.yml', 'r', encoding='utf-8') as fp:
    cfg = fp.read()
m = re.search(r'description:\s*>-\s*\n\s*(.+)', cfg)
default_desc = m.group(1).strip() if m else ""
print(f"Site default description: {default_desc[:50]}...")

dup_desc_pages = []
for f in html_files:
    rel = f.replace('_site\\', '').replace('_site/', '').replace('\\', '/')
    page_u = '/yoprompts/' + ('' if rel == 'index.html' else (rel[:-10] + '/' if rel.endswith('/index.html') else rel))
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        html = fp.read()
    descs = re.findall(r'<meta\s+name=[\"\']description[\"\']\s+content=[\"\']([^\"\'>]+)[\"\']', html)
    if descs and descs[0].startswith('Ready-made AI prompts crafted by F9XR Team'):
        dup_desc_pages.append(page_u)

print(f"Pages falling back to site-wide default description ({len(dup_desc_pages)} pages):")
for p in dup_desc_pages[:10]:
    print(" ", p)

# 4. Investigate Images (135 with empty alt and missing loading)
print("\n=== INVESTIGATING IMAGES WITH EMPTY ALT ===")
empty_alt_images = Counter()
empty_alt_examples = {}
for f in html_files:
    rel = f.replace('_site\\', '').replace('_site/', '').replace('\\', '/')
    page_u = '/yoprompts/' + ('' if rel == 'index.html' else (rel[:-10] + '/' if rel.endswith('/index.html') else rel))
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        html = fp.read()
    # find img tags with empty alt
    matches = re.finditer(r'<img\s+([^>]+)>', html)
    for m in matches:
        tag = m.group(0)
        src_m = re.search(r'src=[\"\']([^\"\'>]+)[\"\']', tag)
        alt_m = re.search(r'alt=[\"\']([^\"\'>]*)[\"\']', tag)
        if alt_m and alt_m.group(1).strip() == '':
            src = src_m.group(1) if src_m else 'unknown'
            empty_alt_images[src] += 1
            if src not in empty_alt_examples:
                empty_alt_examples[src] = (page_u, tag)

for src, cnt in empty_alt_images.most_common():
    print(f"  Empty alt on {src} ({cnt} times). Example tag on {empty_alt_examples[src][0]}:")
    print(f"    {empty_alt_examples[src][1]}")

# 5. External Link Health Check
print("\n=== CHECKING EXTERNAL LINKS IN REPO ===")
external_urls = set()
for f in html_files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        html = fp.read()
    for lnk in re.findall(r'href=[\"\'](https?://[^\"\'>]+)[\"\']', html):
        # filter to key domains or third-party links
        if not lnk.startswith('https://f9xr.org/yoprompts'):
            external_urls.add(lnk)

print(f"Total unique external URLs referenced: {len(external_urls)}")
# Let's inspect external links by domain
domain_counts = Counter()
for u in external_urls:
    d = u.split('//')[1].split('/')[0]
    domain_counts[d] += 1
print("Top linked external domains:")
for d, c in domain_counts.most_common(10):
    print(f"  {d}: {c} links")
