"""VARN site builder: writes index.html and urun/<slug>.html from the data below.
Edit PRODUCTS / PRICES / CONTACT / OFFER / DELIVERY and run:  python3 build.py
"""
import hashlib, html, json, os

_HERE = os.path.dirname(os.path.abspath(__file__))
def ver(name):
    """Short content hash so browsers fetch the new file after every change."""
    return hashlib.md5(open(os.path.join(_HERE, name), "rb").read()).hexdigest()[:8]

CONTACT = {
    "instagram": "thisisvarn",
    # WhatsApp numarasını ülke koduyla, boşluksuz yaz (ör. 905xxxxxxxxx). Boş kalırsa WhatsApp butonları gizlenir.
    "whatsapp": "",
    "email": "",
}
DOMAIN = "thisisvarn.com"
DELIVERY = "3-5 iş günü"
OFFER = "2. üründe %10 indirim"
DELIVERY_UP = "3-5 İŞ GÜNÜ"  # büyük harfli yazım (Türkçe İ için elle)
OFFER_UP = "2. ÜRÜNDE %10 İNDİRİM"

PRICES = [  # ölçü, fiyat (TL)
    ("30x40 cm", 900),
    ("40x50 cm", 1200),
    ("50x70 cm", 1500),
]
DEFAULT_SIZE = 1  # ürün sayfasında seçili gelen ölçü (0 = ilk)

PRODUCTS = [
    dict(slug="the-other-side", no="01", name="The Other Side", line="Every building has a side no one sees.",
         desc="Mavi bir gökyüzü, turuncu bir güneş ve beton bir cephe. Penceresinden dışarı sarkan beyaz bir perde, kimsenin bakmadığı tarafta da bir hayat olduğunu hatırlatıyor."),
    dict(slug="no-vacancy", no="02", name="No Vacancy", line="A room that never stays empty.",
         desc="Gece mavisi bir gökyüzünün altında eski bir motel tabelası. Neon “No Vacancy” yazısı ve tek yanan bir pencere: bu odada her zaman biri var."),
    dict(slug="floating-room", no="03", name="Floating Room", line="A room that couldn’t stay on the ground.",
         desc="Bulutların üstünde asılı duran beton bir oda. İçeride sıcak bir lamba, rüzgârda uçuşan bir perde ve aşağı sarkan sarmaşıklar."),
    dict(slug="fruit-market", no="04", name="Fruit Market", line="Fruits of a different nature.",
         desc="Taş basamaklar üzerinde, gerçeğe benzemeyen meyveler. Yaprak gölgeleri, kobalt mavisi bir daire ve file bir ağ: güneşli bir pazar sabahının tuhaf bir versiyonu."),
    dict(slug="lost-frequency", no="05", name="Lost Frequency", line="A message sent long ago. Still somewhere in between.",
         desc="Eski bir radyonun etrafında dönen turuncu ve mavi frekans dalgaları. Uzun zaman önce gönderilmiş, hâlâ yolda olan bir mesaj."),
    dict(slug="the-last-summer", no="06", name="The Last Summer", line="What remains after the summer leaves.",
         desc="Boşaltılmış bir havuz, sarı çizgili bir şemsiye ve kiremit rengi bir duvardaki kemerden görünen deniz. Yaz bittikten sonra geriye kalan sessizlik."),
]

# --- COLLECTION 003: giyim ---
CATEGORIES = [  # slug = sayfa adı (giyim/<slug>.html)
    dict(slug="tisort", name="T-Shirt", acc="tişörtü", badge="OVERSIZED · BOXY FIT", fit="Oversized, boxy kesim: düşük omuz, geniş ve kısa kollar, düz etek. Bol ve rahat durur.", line="Büyük arka baskılar, küçük ön detaylar.",
         desc="Oversized, boxy kesim tişörtler. Önde sade bir VARN logosu, arkada koleksiyonun sanat eseri."),
    dict(slug="hoodie", name="Hoodie", acc="hoodie'yi", badge="OVERSIZED FIT", fit="Oversized kesim: düşük omuz, geniş gövde, kanguru cep ve kapüşon. Bol ve rahat durur.", line="Özgün illüstrasyon ve tipografi.",
         desc="Tok kumaş, rahat kesim ve kendi hikâyesini taşıyan büyük arka baskılar."),
    dict(slug="sweatshirt", name="Sweatshirt", acc="sweatshirt'ü", badge="OVERSIZED FIT", fit="Oversized kesim: düşük omuz, geniş gövde, ribanalı bilek ve etek. Bol ve rahat durur.", line="Sade önler, güçlü arkalar.",
         desc="Önde küçük bir logo, arkada koleksiyonun büyük grafik baskısı."),
    dict(slug="gomlek", name="Gömlek", acc="gömleği", badge="OVERSIZED FIT", fit="Oversized kesim: düşük omuz, geniş gövde, düğmeli ön ve klasik yaka. Ceket gibi üstte de giyilir.", line="Nakışla anlatılan hikâyeler.",
         desc="Rahat kesim gömlekler; önde küçük bir işaret, arkada nakışla işlenmiş büyük bir çizim."),
]
APPAREL = [  # cat = kategori slug'ı. slug varsa tam ürün sayfası açılır (giyim/<slug>.html).
    dict(cat="tisort", slug="always-hungry-club", name="Always Hungry Club", line="always hungry club.",
         print="Arkada büyük kolaj baskı, önde sol göğüste VARN logosu.",
         desc="Arkada büyük bir fotoğraf kolajı: buruşuk naylon, bal, kaşık, bir paket ve barkod etiketi, ortasında “always hungry club.” yazısı. Önde sol göğüste sade VARN logosu.",
         price=1100,  # TL
         sizes=["S", "M", "L", "XL"],
         card="ahc-model-1", hover="ahc-model-3",
         colors=[("Washed Black", "#2B2927", "ahc-siyah"), ("Vintage White", "#E6E1D6", "ahc-beyaz")],
         photos=[("ahc-model-1", "Always Hungry Club tişörtü giyen model, arkadan"),
                 ("ahc-model-2", "Always Hungry Club arka baskısının yakın çekimi"),
                 ("ahc-model-3", "Always Hungry Club tişörtünün önü, sol göğüste VARN logosu"),
                 ("ahc-siyah", "Washed Black Always Hungry Club tişört, ön ve arka"),
                 ("ahc-beyaz", "Vintage White Always Hungry Club tişört, ön ve arka")]),
    dict(cat="hoodie", slug="money-rules-everything", name="Money Rules Everything", line="Everything has a price.",
         desc="Arkada büyük bir baskı: bir banknottan alınmış gözler, kalın harflerle “Money Everything” ve araya kırmızı el yazısıyla “Rules”. Önde sol göğüste küçük VA logosu.",
         print="Arkada büyük baskı, önde sol göğüste VA logosu.",
         price=1900, sizes=["S", "M", "L", "XL"],
         card="mre-model-1", hover="mre-model-3",
         colors=[("Vintage White", "#E6E1D6", "mre-beyaz"), ("Washed Black", "#2B2927", "mre-siyah")],
         photos=[("mre-model-1", "Money Rules Everything hoodie giyen model, arkadan"),
                 ("mre-model-2", "Siyah Money Rules Everything hoodie, ön yakın çekim"),
                 ("mre-model-3", "Beyaz Money Rules Everything hoodie, önde VA logosu"),
                 ("mre-beyaz", "Vintage White Money Rules Everything hoodie, ön ve arka"),
                 ("mre-siyah", "Washed Black Money Rules Everything hoodie, ön ve arka")]),
    dict(cat="sweatshirt", slug="recover", name="Recover", line="Recovery isn’t a pause. It’s part of the process.",
         desc="Arkada büyük baskı: fırça darbesiyle yazılmış “RECOVER”, “VARN Archive Unit 002” etiketi, hedef ve dünya ikonları, barkod ve kısa bir manifesto. Önde göğsün ortasında küçük VA logosu.",
         print="Arkada büyük grafik baskı, önde göğüs ortasında VA logosu.",
         price=1800, sizes=["S", "M", "L", "XL"],
         card="rcv-model-1", hover="rcv-model-2",
         colors=[("Vintage White", "#E6E1D6", "rcv-beyaz"), ("Washed Black", "#2B2927", "rcv-siyah")],
         photos=[("rcv-model-1", "Recover sweatshirt giyen model, arkadan"),
                 ("rcv-model-2", "Siyah Recover sweatshirt giyen model, önden"),
                 ("rcv-beyaz", "Vintage White Recover sweatshirt, ön ve arka"),
                 ("rcv-siyah", "Washed Black Recover sweatshirt, ön ve arka")]),
    dict(cat="gomlek", slug="nine-wine-wine", name="Nine Wine Wine", line="Someone please call nine WINE WINE.",
         desc="Arkada nakışla işlenmiş bir çizim: şarap kadehini tutan bir el ve el yazısıyla “someone please call nine WINE WINE”. Önde sol göğüste VA nakışı.",
         print="Arkada büyük nakış, önde sol göğüste VA nakışı.",
         price=2500, sizes=["S", "M", "L", "XL"],
         card="nww-model-1", hover="nww-model-2",
         colors=[("Washed Black", "#2B2927", "nww-siyah")],
         photos=[("nww-model-1", "Nine Wine Wine gömleği giyen model, sokakta arkadan"),
                 ("nww-model-2", "Nine Wine Wine gömleğin önü, sol göğüste VA nakışı"),
                 ("nww-model-3", "Nine Wine Wine gömleği giyen model, barda arkadan"),
                 ("nww-siyah", "Washed Black Nine Wine Wine gömlek, ön ve arka")]),
    dict(cat="tisort", slug="stonehead", name="Stonehead", line="Cracked, not broken.",
         desc="Arkada büyük bir kolaj: yuvarlak güneş gözlüklü, çatlamış taş bir heykel; arkasında deniz, gökyüzü ve kıvılcım katmanları. Önde sol göğüste küçük VA logosu.",
         print="Arkada büyük kolaj baskı, önde sol göğüste VA logosu.",
         price=1100, sizes=["S", "M", "L", "XL"],
         card="sth-model-1", hover="sth-model-3",
         colors=[("Vintage White", "#E6E1D6", "sth-beyaz"), ("Washed Black", "#2B2927", "sth-siyah")],
         photos=[("sth-model-1", "Stonehead tişörtü giyen model, arkadan"),
                 ("sth-model-2", "Stonehead arka baskısının yakın çekimi"),
                 ("sth-model-3", "Stonehead tişörtünün önü, sol göğüste VA logosu"),
                 ("sth-beyaz", "Vintage White Stonehead tişört, ön ve arka"),
                 ("sth-siyah", "Washed Black Stonehead tişört, ön ve arka")]),
]

HERO = [  # görsel, odak noktası, başlık, alt yazı, bağlantı, buton yazısı
    ("img/giyim/grup-1.jpg", "50% 42%", "COLLECTION 003", "Art you can wear.", "giyim/index.html", "KOLEKSİYONU KEŞFET"),
    ("img/giyim/ahc-model-1.jpg", "50% 40%", "T-SHIRT", "Always Hungry Club", "giyim/tisort.html", "T-SHIRT'LERİ KEŞFET"),
    ("img/giyim/mre-model-1.jpg", "50% 48%", "HOODIE", "Money Rules Everything", "giyim/hoodie.html", "HOODIE'LERİ KEŞFET"),
    ("img/giyim/rcv-model-1.jpg", "50% 50%", "SWEATSHIRT", "Recover", "giyim/sweatshirt.html", "SWEATSHIRT'LERİ KEŞFET"),
    ("img/giyim/nww-model-1.jpg", "50% 52%", "GÖMLEK", "Someone please call nine WINE WINE", "giyim/gomlek.html", "GÖMLEKLERİ KEŞFET"),
    ("img/floating-room-duvar.jpg", "50% 55%", "POSTER", "Collection 002", "poster/index.html", "TABLOLARI KEŞFET"),
]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Instrument+Serif:ital@0;1&family=Space+Grotesk:wght@400;500&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">')

e = html.escape
tl = lambda n: f"₺{n:,}".replace(",", ".")
IG = CONTACT["instagram"]


def head(title, desc, root, og_img, body_class=""):
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://{DOMAIN}/img/{og_img}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0F0F0E">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{root}style.css?v={ver('style.css')}">
</head>
<body{f' class="{body_class}"' if body_class else ''}>
<div class="bar">TABLOLARDA {OFFER_UP}<b>·</b>LİMİTLİ ÜRÜNLER<b>·</b>{DELIVERY_UP}NDE KARGODA</div>
<header class="header"><div class="wrap">
<nav class="nav nav-left" aria-label="Kategoriler">
<a href="{root}giyim/tisort.html">T-SHIRT</a>
<a href="{root}giyim/hoodie.html">HOODIE</a>
<a href="{root}giyim/sweatshirt.html">SWEATSHIRT</a>
<a href="{root}giyim/gomlek.html">GÖMLEK</a>
<a href="{root}poster/index.html">TABLOLAR</a>
</nav>
<a class="logo" href="{root}index.html"><img src="{root}img/logo.png" alt="VARN" width="560" height="90"></a>
<nav class="nav nav-right" aria-label="Bilgi">
<a class="m-only" href="{root}giyim/index.html">GİYİM</a>
<a class="m-only" href="{root}poster/index.html">TABLO</a>
<a href="{root}index.html#siparis">SİPARİŞ</a>
<a class="d-only" href="https://instagram.com/{IG}" target="_blank" rel="noopener">INSTAGRAM</a>
</nav>
</div></header>
<main>
"""


def foot(root):
    mail = f'<li><a href="mailto:{e(CONTACT["email"])}">{e(CONTACT["email"])}</a></li>' if CONTACT["email"] else ""
    wear = "\n".join(f'<li><a href="{root}giyim/{c["slug"]}.html" lang="en">{e(c["name"])}</a></li>' for c in CATEGORIES)
    links = "\n".join(f'<li><a href="{root}urun/{p["slug"]}.html" lang="en">{e(p["name"])}</a></li>' for p in PRODUCTS)
    return f"""</main>
<footer class="footer" id="iletisim"><div class="wrap">
<div><a class="logo logo-full" href="{root}index.html"><img src="{root}img/logo-full.png" alt="VARN — Est. 2026" width="800" height="186"></a><p class="tag" lang="en">Independent brand creating art, design &amp; lifestyle pieces.</p></div>
<div><h4>TABLOLAR · COLLECTION 002</h4><ul>
{links}
</ul></div>
<div><h4>GİYİM · COLLECTION 003</h4><ul>
{wear}
</ul></div>
<div><h4>BİLGİ</h4><ul>
<li><a href="{root}index.html#siparis">Nasıl sipariş verilir</a></li>
<li><a href="{root}index.html#siparis">Tablolar: {DELIVERY}nde kargo</a></li>
<li><a href="{root}index.html#teklif">Tablolarda {OFFER}</a></li>
</ul></div>
<div><h4>İLETİŞİM</h4><ul>
<li><a href="https://instagram.com/{IG}" target="_blank" rel="noopener">Instagram @{IG}</a></li>
{mail}
</ul></div>
</div>
<div class="footer-bottom"><div class="wrap"><span>© VARN · EST. 2026</span><span>36.1699° N · 44.0090° E</span></div></div>
</footer>
<script>window.VARN={json.dumps({"whatsapp": CONTACT["whatsapp"], "instagram": IG})};</script>
<script src="{root}script.js?v={ver('script.js')}"></script>
</body>
</html>
"""


def card(p, root):
    return f"""<a class="card" href="{root}urun/{p['slug']}.html">
<div class="card-img"><img src="{root}img/{p['slug']}-sm.jpg" alt="{e(p['name'])} posteri" loading="lazy" width="400" height="600"><img class="wall" src="{root}img/{p['slug']}-duvar.jpg" alt="" loading="lazy"></div>
<div class="card-meta">
<span class="card-no">{p['no']} / 06</span>
<span class="card-title" lang="en">{e(p['name'])}</span><span class="card-price">{tl(PRICES[0][1])}'den</span>
<span class="card-line" lang="en">{e(p['line'])}</span>
</div>
</a>"""


def cat_tile(k, c, root):
    items = [a for a in APPAREL if a["cat"] == c["slug"]]
    if items:
        pic = f'<img src="{root}img/giyim/{items[0]["card"]}.jpg" alt="VARN {e(c["name"])}" loading="lazy" width="900" height="1125">'
    else:
        pic = f'<div class="tile-empty" aria-hidden="true"><span lang="en">{e(c["name"].upper())}</span><small>YAKINDA</small></div>'
    count = f"{len(items)} PARÇA" if items else "YAKINDA"
    return f"""<a class="card tile" href="{root}giyim/{c['slug']}.html">
<div class="card-img">{pic}</div>
<div class="card-meta">
<span class="card-no">{k + 1:02d} / {len(CATEGORIES):02d} · {count}</span>
<span class="card-title" lang="en">{e(c['name'])}</span><span class="card-price">KEŞFET →</span>
<span class="card-line">{e(c['line'])}</span>
</div>
</a>"""


def wear_card(a, root):
    pics = f"""<img src="{root}img/giyim/{a['card']}.jpg" alt="{e(a['name'])}" loading="lazy" width="900" height="1125"><img class="wall" src="{root}img/giyim/{a['hover']}.jpg" alt="" loading="lazy">"""
    if a.get("slug"):
        colors = f'{len(a["colors"])} RENK' if len(a["colors"]) > 1 else a["colors"][0][0].upper()
        price = tl(a["price"]) if a.get("price") else "FİYAT İÇİN DM"
        return f"""<a class="card wear" href="{root}giyim/{a['slug']}.html">
<div class="card-img">{pics}<span class="badge">YENİ</span></div>
<div class="card-meta">
<span class="card-no" lang="en">COLLECTION 003 · {colors}</span>
<span class="card-title" lang="en">{e(a['name'])}</span><span class="card-price">{price}</span>
<span class="card-line" lang="en">{e(a['line'])}</span>
</div>
</a>"""
    return f"""<article class="card wear">
<div class="card-img">{pics}<span class="badge">YAKINDA</span></div>
<div class="card-meta">
<span class="card-no" lang="en">COLLECTION 003 · {e(a['color'].upper())}</span>
<span class="card-title" lang="en">{e(a['name'])}</span><span class="card-price">YAKINDA</span>
<span class="card-line">Oversized boxy kesim. Ön yüzü görmek için üzerine gel.</span>
</div>
</article>"""


def wear_product(a):
    root = "../"
    cat = next(c for c in CATEGORIES if c["slug"] == a["cat"])
    p0 = a["photos"][0]
    thumbs = "\n".join(
        f'<button type="button" aria-pressed="{"true" if k == 0 else "false"}" aria-label="Görsel {k + 1}" data-src="../img/giyim/{f}.jpg" data-alt="{e(alt)}"><img src="../img/giyim/{f}-sm.jpg" alt=""></button>'
        for k, (f, alt) in enumerate(a["photos"]))
    colors = "\n".join(
        f'<label><input type="radio" name="color" value="{e(n)}" data-img="../img/giyim/{img}.jpg" data-alt="{e(n)} {e(a["name"])}, ön ve arka"{" checked" if k == 0 else ""}><span class="sw" style="background:{hx}"></span><span class="s" lang="en">{e(n)}</span></label>'
        for k, (n, hx, img) in enumerate(a["colors"]))
    sizes = "\n".join(
        f'<label><input type="radio" name="size" value="{z}"{" checked" if z == "M" else ""}><span class="s">{z}</span></label>'
        for z in a["sizes"])
    price = tl(a["price"]) if a.get("price") else "Fiyat için DM"
    others = [x for x in APPAREL if x is not a and x["cat"] == a["cat"]]
    rel = "\n".join(wear_card(x, root) for x in others)
    rel_block = f"""<section class="section alt"><div class="wrap">
<div class="section-head"><div><span class="eyebrow">— COLLECTION 003</span><h2 class="display">Koleksiyondan <span class="serif">diğer parçalar</span></h2></div></div>
<div class="grid">
{rel}
</div>
</div></section>""" if others else ""
    return head(f"{a['name']} — VARN Collection 003", f"{a['name']} oversized {cat['name'].lower()}. VARN Collection 003: Art you can wear.", root, f"giyim/{p0[0]}.jpg") + f"""
<div class="wrap crumbs"><a href="../index.html">ANA SAYFA</a> &nbsp;/&nbsp; <a href="index.html">GİYİM</a> &nbsp;/&nbsp; <a href="{cat['slug']}.html" lang="en">{e(cat['name'].upper())}</a></div>
<section class="wrap product" data-product="{e(a['name'])}" data-kind="{e(cat['acc'])}" data-price="{tl(a['price']) if a.get('price') else ''}">
<div class="gallery">
<div class="stage wear-stage"><img id="stage" src="../img/giyim/{p0[0]}.jpg" alt="{e(p0[1])}"><button type="button" class="zoom-btn" data-zoom aria-label="Görseli büyüt ve yakınlaştır"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4M11 8v6M8 11h6"></path></svg><span>YAKINLAŞTIR</span></button></div>
<div class="thumbs">
{thumbs}
</div>
</div>
<div class="info">
<div class="info-head">
<span class="eyebrow">COLLECTION 003 · <span lang="en">{e(cat['name'].upper())}</span></span>
<h1 class="display" lang="en">{e(a['name'])}</h1>
<span class="tagline" lang="en">{e(a['line'])}</span>
</div>
<div class="price"><span id="price">{price}</span><small>{cat["badge"]}</small></div>
<p class="desc">{e(a['desc'])}</p>
<fieldset class="sizes colors"><legend>RENK</legend><div class="size-list">
{colors}
</div></fieldset>
<fieldset class="sizes"><legend>BEDEN</legend><div class="size-list size-list-4">
{sizes}
</div></fieldset>
<div class="order">
<a class="btn btn-solid" data-order href="https://ig.me/m/{IG}" target="_blank" rel="noopener">INSTAGRAM'DAN SİPARİŞ VER</a>
<a class="btn" data-wa href="#" hidden>WHATSAPP'TAN SİPARİŞ VER</a>
<span class="copied" id="copied" aria-live="polite"></span>
<span class="note">Butona basınca seçtiğin renk ve beden sipariş mesajına yazılır ve panoya kopyalanır; Instagram DM açılınca yapıştırıp göndermen yeterli.</span>
</div>
<div class="specs">
<details open><summary>KESİM</summary><p>{e(cat['fit'])}</p></details>
<details><summary>BASKI</summary><p>{e(a["print"])}</p></details>
<details><summary>SİPARİŞ</summary><p>Collection 003 sınırlı adetlerle üretilir. Stok ve kargo bilgisi için sipariş mesajında sana dönüş yapıyoruz.</p></details>
</div>
</div>
</section>
{rel_block}
""" + foot(root)


def wear_tiles(root):
    return "\n".join(cat_tile(k, c, root) for k, c in enumerate(CATEGORIES))


def wear_index():
    root = "../"
    return head("Giyim — VARN Collection 003", "VARN Collection 003: Art you can wear. Oversized tişört, hoodie, sweatshirt ve gömlek.", root, "giyim/ahc-model-1.jpg") + f"""
<div class="wrap crumbs"><a href="../index.html">ANA SAYFA</a> &nbsp;/&nbsp; GİYİM</div>
<section class="wear-hero"><div class="wrap">
<span class="eyebrow">COLLECTION 003 — ART-DRIVEN STREETWEAR</span>
<h1 class="display" lang="en">Art you can wear.<span class="serif">Duvardaki hikâyeler artık üzerinde.</span></h1>
<p>Çağdaş sanatı ve grafik tasarımı giyime taşıyan ilk VARN koleksiyonu. Oversized, boxy kesimler; önde küçük ama karakterli detaylar, arkada büyük baskılar. Sınırlı adetlerle üretilir.</p>
</div></section>
<section class="section" style="padding-top:40px"><div class="wrap">
<div class="grid grid-4">
{wear_tiles(root)}
</div>
</div></section>
""" + foot(root)


def wear_category(c):
    root = "../"
    items = [a for a in APPAREL if a["cat"] == c["slug"]]
    others = [x for x in CATEGORIES if x["slug"] != c["slug"]]
    if items:
        body = '<div class="grid">\n' + "\n".join(wear_card(a, root) for a in items) + "\n</div>"
    else:
        body = f"""<div class="soon">
<div class="tile-empty" aria-hidden="true"><span lang="en">{e(c['name'].upper())}</span><small>YAKINDA</small></div>
<div class="soon-copy"><h2 class="display">Çok yakında<span class="serif">ilk parçalar hazırlanıyor</span></h2>
<p>{e(c['desc'])} Çıktığında ilk sen haberdar olmak istersen Instagram'dan takip et.</p>
<a class="btn btn-solid" href="https://instagram.com/{IG}" target="_blank" rel="noopener">INSTAGRAM'DA TAKİP ET</a></div>
</div>"""
    other_links = " ".join(f'<a class="btn" href="{x["slug"]}.html" lang="en">{e(x["name"].upper())}</a>' for x in others)
    return head(f"{c['name']} — VARN Collection 003", f"VARN Collection 003 {c['name']}: {c['line']}", root, "giyim/ahc-model-1.jpg") + f"""
<div class="wrap crumbs"><a href="../index.html">ANA SAYFA</a> &nbsp;/&nbsp; <a href="index.html">GİYİM</a> &nbsp;/&nbsp; <span lang="en">{e(c['name'].upper())}</span></div>
<section class="section" style="padding-top:48px"><div class="wrap">
<div class="section-head"><div><span class="eyebrow">— COLLECTION 003</span><h2 class="display" lang="en">{e(c['name'])} <span class="serif">{e(c['line'])}</span></h2></div><p>{e(c['desc'])}</p></div>
{body}
<div class="wear-more"><span class="eyebrow">DİĞER KATEGORİLER</span><div class="actions">{other_links}</div></div>
</div></section>
""" + foot(root)


def rail(root):
    cards = []
    for a in APPAREL:
        if not a.get("slug"):
            continue
        cat = next(c for c in CATEGORIES if c["slug"] == a["cat"])
        price = tl(a["price"]) if a.get("price") else "Fiyat için DM"
        sw = "".join(f'<i style="background:{hx}" title="{e(n)}"></i>' for n, hx, _ in a["colors"])
        cards.append(f"""<a class="r-card" href="{root}giyim/{a['slug']}.html">
<div class="r-img"><img src="{root}img/giyim/{a['card']}.jpg" alt="{e(a['name'])} {e(cat['name'].lower())}" loading="lazy"><img class="r-alt" src="{root}img/giyim/{a['hover']}.jpg" alt="" loading="lazy"></div>
<div class="r-meta"><span class="r-name"><span lang="en">{e(a['name'].upper())}</span> {e(cat['name'].upper())}</span><span class="r-plus" aria-hidden="true">+</span>
<span class="r-price">{price}</span><span class="r-sw" aria-label="{len(a['colors'])} renk">{sw}</span></div>
</a>""")
    for p in PRODUCTS:
        cards.append(f"""<a class="r-card" href="{root}urun/{p['slug']}.html">
<div class="r-img"><img src="{root}img/{p['slug']}-duvar.jpg" alt="{e(p['name'])} posteri bir mekânda" loading="lazy"><img class="r-alt" src="{root}img/{p['slug']}-sm.jpg" alt="" loading="lazy"></div>
<div class="r-meta"><span class="r-name"><span lang="en">{e(p['name'].upper())}</span> POSTER</span><span class="r-plus" aria-hidden="true">+</span>
<span class="r-price">{tl(PRICES[0][1])}'den</span><span class="r-sw"></span></div>
</a>""")
    return f"""<section class="rail-sec" aria-label="Ürünler"><div class="rail-wrap">
<div class="rail-head"><span class="eyebrow">YENİ GELENLER — COLLECTION 003 &amp; 002</span><div class="rail-arrows"><button type="button" class="rail-prev" aria-label="Önceki ürünler"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M15 5l-7 7 7 7"></path></svg></button><button type="button" class="rail-next" aria-label="Sonraki ürünler"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M9 5l7 7-7 7"></path></svg></button></div></div>
<div class="rail" tabindex="0">
{chr(10).join(cards)}
</div>
</div></section>"""


SPLIT_003 = ["img/giyim/grup-1.jpg", "img/giyim/ahc-model-1.jpg", "img/giyim/mre-model-1.jpg", "img/giyim/nww-model-1.jpg",
             "img/giyim/rcv-model-1.jpg", "img/giyim/sth-model-1.jpg"]


def split(root):
    def panel(cls, imgs, title, link, href, label):
        sl = "".join(f'<img class="sp-slide{" active" if k == 0 else ""}" src="{root}{src}" alt="" loading="lazy">' for k, src in enumerate(imgs))
        return f"""<a class="sp {cls}" href="{href}" aria-label="{e(label)}">
<div class="sp-slides">{sl}</div>
<div class="sp-copy"><span class="display">{e(title)}</span><span class="sp-link">{e(link)}</span></div>
</a>"""
    posters = [f"img/{p['slug']}-duvar.jpg" for p in PRODUCTS]
    return f"""<section class="split" aria-label="Koleksiyonlar">
{panel("sp-left", SPLIT_003, "Giyim", "COLLECTION 003 · KEŞFET", root + "giyim/index.html", "Collection 003 giyim koleksiyonunu keşfet")}
{panel("sp-right", posters, "Tablo", "COLLECTION 002 · KEŞFET", root + "poster/index.html", "Collection 002 poster koleksiyonunu keşfet")}
</section>"""


def poster_index():
    root = "../"
    cards = "\n".join(card(p, root) for p in PRODUCTS)
    return head("Collection 002 — VARN Poster", f"VARN Collection 002: altı poster, 30x40, 40x50 ve 50x70 cm, siyah ahşap çerçeveyle. {DELIVERY}nde kargoda.", root, "the-other-side.jpg") + f"""
<div class="wrap crumbs"><a href="../index.html">ANA SAYFA</a> &nbsp;/&nbsp; POSTER</div>
<section class="wear-hero"><div class="wrap">
<span class="eyebrow">COLLECTION 002 — 6 BASKI</span>
<h1 class="display" lang="en">Collection 002<span class="serif">Altı baskı, tek hikâye.</span></h1>
<p>Görülmeyen bina cepheleri, boş kalmayan motel odaları, yerde duramayan bir oda ve hâlâ bir yerlerde dolaşan kayıp bir frekans. Her poster 30x40, 40x50 ve 50x70 cm ölçülerde, siyah ahşap çerçevesiyle. Görselin üzerine gel, duvardaki halini gör.</p>
</div></section>
<section class="section" style="padding-top:40px"><div class="wrap">
<div class="grid">
{cards}
</div>
</div></section>
""" + foot(root)


def index():
    root = ""
    cards = "\n".join(card(p, root) for p in PRODUCTS)
    look = [("img/floating-room-duvar.jpg", "urun/floating-room.html", "FLOATING ROOM — TABLO", "", "Floating Room tablosu kutudan çıkarken"),
            ("img/giyim/nww-model-3.jpg", "giyim/nine-wine-wine.html", "NINE WINE WINE — GÖMLEK", "", "Nine Wine Wine gömlek giyen model, barda"),
            ("img/lost-frequency-duvar.jpg", "urun/lost-frequency.html", "LOST FREQUENCY — TABLO", "", "Lost Frequency tablosu duvarda"),
            ("img/giyim/sth-model-1.jpg", "giyim/stonehead.html", "STONEHEAD — T-SHIRT", "", "Stonehead tişört giyen model"),
            ("img/giyim/mre-model-3.jpg", "giyim/money-rules-everything.html", "MONEY RULES EVERYTHING — HOODIE", "", "Money Rules Everything hoodie giyen model"),
            ("img/the-last-summer-duvar.jpg", "urun/the-last-summer.html", "THE LAST SUMMER — TABLO", "", "The Last Summer tablosu merdivende taşınırken")]
    lookbook = "\n".join(
        f'<a class="{c}" href="{href}"><figure style="margin:0;height:100%"><img src="{img}" alt="{e(alt)}" loading="lazy"><figcaption lang="en">{e(cap)}</figcaption></figure></a>'
        for img, href, cap, c, alt in look)
    focus = {"the-other-side": "62% 35%", "no-vacancy": "50% 55%", "floating-room": "50% 55%",
             "fruit-market": "50% 45%", "lost-frequency": "50% 35%", "the-last-summer": "50% 55%"}
    hero_slides = '<div class="hero-slides">' + "".join(
        f'<img class="hero-slide{' active' if k == 0 else ''}" src="img/{p['slug']}-duvar.jpg" alt="{e(p['name'])} posteri bir mekânda" '
        f'style="object-position:{focus.get(p['slug'], '50% 50%')}" data-name="{e(p['name'].upper())}" data-no="{p['no']}" data-href="urun/{p['slug']}.html"'
        f'{' fetchpriority="high"' if k == 0 else ' decoding="async"'}>'
        for k, p in enumerate(PRODUCTS)) + '</div>'
    hero_dots = "".join(
        f'<button type="button" class="hero-dot{' active' if k == 0 else ''}" aria-label="{e(p['name'])} görseline geç"><i></i></button>'
        for k, p in enumerate(PRODUCTS))
    hs_slides = "\n".join(
        f'''<div class="hs-slide{' active' if k == 0 else ''}" aria-roledescription="slide" aria-label="{k + 1} / {len(HERO)}"{'' if k == 0 else ' aria-hidden="true"'}>
<img src="{img}" alt="" style="object-position:{pos}"{' fetchpriority="high"' if k == 0 else ' loading="lazy"'}>
<div class="hs-copy"><h2 class="display">{e(t)}</h2><span class="serif" lang="en">{e(sub)}</span><a class="hs-link" href="{href}"{'' if k == 0 else ' tabindex="-1"'}>{e(btn)}</a></div>
</div>''' for k, (img, pos, t, sub, href, btn) in enumerate(HERO))
    hs_dots = "".join(
        f'<button type="button" class="hero-dot{" active" if k == 0 else ""}" aria-label="{e(t.title())} görseline geç"><i></i></button>'
        for k, (_, _, t, _, _, _) in enumerate(HERO))
    return head("VARN® — Giyim & Tablo", "Art-driven streetwear ve duvar tabloları. T-shirt, hoodie, sweatshirt, gömlek ve tablo; limitli ürünler, Instagram DM ile sipariş.", root, "og.jpg", "home") + f"""
<section class="hs" aria-roledescription="carousel" aria-label="Öne çıkanlar">
<h1 class="sr-only" lang="en">VARN — Independent brand creating art, design &amp; lifestyle pieces.</h1>
{hs_slides}
<div class="hs-foot"><span class="hs-count" id="hs-count" aria-live="polite">01 / {len(HERO):02d}</span><div class="hero-dots hs-dots">{hs_dots}</div><span class="hs-est">VARN — EST. 2026</span></div>
</section>
{rail(root)}
<section class="statement"><div class="wrap">
<img class="statement-logo" src="img/logo-full.png" alt="VARN — Est. 2026" width="800" height="186" loading="lazy">
<p>Sanat duvarda kalmaz. <em>VARN</em>, onu giydiğin, yaşadığın ve paylaştığın her yere taşır.</p>
</div></section>
{split(root)}







<section class="offer" id="teklif"><div class="wrap">
<div class="offer-big"><strong>%10</strong><span>ikinci tablonda indirim</span></div>
<p>İki ya da daha fazla tablo alırken ikinci üründe %10 indirim uygulanır. Sipariş verirken mesajında belirtmen yeterli.</p>
</div></section>

<section class="section alt" id="duvarda"><div class="wrap">
<div class="section-head"><div><span class="eyebrow">— LOOKBOOK</span><h2 class="display">Lookbook <span class="serif">sokakta ve evde</span></h2></div><p>Bir koltukta, bir barda, kutudan çıktığı an, merdivende. VARN üzerinde de, duvarında da kendi hikâyesini anlatır.</p></div>
<div class="lookbook">
{lookbook}
</div>
</div></section>

<section class="section"><div class="wrap">
<div class="three">
<div><span class="num">01 — TABLO</span><h3>Baskı ve çerçeve</h3><p>Pigment mürekkep, mat fine art kağıt ve siyah ahşap çerçeve. Asmaya hazır gelir, {DELIVERY}nde kargoda.</p></div>
<div><span class="num">02 — GİYİM</span><h3>Oversized, karakterli</h3><p>Rahat kesimler, büyük arka baskılar ve nakışlar; önde küçük bir işaret. Collection 003 sınırlı adetlerle üretilir.</p></div>
<div><span class="num">03 — SİPARİŞ</span><h3>Bir mesaj yeter</h3><p>Sepet yok, beklemek yok. Ürün sayfasındaki butona bas, mesajın hazırlansın; ödeme ve kargoyu birlikte netleştirelim.</p></div>
</div>
</div></section>

<section class="section alt" id="siparis"><div class="wrap">
<div class="section-head"><div><span class="eyebrow">— NASIL SİPARİŞ VERİLİR</span><h2 class="display">Üç adım <span class="serif">kapına kadar</span></h2></div></div>
<div class="steps">
<div><b>01</b><h3>ÜRÜNÜNÜ SEÇ</h3><p>Tabloda ölçünü, giyimde renk ve bedenini belirle. İkinci tablonda %10 indirim var.</p></div>
<div><b>02</b><h3>BİZE YAZ</h3><p>Ürün sayfasındaki butona bas, sipariş mesajın kopyalansın ve Instagram DM açılsın. Ödeme ve adres bilgilerini birlikte netleştiriyoruz.</p></div>
<div><b>03</b><h3>KAPINDA</h3><p>Siparişin özenle paketlenir ve kargoya verilir. Tablolar {DELIVERY}nde kargoda.</p></div>
</div>
</div></section>

<section class="cta"><div class="wrap">
<h2 class="display">Bir hikâye seç.<span class="serif">giy, as, yaşa — ilk adım bir mesaj uzaklıkta</span></h2>
<div class="actions" style="justify-content:center;margin-top:44px"><a class="btn btn-solid" href="giyim/index.html" style="margin-top:0">GİYİMİ KEŞFET</a><a class="btn" href="poster/index.html" style="margin-top:0">TABLOLARA GÖZ AT</a></div>
</div></section>
""" + foot(root)


def product(i, p):
    root = "../"
    d = DEFAULT_SIZE
    sizes = "\n".join(
        f'<label><input type="radio" name="size" value="{s}" data-price="{tl(v)}"{" checked" if k == d else ""}><span class="s">{s}</span><span class="p">{tl(v)}</span></label>'
        for k, (s, v) in enumerate(PRICES))
    prev_p, next_p = PRODUCTS[i - 1], PRODUCTS[(i + 1) % len(PRODUCTS)]
    rel = "\n".join(card(PRODUCTS[(i + k) % len(PRODUCTS)], root) for k in (1, 2, 3))
    return head(f"{p['name']} — VARN Collection 002", f"{p['name']}: {p['line']} VARN Collection 002, {p['no']}/06. {tl(PRICES[0][1])}'den başlayan fiyatlarla.", root, f"{p['slug']}.jpg") + f"""
<div class="wrap crumbs"><a href="../index.html">ANA SAYFA</a> &nbsp;/&nbsp; <a href="../poster/index.html">COLLECTION 002</a> &nbsp;/&nbsp; {p['no']}</div>
<section class="wrap product" data-product="{e(p['name'])}">
<div class="gallery">
<div class="stage"><img id="stage" src="../img/{p['slug']}.jpg" alt="{e(p['name'])} posteri" width="1024" height="1536"><button type="button" class="zoom-btn" data-zoom aria-label="Görseli büyüt ve yakınlaştır"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4M11 8v6M8 11h6"></path></svg><span>YAKINLAŞTIR</span></button></div>
<div class="thumbs">
<button type="button" aria-pressed="true" aria-label="Posteri göster" data-src="../img/{p['slug']}.jpg" data-alt="{e(p['name'])} posteri"><img src="../img/{p['slug']}-sm.jpg" alt=""></button>
<button type="button" aria-pressed="false" aria-label="Duvardaki halini göster" data-src="../img/{p['slug']}-duvar.jpg" data-alt="{e(p['name'])} posteri bir mekânda"><img src="../img/{p['slug']}-duvar.jpg" alt=""></button>
</div>
</div>
<div class="info">
<div class="info-head">
<span class="eyebrow">COLLECTION 002 · {p['no']} / 06</span>
<h1 class="display" lang="en">{e(p['name'])}</h1>
<span class="tagline" lang="en">{e(p['line'])}</span>
</div>
<div class="price"><span id="price">{tl(PRICES[d][1])}</span><small>SİYAH AHŞAP ÇERÇEVE DAHİL</small></div>
<p class="desc">{e(p['desc'])}</p>
<fieldset class="sizes"><legend>ÖLÇÜ</legend><div class="size-list">
{sizes}
</div></fieldset>
<div class="order">
<a class="btn btn-solid" data-order href="https://ig.me/m/{IG}" target="_blank" rel="noopener">INSTAGRAM'DAN SİPARİŞ VER</a>
<a class="btn" data-wa href="#" hidden>WHATSAPP'TAN SİPARİŞ VER</a>
<span class="copied" id="copied" aria-live="polite"></span>
<span class="note">Butona basınca sipariş mesajın panoya kopyalanır ve Instagram DM açılır; yapıştırıp göndermen yeterli.</span>
</div>
<div class="perk"><b>%10</b><span>İkinci posterinde %10 indirim. Birden fazla poster alacaksan mesajında belirt.</span></div>
<div class="specs">
<details open><summary>BASKI VE ÇERÇEVE</summary><p>Pigment mürekkep ile mat fine art kağıda basılır. Siyah ahşap çerçeve, önü korumalı ve asmaya hazır gelir.</p></details>
<details><summary>TESLİMAT</summary><p>Her poster {DELIVERY}nde kargoya verilir. Kargo takip bilgisi sana mesajla iletilir.</p></details>
<details><summary>PAKETLEME</summary><p>Köşe korumalı sağlam kutuda, özenle paketlenerek gönderilir.</p></details>
</div>
</div>
</section>
<div class="wrap pager" lang="en"><a href="{prev_p['slug']}.html">← {e(prev_p['name'].upper())}</a><a href="{next_p['slug']}.html">{e(next_p['name'].upper())} →</a></div>
<section class="section alt"><div class="wrap">
<div class="section-head"><div><span class="eyebrow">— COLLECTION 002</span><h2 class="display">Birlikte <span class="serif">iyi durur</span></h2></div><p>İkinci posterinde %10 indirim.</p></div>
<div class="grid">
{rel}
</div>
</div></section>
""" + foot(root)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(here, "urun"), exist_ok=True)
    open(os.path.join(here, "index.html"), "w").write(index())
    for i, p in enumerate(PRODUCTS):
        open(os.path.join(here, "urun", p["slug"] + ".html"), "w").write(product(i, p))
    os.makedirs(os.path.join(here, "poster"), exist_ok=True)
    open(os.path.join(here, "poster", "index.html"), "w").write(poster_index())
    os.makedirs(os.path.join(here, "giyim"), exist_ok=True)
    open(os.path.join(here, "giyim", "index.html"), "w").write(wear_index())
    for c in CATEGORIES:
        open(os.path.join(here, "giyim", c["slug"] + ".html"), "w").write(wear_category(c))
    for a in APPAREL:
        if a.get("slug"):
            open(os.path.join(here, "giyim", a["slug"] + ".html"), "w").write(wear_product(a))
    print("ok:", 2 + len(PRODUCTS) + len(CATEGORIES), "pages")
