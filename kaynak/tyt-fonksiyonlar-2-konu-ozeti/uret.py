"""Fonksiyonlar 2 – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
from itertools import permutations
assert 3*(1+2) == 9 and all(3*x+2 == (lambda u: u+2)(3*x) for x in range(9)) and 2*(2*3-1)-1 == 9
assert 5-2 == 3 and all(2*x+1 == (6*(F(x, 3))+1) for x in range(9)) and all((x-2)**2+3 == x*x-4*x+7 for x in range(9)) and 3*3+3 == 12
assert len(list(permutations(range(4), 2))) == 12 and len(list(permutations(range(4)))) == 24 and len([p for p in permutations(range(1, 6), 3) if p[0] == 5]) == 12
assert 2*F(3, 2)+1 == 4 and 2*F(9, 2)-9 == 0 if False else 2*4+1 == 9
assert F(2+3*1, 5) == 1 and F(4+2, 5-1) != 0 and F(5+3, 5-1) == 2 and (2+3)/(2-1) == 5 and 2*3-3 == 3
pts = {-3: -1, -1: 1, 0: 2, 2: 3, 5: 6}; ters = {v: u for u, v in pts.items()}
assert pts[pts[0]] == 3 and ters[6]+pts[-1] == 6 and ters[ters[3]] == 0
assert 1**4+1 == 2 and -3+4 == 1 and (3-2, 4) != (3, 4)

S = [
 sayfa(0, 'g ∘ f iki makineyi art arda bağlar; x’e yakın olan (sağdaki) önce çalışır.',
  (('f(x) = x + 2, g(x) = 3x ise (g ∘ f)(1) kaçtır?', '9'), ('f(x) = x + 2, g(x) = 3x ise (f ∘ g)(x) nedir?', '3x + 2'),
   ('f(x) = 2x − 1 ve (f ∘ f)(a) = 9 ise a kaçtır?', '3')),
  'g ∘ f’de x önce f’ye girer.'),
 sayfa(1, 'İçteki ifadeye tek bir ad (t) verirsen kuralın neye ne yaptığı görünür.',
  (('f(x + 2) = x ise f(5) kaçtır?', '3'), ('f(3x) = 6x + 1 ise f(x) nedir?', '2x + 1'), ('f(x − 2) = x² − 4x + 7 ise f(3) kaçtır?', '12')),
  'f’nin içi x + 1 olduğundan x yerine x − 1 yazılır.'),
 sayfa(2, 'Birebir değilse geri dönerken nereye döneceğin belli olmaz; örten değilse dönecek yeri olmayan eleman kalır.',
  (('f: ℝ → ℝ, f(x) = x² birebir midir?', 'Hayır'), ('f: {1, 2, 3} → {4, 5, 6}, f(x) = x + 3 örten midir?', 'Evet'),
   ('f: [a, ∞) → ℝ, f(x) = (x − 2)² birebir ise a en az kaçtır?', '2')),
  'İki farklı eleman aynı yere gidiyor.'),
 sayfa(3, 'Kullanılan görüntü tekrar seçilemediği için her adımda seçenek bir azalır.',
  (('s(A) = 2, s(B) = 4 ise A’dan B’ye kaç birebir fonksiyon vardır?', '12'), ('s(A) = s(B) = 4 ise kaç birebir ve örten fonksiyon vardır?', '24'),
   ('A = {1, 2, 3}, B = {1, 2, 3, 4, 5} için f(1) = 5 olan kaç birebir f: A → B vardır?', '12')),
  'Birebir ve örtende görüntüler tekrar edemez: 5 · 4 · 3 · 2 · 1.'),
 sayfa(4, 'f, a’yı b’ye götürüyorsa tersi b’yi a’ya geri getirir.',
  (('f(3) = 7 ise f⁻¹(7) kaçtır?', '3'), ('f(x) = x − 5 ise f⁻¹(2) kaçtır?', '7'), ('f(x) = 2x + 1 ve f⁻¹(a) = 4 ise a kaçtır?', '9')),
  'Ters fonksiyon çarpmaya göre ters değildir.'),
 sayfa(5, 'Geri dönmek için işlemleri ters sırayla geri alırsın.',
  (('f(x) = x + 9 ise f⁻¹(x) nedir?', 'x − 9'), (f"f(x) = 5x − 2 ise f⁻¹(x) nedir?", k('x + 2', 5)),
   (f"x ≠ 1, f(x) = {k('x + 3', 'x − 1')} ise f⁻¹(5) kaçtır?", '2')),
  'Önce +6 geri alınır, sonra 2’ye bölünür.'),
 sayfa(6, '(a, b) ile (b, a) noktaları y = x doğrusuna göre birbirinin yansımasıdır.',
  (('(1, 4) noktası f’nin grafiğindeyse f⁻¹ grafiğinde hangi nokta vardır?', '(4, 1)'),
   ('f(x) = 3x ile f⁻¹ grafiklerinin kesiştiği noktanın apsisi kaçtır?', '0'),
   ('f(x) = 2x − 3 ile f⁻¹ grafiklerinin kesiştiği noktanın apsisi kaçtır?', '3')),
  'Ters grafikte koordinatlar yer değiştirir, işaret değiştirmez.'),
 sayfa(7, 'f için x ekseninden y’ye, f⁻¹ için y ekseninden x’e okursun.',
  (('Yukarıdaki grafiğe göre (f ∘ f)(0) kaçtır?', '3'), ('Grafiğe göre f⁻¹(6) + f(−1) kaçtır?', '6'),
   ('Grafiğe göre f⁻¹(f⁻¹(3)) kaçtır?', '0')),
  'f⁻¹(−1) sorulurken −1 y değeridir; x’ini ararsın.'),
 sayfa(8, 'x yerine −x yazınca çift kuvvetler aynı kalır, tek kuvvetler işaret değiştirir.',
  (('f(x) = x⁴ + 1 tek mi, çift mi?', 'Çift'), ('f tek fonksiyon ve f(2) = 5 ise f(−2) kaçtır?', '−5'),
   ('f tek, g çift fonksiyondur. f(1) = 3 ve g(1) = 4 ise f(−1) + g(−1) kaçtır?', '1')),
  'x² çift, x tek kuvvettir; karışınca ikisi de sağlanmaz.'),
 sayfa(9, 'f(x − a), f’nin x’te verdiği değeri a birim sonra verir; grafik bu yüzden sağa kayar.',
  (('y = x² grafiği 2 birim yukarı ötelenirse kuralı ne olur?', 'y = x² + 2'), ('y = |x| grafiği 3 birim sola, 1 birim aşağı ötelenirse kuralı ne olur?', 'y = |x + 3| − 1'),
   ('y = (x − 1)² + 4 grafiği 2 birim sağa ötelenirse tepe noktası ne olur?', '(3, 4)')),
  'x + 5 = 0 için x = −5: grafik sola kayar.'),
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

def g_(f, a, b, x=(-3, 3), y=(-1, 5), olcek=10, ek=None):
    g = Graf(x[0], x[1], y[0], y[1], olcek, pay=15)
    if f:
        g.egri(f, a, b)
    if ek:
        ek(g)
    return g.svg()


def nok(g):
    g.parca((-1, -1), (5, 5), '#8a90ad', 1.4, True)
    g.nokta(1, 4)
    g.yazi(1, 4, '(1, 4)', dx=27)


def kesis(g):
    g.parca((-1, -1), (5, 5), '#8a90ad', 1.4, True)


makine = sv(210, 30, t(10, 19, '1'), ok(18, 15, 40, 15), kt(42, 4, 34, 22, 'f'), ok(78, 15, 100, 15), t(110, 19, '?'), ok(120, 15, 142, 15), kt(144, 4, 34, 22, 'g'), ok(180, 15, 198, 15), t(204, 19, '?'))
S[0] = sekilli(S[0], {0: makine})
S[2] = sekilli(S[2], {0: g_(lambda x: x * x, -2.2, 2.2), 1: sema(['1', '2', '3'], ['4', '5', '6'], []), 2: g_(lambda x: (x - 2) ** 2, 0, 4, x=(-1, 5))})
S[6] = sekilli(S[6], {0: g_(None, 0, 0, x=(-1, 5), y=(-1, 5), ek=nok), 2: g_(lambda x: 2 * x - 3, 1, 4, x=(-1, 5), y=(-1, 5), ek=kesis)})
S[9] = sekilli(S[9], {0: g_(lambda x: x * x, -2.2, 2.2), 1: g_(abs, -3, 3)})

bitir('tyt-fonksiyonlar-2-konu-ozeti', 'Fonksiyonlar 2',
      ['Bileşke', 'Birebir ve örten', 'Ters fonksiyon', 'f ve f⁻¹ grafikleri', 'Tek ve çift', 'Grafik öteleme'], S)
