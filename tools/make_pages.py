"""Builds the production Technology, Team and founder profile pages from their preview sources.
Run from the repo root:  python3 tools/make_pages.py"""
import re, json, pathlib
import importlib.util
root = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('vsite', root / 'tools' / 'site.py'); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
SITE = S.SITE
team_assets = json.loads((root / 'tools' / 'team_assets.json').read_text())
tech_assets = json.loads((root / 'tools' / 'tech_assets.json').read_text())

def write(path, s):
    out = root / 'public' / path / 'index.html'; out.parent.mkdir(parents=True, exist_ok=True); out.write_text(s); print(f'public/{path}/index.html', len(s))

def finish(s, head):
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', '', s, flags=re.S)
    s, n = re.subn(r'<title>.*?</title>', lambda m: head, s, count=1, flags=re.S); assert n == 1
    s = re.sub(r'family=Fraunces[^&]*&', '', s)
    left = re.findall(r'(?:src|href)="(?!https?:|/|#|mailto:|tel:|data:)[^"]*"', s); assert not left, left[:5]
    return s

def team_tokens(s):
    pat = re.compile(r'(?<![A-Za-z0-9+/])(' + '|'.join(sorted(team_assets, key=len, reverse=True)) + r')(?![A-Za-z0-9+/])')
    return pat.sub(lambda m: team_assets[m.group(1)], s)

ARK = SITE + 'team/ark-patil'; SUY = SITE + 'team/suyash-pingale'; TEAM = SITE + 'team'; TECH = SITE + 'technology'
ark = {"@type": "Person", "@id": ARK + "#person", "name": "Ark Patil", "url": ARK, "image": SITE + "assets/team/ark-patil.jpg",
       "jobTitle": "Founder & Chief Executive Officer", "email": "ark@vion-global.com",
       "description": "Founder and Chief Executive Officer of VION Health Technologies and inventor of the VION band.",
       "worksFor": S.ORG, "alumniOf": {"@type": "CollegeOrUniversity", "name": "IIITDM Jabalpur", "url": "https://www.iiitdmj.ac.in/"},
       "award": ["All India Rank 2 (First Runner-Up), ISSS Awards 2024, IISc Bangalore", "Institute-wide letter of recognition, Director, IIITDM Jabalpur", "International Second Prize, Together 7.0",
                 "International Distinction Award, Hult Prize Global Entrepreneurship Bootcamp", "Founder’s Day Honouree, IIITDM Jabalpur"],
       "memberOf": [{"@type": "Organization", "name": "TiE Global"}, {"@type": "Organization", "name": "Institute of Smart Structures and Systems"}],
       "knowsAbout": ["sweat sensing", "wearable health monitoring", "medical devices", "smart manufacturing"],
       "sameAs": ["https://www.linkedin.com/in/arkpatil/"],
       "subjectOf": [{"@type": "NewsArticle", "headline": "पसीने की जांच से मिलेगी बीमारी की आहट, नैनो तकनीक और सेंसर से लैस स्मार्ट स्वेट बैंड को मिला पेटेंट", "inLanguage": "hi", "url": "https://www.naidunia.com/madhya-pradesh/jabalpur-early-signs-of-disease-to-be-detected-through-sweat-analysis-8482223", "datePublished": "2026-12-09", "author": {"@type": "Person", "name": "Deepti Muley"}, "publisher": {"@type": "Organization", "name": "Nai Dunia"}},
                     {"@type": "NewsArticle", "headline": "न ब्लड सैंपल, न बार-बार जांच! जबलपुर के छात्र ने बनाया पसीने से सेहत का हाल बताने वाला स्मार्ट बैंड", "inLanguage": "hi", "url": "https://www.jagran.com/madhya-pradesh/jabalpur-jabalpur-student-invents-smart-sweat-band-for-health-monitoring-40463002.html", "datePublished": "2026-12-09", "publisher": {"@type": "Organization", "name": "Dainik Jagran"}},
                     {"@type": "NewsArticle", "headline": "IIITDM Jabalpur Student Patents Smart Sweatband To Detect Disease: Beyond Blood Tests",
                      "url": "https://www.etvbharat.com/en/health/iiitdm-jabalpur-student-patents-smart-sweatband-to-detect-disease-beyond-blood-tests-enn26020303644",
                      "publisher": {"@type": "Organization", "name": "ETV Bharat"}},
                     {"@type": "VideoObject", "name": "ETV Bharat video report", "contentUrl": "https://www.facebook.com/ETVBharatMadhyaPradesh/videos/1237401924514861/",
                      "thumbnailUrl": SITE + "assets/recognition/etv-video.webp", "uploadDate": "2026-02-03"},
                     {"@type": "WebPage", "name": "ISSS Awards 2024 results", "url": "https://isssonline.in/awards/"},
                     {"@type": "WebPage", "name": "VION Recognition", "url": SITE + "recognition"}]}
suy = {"@type": "Person", "@id": SUY + "#person", "name": "Suyash Pingale", "url": SUY, "image": SITE + "assets/team/suyash-pingale.jpg",
       "jobTitle": "Co-founder & Chief Operating Officer", "email": "suyash@vion-global.com",
       "description": "Co-founder, Chief Operating Officer and Director of VION Health Technologies.",
       "worksFor": S.ORG, "alumniOf": {"@type": "CollegeOrUniversity", "name": "IIITDM Jabalpur", "url": "https://www.iiitdmj.ac.in/"},
       "award": ["National selection, The Next Big Thing by Razorpay", "Selected for publication, World Brand Design Society"],
       "knowsAbout": ["design", "operations", "brand strategy", "wearable health monitoring"],
       "subjectOf": [{"@type": "VideoObject", "name": "VION founders film", "contentUrl": "https://youtu.be/HErfC9UwJvo", "embedUrl": "https://www.youtube-nocookie.com/embed/HErfC9UwJvo", "thumbnailUrl": "https://i.ytimg.com/vi/HErfC9UwJvo/hqdefault.jpg"},
                     {"@type": "WebPage", "name": "VION Recognition", "url": SITE + "recognition"}]}

# ---------- Technology
s = (root / 'preview' / 'technology.src.html').read_text()
for k in sorted(tech_assets, key=len, reverse=True):
    v = tech_assets[k]; s = s.replace(k, json.dumps(v) if isinstance(v, list) else v)
s = S.links(s, 'technology')
T = 'VION | The Technology: One Band, Four Layers of Signal'
D = ('How the VION band follows one drop of sweat from skin to answer, reads four layers of signal, learns your own normal '
     'and flags a change to your doctor. With the bench result that shows the readout works.')
ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": T, "url": TECH, "description": D, "inLanguage": "en-IN",
       "isPartOf": {"@type": "WebSite", "name": "VION", "url": SITE}, "publisher": S.ORG, "primaryImageOfPage": SITE + "og.png"},
      S.crumbs([("VION", SITE), ("The Technology", TECH)])]
write('technology', finish(s, S.head(T, D, TECH, SITE + 'og.png', 'VION: the band that reads your body every day.', ld, 'article', '#0D0D0D',
      '<link rel="preload" as="image" href="/assets/tech/band-on.webp" fetchpriority="high">\n')))

# ---------- Team
s = team_tokens((root / 'preview' / 'team.src.html').read_text()); s = S.links(s, 'team')
T = 'VION | The Team: Founders and Advisors'
D = ('The people building VION: founders Ark Patil and Suyash Pingale, clinical advisor Dr Sudhir Shetkar (DM Cardiology, AIIMS), '
     'Dr Avinash Ravi Raja and Prof. Puneet Tandon of IIITDM Jabalpur.')
people = [ark, suy,
          {"@type": "Person", "name": "Dr Sudhir Shetkar", "jobTitle": "Clinical Advisor", "sameAs": ["https://esc365.escardio.org/person/262806"]},
          {"@type": "Person", "name": "Dr Avinash Ravi Raja", "jobTitle": "Co-Investigator", "sameAs": ["http://faculty.iiitdmj.ac.in/faculty/avinash.raviraja", "https://in.linkedin.com/in/dr-avinash-ravi-raja-235a9222"]},
          {"@type": "Person", "name": "Prof. Puneet Tandon", "jobTitle": "Institutional Advisor", "sameAs": ["http://faculty.iiitdmj.ac.in/faculty/ptandon", "https://www.linkedin.com/in/puneettandon01/", "https://orcid.org/0000-0001-7146-023X"]}]
ld = [{"@context": "https://schema.org", "@type": "AboutPage", "name": T, "url": TEAM, "description": D, "inLanguage": "en-IN",
       "isPartOf": {"@type": "WebSite", "name": "VION", "url": SITE}, "publisher": S.ORG,
       "mainEntity": dict(S.ORG, founder=[{"@id": ark["@id"]}, {"@id": suy["@id"]}], member=people)},
      S.crumbs([("VION", SITE), ("The Team", TEAM)])]
write('team', finish(s, S.head(T, D, TEAM, SITE + 'assets/team/ark-patil.jpg', 'The VION team.', ld)))

# ---------- Founder profiles
for slug, person, T, D in [
    ('ark-patil', ark, 'Ark Patil | Founder & CEO, VION',
     'Ark Patil is the Founder and Chief Executive Officer of VION Health Technologies and inventor of the VION band. All India Rank 2, ISSS National Innovation Awards; inventor on five Indian patent applications; Honorary Charter Member, TiE Global.'),
    ('suyash-pingale', suy, 'Suyash Pingale | Co-founder & COO, VION',
     'Suyash Pingale is the Co-founder, Chief Operating Officer and a Director of VION Health Technologies. He designed the VION band with its inventor and built the company around it.')]:
    s = team_tokens((root / 'preview' / f'{slug}.src.html').read_text()); s = S.links(s, 'team', here=False)
    url = SITE + 'team/' + slug
    ld = [{"@context": "https://schema.org", "@type": "ProfilePage", "name": T, "url": url, "description": D, "inLanguage": "en-IN",
           "isPartOf": {"@type": "WebSite", "name": "VION", "url": SITE}, "mainEntity": dict(person, **{"@context": "https://schema.org"})},
          S.crumbs([("VION", SITE), ("The Team", TEAM), (person["name"], url)])]
    write('team/' + slug, finish(s, S.head(T, D, url, person["image"], person["name"] + ', VION.', ld, 'profile')))

# ---------- Business
BIZ = SITE + 'business'
s = (root / 'preview' / 'business.src.html').read_text(); s = S.links(s, 'business')
T = 'VION | The Business: How VION Scales'
D = ('How VION scales: one band read every day, hospital programmes of 500 members, 4,650 NABH-accredited hospitals in India, '
     'each market opened by its approval, and a model that is hard to copy.')
ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": T, "url": BIZ, "description": D, "inLanguage": "en-IN",
       "isPartOf": {"@type": "WebSite", "name": "VION", "url": SITE}, "publisher": S.ORG, "about": S.ORG},
      S.crumbs([("VION", SITE), ("The Business", BIZ)])]
write('business', finish(s, S.head(T, D, BIZ, SITE + 'og.png', 'VION: how it scales.', ld)))

# ---------- Recognition
REC = SITE + 'recognition'
rec_assets = {'RCAATRE': 'aatre', 'RCDIRECTOR': 'director', 'RCDEOGAONKAR': 'deogaonkar', 'RCSHETKAR': 'shetkar', 'RCTANDON': 'tandon',
              'RCBHANGDIYA': 'bhangdiya', 'RCISSSSTAGE': 'isss-stage', 'RCISSSTALK': 'isss-talk', 'RCISSSCERT': 'isss-certificate',
              'RCISSSMOMENT': 'isss-moment', 'RCENDORSE': 'iiitdm-endorsement', 'RCIIITDMPOST': 'iiitdm-post', 'RCETVVIDEO': 'etv-video',
              'RCETVARTICLE': 'etv-article', 'RCETVLOGO': 'etv-logo', 'RCNDLOGO': 'naidunia-logo', 'RCJGLOGO': 'jagran-logo', 'RCJGPHOTO': 'jagran-photo'}
s = (root / 'preview' / 'recognition.src.html').read_text()
for k in sorted(rec_assets, key=len, reverse=True):
    s = s.replace(k, '/assets/recognition/' + rec_assets[k] + '.webp')
s = S.links(s, 'recognition')
T = 'VION | Recognition: Awarded, Endorsed and Backed'
D = ('The people who stand behind VION: All India Rank 2 at the ISSS Awards (IISc Bangalore), presented in the presence of Padma Vibhushan '
     'Dr V. K. Aatre; endorsed by PDPM IIITDM Jabalpur; vouched for by Dr Milind Deogaonkar; guided by Dr Sudhir Shetkar; covered by Nai Dunia, Dainik Jagran, '
     'ETV Bharat and Rajasthan Patrika; backed by Shrikant Mitesh Bhangdiya.')
P = lambda name, title, same, desc=None: {k: v for k, v in {"@type": "Person", "name": name, "jobTitle": title, "sameAs": same, "description": desc}.items() if v}
mentions = [
    P("Dr V. K. Aatre", "Former Director General, DRDO; Founder President, ISSS", ["https://en.wikipedia.org/wiki/V._K._Aatre"], "Padma Vibhushan"),
    P("Prof. Navakanta Bhat", "Professor, Indian Institute of Science", ["https://www.infosysprize.org/laureates/2018/navakanta-bhat.html"], "Infosys Prize laureate, 2018"),
    P("Prof. Bhartendu K. Singh", "Director, PDPM IIITDM Jabalpur", ["https://www.iiitdmj.ac.in/"]),
    P("Dr Milind Deogaonkar", "Director, Neurosurgery, Manipal Hospitals", ["https://www.manipalhospitals.com/mukundapur/doctors/dr-milind-deogaonkar-neurosurgeon/"]),
    P("Dr Sudhir Suryakant Shetkar", "Clinical Advisor, VION", ["https://www.medicoverhospitals.in/doctors/dr-sudhir-suryakant-shetkar", "https://esc365.escardio.org/person/262806"]),
    P("Prof. Puneet Tandon", "Institutional Advisor, VION", ["http://faculty.iiitdmj.ac.in/faculty/ptandon", "https://www.linkedin.com/in/puneettandon01/"]),
    P("Shrikant Mitesh Bhangdiya", "Managing Director, Sobhagya Mercantile Ltd", ["https://www.sobhagyaltd.com/about-us.php", "https://themksgroup.com/about-us.php"], "Investor in VION"),
]
news = [
    {"@type": "NewsArticle", "headline": "पसीने की जांच से मिलेगी बीमारी की आहट, नैनो तकनीक और सेंसर से लैस स्मार्ट स्वेट बैंड को मिला पेटेंट", "inLanguage": "hi", "url": "https://www.naidunia.com/madhya-pradesh/jabalpur-early-signs-of-disease-to-be-detected-through-sweat-analysis-8482223", "datePublished": "2026-12-09", "author": {"@type": "Person", "name": "Deepti Muley"}, "publisher": {"@type": "Organization", "name": "Nai Dunia"}},
    {"@type": "NewsArticle", "headline": "न ब्लड सैंपल, न बार-बार जांच! जबलपुर के छात्र ने बनाया पसीने से सेहत का हाल बताने वाला स्मार्ट बैंड", "inLanguage": "hi", "url": "https://www.jagran.com/madhya-pradesh/jabalpur-jabalpur-student-invents-smart-sweat-band-for-health-monitoring-40463002.html", "datePublished": "2026-12-09", "publisher": {"@type": "Organization", "name": "Dainik Jagran"}},
    {"@type": "NewsArticle", "headline": "IIITDM Jabalpur Student Patents Smart Sweatband To Detect Disease: Beyond Blood Tests",
     "url": "https://www.etvbharat.com/en/health/iiitdm-jabalpur-student-patents-smart-sweatband-to-detect-disease-beyond-blood-tests-enn26020303644",
     "datePublished": "2026-02-03", "publisher": {"@type": "Organization", "name": "ETV Bharat"}},
    {"@type": "VideoObject", "name": "Jabalpur के Engineer ने बनाया शानदार बैंड", "description": "ETV Bharat video report with Ark Patil.",
     "contentUrl": "https://www.facebook.com/ETVBharatMadhyaPradesh/videos/1237401924514861/", "uploadDate": "2026-02-03",
     "thumbnailUrl": SITE + "assets/recognition/etv-video.webp", "publisher": {"@type": "Organization", "name": "ETV Bharat"}},
    {"@type": "VideoObject", "name": "VION founders film", "description": "Ark Patil and Suyash Pingale on why they are building VION.",
     "embedUrl": "https://www.youtube-nocookie.com/embed/HErfC9UwJvo", "contentUrl": "https://youtu.be/HErfC9UwJvo",
     "thumbnailUrl": "https://i.ytimg.com/vi/HErfC9UwJvo/hqdefault.jpg"}]
ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": T, "url": REC, "description": D, "inLanguage": "en-IN",
       "isPartOf": {"@type": "WebSite", "name": "VION", "url": SITE}, "publisher": S.ORG,
       "about": [S.ORG, {"@id": ARK + "#person"}, {"@id": SUY + "#person"}], "mentions": mentions, "hasPart": news},
      S.crumbs([("VION", SITE), ("Recognition", REC)])]
write('recognition', finish(s, S.head(T, D, REC, SITE + 'assets/recognition/isss-stage.webp', 'Ark Patil receiving the ISSS award, CMTI Bengaluru.', ld)))
