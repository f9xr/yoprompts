import os
import glob
import re
from html.parser import HTMLParser
from collections import defaultdict

class AuditParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []
        self.links = []
        self.titles = []
        self.h1s = []
        self.h2s = []
        self.meta_desc = []
        self.canonicals = []
        self.og_title = []
        self.og_desc = []
        self.og_image = []
        self.twitter_title = []
        self.twitter_card = []
        self.in_title = False
        self.in_h1 = False
        self.in_h2 = False
        self.current_h1 = []
        self.current_h2 = []
        self.current_title = []

    def handle_starttag(self, tag, attrs):
        attr_dict = {k.lower(): v for k, v in attrs}
        if tag == 'title':
            self.in_title = True
            self.current_title = []
        elif tag == 'h1':
            self.in_h1 = True
            self.current_h1 = []
        elif tag == 'h2':
            self.in_h2 = True
            self.current_h2 = []
        elif tag == 'img':
            self.images.append({
                'src': attr_dict.get('src'),
                'alt': attr_dict.get('alt'),
                'has_alt': 'alt' in attr_dict,
                'width': attr_dict.get('width'),
                'height': attr_dict.get('height'),
                'loading': attr_dict.get('loading'),
                'decoding': attr_dict.get('decoding'),
                'class': attr_dict.get('class')
            })
        elif tag == 'a':
            href = attr_dict.get('href')
            if href:
                self.links.append({
                    'href': href,
                    'text': '',
                    'rel': attr_dict.get('rel')
                })
        elif tag == 'link':
            if attr_dict.get('rel') == 'canonical':
                self.canonicals.append(attr_dict.get('href'))
        elif tag == 'meta':
            name = attr_dict.get('name', '').lower()
            prop = attr_dict.get('property', '').lower()
            content = attr_dict.get('content')
            if name == 'description':
                self.meta_desc.append(content)
            elif prop == 'og:title':
                self.og_title.append(content)
            elif prop == 'og:description':
                self.og_desc.append(content)
            elif prop == 'og:image':
                self.og_image.append(content)
            elif name == 'twitter:title':
                self.twitter_title.append(content)
            elif name == 'twitter:card':
                self.twitter_card.append(content)

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
            self.titles.append(''.join(self.current_title).strip())
        elif tag == 'h1':
            self.in_h1 = False
            self.h1s.append(''.join(self.current_h1).strip())
        elif tag == 'h2':
            self.in_h2 = False
            self.h2s.append(''.join(self.current_h2).strip())

    def handle_data(self, data):
        if self.in_title:
            self.current_title.append(data)
        elif self.in_h1:
            self.current_h1.append(data)
        elif self.in_h2:
            self.current_h2.append(data)

def run_audit():
    html_files = glob.glob('_site/**/*.html', recursive=True)
    print(f"Total HTML files analyzed: {len(html_files)}")
    
    site_data = {}
    all_images = []
    all_internal_links = []
    all_external_links = []

    # Map file paths to simulated URLs
    # _site/index.html -> /yoprompts/
    # _site/about/index.html -> /yoprompts/about/
    url_to_file = {}
    file_to_url = {}

    for f in html_files:
        rel = os.path.relpath(f, '_site').replace('\\', '/')
        if rel == 'index.html':
            url_path = '/yoprompts/'
        elif rel.endswith('/index.html'):
            url_path = '/yoprompts/' + rel[:-10] + '/'
        elif rel.endswith('.html'):
            url_path = '/yoprompts/' + rel
        else:
            url_path = '/yoprompts/' + rel
        url_to_file[url_path] = f
        file_to_url[f] = url_path

    # Parse all files
    for f in html_files:
        url_path = file_to_url[f]
        with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
            content = fp.read()
        parser = AuditParser()
        parser.feed(content)
        
        site_data[url_path] = {
            'file': f,
            'titles': parser.titles,
            'h1s': parser.h1s,
            'h2s': parser.h2s,
            'meta_desc': parser.meta_desc,
            'canonicals': parser.canonicals,
            'og_title': parser.og_title,
            'og_desc': parser.og_desc,
            'og_image': parser.og_image,
            'twitter_title': parser.twitter_title,
            'images': parser.images,
            'links': parser.links
        }

        for img in parser.images:
            img['page_url'] = url_path
            all_images.append(img)

        for lnk in parser.links:
            href = lnk['href']
            lnk['page_url'] = url_path
            if href.startswith('http://') or href.startswith('https://'):
                all_external_links.append(lnk)
            elif href.startswith('/') or href.startswith('#') or href.startswith('mailto:') or href.startswith('tel:'):
                all_internal_links.append(lnk)
            else:
                all_internal_links.append(lnk)

    print("\n--- 1. SEO INFORMATION CONSISTENCY AUDIT ---")
    
    # 1.1 Titles
    pages_without_title = [u for u, d in site_data.items() if not d['titles'] or not d['titles'][0]]
    pages_with_multiple_titles = [u for u, d in site_data.items() if len(d['titles']) > 1]
    title_map = defaultdict(list)
    for u, d in site_data.items():
        if d['titles']:
            title_map[d['titles'][0]].append(u)
    duplicate_titles = {t: urls for t, urls in title_map.items() if len(urls) > 1}

    print(f"Pages without title tag: {len(pages_without_title)}")
    if pages_without_title:
        print("  Sample:", pages_without_title[:5])
    print(f"Pages with multiple title tags: {len(pages_with_multiple_titles)}")
    print(f"Duplicate title clusters: {len(duplicate_titles)}")
    for t, urls in list(duplicate_titles.items())[:5]:
        print(f"  Title: '{t}' -> {len(urls)} pages (e.g. {urls[0]})")

    # 1.2 H1 Headings
    pages_without_h1 = [u for u, d in site_data.items() if not d['h1s']]
    pages_with_multiple_h1 = [u for u, d in site_data.items() if len(d['h1s']) > 1]
    print(f"Pages without H1: {len(pages_without_h1)}")
    if pages_without_h1:
        print("  Sample without H1:", pages_without_h1[:5])
    print(f"Pages with multiple H1: {len(pages_with_multiple_h1)}")
    if pages_with_multiple_h1:
        print(f"  Sample with multiple H1: {len(pages_with_multiple_h1)}")
        for u in pages_with_multiple_h1[:3]:
            print(f"    Page {u} H1s: {site_data[u]['h1s']}")

    # 1.3 Title vs H1 consistency
    mismatch_title_h1 = []
    for u, d in site_data.items():
        if d['titles'] and d['h1s']:
            t = d['titles'][0].lower()
            h = d['h1s'][0].lower()
            core_t = t.split('|')[0].split('—')[0].strip()
            if core_t not in h and h not in core_t:
                mismatch_title_h1.append((u, d['titles'][0], d['h1s'][0]))
    print(f"Pages where core Title and H1 diverge significantly: {len(mismatch_title_h1)}")
    for u, t, h in mismatch_title_h1[:5]:
        print(f"  {u} -> Title: '{t}' | H1: '{h}'")

    # 1.4 Meta Descriptions
    pages_without_desc = [u for u, d in site_data.items() if not d['meta_desc'] or not d['meta_desc'][0]]
    desc_map = defaultdict(list)
    for u, d in site_data.items():
        if d['meta_desc'] and d['meta_desc'][0]:
            desc_map[d['meta_desc'][0]].append(u)
    duplicate_descs = {desc: urls for desc, urls in desc_map.items() if len(urls) > 1}
    print(f"Pages without meta description: {len(pages_without_desc)}")
    if pages_without_desc:
        print("  Sample without description:", pages_without_desc[:5])
    print(f"Duplicate meta description clusters: {len(duplicate_descs)}")
    for desc, urls in list(duplicate_descs.items())[:5]:
        print(f"  Desc: '{desc[:60]}...' -> {len(urls)} pages (e.g. {urls[0]})")

    # 1.5 Canonicals
    pages_without_canonical = [u for u, d in site_data.items() if not d['canonicals']]
    canonical_mismatches = []
    for u, d in site_data.items():
        if d['canonicals']:
            can = d['canonicals'][0]
            expected = f"https://f9xr.org{u}"
            if can.rstrip('/') != expected.rstrip('/'):
                canonical_mismatches.append((u, can, expected))
    print(f"Pages without canonical tag: {len(pages_without_canonical)}")
    print(f"Pages with mismatched canonical tag: {len(canonical_mismatches)}")
    if canonical_mismatches:
        for u, can, exp in canonical_mismatches[:5]:
            print(f"  {u} -> Canonical: '{can}' vs Expected: '{exp}'")

    # 1.6 OG & Twitter Card Consistency
    og_title_mismatch = 0
    for u, d in site_data.items():
        if d['titles'] and d['og_title'] and d['titles'][0] != d['og_title'][0]:
            og_title_mismatch += 1
    print(f"Pages with OG title differing from <title>: {og_title_mismatch}")

    print("\n--- 2. BROKEN LINKS AUDIT ---")
    broken_internal = []
    broken_anchors = []
    
    page_ids = defaultdict(set)
    for u, d in site_data.items():
        with open(d['file'], 'r', encoding='utf-8', errors='ignore') as fp:
            html = fp.read()
        ids = set(re.findall(r'id=[\"\x27]([^\s\"\x27>]+)[\"\x27]', html))
        page_ids[u] = ids

    for lnk in all_internal_links:
        href = lnk['href']
        from_url = lnk['page_url']
        if href.startswith('#'):
            target_id = href[1:]
            if target_id and target_id not in page_ids[from_url]:
                broken_anchors.append((from_url, href))
        elif href.startswith('/yoprompts'):
            parts = href.split('#')
            base = parts[0]
            anchor = parts[1] if len(parts) > 1 else None
            target_file = None
            if base in url_to_file:
                target_file = url_to_file[base]
                target_url = base
            elif (base + '/') in url_to_file:
                target_file = url_to_file[base + '/']
                target_url = base + '/'
            elif base.rstrip('/') in url_to_file:
                target_file = url_to_file[base.rstrip('/')]
                target_url = base.rstrip('/')
            else:
                asset_rel = base.replace('/yoprompts/', '', 1)
                asset_path = os.path.join('_site', asset_rel.replace('/', os.sep))
                if os.path.exists(asset_path):
                    target_file = asset_path
                    target_url = base

            if not target_file:
                broken_internal.append((from_url, href, "404 Target Not Found"))
            elif anchor and target_url in page_ids:
                if anchor not in page_ids[target_url]:
                    broken_anchors.append((from_url, href))

    print(f"Total internal links tested: {len(all_internal_links)}")
    print(f"Broken internal links (404s within YoPrompts): {len(broken_internal)}")
    if broken_internal:
        for from_u, h, reason in broken_internal[:10]:
            print(f"  From {from_u} -> {h} ({reason})")
    print(f"Broken anchor links (#id missing): {len(broken_anchors)}")
    if broken_anchors:
        for from_u, h in broken_anchors[:10]:
            print(f"  From {from_u} -> {h}")

    print("\n--- 3. IMAGE SEO AUDIT ---")
    print(f"Total image tags checked: {len(all_images)}")
    missing_alt = [img for img in all_images if not img['has_alt']]
    empty_alt = [img for img in all_images if img['has_alt'] and (not img['alt'] or img['alt'].strip() == '')]
    missing_dimensions = [img for img in all_images if not img['width'] or not img['height']]
    missing_lazy = [img for img in all_images if not img['loading']]
    
    formats = defaultdict(int)
    for img in all_images:
        src = img['src'] or ''
        ext = os.path.splitext(src.split('?')[0])[1].lower()
        formats[ext] += 1

    print(f"Images missing alt attribute entirely: {len(missing_alt)}")
    if missing_alt:
        for img in missing_alt[:5]:
            print(f"  Page: {img['page_url']} | Src: {img['src']}")
    print(f"Images with empty alt attribute (alt=\"\"): {len(empty_alt)}")
    if empty_alt:
        for img in empty_alt[:5]:
            print(f"  Page: {img['page_url']} | Src: {img['src']}")
    print(f"Images missing width or height attributes: {len(missing_dimensions)}")
    if missing_dimensions:
        for img in missing_dimensions[:5]:
            print(f"  Page: {img['page_url']} | Src: {img['src']} | W: {img['width']} H: {img['height']}")
    print(f"Images missing loading attribute (no lazy/eager): {len(missing_lazy)}")
    print(f"Image format breakdown: {dict(formats)}")

    missing_image_files = []
    for img in all_images:
        src = img['src'] or ''
        if src.startswith('/yoprompts/'):
            rel_src = src.replace('/yoprompts/', '', 1).split('?')[0].split('#')[0]
            local_path = os.path.join('_site', rel_src.replace('/', os.sep))
            if not os.path.exists(local_path):
                missing_image_files.append((img['page_url'], src))

    print(f"Broken image references (image file does not exist in build): {len(missing_image_files)}")
    if missing_image_files:
        for p, s in missing_image_files[:10]:
            print(f"  Page: {p} -> Missing image file: {s}")

if __name__ == '__main__':
    run_audit()
