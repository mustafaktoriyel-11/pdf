"""7. Sınıf Daire ve Dörtgen Alanları: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-7-sinif-geometrik-nicelikler-2.py ;
flock /home/claude/is/gorsel.lock python3 araclar/gorsel.py 7-sinif-geometrik-nicelikler-2"""
import os, json, re, fcntl
from fractions import Fraction as F
from math import cos, sin, radians
from playwright.sync_api import sync_playwright
KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
AD = '7-sinif-geometrik-nicelikler-2'
ONIZ = f'/home/claude/is/yazi/{AD}/'
os.makedirs(ONIZ, exist_ok=True)
BASLIK = '7. Sınıf Dairenin, Yamuğun ve Eşkenar Dörtgenin Alanı'
assert len(BASLIK) <= 65 and BASLIK.startswith('7. Sınıf')
K, KK, A, KOY, DOLGU, SARI, AMBER = '#007A91', '#00525F', '#d4eef2', '#1d2b30', '#d4eef2', '#ffe6a8', '#a86400'

# ---------- sayısal ifadelerin denetimi ----------
P3, P314 = F(3), F('3.14')
assert P3 * 40 ** 2 / 2 == 2400 and 2 * P3 * 15 * F(4 * 360, 12 * 360) == 30
assert F(12 + 12 - 5, 2) * 8 == 12 * 8 - F(5 * 8, 2) == 76
assert 13 + 9 == 22 and 13 - 9 == 4 and F(13 * 9, 2) == F('58.5')
assert P3 * 10 ** 2 == 300 and P3 * 10 ** 2 * F(72, 360) == 60 and 2 * P3 * 10 * F(72, 360) == 12
assert F((11 + 5) * 4, 2) == 32 and F(11 * 4, 2) + F(5 * 4, 2) == 32
assert F(18 * 14, 2) == 126


# ---------- şekiller ----------
def tx(x, y, m, b=16, r=KK, h='middle'):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'


def ln(x1, y1, x2, y2, r=KK, w=1.6, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{r}" stroke-width="{w}"{ek}/>'


def cok(ps, f=DOLGU, s=KK, w=1.8):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round"/>'


def nok(cx, cy, r, a):
    return cx + r * cos(radians(a)), cy - r * sin(radians(a))


def dilim(cx, cy, r, a1, a2, f=DOLGU, s=KK, w=1.4):
    (x1, y1), (x2, y2) = nok(cx, cy, r, a1), nok(cx, cy, r, a2)
    return (f'<path d="M{cx:.1f} {cy:.1f}L{x1:.1f} {y1:.1f}A{r} {r} 0 {int(a2 - a1 > 180)} 0 {x2:.1f} {y2:.1f}Z" '
            f'fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round"/>')


def sv(h, g):
    return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'


# 1 daireden dikdörtgene (12 dilim)
n, R = 12, 74
g = ''.join(dilim(180, 86, R, i * 30, (i + 1) * 30, DOLGU if i < 6 else SARI) for i in range(n))
c = 2 * R * sin(radians(15))
x0, y0 = 40, 196
for i in range(n // 2):
    x = x0 + i * c
    g += dilim(x + c / 2, y0 + R, R, 75, 105, DOLGU) + dilim(x + c, y0 + R - R * cos(radians(15)), R, 255, 285, SARI)
gen = c * n / 2
g += ln(x0, 284, x0 + gen, 284, AMBER, 2) + ln(x0, 278, x0, 290, AMBER, 2) + ln(x0 + gen, 278, x0 + gen, 290, AMBER, 2)
g += tx(x0 + gen / 2, 307, 'yaklaşık πr', 16, AMBER) + ln(312, 196, 312, 270, KOY, 1.3) + tx(327, 238, 'r', 18, KOY)
g += tx(180, 180, '↓', 20, AMBER)
f1 = sv(316, g)

# 2 yay ve dilim: aynı oran (72°)
g = f'<circle cx="180" cy="100" r="82" fill="#fff" stroke="{KK}" stroke-width="1.8"/>' + dilim(180, 100, 82, 0, 72, SARI)
(x1, y1), (x2, y2) = nok(180, 100, 82, 0), nok(180, 100, 82, 72)
g += f'<path d="M{x1:.1f} {y1:.1f}A82 82 0 0 0 {x2:.1f} {y2:.1f}" fill="none" stroke="{AMBER}" stroke-width="6"/>'
for a in (144, 216, 288):
    g += ln(180, 100, *nok(180, 100, 82, a), KK, 1.2, True)
g += tx(198, 94, '72°', 15) + tx(304, 56, 'yay', 16, AMBER) + tx(230, 74, 'dilim', 14, KK)
g += tx(180, 210, '72° / 360° = 1/5', 18, K) + tx(180, 236, 'yay = çemberin 1/5’i', 15, AMBER) + tx(180, 260, 'dilim = dairenin 1/5’i', 15, KK)
f2 = sv(272, g)

# 3 yamuk: iki üçgen
P = [(30, 150), (325, 150), (230, 40), (96, 40)]
g = cok([P[0], P[1], P[2]]) + cok([P[0], P[2], P[3]], SARI) + ln(96, 40, 96, 150, KK, 1.6, True)
g += f'<path d="M106 150v-10h-10" fill="none" stroke="{KOY}" stroke-width="1.3"/>'
g += tx(178, 173, 'a = 11 cm') + tx(163, 30, 'c = 5 cm') + tx(122, 140, 'h = 4 cm', 15, KK, 'start')
g += tx(180, 204, 'turkuaz: 11 · 4 : 2 = 22', 15, K) + tx(180, 228, 'sarı: 5 · 4 : 2 = 10', 15, AMBER) + tx(180, 254, 'toplam: 32 cm²', 17)
f3 = sv(264, g)

# 4 eşkenar dörtgen: köşegenlerle
cx, cy, p, q = 180, 100, 108, 84
g = cok([(cx - p, cy - q), (cx + p, cy - q), (cx + p, cy + q), (cx - p, cy + q)], '#fff4d6', AMBER)
g += cok([(cx - p, cy), (cx, cy - q), (cx + p, cy), (cx, cy + q)])
g += ln(cx - p, cy, cx + p, cy) + ln(cx, cy - q, cx, cy + q) + f'<path d="M{cx+10} {cy}v-10h-10" fill="none" stroke="{KOY}" stroke-width="1.3"/>'
g += tx(cx, cy + q + 24, '18 cm') + tx(cx + p + 8, cy + 5, '14 cm', 16, KK, 'start') + tx(180, 238, '18 · 14 : 2 = 126 cm²', 18, K)
f4 = sv(250, g)

SEK = [('1', f1, 'Daire 12 eş dilime ayrılıp dizilince dikdörtgene benzer bir şekil oluşur'),
       ('2', f2, '72 derecelik merkez açının yayı ve dilimi, çemberin ve dairenin beşte biridir'),
       ('3', f3, 'Yamuk köşegenle iki üçgene ayrılıp alanları toplanıyor'),
       ('4', f4, 'Eşkenar dörtgen, köşegen uzunluklarıyla çizilen dikdörtgenin yarısıdır')]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(device_scale_factor=3)
    olc = {}
    for a, s_, _ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:6px;background:#fff">{s_}</div></body>')
        e = pg.query_selector('#k')
        bb = e.bounding_box()
        olc[a] = (round(bb['width']), round(bb['height']))
        e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()


def sek(a):
    alt = [s_[2] for s_ in SEK if s_[0] == a][0]
    w, h = olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:480px;height:auto;border-radius:12px" /></p>'


# ---------- yazı ----------
S = 'https://pdf.mustafaktoriyel.com'
OZ, TS = f'{AD}-konu-ozeti', f'{AD}-yeni-nesil-test'


def ex(n, soru, coz, son):
    return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'


Y = f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="7. sınıf daire, yamuk ve eşkenar dörtgen alanı konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Bu yazıda dairenin, daire diliminin, yamuğun ve eşkenar dörtgenin alanını öğreneceksin. Formülleri ezberlemeden önce nereden geldiklerine bakacağız. Sonunda dört çözümlü örnek var. Konu özetini açıp 20 soruluk testle de kendini deneyebilirsin.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Daire ve Dörtgen Alanları – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Daire ve Dörtgen Alanları – Yeni Nesil Test (PDF)</a></div>

<h2>Dairenin alanı nereden gelir?</h2>
<p><strong>Yarıçap (r)</strong>, dairenin merkezinden kenarına olan uzaklıktır. <strong>Çap</strong> bunun iki katıdır. Çemberin uzunluğu 2πr ile bulunur. <strong>π (pi)</strong>, her çemberde uzunluğun çapa bölümüdür ve 3’ten biraz büyüktür.</p>
<p>Daireyi eş dilimlere ayırıp dilimleri bir aşağı, bir yukarı diz. Dilim sayısı arttıkça şekil dikdörtgene daha çok benzer.</p>
{sek('1')}
<p>Bu dikdörtgenin kısa kenarı r, uzun kenarı çemberin yarısı olan πr’dir. İkisini çarparsan <strong>dairenin alanı πr²</strong> olur. r², r · r demektir; 2 · r ile karıştırma.</p>

<h2>Yay uzunluğu ve daire dilimi</h2>
<p>Tepesi merkezde olan açıya <strong>merkez açı</strong> denir. Bu açının çemberden ayırdığı parça <strong>yay</strong>, daireden ayırdığı bölge ise <strong>daire dilimidir</strong>. Tam tur 360°’dir. Merkez açı turun kaçta kaçıysa yay da çemberin, dilim de dairenin o kadarıdır.</p>
{sek('2')}
<p>Örneğin yarıçap 10 cm, merkez açı 72° ve π = 3 olsun. Açı turun 1/5’idir. Yay, 2 · 3 · 10 = 60 cm’nin beşte biri olan 12 cm’dir. Dilimin alanı da 300 cm²’nin beşte biri olan 60 cm² olur.</p>

<h2>Yamuğun alanı</h2>
<p><strong>Yamuk</strong>, karşılıklı iki kenarı paralel olan dörtgendir. Bu kenarlara taban, aralarındaki dik uzaklığa yükseklik denir. Bir köşegen çizersen yamuk iki üçgene ayrılır. İkisinin de yüksekliği aynıdır.</p>
{sek('3')}
<p>Bu yüzden tabanları a ve c, yüksekliği h olan yamuğun alanı <strong>(a + c) · h : 2</strong> olur. Eğik duran yan kenarı yükseklik yerine kullanma.</p>

<h2>Eşkenar dörtgenin alanı: iki yol</h2>
<p><strong>Eşkenar dörtgen</strong>, dört kenarı eşit olan dörtgendir. Paralelkenar olduğu için bir kenarıyla o kenara ait yüksekliği çarpabilirsin: <strong>A = a · h</strong>.</p>
<p>İkinci yol köşegenlerdir. Köşegen, karşılıklı iki köşeyi birleştirir. Eşkenar dörtgende köşegenler birbirini ortadan ve dik keser.</p>
{sek('4')}
<p>Dışarıda kalan dört üçgen içeridekilerin eşidir. Demek ki alan, dikdörtgenin yarısıdır: <strong>köşegenlerin çarpımı : 2</strong>.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Alan formülünde yarıçap yerine çapı kullanmak.</li>
<li>Çevre sorulduğunda alanı, alan sorulduğunda çevreyi hesaplamak.</li>
<li>Daire diliminin açısını 360 yerine 180’e oranlamak.</li>
<li>Yamukta iki tabanı toplayıp 2’ye bölmeyi unutmak.</li>
<li>Köşegenleri çarpıp sonucu ikiye bölmemek.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1, "Kapının önündeki yarım daire biçimli paspasın düz kenarı 80 cm’dir. Paspasın alanı kaç cm²’dir? (π = 3 alınız.)", "Düz kenar çaptır, yarıçap 40 cm olur. Tam dairenin alanı 3 · 40 · 40 = 4800 cm²’dir. Yarısını alırız.", "2400 cm²")}
{ex(2, "Yarıçapı 15 m olan dönme dolapta 12 kabin eşit aralıklıdır. Bir kabin 4 aralık ilerlerse kaç metre yol alır? (π = 3 alınız.)", "Bir aralık 360° : 12 = 30°’dir; 4 aralık 120° eder, yani turun 1/3’ü. Tam tur 2 · 3 · 15 = 90 m’dir.", "30 m")}
{ex(3, "Kenarları 12 cm ve 8 cm olan dikdörtgen kartonun bir köşesinden, dik kenarları 5 cm ve 8 cm olan üçgen kesiliyor. 8 cm’lik kenar, kartonun kısa kenarıdır. Kalan yamuğun alanı kaç cm²’dir?", "Tabanlardan biri 12 cm kalır, öteki 12 − 5 = 7 cm olur. Yükseklik 8 cm’dir: (12 + 7) · 8 : 2. Kontrol: 96 − 20 = 76.", "76 cm²")}
{ex(4, "Eşkenar dörtgen biçimindeki bir broşun köşegen uzunluklarının toplamı 22 mm, farkı 4 mm’dir. Broşun ön yüzü kaç mm²’dir?", "Toplamı 22, farkı 4 olan iki sayı 13 ve 9’dur. Alan 13 · 9 : 2 olur.", "58,5 mm²")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>π yerine kaç yazacağım?</h3>
<p>Soruda ne isteniyorsa onu kullan: 3, 3,14 ya da sonucu π’li bırakmak.</p>
<h3>Veliler nasıl yardımcı olabilir?</h3>
<p>Evde bir tabağın çevresini iple, çapını cetvelle ölçün. İpin boyunu çapa bölünce 3’ten biraz büyük bir sayı bulursunuz. Çocuğunuza “Burada uzunluk mu, alan mı arıyoruz?” diye sormak da işe yarar.</p>
<h3>Kare de eşkenar dörtgen midir?</h3>
<p>Evet, karenin dört kenarı eşittir. Köşegen yolu karede de doğru sonuç verir.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> çember uzunluğu; dikdörtgen, paralelkenar ve üçgenin alanı; kesirle çarpma ve doğru orantı.</p>
"""
Y = Y.replace(' · ', '&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html', 'w', encoding='utf-8').write(Y)
json.dump({"title": BASLIK, "adres_basligi": BASLIK.replace('ı', 'i').replace('İ', 'I'), "labels": ["7. Sınıf"],
           "content_dosya": f"blogger/yazilar/{AD}.html", "yayinla": True},
          open(f'{KOK}blogger/yeni/{AD}.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------- kapak: daire dilimi, yamuk, eşkenar dörtgen ----------
o = f'<circle cx="92" cy="86" r="70" fill="{A}" stroke="{KK}" stroke-width="3"/>' + dilim(92, 86, 70, 0, 80, '#4fb3c4', KK, 3)
o += ln(92, 86, *nok(92, 86, 70, 210), KK, 3) + tx(74, 122, 'r', 24)
o += cok([(184, 154), (338, 154), (300, 70), (218, 70)], SARI, KK, 3) + ln(218, 70, 218, 154, KK, 2.5, True) + tx(232, 120, 'h', 24)
o += cok([(56, 204), (175, 170), (294, 204), (175, 238)], '#4fb3c4', KK, 3) + ln(56, 204, 294, 204, '#fff', 2.5) + ln(175, 170, 175, 238, '#fff', 2.5)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg', 'w', encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j = KOK + 'kaynak/gorsel/konular.json'
kayit = {"ad": AD, "etiket": "7. Sınıf · Matematik", "baslik": "Daire ve Dörtgenler", "alt": "<b>Konu Özeti</b> + 20 Yeni Nesil Soru",
         "formul": "<i>A</i> = π<i>r</i><sup>2</sup>", "tema": "lgs"}
with open('/home/claude/is/konular.lock', 'w') as kilit:
    fcntl.flock(kilit, fcntl.LOCK_EX)
    t = open(j, encoding='utf-8').read().rstrip()
    if not any(k['ad'] == AD for k in json.loads(t)):
        assert t.endswith(']')
        yeni = t[:-1].rstrip() + ',\n' + '\n'.join(' ' + l for l in json.dumps(kayit, ensure_ascii=False, indent=1).split('\n')) + '\n]\n'
        json.loads(yeni)
        open(j, 'w', encoding='utf-8').write(yeni)
print(len(re.sub('<[^>]+>', ' ', Y).split()), 'sözcük', olc)

# ---------- önizleme (400 px) ----------
P_ = Y.replace(S + '/gorsel/', 'file://' + KOK + 'gorsel/').replace(' loading="lazy"', '')
P_ = re.sub(r'<div class="mf-pdf" data-pdf="[^"]+"><a[^>]*>(.*?)</a></div>', r'<div style="border:2px dashed #007A91;border-radius:10px;padding:14px;margin:10px 0;text-align:center;color:#00525F;font-size:13px">PDF görüntüleyici: \1</div>', P_)
open(ONIZ + 'onizleme.html', 'w', encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px;line-height:1.3">{BASLIK}</h1>{P_}</body>')
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={'width': 400, 'height': 860}, device_scale_factor=1)
    pg.goto('file://' + ONIZ + 'onizleme.html')
    pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ + 'onizleme.png', full_page=True)
    print('genişlik', pg.evaluate('document.documentElement.scrollWidth'))
    b.close()
