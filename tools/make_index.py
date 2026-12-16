"""Builds the production index.html from preview/v6.src.html (the master source of the landing page).
Run from the repo root:  python3 tools/make_index.py"""
import re, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / 'preview' / 'v6.src.html').read_text()
import importlib.util
_spec = importlib.util.spec_from_file_location('vsite', root / 'tools' / 'site.py'); S = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(S)
s = S.links(s, 'home')

URL = 'https://www.vion-global.com/'
TITLE = 'VION | Building India\u2019s Missing Health Layer'
DESC = ('India tests its health once a year. VION is building the layer that reads it every day, learns your own normal, '
        'and tells your doctor when something changes.')

s = s.replace('BAND_SRC', '/assets/band.webp').replace('HARVARD_SRC', '/assets/harvard.webp').replace('ICMR_SRC', '/assets/icmr.webp')
s = re.sub(r'LOGO_([a-z]+)', lambda m: f'/assets/logos/{m.group(1)}.webp', s)
s = s.replace('THREE_BASE', 'https://cdn.jsdelivr.net/npm/three@0.187.0')

org = {
  "@context": "https://schema.org", "@type": "Organization",
  "name": "VION", "legalName": "VION Health Technologies Private Limited", "url": URL,
  "logo": URL + "icon-512.png", "image": URL + "og.png", "description": DESC,
  "slogan": "Building India’s missing health layer.",
  "foundingDate": "2026-04-08",
  "founders": [{"@type": "Person", "name": "Ark Patil", "jobTitle": "Founder & CEO", "url": URL + "team/ark-patil", "sameAs": ["https://www.linkedin.com/in/arkpatil/"]},
               {"@type": "Person", "name": "Suyash Pingale", "jobTitle": "Co-founder & COO", "url": URL + "team/suyash-pingale"}],
  "email": "contact@vion-global.com", "telephone": "+91-96654-37830",
  "identifier": {"@type": "PropertyValue", "propertyID": "CIN", "value": "U26511PN2026PTC254313"},
  "address": {"@type": "PostalAddress", "streetAddress": "Fl. No. 202, 2nd Floor, Arc Maestro, Sr. No. 1202/7, Deccan Gymkhana",
              "addressLocality": "Pune", "addressRegion": "Maharashtra", "postalCode": "411004", "addressCountry": "IN"},
  "contactPoint": [{"@type": "ContactPoint", "contactType": "enquiries", "email": "contact@vion-global.com",
                    "telephone": "+91-96654-37830", "areaServed": "IN"}],
  "sameAs": ["https://www.linkedin.com/company/vionhealthtechnologies/"],
  "award": ["All India Rank 2 (First Runner-Up), ISSS Awards 2024, IISc Bangalore"],
  "funder": {"@type": "Person", "name": "Shrikant Mitesh Bhangdiya", "jobTitle": "Managing Director, Sobhagya Mercantile Ltd"},
  "subjectOf": [{"@type": "NewsArticle", "headline": "पसीने की जांच से मिलेगी बीमारी की आहट, नैनो तकनीक और सेंसर से लैस स्मार्ट स्वेट बैंड को मिला पेटेंट", "inLanguage": "hi", "url": "https://www.naidunia.com/madhya-pradesh/jabalpur-early-signs-of-disease-to-be-detected-through-sweat-analysis-8482223", "datePublished": "2026-12-09", "author": {"@type": "Person", "name": "Deepti Muley"}, "publisher": {"@type": "Organization", "name": "Nai Dunia"}},
                {"@type": "NewsArticle", "headline": "न ब्लड सैंपल, न बार-बार जांच! जबलपुर के छात्र ने बनाया पसीने से सेहत का हाल बताने वाला स्मार्ट बैंड", "inLanguage": "hi", "url": "https://www.jagran.com/madhya-pradesh/jabalpur-jabalpur-student-invents-smart-sweat-band-for-health-monitoring-40463002.html", "datePublished": "2026-12-09", "publisher": {"@type": "Organization", "name": "Dainik Jagran"}},
                {"@type": "NewsArticle", "headline": "IIITDM Jabalpur Student Patents Smart Sweatband To Detect Disease: Beyond Blood Tests",
                 "url": "https://www.etvbharat.com/en/health/iiitdm-jabalpur-student-patents-smart-sweatband-to-detect-disease-beyond-blood-tests-enn26020303644",
                 "publisher": {"@type": "Organization", "name": "ETV Bharat"}},
                {"@type": "WebPage", "name": "VION Recognition", "url": URL + "recognition"},
                {"@type": "WebPage", "name": "VION Business", "url": URL + "business"}],
  "knowsAbout": ["sweat sensing", "wearable health monitoring", "personal biological baseline", "non-communicable disease", "preventive health"]
}
site = {"@context": "https://schema.org", "@type": "WebSite", "name": "VION", "alternateName": "VION Health Technologies", "url": URL}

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
<meta property="og:type" content="website">
<meta property="og:site_name" content="VION">
<meta property="og:locale" content="en_IN">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="{URL}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="VION: What happens in the 364 days between your blood tests?">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{URL}og.png">
<link rel="preload" as="image" href="/assets/band.webp" fetchpriority="high">
<script type="application/ld+json">{json.dumps(org, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(site, ensure_ascii=False)}</script>'''
s, n = re.subn(r'<title>.*?</title>', lambda m: head, s, count=1)
assert n == 1
# only the fonts the page uses
s = re.sub(r'family=Fraunces[^&]*&', '', s)
(root / 'index.html').write_text(s)
print('index.html', len(s))
