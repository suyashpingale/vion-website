"""Builds the production Science page from preview/science.src.html into public/science/index.html.
Run from the repo root:  python3 tools/make_science.py"""
import re, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / 'preview' / 'science.src.html').read_text()
import importlib.util
_spec = importlib.util.spec_from_file_location('vsite', root / 'tools' / 'site.py'); S = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(S)
s = S.links(s, 'science')
_h = '<a href="/#answer">See how <em>VION</em> answers each one <i>→</i></a><small>TECHNOLOGY PAGE · COMING NEXT</small>'
assert s.count(_h) == 1
s = s.replace(_h, '<a href="/technology">See how <em>VION</em> answers each one <i>→</i></a>')

SITE = 'https://www.vion-global.com/'
URL = SITE + 'science'
TITLE = 'VION | The Science of Reading Sweat'
DESC = ('Why disease stays hidden for years, why one blood test a year is not enough, and why sweat was unreadable until now. '
        'Four questions, answered simply, with every claim linked to its source.')

s = re.sub(r'SLOGO_([a-z]+)', lambda m: f'/assets/science/{m.group(1)}.webp', s)
page = {"@context": "https://schema.org", "@type": "WebPage", "name": TITLE, "url": URL, "description": DESC,
        "inLanguage": "en-IN", "isPartOf": {"@type": "WebSite", "name": "VION", "url": SITE},
        "publisher": {"@type": "Organization", "name": "VION", "legalName": "VION Health Technologies Private Limited", "url": SITE, "logo": SITE + "icon-512.png"},
        "primaryImageOfPage": SITE + "og-science.png"}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "VION", "item": SITE},
    {"@type": "ListItem", "position": 2, "name": "The Science", "item": URL}]}
head = f'''<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{URL}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#F3F3F1">
<meta name="author" content="VION Health Technologies Private Limited">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="article">
<meta property="og:site_name" content="VION">
<meta property="og:locale" content="en_IN">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="{SITE}og-science.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="VION: Sweat carries your chemistry. Nobody could read it. Here is how we do.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{SITE}og-science.png">
<script type="application/ld+json">{json.dumps(page, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>'''
s, n = re.subn(r'<title>.*?</title>', lambda m: head, s, count=1)
assert n == 1
s = re.sub(r'family=Fraunces[^&]*&', '', s)
out = root / 'public' / 'science' / 'index.html'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(s)
print('public/science/index.html', len(s))
