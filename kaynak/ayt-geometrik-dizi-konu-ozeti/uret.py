"""AYT Geometrik Dizi konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

# ---------- yeni düzen: kutular önce parça olarak tutulur, her biri ayrı sayfa olur ----------
import ayt_ozet as _A
from ozet_yeni import neden, denemeler, sik_hata, yaz_ozet


def hata(durum, yanlis, dogru):
    return (durum, yanlis, dogru)


def kutu(*p):
    return p


def sayfa(parca, ek):
    no, ad, kural, ust, o1, o2, (durum, yanlis, dogru) = parca
    nd, gerekce, sorular = ek
    return _A.kutu(no, ad, kural, ust + neden(nd), o1, o2, denemeler(*sorular) + sik_hata(durum, gerekce, yanlis, dogru))


PID = 'ayt-geometrik-dizi-konu-ozeti'
DOLGU, KOYU_DOLGU = '#e8ecff', '#b9c4f2'


def dizi(a1, r, n):
    return [a1 * F(r) ** i for i in range(n)]


def yz(x, y, m, renk=LACIVERT, boy=13, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def fr(*f):
    """formul() flex olduğu için her formülü tek span ile sarar."""
    return formul(*(f'<span>{x}</span>' for x in f))


def svg(w, h, ic):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{ic}</svg>'


def kare(x, y, w, h, dolgu=DOLGU, kenar=MAVI, rx=6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{dolgu}" stroke="{kenar}" stroke-width="1.6"/>'


def yay(a, b, y, renk=TURUNCU):
    """a'dan b'ye yukarıdan kavisli ok."""
    m = (a + b) / 2
    return (f'<path d="M{a} {y}Q{m} {y-28} {b} {y}" fill="none" stroke="{renk}" stroke-width="1.8"/>'
            f'<path d="M{b} {y}l-9 -3.5l4.5 -5.5z" fill="{renk}"/>')


# ================= 1. Geometrik dizi =================
ic = ''
for i, ad in enumerate(('a₁', 'a₂', 'a₃', 'a₄', 'a₅')):
    x = 10 + i * 108
    ic += kare(x, 36, 60, 34) + yz(x + 30, 58, ad, boy=16)
    if i < 4:
        ic += yay(x + 40, x + 128, 32) + yz(x + 84, 11, '× r', TURUNCU, 15)
S1 = svg(512, 74, ic).replace('width="512" height="74"', 'width="430" height="62"')
tablo1 = ('<table class="tb"><tr><th>r &gt; 1, a₁ &gt; 0</th><th>0 &lt; r &lt; 1, a₁ &gt; 0</th><th>r &lt; 0</th><th>r = 1</th></tr>'
          '<tr><td style="height:22px"><b>artan</b></td><td style="height:22px"><b>azalan</b></td><td style="height:22px"><b>işaret sırayla değişir</b></td><td style="height:22px"><b>sabit</b></td></tr></table>').replace('<th>', '<th style="height:21px">')
assert [F(10, 50), F(2, 10)] == [F(1, 5)] * 2 and 6 / 2 != 10 / 6
assert dizi(48, F(-1, 2), 4) == [48, -24, 12, -6]
assert F(21, 7) == F(63, 21) == 3
B1 = kutu(1, 'Geometrik Dizi', 'Ardışık terimlerin oranı sabitse dizi geometriktir; r: ortak çarpan.',
    fr(f"r = {kesir('a<sub>n+1</sub>', 'a<sub>n</sub>')} &nbsp;(a<sub>n</sub> ≠ 0, r ≠ 0)") + S1 + tablo1,
    ornek(1, 'I) 2, 6, 10, … &nbsp; II) 50, 10, 2, … dizilerinden hangisi geometriktir?',
          [f"I: {kesir(6, 2)} ≠ {kesir(10, 6)}; II: {kesir(10, 50)} = {kesir(2, 10)}"], f"II, r = {kesir(1, 5)}"),
    ornek(2, f"a₁ = 48, r = −{kesir(1, 2)} olan geometrik dizinin ilk dört terimini yaz.",
          [f"Her adımda −{kesir(1, 2)} ile çarp."], '48, −24, 12, −6'),
    hata('7, 21, 63, …', 'Farklar 14, 42: geometrik değil', 'Oranlar 3, 3: geometrik'))

# ================= 2. Genel terim =================
g = Graf(-.5, 5.3, -1.6, 18, 46, 5.2, pay=17)
pts = [(n, 2 ** (n - 1)) for n in range(1, 6)]
assert [v for _, v in pts] == dizi(1, 2, 5)
for n, v in pts:
    g.kilavuz(n, v); g.isaret_x(n); g.nokta(n, v)
for (n, v), ad in zip(pts, ('a₁', 'a₁·r', 'a₁·r²', 'a₁·r³', 'a₁·r⁴')):
    g.yazi(n, v, ad, LACIVERT, 12, 'end', dx=-5, dy=-7)
g.g = [e for e in g.g if not e.endswith('>y</text>')]     # aₙ etiketi oka değmesin diye yeniden yazılır
g.yazi_px(g.X(0) + 9, g.Y(18) + 2, 'aₙ', '#222', 13, 'start', True)
G2 = g.svg().replace('>x</text>', '>n</text>')
assert dizi(F(1, 9), 3, 6)[5] == 27
a = dizi(5, 2, 12); assert a[6] / a[3] == 8 and a[11] / a[9] == 4
B2 = kutu(2, 'Genel Terim', 'a₁’den aₙ’ye n − 1 adım vardır; her adımda r ile çarparsın.',
    yandan(('<span>a<sub>n</sub> = a<sub>1</sub> · r<sup>n−1</sup></span>', '<span>a<sub>n</sub> = a<sub>k</sub> · r<sup>n−k</sup></span>'), G2),
    ornek(1, f"a₁ = {kesir(1, 9)} ve r = 3 olan geometrik dizide a₆ kaçtır?",
          [f"a₆ = a₁ · r⁵ = 243 : 9"], '27'),
    ornek(2, f"Bir geometrik dizide {kesir('a₇', 'a₄')} = 8 ise {kesir('a₁₂', 'a₁₀')} kaçtır?",
          ['r³ = 8, r = 2', 'a₁₂ : a₁₀ = r²'], '4'),
    hata('5. terimi yazarken', 'a₅ = a₁ · r⁵', 'a₅ = a₁ · r⁴'))

# ================= 3. Orta terim =================
ic = ''
for x, ad, d, k in ((8, 'aₙ₋ₖ', DOLGU, MAVI), (206, 'aₙ', '#fff1e3', TURUNCU), (404, 'aₙ₊ₖ', DOLGU, MAVI)):
    ic += kare(x, 40, 88, 38, d, k) + yz(x + 44, 65, ad, boy=17)
for x in (60, 258):
    ic += yay(x, x + 184, 36) + yz(x + 92, 13, '× rᵏ', TURUNCU, 15)
S3 = svg(500, 82, ic)
a = dizi(3, 2, 12)
assert all(a[n] ** 2 == a[n - k] * a[n + k] for n in range(1, 11) for k in range(1, n + 1) if n + k < 12)
assert (-12) ** 2 == 3 * 48
assert a[3] * a[6] == a[1] * a[8] and 4 + 7 == 2 + 9
B3 = kutu(3, 'Orta Terim', 'Ortadaki terimin karesi, ona eşit uzaklıktaki iki terimin çarpımına eşittir.',
    fr('a, b, c ardışık ise b² = a · c', 'a<sub>n</sub>² = a<sub>n−k</sub> · a<sub>n+k</sub> &nbsp;(n &gt; k)') + S3
    + fr('m + n = p + q ise a<sub>m</sub> · a<sub>n</sub> = a<sub>p</sub> · a<sub>q</sub>', f"Üç terim: {kesir('a', 'r')}, a, a·r"),
    ornek(1, '3, x, 48 bir geometrik dizinin ardışık terimleri ve x &lt; 0 ise x kaçtır?',
          ['x² = 3 · 48 = 144'], 'x = −12'),
    ornek(2, 'Bir geometrik dizide a₄ · a₇ = 20 ise a₂ · a₉ kaçtır?',
          ['4 + 7 = 2 + 9 = 11', 'Çarpımlar eşittir.'], '20'),
    hata('2, b, 32 geometrik (işaret koşulu yok)', 'Yalnız b = 8', 'b = 8 veya b = −8'))


# ================= 4 ve 5. Büyüme / azalma =================
def sutun(r, ilk, adlar, dolgu, kenar, kis=0):
    ic = f'<line x1="6" y1="126" x2="424" y2="126" stroke="#222" stroke-width="1.3"/>'
    for i, ad in enumerate(adlar):
        x, h = 20 + i * 84, ilk * r ** i
        ic += kare(x, round(126 - h, 1), 52, round(h, 1), dolgu, kenar, 3)
        ic += yz(x + 26, round(126 - h - 7, 1), ad) + yz(x + 26, 143, str(i), '#222', 12)
    ic += yz(428, 143, 'n', '#222', 13)
    return svg(440, 148, ic).replace('viewBox="0 0 440 148"', f'viewBox="0 {kis} 440 {148 - kis}"').replace('height="148"', f'height="{148 - kis}"')


S4 = sutun(1.5, 21, ('A₀', 'A₀·r', 'A₀·r²', 'A₀·r³', 'A₀·r⁴'), '#d7eedf', YESIL)
S5 = sutun(2 / 3, 70, ('A₀', 'A₀·r', 'A₀·r²', 'A₀·r³', 'A₀·r⁴'), '#e4e0f8', '#5a49d6', 34)
assert F(11, 10) ** 2 == F(121, 100)
assert 30 * 2 ** (12 // 4) == 240
B4 = kutu(4, 'Büyüme Modeli', 'Her periyotta %p artan miktar geometrik büyür; n periyot sayısıdır (süre ÷ periyot).',
    fr('A<sub>n</sub> = A<sub>0</sub> · r<sup>n</sup>', f"r = 1 + {kesir('p', 100)}") + S4,
    ornek(1, 'Bir ilçenin nüfusu her yıl aynı oranda artarak 2 yılda %21 büyüyor. Yıllık artış yüzde kaçtır?',
          ['r² = 1,21', 'r = 1,1'], '%10'),
    ornek(2, 'Göldeki yosunun alanı 4 günde bir 2 katına çıkıyor. 12. günün sonunda 240 m² ise başlangıçta kaç m²’dir?',
          ['n = 12 ÷ 4 = 3', 'A₀ · 2³ = 240'], '30 m²'),
    hata('%40 artış', 'r = 0,40', 'r = 1,40'))

assert 54 * F(2, 3) ** 3 == 16
assert 96 * F(1, 2) ** (20 // 5) == 6
B5 = kutu(5, 'Azalma Modeli', 'Azalmada 0 &lt; r &lt; 1 olur; r, kalan orandır.',
    fr('A<sub>n</sub> = A<sub>0</sub> · r<sup>n</sup>', f"r = 1 − {kesir('p', 100)}", f"Yarı ömür: r = {kesir(1, 2)}") + S5,
    ornek(1, f"Bir depoda her gün kalan suyun {kesir(1, 3)}’i kullanılıyor. 3 gün sonra 16 L kaldıysa başlangıçta kaç L su vardı?",
          [f"r = {kesir(2, 3)}", f"A₀ · {kesir(8, 27)} = 16"], '54 L'),
    ornek(2, '96 gramlık radyoaktif madde 20 günde 6 grama iniyor. Yarı ömrü kaç gündür?',
          [f"{kesir(6, 96)} = ({kesir(1, 2)})⁴, n = 4", 'Yarı ömür = 20 ÷ 4'], '5 gün'),
    hata('%30 azalma', 'r = 0,30', 'r = 0,70'))

# ================= 6. Sıçrayan top =================
ZY = 116
ic = f'<line x1="6" y1="{ZY}" x2="470" y2="{ZY}" stroke="#222" stroke-width="1.4"/>'
h0, r = 92, .62
ic += f'<line x1="50" y1="{ZY-h0}" x2="50" y2="{ZY}" stroke="{TURUNCU}" stroke-width="2"/>'
ic += f'<circle cx="50" cy="{ZY-h0}" r="7" fill="#fff" stroke="{LACIVERT}" stroke-width="2"/>' + yz(36, ZY - h0 / 2, 'h', boy=16)
x = 50
for i, (w, ad) in enumerate(((170, 'h·r'), (130, 'h·r²'), (100, 'h·r³')), 1):
    y = h0 * r ** i
    ic += (f'<path d="M{x} {ZY}Q{x+w/2} {ZY-2*y:.1f} {x+w} {ZY}" fill="none" stroke="{MAVI}" stroke-width="1.8" stroke-dasharray="5 3"/>'
           + yz(x + w / 2, f'{ZY-y-9:.1f}', ad, boy=14))
    x += w
S6 = svg(476, 120, ic)
assert 50 * F(3, 5) ** 2 == 18
assert 27 + 2 * 27 * F(1, 3) + 27 * F(1, 3) ** 2 == 48
assert 10 + 2 * 5 == 20
B6 = kutu(6, 'Sıçrayan Top', 'n. sıçrayış yüksekliği h · rⁿ (0 &lt; r &lt; 1). İlk iniş tek, sonrakiler çıkış + iniş.',
    S6 + fr('k. yere çarpışa kadar yol = h + 2(h·r + h·r² + … + h·r<sup>k−1</sup>)'),
    ornek(1, f"Her sıçrayışta önceki yüksekliğin {kesir(3, 5)}’i kadar çıkan top 2. sıçrayışta 18 m’ye ulaşıyor. Kaç m’den bırakılmıştır?",
          [f"h · ({kesir(3, 5)})² = 18"], 'h = 50 m'),
    ornek(2, f"27 m’den bırakılan top her sıçrayışta önceki yüksekliğin {kesir(1, 3)}’i kadar yükseliyor. 2. sıçrayışın tepesine kadar kaç m yol alır?",
          ['İniş 27, 1. sıçrayış 9 + 9', '2. sıçrayışta yalnız çıkış: 3'], '48 m'),
    hata(f"h = 10, r = {kesir(1, 2)}; 2. çarpışa kadar yol", '10 + 5 = 15', '10 + 2 · 5 = 20'))

# ================= 7. İlk n terim toplamı =================
tablo7 = ('<table class="tb"><tr><th>S<sub>n</sub></th><td>a₁</td><td>+ a₁r</td><td>+ a₁r²</td><td>+ … + a₁rⁿ⁻¹</td><td></td></tr>'
          '<tr><th>r · S<sub>n</sub></th><td></td><td>a₁r</td><td>+ a₁r²</td><td>+ … + a₁rⁿ⁻¹</td><td>+ a₁rⁿ</td></tr>'
          '<tr><th>fark</th><td colspan="5"><b>(r − 1) · S<sub>n</sub> = a₁rⁿ − a₁</b></td></tr></table>')
tablo7 = tablo7.replace('<th>', '<th style="height:21px">').replace('<td', '<td style="height:21px"')
a = dizi(3, 2, 6); assert sum(a) / sum(a[:3]) == 9
assert sum(dizi(5, -2, 6)) == -105
assert all(sum(dizi(1, 2, n)) == 2 ** n - 1 for n in range(1, 12))
assert sum(dizi(1, 2, 7)) == 127 and dizi(1, 2, 7)[-1] == 64
B7 = kutu(7, 'İlk n Terim Toplamı', 'Sₙ’yi r ile çarpıp çıkarınca aradaki terimler yok olur.',
    tablo7 + fr(f"S<sub>n</sub> = a<sub>1</sub> · {kesir('r<sup>n</sup> − 1', 'r − 1')} &nbsp;(r ≠ 1)",
                    'r = 1 ise S<sub>n</sub> = n · a<sub>1</sub>',
                    '1 + 2 + 4 + … + 2<sup>n−1</sup> = 2<sup>n</sup> − 1'),
    ornek(1, f"r = 2 olan bir geometrik dizide {kesir('S₆', 'S₃')} kaçtır?",
          [f"{kesir('2⁶ − 1', '2³ − 1')} = {kesir(63, 7)}"], '9'),
    ornek(2, '5 − 10 + 20 − … dizisinin ilk 6 teriminin toplamı kaçtır?',
          ['r = −2', f"S₆ = 5 · {kesir('(−2)⁶ − 1', '−2 − 1')}"], '−105'),
    hata('1 + 2 + 4 + … + 64 kaç terim?', '64 = 2⁶, 6 terim', '64 = 2⁷⁻¹, 7 terim'))


# ================= 8. Geometrik desenler =================
def hali(n, s=92):
    ic = f'<rect x="1" y="1" width="{s}" height="{s}" fill="#8fa2ee" stroke="{LACIVERT}" stroke-width="1.4"/>'
    def del_(x, y, w, d):
        nonlocal ic
        if not d:
            return
        t = w / 3
        ic += f'<rect x="{x+t}" y="{y+t}" width="{t}" height="{t}" fill="#fff"/>'
        for i in range(3):
            for j in range(3):
                if (i, j) != (1, 1):
                    del_(x + i * t, y + j * t, t, d - 1)
    del_(1, 1, s, n)
    return svg(s + 2, s + 2, ic)


assert 162 * F(8, 9) ** 2 == 128
assert 108 * F(2, 3) ** 2 == 48
B8 = kutu(8, 'Geometrik Desenler', 'Her adımda çarpan r aynıysa: 1. adım a₁ → n. adım a₁ · rⁿ⁻¹; başlangıç A₀ → n adım sonra A₀ · rⁿ.',
    yanyana((hali(0), 'Başlangıç'), (hali(1), '1. adım'), (hali(2), '2. adım'))
    + fr('Benzer şekil: kenar × k → alan × k²', 'Orta nokta karesi: alan × ½'),
    ornek(1, 'Alanı 162 cm² olan boyalı karede her adımda her boyalı kare 9 eş kareye ayrılıp ortadaki boyasız yapılıyor. 2 adım sonra boyalı alan kaç cm²’dir?',
          [f"Her adımda alanın {kesir(8, 9)}’i kalır.", f"162 · ({kesir(8, 9)})²"], '128 cm²'),
    ornek(2, f"Her karenin kenarı öncekinin {kesir(2, 3)}’ü. 1. karenin çevresi 108 cm ise 3. karenin çevresi kaç cm’dir?",
          [f"Çevre de {kesir(2, 3)} ile çarpılır.", f"108 · ({kesir(2, 3)})²"], '48 cm'),
    hata('Karenin kenarı yarıya inerse', f"Alan × {kesir(1, 2)}", f"Alan × {kesir(1, 4)}"))


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
assert 5 * 9 == 45 and (2 + 2) ** 2 == 2 * (2 + 6) and 2 * 27 == 54 and 3 * 2 ** 5 == 96 and 3 * 4 == 12 and 3 * 32 == 96
assert 10 ** 2 == 4 * 25 and 6 / 3 + 6 + 6 * 3 == 26 and 2 * 6 * 18 == 216
assert 500 * 16 == 8000 and yakin(200 * 1.1 ** 2, 242) and 36 * 1.5 == 54
assert 80 / 8 == 10 and yakin(1000 * .8 ** 2, 640) and 64 / 2 ** 3 == 8
assert yakin(81 * (2 / 3) ** 3, 24) and 16 + 2 * (8 + 4) == 40 and yakin(16 * (3 / 4) ** 2, 9)
assert sum(3 ** i for i in range(5)) == 121 and sum(4 * 2 ** i for i in range(5)) == 124 and sum(3 ** i for i in range(4)) == 10 * sum(3 ** i for i in range(2))
assert 64 / 2 ** 3 == 8 and 3 ** 4 == 81 and (8 / 4) ** 2 == 4

EK = [
 ('Her terim öncekinin aynı sayı katıdır; bu yüzden art arda iki terimi bölünce hep r çıkar.',
  'Geometrik dizide fark değil oran sabittir.',
  [('3, 6, 12, … geometrik dizisinin ortak çarpanı kaçtır?', '2'),
   (f"a₁ = 5, r = −3 ise a₃ kaçtır?", '45'),
   ('x, x + 2, x + 6 bir geometrik dizinin ardışık terimleri ise x kaçtır?', '2')]),
 ('Birinci terimden n. terime n − 1 adım vardır ve her adımda r ile çarpılır.',
  '5. terime 4 adımda varılır.',
  [('a₁ = 2, r = 3 olan geometrik dizide a₄ kaçtır?', '54'),
   ('a₆ kaçtır?', '96'),
   ('a₃ = 12, a₆ = 96 olan geometrik dizide a₁ kaçtır?', '3')]),
 ('Ortadaki terime göre biri rᵏ’ye bölünmüş, öbürü rᵏ ile çarpılmıştır; çarpınca rᵏ’ler sadeleşir.',
  'Kare alındığı için iki işaret de mümkündür.',
  [('4, x, 25 geometrik dizinin ardışık terimleri ve x &gt; 0 ise x kaçtır?', '10'),
   ('a₅ = 6 olan geometrik dizide a₃ · a₇ kaçtır?', '36'),
   ('Artan geometrik dizinin ardışık üç teriminin çarpımı 216, toplamı 26’dır. En büyüğü kaçtır?', '18')]),
 ('Artış her seferinde yeni miktar üzerinden hesaplanır; bu da aynı çarpanla art arda çarpmak demektir.',
  'Eski miktar da kalır: çarpan 1 + p/100 olur.',
  [('500 bakteri her saat 2 katına çıkıyor. 4 saat sonra kaç olur?', '8000'),
   ('200 TL’lik ürüne art arda iki kez %10 zam yapılıyor. Son fiyat kaç TL olur?', '242'),
   ('4. sütunun değeri kaç olur?', '54')]),
 ('Her dönem bir öncekinin belli bir oranı kalır; kalan miktar o oranın kuvvetiyle küçülür.',
  'Çarpan azalan oran değil kalan orandır.',
  [('80 L suyun her gün yarısı kullanılıyor. 3 gün sonra kaç L kalır?', '10'),
   ('1000 TL’lik eşya her yıl %20 değer kaybediyor. 2 yıl sonra kaç TL eder?', '640'),
   ('Yarı ömrü 6 saat olan 64 mg ilaçtan 18 saat sonra kaç mg kalır?', '8')]),
 ('Her sıçrayış öncekinin r katıdır; top o yüksekliği hem çıkar hem iner.',
  'İlk düşüş tek, sonraki yükseklikler iki kez sayılır.',
  [(f"81 m’den bırakılan top önceki yüksekliğin {kesir(2, 3)}’ü kadar sıçrıyor. 3. sıçrayışta kaç m yükselir?", '24'),
   ('3. yere çarpışa kadar toplam kaç m yol alır?', '40'),
   (f"Top önceki yüksekliğin {kesir(3, 4)}’ü kadar çıkıyor; 2. sıçrayışta 9 m’ye ulaşıyor. Kaç m’den bırakılmıştır?", '16')]),
 ('rSₙ ile Sₙ’nin ortak terimleri çıkarmada yok olur; yalnız ilk ve son uç kalır.',
  '1 de bir terimdir: 2⁰.',
  [('1 + 3 + 9 + 27 + 81 toplamı kaçtır?', '121'),
   ('a₁ = 4, r = 2 olan geometrik dizide ilk 5 terimin toplamı kaçtır?', '124'),
   (f"r &gt; 0 ve {kesir('S₄', 'S₂')} = 10 ise r kaçtır?", '3')]),
 ('Her adım aynı işlemi tekrarladığı için sayı, kenar ya da alan sabit bir çarpanla değişir.',
  'Alan, kenar oranının karesiyle değişir.',
  [('Alanı 64 olan karede 3. içteki karenin alanı kaçtır?', '8'),
   ('5. şekilde kaç boyalı üçgen olur?', '81'),
   ('İlk karenin kenarı 8’dir ve her adımda kenar yarıya iniyor. 3. karenin alanı kaçtır?', '4')]),
]
# ---------- Sen dene şekilleri ----------
def sk_svg(w, h, *ic):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(ic)}</svg>'


def sk_l(x1, y1, x2, y2, renk=LACIVERT, k=1.8, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def sk_t(x, y, m, renk=LACIVERT, boy=12, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def sk_p(d, renk=MAVI, k=2, dolgu='none'):
    return f'<path d="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}" stroke-linejoin="round"/>'


def sk_nokta(x, y, renk=MAVI):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{renk}"/>'


def sk_uc(x, y, r, a):
    import math
    return x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a))


def sk_yay(x, y, r, a, b, renk=TURUNCU, k=1.8):
    p, q = sk_uc(x, y, r, a), sk_uc(x, y, r, b)
    return sk_p(f'M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {int(b - a > 180)} 0 {q[0]:.1f} {q[1]:.1f}', renk, k)


def sk_koy(i, j, metin, sekil):
    """i. sayfanın j. Sen dene sorusu: metin solda, şekil sağda; cevap değişmez."""
    cevap = EK[i - 1][2][j - 1][1]
    EK[i - 1][2][j - 1] = ('<span style="display:flex;align-items:center;justify-content:space-between;gap:8px">'
                           f'<span style="flex:1">{metin}</span>{sekil}</span>', cevap)


def sk_g(f, a, b, x0, x1, y0, y1, bx, by, renk=MAVI):
    g = Graf(x0, x1, y0, y1, bx, by, pay=12)
    g.egri(f, a, b, renk)
    return g

g = Graf(-.6, 4.6, -2, 15, 26, 6.5, pay=12)
for n_, v_ in ((1, 3), (2, 6), (3, 12)):
    g.nokta(n_, v_); g.kilavuz(n_, v_); g.isaret_x(n_); g.isaret_y(v_)
g.g = [e.replace('>x</text>', '>n</text>').replace('>y</text>', '>aₙ</text>') for e in g.g]
sk_koy(2, 2, 'Şekilde bir geometrik dizinin ilk üç terimi veriliyor. a₆ kaçtır?', g.svg())
ic = [sk_l(8, 78, 146, 78, '#222', 1.2)]
for i_, (v_, ad_) in enumerate(((16, '16'), (24, '24'), (36, '36'), (54, '?'))):
    x_ = 18 + 32 * i_
    ic += [f'<rect x="{x_}" y="{78 - v_}" width="22" height="{v_}" fill="{"#fff" if ad_ == "?" else "#d7eedf"}" stroke="{YESIL}"' + (' stroke-dasharray="4 3"' if ad_ == '?' else '') + '/>',
           sk_t(x_ + 11, 78 - v_ - 5, ad_)]
sk_koy(4, 3, 'Sütun yükseklikleri geometrik dizi oluşturuyor. 4. sütunun değeri kaçtır?', sk_svg(152, 86, *ic))
sk_koy(6, 2, f"Şekildeki top 16 m’den bırakılıyor ve her seferinde yarı yüksekliğe çıkıyor. 3. yere çarpışa kadar toplam kaç m yol alır?", sk_svg(160, 96,
       sk_l(8, 84, 156, 84, '#222', 1.3), sk_l(20, 12, 20, 84, TURUNCU, 2), sk_nokta(20, 12, LACIVERT),
       sk_p('M20 84Q55 -2 90 84', MAVI, 1.6), sk_p('M90 84Q115 40 140 84', MAVI, 1.6),
       sk_t(33, 22, '16'), sk_t(55, 34, '8'), sk_t(115, 56, '4')))
ic = [f'<rect x="4" y="4" width="88" height="88" fill="#dfe5ff" stroke="{LACIVERT}" stroke-width="1.6"/>']
pts_ = [(4, 4), (92, 4), (92, 92), (4, 92)]
for k_ in range(3):
    pts_ = [((pts_[i_][0] + pts_[(i_ + 1) % 4][0]) / 2, (pts_[i_][1] + pts_[(i_ + 1) % 4][1]) / 2) for i_ in range(4)]
    ic.append(sk_p('M' + 'L'.join(f'{x_} {y_}' for x_, y_ in pts_) + 'Z', MAVI, 1.6, ('#fff', '#c3cdf7', '#fff')[k_]))
sk_koy(8, 1, 'Alanı 64 olan karenin kenar orta noktaları art arda birleştiriliyor. 3. adımda oluşan karenin alanı kaçtır?', sk_svg(96, 96, *ic))


def ucg(x, y, a, d):
    h_ = a * .866
    if d == 0:
        return [sk_p(f'M{x:.1f} {y:.1f}h{a:.1f}l{-a / 2:.1f} {-h_:.1f}Z', MAVI, .8, '#8fa2ee')]
    return ucg(x, y, a / 2, d - 1) + ucg(x + a / 2, y, a / 2, d - 1) + ucg(x + a / 4, y - h_ / 2, a / 2, d - 1)


ic = []
for k_ in range(3):
    ic += ucg(4 + 58 * k_, 52, 50, k_) + [sk_t(29 + 58 * k_, 66, f'{k_ + 1}.', '#222', 10)]
sk_koy(8, 2, 'Şekiller aynı kurala göre ilerliyor. 5. şekilde kaç boyalı üçgen olur?', sk_svg(176, 70, *ic))
assert len(EK) == 8

KONU = 'Geometrik Dizi'
yaz_ozet(D, PID, KONU,
    ['Ortak çarpan', 'Genel terim', 'Orta terim', 'Büyüme ve azalma', 'Sıçrayan top', 'İlk n terim toplamı',
     'Geometrik desenler'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8], EK)], sinav='AYT')

# uzun konu adı başlık kutusuna sığsın: eski özetin başlık biçimi korunur
_yol = os.path.join(D, 'konu-ozeti.html')
_h = open(_yol, encoding='utf-8').read()
_eski = f'<br>{KONU} – Konu Özeti</h1>'
assert _eski in _h
open(_yol, 'w', encoding='utf-8').write(_h.replace(_eski, '<br>' + 'Geometrik Dizi – Konu Özeti' + '</h1>'))
