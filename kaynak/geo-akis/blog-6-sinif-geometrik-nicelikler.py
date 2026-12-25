"""6. Sınıf Alan ve Çemberin Uzunluğu: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-6-sinif-geometrik-nicelikler.py ;
flock /home/claude/is/gorsel.lock python3 araclar/gorsel.py 6-sinif-geometrik-nicelikler"""
import os, json, re, math, fcntl
from fractions import Fraction as Q
from playwright.sync_api import sync_playwright
KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
AD = '6-sinif-geometrik-nicelikler'
ONIZ = '/home/claude/is/yazi/6-sinif-geometrik-nicelikler/'
os.makedirs(ONIZ, exist_ok=True)
BASLIK = '6. Sınıf Alan ve Çemberin Uzunluğu: Kes, Kaydır, π’yi Keşfet'
assert len(BASLIK) <= 65 and BASLIK.startswith('6. Sınıf')
K, KK, A, KOY, DOL, AA = '#007A91', '#00525F', '#a86400', '#1d2b30', '#d4eef2', '#ffe6a8'

# ---------- sayısal ifadelerin denetimi ----------
assert 9 - Q('8.5') == Q('0.5') and Q(90000, 10000) == 9 and Q('2.5') * 5 == Q('12.5')
assert Q('188.4') / Q('3.14') == 60 and Q(45, 3 * 60) * 360 == 90
assert Q(Q(8 * 9, 2) * 2, 12) == 6 and Q(12 * 5, 2) + 12 * 7 == 114

# ---------- şekiller (360 birim genişlik) ----------
def tx(x, y, m, b=17, r=KK, h='middle'):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'


def ln(x1, y1, x2, y2, r=KOY, w=2.4):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{r}" stroke-width="{w}" stroke-linecap="round"/>'


def nk(x, y, r=5, f=KOY):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}"/>'


def yon(cx, cy, r, a):
    return cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))


def ok(x, y, a, f=KOY, b=11):
    p, q = yon(x, y, b, a + 155), yon(x, y, b, a - 155)
    return f'<path d="M{x:.1f} {y:.1f}L{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}Z" fill="{f}"/>'


def dilim(cx, cy, r, a1, a2, f=DOL, s=K):
    p, q = yon(cx, cy, r, a1), yon(cx, cy, r, a2)
    return (f'<path d="M{cx} {cy}L{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {1 if a2 - a1 > 180 else 0} 0 {q[0]:.1f} {q[1]:.1f}Z" '
            f'fill="{f}" stroke="{s}" stroke-width="1.5"/>')


def cok(ps, f=DOL, s=KK):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" stroke="{s}" stroke-width="2.2" stroke-linejoin="round"/>'


def sv(h, g):
    return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'


def dikim(x, y, sx=1, sy=-1, b=11):
    return f'<path d="M{x + sx * b} {y}v{sy * b}h{-sx * b}" fill="none" stroke="{KOY}" stroke-width="1.6"/>'


def kes(x1, y1, x2, y2, r=A):
    return ln(x1, y1, x2, y2, r, 2).replace('/>', ' stroke-dasharray="6 5"/>')


# 1 kare metre
g = ''.join(f'<rect x="{80 + i * 20}" y="{30 + j * 20}" width="20" height="20" fill="{AA if (i, j) == (0, 0) else DOL}" stroke="#6fa9b3"/>' for i in range(10) for j in range(10))
g += f'<rect x="80" y="30" width="200" height="200" fill="none" stroke="{KK}" stroke-width="3"/>'
g += tx(180, 20, '1 m = 10 dm', 15) + tx(72, 45, '1 dm²', 13, A, 'end') + tx(180, 254, '10 × 10 = 100 dm²', 17)
f1 = sv(266, g)
# 2 yükseklik (geniş açılı üçgen)
g = cok([(40, 150), (180, 150), (300, 30)]) + kes(180, 150, 300, 150, KK) + kes(300, 30, 300, 150) + dikim(300, 150, -1)
g += tx(110, 174, 'taban', 15) + tx(310, 95, 'h', 20, A, 'start')
f2 = sv(188, g)
# 3 kes kaydır
g = cok([(30, 120), (80, 30), (80, 120)], AA, A) + cok([(80, 120), (80, 30), (230, 30), (180, 120)])
g += kes(180, 120, 230, 120, KK) + kes(230, 30, 230, 120, KK)
g += f'<path d="M55 138Q140 170 195 134" fill="none" stroke="{A}" stroke-width="2.4"/>' + ok(200, 130, 40, A)
g += tx(130, 82, 'aynı alan', 15) + tx(286, 70, 'taban × h', 15, A)
f3 = sv(176, g)
# 4 üçgen: yarısı
g = cok([(60, 140), (240, 140), (110, 30)]) + cok([(240, 140), (290, 30), (110, 30)], AA, A)
g += kes(110, 30, 110, 140) + dikim(110, 140) + tx(118, 92, 'h', 19, A, 'start') + tx(150, 164, 'taban', 15) + tx(160, 100, '1', 24) + tx(220, 70, '2', 24, A)
f4 = sv(178, g)
# 5 pi
g = f'<circle cx="62" cy="70" r="42" fill="{DOL}" stroke="{KK}" stroke-width="4"/>' + ln(20, 70, 104, 70, A, 3) + tx(62, 62, 'çap', 14, A)
u = 70
for i in range(3):
    g += ln(125 + i * u, 70, 125 + (i + 1) * u, 70, KK if i % 2 == 0 else K, 9) + tx(160 + i * u, 56, 'çap', 14, A)
g += ln(335, 70, 335 + u * (math.pi - 3), 70, '#c0392b', 9) + tx(232, 108, 'çevre ≈ 3,14 × çap', 16)
f5 = sv(128, g)
# 6 yay
cx, cy = 110, 100
g = f'<circle cx="{cx}" cy="{cy}" r="80" fill="#fff" stroke="#a9d6de" stroke-width="4"/>'
p0, p1 = yon(cx, cy, 80, 90), yon(cx, cy, 80, -30)
g += f'<path d="M{p0[0]:.1f} {p0[1]:.1f}A80 80 0 0 1 {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="{A}" stroke-width="8" stroke-linecap="round"/>'
g += ln(cx, cy, *p0, KK) + ln(cx, cy, *p1, KK) + nk(cx, cy) + tx(cx + 24, cy - 8, '120°', 15)
g += tx(276, 80, '120 ÷ 360 = 1/3', 16) + tx(276, 110, 'yay: çemberin', 15, A) + tx(276, 132, 'üçte biri', 15, A)
f6 = sv(198, g)

SEK = [('1', f1, 'Kenarı 1 metre olan karenin 100 tane desimetrekareye ayrılması'),
       ('2', f2, 'Geniş açılı üçgende tabanın uzantısına inen yükseklik'),
       ('3', f3, 'Paralelkenarın bir ucundaki üçgen kesilip öbür uca kaydırılınca dikdörtgen oluşur'),
       ('4', f4, 'İki eş üçgenin birleşerek paralelkenar oluşturması'),
       ('5', f5, 'Çemberin çevresi açılınca yaklaşık 3,14 tane çap uzunluğu eder'),
       ('6', f6, '120 derecelik merkez açının gördüğü yay çemberin üçte biridir')]
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = br.new_page(device_scale_factor=3)
    olc = {}
    for n, s, _ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:6px;background:#fff">{s}</div></body>')
        e = pg.query_selector('#k')
        bb = e.bounding_box()
        olc[n] = (round(bb['width']), round(bb['height']))
        e.screenshot(path=f'{KOK}gorsel/{AD}-{n}.png')
    br.close()


def sek(n):
    alt = [s[2] for s in SEK if s[0] == n][0]
    w, h = olc[n]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{n}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:480px;height:auto;border-radius:12px" /></p>'


# ---------- yazı ----------
S = 'https://pdf.mustafaktoriyel.com'
OZ, TS = f'{AD}-konu-ozeti', f'{AD}-yeni-nesil-test'


def ex(n, soru, coz, son):
    return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'


Y = f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="6. sınıf alan ve çemberin uzunluğu konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Eğik duran bir paralelkenarın alanını nasıl bulursun? Bir tekerleği ip sarmadan nasıl ölçersin? Bu yazıda ikisini de şekillerle göreceksin. Veliler de çocuklarıyla birlikte okuyabilir. Önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Alan ve Çemberin Uzunluğu – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Alan ve Çemberin Uzunluğu – Yeni Nesil Test (PDF)</a></div>

<h2>Alan ölçme birimleri neden 100 kat büyür?</h2>
<p><strong>Alan</strong>, bir yüzeyin kapladığı yerdir. Kenarı 1 metre olan karenin alanı 1 <strong>metrekaredir (m²)</strong>. Kenar 10 desimetreye bölünürse 10 sırada 10’ar küçük kare oluşur.</p>
{sek('1')}
<p>Bu yüzden 1 m² = 100 dm², 1 dm² = 100 cm², 1 cm² = 100 mm² olur. Büyük yerler için <strong>kilometrekare (km²)</strong> kullanılır: 1 km² = 1 000 000 m². Arada dam² ve hm² basamakları da vardır.</p>

<h2>Yükseklik nedir?</h2>
<p><strong>Yükseklik</strong>, karşı köşeden ya da kenardan tabana dik inen doğru parçasıdır. “Dik” demek, tabanla 90° açı yapması demektir. Geniş açılı bir üçgende yükseklik şeklin dışında kalabilir; o zaman tabanı kesikli çizgiyle uzatırız.</p>
{sek('2')}

<h2>Paralelkenarın alanı</h2>
<p>Karşılıklı kenarları paralel olan dörtgene <strong>paralelkenar</strong> denir. Bir ucundaki üçgeni kesip öbür uca taşırsan dikdörtgen elde edersin. Parça eklemedin, atmadın; alan değişmedi.</p>
{sek('3')}
<p><strong>Alan = taban × tabana ait yükseklik.</strong> Eğik kenar bu çarpıma girmez.</p>

<h2>Üçgenin alanı</h2>
<p>İki eş üçgenden birini döndürüp ötekine eklersen bir paralelkenar oluşur. Bir üçgen bunun yarısıdır.</p>
{sek('4')}
<p><strong>Alan = (taban × yükseklik) ÷ 2.</strong> Karışık görünen bir şekli de üçgen, dikdörtgen ve paralelkenarlara ayırıp alanlarını toplayabilirsin.</p>

<h2>Pi sayısı ve çemberin uzunluğu</h2>
<p><strong>Çember</strong>, merkeze eşit uzaklıktaki noktaların oluşturduğu eğridir. Merkezden geçip iki noktasını birleştiren doğru parçası <strong>çap</strong>, çapın yarısı <strong>yarıçaptır (r)</strong>. Her çemberde çevreyi çapa bölersen aynı sayı çıkar: <strong>π (pi)</strong>.</p>
{sek('5')}
<p>Buradan <strong>Ç = π × çap = 2 × π × r</strong> bulunur. π’nin ondalık kısmı bitmez; sorularda 3; 3,14 ya da 22/7 alınır.</p>

<h2>Merkez açı ve yay uzunluğu</h2>
<p>Köşesi çemberin merkezinde olan açıya <strong>merkez açı</strong> denir. Açının çemberden ayırdığı parça ise <strong>yaydır</strong>. Bütün çember 360°’dir.</p>
{sek('6')}
<p>Yayın uzunluğu için önce bütün çemberin uzunluğunu bul, sonra merkez açının payını al.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>1 m² = 100 cm² sanmak. Doğrusu 10 000 cm²’dir.</li>
<li>Paralelkenarda tabanı eğik kenarla çarpmak.</li>
<li>Üçgenin alanında 2’ye bölmeyi unutmak.</li>
<li>π’yi çap yerine yarıçapla bir kez çarpmak.</li>
<li>Yarım dairenin çevresinde düz kenarı unutmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>
{ex(1, "Defne’nin odasının alanı 8,5 m², Kerem’in odasının alanı 90 000 cm²’dir. Hangi oda kaç m² daha büyüktür?", "Önce birimleri eşitle: 90 000 ÷ 10 000 = 9 m². 9 − 8,5 = 0,5.", "Kerem’in odası 0,5 m² daha büyüktür.")}
{ex(2, "Otoparkta bir araç yeri paralelkenar biçimindedir. Tabanı 2,5 m, bu tabana ait yüksekliği 5 m’dir. Alanı kaç m²’dir?", "Taban ile yükseklik çarpılır: 2,5 × 5 = 12,5.", "12,5 m²")}
{ex(3, "Alanları eşit iki üçgen bahçeden birinin tabanı 8 m, yüksekliği 9 m’dir. Ötekinin tabanı 12 m ise bu tabana ait yüksekliği kaç m’dir?", "İlk alan: (8 × 9) ÷ 2 = 36 m². İkincide taban × yükseklik 72 olmalı: 72 ÷ 12 = 6.", "6 m")}
{ex(4, "Bir ağaç gövdesinin çevresi 188,4 cm ölçülüyor. Gövdeyi daire biçiminde kabul edersek çapı kaç cm’dir? (π = 3,14)", "Çevreyi π’ye böleriz: 188,4 ÷ 3,14 = 60.", "60 cm")}
{ex(5, "Yuvarlak bir masanın çapı 60 cm’dir. Masanın kenarına yay biçiminde 45 cm’lik bant yapıştırılıyor. Bu yayı gören merkez açı kaç derecedir? (π = 3)", "Bütün çember 3 × 60 = 180 cm. Bant bunun 45/180 = 1/4’üdür. 360 ÷ 4 = 90.", "90°")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her sayfayı oku, “Sen dene” sorularını çöz.</li>
<li>Her alan sorusunda önce tabanı seç, sonra ona dik olan yüksekliği bul.</li>
<li>Evdeki bir bardağın çevresini iple ölç ve çapına böl.</li>
<li>20 soruluk testi 40 dakikada çöz, yanlışlarını kısa çözümlerden kontrol et.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Hangi π değerini kullanacağım?</h3>
<p>Soruda hangisi verildiyse onu kullan.</p>
<h3>Her üçgenin kaç yüksekliği vardır?</h3>
<p>Üç. Her kenar taban olabilir ve her tabana bir yükseklik aittir.</p>
<h3>Daire ile çember aynı şey mi?</h3>
<p>Hayır. Çember yalnız eğri çizgidir; daire bu çizgi ile içidir.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> dikdörtgenin alanı, paralel ve dik doğrular, açı ölçme, ondalık sayılarla çarpma ve bölme.</p>
"""
Y = Y.replace(' × ', '&nbsp;×&nbsp;').replace('π = ', 'π&nbsp;=&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html', 'w', encoding='utf-8').write(Y)
json.dump({"title": BASLIK, "adres_basligi": BASLIK.replace('ı', 'i').replace('İ', 'I').replace('π', 'pi'), "labels": ["6. Sınıf"],
           "content_dosya": f"blogger/yazilar/{AD}.html", "yayinla": True},
          open(f'{KOK}blogger/yeni/{AD}.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------- kapak: paralelkenar, çember ve yay ----------
o = cok([(14, 210), (60, 92), (60, 210)], AA, A) + cok([(60, 210), (60, 92), (190, 92), (144, 210)])
o += kes(60, 92, 60, 210) + dikim(60, 210) + tx(74, 158, 'h', 24, A, 'start') + tx(80, 240, 'taban', 20)
o += f'<circle cx="262" cy="92" r="68" fill="#fff" stroke="{K}" stroke-width="7"/>'
p0, p1 = yon(262, 92, 68, 0), yon(262, 92, 68, 120)
o += f'<path d="M{p0[0]:.1f} {p0[1]:.1f}A68 68 0 0 0 {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="{A}" stroke-width="10" stroke-linecap="round"/>'
o += ln(262, 92, *p0, KK, 3) + ln(262, 92, *p1, KK, 3) + nk(262, 92, 6) + tx(262, 134, 'π', 34, KK)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg', 'w', encoding='utf-8').write(f'<svg viewBox="0 0 350 252" width="420" height="302" font-family="R">{o}</svg>')
j = KOK + 'kaynak/gorsel/konular.json'
kayit = {"ad": AD, "etiket": "6. Sınıf · Matematik", "baslik": '<span style="display:block;font-size:76px;line-height:1">Alan ve<br>Çemberin<br>Uzunluğu</span>',
         "alt": "<b>Konu Özeti</b> + 20 Yeni Nesil Soru", "formul": "Ç = 2 × π × r", "tema": "lgs"}
with open('/home/claude/is/konular.lock', 'a') as kilit:
    fcntl.flock(kilit, fcntl.LOCK_EX)
    t = open(j, encoding='utf-8').read()
    if not any(k['ad'] == AD for k in json.loads(t)):
        t = t.rstrip()
        assert t.endswith(']')
        t = t[:-1].rstrip() + ',\n' + '\n'.join(' ' + l for l in json.dumps(kayit, ensure_ascii=False, indent=1).split('\n')) + '\n]\n'
        json.loads(t)
        open(j, 'w', encoding='utf-8').write(t)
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
