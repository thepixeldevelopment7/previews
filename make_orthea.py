"""Orthéa (Paris 11e, café-librairie, opening early 2027) – KOVI template, French, with OWN ChatGPT photos
(Orthéa printed on the cups). No Instagram photos are used. Run: python make_orthea.py"""
import pathlib, json, re, shutil
from PIL import Image

OUT = pathlib.Path(__file__).parent
AI = OUT.parent / "orthea_ai"
src = (OUT / "make_kovi_previews.py").read_text(encoding="utf-8")
exec(src.split("\nimport os\nfor lead in LEADS")[0])          # gives build(), SRC, HERO_CSS

shutil.copy(OUT.parent / "orthea_raw" / "or-logo.jpg", OUT / "_logos" / "logo-orthea.paris.jpg")
L = dict(slug="orthea", name="Orthéa", short="Orthéa", ig="orthea.paris", initials="",
         color="#493348", logo="logo-orthea.paris.jpg", theme=("#493348", "#33232F", "#E7DCE5"),
         kind="Café-librairie", city="Paris 11e", area="Paris 11e · Ouverture début 2027",
         tagline="Elle, les livres. Moi, le café. Nous, Orthéa.", hours=None)
build(L)
dst = OUT / L["slug"]
img = dst / "img"
for f in img.glob("*.webp"):
    f.unlink()

def pic(f, name):
    im = Image.open(AI / f).convert("RGB")
    im.resize((1000, 1000), Image.LANCZOS).save(img / f"{name}.webp", quality=84)
    im.resize((360, 360), Image.LANCZOS).save(img / f"{name}-t.webp", quality=80)
    return f"img/{name}-t.webp"

money = lambda v: ("%.2f" % v).replace(".", ",") + " €"
SIZES = []
MILK = [{"n": "Lait", "min": 1, "max": 1, "ch": [{"n": "Lait entier", "p": 0}, {"n": "Avoine", "p": 0.5}, {"n": "Amande", "p": 0.5}]}]
# (word, name, price, chapter/category, desc, image file, slug, milk)
D = [
 ("LAVANDE", "Latte lavande & miel", 6.00, "Lattes glacés", "Espresso, lait, sirop de lavande et miel, une touche de mousse froide.", "or-d1.png", "latte-lavande-miel", 1),
 ("ROMANCE", "Latte rose & framboise", 6.00, "Lattes glacés", "Lait, purée de framboise, sirop de rose, éclats de framboise.", "or-d2.png", "latte-rose-framboise", 1),
 ("MATCHA", "Matcha latte glacé", 5.50, "Lattes glacés", "Matcha fouetté sur lait et glaçons, mousse froide au matcha.", "or-d3.png", "matcha-latte-glace", 1),
 ("CARAMEL", "Latte caramel glacé", 5.80, "Lattes glacés", "Espresso, lait, caramel, mousse froide caramel.", "or-d5.png", "latte-caramel-glace", 1),
 ("CHAI", "Chai latte", 5.20, "Boissons chaudes", "Thé noir aux épices, lait chaud, bâton de cannelle.", "or-d4 (1).png", "chai-latte", 1),
 ("CAPPUCCINO", "Cappuccino", 4.20, "Boissons chaudes", "Espresso de spécialité et lait micro-moussé.", "or-d6.png", "cappuccino", 1),
 ("CHOCOLAT", "Chocolat chaud", 5.00, "Boissons chaudes", "Chocolat chaud épais, chantilly et cacao.", "or-d7.png", "chocolat-chaud", 1),
]
EXTRA = [  # drinks without a photo (logo fallback)
 ("Espresso", 2.50, "Boissons chaudes", "Espresso de spécialité."),
 ("Flat white", 4.20, "Boissons chaudes", "Double espresso, lait velouté."),
 ("Thé en vrac", 4.00, "Boissons chaudes", "Une sélection de thés, à choisir au comptoir."),
]
P = [  # pastries (name, price, file, slug, desc, word, bg, deep, acc)
 ("Cookie maison", 3.50, "or-f1.png", "cookie-maison", "Gros cookie aux pépites de chocolat, fleur de sel.", "COOKIE", "#DCD9C8", "#3E3E2C", "#62624A"),
 ("Cinnamon roll", 4.50, "or-f2.png", "cinnamon-roll", "Brioche roulée à la cannelle, glaçage vanille.", "CANNELLE", "#EAD3D7", "#4A2A33", "#B07A86"),
 ("Croissant", 1.80, "or-f3.png", "croissant", "Croissant pur beurre, doré et feuilleté.", "CROISSANT", "#EFE9DE", "#4F3A22", "#B4874E"),
 ("Cheesecake", 5.50, "or-f4.png", "cheesecake", "Cheesecake crémeux, coulis de fruits rouges.", "CHEESECAKE", "#E2D6E1", "#33232F", "#7A5578"),
]
items = []
for w, nm, pr, cat, d, f, slug, milk in D:
    items.append(dict(n=nm, p=money(pr), c=cat, d=d, full=d, img=pic(f, slug), ai=False, sizes=[], base=pr,
                      groups=MILK if milk else [], link="#visit"))
for nm, pr, cat, d in EXTRA:
    items.append(dict(n=nm, p=money(pr), c=cat, d=d, full=d, img="", ai=False, sizes=[], base=pr, groups=[], link="#visit"))
for nm, pr, f, slug, d, *_ in P:
    items.append(dict(n=nm, p=money(pr), c="Pâtisseries", d=d, full=d, img=pic(f, slug), ai=False, sizes=[], base=pr, groups=[], link="#visit"))
pic("or-s1.png", "story") if (AI / "or-s1.png").exists() else None
menu = {"cats": ["Lattes glacés", "Boissons chaudes", "Pâtisseries"], "items": items}
(dst / "menu-data.js").write_text("window.KOVI_MENU = " + json.dumps(menu, ensure_ascii=False, indent=0) +
    ";\nKOVI_HOURS = {};\nwindow.KOVI_HOURS = KOVI_HOURS;\n", encoding="utf-8")

# ---- page edits ----
ip = dst / "index.html"; s = ip.read_text(encoding="utf-8")
HERO = [  # word, drink index, bg, deep, acc
 ("LAVANDE", 0, "#D6D6C6", "#3E3E2C", "#62624A"), ("ROMANCE", 1, "#EBD3D8", "#4A2A33", "#B5788A"),
 ("MATCHA", 2, "#EAE7E0", "#3F4A2A", "#7C8F4E"), ("CHAI", 4, "#E2D6E1", "#33232F", "#7A5578"),
 ("CARAMEL", 3, "#EDE0CC", "#4F3A22", "#B4874E"), ("CAPPUCCINO", 5, "#E6DACD", "#4A3424", "#7A5A40"),
 ("CHOCOLAT", 6, "#D6D6C6", "#33332A", "#62624A"),
]
CH = {"Lattes glacés": "Latte glacé", "Boissons chaudes": "Boisson chaude"}
F = []
for w, i, bg, dp, ac in HERO:
    _, nm, pr, cat, d, f, slug, _m = D[i]
    F.append(f"{{n:{json.dumps(nm)}, w:'{w}', cat:'{CH[cat]}', p:'{money(pr)}', img:'{slug}', bg:'{bg}', deep:'{dp}', acc:'{ac}', sp:['#ffffff','{dp}','{bg}','{ac}'], d:{json.dumps(d)}}}")
s = re.sub(r"const F=\[\n.*?\n\];", lambda _: "const F=[\n " + ",\n ".join(F) + "\n];", s, count=1, flags=re.S)
s = re.sub(r"const FD=\[\n.*?\n\]\.map", lambda _: "const FD=[\n " + ",\n ".join(
    f"['{p[0]}','{p[5]}','{p[6]}','{p[7]}','{p[8]}',['#fff','{p[8]}','{p[6]}','{p[7]}']]" for p in P) + "\n].map", s, count=1, flags=re.S)

# new French hero0 (replaces the generic English preview hero)
HERO0 = """<!-- HERO (preview) -->
<section class="hero0" id="home" aria-label="Orthéa">
  <div class="big" aria-hidden="true">Orthéa</div>
  <div class="wrap">
    <div>
      <span class="pv-note">Aperçu gratuit pour @orthea.paris</span>
      <span class="eyebrow" style="display:block;margin-top:18px">Café-librairie romance &amp; fantasy · Paris 11e</span>
      <h1><span class="ln">Elle, les livres.</span><span class="ln">Moi, le café.</span><span class="ln">Nous, <em>Orthéa.</em></span></h1>
      <p class="lead0">Le café-librairie romance, fantasy et romantasy de deux sœurs. Café de spécialité, pâtisseries maison et des livres du sol au plafond. Ouverture début 2027.</p>
      <div class="ctas0"><a class="btn btn-red" href="#menu">Voir la carte</a><a class="btn btn-line" href="#visit">Être prévenue de l'ouverture</a></div>
      <div class="meta0"><div><b>@orthea.paris</b>sur Instagram</div><div><b>Paris 11e</b>Début 2027</div></div>
    </div>
    <div class="hstack" aria-hidden="true">
      <div class="h-arch"><img src="img/latte-lavande-miel.webp" alt=""></div>
      <div class="h-round h-r1"><img src="img/matcha-latte-glace-t.webp" alt=""></div>
      <div class="h-round h-r2"><img src="img/cookie-maison-t.webp" alt=""></div>
      <div class="h-seal"><svg viewBox="0 0 200 200"><defs><path id="sealPath" d="M100,100 m-78,0 a78,78 0 1,1 156,0 a78,78 0 1,1 -156,0"/></defs><text><textPath href="#sealPath">café · librairie · Paris 11e · début 2027 · </textPath></text></svg><img src="img/logo.jpg" alt=""></div>
      <span class="h-note">Ta nouvelle<br>safe place ♡</span>
    </div>
  </div>
</section>
<div class="pvbox"><div><b>👋 Aperçu gratuit réalisé pour @orthea.paris.</b> Les boissons, pâtisseries, photos et prix ci-dessous sont des exemples. Votre vrai site affichera <b>votre carte, vos photos et vos couleurs</b>, exactement comme vous le souhaitez. Sans frais, sans engagement.</div></div>

"""
s = re.sub(r"<!-- HERO \(preview\) -->.*?(?=<!-- FLAVOUR SWITCHER -->)", lambda _: HERO0, s, count=1, flags=re.S)

R = [
 ('<html lang="en">', '<html lang="fr">'),
 ('<link rel="stylesheet" href="fonts.css">', '<link rel="stylesheet" href="fonts.css">\n<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&display=swap" rel="stylesheet">'),
 ('<title>Orthéa · Paris 11e (website preview)</title>', '<title>Orthéa · Café-librairie à Paris 11e (aperçu)</title>'),
 ('<a class="skip" href="#menu">Skip to menu</a>', '<a class="skip" href="#menu">Aller à la carte</a>'),
 ('<nav class="links" aria-label="Main"><a href="#menu">Menu</a><a href="#food">Food</a><a href="#story">Our story</a><a href="#visit">Visit</a></nav>',
  '<nav class="links" aria-label="Navigation"><a href="#menu">La carte</a><a href="#food">Pâtisseries</a><a href="#story">Notre histoire</a><a href="#visit">Ouverture</a></nav>'),
 ('>Order now</a>', '>Être prévenue</a>'),
 ('aria-label="Signature drinks"', 'aria-label="Boissons signature"'),
 ('<span class="tag">Good sip, good mood.</span>', '<span class="tag">Ta saga préférée, en version latte.</span>'),
 ('aria-label="Next drink"', 'aria-label="Boisson suivante"'), ('aria-label="Previous drink"', 'aria-label="Boisson précédente"'),
 ('<span>Next: <span id="nextName">', '<span>Suivant : <span id="nextName">'),
 ('Swipe or tap a drink', 'Glisse ou touche une boisson'), ('aria-label="Choose a drink"', 'aria-label="Choisir une boisson"'),
 ('Something for <em>every</em> mood.', 'Un chapitre, <em>une</em> tasse.'),
 ('<span class="eyebrow">The menu</span>', '<span class="eyebrow">La carte</span>'),
 ('Specialty coffee, matcha, smoothies and fresh food. Order online and pick up from the shop.', 'Café de spécialité, lattes glacés, chai et pâtisseries maison. Touche une boisson pour voir le détail.'),
 ('aria-label="Menu sections"', 'aria-label="Rubriques de la carte"'),
 ('Menu and prices (AUD) from our online ordering. Items can sell out during the day. Some photos are illustrative.', 'Carte et prix donnés à titre d\'exemple pour cet aperçu.'),
 ('Order for pickup', 'Être prévenue de l\'ouverture'),
 ('aria-label="Fresh food"', 'aria-label="Pâtisseries"'),
 ('<span class="eyebrow">From the cabinet</span>', '<span class="eyebrow">Fait maison</span>'),
 ('Fresh food, <em style="font-style:italic">every</em> morning.', 'Une pause <em style="font-style:italic">entre deux pages</em>.'),
 ('Fresh food made every morning. Swipe or tap to explore.', 'Cookies, cinnamon rolls et pâtisseries maison. Glisse ou touche pour explorer.'),
 ('>See options<', '>Voir le détail<'),
 ('aria-label="Previous dish"', 'aria-label="Précédent"'), ('aria-label="Next dish"', 'aria-label="Suivant"'), ('aria-label="Choose a dish"', 'aria-label="Choisir une pâtisserie"'),
 ('>Our story</span>', '>Notre histoire</span>'),
 ('Made with care, <em>locally</em> loved.', 'Sisters <em>to</em> cofounders.'),
 ('“We take our coffee seriously. Ourselves? Not so much.”', '« Ta nouvelle safe place. »'),
 ('<h3>House-made syrups</h3><p>Our syrups are made right here in house, with love.</p>', '<h3>Romance, fantasy &amp; romantasy</h3><p>Une librairie rangée par genre et par trope, du sol au plafond.</p>'),
 ('<h3>24-hour cold brew</h3><p>Brewed fresh in house daily. Top it with cold foam.</p>', '<h3>Café de spécialité</h3><p>Et une carte qui change au fil des sagas.</p>'),
 ("<h3>Signature cold foam</h3><p>From Bueno to Cookie Butter to Blackberry Cheesecake, our cold foam series is what we're known for.</p>", '<h3>Pâtisseries &amp; cookies maison</h3><p>Pour une pause gourmande entre deux chapitres.</p>'),
 ('<h3>Local favourites</h3><p>Fresh, local and made for your regulars.</p>', '<h3>Bookclubs &amp; rencontres</h3><p>Bookclubs, rencontres d\'auteurs et ateliers, toute l\'année.</p>'),
 ('<span class="eyebrow">Visit us</span>', '<span class="eyebrow">Ouverture</span>'),
 ('Pop in for a cold foam, or order online and skip the line.', 'Orthéa ouvre début 2027 à Paris 11e. Suis-nous sur Instagram pour connaître la date.'),
 ('>Order online</a>', '>Suivre sur Instagram</a>'), ('>Directions</a>', '>Voir Paris 11e</a>'),
 ('<h2>See you at <em>Orthéa</em></h2>', '<h2>À bientôt chez <em>Orthéa</em></h2>'),
 ('<br>Email: <a href="https://www.instagram.com/orthea.paris/">@orthea.paris</a>', '<br>Paris 11e · début 2027'),
 ('<span class="eyebrow">Find us</span>', '<span class="eyebrow">Nous trouver</span>'),
 ('<span class="eyebrow">Opening hours</span>', '<span class="eyebrow">Horaires</span>'),
 ('Instagram: <a', 'Instagram : <a'), ('Phone &amp; email: your details here', 'Téléphone &amp; e-mail : bientôt'),
 ('aria-label="Legal"', 'aria-label="Mentions"'), ('>Privacy &amp; Cookies<', '>Confidentialité<'), ('>Terms<', '>Conditions<'), ('>Accessibility<', '>Accessibilité<'),
 ('Prices in AUD as listed on our online ordering and may change. Some menu photos are illustrative and the real item may look a little different.',
  'Aperçu réalisé par Dhyan. Carte, prix et photos donnés à titre d\'exemple (photos créées pour cet aperçu).'),
 ('This website uses no cookies and collects no personal information.', 'Ce site n\'utilise pas de cookies et ne collecte aucune donnée personnelle.'),
 ('aria-label="Close"', 'aria-label="Fermer"'), ('aria-label="One less"', 'aria-label="Un de moins"'), ('aria-label="One more"', 'aria-label="Un de plus"'),
 ('>Order · <span id="pmTotal">', '>Total · <span id="pmTotal">'),
 ('Your choices are a guide. You finish and pay on our online ordering page.', 'Aperçu : la commande en ligne pourra être ajoutée à votre site.'),
 ("You finish and pay on our online ordering page.", "Aperçu : la commande en ligne pourra être ajoutée à votre site."),
 ('Your choices are a guide.', ''),
 ("const ORDER_URL='#menu';", "const ORDER_URL='#visit';"),
 ("money=v=>'A$'+(Math.round(v*100)/100).toFixed(2)", "money=v=>(Math.round(v*100)/100).toFixed(2).replace('.',',')+' €'"),
 ('A$0.00', '0,00 €'),
 ("'Something sweet':'Fresh pastry'", "'Fait maison':'Fait maison'"),
 (" (illustrative photo)", " (photo d’illustration)"), (">Illustrative photo<", ">Photo d’illustration<"),
 ("<small>Good sip, good mood.</small>", "<small>Ta nouvelle safe place.</small>"),
 ("<b>Size</b><span>Choose 1</span>", "<b>Taille</b><span>Choisis 1</span>"),
 ("const rule=one?'Choose 1':(g.max>1?`Choose up to ${g.max}`:'Choose any');", "const rule=one?'Choisis 1':(g.max>1?`Jusqu'à ${g.max}`:'Au choix');"),
 ("${req?'Required · ':''}", "${req?'Obligatoire · ':''}"),
 (". Open details\"", ". Voir le détail\""),
 ('<span class="more">+ options</span>', '<span class="more">+ options</span>'),
 ("days=[['MON','Monday'],['TUE','Tuesday'],['WED','Wednesday'],['THU','Thursday'],['FRI','Friday'],['SAT','Saturday'],['SUN','Sunday']]",
  "days=[['MON','Lundi'],['TUE','Mardi'],['WED','Mercredi'],['THU','Jeudi'],['FRI','Vendredi'],['SAT','Samedi'],['SUN','Dimanche']]"),
 (":'Closed'}", ":'Bientôt'}"),
]
for a, b in R:
    if a not in s: print("MISS:", a[:80])
    s = s.replace(a, b)

R2 = [
 ('id="fsWord" aria-hidden="true">BUENO<', 'id="fsWord" aria-hidden="true">LAVANDE<'),
 ('<span class="eyebrow" id="fsCat">Cold Foam Series</span>', '<span class="eyebrow" id="fsCat">Latte glacé</span>'),
 ('<h1 class="fs-name" id="fsName">Bueno Iced Latte</h1>', '<h2 class="fs-name" id="fsName">Latte lavande &amp; miel</h2>'),
 ('A double shot of espresso over ice, topped with Bueno cold foam.', 'Espresso, lait, sirop de lavande et miel, une touche de mousse froide.'),
 ('<span class="fs-price" id="fsPrice">A$10.50</span>', '<span class="fs-price" id="fsPrice">6,00 €</span>'),
 ('id="orderHero" href="#" target="_blank" rel="noopener">Order this', 'id="orderHero" href="#">Voir le détail'),
 ('alt="Bueno Iced Latte " src="img/bueno-iced-latte.webp"', 'alt="Latte lavande et miel dans un gobelet Orthéa" src="img/latte-lavande-miel.webp"'),
 ('src="img/cookie-butter-iced-latte-t.webp"', 'src="img/latte-rose-framboise-t.webp"'),
 ('<span id="nextName">Cookie Butter</span>', '<span id="nextName">Latte rose &amp; framboise</span>'),
 ('id="fdWord" aria-hidden="true">MORTADELLA<', 'id="fdWord" aria-hidden="true">COOKIE<'),
 ('alt="Mortadella Croissant" src="img/mortadella-croissant.webp"', 'alt="Cookie maison" src="img/cookie-maison.webp"'),
 ('<span class="eyebrow" id="fdCat">From the cabinet</span>', '<span class="eyebrow" id="fdCat">Fait maison</span>'),
 ("f.it.c==='Food'?'From the cabinet':'Fresh pastry'", "'Fait maison'"),
 ('id="orderTop" href="#" target="_blank" rel="noopener"', 'id="orderTop" href="#visit"'),
 ('id="orderSticky" href="#" target="_blank" rel="noopener">Order now · pickup', 'id="orderSticky" href="#visit">Être prévenue de l\'ouverture'),
 ('id="pmOrder" href="#" target="_blank" rel="noopener"', 'id="pmOrder" href="#visit"'),
 ("document.querySelectorAll('#orderTop,#orderHero,#orderMenu,#orderVisit,#orderSticky').forEach(a=>a.href=ORDER_URL);",
  "document.querySelectorAll('#orderTop,#orderMenu,#orderSticky').forEach(a=>{a.href=ORDER_URL;a.removeAttribute('target')});document.getElementById('orderVisit').href='https://www.instagram.com/orthea.paris/';"),
 ('href="https://www.google.com/maps/search/?api=1&amp;query=Paris+11e+·+Ouverture+début+2027"', 'href="https://www.google.com/maps/search/?api=1&amp;query=Paris+11e"'),
 ('/* KOVI brand: coral studio backdrop, sage plates, red cup logo. Hero = flavour switcher; each drink brings its own colour world. */', '/* Orthéa: olive, aubergine, cream. Hero = drink switcher; each drink brings its own colour world. */'),
 ('/* ---------- FLAVOURS (real KOVI drinks + their studio photos) ---------- */', '/* ---------- DRINKS ---------- */'),
]
for a, b in R2:
    if a not in s: print("MISS2:", a[:80])
    s = s.replace(a, b)
# story copy + marquee (find by regex so it doesn't depend on exact old text)
s = re.sub(r'<p class="lead">.*?</p>', lambda _: '<p class="lead">Douze ans d\'écart, deux rêves : un café pour l\'une, une librairie pour l\'autre. Solenne et Laurine les réunissent sous le même toit, à Paris 11e. Un lieu pour lire des romances, rêver de royaumes lointains et toujours avoir une tasse à portée de main.</p>', s, count=1, flags=re.S)
s = re.sub(r'<div class="mq">.*?</div>', lambda _: '<div class="mq">' + "".join(f"<span>{t}</span>" for t in ["Enemies to lovers", "Café de spécialité", "Found family", "Romantasy", "Slow burn", "Pâtisseries maison"] * 2) + '</div>', s, count=1, flags=re.S)
s = s.replace("A$", "").replace("(AUD)", "")
# brand look: Orthéa colours + serif close to the cup wordmark
s = s.replace("</style>", """
:root{--bg:#D6D6C6;--deep:#3E3E2C;--acc:#62624A;--f-display:"Cormorant Garamond",Georgia,serif;--cream:#F3F1EC;--ink:#2B2230;--muted:#5E5560;--red:#493348}
h1,h2,h3{letter-spacing:-.01em;font-weight:600}
.fs-word,.fd-word,.hero0 .big{font-family:"Cormorant Garamond",Georgia,serif;font-weight:600}
.story{background:#62624A!important;color:#F3F1EC}
.story h2 em{color:#E7DCE5}.story .lead{color:rgba(243,241,236,.88)}.story .quote,.story .eyebrow{color:#E7DCE5!important}
.marquee{background:#493348!important}
.brand img{border-radius:50%}

/* hero v2 */
.hero0{min-height:min(100svh,860px);background:radial-gradient(60% 70% at 88% 30%,#E3DCE2 0,transparent 60%),radial-gradient(40% 50% at 70% 95%,#DCDCCD 0,transparent 70%),#F3F1EC!important;padding:130px 0 90px}
.hero0 .big{color:#62624A;opacity:.07}
.hero0 .wrap{grid-template-columns:1.05fr .95fr;gap:56px}
.hero0 h1{font-size:clamp(2.8rem,6.2vw,6rem);line-height:.98;margin:16px 0 22px;color:#2B2230}
.hero0 h1 .ln{display:block;overflow:hidden;padding-bottom:.06em}
.hero0 h1 em{color:#493348}
.hero0 .eyebrow{color:#62624A}
.hero0 .pv-note{background:#62624A}
.hstack{position:relative;width:min(520px,100%);aspect-ratio:1/1.05;justify-self:center}
.h-arch{position:absolute;left:14%;top:2%;width:60%;height:88%;border-radius:999px 999px 28px 28px;overflow:hidden;background:#62624A;box-shadow:0 50px 80px -40px rgba(43,34,48,.55);outline:1px solid rgba(98,98,74,.35);outline-offset:10px}
.h-arch img{width:100%;height:100%;object-fit:cover}
.h-round{position:absolute;border-radius:50%;overflow:hidden;border:6px solid #F3F1EC;box-shadow:0 24px 40px -20px rgba(43,34,48,.5)}
.h-round img{width:100%;height:100%;object-fit:cover}
.h-r1{right:0;top:44%;width:34%;aspect-ratio:1}
.h-r2{left:0;bottom:2%;width:28%;aspect-ratio:1}
.h-seal{position:absolute;right:4%;top:4%;width:30%;aspect-ratio:1;display:grid;place-items:center}
.h-seal svg{position:absolute;inset:0;width:100%;height:100%;animation:sealspin 22s linear infinite}
.h-seal text{font-family:"Cormorant Garamond",serif;font-size:19px;letter-spacing:.14em;fill:#493348;font-weight:600}
.h-seal img{width:52%;height:52%;border-radius:50%;box-shadow:0 0 0 4px #F3F1EC,0 10px 24px -10px rgba(0,0,0,.4)}
@keyframes sealspin{to{transform:rotate(360deg)}}
.h-note{position:absolute;left:62%;bottom:-2%;font-family:"Cormorant Garamond",serif;font-style:italic;font-size:clamp(1.2rem,2vw,1.6rem);line-height:1.1;color:#493348;transform:rotate(-6deg)}
.hero0 .meta0{border-top:1px solid rgba(43,34,48,.14);padding-top:18px;max-width:440px}
@media (max-width:860px){.hero0{padding:104px 0 70px}.hero0 .wrap{grid-template-columns:1fr;gap:34px}.hstack{order:-1;width:min(360px,92%)}.hero0 h1{font-size:clamp(2.6rem,12vw,3.6rem)}.h-note{display:none}}
@media (prefers-reduced-motion:reduce){.h-seal svg{animation:none}}
</style>""", 1)
s = s.replace('</body>', '''<script>
(function(){if(!window.gsap||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var t=gsap.timeline({defaults:{ease:'power3.out'}});
t.from('.hero0 h1 .ln',{yPercent:105,duration:1,stagger:.12})
 .from('.hero0 .pv-note,.hero0 .eyebrow,.hero0 .lead0,.hero0 .ctas0,.hero0 .meta0',{y:18,opacity:0,duration:.7,stagger:.07},'-=.6')
 .from('.h-arch',{y:60,opacity:0,scale:.94,duration:1.1},0.1)
 .from('.h-r1',{x:40,opacity:0,scale:.8,duration:.9},0.5)
 .from('.h-r2',{x:-40,opacity:0,scale:.8,duration:.9},0.6)
 .from('.h-seal,.h-note',{opacity:0,scale:.7,duration:.8,stagger:.1},0.75);
gsap.to('.h-r1',{y:-14,duration:3.2,yoyo:true,repeat:-1,ease:'sine.inOut',delay:1.6});
gsap.to('.h-r2',{y:12,duration:3.8,yoyo:true,repeat:-1,ease:'sine.inOut',delay:1.6});
})();
</script>
</body>''', 1)
ip.write_text(s, encoding="utf-8")
p2 = dst / "privacy.html"; p2.write_text(p2.read_text(encoding="utf-8").replace("A$", "").replace('lang="en"', 'lang="fr"'), encoding="utf-8")
print("left words:", [w for w in ["KOVI", "Ormeau", "Bueno", "kovicafe", "Fuel Bakehouse", "AUD", "Order"] if w in s])
