"""5. Sınıf İstatistiksel Araştırma Süreci: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-5-sinif-veri.py ; python3 araclar/gorsel.py 5-sinif-veri"""
import os, json, re, math, fcntl
from playwright.sync_api import sync_playwright
KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
AD = '5-sinif-veri'
ONIZ = '/home/claude/is/yazi/5-sinif-veri/'
os.makedirs(ONIZ, exist_ok=True)
BASLIK = '5. Sınıf İstatistik: Anket Sorusundan Grafiğe Veri Araştırması'
assert len(BASLIK) <= 65 and BASLIK.startswith('5. Sınıf')
K, KK, A, KOY, ACIK = '#007A91', '#00525F', '#d4eef2', '#1d2b30', '#a86400'
SARI, YES, KIRM, MAVI = '#f2b92c', '#5cbf7a', '#e5837a', '#6fa8dc'


def tx(x, y, m, b=15, r=KK, h='middle'):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'


def kut(x, y, w, h, f=A, s=K, r=8):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'


def ln(x1, y1, x2, y2, r=KK, w=1.6):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{r}" stroke-width="{w}" stroke-linecap="round"/>'


def dr(x, y, r, f, s=KK):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}" stroke="{s}" stroke-width="1.4"/>'


def sv(h, g):
    return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'


def dilim(cx, cy, r, a0, a1, renk):
    p = lambda a: (cx + r * math.sin(2 * math.pi * a), cy - r * math.cos(2 * math.pi * a))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return f'<path d="M{cx} {cy}L{x0:.2f} {y0:.2f}A{r} {r} 0 {int(a1 - a0 > .5)} 1 {x1:.2f} {y1:.2f}z" fill="{renk}" stroke="{KK}" stroke-width="1.6"/>'


def cetele(x, y, n):
    g = ''
    while n > 0:
        m = min(n, 5)
        g += ''.join(ln(x + i * 8, y, x + i * 8, y + 22, KK, 2.4) for i in range(min(m, 4)))
        if m == 5:
            g += ln(x - 4, y + 18, x + 28, y + 4, ACIK, 2.6)
        x += 42
        n -= 5
    return g


# 1 araştırma sorusu
g = ''
for i, (renk, ad, s1, s2, alt) in enumerate((('#fff3d6', '✓ Araştırma sorusu', 'Mahallemizdeki çocuklar', 'hangi kuruyemişi sever?', 'Cevaplar kişiden kişiye değişir.'),
                                             ('#fff', '✗ Araştırma sorusu değil', 'Satranç tahtasında', 'kaç kare vardır?', 'Tek bir doğru cevabı vardır.'))):
    y = 6 + i * 106
    g += kut(14, y, 332, 96, renk) + tx(180, y + 22, ad, 14, '#12894f' if i == 0 else '#c0392b') + tx(180, y + 45, s1, 17) + tx(180, y + 66, s2, 17) + tx(180, y + 86, alt, 12.5, '#4b6a72')
f1 = sv(214, g)
# 2 çetele
muze = [('Dinozor', 11), ('Uzay', 8), ('Deniz', 4)]
assert sum(n for _, n in muze) == 23
g = kut(8, 6, 344, 30, K, K, 4) + tx(60, 26, 'Salon', 14, '#fff') + tx(195, 26, 'Çetele', 14, '#fff') + tx(316, 26, 'Sayı', 14, '#fff')
for i, (ad, n) in enumerate(muze):
    y = 36 + i * 42
    g += kut(8, y, 344, 42, '#fff', '#85b4bd', 0) + tx(60, y + 27, ad) + cetele(130, y + 10, n) + tx(316, y + 28, str(n), 19, K)
f2 = sv(170, g)
# 3 nokta grafiği
zoo = [('Zürafa', 6, SARI), ('Aslan', 3, '#e99a55'), ('Penguen', 7, MAVI), ('Fil', 4, '#aab7bd')]
g = tx(180, 18, 'En çok merak edilen hayvan', 15)
for i, (ad, n, r) in enumerate(zoo):
    x = 54 + i * 84
    g += ''.join(dr(x, 176 - j * 21, 9, r) for j in range(n)) + tx(x, 212, ad, 14)
g += ln(14, 190, 346, 190, KOY, 2) + tx(180, 236, '1 nokta = 1 çocuk', 12.5, '#4b6a72')
f3 = sv(244, g)
# 4 sütun grafiği
cicek = [('Lale', 12, KIRM), ('Papatya', 18, SARI), ('Gül', 9, '#e88fb4'), ('Sümbül', 6, '#a58bd0')]
Y = lambda v: 200 - v * 8
g = tx(8, 18, 'Dikilen çiçek sayısı', 14, KK, 'start')
for v in range(0, 22, 3):
    g += ln(40, Y(v), 354, Y(v), '#bcdde3', 1) + tx(32, Y(v) + 5, str(v), 12, KOY, 'end')
for i, (ad, n, r) in enumerate(cicek):
    x = 56 + i * 76
    g += kut(x, Y(n), 48, 200 - Y(n), r, KK, 2) + tx(x + 24, 220, ad, 13)
g += ln(40, 200, 354, 200, KOY, 2) + ln(40, 28, 40, 200, KOY, 2)
f4 = sv(230, g)
# 5 daire grafiği
tatil = [('Deniz', 18, MAVI), ('Kamp', 9, YES), ('Köy', 9, SARI)]
assert sum(n for _, n, _ in tatil) == 36 and 18 * 2 == 36 and 9 * 4 == 36
g, a = tx(180, 18, '36 çocuğun tatil isteği', 15), 0
for ad, n, r in tatil:
    b = a + n / 36
    m = math.pi * (a + b)
    g += dilim(125, 125, 92, a, b, r) + tx(125 + 55 * math.sin(m), 125 - 55 * math.cos(m) + 6, str(n), 18)
    a = b
for i, (ad, n, r) in enumerate(tatil):
    g += kut(236, 76 + i * 40, 22, 22, r, KK, 4) + tx(266, 93 + i * 40, ad, 16, KK, 'start')
f5 = sv(226, g)


# 6 eşit olmayan aralık
def eksen(x0, degerler, baslik, renk):
    g = kut(x0, 6, 168, 210, '#fff', renk, 10) + tx(x0 + 84, 28, baslik, 13, renk)
    for i, v in enumerate(degerler):
        y = 184 - i * 45
        g += ln(x0 + 40, y, x0 + 158, y, '#bcdde3', 1) + tx(x0 + 32, y + 5, str(v), 13, KOY, 'end')

    def yk(v):
        for i in range(len(degerler) - 1):
            a, b = degerler[i], degerler[i + 1]
            if a <= v <= b:
                return 184 - (i + (v - a) / (b - a)) * 45
    for i, (ad, v, r) in enumerate((('Ece', 10, A), ('Can', 30, SARI))):
        x = x0 + 56 + i * 56
        g += kut(x, yk(v), 34, 184 - yk(v), r, KK, 2) + tx(x + 17, 203, ad, 13)
    return g + ln(x0 + 40, 184, x0 + 158, 184, KOY, 2)


f6 = sv(222, eksen(6, [0, 5, 10, 30], '✗ Aralıklar farklı', '#c0392b') + eksen(186, [0, 10, 20, 30], '✓ Aralıklar eşit', '#12894f'))

SEK = [('1', f1, 'Araştırma sorusu olan ve olmayan iki soru'),
       ('2', f2, 'Müzede en beğenilen salon için çetele ve sıklık tablosu'),
       ('3', f3, 'En çok merak edilen hayvanları gösteren nokta grafiği'),
       ('4', f4, 'Bahçeye dikilen çiçek sayılarını gösteren sütun grafiği'),
       ('5', f5, '36 çocuğun tatil isteğini gösteren daire grafiği'),
       ('6', f6, 'Aynı veri, farklı aralıklı ve eşit aralıklı iki sütun grafiği')]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(device_scale_factor=3)
    olc = {}
    for a, s, _ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:6px;background:#fff">{s}</div></body>')
        e = pg.query_selector('#k')
        bb = e.bounding_box()
        olc[a] = (round(bb['width']), round(bb['height']))
        e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()


def sek(a):
    alt = [s[2] for s in SEK if s[0] == a][0]
    w, h = olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:480px;height:auto;border-radius:12px" /></p>'


S = 'https://pdf.mustafaktoriyel.com'
OZ, TS = f'{AD}-konu-ozeti', f'{AD}-yeni-nesil-test'


def ex(n, soru, coz, son):
    return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'


zd = {a: n for a, n, _ in zoo}
cd = {a: n for a, n, _ in cicek}
assert sum(zd.values()) == 20 and sum(cd.values()) == 45
assert (3 * 5 + 2) - (2 * 5 + 4) == 3 and cd['Lale'] // 3 == 4 and 10 // 2 == 5
Y_ = f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="5. sınıf istatistiksel araştırma konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Merak ettiğin bir şeyi öğrenmek için soru sorar, cevapları toplar, sayar ve grafikle gösterirsin. Buna istatistiksel araştırma denir. Aşağıda adımları sırayla anlatıyorum; sonunda üç çözümlü örnek var. Velin de seninle okuyabilir.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">İstatistiksel Araştırma – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">İstatistiksel Araştırma – Yeni Nesil Test (PDF)</a></div>

<h2>Araştırma sorusu nasıl olur?</h2>
<p><strong>Araştırma sorusunu cevaplamak için veri toplarsın.</strong> Veri, topladığın cevaplardır. Cevaplar kişiden kişiye ya da durumdan duruma değişir.</p>
{sek('1')}
<p>Cevaplar renk, oyun, hayvan gibi grup adlarıysa buna <strong>kategorik veri</strong> denir.</p>

<h2>Veriyi nasıl toplarsın?</h2>
<p><strong>Ankette</strong> soru sorar, cevabı yazarsın. <strong>Gözlemde</strong> ise bakar ve sayarsın. İyi bir anket sorusu açıktır ve kimseyi bir cevaba itmez. “Yaz en güzel mevsim, değil mi?” yerine “En sevdiğin mevsim hangisi?” diye sor. Seçeneklerin sonuna “Diğer” eklemeyi unutma.</p>

<h2>Çetele ve sıklık tablosu</h2>
<p>Her cevap için bir çizgi çekersin. Beşinci çizgi, ilk dört çizgiyi keser. Böylece beşer beşer sayarsın. Bir gruptaki cevap sayısına o grubun <strong>sıklık değeri</strong> denir.</p>
{sek('2')}

<h2>Nokta grafiği</h2>
<p>Her cevap bir noktadır. Noktaları kendi grubunun üstüne, eşit aralıkla dizersin. Az sayıda veriyi tek tek görmek için çok kullanışlıdır.</p>
{sek('3')}

<h2>Sütun grafiği</h2>
<p>Her grubun bir sütunu vardır ve sütunun boyu sayıyı gösterir. Grupları yan yana karşılaştırmak kolaydır. Grafiğin adını, iki ekseni ve sayı aralığını kontrol et. Aşağıda her aralık 3 çiçektir.</p>
{sek('4')}

<h2>Daire grafiği</h2>
<p>Dairenin tamamı grubun tamamıdır, dilimler ise parçalarıdır. Yarım dilim grubun yarısını, çeyrek dilim dörtte birini gösterir.</p>
{sek('5')}
<p>36 çocuğun yarısı 18’dir ve denizi seçmiştir. Kampı seçenler ile köyü seçenler birer çeyrektir.</p>

<h2>Grafiği yorumlarken neye bakmalısın?</h2>
<p>En çok ve en az olan grubu, eşit olan grupları ve farkları bul. Sonra grafiğin seni yanıltıp yanıltmadığına bak. Aşağıda Ece 10, Can 30 kitap okumuştur.</p>
{sek('6')}
<p>Soldaki grafikte sayı aralıkları eşit değildir. Bu yüzden Can’ın sütunu, Ece’ninkinin yalnız bir buçuk katı görünür. Oysa Can, Ece’nin 3 katı kadar kitap okumuştur. Sağdaki grafik bunu doğru gösterir.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Tek kişiye sorulan soruyu araştırma sorusu sanmak.</li>
<li>Kesen beşinci çizgiyi saymayı unutmak.</li>
<li>Sütun grafiğinde her aralığı 1 saymak.</li>
<li>Daire grafiğindeki çeyrek dilimi her zaman aynı kişi sayısı sanmak.</li>
<li>Birkaç arkadaşına sorup bütün okul için karar vermek.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1, "Sınıf kitaplığına ad seçiliyor. “Pusula” için 3 beşlik ve 2 tek çizgi, “Yelken” için 2 beşlik ve 4 tek çizgi çekilmiştir. Hangi ad kaç oy öndedir?", "Pusula 3 × 5 + 2 = 17, Yelken 2 × 5 + 4 = 14 oy almıştır. 17 − 14 = 3 olur.", "Pusula, 3 oy öndedir")}
{ex(2, "Çiçek grafiğindeki laleler, her saksıya 3 tane olacak biçimde dikilecektir. Kaç saksı gerekir?", "Grafikte 12 lale vardır. 12 ÷ 3 = 4 olur.", "4 saksı")}
{ex(3, "Bir daire grafiğinde dairenin yarısı kayağı seçen 10 çocuğu gösteriyor. Kalan yarı, paten ve kızak için iki eş dilime ayrılmıştır. Pateni kaç çocuk seçmiştir?", "Paten ve kızağı seçenler birlikte 10 çocuktur. 10 ÷ 2 = 5 olur.", "5 çocuk")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetindeki kutuları oku, “Sen dene” sorularını çöz.</li>
<li>Evde küçük bir anket yap, çetele ve grafik çiz.</li>
<li>20 soruluk testi 40 dakikada çözmeyi dene.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Hangi grafiği seçmeliyim?</h3>
<p>Cevapları tek tek göstermek istiyorsan nokta grafiği, grupları karşılaştırmak istiyorsan sütun grafiği, bütünün parçalarını göstermek istiyorsan daire grafiği uygundur.</p>
<h3>Sıklık değeri ne demektir?</h3>
<p>Bir cevabın kaç kez verildiğini gösteren sayıdır.</p>
<h3>Anketi kimlere yapmalıyım?</h3>
<p>Öğrenmek istediğin grubu iyi temsil eden kişilere. Okulun tamamı hakkında konuşacaksan her sınıftan öğrenciye sor.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> doğal sayılarda dört işlem, ritmik sayma, yarım ve çeyrek.</p>
"""
assert 'LGS' not in Y_ and '8. Sınıf' not in Y_
open(f'{KOK}blogger/yazilar/{AD}.html', 'w', encoding='utf-8').write(Y_)
json.dump({"title": BASLIK, "adres_basligi": BASLIK.replace('ı', 'i').replace('İ', 'I'), "labels": ["5. Sınıf"], "content_dosya": f"blogger/yazilar/{AD}.html", "yayinla": True},
          open(f'{KOK}blogger/yeni/{AD}.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------- kapak: nokta, sütun ve daire grafiği ----------
o = ''
for i, (n, r) in enumerate(((5, SARI), (3, MAVI), (4, YES))):
    o += ''.join(dr(28 + i * 30, 196 - j * 27, 12, r) for j in range(n))
o += ln(10, 214, 106, 214, KK, 3.5)
for i, (h, r) in enumerate(((80, KIRM), (140, K), (108, SARI))):
    o += kut(130 + i * 30, 212 - h, 24, h, r, KK, 3)
o += ln(122, 214, 224, 214, KK, 3.5)
a = 0
for f, r in ((.5, K), (.25, SARI), (.25, KIRM)):
    o += dilim(292, 160, 54, a, a + f, r)
    a += f
o += tx(175, 40, 'sor · topla · göster', 24, KK)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg', 'w', encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j = KOK + 'kaynak/gorsel/konular.json'
kayit = {"ad": AD, "etiket": "5. Sınıf · Matematik", "baslik": "İstatistiksel Araştırma", "alt": "<b>Konu Özeti</b> + 20 Yeni Nesil Soru",
         "formul": "anket → tablo → grafik", "tema": "lgs"}
with open('/home/claude/is/konular.lock', 'w') as kilit:
    fcntl.flock(kilit, fcntl.LOCK_EX)
    L = json.load(open(j, encoding='utf-8'))
    if not any(k['ad'] == AD for k in L):
        t = open(j, encoding='utf-8').read().rstrip()
        assert t.endswith(']')
        open(j, 'w', encoding='utf-8').write(t[:-1].rstrip() + ',\n' + '\n'.join(' ' + l for l in json.dumps(kayit, ensure_ascii=False, indent=1).split('\n')) + '\n]\n')
    json.load(open(j, encoding='utf-8'))
print(len(re.sub('<[^>]+>', ' ', Y_).split()), 'sözcük', olc)

# ---------- önizleme (400 px) ----------
P = Y_.replace(S + '/gorsel/', 'file://' + KOK + 'gorsel/').replace(' loading="lazy"', '')
P = re.sub(r'<div class="mf-pdf" data-pdf="[^"]+"><a[^>]*>(.*?)</a></div>', r'<div style="border:2px dashed #007A91;border-radius:10px;padding:14px;margin:10px 0;text-align:center;color:#00525F;font-size:13px">PDF görüntüleyici: \1</div>', P)
open(ONIZ + 'onizleme.html', 'w', encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px;line-height:1.3">{BASLIK}</h1>{P}</body>')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={'width': 400, 'height': 860}, device_scale_factor=1.5)
    pg.goto('file://' + ONIZ + 'onizleme.html')
    pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ + 'onizleme.png', full_page=True)
    print('genişlik', pg.evaluate('document.documentElement.scrollWidth'))
    b.close()
