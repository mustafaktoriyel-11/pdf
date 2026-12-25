"""7. Sınıf Üçgende Kenarortay, Açıortay ve Yükseklik: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-7-sinif-geometrik-sekiller.py ; python3 araclar/gorsel.py 7-sinif-geometrik-sekiller"""
import os, json, re, math, fcntl
from playwright.sync_api import sync_playwright

KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
AD = '7-sinif-geometrik-sekiller'
ONIZ = '/home/claude/is/yazi/' + AD + '/'
os.makedirs(ONIZ, exist_ok=True)
BASLIK = '7. Sınıf Üçgende Kenarortay, Açıortay ve Yükseklik'
assert len(BASLIK) <= 65 and BASLIK.startswith('7. Sınıf')
K, KK, DOLGU, A = '#007A91', '#00525F', '#ecf9fb', '#a86400'

# ---------- geometri çizim yardımcıları ----------
def orta(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def ara(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def uzak(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def ayak(p, a, b):
    """p noktasından ab doğrusuna inen dikmenin ayağı."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


def acio(a, b, c):
    """a köşesinin açıortayının bc kenarını kestiği nokta (yalnız çizim/denetim için)."""
    u, v = uzak(a, b), uzak(a, c)
    return ara(b, c, u / (u + v))


def aci(a, v, b):
    """v köşesindeki açının ölçüsü (derece)."""
    x, y = (a[0] - v[0], a[1] - v[1]), (b[0] - v[0], b[1] - v[1])
    return math.degrees(math.acos((x[0] * y[0] + x[1] * y[1]) / math.hypot(*x) / math.hypot(*y)))


def kesisim(a, b, c, d):
    den = (a[0] - b[0]) * (c[1] - d[1]) - (a[1] - b[1]) * (c[0] - d[0])
    t = ((a[0] - c[0]) * (c[1] - d[1]) - (a[1] - c[1]) * (c[0] - d[0])) / den
    return ara(a, b, t)


def ucgen_aci(b, c, B, C):
    """tabanı bc (soldan sağa), taban açıları B ve C olan üçgenin tepe noktası (ekranda yukarıda)."""
    tb, tc = math.tan(math.radians(B)), math.tan(math.radians(C))
    w = c[0] - b[0]
    if B == 90:
        return (b[0], b[1] - w * tc)
    x = w * tc / (tb + tc)
    return (b[0] + x, b[1] - x * tb)


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(p, q, renk=KK, kal=1.6, kesik=False):
    ek = ' stroke-dasharray="6 4"' if kesik else ''
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"{ek}/>'


def cok(ps, dolgu=DOLGU, renk=KK, kal=1.8):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def nok(p, r=3.4, renk=KK, dolgu=None):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{dolgu or renk}" stroke="{renk}" stroke-width="1.6"/>'


def ad(p, m, dx=0, dy=0, boy=15, renk=KK):
    """noktanın yanına harf; dx, dy noktaya göre harfin ortası."""
    return yazi(p[0] + dx, p[1] + dy + boy * .36, m, boy, renk)


def tik(p, q, n=1, renk=KK, boy=6):
    """eş parça işareti: parçanın ortasında n çentik."""
    m, u = orta(p, q), uzak(p, q)
    ex, ey = (q[0] - p[0]) / u, (q[1] - p[1]) / u
    g = ''
    for i in range(n):
        k = (i - (n - 1) / 2) * 4.5
        c = (m[0] + ex * k, m[1] + ey * k)
        g += cz((c[0] - ey * boy, c[1] + ex * boy), (c[0] + ey * boy, c[1] - ex * boy), renk, 1.8)
    return g


def yay(v, p, q, r=22, renk=KK, n=1, tikli=False):
    """v köşesinde vp ile vq arasındaki açının yayı; tikli: eş açı çentiği."""
    a = math.atan2(p[1] - v[1], p[0] - v[0])
    b = math.atan2(q[1] - v[1], q[0] - v[0])
    f = (b - a + math.pi) % (2 * math.pi) - math.pi
    g = ''
    for i in range(n):
        rr = r + 4 * i
        s = (v[0] + rr * math.cos(a), v[1] + rr * math.sin(a))
        e = (v[0] + rr * math.cos(a + f), v[1] + rr * math.sin(a + f))
        g += (f'<path d="M{s[0]:.1f} {s[1]:.1f}A{rr} {rr} 0 0 {1 if f > 0 else 0} {e[0]:.1f} {e[1]:.1f}" '
              f'fill="none" stroke="{renk}" stroke-width="1.8"/>')
    if tikli:
        o = a + f / 2
        g += cz((v[0] + (r - 4) * math.cos(o), v[1] + (r - 4) * math.sin(o)),
                (v[0] + (r + 4) * math.cos(o), v[1] + (r + 4) * math.sin(o)), renk, 1.8)
    return g


def aciyaz(v, p, q, m, r=36, boy=13, renk=KK):
    """açının içine (açıortayı üzerinde, r uzaklıkta) yazı."""
    a = math.atan2(p[1] - v[1], p[0] - v[0])
    b = math.atan2(q[1] - v[1], q[0] - v[0])
    o = a + ((b - a + math.pi) % (2 * math.pi) - math.pi) / 2
    return yazi(v[0] + r * math.cos(o), v[1] + r * math.sin(o) + boy * .36, m, boy, renk)


def dikisaret(f, p, q, s=10, renk=KK):
    """f köşesinde fp ve fq yönleri arasında dik açı işareti."""
    u = [((x[0] - f[0]) / uzak(x, f) * s, (x[1] - f[1]) / uzak(x, f) * s) for x in (p, q)]
    a = (f[0] + u[0][0], f[1] + u[0][1])
    b = (a[0] + u[1][0], a[1] + u[1][1])
    c = (f[0] + u[1][0], f[1] + u[1][1])
    return f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}L{c[0]:.1f} {c[1]:.1f}" fill="none" stroke="{renk}" stroke-width="1.5"/>'


def sv(h, *g):
    return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{"".join(g)}</svg>'


def harfler(a, b, c, adlar='ABC'):
    return ad(a, adlar[0], 0, -12, 17) + ad(b, adlar[1], -11, 6, 17) + ad(c, adlar[2], 11, 6, 17)


# ---------- şekiller (telefonda okunacak boyda) ----------
# 1 üç tanım, aynı üçgen üzerinde
g = []
for j, (isim, aciklama) in enumerate((('Kenarortay', 'karşı kenarın ortasına gider'), ('Açıortay', 'köşedeki açıyı ikiye böler'),
                                      ('Yükseklik', 'karşı kenara dik iner'))):
    y = j * 222
    a, b, c = (120, y + 70), (50, y + 166), (320, y + 166)
    g += [yazi(180, y + 18, isim, 19, A), yazi(180, y + 38, aciklama, 14), cok([a, b, c]), harfler(a, b, c)]
    if j == 0:
        d = orta(b, c)
        assert abs(uzak(b, d) - uzak(d, c)) < 1e-9
        g += [cz(a, d, A, 3), tik(b, d), tik(d, c), ad(d, 'D', 0, 15, 17, A)]
    elif j == 1:
        d = acio(a, b, c)
        assert abs(aci(b, a, d) - aci(d, a, c)) < 1e-6
        g += [cz(a, d, A, 3), yay(a, b, d, 28, A, 1, True), yay(a, d, c, 28, A, 1, True), ad(d, 'N', 0, 15, 17, A)]
    else:
        d = ayak(a, b, c)
        g += [cz(a, d, A, 3), dikisaret(d, a, c, 12, A), ad(d, 'H', 0, 15, 17, A)]
f1 = sv(642, *g)
# 2 geniş açılı üçgende dışarıda kalan yükseklik
a, b, c = (44, 30), (140, 180), (330, 180)
h = ayak(a, b, c)
assert aci(a, b, c) > 90 and h[0] < b[0]
f2 = sv(216, cok([a, b, c]), cz(h, b, KK, 1.6, True), cz(a, h, A, 3), dikisaret(h, a, c, 12, A), harfler(a, b, c),
        ad(h, 'H', -10, 10, 17, A), yazi(180, 210, 'H, [BC]’nin uzantısındadır.', 14))
# 3 ağırlık merkezi
a, b, c = (220, 30), (30, 200), (330, 200)
d, e, f = orta(b, c), orta(a, c), orta(a, b)
G = kesisim(a, d, b, e)
assert uzak(G, kesisim(a, d, c, f)) < 1e-9
f3 = sv(228, cok([a, b, c]), cz(a, d, A, 2.6), cz(b, e, A, 2.6), cz(c, f, A, 2.6), tik(b, d), tik(d, c), tik(a, e, 2), tik(e, c, 2),
        tik(a, f, 3), tik(f, b, 3), harfler(a, b, c), ad(d, 'D', 0, 15, 17), ad(e, 'E', 14, -6, 17), ad(f, 'F', -13, -6, 17),
        nok(G, 6, A), ad(G, 'G', 17, -12, 19, A))
# 4 ikizkenar ve eşkenar
a, b, c = (90, 52), (24, 180), (156, 180)
d = orta(b, c)
g = [yazi(90, 19, 'İkizkenar', 17, A), cok([a, b, c]), cz(a, d, A, 3), tik(a, b), tik(a, c), tik(b, d, 2), tik(d, c, 2),
     yay(a, b, d, 26, A, 1, True), yay(a, d, c, 26, A, 1, True), dikisaret(d, a, c, 10, A), harfler(a, b, c), ad(d, 'D', 0, 15, 17, A),
     yazi(90, 222, 'tabana inen: üçü bir', 13)]
s = 132
a, b, c = (270, 180 - s * math.sqrt(3) / 2), (270 - s / 2, 180), (270 + s / 2, 180)
g += [yazi(270, 19, 'Eşkenar', 17, A), cok([a, b, c]), cz(a, orta(b, c), A, 3), cz(b, orta(a, c), A, 3), cz(c, orta(a, b), A, 3),
      *[tik(p, orta(p, q)) + tik(orta(p, q), q) for p, q in ((a, b), (a, c), (b, c))], harfler(a, b, c), yazi(270, 222, 'her köşede: üçü bir', 13)]
f4 = sv(232, *g)
# 5 inşa: orta dikmeyle orta nokta
a, b, c = (130, 44), (60, 150), (300, 150)
d = orta(b, c)
r = 150
hh = math.sqrt(r * r - (uzak(b, c) / 2) ** 2)
assert r > uzak(b, c) / 2
ust, alt = (d[0], d[1] - hh), (d[0], d[1] + hh)


def kisa(o, p):
    t = math.atan2(p[1] - o[1], p[0] - o[0])
    s_ = (o[0] + r * math.cos(t - .17), o[1] + r * math.sin(t - .17))
    e_ = (o[0] + r * math.cos(t + .17), o[1] + r * math.sin(t + .17))
    return f'<path d="M{s_[0]:.1f} {s_[1]:.1f}A{r} {r} 0 0 1 {e_[0]:.1f} {e_[1]:.1f}" fill="none" stroke="{A}" stroke-width="2"/>'


f5 = sv(int(alt[1] + 30), cok([a, b, c]), kisa(b, ust), kisa(b, alt), kisa(c, ust), kisa(c, alt),
        cz((d[0], ust[1] - 10), (d[0], alt[1] + 10), K, 1.8, True), cz(a, d, A, 3), nok(d, 5, A), harfler(a, b, c),
        ad(d, 'D', 13, 14, 17, A))

SEK = [('1', f1, 'Aynı üçgende A köşesinden kenarortay, açıortay ve yükseklik'),
       ('2', f2, 'Geniş açılı üçgende A köşesinden inen yükseklik üçgenin dışında kalıyor'),
       ('3', f3, 'Üç kenarortayın kesiştiği ağırlık merkezi G'),
       ('4', f4, 'İkizkenar üçgende tabana inen parça ve eşkenar üçgende üç parça'),
       ('5', f5, 'Pergel yaylarıyla orta noktayı bulup kenarortay çizme')]
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(device_scale_factor=3)
    olc = {}
    for no, s_, _ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:6px;background:#fff">{s_}</div></body>')
        el = pg.query_selector('#k')
        bb = el.bounding_box()
        olc[no] = (round(bb['width']), round(bb['height']))
        el.screenshot(path=f'{KOK}gorsel/{AD}-{no}.png')
    br.close()


def sek(no):
    alt_ = [x[2] for x in SEK if x[0] == no][0]
    w, h_ = olc[no]
    return (f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{no}.png" alt="{alt_}" width="{w * 3}" '
            f'height="{h_ * 3}" loading="lazy" style="width:100%;max-width:480px;height:auto;border-radius:12px" /></p>')


# ---------- örneklerin denetimi ----------

# ---------- yazı ----------
S = 'https://pdf.mustafaktoriyel.com'
OZ, TS = f'{AD}-konu-ozeti', f'{AD}-yeni-nesil-test'


def ex(n, soru, coz, son):
    return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'


Y = f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="7. sınıf üçgende kenarortay, açıortay ve yükseklik konu özeti ve testi" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Bir üçgenin köşesinden karşı kenara çok sayıda doğru parçası çizebilirsin. Bunlardan üçünün özel adı vardır: <strong>kenarortay, açıortay ve yükseklik</strong>. Bu yazıda her birini şekille anlatıyorum, sonunda üç çözümlü örnek var. Veliler için kısa not: konuyu anlayıp anlamadığını görmek için çocuğunuzdan üç parçayı aynı üçgende çizip farkını anlatmasını isteyebilirsiniz.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Üçgenin Elemanları – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Üçgenin Elemanları – Yeni Nesil Test (PDF)</a></div>

<h2>Üç parça, üç farklı iş</h2>
<p>Üçü de bir köşeden çıkar. Farkları, karşı kenara nasıl ulaştıklarıdır.</p>
{sek('1')}
<ul>
<li><strong>Kenarortay:</strong> karşı kenarın orta noktasında biter. Orta nokta, kenarı iki eş parçaya ayırır.</li>
<li><strong>Açıortay:</strong> çıktığı köşedeki açıyı iki eş açıya ayırır. Karşı kenarı ortadan bölmek zorunda değildir.</li>
<li><strong>Yükseklik:</strong> karşı kenara (ya da uzantısına) 90°’lik açıyla iner.</li>
</ul>
<p>Her üçgende bunlardan üçer tane vardır, çünkü üç köşe vardır.</p>

<h2>Yükseklik her zaman içeride mi?</h2>
<p>Hayır. Dar açılı üçgende üç yükseklik de içeridedir. Dik açılı üçgende iki dik kenar birbirinin yüksekliğidir. Geniş açılı üçgende ise iki yükseklik dışarıda kalır; onları çizmek için kenarı kesik çizgiyle uzatırsın.</p>
{sek('2')}

<h2>Orta dikme ile karıştırma</h2>
<p><strong>Orta dikme</strong>, bir kenarın orta noktasından geçen ve o kenara dik olan doğrudur. Bir köşeden geçmesi gerekmez. Kenarortay ortadan geçer ama dik olmayabilir; yükseklik diktir ama ortadan geçmeyebilir.</p>

<h2>Ağırlık merkezi</h2>
<p>Üç kenarortay aynı noktada kesişir. Bu noktaya <strong>ağırlık merkezi</strong> denir ve G ile gösterilir. Kartondan bir üçgen kesip bu noktayı bulursan, kartonu kalemin ucunda dengede tutmayı deneyebilirsin. G her zaman üçgenin içindedir ve onu bulmak için iki kenarortay çizmen yeter.</p>
{sek('3')}

<h2>İkizkenar ve eşkenar üçgen</h2>
<p>İki kenarı eş olan üçgene ikizkenar üçgen denir. Eş kenarların arasındaki köşeden tabana çizilen kenarortay, aynı zamanda açıortay ve yüksekliktir. Eşkenar üçgenin üç kenarı da eş olduğu için bu durum her köşede görülür.</p>
{sek('4')}

<h2>Pergel ve ölçüsüz cetvelle kenarortay</h2>
<ol>
<li>Pergeli [BC]’nin yarısından fazla aç. B’den, kenarın üstüne ve altına yay çiz.</li>
<li>Açıklığı değiştirmeden aynı işi C’den yap.</li>
<li>Yayların kesiştiği iki noktayı birleştir. Bu doğru orta dikmedir ve [BC]’yi orta noktası D’de keser.</li>
<li>A ile D’yi birleştir. [AD] kenarortaydır.</li>
</ol>
{sek('5')}

<h2>Çözümlü örnekler</h2>
<p>Aşağıda |AB|, “A ile B arasındaki uzunluk”; m(A) ise “A açısının ölçüsü” demektir.</p>

{ex(1, "ABC üçgeninde [AD], [BC] kenarına ait kenarortaydır. |BD| = 7,5 cm’dir. [BC], [AB]’den 4 cm uzun olduğuna göre |AB| kaç santimetredir?", "D orta nokta olduğu için |DC| = 7,5 cm’dir. Buradan |BC| = 15 cm bulunur. |AB| = 15 − 4 = 11 cm olur.", "11 cm")}
{ex(2, "ABC üçgeninde m(A) = 90°, m(C) = 32°’dir. [BK] açıortaydır ve K, [AC] üzerindedir. m(ABK) kaç derecedir?", "Üçgenin iç açıları toplamı 180° olduğundan m(ABC) = 180° − 90° − 32° = 58° olur. Açıortay bu açıyı ikiye böler: 58° ÷ 2 = 29°.", "29°")}
{ex(3, "Geniş açılı ABC üçgeninde m(ABC) = 130°’dir. [AH] yüksekliği [BC]’nin uzantısına iniyor. m(BAH) kaç derecedir?", "H, B, C aynı doğru üzerinde olduğundan m(ABH) = 180° − 130° = 50°’dir. AHB üçgeninde H açısı 90° olduğundan m(BAH) = 90° − 50° = 40° olur.", "40°")}
<h2>Sık yapılan hatalar</h2>
<ul>
<li>Açıortayın karşı kenarı da ortadan böldüğünü sanmak.</li>
<li>Geniş açılı üçgende yüksekliği zorla içeriye çizmek.</li>
<li>Ağırlık merkezini yüksekliklerle bulmaya çalışmak.</li>
<li>Şekle bakıp “ortada gibi” demek. Eşlik ancak soruda verildiyse ya da işaretlendiyse kullanılır.</li>
</ul>

<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetindeki kutuları sırayla oku, “Sen dene” sorularını çöz.</li>
<li>Bir kâğıt üçgen kes; katlayarak üç parçayı kendin bul.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Kenarortay ile yükseklik aynı olabilir mi?</h3>
<p>Evet. İkizkenar üçgende tabana, eşkenar üçgende her kenara çizilen kenarortay aynı zamanda yüksekliktir.</p>
<h3>Orta dikme köşeden geçer mi?</h3>
<p>Her zaman geçmez. O kenarın karşısındaki köşe, kenarın iki ucuna eşit uzaklıktaysa geçer.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> açı ölçme, dik açı, üçgen çeşitleri, üçgenin iç açıları toplamı.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html', 'w', encoding='utf-8').write(Y)
json.dump({"title": BASLIK, "adres_basligi": BASLIK.replace('ı', 'i').replace('İ', 'I'), "labels": ["7. Sınıf"],
           "content_dosya": f"blogger/yazilar/{AD}.html", "yayinla": True},
          open(f'{KOK}blogger/yeni/{AD}.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------- kapak: üç kenarortay ve G ----------
FA = ' font-family="DejaVu Sans"'
a, b, c = (205, 30), (25, 215), (330, 215)
d, e, f = orta(b, c), orta(a, c), orta(a, b)
G = kesisim(a, d, b, e)
o = ''.join([cok([a, b, c], '#d4eef2', KK, 4), cz(a, d, K, 4), cz(b, e, K, 4), cz(c, f, K, 4), tik(b, d, 1, KK, 9), tik(d, c, 1, KK, 9),
             tik(a, e, 2, KK, 9), tik(e, c, 2, KK, 9), tik(a, f, 3, KK, 9), tik(f, b, 3, KK, 9), nok(G, 10, KK, A),
             yazi(G[0] + 24, G[1] - 14, 'G', 28, A)])
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg', 'w', encoding='utf-8').write(
    f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o.replace(FA, "")}</svg>')
j = KOK + 'kaynak/gorsel/konular.json'
kayit = {"ad": AD, "etiket": "7. Sınıf · Matematik", "baslik": "Üçgenin Elemanları",
         "alt": "<b>Konu Özeti</b> + 20 Yeni Nesil Soru", "formul": "|<i>BD</i>| = |<i>DC</i>|", "tema": "lgs"}
with open('/home/claude/is/konular.lock', 'w') as kilit:
    fcntl.flock(kilit, fcntl.LOCK_EX)
    L = json.load(open(j, encoding='utf-8'))
    if not any(k['ad'] == AD for k in L):
        t = open(j, encoding='utf-8').read().rstrip()
        assert t.endswith(']')
        yeni = t[:-1].rstrip() + ',\n' + '\n'.join(' ' + l for l in json.dumps(kayit, ensure_ascii=False, indent=1).split('\n')) + '\n]\n'
        json.loads(yeni)
        open(j, 'w', encoding='utf-8').write(yeni)
print(len(re.sub('<[^>]+>', ' ', Y).split()), 'sözcük', olc)

# ---------- önizleme (400 px) ----------
P = Y.replace(S + '/gorsel/', 'file://' + KOK + 'gorsel/').replace(' loading="lazy"', '')
P = re.sub(r'<div class="mf-pdf" data-pdf="[^"]+"><a[^>]*>(.*?)</a></div>',
           r'<div style="border:2px dashed #007A91;border-radius:10px;padding:14px;margin:10px 0;text-align:center;color:#00525F;font-size:13px">PDF görüntüleyici: \1</div>', P)
open(ONIZ + 'onizleme.html', 'w', encoding='utf-8').write(
    f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px;line-height:1.3">{BASLIK}</h1>{P}</body>')
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={'width': 400, 'height': 860}, device_scale_factor=1)
    pg.goto('file://' + ONIZ + 'onizleme.html')
    pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ + 'onizleme.png', full_page=True)
    print('genişlik', pg.evaluate('document.documentElement.scrollWidth'))
    br.close()
