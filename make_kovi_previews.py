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

def J(slug,name,short,ig,theme,kind,city,tagline):
    return dict(slug=slug,name=name,short=short,ig=ig,initials="",color=theme[0],logo="logo-%s.jpg"%ig,theme=theme,kind=kind,city=city,area=city,tagline=tagline,hours=None,jp=True)
LEADS += [
 J("lucky-coffee-stand","LUCKY COFFEE STAND","LUCKY","luckycoffeestand",("#4C5241","#2F3328","#E4E7DC"),"コーヒースタンド","鎌倉","2026年12月20日オープン。鎌倉の小さなコーヒースタンド。"),
 J("mikke-cafe","cafe&space mikke","mikke","mikke.cafe",("#8A6F5A","#5C4636","#F1E8DF"),"カフェ＆スペース","日本","みんなが集まる、あたたかいカフェ＆スペース。"),
 J("open-mind-cafe","Open Mind Cafe","OPEN MIND","openmindcafe_jp",("#7A5A3A","#3B2A1A","#EFE4D6"),"ほうじ茶カフェ","広島","広島のほうじ茶カフェ。12月19日オープン。"),
 J("anba-roasters","ANBA ROASTERS TOKYO","ANBA","anba.coffee",("#3C3A36","#1E1D1B","#E8E5DE"),"コーヒーロースター","東京・文京区小石川","小石川の自家焙煎コーヒー。"),
 J("engawa-cafe","ENGAWA CAFE","ENGAWA","engawa_cafe.dog",("#8A7A5C","#5A4E38","#EFEADF"),"ドッグラン併設カフェ","日本","愛犬と一緒にくつろげる縁側カフェ。"),
 J("hanauta","Food Studio Hanauta","HANAUTA","hanauta.hokkaido",("#6B7F5E","#45553C","#E6EDE0"),"フードスタジオ","北海道・深川","深川のフードスタジオ。心がはなうたになるごはん。"),
 J("kimiya-coffee","KIMIYA COFFEE","KIMIYA","kimiya_tokyo",("#7E8C66","#4F5A3E","#E9EDE0"),"コーヒー","東京・足立区","足立区のコーヒー店。12月16日オープン。"),
 J("le-canari","Le Canari","CANARI","le_canari",("#0189C5","#016591","#D6EEF8"),"フレンチレストラン","葉山","葉山の小さなフレンチレストラン。"),
 J("panya-nichigetsu","ぱんや ニチゲツ","ニチゲツ","panya.nichigetsu",("#9A6B3F","#5E3F22","#F3E8DA"),"パン屋","千葉・印西","印西の小さなパン屋さん。"),
 J("tsukinoshita","Tsukinoshita","月の下","komori_no_tsukinoshita",("#4D86E5","#2F5FAF","#DDE8FA"),"宿と喫茶","岡山","岡山の宿と喫茶。"),
 J("hanatoki-cafe","花と木","花と木","hanatoki_cafe1119",("#799655","#52683A","#E7EEDC"),"カフェ","福井・越前","越前のカフェ。11月19日オープン。"),
 J("lolo-cafe","LOLO CAFE","LOLO","lolo_cafe.aizu",("#6B4A2B","#47331E","#EFE4D6"),"蔵カフェ","福島・喜多方","喜多方の蔵カフェ。2027年春オープン予定。"),
 J("tenshi-no-hashigo","天使のはしご","天使のはしご","tensino.hasigo",("#7A6A35","#4A3F1E","#F0EADA"),"自家焙煎珈琲","日本","自家焙煎珈琲の店。"),
 J("lily-bakery","LILY BAKERY","LILY","lilybakery.kyoto",("#B08A5E","#7A5C3A","#F5EDE2"),"ベーカリー","京都・出町柳","出町柳のベーカリー。12月15日オープン。"),
 J("melon-lab","MELON LAB. 保谷","MELON LAB","melonlab_houya",("#7DAA3C","#4F7322","#EAF3DC"),"メロンパン専門店","西東京市・保谷","保谷のメロンパン専門店。"),
 J("iride","IRIDE","IRIDE","iride.komagome",("#BA8E2F","#83611B","#F6EBD3"),"イタリアン","東京・駒込","駒込の小さなイタリアン。2027年1月オープン。"),
 J("hanasaki-ramen","花咲ラーメン店","花咲","hanasaki.ramen",("#B5332A","#7A1F19","#F6DCD9"),"ラーメン","山梨・韮崎","韮崎のラーメン店。12月4日オープン。"),
 J("ramen-meiso","らぁ麺 明蒼","明蒼","ramen.meiso2026",("#2F4A6B","#1C2E44","#DDE5EF"),"醤油らぁ麺","福岡・久留米","久留米の醤油らぁ麺。12月中旬オープン。"),
 J("imillee-cafe","imillee cafe","imillee","imillee_cafe",("#7D8EA3","#526276","#E6EBF1"),"カフェ","東京・墨田区両国","両国のカフェ。11:00〜18:00。"),
 J("125-street-diner","125 STREET DINER","125","125streetdiner",("#4F1B40","#33102A","#F0DCE9"),"アメリカンダイナー","埼玉・行田","古き良きアメリカンカルチャーを、行田から。"),
]

LEADS += [
 J("amici","BRACERIA e CAFFETTERIA Amici","Amici","amc_kgw",("#6B212F","#45141E","#F2DDE1"),"炭火とエスプレッソのお店","日本","炭火とエスプレッソのイタリアンカフェ。"),
 J("goat-coffee-stand","goat coffee stand","goat","goat_coffeestand",("#5F7378","#3E4C50","#E2E9EB"),"コーヒースタンド","栃木・宇都宮","宇都宮市清原台の小さなコーヒースタンド。"),
 J("cafe-moni","cafe moni。","moni","cafemoni_okayama",("#2E837C","#1D5953","#D9EEEC"),"カフェ","岡山","岡山駅東口から徒歩5分のカフェ。"),
 J("drago-felice","Drago Felice","Drago","drago_felice",("#C5483F","#8C2F28","#F7DEDB"),"コーヒー専門店","滋賀・大津","コーヒー好きが手掛ける、コーヒーだけのお店。"),
 J("ennt-donuts","ennt","ennt","ennt.donuts",("#C98A4B","#8E5D2C","#F5E8D8"),"ドーナツ","大阪・南堀江","2026年11月29日オープンのドーナツ店。"),
 J("yadorigi","喫茶 やどり樹","やどり樹","yadorigi_moriya",("#7A4A22","#582E10","#F1E4D6"),"喫茶店","茨城・守谷","クリームソーダとトーストのお店。"),
 J("mimi-coffee","mimicoffee","mimi","mimi_coffee_3351",("#8A5E4A","#5E3E30","#F2E6DF"),"自家焙煎コーヒースタンド","静岡・御殿場","5年間のキッチンカー営業を経てオープンした自家焙煎コーヒースタンド。"),
 J("amber-bakery","Amber bakery & coffee roastery","Amber","amber_bakery_coffeeroastery",("#A06C08","#6E4A04","#F6EAD2"),"ベーカリー × ロースタリー","日本","ベーカリー × ロースタリー × カフェ。"),
 J("cafe-charm","cafe CHARM","CHARM","cafecharm2026",("#B5824E","#7E5732","#F4E9DC"),"カフェ","日本","12月1日フルオープン。テイクアウトもできます。"),
 J("cook-house","クック・ハウス","クック・ハウス","cook.house_sharecafe",("#1D59EF","#123FAE","#DCE6FD"),"日替わりシェアカフェ","横浜・新杉田","新杉田公園前、青いコンテナハウスの日替わりシェアカフェ。"),
 J("pantoaau","pantoaau（パントアーウ）","pantoaau","pantoaau079",("#B0703A","#7A4C25","#F4E6D8"),"パン","兵庫・加古川","加古川で生まれ育ったパン屋。"),
 J("corgi-corgi","ベーカリー コーギーコーギー","コーギーコーギー","bakery_corgicorgi",("#B48666","#7D5A42","#F5EBE3"),"パン屋","愛媛・松山","松山のパン屋。12月9日プレオープン。"),
 J("hamayoshi","はまよし製菓","はまよし","hamayoshi2139",("#A0784A","#6E5230","#F3EBE0"),"ベーカリー","日本","毎日食べたい、まちのパン屋さん。"),
 J("plume","Plume（プリュム）","Plume","plume_boulangerie",("#A8925C","#76663E","#F4EFE2"),"ブーランジェリー","福岡・博多","博多クロワッサン発祥のお店。"),
 J("panya-koruri","パン屋コルリ","コルリ","panya.koruri",("#4F7FA6","#355775","#DFEAF3"),"パン屋","日本","小さなまちのパン屋さん。"),
 J("bakery-macond","Bakery Macond.","Macond.","bakery.macond",("#1F5A3A","#123A25","#DDEDE3"),"パン屋","奈良・西大寺","夫婦2人でやっている小さなパン屋。2026年12月4日オープン。"),
 J("cherbourg","CHERBOURG bread","CHERBOURG","cherbourgbread",("#7A5A3C","#4F3A26","#F1E9E0"),"ベーカリー","大分","大分市のパン屋さん。"),
 J("himawari-pan","ひまわりパン","ひまわり","himawaripan2",("#E0A21B","#A87610","#FBF0D4"),"手作りパンのお店","静岡・浜松","名物は9種のもちもち食パンとピッツァビアンカ。"),
 J("rokurokudo","六六堂パン制作所","六六堂","rokurokudo_bread_factory",("#6B5A4B","#4B4139","#EFE9E3"),"ハードパン専門店","神奈川・平塚","住宅街の小さなハードパン専門店。"),
 J("kinomi-bagel","kinomiベーグル","kinomi","kinomi_bagel",("#7A4A34","#43281D","#F2E5DE"),"ベーグル","広島・安佐南区","長期低温発酵のもちもちベーグル。"),
]

def A(slug,name,short,ig,theme,kind,city,area,tagline):
    return dict(slug=slug,name=name,short=short,ig=ig,initials="",color=theme[0],logo="logo-%s.jpg"%ig,theme=theme,kind=kind,city=city,area=area,tagline=tagline,hours=None,au2=True)
AU2 = [
    A("beebs-coffee","Beebs Coffee","BEEBS","beebs_coffee",("#CD8256","#9D572E","#F5E7DF"),"Mobile coffee van","Brisbane","Brisbane QLD","Great coffee, wherever you are. Find the Beebs van around Brisbane or book us for your next event."),
    A("sakuraya","Sakuraya","SAKURAYA","sakuraya_brisbane",("#E8896A","#C2532C","#F8E6DE"),"Bubble tea & drinks","Sunnybank, Brisbane","Sunnybank QLD","Fresh bubble tea, fruit teas and sweet treats, made to order in Sunnybank."),
    A("handcrafted-cafe","Handcrafted Café","HANDCRAFTED","hcbymochamartin",("#6B5A4E","#4A3D34","#F1EBE6"),"Café by Mocha Martin","Brisbane","Brisbane QLD","Coffee and food made by hand, with care, every single day."),
    A("cult-coffee","Cult Coffee","CULT","cult.coffee.brisbane",("#E8604F","#B83A2B","#F8E2DE"),"Specialty coffee","Brisbane","Brisbane QLD","Specialty coffee for the regulars who keep coming back. Join the cult."),
    A("ugly-coffee","Ugly Coffee","UGLY","ugly.coffeegraceville",("#8C7A5B","#5F523C","#F2EAD9"),"Neighbourhood coffee","Graceville, Brisbane","Graceville QLD","Beautiful coffee with a not-so-pretty name. Your local in Graceville."),
    A("sunny-side","Sunny Side Café","SUNNY SIDE","sunnyosidecafe",("#2B2B2B","#111111","#EEECE8"),"Café","Eatons Hill, Brisbane","Eatons Hill QLD","Coffee, brunch and good vibes on the sunny side of Eatons Hill."),
    A("espresso-one","Espresso One","ESPRESSO ONE","espresso_one_drive_thru",("#C9242B","#8C191E","#F6DEDF"),"Drive-thru coffee","Queensland","QLD","Fast, friendly drive-thru coffee. Order, pick up and keep moving."),
    A("homebody-cafe","Homebody Café","HOMEBODY","homebodycafe_",("#1C1C1C","#000000","#EDEDED"),"Coffee & toasties","Cranbourne, Melbourne","Cranbourne VIC","Good coffee and golden toasties in Cranbourne. Come as you are."),
    A("pop-n-co","Pop N Co","POP N CO","popnco_coffee",("#1E1E1E","#000000","#EFEFEF"),"Coffee van","Australia","AU","Pop in, perk up. Coffee on wheels for markets, parties and events."),
    A("canned","canned.","CANNED","canned.melb",("#E8506A","#B8253F","#F8E0E5"),"Drinks delivery","Melbourne West & Geelong","Melbourne West & Geelong VIC","Your favourite café drinks, sealed fresh in a can and delivered across Melbourne West and Geelong."),
    A("dipped-loaded","Dipped & Loaded","DIPPED","dipped.loaded",("#6B3E26","#47291A","#F3E6D6"),"Desserts & drinks","Menai, Sydney","Sydney NSW","Desserts, drinks, custom cakes and dessert bars for every celebration."),
    A("betterburnt","Betterburnt","BETTERBURNT","betterburnt.melb",("#5E6E4E","#3E4A33","#DCE3D3"),"Basque cheesecake","Melbourne","Melbourne VIC","Gluten-free Basque cheesecake, baked fresh and creamy. Flavours rotate in store."),
    A("market-espresso","Market Espresso","MARKET","marketespresso",("#3F7FB0","#2A5A80","#E2ECF4"),"Café","Queen Vic Market, Melbourne","Queen Victoria Market, Melbourne VIC","A quirky little café in the hustle and bustle of the Queen Vic Market. Look for the blue cup."),
    A("moffee","moffee","MOFFEE","moffee_cafe",("#1A1A1A","#000000","#EEEAE4"),"Café","Craigieburn, Melbourne","312 Hume Hwy, Craigieburn VIC","Early coffee and good food on the Hume Highway, Craigieburn. Open from 5:45am weekdays."),
    A("at-home-coffee","At Home Coffee Co.","AT HOME","athomecoffeeco",("#4A4A42","#2E2E29","#EFEDE6"),"Coffee & kitchen","Australia","AU","Let's meet at home. Coffee, drinks and food, Monday to Saturday from 7am."),
    A("ena-coffee","ENA Coffee Roasters","ENA","enacoffeeroasters",("#1A1A1A","#000000","#ECECEC"),"Coffee roasters","Sydney","Sydney NSW","Small-batch specialty coffee, roasted with care in Sydney."),
    A("frankies-coffee-bar","Frankies Coffee Bar","FRANKIES","frankiescoffeebar",("#495B7C","#333F56","#E5E9EF"),"Coffee shop","Brisbane","Brisbane QLD","Early coffee from 5am, burgers and brekky on the weekend. Your morning stop."),
    A("corn-street","Corn Street","CORN STREET","_cornstreet",("#1F3E7A","#142A54","#E1E8F4"),"Kitchen · merchant · social","Waterworks Rd, Brisbane","498 Waterworks Rd, Brisbane QLD","Kitchen, merchant and social spot on Waterworks Road. Coffee, food and good company."),
    A("junction-bne","Junction","JUNCTION","junction.bne",("#6A1A2A","#43101A","#F4E1E5"),"Specialty drinks & brunch","Brisbane","Brisbane QLD","Specialty drinks and brunch, open daily. Meet you at the Junction."),
    A("cafe-mori","Cafe Mori","MORI","cafemoribne",("#2F4A3E","#1E3028","#E3ECE7"),"Specialty coffee & breakfast","Brisbane","Brisbane QLD","Specialty coffee and Japanese-inspired breakfast, in a calm little forest café."),
]
LEADS += AU2

import colorsys as _cs
def Z(ig,name,short,main,kind,city,tagline,hk=False):
    r,g,b=[int(main[i:i+2],16)/255 for i in (1,3,5)];h,l,sat=_cs.rgb_to_hls(r,g,b)
    f=lambda t:'#%02X%02X%02X'%tuple(int(x*255) for x in t)
    theme=(main,f(_cs.hls_to_rgb(h,max(l*.7,.08),sat)),f(_cs.hls_to_rgb(h,.93,min(sat,.5))))
    slug=ig.strip('._').replace('_','-').replace('.','-').replace('--','-').replace('--','-')
    return dict(slug=slug,name=name,short=short,ig=ig,initials="",color=main,logo="logo-%s.jpg"%ig,theme=theme,kind=kind,city=city,area=city,tagline=tagline,hours=None,zh=True,hk=hk)
B="#3A2A1E"
ZH = [
 Z("southcity_coffee","城南咖啡","城南",B,"精品手沖咖啡","台北","台北精品手沖咖啡，用一杯好咖啡陪你過日常。"),
 Z("common_tearoom","COMMON Tea Room","COMMON","#AA552C","現代台灣茶室","台中","台中的現代台灣茶室。"),
 Z("senbarmori","森．Bar Mori","森","#263C18","咖啡廳・酒吧","林口","白天咖啡，晚上微醺。寵物友善。"),
 Z("after_sunset_64","日落之後","日落之後","#D07039","咖啡廳","台灣","日落之後，來一杯溫暖的咖啡。"),
 Z("middlerestro","禾間糧倉","禾間","#E0603F","早午餐・義大利麵","台中","台中西區的早午餐與義大利麵。"),
 Z("saludcoffee2025","SALUD COFFEE","SALUD","#01567B","自家烘焙咖啡","台灣","用一杯咖啡，為今天乾杯。"),
 Z("muisland_cafe","沐嶼咖啡","沐嶼","#062947","咖啡廳","新竹","嚴選小農，在地生產、在地烘焙。"),
 Z("xiang.dau_cafe","向島咖啡","向島","#E06A8A","自烘咖啡店","鶯歌","一杯咖啡與一段島嶼時光。"),
 Z("mirror___room","Mirror Room","MIRROR","#1F3A57","咖啡・早午餐","台中","Coffee、Brunch、Boozy，每天都在。"),
 Z("alldaycoffeehk","ALLDAY coffee","ALLDAY","#222222","冷萃咖啡","香港・黃竹坑","黃竹坑的精製冷萃咖啡。",True),
 Z("forestcafe2026","Forest Cafe","FOREST","#2F4A2A","咖啡店","香港・荃灣","荃灣沙咀道的森林系咖啡店。",True),
 Z("libertycoffeewine","LIBERTY Coffee Wine","LIBERTY","#C46A7A","咖啡・葡萄酒","香港・佐敦","白天咖啡，晚上葡萄酒。",True),
 Z("aprilcoffeelab","APRIL COFFEE LAB","APRIL","#804034","咖啡店","香港","自2021年開始用心沖煮。",True),
 Z("fonji.bakery","fonji bakery","fonji","#8B8471","生日蛋糕","香港","手工鮮忌廉與牛油忌廉生日蛋糕。",True),
 Z("fanscafekh","FANs CAFÉ","FANs",B,"咖啡・禮盒","高雄・楠梓","高雄楠梓的咖啡與甜點禮盒。"),
 Z("94iscafe_","I's cafe","I's","#2E4A7A","童話咖啡廳","台灣","走進童話世界的咖啡廳。"),
 Z("kigetsu_kohi","曦玥珈琲","曦玥","#2E7FB0","咖啡・銅鑼燒","台灣","咖啡與銅鑼燒專賣。"),
 Z("gobble_black","GOBBLE BLACK 嘎啵咖啡","GOBBLE","#222222","咖啡・甜點","台灣","嘎啵咖啡，咖啡與甜點。"),
 Z("sevenone_takao","柒壹喫堂","柒壹","#644A3A","早午餐・咖啡","高雄・鹽埕","白天早午餐，晚上咖啡店。"),
 Z("baki_dessert","Baki玐崎","Baki",B,"飯後甜點","台灣","人家說的飯後甜點。"),
 Z("_coffee_up","COFFEE UP 瑞秋咖啡","COFFEE UP",B,"澳式咖啡","台灣","澳式咖啡、甜點與植物奶。"),
 Z("cafe.lume_hexi","煦咖啡 LUME Café","LUME","#6A665D","早午餐・精品咖啡","台灣","早午餐、精品咖啡與進口家具。"),
 Z("delightxcoffee","De.Light x Coffee","DE.LIGHT","#555555","咖啡・家居美學","台灣","義式、手沖咖啡與家居好物。"),
 Z("petrichorcafe.hsinchu","Petrichor 語續咖啡","Petrichor","#2C4B2C","咖啡廳","新竹","新竹的語續咖啡，雨後的溫柔味道。"),
 Z("cafeleverie","Café Léverie 李想","Léverie",B,"咖啡廳","新竹・湖口","湖口的溫柔咖啡廳。"),
 Z("23coffeeroastersdongda","23 Coffee Roasters Lab","23","#B5882F","咖啡烘焙","台灣","自家烘焙咖啡與植栽。"),
 Z("wooli_cafe","WOOLI CAFE","WOOLI","#4C463B","咖啡廳","台灣","WOOLI是韓文「我們」，用一杯咖啡傳遞快樂。"),
 Z("vibelab_cafe","VIBE LAB","VIBE LAB","#222222","咖啡・DJ","台灣","咖啡、音樂與DJ活動。"),
 Z("sproutcafedesserts","最初 Sprout","最初",B,"咖啡・甜點","台灣","平日不限時的咖啡甜點店。"),
 Z("lookcafe98","鹿可咖啡","鹿可",B,"咖啡店","新竹","單品手沖、義式咖啡與自製甜點。"),
 Z("sheepy_cafe","sheepy cafe 羊毛果実","sheepy","#8A6A55","咖啡・甜點","台灣","軟綿綿的咖啡與甜點。"),
 Z("cafemoodmood","有沐咖啡","有沐",B,"早午餐・咖啡","台灣","早午餐、義大利麵、咖啡與甜點。"),
 Z("avogrove_cafe","酪林咖啡","酪林","#E0603F","早午餐・寵物友善","桃園・中壢","咖啡、早午餐、甜點，寵物友善。"),
 Z("sun.in.autumn_","秋旭","秋旭","#E2874C","咖啡廳","台灣","秋水明落日，旭日又東昇。"),
 Z("miesbrunch","小咩手作輕食廚房","小咩",B,"手作輕食","台灣","手作輕食與早午餐。"),
 Z("chen_juo0909","宸酌咖啡","宸酌","#1B2719","咖啡","台灣","用心沖煮的每一杯咖啡。"),
 Z("cuppacuppa_cafe","CuppaCuppa","CUPPA","#222222","咖啡站","台北","台北的咖啡站。"),
 Z("sanshistudio_","SANSHI CAFE 參拾咖啡","SANSHI",B,"咖啡・咖椰吐司","台灣","冷奶油咖椰吐司與咖啡。"),
 Z("imnr.comastand","imnr coffee matcha stand","imnr","#65331A","咖啡・抹茶","台灣","不急，慢慢來。"),
 Z("pinthesavor.tw","品 PIN THÉ SAVOR","品","#7D8A2A","台灣磨茶","台北・大稻埕","用新的方式認識台灣茶。"),
 Z("hioh_cafe","歇歇 hioh","hioh","#222222","咖啡・甜點","台灣","咖啡與甜點，歇歇的小場所。"),
 Z("coffeespace_tw","Coffee Space","Coffee Space",B,"咖啡店","台灣","Coffee Space是根本，Coftail是延伸。"),
 Z("cafeperse","珀舍 Perse","珀舍","#C8463C","巴斯克蛋糕","桃園・中壢","巴斯克蛋糕專門，全台宅配。"),
 Z("iamsunisland","光嶼 Sun Island","光嶼",B,"咖啡・甜點","桃園・楊梅","光嶼咖啡，咖啡與甜點。"),
 Z("hoyucafe","禾與 HOYU CAFÉ","禾與","#6E7D5E","咖啡廳","桃園","禾與，和你共享日常。即將開幕。"),
 Z("song_song1023","松松咖啡","松松","#6F9A7F","深夜咖啡","桃園","平日不限時，週五六營業到凌晨。"),
 Z("aug.coffee_","Aug. Coffee 捌月珈琲","AUG","#AF8E5C","咖啡店","桃園","捌月珈琲，用心的每一杯。"),
 Z("linckgelato","LINCK Gelato","LINCK","#1E1E1E","義式冰淇淋","桃園","天然、綿密的義式冰淇淋。"),
 Z("tsimtsiok","斟酌咖啡","斟酌","#555555","咖啡店","台南","以用心製作的咖啡，與每一位客人誠心相待。"),
 Z("77.coffee_","77. Coffee","77","#B9917A","咖啡廳","台南","台南的小咖啡廳。"),
]
LEADS += ZH

HERO_CSS = """
/* preview hero */
.hero0{position:relative;min-height:min(88vh,760px);display:flex;align-items:center;background:radial-gradient(circle at 80% 20%,color-mix(in srgb,var(--brandc) 35%,transparent),transparent 55%),var(--cream);padding:120px 0 70px;overflow:hidden}
.hero0 .big{position:absolute;right:-2vw;bottom:-4vw;font-family:var(--f-display);font-weight:900;font-size:clamp(6rem,24vw,24rem);line-height:.8;color:var(--brandc);opacity:.08;white-space:nowrap;pointer-events:none}
.hero0 .wrap{position:relative;display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:center}
.hero0 h1{font-size:clamp(2.6rem,7vw,6.4rem);word-break:keep-all;overflow-wrap:anywhere;margin:14px 0 18px}
.hero0 h1 em{color:var(--brandc);font-style:italic}
.hero0 p.lead0{font-size:1.15rem;color:var(--muted);max-width:44ch}
.hero0 .ctas0{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.hero0 .badge0{justify-self:center;width:min(300px,70vw);aspect-ratio:1;border-radius:50%;background:var(--brandsoft);display:grid;place-items:center;box-shadow:0 30px 60px rgba(0,0,0,.15)}
.hero0 .badge0 img{width:170px;height:170px;border-radius:50%;box-shadow:0 0 0 6px #fff,0 0 0 10px var(--brandc)}
.hero0 .meta0{display:flex;gap:22px;flex-wrap:wrap;margin-top:30px;font-size:.92rem;color:var(--muted)}
.hero0 .meta0 b{display:block;color:var(--ink);font-family:var(--f-display);font-size:1.2rem}
.pvbox{max-width:1100px;margin:0 auto;padding:0 24px;transform:translateY(-34px)}.pvbox div{background:var(--brandsoft);border:2px dashed var(--brandc);border-radius:18px;padding:18px 22px;font-size:1rem;line-height:1.55;color:var(--ink)}.pvbox b{color:var(--brandc)}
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
      <span class="pv-note">{('@'+l['ig']+'様への無料ウェブサイトプレビュー') if l.get('jp') else (('為 @'+l['ig']+' 製作的免費網站預覽') if l.get('zh') else ('Free website preview for @'+l['ig']))}</span>
      <span class="eyebrow" style="display:block;margin-top:18px">{l['kind']} · {l['city']}</span>
      <h1>{l['name'].replace(' ', ' <em>', 1) + '</em>' if ' ' in l['name'] else '<em>' + l['name'] + '</em>'}</h1>
      <p class="lead0">{l['tagline']}</p>
      <div class="ctas0"><a class="btn btn-red" href="#menu">{'メニューを見る' if l.get('jp') else ('查看菜單' if l.get('zh') else 'See the menu')}</a><a class="btn btn-line" href="#visit">{'アクセス' if l.get('jp') else ('交通資訊' if l.get('zh') else 'Visit us')}</a></div>
      <div class="meta0"><div><b>@{l['ig']}</b>{'Instagram' if (l.get('jp') or l.get('zh')) else 'on Instagram'}</div><div><b>{l['city'].split(',')[0].split('・')[-1]}</b>{'日本' if l.get('jp') else ('香港' if l.get('hk') else '台灣') if l.get('zh') else (l['area'].split(',')[-1].strip() if ',' in l['area'] else l['area'].split()[-1])}</div></div>
    </div>
    <div class="badge0"><img src="img/logo.jpg" alt="{l['name']} logo"></div>
  </div>
</section>
{('<div class="pvbox"><div><b>👋 This is a free preview made for @'+l['ig']+'.</b> The drinks, food, photos and prices below are only examples. Your real website will show <b>your own drinks, menu, photos and colours</b> — exactly as you choose. No cost, no obligation.</div></div>') if l.get('au2') else ('<div class="pvbox"><div><b>👋 這是為 @'+l['ig']+' 免費製作的網站預覽。</b>下方的飲品、餐點、照片和價格都只是範例。正式網站會使用<b>您自己的飲品、菜單、照片和顏色</b>，完全依照您的喜好。免費，沒有任何義務。</div></div>' if l.get('zh') else '')}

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
    if l.get("jp") or l.get("zh"):
        import re
        if l.get("zh"):
            import zh_text as ja_text
            sym,cur,fac,lang = ("HK$","HKD",5,"zh-HK") if l.get("hk") else ("NT$","TWD",20,"zh-TW")
            yen=lambda mo: sym+str(int(round(float(mo.group(1))*fac)))
        else:
            import ja_text
            sym,cur,lang=None,"JPY","ja"
            yen=lambda mo: "¥{:,}".format(int(round(float(mo.group(1))*100,-1)))
        m = re.sub(r"A\$(\d+(?:\.\d+)?)", yen, m)
        ip = dst / "index.html"; t = ip.read_text(encoding="utf-8")
        if sym: t = t.replace("money=v=>'A$'+(Math.round(v*100)/100).toFixed(2)", "money=v=>'%s'+Math.round(v*%d)" % (sym, fac))
        else: t = t.replace("money=v=>'A$'+(Math.round(v*100)/100).toFixed(2)", "money=v=>'¥'+(Math.round(v*10)*10).toLocaleString()")
        t = re.sub(r"A\$(\d+(?:\.\d+)?)", yen, t).replace("(AUD)", "(%s, sample)" % cur).replace("Prices in AUD", "Prices in %s (sample)" % cur).replace('<html lang="en">','<html lang="%s">' % lang)
        t = re.sub(r"Specialty coffee, matcha and our signature cold foam, served with a smile in [^<]*", ja_text.DESC_STORY, t)
        for a, b in ja_text.PAGE:
            t = t.replace(a, b)
        for a, b in sorted(ja_text.WORDS.items(), key=lambda x: -len(x[0])):
            t = t.replace("'" + a + "'", "'" + b + "'").replace('"' + a + '"', '"' + b + '"').replace(">" + a + "<", ">" + b + "<")
        for a, b in ja_text.CATS.items():
            t = t.replace("'" + a + "'", "'" + b + "'")
        ip.write_text(t, encoding="utf-8")
        m = ja_text.menu_js(m)
    md.write_text(m, encoding="utf-8")
    print("built", dst)


import os
for lead in LEADS:
    if os.environ.get('ONLY')=='au2' and not lead.get('au2'): continue
    if os.environ.get('ONLY')=='zh' and not lead.get('zh'): continue
    build(lead)
