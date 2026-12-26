"""Veri ve İstatistik Konu Özeti – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
from statistics import mean, median, mode, stdev
assert mean([4, 7, 10]) == 7 and 5*8-4*7 == 12 and mean([60]*2+[90]) == 70
assert median([3, 9, 4, 7, 5]) == 5 and mode([2, 5, 5, 7, 2, 5]) == 5 and median([2, 4, 6, 10]) == 5
def q(v):
    v = sorted(v); n = len(v) // 2; return median(v[:n]), median(v[-n:])
assert 17-3 == 14 and q([2, 4, 6, 8, 10, 12, 14]) == (4, 12) and (lambda a: a[1]-a[0])(q([1, 3, 5, 7, 9, 11, 13, 15])) == 8
assert 18-10 == 8 and 40-5 == 35 and 100*3//4 >= 0 and 25*40//100 == 10
assert stdev([5, 5, 5]) == 0 and stdev([2, 4, 6]) == 2 and abs(stdev([3*x+1 for x in [2, 4, 6]]) - 6) < 1e-9
assert 12+18+10 == 40 and (60-45)*100//45 != 0 and (45-30)/30 == .5 and 8*5 == 40
assert 90*200//360 == 50 and 45*360//180 == 90 and 30*360//(360-90-150) > 0 and 15*360//(360-120-150) == 60
assert 3+7+5 == 15 and 5+8+7 == 20 and median([12, 15, 18, 21, 24, 27, 33]) == 21

S = [
 sayfa(0, 'Ortalama, toplam herkese eşit paylaştırılsaydı her birine düşecek değerdir.',
  (('4, 7 ve 10 sayılarının ortalaması kaçtır?', '7'), ('4 sayının ortalaması 7’dir. Bir sayı eklenince ortalama 8 oluyor. Eklenen sayı kaçtır?', '12'),
   ('Ağırlığı 2 olan sınavdan 60, ağırlığı 1 olandan 90 alan öğrencinin ortalaması kaçtır?', '70')),
  'Ortalamaya eşit bir sayı eklemek ortalamayı değiştirmez.'),
 sayfa(1, 'Medyan sıraya, mod tekrar sayısına bakar; uçtaki çok büyük bir değer medyanı pek oynatmaz.',
  (('3, 9, 4, 7, 5 verilerinin medyanı kaçtır?', '5'), ('2, 5, 5, 7, 2, 5 verilerinin modu kaçtır?', '5'),
   ('10, 2, 6, 4 verilerinin medyanı kaçtır?', '5')),
  'Medyan için veriler önce sıralanır.'),
 sayfa(2, 'Açıklık yalnız iki uca bakar; çeyrekler açıklığı ortadaki yarının ne kadar yayıldığını gösterir.',
  (('9, 3, 17, 8 verilerinin açıklığı kaçtır?', '14'), ('2, 4, 6, 8, 10, 12, 14 verilerinde Q₃ kaçtır?', '12'),
   ('1, 3, 5, 7, 9, 11, 13, 15 verilerinde çeyrekler açıklığı kaçtır?', '8')),
  'Tek sayıda veride medyan yarılara katılmaz.'),
 sayfa(3, 'Her parçada verilerin yaklaşık dörtte biri vardır; uzun parça yalnız daha yayılmış demektir.',
  (('Q₁ = 10, Q₃ = 18 olan kutu grafiğinde kutunun boyu kaçtır?', '8'), ('En küçük değeri 5, açıklığı 35 olan verinin en büyüğü kaçtır?', '40'),
   ('40 kişilik veride Q₁’in altında yaklaşık kaç kişi vardır?', '10')),
  'Her parçada yaklaşık aynı sayıda veri vardır.'),
 sayfa(4, 'Sabit eklemek bütün verileri birlikte kaydırır, aralarındaki uzaklık değişmez; çarpmak uzaklığı da büyütür.',
  (('5, 5, 5 verilerinin standart sapması kaçtır?', '0'), ('2, 4, 6 verilerinin standart sapması kaçtır?', '2'),
   ('Standart sapması 2 olan verilerin her biri 3 ile çarpılıp 1 eklenirse yeni standart sapma kaç olur?', '6')),
  'Kaydırma yayılımı değiştirmez.'),
 sayfa(5, 'Sütunun boyu ya da simge sayısı değeri gösterir; ölçeği okumadan karşılaştırma yapılamaz.',
  (('Üç sütunun değerleri 12, 18, 10 ise toplam kaçtır?', '40'), ('Satış 30’dan 45’e çıkarsa artış yüzde kaçtır?', '50'),
   ('Bir simge 8 kitabı gösteriyorsa 5 simge kaç kitaptır?', '40')),
  'Yüzde artışta payda eski değerdir.'),
 sayfa(6, 'Tam daire bütün veriyi temsil eder; dilimin açısı bütündeki payı kadardır.',
  (('200 kişilik grupta 90°’lik dilim kaç kişidir?', '50'), ('180 öğrencinin 45’i servis kullanıyor. Dilimin açısı kaç derecedir?', '90'),
   ('Üç dilimin ikisi 120° ve 150°’dir. Üçüncü dilim 15 kişiyse toplam kaç kişidir?', '60')),
  'Açı kişi sayısı değildir; orana çevrilir.'),
 sayfa(7, 'Histogram aralıktaki veri sayısını verir, tek tek değerleri vermez; dal–yaprak değerleri de saklar.',
  (('Sıklıkları 3, 7, 5 olan histogramda toplam veri sayısı kaçtır?', '15'), ('“1 | 2 5 8” ve “2 | 1 4 7” satırlarında 20’den büyük kaç veri vardır?', '3'),
   ('“1 | 2 5 8”, “2 | 1 4 7”, “3 | 3” verilerinin medyanı kaçtır?', '21')),
  'Tekrar eden yapraklar ayrı verilerdir.'),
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

def sutun(vals, ad):
    m = max(vals)
    g = [ln(6, 52, 10 + 34 * len(vals), 52)]
    for i, (v, a) in enumerate(zip(vals, ad)):
        h = 36 * v / m
        x = 12 + 34 * i
        g += [f'<rect x="{x}" y="{52-h:.1f}" width="24" height="{h:.1f}" fill="#b7c4ff" stroke="{C}"/>', t(x + 12, 48 - h, str(v)), t(x + 12, 64, a)]
    return sv(14 + 34 * len(vals), 68, *g)


def daire(acilar, adlar):
    import math
    g, a = [], 0
    for d, ad in zip(acilar, adlar):
        p = lambda u, r=30: (round(34 + r * math.sin(math.radians(u)), 1), round(34 - r * math.cos(math.radians(u)), 1))
        (x1, y1), (x2, y2), (tx, ty) = p(a), p(a + d), p(a + d / 2, 18)
        g += [f'<path d="M34 34L{x1} {y1}A30 30 0 {int(d > 180)} 1 {x2} {y2}z" fill="{Z}" stroke="{C}"/>', t(tx, ty + 4, ad)]
        a += d
    return sv(68, 68, *g)


S[3] = sekilli(S[3], {0: sv(170, 40, ln(10, 20, 40, 20), ln(120, 20, 160, 20), kt(40, 8, 80, 24), ln(72, 8, 72, 32), t(40, 40, '10'), t(120, 40, '18'))})
S[5] = sekilli(S[5], {0: sutun([12, 18, 10], 'ABC')})
S[6] = sekilli(S[6], {2: daire([120, 150, 90], ['120°', '150°', '?'])})
S[7] = sekilli(S[7], {0: sutun([3, 7, 5], ['I', 'II', 'III']), 2: tab(['1', '2 5 8'], ['2', '1 4 7'], ['3', '3'])})
bitir('tyt-veri-ve-istatistik-konu-ozeti', 'Veri ve İstatistik',
      ['Ortalama', 'Medyan ve mod', 'Çeyrekler', 'Standart sapma', 'Grafikler'], S)
