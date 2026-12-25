"""7. Sınıf Cisimlerin Görünümü, Alan ve Hacim: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-7-sinif-geometrik-nicelikler-1.py ; python3 araclar/gorsel.py 7-sinif-geometrik-nicelikler-1"""
import os, sys, json, re, fcntl
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
sys.path.insert(0, KOK + 'kaynak/7-sinif-geometrik-nicelikler-1-konu-ozeti')
sys.dont_write_bytecode = True
from ciz import *

AD = '7-sinif-geometrik-nicelikler-1'
ONIZ = '/home/claude/is/yazi/7-sinif-geometrik-nicelikler-1/'
os.makedirs(ONIZ, exist_ok=True)
BASLIK = '7. Sınıf Dikdörtgenler Prizması: Görünüm, Alan ve Hacim'
assert len(BASLIK) <= 65 and BASLIK.startswith('7. Sınıf')


def sv(h, *g):
    return svg(360, h, *g, sinif='b')


# ---------- şekiller ----------
# 1 yapı ve görünümler
H = [[2, 3], [2, 1], [1, 1]]
assert onden(H) == [2, 3] and sagdan(H) == [1, 2, 3] and kup_sayisi(H) == 10
w, h, ic = yapi(H, 28, etiket=True)
g = [grup(0, 4, ic)]
for x, ad, (vw, vh, vi) in ((180, 'üstten', plan(ustten(H), 30)), (288, 'kat planı', plan(H, 30, sayi=True))):
    g.append(yazi(x + vw / 2, 40, ad, 14) + grup(x, 52, vi))
g.append(ok(248, 98, 282, 98))
f1 = sv(max(h + 8, 156), *g)
assert w <= 179, w

# 2 küp açınımı: karşılıklı yüzler aynı renkte
agi = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]
assert kup_olur(agi)
renk = {(1, 0): AA, (1, 2): AA, (0, 1): DOLGU, (2, 1): DOLGU, (1, 1): '#fff', (3, 1): '#fff'}
g = [dik(68 + c * 56, 8 + r * 56, 56, 56, renk[(c, r)]) for c, r in agi]
for (c, r), m in zip(agi, ['1', '2', '3', '2', '3', '1']):
    g.append(yazi(68 + c * 56 + 28, 8 + r * 56 + 35, m, 20))
g.append(yazi(180, 198, 'aynı sayı = karşılıklı yüzler', 14, SOLUK))
f2 = sv(208, *g)

# 3 yüzey alanı: üç çift yüz (7 × 3 × 2)
a, b, c = 7, 3, 2
assert 2 * (a * b + a * c + b * c) == 82
g = []
y = 6
for ad, p, q, renk_ in (('üst ve alt', a, b, AA), ('ön ve arka', a, c, DOLGU), ('iki yan', b, c, '#fff')):
    for i in range(2):
        g.append(dik(8 + i * (p * 20 + 8), y, p * 20, q * 20, renk_) + yazi(8 + i * (p * 20 + 8) + p * 10, y + q * 10 + 5, f'{p} × {q}', 14))
    g.append(yazi(352, y + q * 10, ad, 12, SOLUK, 'end') if p < a else '')
    g.append(yazi(180, y + q * 20 + 18, f'{ad}: 2 × {p * q} = {2 * p * q}', 14, A))
    y += q * 20 + 34
g = [e for e in g if 'text-anchor="end"' not in e]
g.append(yazi(180, y + 12, 'toplam: 42 + 28 + 12 = 82', 16, K))
f3 = sv(y + 22, *g)
assert 2 * a * b == 42 and 2 * a * c == 28 and 2 * b * c == 12

# 4 hacim: aynı 6 × 3 × 2 prizma üç yönde dilimlenir
g = []
y = 4
for ad, (nx, ny, nz), adet in (('yatay dilimler', (6, 3, 1), 2), ('önden arkaya dilimler', (6, 1, 2), 3), ('yan yana dilimler', (1, 3, 2), 6)):
    assert nx * ny * nz * adet == 6 * 3 * 2
    w, h, ic = yapi([[nz] * nx for _ in range(ny)], 20)
    g.append(yazi(180, y + 14, f'{ad}: {adet} × {nx * ny * nz} = 36 küp', 14, K) + grup(180 - w / 2, y + 22, ic))
    y += h + 38
f4 = sv(y - 8, *g)

# 5 birim köprüsü
g = []
for i, (ust, alt) in enumerate((('m³', '1000 L'), ('dm³', 'L'), ('cm³', 'mL'))):
    x = 14 + i * 126
    g.append(dik(x, 30, 80, 70, ACIK, KK, 1.6, 10) + yazi(x + 40, 58, ust, 19) + yazi(x + 40, 88, alt, 17, A))
    if i < 2:
        g.append(ok(x + 84, 65, x + 122, 65) + yazi(x + 103, 20, '× 1000', 14, K))
g.append(yazi(180, 124, '1 dm³ = 1 L   •   1 cm³ = 1 mL', 15))
f5 = sv(134, *g)

SEK = [('1', f1, 'On birim küplük bir yapı, üstten görünümü ve kat planı'),
       ('2', f2, 'Küpün açınımı; karşılıklı yüzler aynı renk ve aynı sayı ile gösterilmiş'),
       ('3', f3, 'Ayrıtları 7, 3 ve 2 olan prizmanın üç çift yüzü ve alanları'),
       ('4', f4, '36 küplük prizmanın üç farklı yönde eş dilimlere ayrılması'),
       ('5', f5, 'Hacim birimleri ile litre ve mililitre arasındaki ilişki')]
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = br.new_page(device_scale_factor=3)
    olc = {}
    for ad, s, _ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:6px;background:#fff">{s}</div></body>')
        e = pg.query_selector('#k')
        bb = e.bounding_box()
        olc[ad] = (round(bb['width']), round(bb['height']))
        e.screenshot(path=f'{KOK}gorsel/{AD}-{ad}.png')
    br.close()


def sek(a):
    alt = [s[2] for s in SEK if s[0] == a][0]
    w, h = olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:480px;height:auto;border-radius:12px" /></p>'


# ---------- sayısal ifadelerin denetimi ----------
assert 6 * 6 * 6 == 8 * 3 ** 3 and 6 * 6 * 6 ** 1 == 216 and 6 * 3 ** 2 == 54 and 6 * 6 ** 2 == 216 == 4 * 54
assert 3 * 4 == 12 and 4 * 5 == 20 and 3 * 5 == 15 and 2 * (12 + 20 + 15) == 94 and 3 * 4 * 5 == 60
assert 30 * 10 + 2 * 100 + 450 == 950
assert 9 * 4 * 5 == 180 and 2 * (9 * 4 + 9 * 5 + 4 * 5) == 202
assert F('6.2') * 1000 == 6200 and 85000 / F(1000) == 85

# ---------- yazı ----------
S = 'https://pdf.mustafaktoriyel.com'
OZ, TS = f'{AD}-konu-ozeti', f'{AD}-yeni-nesil-test'


def ex(n, soru, coz, son):
    return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'


Y = f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="7. sınıf cisimlerin görünümü, alan ve hacim konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Bir ayakkabı kutusunun dışını kâğıtla kaplamak da içine eşya yerleştirmek de dikdörtgenler prizmasıyla ilgilidir. Birincisinde yüzey alanını, ikincisinde hacmi kullanırsın. Bu yazı 7. sınıf öğrencileri ve çalışmalarına eşlik eden veliler için hazırlandı. Önce konu özetine bak, sonra 20 soruluk testi çöz.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Cisimler, Alan ve Hacim – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Cisimler, Alan ve Hacim – Yeni Nesil Test (PDF)</a></div>

<h2>Bir küp yapısı farklı yönlerden nasıl görünür?</h2>
<p><strong>Birim küp</strong>, her kenarı 1 birim olan küptür. Birim küplerden yapılan bir yapıya önden, yandan ya da üstten bakınca yalnız karşındaki kareleri görürsün. Derinlik kaybolur: arka arkaya duran küpler tek kare gibi görünür.</p>
{sek('1')}
<p>Yukarıdaki yapıda 10 küp vardır ama üstten görünümde 6 kare bulunur. Üstten görünüm küplerin yerini gösterir, yüksekliğini göstermez. Bu yüzden her karenin içine küp sayısını yazmak işini kolaylaştırır. Buna <strong>kat planı</strong> denir.</p>

<h2>Prizma ve açınımı</h2>
<p>Dikdörtgenler prizmasının 6 yüzü, 12 ayrıtı ve 8 köşesi vardır. <strong>Ayrıt</strong>, iki yüzün birleştiği kenardır. Yüzleri ayrıtlarından kesip masaya yayarsan <strong>açınım</strong> elde edersin. Küp, bütün yüzleri kare olan özel bir prizmadır.</p>
{sek('2')}
<p>Açınımı incelerken şunu ara: Katlayınca karşı karşıya gelecek yüzler birbirine eş olmalı ve hiçbir iki yüz üst üste binmemelidir.</p>

<h2>Yüzey alanı</h2>
<p>Yüzey alanı, bütün yüzlerin alanlarının toplamıdır. Yüzler ikişer ikişer eş olduğundan üç farklı alanı bulup her birini 2 ile çarpabilirsin.</p>
{sek('3')}
<p>Ayrıtlar a, b, c ise <strong>yüzey alanı = 2 × (a × b + a × c + b × c)</strong> olur. Küpte altı yüz de eş olduğu için <strong>6 × a × a</strong> yeterlidir.</p>

<h2>Hacim: kaç küp sığar?</h2>
<p>Hacim, cismin içini boşluksuz dolduran birim küp sayısıdır. Küpleri tek tek saymak yerine prizmayı eş dilimlere ayır: bir dilimdeki küp sayısını dilim sayısıyla çarp. Hangi yönde dilimlersen dilimle, sonuç aynıdır.</p>
{sek('4')}
<p>Buradan <strong>hacim = taban alanı × yükseklik</strong> kuralı çıkar. Üç ayrıtı biliyorsan <strong>V = a × b × c</strong> olarak yazarsın.</p>
<p>Aynı sayıda küple farklı biçimde prizmalar kurulabilir. Hacimleri eşit kalır, ama yüzey alanları farklı olabilir.</p>

<h2>Hacim birimleri ve sıvı ölçüleri</h2>
<p>Komşu hacim birimleri arasında 1000 kat vardır: 1 m³ = 1000 dm³, 1 dm³ = 1000 cm³, 1 cm³ = 1000 mm³. Sıvı ölçülerinde ise komşu birimler 10’ar kat ilerler: 1 L = 10 dL, 1 dL = 10 cL, 1 cL = 10 mL.</p>
{sek('5')}
<p>Büyük birimden küçüğe geçerken çarpar, küçükten büyüğe geçerken bölersin. Örneğin 6,2 m³ = 6200 dm³, 85 000 cm³ = 85 dm³ eder.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Üstten görünümdeki kare sayısını küp sayısı sanmak.</li>
<li>Yüzey alanında yalnız görünen üç yüzü toplamak.</li>
<li>Hacim için ayrıtları çarpmak yerine toplamak.</li>
<li>Farklı birimleri (m ile cm) çevirmeden çarpmak.</li>
<li>Hacim birimlerini 10’ar 10’ar çevirmek.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1, "Ayrıtı 3 cm olan bir küpün her ayrıtı iki katına çıkarılırsa yüzey alanı ve hacmi kaç katına çıkar?", "Eski küp: alan 6 × 9 = 54 cm², hacim 27 cm³. Yeni küp: alan 6 × 36 = 216 cm², hacim 216 cm³. 216 ÷ 54 = 4 ve 216 ÷ 27 = 8.", "Alan 4 katına, hacim 8 katına çıkar.")}
{ex(2, "Bir dikdörtgenler prizmasının üç farklı yüzünün alanları 12 cm², 20 cm² ve 15 cm²’dir. Ayrıtları 3 cm, 4 cm ve 5 cm olabilir mi? Yüzey alanı kaç olur?", "3 × 4 = 12, 4 × 5 = 20 ve 3 × 5 = 15 olduğundan ayrıtlar uyar. Yüzey alanı 2 × (12 + 20 + 15) = 94 cm²’dir.", "Evet; yüzey alanı 94 cm², hacim 60 cm³.")}
{ex(3, "Bir kokteyl için 30 cL portakal suyu, 2 dL nar suyu ve 450 mL soda karıştırılıyor. 1 litrelik sürahiye sığar mı?", "Hepsini mL yap: 30 cL = 300 mL, 2 dL = 200 mL. Toplam 300 + 200 + 450 = 950 mL olur. 1 L = 1000 mL’dir.", "Sığar; 50 mL’lik yer kalır.")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetindeki her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Alan mı hacim mi hesaplayacağımı nasıl anlarım?</h3>
<p>Kaplama, boyama ve süsleme yüzeyle ilgilidir; alan hesaplanır. Doldurma, sığdırma ve depolama içle ilgilidir; hacim hesaplanır.</p>
<h3>Aynı görünümlere sahip iki yapı farklı olabilir mi?</h3>
<p>Evet. Bazı küpler hiçbir görünümü değiştirmeden eklenip çıkarılabilir. Bu yüzden küp sayısı için kat planı daha kesin bilgi verir.</p>
<h3>Veli olarak nasıl yardımcı olabilirim?</h3>
<p>Evdeki bir kutuyu birlikte ölçün, hacmini önce tahmin ettirip sonra hesaplatın. Boş bir kutuyu açmak da açınımı somutlaştırır.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> dikdörtgenin ve karenin alanı, uzunluk ölçü birimleri, ondalık sayılarla çarpma ve bölme.</p>
"""
Y = Y.replace(' × ', '&nbsp;×&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html', 'w', encoding='utf-8').write(Y)
json.dump({"title": BASLIK, "adres_basligi": BASLIK.replace('ı', 'i').replace('İ', 'I'), "labels": ["7. Sınıf"],
           "content_dosya": f"blogger/yazilar/{AD}.html", "yayinla": True},
          open(f'{KOK}blogger/yeni/{AD}.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------- kapak: küp yapısı ve üstten kat planı ----------
H = [[3, 2, 1], [2, 1, 1], [1, 1, 0]]
w, h, ic = yapi(H, 42)
pw, ph, pi = plan(H, 36, sayi=True)
o = grup(6, 226 - h, ic) + grup(226, 92, pi) + yazi(226 + pw / 2, 80, 'kat planı', 19) + yazi(175, 30, 'kaç birim küp?', 22, K)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg', 'w', encoding='utf-8').write(
    f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o.replace(chr(32) + "font-family=" + chr(34) + "DejaVu Sans" + chr(34), "")}</svg>')
kayit = {"ad": AD, "etiket": "7. Sınıf · Matematik", "baslik": "Alan ve Hacim",
         "alt": "<b>Konu Özeti</b> + 20 Yeni Nesil Soru", "formul": "<i>V</i> = <i>a</i> × <i>b</i> × <i>c</i>", "tema": "lgs"}
j = KOK + 'kaynak/gorsel/konular.json'
os.makedirs('/home/claude/is', exist_ok=True)
with open('/home/claude/is/konular.lock', 'w') as kilit:
    fcntl.flock(kilit, fcntl.LOCK_EX)
    L = json.load(open(j, encoding='utf-8'))
    if not any(k['ad'] == AD for k in L):
        t = open(j, encoding='utf-8').read().rstrip()
        assert t.endswith(']')
        open(j, 'w', encoding='utf-8').write(t[:-1].rstrip() + ',\n' + '\n'.join(' ' + l for l in json.dumps(kayit, ensure_ascii=False, indent=1).split('\n')) + '\n]\n')
    json.load(open(j, encoding='utf-8'))
print(len(re.sub('<[^>]+>', ' ', Y).split()), 'sözcük', olc)

# ---------- önizleme (400 px) ----------
P = Y.replace(S + '/gorsel/', 'file://' + KOK + 'gorsel/').replace(' loading="lazy"', '')
P = re.sub(r'<div class="mf-pdf" data-pdf="[^"]+"><a[^>]*>(.*?)</a></div>', r'<div style="border:2px dashed #007A91;border-radius:10px;padding:14px;margin:10px 0;text-align:center;color:#00525F;font-size:13px">PDF görüntüleyici: \1</div>', P)
open(ONIZ + 'onizleme.html', 'w', encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px;line-height:1.3">{BASLIK}</h1>{P}</body>')
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = br.new_page(viewport={'width': 400, 'height': 860}, device_scale_factor=1.5)
    pg.goto('file://' + ONIZ + 'onizleme.html')
    pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ + 'onizleme.png', full_page=True)
    print('genişlik', pg.evaluate('document.documentElement.scrollWidth'))
    br.close()
