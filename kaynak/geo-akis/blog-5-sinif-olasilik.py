"""5. Sınıf Veriden Olasılığa: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-5-sinif-olasilik.py ; python3 araclar/gorsel.py 5-sinif-olasilik"""
import os, json, re, math, fcntl
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
AD = '5-sinif-olasilik'
ONIZ = '/home/claude/is/yazi/5-sinif-olasilik/'
os.makedirs(ONIZ, exist_ok=True)
BASLIK = '5. Sınıf Veriden Olasılığa: İmkânsızdan Kesine'
assert len(BASLIK) <= 65 and BASLIK.startswith('5. Sınıf')
K, KK, A, KOY = '#007A91', '#00525F', '#d4eef2', '#1d2b30'


# ---------- şekiller ----------
def tx(x, y, m, b=17, r=KK, h='middle'):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'


def kut(x, y, w, h, f=A, s=K, r=8):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.8"/>'


def ln(x1, y1, x2, y2, r=KK, w=1.8):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{r}" stroke-width="{w}" stroke-linecap="round"/>'


def daire(x, y, r, f, s=KK, w=1.8):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'


def sv(h, g):
    return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'


# 1 mevsim kartları: olası durum ve olay
MEVSIM = ['ilkbahar', 'yaz', 'sonbahar', 'kış']
olay = [m for m in MEVSIM if 'bahar' in m]
assert len(MEVSIM) == 4 and olay == ['ilkbahar', 'sonbahar']
g = tx(180, 20, '4 olası durum', 15)
for i, m in enumerate(MEVSIM):
    x = 4 + i * 89
    g += kut(x, 32, 85, 96, '#ffe6a8' if m in olay else '#fff', '#a86400' if m in olay else K)
    cx = x + 42.5
    if m == 'yaz':
        g += daire(cx, 68, 13, '#f2c230') + ''.join(ln(cx + 18 * math.cos(t * math.pi / 4), 68 + 18 * math.sin(t * math.pi / 4),
                                                   cx + 25 * math.cos(t * math.pi / 4), 68 + 25 * math.sin(t * math.pi / 4), '#a86400', 2.6) for t in range(8))
    elif m == 'ilkbahar':
        g += ''.join(daire(cx + 13 * math.cos(t * 2 * math.pi / 5), 66 + 13 * math.sin(t * 2 * math.pi / 5), 9, '#f3a9c9', '#b4527f', 1) for t in range(5)) + daire(cx, 66, 7, '#f2c230')
    elif m == 'sonbahar':
        g += f'<path d="M{cx} 44C{cx+26} 58 {cx+20} 84 {cx} 92C{cx-20} 84 {cx-26} 58 {cx} 44Z" fill="#e2893a" stroke="#8a4b10" stroke-width="1.8"/>' + ln(cx, 54, cx, 100, '#8a4b10', 2)
    else:
        g += ''.join(ln(cx - 22 * math.cos(t * math.pi / 3), 68 - 22 * math.sin(t * math.pi / 3), cx + 22 * math.cos(t * math.pi / 3), 68 + 22 * math.sin(t * math.pi / 3), '#3d7fd6', 3.4) for t in range(3))
    g += tx(cx, 120, m, 13)
g += tx(180, 154, 'Olay: adında “bahar” geçen mevsim', 14, '#6b4a00')
f1 = sv(166, g)

# 2 dikey spektrum: 10 koltuklu sıra (dolu koltuk sayısı artar)
def koltuk(x, y, dolu):
    f = '#8a5cc2' if dolu else '#fff'
    g = kut(x + 3, y, 16, 17, f, '#444', 4) + kut(x, y + 17, 22, 8, f, '#444', 3)
    g += ln(x + 4, y + 25, x + 4, y + 31, '#444', 2) + ln(x + 18, y + 25, x + 18, y + 31, '#444', 2)
    return g + (daire(x + 11, y - 1, 7, '#f6d2b0', '#8a5a34', 1.4) if dolu else '')


g = ln(70, 44, 70, 404, K, 10)
SATIR = [(F(1), 'kesin', 10), (F(9, 10), 'çok olasılıklı', 9), (F(1, 2), 'yarı yarıya', 5), (F(1, 10), 'az olasılıklı', 1), (F(0), 'imkânsız', 0)]
ys = [44, 134, 224, 314, 404]
for (t, ad, n), y in zip(SATIR, ys):
    g += daire(70, y, 10, '#fff', KK, 3) + tx(90, y + 5, ad, 14, KK, 'start')
    assert F(n, 10) == t
    g += ''.join(koltuk(208 + (i % 5) * 28, y - 35 + (i // 5) * 41, i < n) for i in range(10))
g += tx(44, 49, '1', 17, '#a86400') + tx(44, 229, '½', 19, '#a86400') + tx(44, 409, '0', 17, '#a86400')
g += tx(274, 456, 'seçilen koltuk dolu', 12.5, '#4b6a72')
f2 = sv(466, g)

# 3 aynı yerin üç adı: onluk şerit
assert F(4, 10) == F(40, 100) == F('0.4')
g = ''.join(kut(10 + i * 34, 10, 34, 46, K if i < 4 else '#fff', KK, 0) for i in range(10))
for i, m in enumerate(['4/10', '0,4', '%40']):
    g += kut(20 + i * 115, 74, 90, 42) + tx(65 + i * 115, 102, m, 20)
g += tx(122, 102, '=', 18) + tx(237, 102, '=', 18)
f3 = sv(126, g)

# 4 bileklik: 4 turuncu, 3 mavi, 1 yeşil boncuk
DIZI = 'TMTYTMTM'
assert {c: DIZI.count(c) for c in 'TMY'} == {'T': 4, 'M': 3, 'Y': 1}
RENK = {'T': '#f08a2c', 'M': '#3d7fd6', 'Y': '#2f9e62'}
g = daire(120, 100, 70, 'none', '#8a9aa0', 3)
g += ''.join(daire(120 + 70 * math.cos(i * math.pi / 4), 100 + 70 * math.sin(i * math.pi / 4), 22, RENK[c], '#333', 1.4) for i, c in enumerate(DIZI))
for i, (c, m) in enumerate((('T', '4 turuncu'), ('M', '3 mavi'), ('Y', '1 yeşil'))):
    g += daire(240, 64 + i * 36, 11, RENK[c], '#333', 1.2) + tx(260, 70 + i * 36, m, 15, KK, 'start')
f4 = sv(200, g)


# 5 adil oyun: iki avuç
def avuc(cx, tas):
    g = f'<path d="M{cx-52} 70q0 -42 26 -44q8 -18 26 -8q18 -10 28 8q26 4 24 44q-2 38 -52 40q-50 -2 -52 -40z" fill="#f6d2b0" stroke="#8a5a34" stroke-width="2"/>'
    g += ''.join(ln(cx + d, 30, cx + d, 56, '#8a5a34', 2) for d in (-22, 2, 26))
    return g + tx(cx, 92, '?', 28, '#8a5a34')


g = avuc(90, False) + avuc(270, True) + tx(90, 134, 'sol avuç', 14) + tx(270, 134, 'sağ avuç', 14)
g += daire(180, 68, 16, '#9aa7ab', '#4a555a') + tx(180, 104, 'taş', 13, '#4b6a72')
f5 = sv(146, g)

SEK = [('1', f1, 'Dört mevsim kartı; adında bahar geçen ilkbahar ve sonbahar kartları renkli'),
       ('2', f2, 'Dikey olasılık spektrumu: 10 koltuklu sıralarda dolu koltuk sayısı arttıkça olay imkânsızdan kesine yükseliyor'),
       ('3', f3, 'On eş parçalı şeritte 4 parça boyalı: 4/10, 0,4 ve %40'),
       ('4', f4, 'Sekiz eş boncuklu bileklik: dört turuncu, üç mavi, bir yeşil boncuk'),
       ('5', f5, 'Bir taşın iki avuçtan birine saklandığı oyun')]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(device_scale_factor=3)
    olc = {}
    for a, s, _ in SEK:
        pg.set_content(f'<meta charset="utf-8"><body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:6px;background:#fff">{s}</div></body>')
        e = pg.query_selector('#k')
        bb = e.bounding_box()
        olc[a] = (round(bb['width']), round(bb['height']))
        e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()


def sek(a):
    alt = [s[2] for s in SEK if s[0] == a][0]
    w, h = olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:480px;height:auto;border-radius:12px" /></p>'


# ---------- yazı ----------
S = 'https://pdf.mustafaktoriyel.com'
OZ, TS = f'{AD}-konu-ozeti', f'{AD}-yeni-nesil-test'
assert F(1, 4) < F('0.35') < F(80, 100)


def ex(n, soru, coz, son):
    return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'


Y = f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="5. Sınıf Veriden Olasılığa konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>“Yarın yağmur yağabilir.” “Bu kutudan kesin kırmızı çıkar.” Her gün böyle tahminler yaparız. Olasılık, bir olayın ne kadar beklendiğini anlatır. Bu yazıda konuyu kısa adımlarla öğreneceksin. Sonunda üç çözümlü örnek var.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Veriden Olasılığa – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Veriden Olasılığa – Yeni Nesil Test (PDF)</a></div>

<h2>Olay ve olası durum nedir?</h2>
<p>Sonucunu önceden bilmediğin bir deneme düşün. Çıkabilecek her sonuç bir <strong>olası durumdur</strong>. Merak ettiğin sonuç ya da sonuçlar ise <strong>olaydır</strong>.</p>
<p>Dört mevsimin adını eş kartlara yazıp birini bakmadan çekelim. Dört olası durum vardır. “Adında bahar geçen bir mevsim çekmek” bir olaydır.</p>
{sek('1')}

<h2>İmkânsızdan kesine: olasılık spektrumu</h2>
<p>Bir sırada 10 koltuk olsun. Bilgisayar bu koltuklardan birini rastgele seçiyor. Koltukların hepsi boşsa seçilenin dolu olması <strong>imkânsızdır</strong>. Hepsi doluysa <strong>kesindir</strong>. Diğer durumlar bu ikisinin arasındadır.</p>
<p>Bu sıralamayı gösteren çizgiye <strong>olasılık spektrumu</strong> denir. İmkânsız olay 0’da, kesin olay 1’de durur.</p>
{sek('2')}
<p>Az olasılıklı olay ile imkânsız olay aynı değildir. 10 koltuktan yalnız 1’i doluysa onun seçilmesi az olasıdır ama mümkündür.</p>

<h2>Aynı yerin üç adı</h2>
<p>Spektrumdaki bir yeri kesirle, ondalık gösterimle ya da yüzdeyle söyleyebilirsin. 0 = %0, yarım = 0,5 = %50 ve 1 = %100 olur. Hava durumunda gördüğün “%80 yağmur” sözü, yağmurun çok olasılıklı olduğunu anlatır.</p>
{sek('3')}

<h2>Hangisi daha olası?</h2>
<p>Parçalar eşse ve seçim rastgele yapılıyorsa sayısı çok olan daha olasıdır. Çarkta ise alanı büyük olan renk daha olasıdır.</p>
<p>Aşağıdaki bileklikte 8 eş boncuk var. Gözün kapalı bir boncuğa dokunuyorsun. En olası renk turuncudur, çünkü boncukların yarısı turuncudur. En az olası renk yeşildir.</p>
{sek('4')}

<h2>Oyun ne zaman adil olur?</h2>
<p>Oyuncuların kazanma olasılıkları <strong>eşitse</strong> oyun adildir. Kural kimin lehine diye düşün: Bir oyuncunun kazandığı durumlar daha mı fazla? Alanı daha mı büyük?</p>

<h2>Yeni bilgi gelince tahmin değişir</h2>
<p>İyi bir tahminin nedeni vardır. Yeni bir şey öğrenince tahminini yeniden düşünürsün. Sabah gökyüzü açıkken yağmuru beklemeyebilirsin. Öğleden sonra hava durumu %90 yağmur derse şemsiyeni alırsın.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>“Daha olası” sözünü “kesin” sanmak.</li>
<li>“Az olasılıklı” olayı imkânsız saymak.</li>
<li>Çarkta alanlara bakmadan yalnız dilimleri saymak.</li>
<li>0,4 olasılığını %4 diye yazmak. Doğrusu %40’tır.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1, "Takvimin şubat sayfasından gözün kapalı bir gün seçiyorsun. Seçtiğin günün 30 Şubat olması nasıl bir olaydır?", "Şubat ayı 28 ya da 29 gün sürer. Sayfada 30 Şubat yoktur. Bu olay hiç gerçekleşemez.", "İmkânsız olay, olasılığı 0’dır.")}
{ex(2, "Üç olayın olasılığı 0,35, 1/4 ve %80 olarak verilmiştir. Küçükten büyüğe sırala.", "Hepsini yüzdeyle yaz: 0,35 = %35, 1/4 = %25. Üçüncüsü zaten %80’dir.", "1/4 &lt; 0,35 &lt; %80")}
<h3>Örnek 3</h3>
<p><strong>Soru:</strong> Elif, Kerem’e göstermeden bir taşı iki avucundan birine saklıyor. Kerem bir avuç seçiyor. Taşı bulursa Kerem, bulamazsa Elif kazanıyor. Oyun adil mi?</p>
{sek('5')}
<p><strong>Çözüm:</strong> Kerem taşın yerini bilmiyor. Taş iki avuçtan birindedir. Kerem’in bulma ve bulamama olasılıkları eşittir.</p>
<p><strong>Sonuç:</strong> Oyun adildir.</p>

<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Velilere küçük bir öneri</h2>
<p>Evde torbaya farklı renkte eş düğmeler koyun. Çocuğunuz önce tahmin etsin, nedenini söylesin, sonra bakmadan çeksin. Az olasılıklı rengin de bazen çıktığını görmek konuyu kavratır. Düğmeyi her seferinde torbaya geri koyun.</p>

<h2>Sık sorulan sorular</h2>
<h3>Yazı tura atınca sırayla bir yazı, bir tura mı gelir?</h3>
<p>Hayır. İkisi eşit olasılıklıdır ama arka arkaya yazı gelebilir.</p>
<h3>%90 olasılıklı olay kesin midir?</h3>
<p>Hayır. Çok olasılıklıdır. Yalnız olasılığı %100 olan olay kesindir.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> yarım ve çeyrek, denk kesirler, ondalık gösterim ve yüzde.</p>
"""
assert 'LGS' not in Y and '8. Sınıf' not in Y
open(f'{KOK}blogger/yazilar/{AD}.html', 'w', encoding='utf-8').write(Y)
json.dump({"title": BASLIK, "adres_basligi": BASLIK.replace('ı', 'i').replace('İ', 'I'), "labels": ["5. Sınıf"], "content_dosya": f"blogger/yazilar/{AD}.html", "yayinla": True},
          open(f'{KOK}blogger/yeni/{AD}.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------- kapak: çark + olasılık spektrumu ----------
o = ''
cx, cy, r = 175, 88, 80
t = 0
for pay, renk in ((F(1, 2), K), (F(1, 4), '#f2c230'), (F(1, 8), '#e572a8'), (F(1, 8), '#4fb3c4')):
    a, b = float(t) * 2 * math.pi, float(t + pay) * 2 * math.pi
    o += (f'<path d="M{cx} {cy}L{cx + r*math.sin(a):.2f} {cy - r*math.cos(a):.2f}A{r} {r} 0 0 1 {cx + r*math.sin(b):.2f} {cy - r*math.cos(b):.2f}Z" '
          f'fill="{renk}" stroke="#fff" stroke-width="3"/>')
    t += pay
o += daire(cx, cy, r, 'none', KK, 4) + ln(cx, cy, cx - 30, cy + 40, KOY, 7) + daire(cx, cy, 10, '#fff', KOY, 4)
o += ln(30, 200, 320, 200, KK, 7)
for x, m in ((30, '0'), (175, '½'), (320, '1')):
    o += daire(x, 200, 9, '#fff', KK, 4) + tx(x, 238, m, 28, KK)
o += tx(100, 188, 'imkânsız', 15, K) .replace('x="100"', 'x="62"') + tx(292, 188, 'kesin', 15, K)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg', 'w', encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')

j = KOK + 'kaynak/gorsel/konular.json'
kayit = {"ad": AD, "etiket": "5. Sınıf · Matematik", "baslik": "Veriden Olasılığa", "alt": "<b>Konu Özeti</b> + 20 Yeni Nesil Soru",
         "formul": "0 → ½ → 1", "tema": "lgs"}
with open('/home/claude/is/konular.lock', 'a') as kilit:
    fcntl.flock(kilit, fcntl.LOCK_EX)
    L = json.load(open(j, encoding='utf-8'))
    if not any(k['ad'] == AD for k in L):
        m = open(j, encoding='utf-8').read().rstrip()
        assert m.endswith(']')
        open(j, 'w', encoding='utf-8').write(m[:-1].rstrip() + ',\n' + '\n'.join(' ' + l for l in json.dumps(kayit, ensure_ascii=False, indent=1).split('\n')) + '\n]\n')
    json.load(open(j, encoding='utf-8'))
print(len(re.sub('<[^>]+>', ' ', Y).split()), 'sözcük', olc)

# ---------- önizleme (400 px) ----------
P = Y.replace(S + '/gorsel/', 'file://' + KOK + 'gorsel/').replace(' loading="lazy"', '')
P = re.sub(r'<div class="mf-pdf" data-pdf="[^"]+"><a[^>]*>(.*?)</a></div>', r'<div style="border:2px dashed #007A91;border-radius:10px;padding:14px;margin:10px 0;text-align:center;color:#00525F;font-size:13px">PDF görüntüleyici: \1</div>', P)
open(ONIZ + 'onizleme.html', 'w', encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px;line-height:1.3">{BASLIK}</h1>{P}</body>')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={'width': 400, 'height': 860}, device_scale_factor=1)
    pg.goto('file://' + ONIZ + 'onizleme.html')
    pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ + 'onizleme.png', full_page=True)
    print('genişlik', pg.evaluate('document.documentElement.scrollWidth'))
    b.close()
