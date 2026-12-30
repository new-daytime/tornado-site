"""Builds every service, hub and city page from tools/pages.py using the homepage's header and footer.
Run: python3 tools/build_pages.py   (Furnace Repair is built by build_furnace.py and kept as is.)
"""
import json, re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pages import SERVICES, HUBS, CITIES, IMG, REGIONS

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOMAIN = 'https://[NEW DOMAIN]'
TEL = 'tel:+18187405813'
BOOK = 'https://online-booking.workiz.com/?ac=2ca59ffdc14c8a6026d37cc3ae2945dc880f34bf35ef12141bcb3db3a766ed13&source=website'
NT = ' target="_blank" rel="noopener"'

home = (ROOT / 'index.html').read_text()
HEAD = home[:home.index('<body>') + len('<body>')]
i = home.index('<div style="background: #C81E28; color: #FFFFFF; font-size: 13px')
TOP_HOME = home[i:home.index('</header>') + len('</header>')]
BOTTOM = home[home.index('<footer'):home.index('</body>')]

NAMES = {s['path']: s['name'] for s in SERVICES}
NAMES.update({h['path']: h['name'] for h in HUBS})
NAMES['furnace-repair'] = 'Furnace Repair'
HUB_OF = {'Cooling': 'cooling', 'Heating': 'heating', 'Air Quality': 'air-quality'}
CITY_LIST = ['Van Nuys', 'Sherman Oaks', 'Encino', 'Tarzana', 'Woodland Hills', 'Studio City', 'North Hollywood', 'Northridge',
             'Reseda', 'Canoga Park', 'Chatsworth', 'Burbank', 'Glendale', 'Pasadena', 'Beverly Hills', 'Santa Monica']
BUILT_CITIES = {c['city']: c['path'] for c in CITIES}


def top():  # header with links that work from a page one folder deep
    return re.sub(r'href="(?!https?:|tel:|#|\.\./)([^"]*)"', lambda m: 'href="../' + ('' if m.group(1) == './' else m.group(1)) + '"', TOP_HOME)


def head(title, desc, ld):
    h = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', HEAD, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', h, count=1)
    scripts = ''.join('<script type="application/ld+json">' + json.dumps(x) + '</script>\n' for x in ld)
    return h.replace('</head>', scripts + '</head>', 1).replace('<body>', '<body>\n<div style="font-family: Inter, sans-serif; color: #0A1628; background: #FFFFFF">', 1)


def bottom():
    return re.sub(r'href="(?!https?:|tel:|#|\.\./)([^"]*)"', r'href="../\1"', BOTTOM)


def kicker(t, dark=False):
    return f'<p style="font-size:13px;font-weight:700;letter-spacing:.14em;color:{"#FF8A8F" if dark else "#C81E28"}">{t}</p>'


def h2(t):
    return f'<h2 style="font-size:38px;font-style:italic;font-weight:800;line-height:1.05">{t}</h2>'


def breadcrumb_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n, "name": name, "item": DOMAIN + url} for n, (name, url) in enumerate(items, 1)]}


def service_ld(name, path):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": name,
            "url": f"{DOMAIN}/{path}/", "areaServed": "Los Angeles and the San Fernando Valley",
            "provider": {"@type": "HVACBusiness", "name": "Tornado HVAC", "telephone": "+1-818-740-5813"}}


def hero(img, crumbs, kick, h1a, h1b, sub, primary, secondary, note):
    src, alt = IMG[img]
    crumb_html = ' › '.join(f'<a href="{u}" style="color:#B9C6D8">{n}</a>' if u else n for n, u in crumbs)
    return f'''<section style="position:relative;background:#0A1628;color:#fff;overflow:hidden">
<img src="{src}" alt="{alt}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:relative;background:linear-gradient(90deg,#0A1628 0%,#0A1628 50%,rgba(10,22,40,.5) 100%)">
<div style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-direction:column;gap:20px">
<p style="font-size:13px;color:#B9C6D8">{crumb_html}</p>
{kicker(kick, True)}
<h1 class="hero-h1" style="font-size:56px;line-height:1.02;font-style:italic;font-weight:800;max-width:760px">{h1a} <span style="color:#FF4A52">{h1b}</span></h1>
<p style="font-size:18px;line-height:1.5;color:#D5DEEA;max-width:620px">{sub}</p>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a href="{TEL}" style="background:#E1252F;color:#fff;font-weight:700;padding:15px 24px;border-radius:999px;font-size:16px">{primary}</a><a href="{BOOK}"{NT} style="border:2px solid #fff;color:#fff;font-weight:700;padding:13px 22px;border-radius:999px;font-size:16px">{secondary}</a></div>
<p style="font-size:14px;color:#B9C6D8">{note}</p>
</div></div></section>'''


GAS = '<section style="background:#FFF4E0;border-bottom:1px solid #F5D9A8"><div style="max-width:1240px;margin:0 auto;padding:16px 24px;font-size:15px;color:#7C2D12;line-height:1.5"><b>Smell gas?</b> Don\'t touch light switches or the thermostat. Leave the house now and call SoCalGas at 1-800-427-2200 or 911. Call us once you\'re safe.</div></section>'
TRUST = '<section style="background:#F2F5F9;border-top:1px solid #DDE4EE;border-bottom:1px solid #DDE4EE"><div style="max-width:1240px;margin:0 auto;padding:22px 24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;font-size:14px;font-weight:600;color:#22324A"><p>★ 5.0 on Google</p><p>Licensed &amp; insured · CSLB #1118482</p><p>All major brands serviced</p><p>Residential &amp; commercial</p></div></section>'
OFFER = f'''<div style="background:#F2F5F9;border-radius:14px;padding:18px"><p style="font-family:Barlow,sans-serif;font-style:italic;font-weight:800;font-size:30px;color:#C81E28">$1,000 OFF</p><p style="font-weight:700">a complete new HVAC system</p><p style="font-size:13px;color:#5A6779;margin-top:4px">Financing available. Terms confirmed with your estimate.</p></div>'''

STEPS = {
    'repair': [('Call or book online', 'Tell us what it\'s doing and when it started.'), ('We diagnose it', 'A licensed tech finds the actual cause first.'), ('You approve the price', 'Written options before any work starts.'), ('Fixed and tested', 'We test the system before we leave.')],
    'install': [('Free estimate', 'We look at your home and what you need.'), ('Clear options', 'Good, better, best, with prices and financing.'), ('Clean install', 'Our own crew, old equipment hauled away.'), ('Walkthrough', 'We test everything and show you how it works.')],
    'maint': [('Book a visit', 'Pick a time that works.'), ('Inspect and clean', 'Full checklist, top to bottom.'), ('Your report', 'What we found, what can wait, what can\'t.'), ('Runs better', 'Fewer surprises, longer system life.')],
    'specialty': [('Call or book online', 'Tell us what you need.'), ('We inspect', 'We look first and explain what we see.'), ('You approve the price', 'Written price before work starts.'), ('Done right', 'We clean up and check our work.')],
    'emergency': [('Call (818) 740-5813', 'Any time, day or night.'), ('Stay safe', 'We tell you what to shut off while you wait.'), ('Tech on the way', 'We dispatch the next available tech.'), ('Price first', 'You approve before repairs start.')],
    'commercial': [('Call or book', 'Tell us about the building and units.'), ('Site assessment', 'Equipment, access and tenant schedules.'), ('Written scope', 'Clear price and timeline.'), ('Service and follow-up', 'Repairs, replacements or a maintenance plan.')],
}
PROB_TITLE = {'repair': ("WHAT'S IT DOING?", 'Pick the problem, book the fix', 'Book a repair →'),
              'install': ('WHAT WE INSTALL', 'Pick what fits your home', 'Get a free estimate →'),
              'maint': ("WHAT'S INCLUDED", 'Every tune-up covers this', 'Book a tune-up →'),
              'specialty': ('WHAT WE HANDLE', 'Pick what you need', 'Book it →'),
              'emergency': ('CALL NOW IF', 'These can\'t wait', 'Call now →'),
              'commercial': ('WHAT WE HANDLE', 'For buildings of every size', 'Discuss your project →')}


def cards(items, cta, link):
    return ''.join(f'<a href="{link}"{NT if link == BOOK else ""} style="background:#fff;border:1px solid #DDE4EE;border-radius:14px;padding:18px;color:#0A1628;display:flex;flex-direction:column;gap:6px"><b style="font-size:17px">{a}</b><span style="font-size:14px;color:#3B4A60;line-height:1.5">{b}</span><span style="font-size:14px;font-weight:700;color:#C81E28">{cta}</span></a>' for a, b in items)


def steps(kind):
    return ''.join(f'<div style="background:#12233D;border-radius:14px;padding:18px"><p style="font-family:Barlow,sans-serif;font-style:italic;font-weight:800;font-size:28px;color:#FF4A52">0{n}</p><p style="font-weight:700;font-size:16px;margin-top:6px">{a}</p><p style="font-size:14px;color:#B9C6D8;margin-top:4px;line-height:1.5">{b}</p></div>' for n, (a, b) in enumerate(STEPS[kind], 1))


def faq(items):
    return ''.join(f'<details style="background:#fff;border:1px solid #DDE4EE;border-radius:12px;padding:16px 18px"><summary style="font-weight:700;cursor:pointer">{q}</summary><p style="margin-top:10px;font-size:15px;color:#3B4A60;line-height:1.55">{a}</p></details>' for q, a in items)


def pills(paths):
    return ''.join(f'<a href="../{p}/" style="border:1px solid #DDE4EE;border-radius:999px;padding:10px 16px;font-weight:600;font-size:14px;color:#0A1628;background:#fff">{NAMES.get(p, p)}</a>' for p in paths if p in NAMES)


def cities_line(label):
    out = []
    for c in CITY_LIST:
        out.append(f'<a href="../{BUILT_CITIES[c]}/" style="color:#C81E28">{c}</a>' if c in BUILT_CITIES else c)
    return f'{kicker(label)}<p style="font-size:14px;line-height:1.9;color:#C81E28;font-weight:600">{" · ".join(out)}</p>'


def cta_band(title):
    return f'''<section style="background:#C81E28;color:#fff"><div style="max-width:1240px;margin:0 auto;padding:52px 24px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:20px"><h2 style="font-size:38px;font-style:italic;font-weight:800;line-height:1.05;max-width:640px">{title}</h2>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a href="{TEL}" style="background:#fff;color:#C81E28;font-weight:800;padding:16px 26px;border-radius:999px;font-size:17px">(818) 740-5813</a><a href="{BOOK}"{NT} style="border:2px solid #fff;color:#fff;font-weight:700;padding:14px 24px;border-radius:999px;font-size:17px">Book Online</a></div></div></section>'''


def write(path, html):
    out = ROOT / path / 'index.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(html + '</div>\n</body>\n</html>\n')


CTA_TITLE = {'repair': 'Broken today? We can usually be there today.', 'install': 'Ready for a new system? Get your free estimate.',
             'maint': 'Book your tune-up before you need a repair.', 'specialty': 'Get it handled. Call or book online.',
             'emergency': 'Call now. (818) 740-5813.', 'commercial': 'Tell us about your building.'}


def build_service(s):
    k, p = s['kind'], s['path']
    hub = HUB_OF.get(s['cat'])
    crumbs = [('Home', '../')] + ([(s['cat'], f'../{hub}/')] if hub else [(s['cat'], None)]) + [(s['name'], None)]
    ld_crumbs = [('Home', '/')] + ([(s['cat'], f'/{hub}/')] if hub else []) + [(s['name'], f'/{p}/')]
    primary = 'Call (818) 740-5813'
    secondary = {'install': 'Free Estimate →', 'maint': 'Book a Tune-Up →', 'emergency': 'Book Online →'}.get(k, 'Book Now →')
    note = f'{s["name"]} starting at [PRICE] · CSLB License #1118482' if k not in ('install', 'commercial', 'emergency') else ('Free estimates · Financing available · CSLB License #1118482' if k == 'install' else 'CSLB License #1118482')
    pk, pt, pc = PROB_TITLE[k]
    link = TEL if k == 'emergency' else BOOK
    side_img = IMG['install' if k == 'install' else 'indoor']
    mid = ''
    if k in ('repair', 'install'):
        txt = ('If it\'s older and needs repairs every year, a new system can cost less over time. We\'ll show you both prices so you can decide.' if k == 'repair'
               else 'Every install comes with a clear written quote, options at different price points, and financing if you want it.')
        mid = f'''<section style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-wrap:wrap;gap:36px;align-items:center">
<div style="flex:1 1 440px;display:flex;flex-direction:column;gap:14px">{kicker("REPAIR OR REPLACE?" if k == "repair" else "NEW SYSTEM OFFER")}{h2("Sometimes new saves more" if k == "repair" else "Save on a complete system")}
<p style="font-size:16px;color:#3B4A60;line-height:1.55">{txt}</p>{OFFER}
<a href="{BOOK}"{NT} style="align-self:flex-start;background:#0A1628;color:#fff;font-weight:700;padding:14px 24px;border-radius:999px">Get a free quote</a></div>
<div style="flex:1 1 420px"><img src="{side_img[0]}" alt="{side_img[1]}" loading="lazy" style="width:100%;height:340px;object-fit:cover;border-radius:14px"></div></section>'''
    elif k == 'maint':
        mid = f'''<section style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-wrap:wrap;gap:36px;align-items:center">
<div style="flex:1 1 440px;display:flex;flex-direction:column;gap:14px">{kicker("PROTECTION PLAN")}{h2("Never forget a tune-up")}
<p style="font-size:16px;color:#3B4A60;line-height:1.55">The Tornado Protection Plan covers your regular tune-ups so your system gets checked on schedule. Ask about plan details when you book.</p>
<a href="{BOOK}"{NT} style="align-self:flex-start;background:#0A1628;color:#fff;font-weight:700;padding:14px 24px;border-radius:999px">Ask about the plan</a></div>
<div style="flex:1 1 420px"><img src="{side_img[0]}" alt="{side_img[1]}" loading="lazy" style="width:100%;height:340px;object-fit:cover;border-radius:14px"></div></section>'''
    body = f'''
{top()}
{hero(s["img"], crumbs, f"{s['name'].upper()} · LOS ANGELES &amp; THE VALLEY", s["h1"][0], s["h1"][1], s["sub"], primary, secondary, note)}
{GAS if s.get("gas") else ""}
<section style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-direction:column;gap:24px">
<div style="display:flex;flex-direction:column;gap:10px">{kicker(pk)}{h2(pt)}</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px">{cards(s["probs"], pc, link)}</div></section>
<section style="background:#0A1628;color:#fff"><div style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-direction:column;gap:24px">
<div style="display:flex;flex-direction:column;gap:10px">{kicker("HOW IT WORKS", True)}<h2 style="font-size:38px;font-style:italic;font-weight:800;line-height:1.05">No surprises, start to finish</h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px">{steps(k)}</div></div></section>
{mid}
{TRUST}
<section style="max-width:880px;margin:0 auto;padding:64px 24px;display:flex;flex-direction:column;gap:14px">{kicker(s["name"].upper() + " FAQ")}{h2("Common questions")}{faq(s["faq"])}</section>
<section style="max-width:1240px;margin:0 auto;padding:0 24px 64px;display:flex;flex-direction:column;gap:18px">
{kicker("RELATED SERVICES")}<div style="display:flex;flex-wrap:wrap;gap:10px">{pills(s["related"])}</div>
{cities_line(s["name"].upper() + " NEAR YOU")}</section>
{cta_band(CTA_TITLE[k])}
{bottom()}'''
    title = f'{s["name"]} in Los Angeles &amp; the Valley | Tornado HVAC'
    desc = f'{s["sub"][:120].rstrip(". ")}. Call (818) 740-5813.'
    write(p, head(title, desc, [service_ld(s['name'], p), breadcrumb_ld(ld_crumbs)]) + body)


def build_hub(h):
    kids = [(c, NAMES[c]) for c in h['children']]
    desc_of = {s['path']: s['sub'] for s in SERVICES}
    desc_of['furnace-repair'] = 'Same-day furnace repair from local, licensed techs. Clear price before we start.'
    grid = ''.join(f'<a href="../{c}/" style="background:#fff;border:1px solid #DDE4EE;border-radius:14px;padding:20px;color:#0A1628;display:flex;flex-direction:column;gap:8px"><b style="font-size:19px">{n}</b><span style="font-size:14px;color:#3B4A60;line-height:1.5">{desc_of.get(c, "")}</span><span style="font-size:14px;font-weight:700;color:#C81E28">See details →</span></a>' for c, n in kids)
    body = f'''
{top()}
{hero(h["img"], [("Home", "../"), (h["name"], None)], h["name"].upper() + " · LOS ANGELES &amp; THE VALLEY", h["h1"][0], h["h1"][1], h["sub"], "Call (818) 740-5813", "Book Online →", "CSLB License #1118482 · Financing available")}
<section style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-direction:column;gap:24px">
<div style="display:flex;flex-direction:column;gap:10px">{kicker("OUR " + h["name"].upper() + " SERVICES")}{h2("Pick what you need")}</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px">{grid}</div></section>
{TRUST}
<section style="max-width:1240px;margin:0 auto;padding:48px 24px 64px">{cities_line(h["name"].upper() + " SERVICE NEAR YOU")}</section>
{cta_band("Not sure what you need? Call and we'll figure it out.")}
{bottom()}'''
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": f'{h["name"]} services', "url": f'{DOMAIN}/{h["path"]}/'},
          breadcrumb_ld([('Home', '/'), (h['name'], f'/{h["path"]}/')])]
    write(h['path'], head(f'{h["name"]} Services in Los Angeles &amp; the Valley | Tornado HVAC', f'{h["sub"]} Call (818) 740-5813.', ld) + body)


def build_city(c):
    city = c['city']
    svc = ['furnace-repair', 'ac-repair', 'ac-install', 'mini-split-install', 'furnace-install', 'air-duct-repair', 'water-heater-install', '24-7-emergency-services']
    grid = ''.join(f'<a href="../{p}/" style="background:#fff;border:1px solid #DDE4EE;border-radius:14px;padding:18px;color:#0A1628;display:flex;justify-content:space-between;align-items:center;font-weight:700">{NAMES[p]} in {city}<span style="color:#C81E28">→</span></a>' for p in svc)
    proof = f'''<section style="background:#F2F5F9"><div style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-direction:column;gap:20px">
{kicker("RECENT " + city.upper() + " JOBS")}{h2("Real work in " + city)}
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px">
''' + ''.join(f'<div style="background:#fff;border:2px dashed #C9D3E0;border-radius:14px;padding:22px;color:#5A6779;font-size:14px;line-height:1.5"><b style="color:#0A1628">[JOB PHOTO {n}]</b><br>Real {city} job: photo, what we did, neighborhood. Needed from the team.</div>' for n in (1, 2, 3)) + f'''</div>
<div style="background:#fff;border:2px dashed #C9D3E0;border-radius:14px;padding:22px;color:#5A6779;font-size:14px"><b style="color:#0A1628">[{city.upper()} CUSTOMER REVIEWS]</b> Real Google reviews from {city} customers go here, quoted with permission.</div>
</div></section>'''
    note = (f'''<section style="background:#FFF4E0;border-bottom:1px solid #F5D9A8"><div style="max-width:1240px;margin:0 auto;padding:18px 24px;font-size:15px;color:#7C2D12;line-height:1.55"><b>Preview note (removed before launch):</b> This page is built and ready. To rank in Google for {city}, it needs real proof: 2-3 jobs we did in {city} (photo + what we did) and reviews from {city} customers. Next step: pull past {city} customers from Workiz/GHL and send them a review request.</div></section>''' if c.get('preview') else '')
    body = f'''
{top()}
{hero("van", [("Home", "../"), ("Service Areas", "../service-areas/"), (city, None)], "HVAC SERVICE · " + city.upper(), "Heating &amp; AC in", city + ".", "Local techs for AC, furnace, mini-split, duct and water heater work in " + city + ". Price before we start.", "Call (818) 740-5813", "Book Online →", "CSLB License #1118482 · Same-day service when available")}
{note}
<section style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-wrap:wrap;gap:36px">
<div style="flex:1 1 460px;display:flex;flex-direction:column;gap:14px">{kicker("ABOUT " + city.upper())}{h2("Your " + city + " HVAC team")}
<p style="font-size:16px;color:#3B4A60;line-height:1.6">{c["area"]}</p>
<p style="font-size:14px;color:#5A6779"><b>Nearby we also serve:</b> {", ".join(c["nearby"])}</p></div>
<div style="flex:1 1 420px;display:grid;gap:10px">{grid}</div></section>
{proof}
{TRUST}
{cta_band("Need HVAC help in " + city + "? Call now.")}
{bottom()}'''
    ld = [{"@context": "https://schema.org", "@type": "Service", "name": f"HVAC services in {city}", "serviceType": "HVAC repair and installation",
           "url": f'{DOMAIN}/{c["path"]}/', "areaServed": {"@type": "City", "name": f"{city}, CA"},
           "provider": {"@type": "HVACBusiness", "name": "Tornado HVAC", "telephone": "+1-818-740-5813"}},
          breadcrumb_ld([('Home', '/'), ('Service Areas', '/service-areas/'), (city, f'/{c["path"]}/')])]
    write(c['path'], head(f'HVAC Services in {city}, CA | Tornado HVAC', f'AC, furnace, mini-split and duct service in {city}. Local licensed techs. Call (818) 740-5813.', ld) + body)


def build_areas():
    blocks = ''
    for region, (slugs, blurb) in REGIONS.items():
        links = ''.join(f'<a href="../hvac-services-{sl}/" style="border:1px solid #DDE4EE;border-radius:999px;padding:10px 16px;font-weight:600;font-size:14px;color:#0A1628;background:#fff">{c["city"]}</a>'
                        for sl in slugs for c in CITIES if c['path'] == f'hvac-services-{sl}')
        blocks += f'<div style="display:flex;flex-direction:column;gap:12px">{kicker(region.upper())}<p style="font-size:15px;color:#3B4A60;max-width:760px">{blurb}</p><div style="display:flex;flex-wrap:wrap;gap:10px">{links}</div></div>'
    body = f'''
{top()}
{hero("van", [("Home", "../"), ("Service Areas", None)], "SERVICE AREAS", "HVAC service across", "Los Angeles.", "Based in Van Nuys, serving the San Fernando Valley, the Westside and Central and East LA.", "Call (818) 740-5813", "Book Online →", "Call to confirm service for your ZIP code")}
<section style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-direction:column;gap:40px">{blocks}</section>
{TRUST}
{cta_band("Not sure we cover your area? Call and ask.")}
{bottom()}'''
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Tornado HVAC service areas", "url": f"{DOMAIN}/service-areas/"},
          breadcrumb_ld([("Home", "/"), ("Service Areas", "/service-areas/")])]
    write("service-areas", head("HVAC Service Areas | Tornado HVAC", "Heating and AC service across the San Fernando Valley, the Westside and Central LA. Call (818) 740-5813.", ld) + body)


if __name__ == '__main__':
    for s in SERVICES:
        build_service(s)
    for h in HUBS:
        build_hub(h)
    for c in CITIES:
        build_city(c)
    build_areas()
    print(f'built {len(SERVICES)} service, {len(HUBS)} hub, {len(CITIES)} city pages')
