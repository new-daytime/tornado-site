"""Builds furnace-repair/index.html (the service page template) from the homepage's header and footer."""
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
s = (ROOT / 'index.html').read_text()
head = s[:s.index('<body>') + len('<body>')]
i = s.index('<div style="background: #C81E28; color: #FFFFFF; font-size: 13px')
j = s.index('</header>') + len('</header>')
TOP = re.sub(r'href="(?!https?:|tel:|#|\.\./)([^"]*)"', lambda m: 'href="../' + ('' if m.group(1) == './' else m.group(1)) + '"', s[i:j])
bottom = re.sub(r'href="(?!https?:|tel:|#|\.\./)([^"]*)"', r'href="../\1"', s[s.index('<footer'):s.index('</body>')])

TEL = 'tel:+18187405813'
BOOK = 'https://online-booking.workiz.com/?ac=2ca59ffdc14c8a6026d37cc3ae2945dc880f34bf35ef12141bcb3db3a766ed13&source=website'
U = 'https://tornadohvacca.com/wp-content/uploads/2026/12/'
NEWTAB = ' target="_blank" rel="noopener"'


def H2(kicker, title):
    return (f'<p style="font-size:13px;font-weight:700;letter-spacing:.14em;color:#C81E28">{kicker}</p>'
            f'<h2 style="font-size:38px;font-style:italic;font-weight:800;line-height:1.05">{title}</h2>')


symptoms = [
    ("No heat at all", "The furnace won't start, or the thermostat calls for heat and nothing happens."),
    ("Blowing cold air", "The fan runs but the air never warms up."),
    ("Keeps shutting off", "It starts, runs a few minutes, then stops (short cycling)."),
    ("Some rooms stay cold", "It runs, but parts of the house never get warm."),
    ("Strange noise or smell", "Banging, squealing or a burning smell when it kicks on."),
    ("Pilot or igniter trouble", "Clicking with no flame, or a pilot that won't stay lit."),
]
sym_html = ''.join(
    f'<a href="{BOOK}"{NEWTAB} style="background:#fff;border:1px solid #DDE4EE;border-radius:14px;padding:18px;color:#0A1628;display:flex;flex-direction:column;gap:6px">'
    f'<b style="font-size:17px">{a}</b><span style="font-size:14px;color:#3B4A60;line-height:1.5">{b}</span>'
    f'<span style="font-size:14px;font-weight:700;color:#C81E28">Book a repair →</span></a>' for a, b in symptoms)

steps = [
    ("Call or book online", "Tell us what the furnace is doing and when it started."),
    ("We diagnose it", "A licensed tech finds the actual cause before any work starts."),
    ("You approve the price", "Written options up front: repair it, or compare replacement."),
    ("Heat back on", "We fix it and test the system before we leave."),
]
step_html = ''.join(
    f'<div style="background:#12233D;border-radius:14px;padding:18px"><p style="font-family:Barlow,sans-serif;font-style:italic;font-weight:800;font-size:28px;color:#FF4A52">0{n}</p>'
    f'<p style="font-weight:700;font-size:16px;margin-top:6px">{a}</p><p style="font-size:14px;color:#B9C6D8;margin-top:4px;line-height:1.5">{b}</p></div>'
    for n, (a, b) in enumerate(steps, 1))

faq = [
    ("Why is my furnace blowing cold air?", "Common causes are a thermostat set to fan \"on\", a dirty filter that trips a safety switch, or an ignition problem. If a new filter and the thermostat setting don't fix it, book a diagnostic."),
    ("Can my furnace be repaired instead of replaced?", "Often, yes. We'll tell you what's wrong and what the repair costs. If replacement makes more sense, we'll show both options side by side."),
    ("How much does furnace repair cost?", "It depends on the part, labor and access. You get a written price before any work starts."),
    ("Why does my furnace keep shutting off?", "Usually a clogged filter, a dirty flame sensor, or a system that's overheating. A tech can pinpoint it in one visit."),
    ("What should I tell the technician?", "What it's doing, when it started, any noises or smells, and the furnace brand and age if you know them."),
]
faq_html = ''.join(
    f'<details style="background:#fff;border:1px solid #DDE4EE;border-radius:12px;padding:16px 18px"><summary style="font-weight:700;cursor:pointer">{q}</summary>'
    f'<p style="margin-top:10px;font-size:15px;color:#3B4A60;line-height:1.55">{a}</p></details>' for q, a in faq)
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

related = [("Furnace Installation", "furnace-install"), ("Furnace Maintenance", "furnace-maintenance"), ("Heat Pump Repair", "heat-pump-repair"), ("24/7 Emergency HVAC", "24-7-emergency-services")]
rel_html = ''.join(f'<a href="../{p}/" style="border:1px solid #DDE4EE;border-radius:999px;padding:10px 16px;font-weight:600;font-size:14px;color:#0A1628;background:#fff">{t}</a>' for t, p in related)
cities = "<a href=\"../hvac-services-van-nuys/\" style=\"color:#C81E28\">Van Nuys</a> · Sherman Oaks · Encino · Tarzana · Woodland Hills · Studio City · North Hollywood · Northridge · Reseda · Canoga Park · Chatsworth · Burbank · Glendale · Pasadena · Beverly Hills · Santa Monica"

body = f'''
{TOP}
<section style="position:relative;background:#0A1628;color:#fff;overflow:hidden">
<img src="{U}photo-0-33164a59.jpg" alt="Tornado HVAC technician on a heating job" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:relative;background:linear-gradient(90deg,#0A1628 0%,#0A1628 50%,rgba(10,22,40,.5) 100%)">
<div style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-direction:column;gap:20px">
<p style="font-size:13px;color:#B9C6D8"><a href="../" style="color:#B9C6D8">Home</a> › <a href="../heating/" style="color:#B9C6D8">Heating</a> › Furnace Repair</p>
<p style="font-size:13px;font-weight:700;letter-spacing:.14em;color:#FF8A8F">FURNACE REPAIR · LOS ANGELES &amp; THE VALLEY</p>
<h1 class="hero-h1" style="font-size:56px;line-height:1.02;font-style:italic;font-weight:800;max-width:720px">Furnace out? We'll get your <span style="color:#FF4A52">heat back on.</span></h1>
<p style="font-size:18px;line-height:1.5;color:#D5DEEA;max-width:600px">Same-day furnace repair from local, licensed techs. Clear price before we start, every brand serviced.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a href="{TEL}" style="background:#E1252F;color:#fff;font-weight:700;padding:15px 24px;border-radius:999px;font-size:16px">Call (818) 740-5813</a><a href="{BOOK}"{NEWTAB} style="border:2px solid #fff;color:#fff;font-weight:700;padding:13px 22px;border-radius:999px;font-size:16px">Book a Repair →</a></div>
<p style="font-size:14px;color:#B9C6D8">Furnace repair starting at [PRICE] · CSLB License #1118482</p>
</div></div></section>
<section style="background:#FFF4E0;border-bottom:1px solid #F5D9A8"><div style="max-width:1240px;margin:0 auto;padding:16px 24px;font-size:15px;color:#7C2D12;line-height:1.5"><b>Smell gas?</b> Don't touch light switches or the thermostat. Leave the house now and call SoCalGas at 1-800-427-2200 or 911. Call us once you're safe.</div></section>
<section style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-direction:column;gap:24px">
<div style="display:flex;flex-direction:column;gap:10px">{H2("WHAT'S YOUR FURNACE DOING?", "Pick the problem, book the fix")}</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px">{sym_html}</div>
</section>
<section style="background:#0A1628;color:#fff"><div style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-direction:column;gap:24px">
<div style="display:flex;flex-direction:column;gap:10px"><p style="font-size:13px;font-weight:700;letter-spacing:.14em;color:#FF8A8F">HOW A REPAIR VISIT WORKS</p><h2 style="font-size:38px;font-style:italic;font-weight:800;line-height:1.05">No surprises, start to finish</h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px">{step_html}</div>
</div></section>
<section style="max-width:1240px;margin:0 auto;padding:64px 24px;display:flex;flex-wrap:wrap;gap:36px;align-items:center">
<div style="flex:1 1 440px;display:flex;flex-direction:column;gap:14px">{H2("REPAIR OR REPLACE?", "Sometimes a new furnace saves more")}
<p style="font-size:16px;color:#3B4A60;line-height:1.55">If your furnace needs repairs every winter or your gas bills keep climbing, a new system can cost less over time. We'll show you both prices so you can decide.</p>
<div style="background:#F2F5F9;border-radius:14px;padding:18px"><p style="font-family:Barlow,sans-serif;font-style:italic;font-weight:800;font-size:30px;color:#C81E28">$1,000 OFF</p><p style="font-weight:700">a complete new HVAC system</p><p style="font-size:13px;color:#5A6779;margin-top:4px">Financing available. Terms confirmed with your estimate.</p></div>
<a href="{BOOK}"{NEWTAB} style="align-self:flex-start;background:#0A1628;color:#fff;font-weight:700;padding:14px 24px;border-radius:999px">Get a free replacement quote</a></div>
<div style="flex:1 1 420px;display:grid;grid-template-columns:1fr 1fr;gap:12px"><img src="{U}img-5351-8a7e8db3.jpg" alt="Tornado technician installing equipment and ductwork" loading="lazy" style="width:100%;height:260px;object-fit:cover;border-radius:14px"><img src="{U}wave-5-63f253fe.jpg" alt="Close-up of HVAC electrical components" loading="lazy" style="width:100%;height:260px;object-fit:cover;border-radius:14px"></div>
</section>
<section style="background:#F2F5F9;border-top:1px solid #DDE4EE;border-bottom:1px solid #DDE4EE"><div style="max-width:1240px;margin:0 auto;padding:22px 24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;font-size:14px;font-weight:600;color:#22324A"><p>★ 5.0 on Google</p><p>Licensed &amp; insured · CSLB #1118482</p><p>All furnace brands serviced</p><p>Residential &amp; commercial</p></div></section>
<section style="max-width:880px;margin:0 auto;padding:64px 24px;display:flex;flex-direction:column;gap:14px">{H2("FURNACE REPAIR FAQ", "Common questions")}{faq_html}</section>
<section style="max-width:1240px;margin:0 auto;padding:0 24px 64px;display:flex;flex-direction:column;gap:18px">
<p style="font-size:13px;font-weight:700;letter-spacing:.14em;color:#C81E28">RELATED SERVICES</p><div style="display:flex;flex-wrap:wrap;gap:10px">{rel_html}</div>
<p style="font-size:13px;font-weight:700;letter-spacing:.14em;color:#C81E28;margin-top:16px">FURNACE REPAIR NEAR YOU</p><p style="font-size:14px;line-height:1.9;color:#C81E28;font-weight:600">{cities}</p></section>
<section style="background:#C81E28;color:#fff"><div style="max-width:1240px;margin:0 auto;padding:52px 24px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:20px"><h2 style="font-size:38px;font-style:italic;font-weight:800;line-height:1.05;max-width:640px">Cold house? We can usually be there today.</h2>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a href="{TEL}" style="background:#fff;color:#C81E28;font-weight:800;padding:16px 26px;border-radius:999px;font-size:17px">(818) 740-5813</a><a href="{BOOK}"{NEWTAB} style="border:2px solid #fff;color:#fff;font-weight:700;padding:14px 24px;border-radius:999px;font-size:17px">Book Online</a></div></div></section>
{bottom}'''

h = re.sub(r'<title>.*?</title>', '<title>Furnace Repair in Los Angeles &amp; the Valley | Tornado HVAC</title>', head, count=1)
h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Same-day furnace repair in Los Angeles and the San Fernando Valley. Licensed techs, clear price before work starts. Call (818) 740-5813.">', h, count=1)
h = h.replace('</head>', '<script type="application/ld+json">' + json.dumps(faq_ld) + '</script>\n</head>', 1)
h = h.replace('<body>', '<body>\n<div style="font-family: Inter, sans-serif; color: #0A1628; background: #FFFFFF">', 1)
out = ROOT / 'furnace-repair' / 'index.html'
out.parent.mkdir(exist_ok=True)
out.write_text(h + body + '</div>\n</body>\n</html>\n')
print('wrote', out)
