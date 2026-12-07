"""Shared pieces for every production page: navigation, footer links, link rewriting and the <head> block.
Keeping them here means each page cross-links to every other page in the same way."""
import re, json

SITE = 'https://www.vion-global.com/'
ORG = {"@type": "Organization", "name": "VION", "legalName": "VION Health Technologies Private Limited",
       "url": SITE, "logo": SITE + "icon-512.png"}
PAGES = [('home', '/', 'Home'), ('science', '/science', 'Science'), ('technology', '/technology', 'Technology'), ('team', '/team', 'Team'), ('business', '/business', 'Business'), ('recognition', '/recognition', 'Recognition')]
EXPLORE = [('/', 'Home'), ('/science', 'The science'), ('/technology', 'The technology'), ('/team', 'The team'),
           ('/team/ark-patil', 'Ark Patil'), ('/team/suyash-pingale', 'Suyash Pingale'), ('/business', 'The business'), ('/recognition', 'Recognition'), ('/#behind', 'Behind VION'), ('/#contact', 'Talk to us')]

def nav(cur, here=True):
    out = []
    for key, href, label in PAGES:
        if key == cur and here:
            out.append(f'<a class="cur" href="#top" aria-current="page">{label}</a>')
        elif key == cur:
            out.append(f'<a class="cur" href="{href}">{label}</a>')
        else:
            out.append(f'<a href="{href}">{label}</a>')
    talk = '#contact' if cur == 'home' and here else '/#contact'
    return '<div class="links">\n        ' + ''.join(out) + f'<a class="mtalk" href="{talk}">Talk to us</a>\n      </div>'

def explore():
    return '<h4>EXPLORE</h4>\n        <ul>' + ''.join(f'<li><a href="{h}">{l}</a></li>' for h, l in EXPLORE) + '</ul>'

def links(s, cur, here=True):
    """Rewrite preview-style links to production routes, and install the shared nav and footer list."""
    s = re.sub(r'href="(science|technology|team|business|recognition)\.html(#[^"]*)?"', lambda m: f'href="/{m.group(1)}{m.group(2) or ""}"', s)
    for a, b in [('href="index.html#', 'href="/#'), ('href="index.html"', 'href="/"'), ('href="science.html"', 'href="/science"'),
                 ('href="technology.html"', 'href="/technology"'), ('href="team.html"', 'href="/team"'),
                 ('href="ark-patil.html"', 'href="/team/ark-patil"'), ('href="suyash-pingale.html"', 'href="/team/suyash-pingale"')]:
        s = s.replace(a, b)
    s, n = re.subn(r'<div class="links">.*?</div>', lambda m: nav(cur, here), s, count=1, flags=re.S); assert n == 1
    s, n = re.subn(r'<h4>EXPLORE</h4>\s*<ul>.*?</ul>', lambda m: explore(), s, count=1, flags=re.S); assert n == 1
    return s

def crumbs(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(trail)]}

def head(title, desc, url, image, image_alt, ld, og_type='website', theme='#F3F3F1', extra=''):
    blocks = '\n'.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f'''<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="{theme}">
<meta name="author" content="VION Health Technologies Private Limited">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="VION">
<meta property="og:locale" content="en_IN">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{image}">
<meta property="og:image:alt" content="{image_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{image}">
{extra}{blocks}'''
