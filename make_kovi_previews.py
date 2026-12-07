"""Build free preview sites for leads from the KOVI Café site.
Only name, logo, contact details and hours change, plus a new hero section on top.
Run: python make_kovi_previews.py
"""
import shutil, pathlib, json

SRC = pathlib.Path(r"C:\Users\Admin\Desktop\Clients\KOVI Cafe\site")
OUT = pathlib.Path(__file__).parent

LEADS = [
    dict(slug="messy-moo", name="Messy Moo", short="Messy Moo", ig="messy_moo_", initials="MM", color="#E8743B", logo="logo-messy_moo_.jpg", theme=("#E8743B","#B9521F","#F6D9C4"),
         kind="Creative workshops", city="Burleigh, Gold Coast", area="Burleigh Heads QLD",
         tagline="Pottery, paint & sip, resin boards, hat burning and hen's parties at Burleigh.",
         hours=None),
    dict(slug="swirlme", name="SWIRLME", short="SWIRLME", ig="swirlme__", initials="SW", color="#3FB3E6", logo="logo-swirlme__.jpg", theme=("#3FB3E6","#1E86B8","#D3EEFA"),
         kind="Smoothie & juice bar", city="West End, Brisbane", area="81 Vulture Street, West End QLD 4101",
         tagline="Fresh smoothies and juices in West End, trading 7 days.",
         hours={d: [{"open": "09:00:00", "close": "15:00:00"}] for d in ["SUN", "MON", "TUE", "WED", "THU", "FRI"]} | {"SAT": [{"open": "09:00:00", "close": "16:00:00"}]}),
    dict(slug="dabang", name="Dabang Coffee House", short="DABANG", ig="dabangcoffeehouse", initials="DB", color="#5A3E2B", logo="logo-dabangcoffeehouse.jpg", theme=("#5A3E2B","#3A271B","#EADFD3"),
         kind="Coffee house", city="Rochedale, Brisbane", area="Rochedale QLD",
         tagline="Your daily coffee moment in Rochedale, with bingsoo and Korean café treats.",
         hours={d: [{"open": "06:00:00", "close": "14:00:00"}] for d in ["MON", "TUE", "WED"]}
               | {d: [{"open": "06:00:00", "close": "17:00:00"}] for d in ["THU", "FRI"]}
               | {"SUN": [{"open": "07:00:00", "close": "17:00:00"}]}),
    dict(slug="bels-coffee", name="Bel's Coffee", short="BEL'S", ig="bels_coffee", initials="B", color="#B5171E", logo="logo-bels_coffee.jpg", theme=("#B5171E","#8C0F15","#F3D6D6"),
         kind="Coffee shop · opening soon", city="Thornlands", area="24 Beveridge Road, Thornlands QLD",
         tagline="A new coffee shop coming soon to Thornlands.",
         hours=None),
    dict(slug="zamacona", name="Zamacona Coffee Co.", short="ZAMACONA", ig="zamaconacoffee", initials="Z", color="#A88A55",
         logo="logo-zamaconacoffee.jpg", theme=("#A88A55","#2B1F14","#EFE6D3"),
         kind="Coffee shop · veteran owned", city="Conroe, Texas", area="Conroe, TX",
         tagline="Veteran owned and family operated coffee in Conroe, Texas. Open daily.",
         hours={d: [{"open": "07:00:00", "close": "17:00:00"}] for d in ["MON","TUE","WED","THU","FRI","SAT","SUN"]}),
    dict(slug="un-caffe", name="Un Caffè Coffee Bar", short="UN CAFFÈ", ig="un.caffe.coffee.bar", initials="UC", color="#2A2622",
         logo="logo-un.caffe.coffee.bar.jpg", theme=("#2A2622","#14110F","#E7E3D6"),
         kind="Coffee bar", city="Houston, Texas", area="1113 Vine St, Houston, TX 77006",
         tagline="Your coffee bar on Vine Street, Houston.",
         hours=None),
    dict(slug="the-local-cup", name="The Local Cup", short="LOCAL CUP", ig="thelocalcupga", initials="LC", color="#2F6B6B",
         logo="logo-thelocalcupga.jpg", theme=("#2F6B6B","#1F4A4A","#FCE3C8"),
         kind="Coffee · food · good vibes", city="Calhoun, Georgia", area="Calhoun, GA",
         tagline="Coffee, food and good vibes in Calhoun, Georgia.",
         hours=None),
]

HERO_CSS = """
/* preview hero */
.hero0{position:relative;min-height:min(88vh,760px);display:flex;align-items:center;background:radial-gradient(circle at 80% 20%,color-mix(in srgb,var(--brandc) 35%,transparent),transparent 55%),var(--cream);padding:120px 0 70px;overflow:hidden}
.hero0 .big{position:absolute;right:-2vw;bottom:-4vw;font-family:var(--f-display);font-weight:900;font-size:clamp(6rem,24vw,24rem);line-height:.8;color:var(--brandc);opacity:.08;white-space:nowrap;pointer-events:none}
.hero0 .wrap{position:relative;display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:center}
.hero0 h1{font-size:clamp(3rem,8vw,7rem);margin:14px 0 18px}
.hero0 h1 em{color:var(--brandc);font-style:italic}
.hero0 p.lead0{font-size:1.15rem;color:var(--muted);max-width:44ch}
.hero0 .ctas0{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.hero0 .badge0{justify-self:center;width:min(300px,70vw);aspect-ratio:1;border-radius:50%;background:var(--brandsoft);display:grid;place-items:center;box-shadow:0 30px 60px rgba(0,0,0,.15)}
.hero0 .badge0 img{width:170px;height:170px;border-radius:50%;box-shadow:0 0 0 6px #fff,0 0 0 10px var(--brandc)}
.hero0 .meta0{display:flex;gap:22px;flex-wrap:wrap;margin-top:30px;font-size:.92rem;color:var(--muted)}
.hero0 .meta0 b{display:block;color:var(--ink);font-family:var(--f-display);font-size:1.2rem}
.pv-note{font-family:var(--f-mono);font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;background:var(--ink);color:#fff;display:inline-block;padding:6px 12px;border-radius:999px}
@media (max-width:860px){.hero0 .wrap{grid-template-columns:1fr}.hero0 .badge0{width:min(240px,60vw);order:-1}}
"""


def logo_svg(l):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{l['color']}"/><circle cx="100" cy="100" r="82" fill="none" stroke="#fff" stroke-width="3" opacity=".6"/><text x="100" y="{118 if len(l['initials'])>1 else 128}" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="{64 if len(l['initials'])>1 else 92}" fill="#fff">{l['initials']}</text></svg>"""


def build(l):
    dst = OUT / l["slug"]
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(SRC, dst, ignore=shutil.ignore_patterns("*.zip", ".git"))
    LOGO = "img/logo.jpg"
    shutil.copy((OUT / "_logos") / l["logo"], dst / "img" / "logo.jpg")
    (dst / "img" / "kovi-logo.png").unlink(missing_ok=True)
    ig = f"https://www.instagram.com/{l['ig']}/"

    for page in ["index.html", "privacy.html"]:
        p = dst / page
        s = p.read_text(encoding="utf-8")
        rep = [
            ("img/kovi-logo.png", "img/logo.jpg"),
            
            ("<title>KOVI Café · Ormeau</title>", f"<title>{l['name']} · {l['city']} (website preview)</title>"),
            ("KOVI Café, Ormeau: specialty coffee, matcha and signature cold foam. Woman-owned, locally loved, house-made syrups. Order online for pickup.", f"{l['name']}, {l['city']}. {l['tagline']}"),
            ("KOVI Café · Ormeau, Gold Coast", f"{l['name']} · {l['city']}"),
            ("KOVI Café", l["name"]),
            ("<b>KOVI.</b><i>Café</i>", f"<b>{l['short']}</b>"),
            ("<b>KOVI.</b>", f"<b>{l['short']}</b>"),
            ("<em>KOVI.</em>", f"<em>{l['short']}</em>"),
            ("in a KOVI cup", ""),
            # contact details: KOVI's own details must never show on another business's page
            ("Shop 11, 3 Vaughan Dr<br>Ormeau QLD 4208", l["area"]),
            ("Shop 11, 3 Vaughan Dr, Ormeau QLD 4208", l["area"]),
            ('Phone: <a href="tel:+61404417427">0404 417 427</a>', f'Instagram: <a href="{ig}">@{l["ig"]}</a>'),
            ("website, Ormeau QLD.", f"website, {l['city']}."),
            ('<p class="contact-line">Phone: <a href="tel:+61404417427">0404 417 427</a><br>Email: <a href="mailto:hello@kovicafe.com.au">hello@kovicafe.com.au</a></p>',
             f'<p class="contact-line">Instagram: <a href="{ig}" target="_blank" rel="noopener">@{l["ig"]}</a><br>Phone &amp; email: your details here</p>'),
            ('<a href="https://www.instagram.com/kovi.cafe" target="_blank" rel="noopener">Instagram</a><a href="https://www.facebook.com/kovi.cafe" target="_blank" rel="noopener">Facebook</a><a href="https://www.tiktok.com/@kovi.cafe" target="_blank" rel="noopener">TikTok</a>',
             f'<a href="{ig}" target="_blank" rel="noopener">Instagram</a>'),
            ("query=-27.784878%2C153.251022", "query=" + l["area"].replace(" ", "+")),
            ('mailto:hello@kovicafe.com.au">hello@kovicafe.com.au', f'{ig}">@{l["ig"]}'),
            ("const ORDER_URL='https://www.kovicafe.com.au/s/order?location=L6QDN1HFVV9MG';", "const ORDER_URL='#menu';"),
            # KOVI-only facts become neutral text
            ("Woman-owned, <em>locally</em> loved.", "Made with care, <em>locally</em> loved."),
            ("served with a smile in Ormeau.", f"served with a smile in {l['city']}."),
            ("Bagels, croissants, wraps and pastries from Fuel Bakehouse and Burleigh Baker. Swipe or tap to explore.", "Fresh food made every morning. Swipe or tap to explore."),
            ("<h3>Local partners</h3><p>Pastries from Fuel Bakehouse, sourdough from Burleigh Baker and cookies from ButterBoy.</p>", "<h3>Local favourites</h3><p>Fresh, local and made for your regulars.</p>"),
            ("Brewed fresh in house daily with UnTinto specialty beans. Top it with cold foam.", "Brewed fresh in house daily. Top it with cold foam."),
        ]
        for a, b in rep:
            s = s.replace(a, b)
        if page == "index.html":
            m_, d_, soft_ = l["theme"]
            s = s.replace(':root{', ':root{\n  --brandc:' + m_ + ';--brandsoft:' + soft_ + ';', 1)
            s = s.replace("</style>", ":root{--coral:%s;--coral-d:%s;--red:%s;--sage:%s;--sage-d:%s}\n.btn-red{background:%s!important}.btn-red:hover{background:%s!important}\n#sprog{background:%s!important}\n</style>" % (m_, d_, m_, soft_, d_, m_, d_, m_), 1)
            s = s.replace("</style>", HERO_CSS + "</style>", 1)
            s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
            hero = f"""<!-- HERO (preview) -->
<section class="hero0" id="home" aria-label="{l['name']}">
  <div class="big" aria-hidden="true">{l['short']}</div>
  <div class="wrap">
    <div>
      <span class="pv-note">Free website preview for @{l['ig']}</span>
      <span class="eyebrow" style="display:block;margin-top:18px">{l['kind']} · {l['city']}</span>
      <h1>{l['name'].replace(' ', ' <em>', 1) + '</em>' if ' ' in l['name'] else '<em>' + l['name'] + '</em>'}</h1>
      <p class="lead0">{l['tagline']}</p>
      <div class="ctas0"><a class="btn btn-red" href="#menu">See the menu</a><a class="btn btn-line" href="#visit">Visit us</a></div>
      <div class="meta0"><div><b>@{l['ig']}</b>on Instagram</div><div><b>{l['city'].split(',')[0]}</b>{l['area'].split(',')[-1].strip() if ',' in l['area'] else 'QLD'}</div></div>
    </div>
    <div class="badge0"><img src="img/logo.jpg" alt="{l['name']} logo"></div>
  </div>
</section>

"""
            s = s.replace("<!-- FLAVOUR SWITCHER -->", hero + "<!-- FLAVOUR SWITCHER -->", 1)
            s = s.replace('<a class="brand" href="#top"', '<a class="brand" href="#home"', 1)
        assert "kovicafe" not in s.lower() or page == "privacy.html", (l["slug"], page)
        p.write_text(s, encoding="utf-8")

    md = dst / "menu-data.js"
    m = md.read_text(encoding="utf-8")
    m += "\nKOVI_HOURS = " + json.dumps(l["hours"] or {}) + ";\nwindow.KOVI_HOURS = KOVI_HOURS;\n"
    if l["city"].endswith(("Texas","Georgia")):
        m = m.replace("A$", "$")
        ip = dst / "index.html"; t = ip.read_text(encoding="utf-8").replace("A$", "$").replace("Prices in AUD", "Prices in USD").replace("(AUD)", "(USD)")
        ip.write_text(t, encoding="utf-8")
    md.write_text(m, encoding="utf-8")
    print("built", dst)


for lead in LEADS:
    build(lead)
