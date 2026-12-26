"""Kümeler – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
from itertools import combinations
def alt(A): return [set(c) for r in range(len(A)+1) for c in combinations(A, r)]
assert len({1, 1, 2, 3, 3}) == 3 and len([x for x in range(20) if x % 6 == 0]) == 4 and {1, 4, 8} == {4, 8, 1}
assert len([s for s in alt(range(4))]) == 16 and 2**5-1 == 31 and len([s for s in alt(range(6)) if len(s) >= 2]) == 57
assert len([s for s in alt(range(1, 6)) if 1 in s]) == 16 and len([s for s in alt(range(1, 7)) if 1 in s and 2 not in s]) == 16 and len([s for s in alt('abcde') if s & {'a', 'b'}]) == 24
assert len({1, 2, 3} | {3, 4}) == 4 and sum(set(range(1, 6))-set(range(4, 9))) == 6 and 10-3-4 == 3
E8 = set(range(1, 9)); assert 20-8 == 12 and len(E8-({1, 2, 3} | {3, 4, 5})) == 3
A0, B0 = {1, 2}, {2, 3}; assert E8-((E8-A0) & B0) == A0 | (E8-B0)
assert 7+5-2 == 10 and 18+15-(30-5) == 8 and 40-22 == 18
assert 10+6+2+3 == 21 and 10+8+7-9+1 == 17 and 30-18-4 == 8
assert len(range(2, 10)) == 8 and len(range(-2, 5)) == 7 and sum(x for x in range(-9, 20) if -2 < x < 5 and 1 <= x <= 8) == 10
assert len([x for x in range(1, 51) if x % 5 == 0]) == 10 and len([x for x in range(1, 61) if x % 4 == 0 or x % 6 == 0]) == 20 and len([x for x in range(1, 101) if x % 3 == 0 and x % 5]) == 27
assert 3*4 == 12 and 5*5 == 25 and 2**(2*3) == 64

S = [
 sayfa(0, 'Küme yalnız “içinde kim var” bilgisini tutar; tekrar ve sıra bu bilgiyi değiştirmez.',
  (('A = {1, 1, 2, 3, 3} kümesinin eleman sayısı kaçtır?', '3'), ('6’nın katı olan ve 20’den küçük doğal sayıların kümesi kaç elemanlıdır?', '4'),
   ('{1, 4, a} = {4, 8, b} eşitliğinde a + b kaçtır?', '9')),
  '{∅} boş değildir: içinde bir eleman, yani ∅ vardır.'),
 sayfa(1, 'Her eleman için iki seçenek vardır: alt kümeye girer ya da girmez.',
  (('4 elemanlı bir kümenin kaç alt kümesi vardır?', '16'), ('Öz alt küme sayısı 31 olan küme kaç elemanlıdır?', '5'),
   ('6 elemanlı bir kümenin en az 2 elemanlı kaç alt kümesi vardır?', '57')),
  'Boş küme her kümenin alt kümesidir.'),
 sayfa(2, 'Durumu belli eleman için seçim kalmaz; yalnız serbest elemanların 2’şer seçeneği çarpılır.',
  (('{1, 2, 3, 4, 5} kümesinin kaç alt kümesinde 1 vardır?', '16'), ('{1, 2, …, 6} kümesinin kaç alt kümesinde 1 var, 2 yoktur?', '16'),
   ('{a, b, c, d, e} kümesinin kaç alt kümesinde a ya da b’den en az biri bulunur?', '24')),
  'a’nın yeri belli; yalnız kalan n − 1 eleman seçim yapar.'),
 sayfa(3, 'Her işlem eleman için aynı soruyu sorar: A’da mı, B’de mi? Cevap elemanın bölgesini belirler.',
  (('A = {1, 2, 3}, B = {3, 4} ise s(A ∪ B) kaçtır?', '4'), ('A = {1, 2, 3, 4, 5}, B = {4, 5, 6, 7, 8} ise A \\ B’nin elemanları toplamı kaçtır?', '6'),
   ('s(A \\ B) = 3, s(B \\ A) = 4 ve s(A ∪ B) = 10 ise s(A ∩ B) kaçtır?', '3')),
  'A \\ B yalnız A’da olanlardır, B \\ A yalnız B’de olanlar.'),
 sayfa(4, '“Birleşimde değil” demek ne A’da ne B’de demektir; bu yüzden ∪ işareti ∩ olur.',
  (('s(E) = 20 ve s(A) = 8 ise s(A′) kaçtır?', '12'), ('E = {1, …, 8}, A = {1, 2, 3}, B = {3, 4, 5} ise s((A ∪ B)′) kaçtır?', '3'),
   ('(A′ ∩ B)′ ifadesinin en sade biçimi nedir?', 'A ∪ B′')),
  '“İkisinde birden değil”, “en az birinde yok” demektir.'),
 sayfa(5, 's(A) + s(B) toplamında ortak elemanlar iki kez sayılır.',
  (('s(A) = 7, s(B) = 5, s(A ∩ B) = 2 ise s(A ∪ B) kaçtır?', '10'),
   ('30 kişilik sınıfta 18 kişi futbol, 15 kişi basketbol oynuyor; 5 kişi ikisini de oynamıyor. İkisini de oynayan kaç kişidir?', '8'),
   ('Herkesin en az bir dil bildiği 40 kişilik grupta 25 kişi İngilizce, 22 kişi Almanca biliyor. Yalnız İngilizce bilen kaç kişidir?', '18')),
  's(A) içinde B ile ortak olanlar da vardır.'),
 sayfa(6, 'En içten dışa doldurursan her bölgeyi tam bir kez sayarsın.',
  (('Yalnız bir kümede 10, yalnız iki kümede 6, üç kümede 2 eleman ve hiçbirinde 3 eleman varsa s(E) kaçtır?', '21'),
   ('s(A) = 10, s(B) = 8, s(C) = 7; ikişerli kesişimlerin her biri 3, üçlü kesişim 1 elemanlıdır. s(A ∪ B ∪ C) kaçtır?', '17'),
   ('Herkesin en az bir spor yaptığı 30 kişiden 18’i yalnız bir, 4’ü üç spor yapıyor. Tam iki spor yapan kaç kişidir?', '8')),
  'd yalnız A ve B’dedir; g (üçlü kesişim) de A ∩ B’nin parçasıdır.'),
 sayfa(7, 'Uçların dâhil olup olmaması sayımı 1’er değiştirir.',
  (('[2, 9] aralığında kaç tam sayı vardır?', '8'), ('(−3, 4] aralığında kaç tam sayı vardır?', '7'),
   ('(−2, 5) ∩ [1, 8] kümesindeki tam sayıların toplamı kaçtır?', '10')),
  'İki uç da hariç olduğundan 1 daha çıkarılır.'),
 sayfa(8, 'Hem k’ya hem m’ye bölünen sayı, EKOK(k, m)’ye bölünür.',
  (('1’den 50’ye kadar 5’in katı olan kaç sayı vardır?', '10'), ('1’den 60’a kadar 4’ün veya 6’nın katı olan kaç sayı vardır?', '20'),
   ('1’den 100’e kadar 3’ün katı olup 5’in katı olmayan kaç sayı vardır?', '27')),
  '12 hem 4’e hem 6’ya bölünür ama 24’ün katı değildir.'),
 sayfa(9, 'A’dan seçtiğin her eleman B’nin her elemanıyla bir ikili oluşturur.',
  (('s(A) = 3, s(B) = 4 ise s(A × B) kaçtır?', '12'), ('s(A × A) = 25 ise s(A) kaçtır?', '5'),
   ('A = {1, 2}, B = {3, 4, 5} ise A × B’nin kaç alt kümesi vardır?', '64')),
  'İkilide ilk yer x, ikinci yer y’dir; yer değişirse nokta da değişir.'),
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

def venn(sol='', orta='', sag='', A='A', B='B'):
    return sv(150, 62, f'<rect x="1" y="1" width="148" height="60" fill="none" stroke="{A_}"/>', t(10, 13, 'E'),
              f'<circle cx="58" cy="33" r="27" fill="{C}" fill-opacity=".08" stroke="{C}"/><circle cx="94" cy="33" r="27" fill="{C}" fill-opacity=".08" stroke="{C}"/>',
              t(27, 58, A), t(125, 58, B), t(47, 37, sol), t(76, 37, orta), t(106, 37, sag))


def venn3():
    return sv(100, 76, ''.join(f'<circle cx="{x}" cy="{y}" r="24" fill="{C}" fill-opacity=".07" stroke="{C}"/>' for x, y in ((38, 28), (62, 28), (50, 48))),
              t(9, 16, 'A'), t(91, 16, 'B'), t(84, 72, 'C'))


def eksen(a, b, araliklar):
    X = lambda x: 16 + (x - a) * 200 / (b - a)
    g = [ok(6, 38, 228, 38, A_)] + [ln(X(i), 35, X(i), 41, A_, 1) + t(X(i), 52, str(i).replace('-', '−')) for i in range(a, b + 1)]
    for p, q, pk, qk, y in araliklar:
        g += [ln(X(p), y, X(q), y, C, 3), dr(X(p), y, 4, C if pk else '#fff'), dr(X(q), y, 4, C if qk else '#fff')]
    return sv(234, 55, *g)


S[3] = sekilli(S[3], {2: venn('3', '?', '4')})
S[5] = sekilli(S[5], {0: venn('', '2', ''), 1: venn('', '?', '', 'F', 'B')})
S[6] = sekilli(S[6], {1: venn3()})
S[7] = sekilli(S[7], {1: eksen(-4, 5, [(-3, 4, False, True, 24)]), 2: eksen(-3, 9, [(-2, 5, False, False, 16), (1, 8, True, True, 27)])})
S[9] = sekilli(S[9], {2: sema(['1', '2'], ['3', '4', '5'], [])})

bitir('tyt-kumeler-konu-ozeti', 'Kümeler',
      ['Alt küme', 'Küme işlemleri', 'Tümleme', 'Eleman sayısı', 'Aralıklar ve katlar', 'Kartezyen çarpım'], S)
