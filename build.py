"""VARN site builder: writes index.html and urun/<slug>.html from the product list below.
Edit PRODUCTS / PRICES / CONTACT and run:  python3 build.py
"""
import html, os

CONTACT = {
    "instagram": "thisisvarn",
    # WhatsApp numarasını ülke koduyla, boşluksuz yaz (ör. 905xxxxxxxxx). Boş kalırsa WhatsApp butonları gizlenir.
    "whatsapp": "",
    "email": "",
}
DOMAIN = "thisisvarn.com"

PRICES = [  # ölçü, çerçevesiz, siyah ahşap çerçeveli
    ("30x45 cm", 650, 1250),
    ("40x60 cm", 950, 2250),
    ("60x90 cm", 1600, 3900),
]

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

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Space+Grotesk:wght@400;500&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">')

e = html.escape
tl = lambda n: f"₺{n:,}".replace(",", ".")


def head(title, desc, root, og_img):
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
<meta name="theme-color" content="#121211">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<div class="bar">SİPARİŞE ÖZEL BASILIR · 5-7 İŞ GÜNÜNDE KARGODA</div>
<header class="header"><div class="wrap">
<a class="logo" href="{root}index.html" aria-label="VARN ana sayfa">VΛRN</a>
<nav class="nav" aria-label="Ana menü">
<a href="{root}index.html#koleksiyon">COLLECTION 002</a>
<a href="{root}index.html#duvarda">DUVARDA</a>
<a href="{root}index.html#siparis">NASIL SİPARİŞ VERİLİR</a>
<a href="{root}index.html#iletisim">İLETİŞİM</a>
</nav>
</div></header>
<main>
"""


def foot(root):
    ig = CONTACT["instagram"]
    mail = f'<a href="mailto:{e(CONTACT["email"])}">{e(CONTACT["email"].upper())}</a>' if CONTACT["email"] else ""
    return f"""</main>
<footer class="footer" id="iletisim"><div class="wrap">
<span class="logo">VΛRN</span>
<span>EST. 2026</span>
<a href="https://instagram.com/{ig}" target="_blank" rel="noopener">INSTAGRAM @{ig.upper()}</a>
{mail}
<span>36.1699° N · 44.0090° E</span>
</div></footer>
<script>window.VARN={{whatsapp:"{CONTACT['whatsapp']}",instagram:"{ig}"}};</script>
<script src="{root}script.js"></script>
</body>
</html>
"""


def card(p, root):
    return f"""<a class="card" href="{root}urun/{p['slug']}.html">
<div class="card-img"><img src="{root}img/{p['slug']}-sm.jpg" alt="{e(p['name'])} posteri" loading="lazy" width="400" height="600"><img class="wall" src="{root}img/{p['slug']}-duvar.jpg" alt="" loading="lazy"></div>
<div class="card-row"><span>{p['no']} / 06</span><span>{tl(PRICES[0][1])}'DEN</span></div>
<span class="card-title" lang="en">{e(p['name'])}</span>
<span class="card-line" lang="en">{e(p['line'])}</span>
</a>"""


def order_block(name):
    msg = f"Merhaba, {name} posterini sipariş etmek istiyorum."
    return f"""<div class="order">
<a class="btn btn-orange" data-ig href="https://ig.me/m/{CONTACT['instagram']}" target="_blank" rel="noopener">INSTAGRAM DM İLE SİPARİŞ VER</a>
<a class="btn btn-ghost" data-wa data-msg="{e(msg)}" href="#" hidden>WHATSAPP İLE SİPARİŞ VER</a>
<span class="note">Mesajına poster adını, ölçüyü ve çerçeve tercihini yazman yeterli. Ödeme ve teslimat bilgilerini birlikte netleştiriyoruz.</span>
</div>"""


def index():
    root = ""
    cards = "\n".join(card(p, root) for p in PRODUCTS)
    look = [("floating-room", "Floating Room posteri kutudan çıkarılırken"), ("lost-frequency", "Lost Frequency posteri bir duvarda"),
            ("the-last-summer", "The Last Summer posteri merdivende taşınırken"), ("no-vacancy", "No Vacancy posteri bir bisiklete yaslanmış"),
            ("fruit-market", "Fruit Market posteri beton bir duvara yaslanmış")]
    lookbook = "\n".join(f'<a href="urun/{s}.html"><img src="img/{s}-duvar.jpg" alt="{e(a)}" loading="lazy"></a>' for s, a in look)
    names = " · ".join(p["name"].upper() for p in PRODUCTS)
    return head("VARN — Contemporary Wall Art · Collection 002", "VARN, modern mekânlar için urban duvar posterleri. Collection 002: altı yeni baskı, siparişe özel basılır.", root, "the-other-side.jpg") + f"""
<section class="hero">
<img src="img/the-other-side-duvar.jpg" alt="The Other Side posteri kırmızı bir duvarda asılı">
<div class="wrap">
<div class="hero-copy">
<span class="eyebrow">— 6 YENİ BASKI</span>
<h1 class="display" lang="en">Collection<br><span>002</span></h1>
<p>Görülmeyen bina cepheleri, boş kalmayan motel odaları, yerde duramayan bir oda ve hâlâ bir yerlerde dolaşan kayıp bir frekans.</p>
<div class="actions"><a class="btn btn-solid" href="#koleksiyon">KOLEKSİYONU GÖR</a><a class="btn btn-ghost" href="#duvarda">DUVARDA GÖR →</a></div>
</div>
<div class="meta-row"><span>EST. 2026</span><span>36.1699° N<br>44.0090° E</span><span>001 / 006 — THE OTHER SIDE</span></div>
</div>
</section>
<div class="marquee" aria-hidden="true" lang="en"><span>{names} · {names} ·</span></div>

<section class="section" id="koleksiyon"><div class="wrap">
<div class="section-head"><div><span class="eyebrow">— COLLECTION 002</span><h2 class="display">Altı baskı</h2></div><p>Her poster üç ölçüde, çerçevesiz ya da siyah ahşap çerçeveli. Görselin üzerine gel, duvardaki halini gör.</p></div>
<div class="grid">
{cards}
</div>
</div></section>

<section class="section alt" id="duvarda"><div class="wrap">
<div class="section-head"><div><span class="eyebrow">— LOOKBOOK</span><h2 class="display">Duvarda</h2></div><p>Kutudan çıktığı an, merdivende, bisikletin yanında. VARN bir köşeye konmaz, bir mekâna karakter verir.</p></div>
<div class="lookbook">
{lookbook}
<div class="tile"><span class="eyebrow" style="color:var(--text)">— SENİN DUVARIN</span><p>Duvarını paylaş, story'de görün.</p><a href="https://instagram.com/{CONTACT['instagram']}" target="_blank" rel="noopener">@{CONTACT['instagram'].upper()} →</a></div>
</div>
</div></section>

<section class="section"><div class="wrap">
<div class="three">
<div><span class="num">01 — BASKI</span><h3>Müze kalitesi</h3><p>Pigment mürekkep, mat fine art kağıt. Renkler yıllarca solmaz.</p></div>
<div><span class="num">02 — ÇERÇEVE</span><h3>Siyah ahşap</h3><p>Önü korumalı, asmaya hazır gelir. İstersen çerçevesiz de alabilirsin.</p></div>
<div><span class="num">03 — SİPARİŞE ÖZEL</span><h3>Senin için basılır</h3><p>Stok tutmuyoruz. Her parça sipariş geldiğinde basılır ve özenle paketlenir.</p></div>
</div>
</div></section>

<section class="section alt" id="siparis"><div class="wrap">
<div class="section-head"><div><span class="eyebrow">— NASIL SİPARİŞ VERİLİR</span><h2 class="display">Üç adım</h2></div></div>
<div class="steps">
<div><b>01</b><h3>POSTERİNİ SEÇ</h3><p>Koleksiyondan posterini, ölçünü ve çerçeve tercihini belirle.</p></div>
<div><b>02</b><h3>BİZE YAZ</h3><p>Instagram'dan DM at. Ödeme ve adres bilgilerini birlikte netleştiriyoruz.</p></div>
<div><b>03</b><h3>KAPINDA</h3><p>Siparişin özel olarak basılır ve 5-7 iş gününde kargoya verilir.</p></div>
</div>
</div></section>

<section class="cta"><div class="wrap">
<h2 class="display">Duvarına bir hikaye as.</h2>
<a class="btn btn-orange" data-ig href="https://ig.me/m/{CONTACT['instagram']}" target="_blank" rel="noopener">INSTAGRAM'DAN YAZ</a>
</div></section>
""" + foot(root)


def product(i, p):
    root = "../"
    rows = "\n".join(f"<tr><td>{s}</td><td>{tl(a)}</td><td>{tl(b)}</td></tr>" for s, a, b in PRICES)
    prev_p, next_p = PRODUCTS[i - 1], PRODUCTS[(i + 1) % len(PRODUCTS)]
    others = [PRODUCTS[(i + k) % len(PRODUCTS)] for k in (1, 2, 3)]
    rel = "\n".join(card(o, root) for o in others)
    return head(f"{p['name']} — VARN Collection 002", f"{p['name']}: {p['line']} VARN Collection 002, {p['no']}/06.", root, f"{p['slug']}.jpg") + f"""
<div class="wrap crumbs"><a href="../index.html">ANA SAYFA</a> / <a href="../index.html#koleksiyon">COLLECTION 002</a> / {p['no']}</div>
<section class="wrap product">
<div class="gallery">
<div class="thumbs">
<button type="button" aria-pressed="true" aria-label="Posteri göster" data-src="../img/{p['slug']}.jpg" data-alt="{e(p['name'])} posteri"><img src="../img/{p['slug']}-sm.jpg" alt=""></button>
<button type="button" aria-pressed="false" aria-label="Duvardaki halini göster" data-src="../img/{p['slug']}-duvar.jpg" data-alt="{e(p['name'])} posteri bir mekânda"><img src="../img/{p['slug']}-duvar.jpg" alt=""></button>
</div>
<div class="stage"><img id="stage" src="../img/{p['slug']}.jpg" alt="{e(p['name'])} posteri" width="1024" height="1536"></div>
</div>
<div class="info">
<div style="display:flex;flex-direction:column;gap:12px">
<span class="eyebrow">COLLECTION 002 · {p['no']} / 06</span>
<h1 class="display" lang="en">{e(p['name'])}</h1>
<span class="tagline" lang="en">{e(p['line'].upper())}</span>
</div>
<p class="desc">{e(p['desc'])}</p>
<table class="prices">
<thead><tr><th>ÖLÇÜ</th><th>ÇERÇEVESİZ</th><th>SİYAH AHŞAP ÇERÇEVE</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
{order_block(p['name'])}
<div class="specs">
<div><span>BASKI</span><span>Pigment mürekkep, mat fine art kağıt</span></div>
<div><span>ÇERÇEVE</span><span>Siyah ahşap, önü korumalı, asmaya hazır</span></div>
<div><span>TESLİMAT</span><span>Siparişe özel basılır, 5-7 iş gününde kargoda</span></div>
</div>
</div>
</section>
<div class="wrap pager" lang="en"><a href="{prev_p['slug']}.html">← {e(prev_p['name'].upper())}</a><a href="{next_p['slug']}.html">{e(next_p['name'].upper())} →</a></div>
<section class="section alt"><div class="wrap">
<div class="section-head"><div><span class="eyebrow">— COLLECTION 002</span><h2 class="display">Birlikte iyi durur</h2></div></div>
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
    print("ok:", 1 + len(PRODUCTS), "pages")
