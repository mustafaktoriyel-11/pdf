"""Olasılık Konu Özeti – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
import os, sys, json, re
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ozet_yeni import *
k = kesir
ESKI = json.load(open(os.path.join(D, 'eski.json'), encoding='utf-8'))
EK = '''<style>
.kural{font-size:14.5px;line-height:21px;align-self:stretch}
.tb th{color:var(--lacivert)}
.tb td,.tb th{height:auto;padding:2px 13px}.tb td{height:25px}
.tb.sol td:first-child{font-weight:400;text-align:left}.tb.sol td:last-child{font-weight:700;color:var(--lacivert)}
.tb.yatay td:first-child,.tb td:first-child b{color:var(--lacivert)}
.tb .frac{font-size:.8em}
.cev{border-collapse:collapse;font-size:13.5px}
.cev td{padding:0 10px;height:22px;border-bottom:1px solid var(--kenar)}.cev tr:last-child td{border-bottom:0}
.cev .ok{color:var(--mavi);font-weight:700}.cev .m{font-weight:700;color:var(--lacivert);min-width:110px}
.alt-not{text-align:center;font-size:13px;color:#5a628f}
.ust-k .yan:has(table){display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}.ust-k .yan .tb td,.ust-k .yan .tb th{padding:2px 9px}
.soz{text-align:center;font-size:13px;line-height:18px;margin:2px 0 6px;min-height:36px;font-weight:400}
.fark{text-align:center;font-weight:700;font-size:14.5px;margin-top:5px}
.akis{display:flex;align-items:center;justify-content:center;gap:10px}
.dg{border:1.5px solid var(--mavi);background:var(--mz1);border-radius:8px;padding:3px 14px;text-align:center;font-size:12px;min-width:78px}
.dg b{display:block;font-size:16px;color:var(--lacivert)}
.ok_{display:flex;flex-direction:column;align-items:center;font-size:11.5px;line-height:14px;color:#5a628f}
.ok_ i{font-style:normal;font-size:18px;color:var(--mavi);line-height:18px}
.akis-not{text-align:center;font-size:14px}
.dort{display:grid;grid-template-columns:1fr 1fr;align-self:stretch}
.tz{padding:4px 10px;text-align:center;font-size:13px;line-height:19px}
.tz:nth-child(even){border-left:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}
.tz .et{display:block;text-align:left;font-size:12.5px}.tz p{margin:2px 0 4px;text-align:left}
.tz .s{font-weight:700}.tz .yanlis{background:#fff5f5;border-radius:6px}.tz .dogru{background:var(--mz1);border-radius:6px}
.fml{display:flex;justify-content:center;gap:16px}.fml>span{border:1.5px solid var(--kenar);background:var(--mz1);border-radius:8px;padding:3px 16px;font-weight:700;font-size:16px;color:var(--lacivert);display:flex;align-items:center;gap:5px}
.pist{display:flex;justify-content:center;gap:90px}.tz .n{font-size:12px;color:#5a628f}
.tz svg{display:block;margin:0 auto}.tz .sc{display:flex;gap:18px;justify-content:center;font-weight:700;background:#fff5f5;border-radius:6px;padding:2px}
</style>'''


def blok(s, i):
    d = 0
    for m in re.finditer(r'<div\b|</div>', s[i:]):
        d += 1 if m.group() != '</div>' else -1
        if d == 0:
            return s[i:i + m.end()]
    raise ValueError


def ust_parca(i):
    u = ESKI[i]['ust']
    if '<div class="tz">' in u:
        return '<div class="dort">' + ''.join(blok(u, m.start()) for m in re.finditer(r'<div class="tz">', u)) + '</div>'
    if u.startswith(('<div class="ust-k">', '<div class="ust">', '<div class="govde">')):
        u = u[u.index('>') + 1:-6]
    return u


def sayfa(i, nd, dene, hn, hata_=None, on='', ust=None, ornekler=None):
    o = ESKI[i]
    h = hata_ or o['hata']
    orn = ornekler or o['ornek']
    iki = f'<div class="iki">{"".join(orn)}</div>' if orn else ''
    return (f'<div class="kutu"><div class="bas">{i + 1}. {o["ad"]}</div><div class="ic"><div class="ust-k">{on}{ust or ust_parca(i)}{neden(nd)}</div>'
            f'{iki}{denemeler(*dene)}{sik_hata(h[0], hn, h[1], h[2])}</div></div>')


def bitir(pid, konu, altlar, sayfalar):
    assert len(sayfalar) == len(ESKI), 'konu düştü'
    yaz_ozet(D, pid, konu, altlar, sayfalar)
    y = os.path.join(D, 'konu-ozeti.html')
    h = open(y, encoding='utf-8').read().replace('</head>', EK + '</head>', 1)
    open(y, 'w', encoding='utf-8').write(h)




# ---- cevap denetimi ----
from itertools import product, combinations, permutations
from fractions import Fraction as F
def P(u, k, b=lambda x: True):
    u = [x for x in u if b(x)]; return F(sum(1 for x in u if k(x)), len(u))
Z = range(1, 7)
assert P(Z, lambda x: x % 2 == 0) == F(1, 2) and P(range(1, 21), lambda x: x % 4 == 0) == F(1, 4) and P(product('YT', repeat=3), lambda p: p.count('T') == 2) == F(3, 8)
assert 1-F(3, 10) == F(7, 10) and P(product('YT', repeat=3), lambda p: 'T' in p) == F(7, 8) and P(product(Z, Z), lambda p: 6 in p) == F(11, 36)
assert P(product(Z, Z), lambda p: p[0] == p[1]) == F(1, 6) and P(product(Z, Z), lambda p: sum(p) == 7) == F(1, 6) and P(product(Z, Z), lambda p: (p[0]*p[1]) % 2 == 0) == F(3, 4)
assert P(Z, lambda x: x < 3 or x > 5) == F(1, 2) and P(range(1, 11), lambda x: x % 2 == 0 or x % 5 == 0) == F(3, 5) and F(1, 3)+F(1, 2)-F(2, 3) == F(1, 6)
assert F(1, 2)*F(1, 3) == F(1, 6) and F(1, 2)**2 == F(1, 4) and 1-F(1, 3)*F(1, 4) == F(11, 12)
def cek(t): return permutations(t, 2)
assert P(cek('KKKMM'), lambda p: p == ('K', 'K')) == F(3, 10) and P(cek('KKKMM'), lambda p: p[0] != p[1]) == F(3, 5) and P(cek('AAAASS'), lambda p: p[1] == 'S') == F(1, 3)
assert P(combinations('ABCD', 2), lambda s: 'A' in s) == F(1, 2) and P(combinations('KKKEE', 2), lambda s: s == ('E', 'E')) == F(1, 10)
assert P(permutations('ABCD'), lambda p: abs(p.index('A')-p.index('B')) == 1) == F(1, 2)
assert P(Z, lambda x: x == 2, lambda x: x % 2 == 0) == F(1, 3) and F(6, 10) == F(3, 5)
assert P(product(Z, Z), lambda p: 6 in p, lambda p: sum(p) == 9) == F(1, 2)
assert F(3, 8) == F(3-0, 8) and F(10-4, 10) == F(3, 5) and F(60-45, 60) == F(1, 4)
assert F(1, 4) == F(90, 360) and F(36-16, 36) == F(5, 9)

S = [
 sayfa(0, 'Sonuçların şansı eşitse olasılık, istenen sonuçların tüm sonuçlar içindeki payıdır.',
  (('Hilesiz zarda çift sayı gelme olasılığı kaçtır?', k(1, 2)), ('1’den 20’ye numaralı kartlardan çekilenin 4’ün katı olma olasılığı kaçtır?', k(1, 4)),
   ('3 hilesiz para atılıyor. Tam iki tura gelme olasılığı kaçtır?', k(3, 8))),
  'YT ile TY ayrı sonuçlardır.'),
 sayfa(1, 'Bir olay ya gerçekleşir ya gerçekleşmez; iki olasılığın toplamı bu yüzden 1’dir.',
  (('Yağmur yağma olasılığı 0,3 ise yağmama olasılığı kaçtır?', '0,7'), ('3 para atışında en az bir tura gelme olasılığı kaçtır?', k(7, 8)),
   ('İki zar atılıyor. En az birinin 6 gelme olasılığı kaçtır?', k(11, 36))),
  '“En az bir olsun”un tersi “hiç olmasın”dır.'),
 sayfa(2, 'İlk aşamanın her sonucu ikinci aşamanın her sonucuyla eşleşir.',
  (('İki zarın aynı gelme olasılığı kaçtır?', k(1, 6)), ('İki zarın toplamının 7 gelme olasılığı kaçtır?', k(1, 6)),
   ('İki zarın çarpımının çift gelme olasılığı kaçtır?', k(3, 4))),
  '(1, 2) ile (2, 1) ayrı durumlardır.'),
 sayfa(3, 'İki olayın ortak sonuçları iki toplamda da yer alır; bir kopyasını çıkarırsın.',
  (('Zarda 3’ten küçük ya da 5’ten büyük gelme olasılığı kaçtır?', k(1, 2)), ('1’den 10’a kadar bir sayının 2’ye veya 5’e bölünme olasılığı kaçtır?', k(3, 5)),
   (f"P(A) = {k(1, 3)}, P(B) = {k(1, 2)}, P(A ∪ B) = {k(2, 3)} ise P(A ∩ B) kaçtır?", k(1, 6))),
  'Ortak kısım iki kez sayılmıştır.'),
 sayfa(4, 'Bağımsız olaylarda biri, ötekinin örnek uzayını daraltmaz; oranlar doğrudan çarpılır.',
  (('Para tura ve zar 5 ya da 6 gelsin. Olasılık kaçtır?', k(1, 6)), ('İki para atışının ikisinin de tura gelme olasılığı kaçtır?', k(1, 4)),
   (f"Bir hedefi Ali {k(2, 3)}, Ece {k(3, 4)} olasılıkla vuruyor. İkisi birer atış yaparsa hedefin vurulma olasılığı kaçtır?", k(11, 12))),
  'Paranın hafızası yoktur; her atış yeniden yarı yarıyadır.'),
 sayfa(5, 'Çekilen geri konmayınca torba değişir; ikinci dalın oranı ilk sonuca göre yazılır.',
  (('3 kırmızı, 2 mavi toptan geri atmadan 2 top çekiliyor. İkisinin de kırmızı olma olasılığı kaçtır?', k(3, 10)), ('Aynı torbadan çekilen iki topun farklı renkte olma olasılığı kaçtır?', k(3, 5)),
   ('4 sağlam, 2 bozuk ampulden geri atmadan 2 ampul alınıyor. İkincinin bozuk olma olasılığı kaçtır?', k(1, 3))),
  'İlk top alınınca hem S hem toplam bir azalır.'),
 sayfa(6, 'Pay ve payda aynı örnek uzaydan sayılırsa oran doğru çıkar.',
  (('A, B, C, D’den 2 kişi seçiliyor. A’nın seçilme olasılığı kaçtır?', k(1, 2)), ('3 kız, 2 erkekten seçilen 2 kişinin ikisinin de erkek olma olasılığı kaçtır?', k(1, 10)),
   ('4 kişi sıraya giriyor. A ile B’nin yan yana olma olasılığı kaçtır?', k(1, 2))),
  '3 ikiliden 2’sinde A vardır.'),
 sayfa(7, 'Verilen bilgi bazı sonuçları imkânsız yapar; yeni örnek uzay yalnız B’dir.',
  (('Zarın çift geldiği biliniyor. 2 olma olasılığı kaçtır?', k(1, 3)), ('10 gözlüklünün 6’sı kızdır. Seçilen gözlüklünün kız olma olasılığı kaçtır?', k(3, 5)),
   ('İki zarın toplamı 9 gelmiştir. Zarlardan birinin 6 olma olasılığı kaçtır?', k(1, 2))),
  'Paydaya bütün uzay değil, B yazılır.'),
 sayfa(8, 'Sürekli bir aralıkta sonuçlar sayılamaz; şans uzunlukla orantılıdır.',
  (('8 cm’lik çubukta rastgele noktanın ilk 3 cm’de olma olasılığı kaçtır?', k(3, 8)), ('[0, 10] aralığından seçilen x’in 4’ten büyük olma olasılığı kaçtır?', k(3, 5)),
   ('Otobüs saat başlarında kalkıyor. Rastgele bir anda gelen yolcunun en çok 15 dk bekleme olasılığı kaçtır?', k(1, 4))),
  'Gerçek sayılar sayılmaz, uzunluk ölçülür.'),
 sayfa(9, 'Nokta her küçük bölgeye alanı kadar şansla düşer.',
  (('4 eş parçalı hedefte 1 parça boyalı. Boyalıya isabet olasılığı kaçtır?', k(1, 4)), ('Daire şeklindeki çarkta 90°’lik dilime gelme olasılığı kaçtır?', k(1, 4)),
   ('Kenarı 6 olan karenin ortasında kenarı 4 olan kare var. Seçilen noktanın iki kare arasında olma olasılığı kaçtır?', k(5, 9))),
  'Alan yarıçapın karesiyle büyür.'),
]

# ---- "Sen dene" şekilleri (işlem alanının sağında) ----
def sekilli(s, sekiller):
    par = s.split('İşlem alanın</span>')
    assert len(par) == 4
    for i, g in sekiller.items():
        par[i + 1] = f'<div style="align-self:flex-end;margin:-18px 8px 2px 0;line-height:0">{g}</div>' + par[i + 1]
    return 'İşlem alanın</span>'.join(par)


C, A_, Z = '#1e3fd8', '#0b1a7a', '#f3f5ff'


def sv(w, h, *g):
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="DejaVu Sans" font-size="11">{"".join(g)}</svg>'


def t(x, y, m, r=A_, a='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{r}" font-weight="700">{m}</text>'


def ln(a, b, c, d, r=A_, k=1.6):
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{r}" stroke-width="{k}"/>'


def ok(a, b, c, d, r=C):
    import math
    u = math.atan2(d - b, c - a)
    uc = ' '.join(f'{c - 7 * math.cos(u + s):.1f},{d - 7 * math.sin(u + s):.1f}' for s in (.45, -.45))
    return ln(a, b, c, d, r) + f'<polygon points="{c},{d} {uc}" fill="{r}"/>'


def dr(x, y, rr=4, dolu=C):
    return f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{dolu}" stroke="{C}" stroke-width="1.5"/>'


def kt(x, y, w, h, m=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{Z}" stroke="{C}" stroke-width="1.4"/>' + (t(x + w / 2, y + h / 2 + 4, m) if m else '')


def sema(sol, sag, oklar, W=150):
    """Ok şeması: sol ve sağ elemanlar, oklar (i, j)."""
    n = max(len(sol), len(sag))
    H = 16 * n + 14
    g = [f'<ellipse cx="{x}" cy="{H/2}" rx="20" ry="{H/2-1}" fill="{Z}" stroke="{C}"/>' for x in (24, W - 24)]
    yy = lambda L, i: H / 2 + (i - (len(L) - 1) / 2) * 16
    g += [t(24, yy(sol, i) + 4, v) for i, v in enumerate(sol)] + [t(W - 24, yy(sag, i) + 4, v) for i, v in enumerate(sag)]
    g += [ok(34, yy(sol, i), W - 34, yy(sag, j)) for i, j in oklar]
    return sv(W, H, *g)


def cubuk(n, dolu=0, ad='', alt='', w=150, x0=0):
    b = w / n
    g = [f'<rect x="{2+i*b:.1f}" y="14" width="{b:.1f}" height="14" fill="{"#b7c4ff" if x0 <= i < x0+dolu else Z}" stroke="{C}"/>' for i in range(n)]
    return sv(w + 4, 42, *g, t(2 + w / 2, 10, ad), t(2 + w / 2, 39, alt))


def satirlar(*s):
    """(ad, [parça yazıları]) satırları: çubuk modeli."""
    g = []
    for j, (ad, par) in enumerate(s):
        y = 2 + j * 20
        g.append(t(46, y + 12, ad, A_, 'end'))
        x = 52
        for p in par:
            g.append(kt(x, y, 30, 16, p))
            x += 30
    return sv(56 + 30 * max(len(p) for _, p in s), 20 * len(s) + 2, *g)


def zincir(kutular, oklar):
    g, x = [], 2
    for i, m in enumerate(kutular):
        w = 9 * max(len(m), 2) + 8
        g.append(kt(x, 14, w, 22, m))
        x += w
        if i < len(oklar):
            g += [ok(x + 3, 25, x + 41, 25), t(x + 22, 12, oklar[i])]
            x += 44
    return sv(x + 2, 40, *g)


def tab(*satir):
    r = ''.join('<tr>' + ''.join(f'<td style="border:1px solid #b7c4ff;padding:0 9px;text-align:center">{v}</td>' for v in s) + '</tr>' for s in satir)
    return f'<table style="border-collapse:collapse;font-size:10.5px;line-height:14px;background:#fff">{r}</table>'


def yol(sol, sag, ust, yon2=-1, x2=206):
    return sv(220, 50, ln(8, 34, 212, 34), dr(14, 34), dr(x2, 34), ok(14, 24, 48, 24), ok(x2, 24, x2 + 34 * yon2, 24),
              t(31, 16, sol), t(x2 + 17 * yon2, 16, sag), t(110, 47, ust))


def cizgi(uclar, araliklar=()):
    """Zaman çizgisi: (x, alt yazı) noktaları, (x1, x2, üst yazı) okları."""
    g = [ln(8, 24, 212, 24)]
    for x, m in uclar:
        g += [dr(x, 24), t(x, 41, m)]
    for a, b, m in araliklar:
        g += [ok(a + 5, 14, b - 5, 14), t((a + b) / 2, 10, m)]
    return sv(220, 44, *g)


def depo(*d):
    g = []
    for i, (oran, ad, alt) in enumerate(d):
        x = 8 + i * 66
        h = 34 * oran
        g += [f'<rect x="{x}" y="{4+34-h:.1f}" width="42" height="{h:.1f}" fill="#b7c4ff"/>', f'<path d="M{x} 4v34h42V4" fill="none" stroke="{A_}" stroke-width="1.6"/>',
              t(x + 21, 17, ad), t(x + 21, 50, alt)]
    return sv(66 * len(d) + 4, 54, *g)


def cark(a, b, ra, rb):
    def bir(x, r, m):
        return (f'<circle cx="{x}" cy="32" r="{r}" fill="{Z}" stroke="{C}" stroke-width="5" stroke-dasharray="3 3"/>'
                f'<circle cx="{x}" cy="32" r="{r-3}" fill="{Z}" stroke="{C}"/>' + t(x, 36, m))
    return sv(16 + 2 * (ra + rb), 64, bir(6 + ra, ra, a), bir(10 + 2 * ra + rb, rb, b))

def yuva(n, ic=()):
    return sv(30 * n + 4, 24, *[kt(2 + 30 * i, 2, 26, 20, ic[i] if i < len(ic) else '') for i in range(n)])


def nokta_(*p):
    return ''.join(dr(x, y, 3) for x, y in p)


def izgara(n, m, b=18):
    g = [ln(4, 4 + i * b, 4 + n * b, 4 + i * b) for i in range(m + 1)] + [ln(4 + j * b, 4, 4 + j * b, 4 + m * b) for j in range(n + 1)]
    return sv(n * b + 8, m * b + 8, *g)


def masa_(n):
    import math
    g = [f'<circle cx="34" cy="34" r="20" fill="{Z}" stroke="{C}" stroke-width="1.5"/>']
    g += [dr(round(34 + 28 * math.cos(2 * math.pi * i / n), 1), round(34 + 28 * math.sin(2 * math.pi * i / n), 1), 4, '#fff') for i in range(n)]
    return sv(68, 68, *g)


def cubuk_uz(uz, a, b, ad):
    X = lambda v: 12 + v * 160 / uz
    return sv(188, 38, ln(X(0), 18, X(uz), 18), f'<line x1="{X(a)}" y1="18" x2="{X(b)}" y2="18" stroke="{C}" stroke-width="6" opacity=".5"/>',
              dr(X(0), 18, 3), dr(X(uz), 18, 3), t(X(0), 33, '0'), t(X(uz), 33, str(uz)), t((X(a) + X(b)) / 2, 10, ad))


def top(*renk):
    return sv(18 * len(renk) + 12, 30, f'<path d="M3 4v18q0 5 5 5h{18*len(renk)-4}q5 0 5-5V4" fill="none" stroke="{A_}" stroke-width="1.5"/>',
              *[f'<circle cx="{15+18*i}" cy="17" r="8" fill="{"#b7c4ff" if r in "KB" else "#fff"}" stroke="{C}"/>' + t(15 + 18 * i, 21, r) for i, r in enumerate(renk)])

def venn(sol='', orta='', sag='', A='A', B='B'):
    return sv(150, 62, f'<rect x="1" y="1" width="148" height="60" fill="none" stroke="{A_}"/>', t(10, 13, 'E'),
              f'<circle cx="58" cy="33" r="27" fill="{C}" fill-opacity=".08" stroke="{C}"/><circle cx="94" cy="33" r="27" fill="{C}" fill-opacity=".08" stroke="{C}"/>',
              t(27, 58, A), t(125, 58, B), t(47, 37, sol), t(76, 37, orta), t(106, 37, sag))


S[3] = sekilli(S[3], {2: venn('', '?', '')})
S[5] = sekilli(S[5], {0: top('K', 'K', 'K', 'M', 'M'), 2: top('S', 'S', 'S', 'S', 'B', 'B')})
S[8] = sekilli(S[8], {0: cubuk_uz(8, 0, 3, 'istenen'), 1: cubuk_uz(10, 4, 10, 'x &gt; 4')})
S[9] = sekilli(S[9], {0: sv(48, 48, f'<rect x="4" y="4" width="20" height="20" fill="#b7c4ff"/>', izgara(2, 2, 20)),
    1: sv(56, 56, f'<circle cx="28" cy="28" r="25" fill="{Z}" stroke="{C}"/>', f'<path d="M28 28V3A25 25 0 0 1 53 28z" fill="#b7c4ff" stroke="{C}"/>'),
    2: sv(86, 60, kt(4, 2, 56, 56), f'<rect x="13" y="11" width="38" height="38" fill="#fff" stroke="{C}"/>', t(32, 33, '4'), t(73, 33, '6'))})
bitir('tyt-olasilik-konu-ozeti', 'Olasılık',
      ['Tümleyen', '“Veya”', 'Bağımsız', 'Koşullu', 'Geometrik olasılık'], S)
