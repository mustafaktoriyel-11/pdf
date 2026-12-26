"""Fonksiyonlar 1 – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
assert not {x+1 for x in (1, 2, 3)} <= {2, 3}
assert {2*x for x in (1, 2, 3)} == {2, 4, 6} and len({x*x for x in (-2, -1, 0, 1, 2)}) == 3 and (7-5, 7-1) == (2, 6)
assert all(x*x-2*x+1 == 0 for x in [1])
assert 2*3+5 == 11 and (-2)**2-1 == 3 and 4*3-3 == 9
assert 2**3 == 8 and 4**2 == 16 and 4**2 == 16
assert 3*2-4 == 2 and 2+3*4 == 14 and 3*10+1 == 31 and 3*2+1 == 7 and 3*5+1 == 16
assert 2*(-2)+(2+3) == 1
g = lambda x: x*x if x <= 1 else 4-x
assert g(g(3)) == 1 and [x for x in range(-20, 20) if g(x) == 4] == [-2]
f = lambda x: 2*x+6 if x < -2 else (2 if x <= 1 else 3-x)
assert f(-4) == -2 and f(5) == -2 and f(0) == 2 and f(4)+f(-2) == 1 and len([x for x in range(-4, 6) if f(x) > 0]) == 5

S = [
 sayfa(0, 'Fonksiyon her girdiye tek çıktı veren bir makinedir: girdi açıkta kalamaz, iki cevap alamaz.',
  (('A = {1, 2, 3} için {(1, 2), (2, 2), (3, 2)} bağıntısı A’dan A’ya fonksiyon mudur?', 'Evet'),
   ('{(1, 3), (2, 5), (k, 7)} bağıntısı A = {1, 2, 3} üzerinde fonksiyon ise k kaçtır?', '3'),
   ('A = {1, 2, 3}, B = {2, 3} için f(x) = x + 1 kuralı A’dan B’ye fonksiyon mudur?', 'Hayır')),
  'Aynı görüntü paylaşılabilir; yasak olan bir elemana iki görüntüdür.'),
 sayfa(1, 'Düşey doğru x = a’dır; kestiği noktalar a’nın görüntüleridir ve tek olmalıdır.',
  (('y = x² bağıntısında y, x’in fonksiyonu mudur?', 'Evet'), ('x² + y² = 4 çemberi bir fonksiyon grafiği midir?', 'Hayır'),
   ('x ≥ 0 için y² = x bağıntısında y, x’in fonksiyonu mudur?', 'Hayır')),
  'Yatay kesişim aynı görüntünün tekrarıdır; bu serbesttir.'),
 sayfa(2, 'B çıktının seçilebileceği kümedir; görüntü kümesi gerçekten çıkan değerlerdir.',
  (('A = {1, 2, 3}, f(x) = 2x ise f(A) nedir?', '{2, 4, 6}'), ('A = {−2, −1, 0, 1, 2}, f(x) = x² ise s(f(A)) kaçtır?', '3'),
   ('f: [1, 5] → ℝ, f(x) = 7 − x fonksiyonunun görüntü kümesi nedir?', '[2, 6]')),
  'B’de ok almayan eleman görüntü kümesine girmez.'),
 sayfa(3, 'Sıfıra bölme tanımsızdır; paydayı sıfır yapan x’e görüntü verilemez.',
  ((f"f(x) = {k(1, 'x − 3')} fonksiyonunun en geniş tanım kümesi nedir?", 'ℝ − {3}'),
   (f"f(x) = {k('x + 1', 'x² − 4')} fonksiyonunun en geniş tanım kümesi nedir?", 'ℝ − {−2, 2}'),
   (f"f(x) = {k(5, 'x² − 2x + m')} tanım kümesi ℝ − {{1}} ise m kaçtır?", '1')),
  'Yalnız payda sıfır olamaz; payın sıfır olması sorun değildir.'),
 sayfa(4, 'Kuraldaki x bir yer tutucudur; yerine ne yazarsan sağ tarafta da o kullanılır.',
  (('f(x) = 2x + 5 ise f(3) kaçtır?', '11'), ('f(x) = x² − 1 ise f(−2) kaçtır?', '3'), ('f(2x + 1) = 4x − 3 ise f(7) kaçtır?', '9')),
  'Parantezsiz yazarsan eksi işareti karenin dışında kalır.'),
 sayfa(5, 'Her eleman için B’deki eleman sayısı kadar seçenek vardır; seçimler çarpılır.',
  (('s(A) = 3, s(B) = 2 ise A’dan B’ye kaç fonksiyon vardır?', '8'), ('A = {a, b}, s(B) = 4 ise A’dan B’ye kaç fonksiyon vardır?', '16'),
   ('A = {1, 2, 3}, B = {1, 2, 3, 4} için f(1) = 4 olan kaç f: A → B vardır?', '16')),
  'Taban seçenek sayısı s(B), üs seçim yapan sayısı s(A)’dır.'),
 sayfa(6, 'x her 1 arttığında aynı a eklenir; bu yüzden noktalar bir doğru üzerine dizilir.',
  (('f(x) = 3x − 4 ise f(2) kaçtır?', '2'), ('f doğrusal, f(0) = 2 ve f(1) = 5 ise f(4) kaçtır?', '14'),
   ('f doğrusal, f(2) = 7 ve f(5) = 16 ise f(10) kaçtır?', '31')),
  'Eğim, y farkının x farkına bölümüdür.'),
 sayfa(7, 'Sabit fonksiyonda çıktı x’e bağlı değildir; birim fonksiyonda çıktı x’in kendisidir.',
  (('f sabit fonksiyon ve f(1) = 7 ise f(100) kaçtır?', '7'), ('f birim fonksiyon ise f(5) + f(−2) kaçtır?', '3'),
   ('f(x) = (a − 2)x + b + 1 birim fonksiyon ise a + b kaçtır?', '2')),
  'Sabit fonksiyonda girdi büyüse de çıktı değişmez.'),
 sayfa(8, 'Her x yalnız bir aralığa düşer; bu yüzden yalnız bir kural çalışır.',
  (('f(x) = ' + parcali(('2x', 'x < 0'), ('x + 3', 'x ≥ 0')) + ' ise f(−2) + f(2) kaçtır?', '1'),
   ('f(x) = ' + parcali(('x²', 'x ≤ 1'), ('4 − x', 'x > 1')) + ' ise f(f(3)) kaçtır?', '1'),
   ('Sen dene 2’deki f için f(x) = 4 yapan x değeri kaçtır?', '−2')),
  'Bulduğun x, o kuralın aralığında değilse atılır.'),
 sayfa(9, 'Grafikteki her nokta bir (girdi, çıktı) ikilisidir.',
  (('Yukarıdaki grafiğe göre f(0) kaçtır?', '2'), ('Grafiğe göre f(4) + f(−2) kaçtır?', '1'),
   ('Grafiğe göre f(x) &gt; 0 yapan kaç x tam sayısı vardır?', '5')),
  'Noktada önce x, sonra y yazılır.'),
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


def cember(g):
    g.g.append(f'<circle cx="{g.X(0)}" cy="{g.Y(0)}" r="{2*g.bx}" fill="none" stroke="{C}" stroke-width="2.4"/>')


def yan_parabol(g):
    for s in (1, -1):
        d = 'L'.join(f'{g.X((2*i/40)**2)} {g.Y(s*2*i/40)}' for i in range(41))
        g.g.append(f'<path d="M{d}" fill="none" stroke="{C}" stroke-width="2.4"/>')


S[0] = sekilli(S[0], {0: sema(['1', '2', '3'], ['1', '2', '3'], [(0, 1), (1, 1), (2, 1)]), 2: sema(['1', '2', '3'], ['2', '3'], [])})
S[1] = sekilli(S[1], {0: g_(lambda x: x * x, -2.2, 2.2), 1: g_(None, 0, 0, y=(-3, 3), ek=cember), 2: g_(None, 0, 0, x=(-1, 5), y=(-3, 3), ek=yan_parabol)})

bitir('tyt-fonksiyonlar-1-konu-ozeti', 'Fonksiyonlar 1',
      ['Fonksiyon kavramı', 'Tanım ve görüntü', 'Fonksiyon sayısı', 'Doğrusal, sabit, birim', 'Parçalı', 'Grafik okuma'], S)
