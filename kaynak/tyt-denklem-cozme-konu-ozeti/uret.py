"""Denklem Çözme – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
.tz .s{font-weight:700}.tz .n{font-size:12px;color:#5a628f}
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
    if u.startswith('<div class="ust-k">') or u.startswith('<div class="ust">'):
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
def coz(f, ara=range(-500, 501)):
    s = [x for x in ara if f(F(x))]
    assert len(s) == 1, s
    return s[0]
assert coz(lambda x: 3*x+7 == 22) == 5 and coz(lambda x: 5*x-8 == 2*x+13) == 7 and coz(lambda x: 4*x-7 == 2*x+9) == 8
assert coz(lambda x: 3*(x-2) == 18) == 8 and coz(lambda x: x/3+x/4 == 14) == 24 and coz(lambda x: (2*x-1)/3-(x-4)/2 == 4) == 14
assert not any(2*(x+3) == 2*x+5 for x in range(-99, 99)) and all(3*x+6 == 3*x+6 for x in range(9)) and 3+6 == 9
R = range(-30, 31)
assert [(x, y) for x in R for y in R if x+y == 10 and x-y == 4] == [(7, 3)]
assert [(x, y) for x in R for y in R if y == 2*x and x+y == 12] == [(4, 8)]
assert [x*y for x in R for y in R if 2*x+3*y == 16 and 3*x-y == 2] == [8]
assert {x+y for x in R for y in R if 2*x+y == 11 and x+2*y == 13} == {8}
assert [a+b+c for a in R for b in R for c in R if a+2*b == 12 and b+2*c == 9 and c+2*a == 15] == [12]
assert coz(lambda x: 4*x+6 == 30) == 6 and coz(lambda x: x+(x+1)+(x+2) == 48)+2 == 17 and 50-coz(lambda s: s+3*s+2 == 50) == 38
assert coz(lambda x: 3*(8-x)+5*x == 34) == 5 and coz(lambda x: 50*x+20*(12-x) == 390) == 5 and coz(lambda d: 5*d-2*(20-d) == 65) == 15
assert 12+7 == 19 and coz(lambda t: 38+t == 3*(10+t)) == 4 and coz(lambda b: b-4 == 2*((29-b)-4)) == 18
assert F(360, 120) == 3 and 1/(F(1, 6)+F(1, 12)) == 4 and coz(lambda t: 90*t == 60*(t+2)) == 4
assert 3*4+5 == 17 and coz(lambda x: 40+15*x == 250) == 14 and coz(lambda t: 200+t == 80+F(5, 2)*t) == 80

S = [
 sayfa(0, 'Eşitlik dengede bir terazidir: iki kefeye aynı işlemi yaparsan denge bozulmaz.',
  (('3x + 7 = 22 ise x kaçtır?', '5'), ('5x − 8 = 2x + 13 ise x kaçtır?', '7'),
   ('Bir sayının 4 katının 7 eksiği, 2 katının 9 fazlasına eşittir. Bu sayı kaçtır?', '8')),
  '−x = 8 ise iki tarafı −1 ile çarp.'),
 sayfa(1, 'Her terimi paydaların EKOK’uyla çarpınca kesirler gider, eşitlik ise korunur.',
  (('3(x − 2) = 18 ise x kaçtır?', '8'), (f"{k('x', 3)} + {k('x', 4)} = 14 ise x kaçtır?", '24'),
   (f"{k('2x − 1', 3)} − {k('x − 4', 2)} = 4 ise x kaçtır?", '14')),
  'Parantezin önündeki −2, içerideki her terimle çarpılır.'),
 sayfa(2, 'x’li terimler birbirini götürürse geriye sayılar kalır: eşitlik doğruysa her x sağlar, yanlışsa hiçbiri sağlamaz.',
  (('2(x + 3) = 2x + 5 denkleminin kaç çözümü vardır?', '0 (∅)'), ('mx + 6 = 3x + n denkleminin çözüm kümesi ℝ ise m + n kaçtır?', '9'),
   ('(a − 2)x = a + 1 denkleminin çözüm kümesi boş ise a kaçtır?', '2')),
  '5 = 7 hiçbir x için doğru olmaz.'),
 sayfa(3, 'Aranan ikili iki koşulu da sağlamalıdır; bu, iki doğrunun ortak noktasıdır.',
  (('x + y = 10 ve x − y = 4 ise x kaçtır?', '7'), ('y = 2x ve x + y = 12 ise y kaçtır?', '8'),
   ('2x + 3y = 16 ve 3x − y = 2 ise x · y kaçtır?', '8')),
  '−y karşıya geçerken +y olur.'),
 sayfa(4, 'Eşit şeylere eşit şeyler eklersen (ya da çıkarırsan) sonuçlar yine eşit olur.',
  (('a + b = 7 ve c + d = 5 ise a + b + c + d kaçtır?', '12'), ('2x + y = 11 ve x + 2y = 13 ise x + y kaçtır?', '8'),
   ('a + 2b = 12, b + 2c = 9 ve c + 2a = 15 ise a + b + c kaçtır?', '12')),
  'Eksi işareti parantezin içindeki −y’yi +y yapar.'),
 sayfa(5, 'Her çokluğu aynı x ile yazarsan tek denklem yeter.',
  (('Bir sayının 4 katının 6 fazlası 30 ise bu sayı kaçtır?', '6'), ('Ardışık üç tam sayının toplamı 48 ise en büyüğü kaçtır?', '17'),
   ('Toplamları 50 olan iki sayıdan büyüğü, küçüğünün 3 katından 2 fazladır. Büyük sayı kaçtır?', '38')),
  'Önce 3 eksiği bulunur, sonra sonucun tamamı 5 ile çarpılır.'),
 sayfa(6, 'Bir denklem kaç tane olduğunu, öteki ne kadar tuttuğunu sayar.',
  (('3 TL ve 5 TL’lik 8 kalem 34 TL tutuyor. 5 TL’lik kalem kaç tanedir?', '5'),
   ('50 TL ve 20 TL’lik 12 banknot 390 TL ediyor. 50’lik banknot kaç tanedir?', '5'),
   ('20 soruluk sınavda doğruya 5 puan veriliyor, yanlıştan 2 puan siliniyor. Hepsini cevaplayan Ali 65 puan aldıysa kaç doğrusu vardır?', '15')),
  '9 ürün adettir; 57 ise TL. Denklemin iki yanı da TL olmalı.'),
 sayfa(7, 'Herkese aynı yıl eklendiği için yaş farkı değişmez, toplam ise kişi sayısı kadar kat artar.',
  (('12 yaşındaki Efe 7 yıl sonra kaç yaşında olur?', '19'), ('Anne 38, çocuğu 10 yaşındadır. Kaç yıl sonra annenin yaşı çocuğunkinin 3 katı olur?', '4'),
   ('İki kardeşin yaşları toplamı 29’dur. 4 yıl önce büyüğün yaşı küçüğünkinin 2 katıydı. Büyük kaç yaşındadır?', '18')),
  '5 yıl geçince üç kişinin her biri 5 yaş büyür.'),
 sayfa(8, 'Birlikte çalışınca günlük iş parçaları toplanır; süreler toplanmaz.',
  (('Aralarında 360 km olan iki araç 70 ve 50 km/sa hızla birbirine doğru yola çıkıyor. Kaç saatte karşılaşırlar?', '3'),
   ('Bir işi usta 6, çırak 12 günde yapıyor. Birlikte kaç günde yaparlar?', '4'),
   ('60 km/sa hızlı araçtan 2 saat sonra aynı yerden 90 km/sa hızlı araç aynı yöne çıkıyor. Kaç saatte yetişir?', '4')),
  'Birlikte süre, tek başına en hızlı olanın süresinden (4 gün) kısa olmalı.'),
 sayfa(9, 'Her birim zamanda aynı miktar eklendiği için noktalar bir doğru üzerine dizilir.',
  (('y = 3x + 5 ise x = 4 iken y kaçtır?', '17'), ('Taksi açılışta 40 TL, her km için 15 TL alıyor. 250 TL ödeyen kaç km gitmiştir?', '14'),
   ('A tarifesi 200 TL + dakikası 1 TL, B tarifesi 80 TL + dakikası 2,5 TL’dir. Kaç dakikada ücretler eşit olur?', '80')),
  'Önce iki y değerinin farkı alınır: başlangıçtaki 20 sayılmaz.'),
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

terazi = sv(190, 52, ln(30, 22, 160, 22, A_, 2.4), f'<path d="M95 24l-12 26h24z" fill="{C}"/>', kt(20, 2, 58, 18, '3x + 7'), kt(122, 2, 40, 18, '22'))
S[0] = sekilli(S[0], {0: terazi})
S[5] = sekilli(S[5], {2: satirlar(('küçük', ['x']), ('büyük', ['x', 'x', 'x', '2']))})
S[8] = sekilli(S[8], {0: yol('70', '50', '360 km'), 2: yol('90', '60', '60 km/sa aracın 2 saatlik yolu', 1, 110)})
S[9] = sekilli(S[9], {0: tab(['x', 0, 1, 2, 3, 4], ['y', 5, '', '', '', '?']), 2: tab(['dakika', 0, 'x'], ['A (TL)', 200, ''], ['B (TL)', 80, ''])})

bitir('tyt-denklem-cozme-konu-ozeti', 'Denklem Çözme',
      ['Birinci dereceden denklemler', 'Çözüm sayısı', 'Denklem sistemleri', 'Problemi denkleme çevirme', 'Yaş, hareket, iş', 'Grafik ve formül'], S)
