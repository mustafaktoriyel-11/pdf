"""6. Sınıf Kesirler ve Ondalık Gösterim: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-6-sinif-sayilar-2.py ; python3 araclar/gorsel.py 6-sinif-sayilar-2"""
import os, json, re, fcntl
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
AD = '6-sinif-sayilar-2'
ONIZ = '/home/claude/is/yazi/6-sinif-sayilar-2/'
os.makedirs(ONIZ, exist_ok=True)
BASLIK = '6. Sınıf Kesirler ve Ondalık Gösterim: Anlatım ve Örnekler'
assert len(BASLIK) <= 65
K, KK, A, KOY, AM = '#007A91', '#00525F', '#d4eef2', '#1d2b30', '#a86400'


def d(x):
    return F(x.replace(' ', '').replace(',', '.'))


# ---------- yazıdaki sayıların denetimi ----------
assert F(62, 100) == d('0,62') and d('1,3') > d('1,25') and int(d('1,25') * 10 + F(1, 2)) == 13
assert F(2, 5) == d('0,4') and int(F(2, 11) * 10 ** 4) == 1818
assert d('3,2') * 1000 == 3200 and d('6,5') * 10 == 65
assert F(1, 2) + F(2, 7) == F(11, 14) and F(1, 2) * F(3, 4) == F(3, 8) and F(5, 8) / F(1, 8) == 5 and F(4, 7) / 2 == F(2, 7)
assert d('2,75') + d('1,4') == d('4,15') and d('0,7') * d('0,8') == d('0,56') and d('4,8') / d('0,6') == 8
assert F(700, 100) * 12 == 84 and 700 - 84 == 616
kalan = 2 - F(3, 4) * 2
assert kalan == F(1, 2)
assert F(25 * 18, 10) == 45
assert d('2') / 5 == d('0,4') and 3 * F(2, 7) == F(6, 7) and d('1,5') * 1000 == 1500 and 700 * F(12, 100) == 84
kermes = 800 - F(800, 100) * 35
assert kermes == 520


# ---------- şekiller (360 birim genişlik) ----------
def tx(x, y, m, b=17, r=KK, h='middle'):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'


def kut(x, y, w, h, f=A, s=K, r=8):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'


def ln(x1, y1, x2, y2, r=KK, w=1.6):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{r}" stroke-width="{w}"/>'


def sv(h, g):
    return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'


def fr(x, y, a, b, boy=18, r=KK):
    w = max(len(str(a)), len(str(b))) * boy * .36 + 3
    return tx(x, y - boy * .3, a, boy, r) + ln(x - w, y, x + w, y, r, 1.8) + tx(x, y + boy * .98, b, boy, r)


# 1 yüzlük kare: 0,62
g = ''.join(kut(20 + i * 17, 10 + j * 17, 17, 17, '#5fbccb' if i < 6 else ('#ffe6a8' if i == 6 and j < 2 else '#fff'), '#6fa7b1', 0)
            for i in range(10) for j in range(10))
g += tx(278, 55, '0,62', 30) + tx(278, 90, '6 onda bir', 14, K) + tx(278, 112, '2 yüzde bir', 14, AM) + fr(278, 145, 62, 100, 17)
f1 = sv(190, g)
# 2 basamak basamak karşılaştırma
g = ''.join(tx(x, 22, m, 12, '#4b6a72') for x, m in ((110, 'birler'), (220, 'onda'), (290, 'yüzde')))
for y, r, ad in ((34, '130', '1,3'), (90, '125', '1,25')):
    g += tx(38, y + 33, ad, 20)
    for i, (x, h) in enumerate(zip((80, 190, 260), r)):
        g += kut(x, y, 60, 48, '#ffe6a8' if i == 1 else '#fff') + tx(x + 30, y + 33, h, 24)
    g += tx(165, y + 34, ',', 30, KOY)
g += tx(180, 166, 'onda birler: 3 &gt; 2, yani 1,3 &gt; 1,25', 15, K)
f2 = sv(178, g)
# 3 2 metrelik tahta 5 eş parça
g = tx(180, 18, '2 metrelik tahta, 5 eş parça', 15)
g += ''.join(kut(30 + i * 60, 32, 60, 34, '#ffe6a8' if i == 0 else '#fff', AM, 0) for i in range(5))
for i, m in enumerate(('0', '0,4', '0,8', '1,2', '1,6', '2')):
    g += ln(30 + i * 60, 74, 30 + i * 60, 86) + tx(30 + i * 60, 103, m, 14)
g += ln(30, 80, 330, 80) + tx(345, 85, 'm', 13) + fr(120, 137, 2, 5) + tx(220, 144, '= 2 ÷ 5 = 0,4', 19)
f3 = sv(165, g)
# 4 dönüştürme tablosu: 1,5 m
g = ''
for i, (b_, s_) in enumerate((('m', '1,5'), ('dm', '15'), ('cm', '150'), ('mm', '1500'))):
    x = 14 + i * 87
    g += kut(x, 34, 72, 32, A) + tx(x + 36, 56, b_, 18) + kut(x, 70, 72, 40, '#fff') + tx(x + 36, 97, s_, 19)
    if i < 3:
        g += f'<path d="M{x + 40} 30q42 -24 82 0" fill="none" stroke="{AM}" stroke-width="2"/>' + tx(x + 80, 13, '× 10', 13, AM)
g += tx(180, 134, 'Aynı uzunluk, dört farklı birim', 14, K)
f4 = sv(144, g)
# 5 sayı doğrusunda 3 × 2/7
g = ln(20, 80, 340, 80)
for i in range(8):
    x = 30 + i * 43
    g += ln(x, 73, x, 87) + (tx(x, 108, '0' if i == 0 else '1', 15) if i in (0, 7) else fr(x, 106, i, 7, 12))
for n in range(3):
    x = 30 + n * 86
    g += f'<path d="M{x} 74q43 -52 86 0" fill="none" stroke="{K}" stroke-width="2.4"/>' + fr(x + 43, 24, 2, 7, 13, K)
g += fr(120, 152, 2, 7) + tx(92, 159, '3 ×', 19) + tx(150, 159, '=', 20) + fr(180, 152, 6, 7, 18, K)
f5 = sv(180, g)
# 6 çift sayı doğrusu: yüzde
X = lambda y_: 30 + y_ * 3
g = tx(180, 18, '700 sayfalık kitap', 16) + ln(30, 60, 330, 60)
for y_, sf in ((0, '0'), (12, '84'), (50, '350'), (100, '700')):
    r = AM if y_ == 12 else KK
    g += ln(X(y_), 52, X(y_), 68, r, 2) + tx(X(y_), 45, sf, 14, r) + tx(X(y_), 86, f'%{y_}', 14, r)
g += tx(180, 112, 'üstte sayfa sayısı, altta yüzdesi', 13, '#4b6a72')
f6 = sv(122, g)

SEK = [('1', f1, 'Yüzlük karede 0,62 sayısı: 6 onda bir ve 2 yüzde bir boyalı'),
       ('2', f2, '1,3 ile 1,25 sayılarının basamak basamak karşılaştırılması'),
       ('3', f3, '2 metrelik tahtanın 5 eş parçaya ayrılması; her parça 0,4 metre'),
       ('4', f4, '1,5 metrenin desimetre, santimetre ve milimetre karşılıkları'),
       ('5', f5, 'Sayı doğrusunda 3 tane 2 bölü 7 adımı: 6 bölü 7'),
       ('6', f6, '700 sayfanın yüzde 12 ve yüzde 50 karşılıklarını gösteren çift sayı doğrusu')]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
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


Y = f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="6. sınıf kesirler ve ondalık gösterim konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Kesir, ondalık gösterim ve yüzde aynı büyüklüğü anlatmanın üç yoludur. Birinden ötekine geçmeyi öğrenirsen işlemler de kolaylaşır. Aşağıda konuyu adım adım okuyacaksın; sonunda üç çözümlü örnek var. Veliler de bu sırayı izleyerek evde birlikte tekrar yapabilir.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Kesirler ve Ondalık Gösterim – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Kesirler ve Ondalık Gösterim – Yeni Nesil Test (PDF)</a></div>

<h2>Ondalık gösterimde basamaklar</h2>
<p>Virgülün sağındaki ilk basamak <strong>onda birler</strong>, ikincisi <strong>yüzde birler</strong>, üçüncüsü <strong>binde birler</strong> basamağıdır. Onda bir, bir bütünün 10 eş parçasından biridir. Bir kareyi 100 eş parçaya ayırırsan her küçük kare yüzde bir olur.</p>
{sek('1')}
<p>Sayıyı basamak değerlerinin toplamı olarak yazmaya <strong>çözümleme</strong> denir: 0,62 = 6/10 + 2/100.</p>

<h2>Karşılaştırma ve yuvarlama</h2>
<p>Önce tam kısımlara bak. Eşitse onda birler basamağından başlayarak rakamları sırayla karşılaştır.</p>
{sek('2')}
<p>Yuvarlarken istediğin basamağın hemen sağındaki rakama bakarsın. Bu rakam 5 ya da daha büyükse basamak 1 artar. 1,25 sayısı onda birler basamağına yuvarlanınca 1,3 olur.</p>

<h2>Kesir aslında bir bölmedir</h2>
<p>Kesir çizgisi “böl” demektir. 2 metrelik bir tahtayı 5 eş parçaya ayırırsan her parça 2 ÷ 5 metre olur.</p>
{sek('3')}
<p>Bölme biterse sonuç <strong>sonlu ondalık</strong> olur. Bitmeyip bir rakam grubu sürekli tekrar ederse <strong>devirli ondalık</strong> olur. Örneğin 2/11 = 0,1818… biçiminde sürer ve <span style="text-decoration:overline">18</span> kısmı devreder; 0,<span style="text-decoration:overline">18</span> diye yazılır.</p>

<h2>Uzunluk ölçme birimleri</h2>
<p>Metreden küçük birimler desimetre (dm), santimetre (cm) ve milimetredir (mm). Büyük birim ise kilometredir (km): 1 km = 1000 m. Arada hektometre (hm) ve dekametre (dam) de vardır; bunların adını bilmen yeterli.</p>
{sek('4')}
<p>Küçük birime geçerken çarparsın, büyük birime geçerken bölersin. 3,2 km = 3200 m olur.</p>

<h2>Kesirlerle dört işlem</h2>
<ul>
<li><strong>Toplama ve çıkarma:</strong> paydaları eşitle, payları topla ya da çıkar. 1/2 + 2/7 = 7/14 + 4/14 = 11/14</li>
<li><strong>Çarpma:</strong> payı payla, paydayı paydayla çarp. Doğal sayıyla çarparken yalnız payı çarparsın: 3 × 2/7 = 6/7.</li>
<li><strong>Bölme:</strong> böleni ters çevirip çarp. 5/8 ÷ 1/8 = 5, çünkü 5/8’in içinde 5 tane 1/8 vardır. 4/7 ÷ 2 = 2/7 olur.</li>
</ul>
{sek('5')}
<p>Bir sayıyı 1’den küçük bir kesirle çarparsan sonuç küçülür; 1’den büyük bir kesirle çarparsan büyür.</p>

<h2>Ondalıklarla dört işlem</h2>
<p>Toplama ve çıkarmada virgülleri alt alta yaz: 2,75 + 1,4 = 4,15. Çarpmada önce virgül yokmuş gibi çarp, sonra iki sayıdaki ondalık basamakları topla: 0,7 × 0,8 = 0,56. Bölen ondalıklıysa iki sayıyı da aynı sayıyla büyüt: 4,8 ÷ 0,6 = 48 ÷ 6 = 8.</p>
<p>10, 100 ya da 1000 ile çarparken virgül sırasıyla 1, 2 ya da 3 basamak sağa kayar. Bölerken sola kayar.</p>

<h2>Yüzde problemleri</h2>
<p>Bir sayının tamamı %100’dür. Sayıyı 100’e bölersen %1’lik kısmı bulursun; sonra istenen yüzde ile çarparsın. 700 sayfalık bir kitabın %1’i 7 sayfa, %12’si 84 sayfadır.</p>
{sek('6')}
<p>İndirim ve zararda bulduğun tutarı çıkarırsın. Kâr ve KDV’de (Katma Değer Vergisi) eklersin.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Ondalık kısmı uzun olan sayıyı büyük sanmak.</li>
<li>Kesirleri toplarken paydaları da toplamak.</li>
<li>Bölmede yanlış kesri ters çevirmek.</li>
<li>Ondalık çarpımda basamak sayısını unutmak.</li>
<li>%10 indirimi “10 lira indirim” sanmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1, "Bir kek için 3/4 su bardağı süt gerekiyor. Evde 2 su bardağı süt varken 2 kek yapılırsa kaç bardak süt artar?", "İki kek için 2 × 3/4 = 3/2 bardak süt kullanılır. 2 − 3/2 = 1/2 olur.", "1/2 su bardağı")}
{ex(2, "Kalınlığı 18 mm olan kitaplardan 25 tanesi üst üste konuyor. Yığın kaç santimetre yüksekliğinde olur?", "25 × 18 = 450 mm eder. 10 mm 1 cm olduğundan 450 ÷ 10 = 45 olur.", "45 cm")}
{ex(3, "Bir sınıf kermeste 800 TL topluyor. Paranın %35’i ile fidan alınırsa geriye kaç TL kalır?", "800’ün %1’i 8 TL’dir. %35’i 35 × 8 = 280 TL eder. 800 − 280 = 520 olur.", "520 TL")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her sayfayı oku, “Sen dene” sorularını boşluklara çöz.</li>
<li>Yukarıdaki örneklerin çözümünü kapatıp yeniden dene.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>0,5 ile 0,50 farklı mı?</h3>
<p>Hayır. Ondalık kısmın sonuna eklenen sıfır değeri değiştirmez.</p>
<h3>Her kesrin ondalık gösterimi biter mi?</h3>
<p>Hayır. 1/3 gibi bazı kesirlerde bölme bitmez ve rakamlar tekrar eder.</p>
<h3>Velisi olarak nasıl destek olabilirim?</h3>
<p>Market fişi, yemek tarifi ve indirim etiketi üzerinde birlikte hesap yapın. Çocuğunuzdan sonucu nasıl bulduğunu anlatmasını isteyin.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> kesrin anlamı, denk kesirler, sadeleştirme ve genişletme, doğal sayılarla dört işlem.</p>
"""
for isaret in (' × ', ' ÷ '):
    Y = Y.replace(isaret, '&nbsp;' + isaret.strip() + '&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html', 'w', encoding='utf-8').write(Y)
json.dump({"title": BASLIK, "adres_basligi": BASLIK.replace('ı', 'i').replace('İ', 'I'), "labels": ["6. Sınıf"], "content_dosya": f"blogger/yazilar/{AD}.html", "yayinla": True},
          open(f'{KOK}blogger/yeni/{AD}.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------- kapak: 3/4 = 0,75 = %75 ----------
o = ''.join(f'<rect x="{15 + i * 80}" y="92" width="80" height="64" fill="{K if i < 3 else "#fff"}" stroke="{KK}" stroke-width="3"/>' for i in range(4))
o += fr(175, 40, 3, 4, 32)
o += tx(135, 220, '0,75', 34) + tx(235, 220, '= %75', 34, K)
o += f'<path d="M15 168v10h240v-10" fill="none" stroke="{KK}" stroke-width="2.5"/>'
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg', 'w', encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j = KOK + 'kaynak/gorsel/konular.json'
kayit = {"ad": AD, "etiket": "6. Sınıf · Matematik", "baslik": '<span style="display:block;font-size:76px;line-height:1">Kesirler ve<br>Ondalık<br>Gösterim</span>',
         "alt": "<b>Konu Özeti</b> + 20 Yeni Nesil Soru", "formul": "3/4 = 0,75 = %75", "tema": "lgs"}
with open('/home/claude/is/konular.lock', 'w') as kilit:
    fcntl.flock(kilit, fcntl.LOCK_EX)
    L = json.load(open(j, encoding='utf-8'))
    if not any(x['ad'] == AD for x in L):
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
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={'width': 400, 'height': 860}, device_scale_factor=1)
    pg.goto('file://' + ONIZ + 'onizleme.html')
    pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ + 'onizleme.png', full_page=True)
    print('genişlik', pg.evaluate('document.documentElement.scrollWidth'))
    b.close()
