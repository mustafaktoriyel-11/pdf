"""5. Sınıf Geometrik Şekiller: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-5-sinif-geometrik-sekiller.py ;
flock /home/claude/is/gorsel.lock python3 araclar/gorsel.py 5-sinif-geometrik-sekiller"""
import os, json, re, math, fcntl
from playwright.sync_api import sync_playwright
KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
AD = '5-sinif-geometrik-sekiller'
ONIZ = '/home/claude/is/yazi/5-sinif-geometrik-sekiller/'
os.makedirs(ONIZ, exist_ok=True)
BASLIK = '5. Sınıf Geometrik Şekiller: Işından Üçgene Kolay Anlatım'
assert len(BASLIK) <= 65 and BASLIK.startswith('5. Sınıf')
K, KK, A, KOY, DOL, AA = '#007A91', '#00525F', '#a86400', '#1d2b30', '#d4eef2', '#ffe6a8'

# ---------- sayısal ifadelerin denetimi ----------
assert (90 - 20) / 2 == 35 and 35 + 55 == 90 and 55 - 35 == 20
assert (180 - 100) / 2 == 40 and (180 - 90) / 2 == 45
assert 2 * 11 == 22 and 180 - 72 == 108 and 180 - 80 - 45 == 55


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


# 1 doğru, ışın, doğru parçası
g = ''
for i, (ad, sol, sag) in enumerate((('doğru', True, True), ('ışın', False, True), ('doğru parçası', False, False))):
    y = 34 + i * 58
    x1, x2 = (30 if sol else 90), (330 if sag else 270)
    g += ln(x1, y, x2, y, K, 3.4)
    g += ok(20, y, 180, K, 15) if sol else nk(x1, y, 7)
    g += ok(340, y, 0, K, 15) if sag else nk(x2, y, 7)
    g += nk(90, y, 5) + nk(270, y, 5) + tx(90, y - 12, 'E') + tx(270, y - 12, 'F') + tx(180, y - 10, ad, 15, A)
f1 = sv(166, g)
# 2 açı türleri: yelpaze
g = ''
for i, (a, ad) in enumerate(((40, 'dar'), (90, 'dik'), (140, 'geniş'))):
    x = 60 + i * 120
    cx = x - (22 if a < 90 else 8 if a == 90 else 8)
    if a == 90:
        g += f'<path d="M{cx + 18} 100V82H{cx}V100Z" fill="{AA}" stroke="{A}" stroke-width="1.8"/>'
    else:
        g += dilim(cx, 100, 30, 0, a, AA, A)
    for t in (0, a):
        g += ln(cx, 100, *yon(cx, 100, 56, t)) + ok(*yon(cx, 100, 62, t), t)
    g += nk(cx, 100) + tx(x, 128, f'{a}°: {ad} açı', 14)
f2 = sv(138, g)
# 3 tümler ve bütünler
g = dilim(30, 130, 62, 0, 25) + dilim(30, 130, 62, 25, 90, AA, A)
for t in (0, 25, 90):
    g += ln(30, 130, *yon(30, 130, 110, t))
g += tx(*yon(30, 130, 84, 11), '25°', 15) + tx(*yon(30, 130, 82, 58), '65°', 15, A) + tx(85, 158, 'toplam 90°', 14)
g += dilim(270, 130, 48, 0, 125, DOL) + dilim(270, 130, 48, 125, 180, AA, A) + ln(190, 130, 350, 130) + ln(270, 130, *yon(270, 130, 96, 125))
g += tx(302, 70, '125°', 15) + tx(203, 112, '55°', 15, A) + tx(270, 158, 'toplam 180°', 14) + nk(270, 130) + nk(30, 130)
f3 = sv(170, g)
# 4 kesişen yollar
cx, cy = 180, 90
g = dilim(cx, cy, 34, 0, 72, AA, A) + dilim(cx, cy, 34, 180, 252, AA, A) + dilim(cx, cy, 28, 72, 180) + dilim(cx, cy, 28, 252, 360)
g += ln(30, cy, 330, cy) + ln(*yon(cx, cy, 82, 72), *yon(cx, cy, 82, 252)) + nk(cx, cy)
g += tx(226, 60, '72°', 16, A) + tx(134, 130, '72°', 16, A) + tx(128, 62, '108°', 16) + tx(234, 130, '108°', 16)
f4 = sv(180, g)
# 5 çokgen ve köşegenler
ps = [yon(95, 92, 72, 90 + i * 72) for i in range(5)]
g = cok(ps)
for j in (2, 3):
    g += f'<line x1="{ps[0][0]:.1f}" y1="{ps[0][1]:.1f}" x2="{ps[j][0]:.1f}" y2="{ps[j][1]:.1f}" stroke="{A}" stroke-width="2.6" stroke-dasharray="6 5"/>'
g += ''.join(nk(*p) for p in ps) + tx(95, 178, 'beşgende köşegenler', 13)
qs = [(212, 40), (338, 24), (316, 148), (232, 122)]
g += cok(qs, AA, A) + ln(*qs[0], *qs[2], K, 2.6) + ''.join(nk(*p) for p in qs) + tx(272, 178, 'dörtgende bir köşegen', 13)
f5 = sv(188, g)
# 6 üçgen açıları
def ucg(al, be, x0=50, w=260, y0=150):
    t1, t2 = math.tan(math.radians(al)), math.tan(math.radians(be))
    x = w * t2 / (t1 + t2)
    return (x0, y0), (x0 + w, y0), (x0 + x, y0 - x * t1)


a, b, c = ucg(30, 60, 40, 280)
ymin = c[1]
a, b, c = [(x, y - ymin + 30) for x, y in (a, b, c)]
g = cok([a, b, c], '#ecf9fb') + dilim(*a, 34, 0, 30, AA, A) + dilim(*b, 30, 120, 180, AA, A)
g += tx(a[0] + 58, a[1] - 10, '30°', 16) + tx(b[0] - 36, b[1] - 22, '?', 22, A) + tx(c[0], c[1] + 40, '?', 22, A) + tx(c[0], c[1] - 10, 'P', 16)
g += tx(a[0] - 14, a[1] + 5, 'R', 16) + tx(b[0] + 14, b[1] + 5, 'S', 16)
assert 2 * 30 == 60 and 180 - 30 - 60 == 90 and 360 / 8 == 45
f6 = sv(int(a[1] + 20), g)

SEK = [('1', f1, 'E ve F noktalarıyla çizilmiş doğru, ışın ve doğru parçası'),
       ('2', f2, '40 derecelik dar açı, 90 derecelik dik açı ve 140 derecelik geniş açı'),
       ('3', f3, '25 ile 65 derecelik tümler açılar ve 125 ile 55 derecelik bütünler açılar'),
       ('4', f4, 'Kesişen iki doğrunun oluşturduğu 72 ve 108 derecelik açılar'),
       ('5', f5, 'Beşgende kesikli çizilmiş köşegenler ve dörtgende bir köşegen'),
       ('6', f6, 'R açısı 30 derece olan PRS üçgeni')]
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


Y = f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="5. sınıf geometrik şekiller konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Defterinin kenarı, saatin kolları, bisikletin tekeri… Hepsinin içinde geometrik şekiller var. Bu yazıda onları tek tek tanıyacaksın. Veliler de çocuklarıyla birlikte okuyabilir. Önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Geometrik Şekiller – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Geometrik Şekiller – Yeni Nesil Test (PDF)</a></div>

<h2>Nokta, doğru, ışın ve doğru parçası</h2>
<p><strong>Nokta</strong> bir yeri gösterir ve büyük harfle adlandırılır. <strong>Doğru</strong> iki yöne de hiç bitmeden uzar. <strong>Işın</strong> bir noktadan başlar ve tek yöne uzar. <strong>Doğru parçası</strong> ise iki ucu olan kısımdır; boyunu cetvelle ölçebilirsin.</p>
{sek('1')}
<p>Gösterimde köşeli ayraç “uç burada” demektir. [EF] doğru parçasıdır. [EF ışını E noktasından başlar ve F’den geçer. Doğruyu ise EF harflerinin üstüne iki uçlu ok koyarak gösteririz.</p>

<h2>Paralel, kesişen ve dik doğrular</h2>
<p>Hiç kesişmeyen ve aralarındaki uzaklık değişmeyen iki doğru <strong>paraleldir</strong>. Ortak tek noktası olan doğrular <strong>kesişir</strong>. Üst üste duran doğrular <strong>çakışıktır</strong>. Kesiştikleri yerde 90° oluşuyorsa doğrular <strong>diktir</strong>. Bir doğrunun dışındaki noktadan o doğruya yalnız bir dikme çizilir. Bunun için gönye kullanılır.</p>

<h2>Çember ve daire</h2>
<p><strong>Çember</strong> yalnız yuvarlak çizgidir. <strong>Daire</strong> bu çizgi ile içinin tamamıdır. Merkezden çembere giden doğru parçasına <strong>yarıçap</strong> denir. Merkezden geçip çemberin iki noktasını birleştiren doğru parçası <strong>çaptır</strong>. Çapın uzunluğu, yarıçapın iki katıdır.</p>

<h2>Açı ve açı türleri</h2>
<p>Aynı noktadan çıkan iki ışın bir <strong>açı</strong> oluşturur. Ortak nokta köşe, ışınlar ise kollardır. Açıyı <strong>açıölçerle</strong> ölçeriz. Merkezi köşeye koy, bir kolu 0 çizgisine getir ve o 0’dan başlayan sayıları oku.</p>
{sek('2')}
<p>90°’den küçük açılar dar, 90° olan dik, 90° ile 180° arasındakiler geniştir. 180°’lik açıya doğru açı, 360°’lik açıya tam açı denir.</p>

<h2>Komşu, tümler ve bütünler açılar</h2>
<p><strong>Komşu açıların</strong> köşesi ve bir kolu ortaktır, içleri üst üste gelmez. Toplamı 90° olan iki açı <strong>tümler</strong>, toplamı 180° olan iki açı <strong>bütünler</strong> açılardır.</p>
{sek('3')}

<h2>Kesişen doğrular ve ters açılar</h2>
<p>İki doğru kesişince dört açı oluşur. Karşı karşıya duran açılar <strong>ters açılardır</strong> ve eşittir. Yan yana duran iki açının toplamı 180°’dir.</p>
{sek('4')}
<p>İki ya da daha çok doğruyu farklı noktalarda kesen doğruya <strong>kesen</strong> denir.</p>

<h2>Çokgenler</h2>
<p>Doğru parçalarıyla çizilen kapalı şekle <strong>çokgen</strong> denir. Komşu olmayan iki köşeyi birleştiren doğru parçası <strong>köşegendir</strong>. Bütün kenarları ve bütün iç açıları eşit olan çokgen <strong>düzgün çokgendir</strong>.</p>
{sek('5')}

<h2>Üçgende açılar ve üçgen çizimi</h2>
<p>Her üçgenin iç açıları toplamı <strong>180°</strong>’dir. Üçgenin köşelerini koparıp yan yana koyarsan düz bir çizgi oluştuğunu görürsün.</p>
{sek('6')}
<p>Yukarıdaki PRS üçgeninde R açısı 30°’dir. S açısı bunun 2 katı, yani 60°’dir. P açısı 180 − 30 − 60 = <strong>90°</strong> olur. Açıların üçü de 90°’den küçükse üçgen dar açılıdır. Bir açısı 90° ise dik açılı, 90°’den büyükse geniş açılıdır.</p>
<p>Pergel de üçgen çizer: Bir doğru parçasının iki ucundan yay çizip kesiştikleri noktayı uçlarla birleştirirsin. Üç kenar eşitse <strong>eşkenar</strong>, iki kenar eşitse <strong>ikizkenar</strong>, üç kenar farklıysa <strong>çeşitkenar</strong> üçgen olur. İkizkenar üçgende eşit kenarların karşısındaki açılar eşittir. Eşkenar üçgenin her açısı 60°’dir.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>[EF ile [FE’yi aynı ışın sanmak.</li>
<li>Açıölçerde yanlış sıradaki sayıları okumak.</li>
<li>Kollar uzun çizilince açıyı büyümüş sanmak.</li>
<li>Tümler (90°) ile bütünleri (180°) karıştırmak.</li>
<li>Çap ile yarıçapı birbirinin yerine kullanmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1, "Tümler iki açıdan biri öbüründen 20° büyüktür. Açılar kaç derecedir?", "Toplam 90°’dir. Fazlalık olan 20°’yi ayır: 90 − 20 = 70. Kalanı iki eşit parçaya böl: 70 ÷ 2 = 35. Büyük açı 35 + 20 = 55 olur.", "35° ve 55°")}
{ex(2, "O merkezli çemberin yarıçapı 6 cm’dir. Çemberin üstündeki A ve B noktaları için |AB| = 6 cm’dir. OAB üçgeninin açıları kaçar derecedir?", "[OA] ve [OB] yarıçaptır, ikisi de 6 cm’dir. [AB] de 6 cm’dir. Üç kenar eşit olduğu için üçgen eşkenardır.", "60°, 60° ve 60°")}
{ex(3, "Yuvarlak bir pasta, merkezinden kesilerek 8 eş dilime ayrılıyor. Bir dilimin merkezdeki açısı kaç derecedir, türü nedir?", "Merkezin çevresi bir tam açıdır: 360°. Bunu 8 eş parçaya böl: 360 ÷ 8 = 45.", "45°, dar açı")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her sayfayı oku, “Sen dene” sorularını çöz.</li>
<li>Cetvel, pergel, gönye ve açıölçerini yanında tut; şekilleri kendin çiz.</li>
<li>20 soruluk testi 40 dakikada çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Doğrunun uzunluğu ölçülür mü?</h3>
<p>Hayır. Doğru iki yöne sonsuza gider. Yalnız doğru parçasının uzunluğu ölçülür.</p>
<h3>Her kare düzgün çokgen midir?</h3>
<p>Evet. Karenin dört kenarı eşit, dört açısı da 90°’dir.</p>
<h3>Bir üçgende iki dik açı olabilir mi?</h3>
<p>Hayır. İki dik açı 180° eder ve üçüncü açıya hiç derece kalmaz.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> cetvelle uzunluk ölçme, üçgen, kare ve dikdörtgeni tanıma, toplama ve çıkarma.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html', 'w', encoding='utf-8').write(Y)
json.dump({"title": BASLIK, "adres_basligi": BASLIK.replace('ı', 'i').replace('İ', 'I'), "labels": ["5. Sınıf"],
           "content_dosya": f"blogger/yazilar/{AD}.html", "yayinla": True},
          open(f'{KOK}blogger/yeni/{AD}.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------- kapak: açıölçer, üçgen, çember ----------
o = dilim(92, 150, 82, 0, 180, DOL, KK)
for t in range(0, 181, 15):
    o += ln(*yon(92, 150, 82, t), *yon(92, 150, 71 if t % 45 == 0 else 75, t), KK, 2)
o += dilim(92, 150, 34, 0, 60, AA, A) + ln(92, 150, 200, 150, KOY, 4) + ln(92, 150, *yon(92, 150, 108, 60), KOY, 4) + nk(92, 150, 7)
o += tx(146, 134, '60°', 22, A)
o += f'<circle cx="274" cy="68" r="52" fill="none" stroke="{K}" stroke-width="6"/>' + ln(274, 68, *yon(274, 68, 52, 40), A, 4) + nk(274, 68, 7)
o += cok([(214, 234), (316, 234), (265, 234 - 51 * math.sqrt(3))], AA, A)
o += cok([(20, 234), (20, 180), (110, 234)], '#4fb3c4', KK) + ln(20, 222, 32, 222, KK, 3) + ln(32, 222, 32, 234, KK, 3)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg', 'w', encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j = KOK + 'kaynak/gorsel/konular.json'
kayit = {"ad": AD, "etiket": "5. Sınıf · Matematik", "baslik": "Geometrik Şekiller",
         "alt": "<b>Konu Özeti</b> + 20 Yeni Nesil Soru", "formul": "Üçgenin açıları: 180°", "tema": "lgs"}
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
