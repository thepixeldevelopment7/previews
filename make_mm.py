"""The Morning Mood (Granada Hills, CA) – KOVI template with their REAL menu + REAL Instagram photos.
Run: python make_mm.py   (raw photos in Desktop/Clients/mm_raw)"""
import pathlib, json, re, shutil
from PIL import Image

OUT = pathlib.Path(__file__).parent
RAW = OUT.parent / "mm_raw"
src = (OUT / "make_kovi_previews.py").read_text(encoding="utf-8")
exec(src.split("\nimport os\nfor lead in LEADS")[0])          # gives build(), SRC, HERO_CSS

shutil.copy(RAW / "mm-logo.jpg", OUT / "_logos" / "logo-themorningmoodcafe.jpg")
L = dict(slug="the-morning-mood", name="The Morning Mood", short="MOOD", ig="themorningmoodcafe", initials="",
         color="#4A2C1D", logo="logo-themorningmoodcafe.jpg", theme=("#4A2C1D", "#2E1A10", "#EFD6B8"),
         kind="Coffee & matcha", city="Granada Hills, CA", area="17808 Chatsworth St, Granada Hills, CA 91344",
         tagline="Your new favorite coffee spot is here. Every drink is named for a feeling – just choose your mood.",
         hours={d: [{"open": "07:00:00", "close": "16:00:00"}] for d in ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]})
build(L)
dst = OUT / L["slug"]
img = dst / "img"
for f in img.glob("*.webp"):
    f.unlink()

def pic(n, name):
    im = Image.open(RAW / f"mm-{n:02d}.jpg").convert("RGB")
    a = im.resize((900, int(900 * im.height / im.width)), Image.LANCZOS); a.save(img / f"{name}.webp", quality=84)
    t = im.resize((360, int(360 * im.height / im.width)), Image.LANCZOS); t.save(img / f"{name}-t.webp", quality=80)
    return f"img/{name}-t.webp"

MILK = [{"n": "Choice of milk", "min": 1, "max": 1, "ch": [{"n": "Whole", "p": 0}, {"n": "Oat", "p": 0}, {"n": "Almond", "p": 0}]}]
# (mood, drink, price, feeling, ingredients, photo#, category, has milk choice)
D = [
 ("Comforted", "Cookie Butter Latte", 7.50, "sweet, nostalgic, and cozy", "Double shot espresso, Biscoff cookie butter, cold foam, Biscoff cookie crumbles, choice of milk", 9, "Coffee", 1),
 ("Grounded", "Caramel Date Latte", 7.50, "rich, sweetened, centered", "Double shot espresso, house date purée, caramel sauce, black salt, cold foam, choice of milk", 23, "Coffee", 1),
 ("Satisfied", "Ferrero Rocher Latte", 7.50, "sweet, indulgent, satisfying", "Double shot espresso, hazelnut spread, hazelnut syrup, cold foam, choice of milk", 39, "Coffee", 1),
 ("Locked In", "Americano with Cold Foam & Citrus Zest", 6.50, "focused, sharp, ready", "Double shot espresso, water, citrus zest, cold foam", 38, "Coffee", 0),
 ("Calm", "Honey Lavender Latte", 6.50, "soft, relaxing, peaceful", "Double shot espresso, house honey, lavender syrup, choice of milk", 35, "Coffee", 1),
 ("Energized", "Brown Sugar Cinnamon Shaken Espresso", 7.00, "awake, lively, uplifted", "Double shot espresso, house brown sugar syrup, cinnamon, choice of milk", 42, "Coffee", 1),
 ("Content", "Vanilla Latte", 6.50, "soft, sweet, balanced", "Double shot espresso, vanilla syrup, choice of milk", 30, "Coffee", 1),
 ("Focused", "Matcha Latte", 7.00, "calm, energetic, clarity", "Ceremonial grade matcha, agave, choice of milk", 3, "Matcha", 1),
 ("Playful", "Banana Matcha Latte", 7.50, "fun, creamy, uplifting", "Ceremonial grade matcha, house banana purée, agave, banana cold foam, banana powder, choice of milk", 48, "Matcha", 1),
 ("Cheerful", "Strawberry Matcha Latte", 7.50, "bright, sweet, happy", "Ceremonial grade matcha, house strawberry purée, agave, strawberry cold foam, choice of milk", 15, "Matcha", 1),
 ("Carefree", "Coconut Matcha", 7.50, "light, relaxed, tropical", "Ceremonial grade matcha, coconut water, matcha cold foam", 50, "Matcha", 0),
 ("Demure", "Matcha Einspänner", 7.50, "simple, leveled, tasty", "Ceremonial grade matcha, agave, cold foam, choice of milk", 61, "Matcha", 1),
 ("Elevated", "Double Matcha Latte", 8.00, "earthy, bold, refined", "Ceremonial grade matcha, agave, matcha cold foam, choice of milk", 52, "Matcha", 1),
 ("Dreamy", "Butterfly Strawberry Refresher", 6.50, "", "House strawberry purée, agave, butterfly pea flower, sparkling water, lemon slice", 47, "Refreshers", 0),
 ("Refreshed", "Blackberry Mint Refresher", 6.50, "", "Blackberry, mint, agave, lemonade, sparkling water", 49, "Refreshers", 0),
 ("Bright", "Passionfruit Green Tea", 6.50, "", "Passionfruit concentrate, green tea, agave, lemon slice", 26, "Refreshers", 0),
 ("Settled", "Latte", 6.00, "", "Double shot espresso, choice of steamed milk", 14, "Hot Coffee", 1),
 ("Segura", "Spanish Latte", 6.50, "", "Double shot espresso, condensed milk, choice of steamed milk", 12, "Hot Coffee", 1),
 ("Toasty", "Hazelnut Latte", 6.50, "", "Double shot espresso, hazelnut syrup, choice of steamed milk", 24, "Hot Coffee", 1),
 ("Balance", "Cappuccino", 5.00, "", "Double shot espresso, choice of steamed milk", 63, "Hot Coffee", 1),
 ("Smooth", "Cortado", 4.50, "", "Double shot espresso, choice of steamed milk", 0, "Hot Coffee", 1),
]
P = [  # pastries & desserts (name, price, photo# or None, category, desc)
 ("Plain Croissant", 6.50, 64, "Pastries", "Buttery, flaky and baked golden."),
 ("Almond Croissant", 7.00, 37, "Pastries", "Flaky croissant with almond cream and toasted almonds."),
 ("Pain au Chocolat", 7.00, 60, "Pastries", "Flaky pastry wrapped around rich chocolate."),
 ("Blueberry Muffin", 4.00, None, "Pastries", "Soft muffin loaded with blueberries."),
 ("Lemon Tart", 6.00, None, "Pastries", "Bright, zesty lemon curd in a crisp shell."),
 ("Biscoff Tart", 6.00, 62, "Pastries", "Biscoff cookie butter tart for the cookie lovers."),
 ("Cacao Mousse", 9.50, 43, "Mousse", "Silky chocolate mousse dessert."),
 ("Coffee Bean Mousse", 9.50, 41, "Mousse", "Coffee mousse shaped like a coffee bean."),
 ("Lemon Mousse", 9.50, None, "Mousse", "Light, zesty lemon mousse."),
 ("Tangerine Mousse", 9.50, None, "Mousse", "Fresh tangerine mousse."),
 ("Mango Mousse", 9.50, None, "Mousse", "Tropical mango mousse."),
 ("Strawberry Mousse", 9.50, None, "Mousse", "Sweet strawberry mousse."),
 ("Coconut Mousse", 9.50, None, "Mousse", "Creamy coconut mousse."),
 ("Peanut Mousse", 9.50, None, "Mousse", "Rich peanut mousse."),
 ("Fruit Mousse", 9.75, 59, "Mousse", "Fruit mousse dessert – ask what's in the case today."),
]
items = []
def money(v): return "$%.2f" % v
for mood, nm, pr, feel, ing, ph, cat, milk in D:
    slug = re.sub(r"[^a-z0-9]+", "-", (mood + " " + nm).lower()).strip("-")
    items.append(dict(n=f"{mood} – {nm}", p=money(pr), c=cat, d=(feel.capitalize() + ". " if feel else "") + ing + ".",
                      full=(f"Feeling {mood.lower()}? " + (feel.capitalize() + ". " if feel else "")) + ing + ".",
                      img=pic(ph, slug), ai=False, sizes=[], base=pr, groups=MILK if milk else [], link="tel:+17472391198"))
for nm, pr, ph, cat, d in P:
    slug = re.sub(r"[^a-z0-9]+", "-", nm.lower()).strip("-")
    items.append(dict(n=nm, p=money(pr), c=cat, d=d, full=d, img=pic(ph, slug) if ph is not None else "", ai=False,
                      sizes=[], base=pr, groups=[], link="tel:+17472391198"))
menu = {"cats": ["Coffee", "Matcha", "Refreshers", "Hot Coffee", "Pastries", "Mousse"], "items": items}
(dst / "menu-data.js").write_text("window.KOVI_MENU = " + json.dumps(menu, ensure_ascii=False, indent=0) +
    ";\nKOVI_HOURS = " + json.dumps(L["hours"]) + ";\nwindow.KOVI_HOURS = KOVI_HOURS;\n", encoding="utf-8")
pic(19, "pumpkin-spice"); pic(44, "joyful-lychee"); pic(45, "storefront")

# ---- page edits ----
ip = dst / "index.html"; s = ip.read_text(encoding="utf-8")
def sl(m, n): return re.sub(r"[^a-z0-9]+", "-", (m + " " + n).lower()).strip("-")
HERO = [  # mood word, drink index, bg, deep, acc
 ("COMFORTED", 0, "#F3E2CC", "#4A2C1D", "#B07A45"), ("CHEERFUL", 9, "#F8DDE2", "#5E2A2F", "#D1677A"),
 ("SATISFIED", 2, "#EAD7C3", "#3A2015", "#8A5530"), ("PLAYFUL", 8, "#F4EBC4", "#3E4A1C", "#8AA05A"),
 ("DREAMY", 13, "#E3E0F4", "#36295C", "#7A6FC9"), ("FOCUSED", 7, "#E2EBCF", "#2F4220", "#6E8F3E"),
 ("GROUNDED", 1, "#F1DEC6", "#4A2C1D", "#C08447"), ("ENERGIZED", 5, "#F0D9BF", "#4E2A12", "#B5662E"),
]
F = []
for w, i, bg, dp, ac in HERO:
    m, nm, pr, feel, ing, *_ = D[i]
    F.append(f"{{n:{json.dumps(nm)}, w:'{w}', cat:'Feeling {m.lower()}', p:'{money(pr)}', img:'{sl(m, nm)}', bg:'{bg}', deep:'{dp}', acc:'{ac}', sp:['#ffffff','{dp}','{bg}','{ac}'], d:{json.dumps((feel.capitalize()+'. ' if feel else '')+ing+'.')}}}")
NEWF = "const F=[\n " + ",\n ".join(F) + "\n];"
s = re.sub(r"const F=\[\n.*?\n\];", lambda _: NEWF, s, count=1, flags=re.S)
FDL = [("Almond Croissant", "ALMOND", "#F4E2C8", "#6B4A22", "#C08A4B"), ("Pain au Chocolat", "CHOCOLAT", "#EED7C2", "#4E2C17", "#A2602F"),
       ("Plain Croissant", "CROISSANT", "#F6E6CC", "#5A3A14", "#C58B3A"), ("Coffee Bean Mousse", "MOUSSE", "#EAD9C6", "#3B2618", "#8A5A35"),
       ("Cacao Mousse", "CACAO", "#E6D3C2", "#2E1A10", "#6B3F24"), ("Biscoff Tart", "BISCOFF", "#F0DCC2", "#5A3315", "#B8743A"),
       ("Fruit Mousse", "FRUIT", "#E4E3F2", "#2C2F5E", "#5B63B0")]
NEWFD = "const FD=[\n " + ",\n ".join(f"['{a}','{b}','{c}','{d}','{e}',['#fff','{e}','{c}','{d}']]" for a, b, c, d, e in FDL) + "\n].map"
s = re.sub(r"const FD=\[\n.*?\n\]\.map", lambda _: NEWFD, s, count=1, flags=re.S)
R = [
 ('id="imgA" alt="Bueno Iced Latte in a The Morning Mood cup" src="img/bueno-iced-latte.webp"', f'id="imgA" alt="Cookie Butter Latte" src="img/{sl("Comforted","Cookie Butter Latte")}.webp"'),
 ('img/bueno-iced-latte.webp', f'img/{sl("Comforted","Cookie Butter Latte")}.webp'),
 ('img/cookie-butter-iced-latte-t.webp', f'img/{sl("Cheerful","Strawberry Matcha Latte")}-t.webp'),
 ('<span id="nextName">Cookie Butter</span>', '<span id="nextName">Strawberry Matcha Latte</span>'),
 ('img/mortadella-croissant.webp', 'img/almond-croissant.webp'), ('alt="Mortadella Croissant"', 'alt="Almond Croissant"'),
 ('>Mortadella Croissant<', '>Almond Croissant<'), ('>MORTADELLA<', '>ALMOND<'), ('>BUENO<', '>COMFORTED<'),
 ('<span class="tag">Good sip, good mood.</span>', '<span class="tag">Choose your mood.</span>'),
 ('>Bueno Iced Latte<', '>Cookie Butter Latte<'), ('>Cold Foam Series<', '>Feeling comforted<'),
 ('A double shot of espresso over ice, topped with Bueno cold foam.', 'Sweet, nostalgic, and cozy. Double shot espresso, Biscoff cookie butter, cold foam and Biscoff cookie crumbles.'),
 ('>A$10.50<', '>$7.50<'),
 ('Something for <em>every</em> mood.', 'Choose <em>your</em> mood.'),
 ('Specialty coffee, matcha, smoothies and fresh food. Order online and pick up from the shop.', 'Every drink is named for a feeling. Coffee, ceremonial matcha, refreshers, pastries and mousse – tap any item for details.'),
 ('Menu and prices (AUD) from our online ordering. Items can sell out during the day. Some photos are illustrative.', 'Menu and prices (USD) from our in-store menu. Desserts sell out fast – come early!'),
 ('Order for pickup', 'Call (747) 239-1198'),
 ('From the cabinet', 'Something sweet'), ('Fresh food, <em style="font-style:italic">every</em> morning.', 'Pastries &amp; <em style="font-style:italic">mousse</em>.'),
 ('Fresh food made every morning. Swipe or tap to explore.', 'Croissants, tarts and our famous mousse desserts. Swipe or tap to explore.'),
 ('Made with care, <em>locally</em> loved.', 'Your new <em>favorite</em> coffee spot.'),
 ('Specialty coffee, matcha and our signature cold foam, served with a smile in Granada Hills, CA. Our syrups are made in house, our cold brew is brewed in house for 24 hours, and every drink is made with love.',
  'At The Morning Mood in Granada Hills, every drink is named for a feeling – Comforted, Grounded, Locked In, Cheerful. Tell us your mood and we make the cup: double-shot espresso, ceremonial grade matcha, house-made purées and cold foam on top.'),
 ('“We take our coffee seriously. Ourselves? Not so much.”', '“Choose your mood.”'),
 ('<h3>House-made syrups</h3><p>Our syrups are made right here in house, with love.</p>', '<h3>House-made purées</h3><p>Date, banana and strawberry purées, house honey and brown sugar syrup.</p>'),
 ('<h3>24-hour cold brew</h3><p>Brewed fresh in house daily. Top it with cold foam.</p>', '<h3>Ceremonial matcha</h3><p>Six matcha moods, from Focused to Elevated, all with ceremonial grade matcha.</p>'),
 ("<h3>Signature cold foam</h3><p>From Bueno to Cookie Butter to Blackberry Cheesecake, our cold foam series is what we're known for.</p>", '<h3>Choose your mood</h3><p>Every drink on the menu is named for how you feel – so ordering is part of the fun.</p>'),
 ('<h3>Local favourites</h3><p>Fresh, local and made for your regulars.</p>', '<h3>Mood milk ♥</h3><p>Whole, oat or almond – your drink, your way.</p>'),
 ('Pop in for a cold foam, or order online and skip the line.', 'Open every day, 7AM–4PM. Stop by and sip on some of the tastiest drinks in Granada Hills.'),
 ('Order online</a>', 'Call us</a>'), ('Order now · pickup', 'Call (747) 239-1198'), ('Order this', 'Call to order'),
 ('alt="Bueno Iced Latte "', 'alt="Cookie Butter Latte"'),
 ('<br>Email: <a href="https://www.instagram.com/themorningmoodcafe/">@themorningmoodcafe</a>', '<br>Phone: <a href="tel:+17472391198">(747) 239-1198</a>'),
 (f'<a href="https://www.instagram.com/themorningmoodcafe/" target="_blank" rel="noopener">Instagram</a>', '<a href="https://www.instagram.com/themorningmoodcafe/" target="_blank" rel="noopener">Instagram</a><a href="https://www.tiktok.com/@the_morning_mood" target="_blank" rel="noopener">TikTok</a>'),
 ("const ORDER_URL='#menu';", "const ORDER_URL='tel:+17472391198';"),
 ('Free website preview for @themorningmoodcafe', 'Website concept for @themorningmoodcafe'),
 ('Prices in AUD as listed on our online ordering and may change. Some menu photos are illustrative and the real item may look a little different.', 'Prices in USD from our in-store menu and may change. Photos from @themorningmoodcafe.'),
 ("You finish and pay on our online ordering page.", "Call us or order in store."),
 ("money=v=>'A$'", "money=v=>'$'"), ('A$0.00', '$0.00'),
 ('<span>Good sip</span><span>Good mood</span><span>Signature cold foam</span><span>House-made syrups</span><span>24-hour cold brew</span><span>Matcha</span>',
  '<span>Choose your mood</span><span>Comforted</span><span>Ceremonial matcha</span><span>Grounded</span><span>Cold foam</span><span>Cheerful</span>'),
]
for a, b in R:
    if a not in s: print("MISS:", a[:70])
    s = s.replace(a, b)
s = s.replace("<span>Good sip</span>", "<span>Choose your mood</span>").replace("<span>Good mood</span>", "<span>Comforted</span>")
s = s.replace("<span>Signature cold foam</span>", "<span>Ceremonial matcha</span>").replace("<span>House-made syrups</span>", "<span>Grounded</span>")
s = s.replace("<span>24-hour cold brew</span>", "<span>Cold foam</span>").replace("<span>Matcha</span>", "<span>Cheerful</span>")
s = s.replace("A$", "$").replace("(AUD)", "(USD)")
ip.write_text(s, encoding="utf-8")
p2 = dst / "privacy.html"; p2.write_text(p2.read_text(encoding="utf-8").replace("A$", "$"), encoding="utf-8")
print("left KOVI words:", [w for w in ["KOVI Café", "Ormeau", "Bueno", "kovicafe", "Fuel Bakehouse"] if w in s])
