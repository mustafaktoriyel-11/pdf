"""Yaş Problemleri – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
def coz(f, ara=range(0, 201)):
    s = [x for x in ara if f(x)]
    assert len(s) == 1, s
    return s[0]
assert 15-6 == 9 and coz(lambda x: x+8 == 2*x) == 8 and coz(lambda x: x+5 == 3*(x-3)-4) == 9
assert 25+2*3 == 31 and 90-5*4 == 70 and coz(lambda t: 33+3*t == 48) == 5
assert (14+20)-(9+20) == 5 and coz(lambda t: 36+t == 2*(8+t)) == 20 and coz(lambda o: o+30-5 == 4*(o-5)) == 15
assert coz(lambda x: 4*x+x == 45) == 9 and 7*coz(lambda k_: 7*k_-2*k_ == 25) == 35 and coz(lambda x: 3*x+12 == 2*(x+12)) == 12
assert 14-(20-14) == 8 and 24+(24-18) == 30 and coz(lambda y: (42-y)-y == y-6)  == 16 and 42-16 == 26
assert 2026-2008 == 18 and (2030-2005)+(2030-2011) == 44 and (74-4)-2*6 == 58
assert 4*20 == 80 and 12+5 == 17 and F(4*25, 5) == 20
assert coz(lambda t: 40+t == 2*(12+t)) == 16 and coz(lambda t: 18+2*t == 30) == 6 and 3*coz(lambda k_: 7*k_-3*k_ == 24) == 18

S = [
 sayfa(0, 'Zaman herkes için aynı geçer: t yıl, her yaşa t ekler ya da her yaştan t çıkarır.',
  (('15 yaşındaki Ada 6 yıl önce kaç yaşındaydı?', '9'), ('Cem’in 8 yıl sonraki yaşı bugünkü yaşının 2 katıdır. Cem kaç yaşındadır?', '8'),
   ('Duru’nun 5 yıl sonraki yaşı, 3 yıl önceki yaşının 3 katından 4 eksiktir. Duru kaç yaşındadır?', '9')),
  'Önce 5 yıl geri gidilir, sonra o yaş 3 ile çarpılır.',
  on='<div class="kural" style="font-size:13px;font-weight:400">Önce “hangi zaman?” diye sor. Herkesin yaşını aynı zamana göre yaz.</div>'),
 sayfa(1, 'Her kişi t yaş değiştiği için n kişinin toplamı n · t değişir.',
  (('İki kişinin yaşları toplamı 25’tir. 3 yıl sonra toplam kaç olur?', '31'),
   ('Hepsi 4 yaşından büyük 5 kişinin yaşları toplamı 90’dır. 4 yıl önce toplam kaçtı?', '70'),
   ('3 kardeşin yaşları toplamı 33’tür. Kaç yıl sonra toplam 48 olur?', '5')),
  '5 yıl üç kişinin her birine ayrı ayrı eklenir.'),
 sayfa(2, 'İki yaşa da aynı sayı eklenir; çıkarma yapınca o sayı yok olur.',
  (('Ali 14, Veli 9 yaşındadır. 20 yıl sonra yaş farkları kaç olur?', '5'),
   ('Anne 36, çocuğu 8 yaşındadır. Kaç yıl sonra anne çocuğunun 2 katı yaşında olur?', '20'),
   ('Baba ile oğlunun yaş farkı 30’dur. 5 yıl önce baba oğlunun 4 katı yaşındaydı. Oğul bugün kaç yaşındadır?', '15')),
  'İkisi de 10 yaş büyür; aradaki fark aynı kalır.'),
 sayfa(3, 'Oran “kaç parça” olduğunu söyler; parçanın büyüklüğü bilinmediği için ona k dersin.',
  (('Anne kızının 4 katı yaşındadır ve yaşları toplamı 45’tir. Kız kaç yaşındadır?', '9'),
   (f"Yaşları oranı {k(2, 7)} olan iki kişinin yaş farkı 25’tir. Büyük olan kaç yaşındadır?", '35'),
   ('Baba oğlunun 3 katı yaşındadır. 12 yıl sonra 2 katı olacaktır. Oğul kaç yaşındadır?', '12')),
  '“2 katı” 5 yıl sonraki iki yaş arasındadır.'),
 sayfa(4, 'İki zaman arasında geçen süre ikiniz için aynıdır, bu yüzden fark her sütunda korunur.',
  (('Ali 20, kardeşi 14 yaşındadır. Ali kardeşinin yaşındayken kardeşi kaç yaşındaydı?', '8'),
   ('Ece 18, ablası 24 yaşındadır. Ece ablasının yaşına gelince ablası kaç yaşında olur?', '30'),
   ('“Ben senin yaşındayken sen 6 yaşındaydın.” İkisinin yaşları toplamı 42 ise büyük olan kaç yaşındadır?', '26')),
  'Aradaki x − y yıl kadar geriye gidilir.'),
 sayfa(5, 'Yaş, doğum yılından o yıla kadar geçen yıl sayısıdır.',
  (('2008 doğumlu biri 2026 yılında kaç yaşındadır?', '18'), ('2005 ve 2011 doğumlu iki kardeşin 2030’daki yaşları toplamı kaçtır?', '44'),
   ('Anne, baba ve 4 yaşındaki çocuğun yaşları toplamı 74’tür. 6 yıl önce ailenin yaşları toplamı kaçtı?', '58')),
  '10 yıl önce doğmamış çocuk toplama girmez.'),
 sayfa(6, 'Ortalama, toplamın kişilere eşit paylaştırılmasıdır; herkese t eklenince ortalama da t artar.',
  (('4 kişinin yaş ortalaması 20 ise yaşları toplamı kaçtır?', '80'), ('3 kardeşin yaş ortalaması 12’dir. 5 yıl sonra ortalama kaç olur?', '17'),
   ('Yaş ortalaması 25 olan 4 kişilik aileye bir bebek (0 yaşında) katılıyor. Yeni ortalama kaç olur?', '20')),
  'Toplam 20 artar ama 4 kişiye bölününce ortalama 5 artar.'),
 sayfa(7, 'Yaş sorularında hata çoğunlukla geçen zamanı herkese uygulamamaktan doğar.',
  (('Anne 40, kızı 12 yaşındadır. Kaç yıl sonra anne kızının 2 katı yaşında olur?', '16'),
   ('İki kardeşin yaşları toplamı 18’dir. Kaç yıl sonra toplam 30 olur?', '6'),
   (f"Yaşları oranı {k(3, 7)} olan iki kişinin yaş farkı 24’tür. Küçük olan kaç yaşındadır?", '18')),
  't geçen süredir: 16 − 8 = 8 yıl.', hata_=['Bugün 8 yaşındaki çocuk kaç yıl sonra 16 olur?', 't = 16', 't = 8']),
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

S[0] = sekilli(S[0], {0: cizgi([(50, '?'), (170, '15')], [(50, 170, '6 yıl')]), 2: cizgi([(30, 'x − 3'), (100, 'x'), (200, 'x + 5')], [(30, 100, '3 yıl'), (100, 200, '5 yıl')])})
S[2] = sekilli(S[2], {1: tab(['', 'bugün', 't yıl sonra'], ['Anne', 36, ''], ['Çocuk', 8, ''])})
S[3] = sekilli(S[3], {0: satirlar(('Anne', ['k', 'k', 'k', 'k']), ('Kız', ['k'])), 1: satirlar(('küçük', ['k'] * 2), ('büyük', ['k'] * 7))})
S[4] = sekilli(S[4], {0: tab(['', 'geçmiş', 'bugün'], ['Ali', '14', '20'], ['Kardeşi', '?', '14']), 1: tab(['', 'bugün', 'gelecek'], ['Ece', '18', '24'], ['Ablası', '24', '?'])})
S[5] = sekilli(S[5], {0: cizgi([(40, '2008'), (180, '2026')], [(40, 180, '? yaş')])})
S[6] = sekilli(S[6], {0: satirlar(('yaşlar', ['20', '20', '20', '20']))})
S[7] = sekilli(S[7], {0: tab(['', 'bugün', 't yıl sonra'], ['Anne', 40, ''], ['Kızı', 12, ''])})

bitir('tyt-yas-problemleri-konu-ozeti', 'Yaş Problemleri',
      ['Geçmiş ve gelecek', 'Yaşlar toplamı', 'Yaş farkı', 'Kat ve oran', 'Doğum yılı', 'Ortalama', 'Sık tuzaklar'], S)

# Problem konuları yeşil temadır (ortak dosyalara dokunmadan, yalnız bu klasörde)
YESIL_TEMA = {'#1e3fd8': '#1b8a5a', '#0b1a7a': '#0f5c3a', '#f3f5ff': '#edf8f2', '#b7c4ff': '#8fd0ae', '#b9c4f2': '#9fd4ba', '#5a628f': '#2f6b4f'}
y = os.path.join(D, 'konu-ozeti.html')
h = open(y, encoding='utf-8').read()
for eski, yeni in YESIL_TEMA.items():
    h = h.replace(eski, yeni)
h = re.sub(r'<meta name="ust-yazi" content="([^"]*)">', r'''<meta name="ust-yazi" content="<span style='color:#0f5c3a'>\1</span>">''', h, count=1)
h = h.replace('</head>', """<style>
:root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--mavi-a:#1fa463;--turuncu:#1fa463;--turuncu-y:#12704a;--turuncu-z:#edf8f2;
--zemin:#fff;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}
.formul{border-color:#c3e4d3}
</style></head>""", 1)
open(y, 'w', encoding='utf-8').write(h)
