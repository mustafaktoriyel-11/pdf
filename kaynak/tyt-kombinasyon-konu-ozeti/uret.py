"""Kombinasyon Konu Özeti – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
from itertools import combinations, product
from math import comb as C
def say(u, k=lambda x: True): return sum(1 for x in u if k(x))
assert C(5, 2) == 10 and C(4, 2) == 6 and C(5, 2)*C(4, 1) + C(5, 3) == 50
assert C(7, 5) == 21 == C(7, 2) and [n for n in range(2, 40) if C(n, 2) == C(n, 3)] == [5] and C(5, 2)+C(5, 3) == 20 and C(6, 3) == 20
assert say(combinations(range(6), 3), lambda s: 0 in s) == 10 and say(combinations(range(7), 3), lambda s: 0 not in s) == 20
assert say(combinations(range(8), 4), lambda s: (0 in s) != (1 in s)) == 40
assert say(combinations('EEEEKKK', 2), lambda s: 'K' in s) == 15
assert say(combinations('EEEEEKKKK', 3), lambda s: s.count('K') >= 2) == 34
assert say(combinations('MMMMFFF', 3), lambda s: len(set(s)) == 2) == 30
assert C(5, 2) == 10 and C(6, 3)//2 == 10 and C(6, 2)*C(4, 2)//6 == 15
def dag(n, r, a=0): return say(product(range(n+1), repeat=r), lambda p: sum(p) == n and min(p) >= a)
assert dag(3, 2) == 4 and dag(5, 3, 1) == 6 and dag(6, 3) == 28
assert C(5, 2) == 10 and C(6, 3) - C(4, 3) == 16 and C(4, 1)*C(3, 2) + C(3, 1)*C(4, 2) == C(7, 3) - C(4, 3) - C(3, 3) == 30
assert C(6, 2)-6 == 9 and C(5, 2) == 10 and [n for n in range(4, 30) if C(n, 2)-n == 20] == [8]
assert C(3, 2)*C(3, 2) == 9 and C(4, 2) == 6 and C(4, 2)*C(4, 2) == 36
assert sum(C(4, i) for i in range(5)) == 16 and C(5, 2) == 10 and C(6, 3)*2**3 == 160

S = [
 sayfa(0, 'Seçimde aynı grubun sıraları tek sayılır; bu yüzden permütasyon r!’e bölünür.',
  (('5 kişiden 2’si kaç türlü seçilir?', '10'), ('4 farklı meyveden 2’siyle kaç çeşit salata yapılır?', '6'),
   ('5 kız ve 4 erkekten; 2 kız 1 erkek ya da 3 kız olacak biçimde kaç ekip kurulur?', '50')),
  'Nöbetçiler arasında sıra yoktur: 2! ile bölünür.'),
 sayfa(1, 'Her seçim, dışarıda kalanların da seçimidir; bu yüzden C(n, r) = C(n, n − r) olur.',
  (('C(7, 5) kaçtır?', '21'), ('C(n, 2) = C(n, 3) ise n kaçtır?', '5'), ('C(5, 2) + C(5, 3) toplamı kaçtır?', '20')),
  'Toplamları 10 olan iki alt küme sayısı da eşittir.'),
 sayfa(2, 'Kesinleşen kişi için karar verilmiştir; yalnız kalan yerler ve kalan adaylar sayılır.',
  (('6 kişiden 3’ü seçilecek, Ali kesin seçilecekse kaç seçim vardır?', '10'), ('7 kişiden 3’ü seçilecek, Ece seçilmeyecekse kaç seçim vardır?', '20'),
   ('8 kişiden 4’ü seçilecek; A ile B’den yalnız biri olacaksa kaç seçim vardır?', '40')),
  'Ali yerini aldı: 6 aday ve 2 yer kalır.'),
 sayfa(3, '“En az” durumların çoğunu kapsar; istenmeyen azı tümünden çıkarmak kısa yoldur.',
  (('4 erkek, 3 kızdan 2 kişi seçilecek. En az 1 kız olan kaç seçim vardır?', '15'), ('5 erkek, 4 kızdan 3 kişi seçilecek. En az 2 kız olan kaç seçim vardır?', '34'),
   ('4 matematik ve 3 fizik kitabından, her iki dersten de bulunan 3 kitap kaç türlü seçilir?', '30')),
  '1 kızlı seçimler de “en az 2”ye girmez.'),
 sayfa(4, 'Grupların adı yoksa yer değiştirmeleri yeni bir ayrım vermez.',
  (('5 kişi 3 ve 2 kişilik iki gruba kaç türlü ayrılır?', '10'), ('6 kişi 3’er kişilik iki isimsiz gruba kaç türlü ayrılır?', '10'),
   ('6 kişi 2’şer kişilik üç isimsiz takıma kaç türlü ayrılır?', '15')),
  'Gruplar farklı büyüklükte olduğundan 2!’e bölünmez.'),
 sayfa(5, 'Nesneler özdeş olduğundan dağıtımı yıldızların arasına ayraç koymak gibi sayarsın.',
  (('3 özdeş kalem 2 çocuğa kaç türlü dağıtılır?', '4'), ('5 özdeş top 3 kutuya, her kutuda en az 1 top olacak biçimde kaç türlü dağıtılır?', '6'),
   ('x + y + z = 6 denkleminin doğal sayılarda kaç çözümü vardır?', '28')),
  'Özdeş toplarda yalnız kutudaki adet önemlidir.'),
 sayfa(6, 'İki nokta bir doğru belirler; aynı doğrudaki noktalar hep aynı doğruyu verir.',
  (('Hiçbir üçü doğrusal olmayan 5 nokta kaç doğru belirtir?', '10'), ('4’ü doğrusal 6 nokta ile kaç üçgen çizilir?', '16'),
   ('Paralel iki doğrudan birinde 4, ötekinde 3 nokta vardır. Bu noktalarla kaç üçgen çizilir?', '30')),
  'Ortak doğru bir kez geri eklenir.'),
 sayfa(7, 'n noktanın ikililerinden n tanesi kenardır; geriye köşegenler kalır.',
  (('Altıgenin kaç köşegeni vardır?', '9'), ('5 takım birbiriyle birer kez oynarsa kaç maç yapılır?', '10'),
   ('Köşegen sayısı 20 olan çokgen kaç kenarlıdır?', '8')),
  '10 ikilinin 5’i beşgenin kenarıdır.'),
 sayfa(8, 'Dikdörtgeni iki yatay ve iki düşey çizgi belirler; en kısa yolda yalnız adımların sırası değişir.',
  (('2 × 2 birim kareli şekilde kaç dikdörtgen vardır?', '9'), ('2 sağ ve 2 yukarı adımla kaç farklı en kısa yol vardır?', '6'),
   ('3 × 3 birim kareli şekilde kaç dikdörtgen vardır?', '36')),
  'Adımların yeri seçilir, adımlar çarpılmaz.'),
 sayfa(9, '(x + y)ⁿ çarpımında her parantezden x ya da y alınır; y’yi hangi r parantezden aldığını seçersin.',
  (('Pascal üçgeninde n = 4 satırının toplamı kaçtır?', '16'), ('(x + y)⁵ açılımında x³y² teriminin katsayısı kaçtır?', '10'),
   ('(x + 2)⁶ açılımında x³’lü terimin katsayısı kaçtır?', '160')),
  'Katsayılar toplamı için değişkene 1 yazılır.'),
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

S[5] = sekilli(S[5], {0: yuva(3, ['★', '★', '★']), 1: top(' ', ' ', ' ', ' ', ' ')})
S[6] = sekilli(S[6], {0: sv(90, 56, nokta_((14, 40), (30, 10), (60, 8), (78, 34), (48, 48))),
    1: sv(120, 46, ln(4, 36, 116, 36), nokta_((14, 36), (42, 36), (70, 36), (98, 36), (40, 12), (80, 8))),
    2: sv(120, 46, ln(4, 8, 116, 8), ln(4, 38, 116, 38), nokta_((16, 8), (44, 8), (72, 8), (100, 8), (30, 38), (60, 38), (90, 38)))})
S[7] = sekilli(S[7], {0: sv(70, 62, f'<polygon points="20,4 50,4 66,31 50,58 20,58 4,31" fill="{Z}" stroke="{C}" stroke-width="1.5"/>')})
S[8] = sekilli(S[8], {0: izgara(2, 2), 1: sv(62, 56, izgara(2, 2, 22), t(5, 55, 'A'), t(58, 10, 'B')), 2: izgara(3, 3, 16)})
bitir('tyt-kombinasyon-konu-ozeti', 'Kombinasyon',
      ['Seçme', 'Özellikler', 'Gruplama', 'Dağıtım', 'Geometri', 'Binom'], S)
