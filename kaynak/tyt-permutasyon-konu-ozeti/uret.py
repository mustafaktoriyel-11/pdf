"""Permütasyon Konu Özeti – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
from itertools import product, permutations
from math import factorial as f, perm
def say(u, k): return sum(1 for x in u if k(x))
def yan(p, a, b): return abs(p.index(a) - p.index(b)) == 1
assert 4*3 == 12 and 3*4+5 == 17 and 4*3 + 4*2 + 3*2 == 26
assert 2**4 == 16 and 3*2*2 == 12 and say(product(range(3), repeat=4), lambda p: len(set(p)) == 3) == 36
assert f(5)//f(3) == 20 and f(6)+f(5) == 7*f(5) and [n for n in range(1, 40) if f(n+1)//f(n-1) == 56] == [7]
assert perm(5, 2) == 20 and perm(6, 3) == 120 and [n for n in range(2, 30) if perm(n, 2) == 72] == [9]
assert perm(4, 3) == 24
assert say(permutations(range(5), 3), lambda p: p[0] and p[2] % 2 == 0) == 30
assert say(permutations(range(6), 3), lambda p: p[0] and p[2] in (0, 5)) == 36
assert say(permutations('ABCD'), lambda p: yan(p, 'A', 'B')) == 12
assert say(permutations(range(5)), lambda p: max(p.index(i) for i in (0, 1, 2)) - min(p.index(i) for i in (0, 1, 2)) == 2) == 36
assert say(permutations(range(6)), lambda p: yan(p, 0, 1) and yan(p, 2, 3)) == 96
assert say(permutations('ABCD'), lambda p: not yan(p, 'A', 'B')) == 12
assert say(permutations(range(5)), lambda p: not yan(p, 0, 1)) == 72
assert say(permutations(range(6)), lambda p: all(not(p[i] < 3 and p[i+1] < 3) for i in range(5))) == 144
assert say(permutations(range(4)), lambda p: p[0] == 0) == 6 and say(permutations(range(5)), lambda p: {p[0], p[4]} == {0, 1}) == 12
assert say(permutations(range(5)), lambda p: p.index(0) < p.index(1) < p.index(2)) == 20
assert len(set(permutations('AAB'))) == 3 and len(set(permutations('KAPAK'))) == 30
assert say(set(permutations('11222')), lambda p: p == p[::-1]) == 2
def masa(n, k=lambda p: True): return say(permutations(range(n)), lambda p: p[0] == 0 and k(p))
assert masa(4) == 6 and masa(5, lambda p: p[1] == 1 or p[4] == 1) == 12 and masa(6, lambda p: 1 not in (p[1], p[5])) == 72

S = [
 sayfa(0, '“Ya da” ile ayrılan durumlar birbirinin yerine geçer, toplanır; “ve” ile bağlanan adımların her seçeneği ötekinin her seçeneğiyle eşleşir, çarpılır.',
  (('4 gömlek ve 3 pantolondan birer tane kaç türlü giyilir?', '12'), ('A’dan B’ye 3, B’den C’ye 4 yol, A’dan C’ye ayrıca 5 doğrudan yol vardır. A’dan C’ye kaç yolla gidilir?', '17'),
   ('5 çorba, 4 ana yemek ve 3 tatlıdan, türleri farklı 2 yemek kaç türlü seçilir?', '47')),
  '“Ya da” dendiği için durumlar toplanır.'),
 sayfa(1, 'Tekrar serbestse bir seçim sonrakini etkilemez; yasaksa kullanılan seçenek listeden düşer.',
  (('4 soruluk doğru–yanlış testi kaç farklı biçimde yanıtlanır?', '16'), ('Yan yana 3 bölme, 3 renkle komşu bölmeler farklı renkte olacak biçimde kaç türlü boyanır?', '12'),
   ('4 öğrenci 3 kulübe, her kulüpte en az 1 öğrenci olacak biçimde kaç türlü yazılır?', '36')),
  'Her kişi 3 kapıdan birini seçer: 3 · 3.'),
 sayfa(2, 'n! içinde daha küçük faktöriyeller hazır durur; büyük olanı küçüğe kadar açınca sadeleşir.',
  ((f"{k('5!', '3!')} işleminin sonucu kaçtır?", '20'), (f"{k('6! + 5!', '5!')} kaçtır?", '7'), (f"{k('(n + 1)!', '(n − 1)!')} = 56 ise n kaçtır?", '7')),
  'Faktöriyeller çarpılınca sayılar toplanmaz; her birini ayrı hesapla.'),
 sayfa(3, 'İlk yer için n, sonraki için bir eksik seçenek kalır; r yer dolana kadar çarparsın.',
  (('5 kişiden 1 başkan ve 1 yardımcı kaç türlü seçilir?', '20'), ('6 yarışmacının katıldığı yarışta ilk üç derece kaç farklı biçimde oluşur?', '120'),
   ('P(n, 2) = 72 ise n kaçtır?', '9')),
  'P(n, r), n’den geriye r tane ardışık sayının çarpımıdır.'),
 sayfa(4, 'Koşullu basamağı önce doldurursan sonraki seçenek sayısı duruma göre değişmez.',
  (('1, 2, 3, 4 ile rakamları farklı kaç üç basamaklı sayı yazılır?', '24'), ('0, 1, 2, 3, 4 ile rakamları farklı kaç üç basamaklı çift sayı yazılır?', '30'),
   ('0, 1, 2, 3, 4, 5 ile rakamları farklı, 5’e bölünen kaç üç basamaklı sayı yazılır?', '36')),
  'En soldaki basamağa 0 gelemez.'),
 sayfa(5, 'Blok bir öğe gibi dizilir; bloğun içindeki her sıra ise ayrı bir diziliştir.',
  (('4 kişi sıralanacak; A ile B yan yana olacaksa kaç sıra vardır?', '12'), ('5 farklı kitaptan belirli 3’ü yan yana olacak biçimde kaç diziliş yapılır?', '36'),
   ('6 kişilik sırada A–B yan yana ve C–D yan yana olacaksa kaç sıra vardır?', '96')),
  'Bloğun iki iç sırası daha vardır.'),
 sayfa(6, 'Önce ötekileri dizersen oluşan boşluklar birbirinden ayrıdır; her boşluğa bir kişi koymak yan yanalığı önler.',
  (('4 kişilik sırada A ile B yan yana olmayacaksa kaç sıra vardır?', '12'), ('5 kişilik sırada A ile B yan yana olmayacaksa kaç sıra vardır?', '72'),
   ('3 farklı matematik ve 3 farklı fizik kitabı, matematik kitapları yan yana gelmeyecek biçimde kaç türlü dizilir?', '144')),
  'Çıkarılan durumda A–B bloğunun iç sırası da sayılır.'),
 sayfa(7, 'Kısıtlı kişi en az seçeneğe sahiptir. Sıra koşulunda ise her dizilişin yer değiştirmiş bir eşi vardır.',
  (('4 kişilik sırada A en başta olacaksa kaç sıra vardır?', '6'), ('5 kişilik sırada A ile B iki uçta olacaksa kaç sıra vardır?', '12'),
   ('5 kişilik sırada A, B’nin; B de C’nin solunda olacaksa (bitişik olmaları gerekmez) kaç sıra vardır?', '20')),
  'Tüm sıraların yarısında A, B’nin solundadır.'),
 sayfa(8, 'Aynı nesneleri kendi aralarında değiştirmek görüntüyü değiştirmez; bu fazla sayımı bölerek silersin.',
  (('AAB harfleriyle kaç farklı diziliş yapılır?', '3'), ('KAPAK sözcüğünün harfleriyle kaç farklı diziliş yapılır?', '30'),
   ('1, 1, 2, 2, 2 rakamlarıyla yazılan beş basamaklı sayıların kaçı tersten de aynı okunur?', '2')),
  'Üç özdeş 1 kendi arasında 3! kez fazla sayılır.'),
 sayfa(9, 'Yuvarlak masada başlangıç yeri yoktur; bir kişiyi sabitleyince kalanlar sıralanır.',
  (('4 kişi yuvarlak masaya kaç türlü oturur?', '6'), ('5 kişilik yuvarlak masada A ile B yan yana olacaksa kaç oturuş vardır?', '12'),
   ('6 kişilik yuvarlak masada A ile B yan yana olmayacaksa kaç oturuş vardır?', '72')),
  'Çevrilebilen bileklikte her diziliş iki kez sayılır.'),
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

S[0] = sekilli(S[0], {1: zincir(['A', 'B', 'C'], ['3 yol', '4 yol'])})
S[1] = sekilli(S[1], {1: yuva(3)})
S[3] = sekilli(S[3], {0: tab(['başkan', 'yardımcı'], ['', ''])})
S[4] = sekilli(S[4], {1: yuva(3, ['≠0', '', 'çift']), 2: yuva(3, ['≠0', '', '0/5'])})
S[5] = sekilli(S[5], {0: sv(110, 26, kt(2, 2, 46, 20, 'A B'), kt(52, 2, 26, 20, 'C'), kt(82, 2, 26, 20, 'D'))})
S[6] = sekilli(S[6], {2: sv(150, 26, *[t(12 + 40 * i, 18, '∧', C) for i in range(4)], *[kt(20 + 40 * i, 2, 24, 20, 'F') for i in range(3)])})
S[7] = sekilli(S[7], {0: yuva(4, ['A']), 1: yuva(5, ['', '', '', '', ''])})
S[9] = sekilli(S[9], {0: masa_(4), 1: masa_(5), 2: masa_(6)})
bitir('tyt-permutasyon-konu-ozeti', 'Permütasyon',
      ['Sayma kuralları', 'Faktöriyel', 'Sıralama', 'Yan yana', 'Tekrarlı', 'Dairesel'], S)
