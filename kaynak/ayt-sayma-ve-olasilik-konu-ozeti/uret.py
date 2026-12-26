"""AYT Sayma ve Olasılık konu özeti (mavi tema, 10 konu, 10 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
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

from itertools import permutations as perm, combinations as comb, product
from fractions import Fraction as Fr
from math import factorial as fk, comb as C

PID = 'ayt-sayma-ve-olasilik-konu-ozeti'
ACIK, KENAR, SIYAH = '#e8ecfd', '#b9c4f2', '#222'


# ---------- küçük SVG araçları ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + ''.join(g) + '</svg>'


def yz(x, y, m, renk=LACIVERT, boy=13, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=SIYAH, k=1.4, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def nk(x, y, r=4, renk=MAVI):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{renk}"/>'


def kt(x, y, w, h, dolgu=ACIK, cerceve=KENAR, k=1.3, rx=6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{dolgu}" stroke="{cerceve}" stroke-width="{k}"/>'


def egri(d, renk=MAVI, k=2.2):
    return f'<path d="{d}" fill="none" stroke="{renk}" stroke-width="{k}"/>'


def frc(a, b):
    return kesir(a, b)


# ================= 1. Toplama ve çarpma =================
g = [egri('M40 34Q110 0 180 34'), egri('M40 34Q110 68 180 34'),
     egri('M180 34Q260 -8 340 34'), cz(180, 34, 340, 34, MAVI, 2.2), egri('M180 34Q260 76 340 34'),
     egri('M40 34C80 100 300 100 340 34', TURUNCU), egri('M40 34C60 134 320 134 340 34', TURUNCU)]
for x, ad, dx in ((40, 'A', -18), (180, 'B', 0), (340, 'C', 18)):
    g.append(nk(x, 34, 6, LACIVERT))
    g.append(yz(x + dx, 39 if dx else 18, ad, LACIVERT, 15))
Y1 = svg(380, 113, *g)
yollar = [('ab', i, j) for i in range(2) for j in range(3)] + [('ac', k) for k in range(2)]
assert len(yollar) == 8
assert len(list(product(range(4), repeat=3))) == 64
assert sum(1 for n in range(10, 100) if len(set(str(n))) == 2) == 81
B1 = kutu(1, 'Toplama ve Çarpma Yoluyla Sayma',
    '“veya” ise topla, “ve” ise çarp. İsteğe bağlı seçimde “almama” da bir seçenektir.',
    formul('<span>veya: m + n</span>', '<span>ve: n₁ · n₂ · … · n<sub>k</sub></span>') + Y1,
    ornek(1, 'Şekildeki yollarla A’dan C’ye kaç farklı şekilde gidilir? (Geri dönmek yok.)',
          ['B’den: 2 · 3 = 6, doğrudan: 2'], '6 + 2 = 8'),
    ornek(2, '3 öğrencinin her biri 4 kulüpten birine yazılacak. Kaç farklı yazılım olur?',
          ['Her biri 4 seçenek: 4 · 4 · 4'], '64'),
    hata('Rakamları farklı iki basamaklı sayılar (önce kısıtlı basamak)', '10 · 9 = 90', '9 · 9 = 81'))

# ================= 2. Permütasyon =================
g = [kt(8, 30, 122, 58, '#fff3e4', TURUNCU, 2, 10)]
for i, (h, x) in enumerate((('A', 16), ('B', 72), ('C', 148), ('D', 208), ('E', 268))):
    g.append(kt(x, 38, 50, 42, ACIK, MAVI, 1.4))
    g.append(yz(x + 25, 65, h, LACIVERT, 17))
g.append(yz(69, 20, 'blok içi: 2!', TURUNCU, 13))
g.append(yz(228, 20, 'blok + 3 kişi: 4!', MAVI, 13))
P2 = svg(326, 90, *g).replace('width="326" height="90"', 'width="290" height="80"')
assert len(list(perm(range(7), 3))) == 210
kit = ['m1', 'm2', 'm3', 'f1', 'f2']
assert sum(1 for p in perm(kit) if sum(p[i][0] != p[i + 1][0] for i in range(4)) == 1) == 24
assert sum(1 for p in perm('ENAB') if abs(p.index('E') - p.index('N')) == 1) == 12
B2 = kutu(2, 'Permütasyon (Sıralama)',
    'Sıra önemliyse diz. Yan yana olacaklar tek blok olur; “yan yana değil” = tümü − yan yana.',
    formul('<span>n! = n · (n − 1) · … · 1,&nbsp; 0! = 1</span>',
           f"<span>P(n, r) = {frc('n!', '(n − r)!')},&nbsp; r ≤ n</span>") + P2,
    ornek(1, '7 atletin yarışında altın, gümüş, bronz kaç türlü dağılır? (Beraberlik yok.)',
          ['P(7, 3) = 7 · 6 · 5'], '210'),
    ornek(2, '3 farklı matematik, 2 farklı fizik kitabı; aynı dersler yan yana, kaç dizilim?',
          ['İki blok: 2! · 3! · 2!'], '24'),
    hata('4 kişilik sırada Ece ile Naz yan yana', '3! = 6', '3! · 2! = 12'))

# ================= 3. Tekrarlı ve dairesel =================
g = []
for i, h in enumerate('ELLE'):
    x = 6 + i * 44
    g.append(kt(x, 30, 38, 46, '#fff3e4' if h == 'E' else ACIK, TURUNCU if h == 'E' else MAVI, 1.6))
    g.append(yz(x + 19, 59, h, LACIVERT, 18))
g.append(yz(91, 102, f'4! / (2! · 2!) = 6', LACIVERT, 13))
S1 = svg(182, 114, *g)
assert len(set(perm('ELLE'))) == 6


def masa(adlar):
    import math
    g = [f'<circle cx="62" cy="62" r="28" fill="#f3e6cf" stroke="#c9a96b" stroke-width="1.5"/>']
    for i, h in enumerate(adlar):
        t = math.radians(-90 + 90 * i)
        x, y = round(62 + 46 * math.cos(t), 1), round(62 + 46 * math.sin(t), 1)
        g.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{ACIK}" stroke="{MAVI}" stroke-width="1.6"/>')
        g.append(yz(x, y + 5, h, LACIVERT, 13))
    return svg(124, 124, *g)


S3 = yanyana((S1, 'Aynı harfler yer değiştirince dizi aynı'),
             ('<div style="display:flex;align-items:center;gap:10px">' + masa('ABCD') + '<b style="font-size:18px">=</b>'
              + masa('DABC') + '</div>', 'Döndürülünce aynı oturuş'))
assert len(set(perm('KELEBEK'))) == fk(7) // (fk(3) * fk(2)) == 420
oturus = set()
for p in perm(['k1', 'k2', 'k3', 'e1', 'e2', 'e3']):
    if all(p[i][0] != p[(i + 1) % 6][0] for i in range(6)):
        oturus.add(min(p[i:] + p[:i] for i in range(6)))
assert len(oturus) == 12
B3 = kutu(3, 'Tekrarlı ve Dairesel Permütasyon',
    'Özdeşlerin kendi aralarındaki sıralarını böl; yuvarlak masada bir kişiyi sabitle.',
    formul(f"<span>Tekrarlı: {frc('n!', 'n₁! · n₂! · … · n<sub>k</sub>!')}</span>", '<span>Dairesel: (n − 1)!</span>') + S3,
    ornek(1, 'KELEBEK kelimesinin harfleriyle (anlamlı ya da anlamsız) 7 harfli kaç dizi yazılır?',
          ['E 3 kez, K 2 kez geçiyor.', f"{frc('7!', '3! · 2!')}"], '420'),
    ornek(2, '3 kız ve 3 erkek yuvarlak masaya bir kız bir erkek sırayla kaç farklı biçimde oturur?',
          ['Kızlar dairesel: (3 − 1)! = 2', 'Erkekler aradaki yerlere: 3! = 6'], '2 · 6 = 12'),
    hata('5 kişi yuvarlak masada', '5! = 120', '4! = 24'))

# ================= 4. Kombinasyon =================
g = [yz(40, 24, '{A, B, C, D}', LACIVERT, 13, 'start'), yz(40, 62, 'sıralı:', GRI, 13, 'start'),
     yz(40, 118, 'sırasız:', MAVI, 13, 'start')]
ikili = [''.join(p) for p in comb('ABCD', 2)]
for i, s in enumerate(ikili):
    x = 112 + i * 64
    g.append(kt(x, 44, 54, 46, '#fff', KENAR))
    g.append(yz(x + 27, 63, s, GRI))
    g.append(yz(x + 27, 82, s[::-1], GRI))
    g.append(cz(x + 27, 90, x + 27, 100, MAVI, 1.4))
    g.append(kt(x, 100, 54, 28, ACIK, MAVI))
    g.append(yz(x + 27, 119, s))
g.append(yz(300, 24, 'P(4, 2) = 12,&#160; C(4, 2) = 6', LACIVERT, 13))
K4 = svg(500, 134, *g)
assert len(list(perm('ABCD', 2))) == 12 and len(ikili) == 6
kisi = ['t'] * 6 + ['o'] * 4
assert sum(1 for s in comb(range(10), 3) if sum(kisi[i] == 'o' for i in s) <= 1) == 80
assert sum(1 for s in comb(range(10), 7) if {0, 1, 2} <= set(s)) == 35
assert len(list(perm(range(8), 2))) == 56
B4 = kutu(4, 'Kombinasyon (Seçme)', 'Sıra önemsizse seç (kombinasyon), sıra ya da görev önemliyse diz (permütasyon).',
    formul(f"<span>C(n, r) = {frc('n!', 'r! · (n − r)!')},&nbsp; r ≤ n</span>",
           '<span>C(n, r) = C(n, n − r)</span>', '<span>C(n, 0) = 1,&nbsp; C(n, 1) = n</span>') + K4,
    ornek(1, '6 öğretmen ve 4 öğrenciden, en çok 1 öğrencinin bulunduğu 3 kişilik kaç ekip kurulur?',
          ['0 öğrenci: C(6, 3) = 20', '1 öğrenci: C(4, 1) · C(6, 2) = 60'], '20 + 60 = 80'),
    ornek(2, '10 soruluk sınavda ilk 3 soru zorunludur. Toplam 7 soru cevaplayacak öğrenci kaç farklı seçim yapar?',
          ['Kalan 7 sorudan 4 soru seçilir.', 'C(7, 4)'], '35'),
    hata('8 kişiden bir başkan, bir yardımcı', 'C(8, 2) = 28', 'P(8, 2) = 56'))

# ================= 5. Geometri =================
g = [cz(8, 30, 160, 30), cz(8, 100, 160, 100)]
ust, alt = (24, 60, 100, 140), (40, 90, 130)
g.append(f'<path d="M24 30L100 30L90 100z" fill="#dfe5fc" stroke="{MAVI}" stroke-width="1.8"/>')
g += [nk(x, 30, 4.5, KIRMIZI) for x in ust] + [nk(x, 100, 4.5, KIRMIZI) for x in alt]
g += [yz(168, 34, 'd₁', SIYAH, 13, 'start'), yz(168, 104, 'd₂', SIYAH, 13, 'start'),
      yz(84, 15, 'a nokta', KIRMIZI, 12), yz(84, 124, 'b nokta', KIRMIZI, 12)]
G1 = svg(192, 130, *g)
import math
cp = [(round(65 + 52 * math.cos(math.radians(-90 + 60 * i)), 1), round(65 + 52 * math.sin(math.radians(-90 + 60 * i)), 1))
      for i in range(6)]
g = [f'<circle cx="65" cy="65" r="52" fill="none" stroke="{GRI}" stroke-width="1.2"/>',
     f'<path d="M{cp[0][0]} {cp[0][1]}L{cp[2][0]} {cp[2][1]}L{cp[3][0]} {cp[3][1]}z" fill="#dfe5fc" stroke="{MAVI}" stroke-width="1.8"/>']
g += [nk(x, y, 4.5, KIRMIZI) for x, y in cp]
G2 = svg(130, 130, *g)
g = [kt(52, 34, 80, 52, '#dfe5fc', '#dfe5fc', 0, 0)]
g += [cz(10, y, 180, y) for y in (34, 86, 112)] + [cz(x, 18, x, 126) for x in (26, 52, 132, 164)]
g += [cz(52, y, 132, y, MAVI, 3) for y in (34, 86)] + [cz(x, 34, x, 86, MAVI, 3) for x in (52, 132)]
G3 = svg(190, 130, *g)
assert len(list(comb(range(9), 3))) - len(list(comb(range(4), 3))) == 80
assert sum(1 for i, j in comb(range(10), 2) if (j - i) % 10 not in (1, 9)) == 35
assert C(6, 3) - C(3, 3) == 19
B5 = kutu(5, 'Kombinasyon ve Geometri',
    'Doğru parçası için 2 nokta, üçgen için doğrusal olmayan 3 nokta, dikdörtgen için 2 yatay + 2 dikey çizgi seç.',
    yanyana((G1, 'C(a, 2) · b + C(b, 2) · a üçgen'), (G2, 'Çemberde n nokta: C(n, 3) üçgen'),
            (G3, 'C(yatay, 2) · C(dikey, 2)'))
    + formul('<span>n kenarlı dışbükey çokgende köşegen: C(n, 2) − n</span>'),
    ornek(1, 'Düzlemde 9 noktanın yalnız 4’ü doğrusaldır (başka doğrusal üçlü yok). Kaç üçgen çizilir?',
          ['Tüm üçlüler: C(9, 3) = 84', 'Doğrusal üçlüler: C(4, 3) = 4'], '84 − 4 = 80'),
    ornek(2, 'Dışbükey bir ongenin kaç köşegeni vardır?',
          ['C(10, 2) = 45 doğru parçası', '10 tanesi kenar: 45 − 10'], '35'),
    hata('6 noktanın 3’ü doğrusalsa üçgen sayısı', 'C(6, 3) = 20', '20 − 1 = 19'))

# ================= 6. En kısa yol, özdeş dağıtım =================
g = []
X, Ys = [30 + 34 * i for i in range(5)], [22 + 34 * j for j in range(4)]
g += [cz(x, Ys[0], x, Ys[-1], GRI) for x in X] + [cz(X[0], y, X[-1], y, GRI) for y in Ys]
g.append(egri(f'M{X[0]} {Ys[3]}H{X[2]}V{Ys[1]}H{X[4]}V{Ys[0]}', TURUNCU, 3.5))
g += [nk(X[0], Ys[3], 5, KIRMIZI), nk(X[4], Ys[0], 5, YESIL), yz(16, Ys[3] + 5, 'A', KIRMIZI, 15),
      yz(X[4] + 15, Ys[0] + 5, 'B', YESIL, 15), yz((X[0] + X[4]) / 2, Ys[3] + 24, 'm = 4 sağ', LACIVERT, 12),
      yz(X[4] + 10, (Ys[0] + Ys[3]) / 2 + 4, 'n = 3 yukarı', LACIVERT, 12, 'start')]
Gy = svg(270, 156, *g)
g = []
for i, s in enumerate('oo|ooo|o'):
    x = 16 + i * 26
    g.append(nk(x, 42, 9, TURUNCU) if s == 'o' else cz(x, 24, x, 60, LACIVERT, 4))
g.append(yz(107, 90, '6 özdeş top, 3 kutu:', LACIVERT, 12))
g.append(yz(107, 108, '8 yerin 2’si ayraç', LACIVERT, 12))
Gt = svg(214, 118, *g)
yol = [p for p in set(perm('SSSSSUUU'))]
assert len(yol) == C(8, 3) and sum(1 for p in yol if p[0] == 'U') == 21
assert sum(1 for p in product(range(7), repeat=4) if sum(p) == 6) == 84
assert sum(1 for p in product(range(7), repeat=3) if sum(p) == 6) == C(8, 2)
B6 = kutu(6, 'En Kısa Yol ve Özdeş Dağıtım',
    'Uğranacak noktada yolları çarp; kapalı nokta için oradan geçenleri tümünden çıkar.',
    yanyana((Gy, 'A → B en kısa yol: C(m + n, m)'), (Gt, 'n özdeş, r kutu: C(n + r − 1, r − 1)'))
    + formul('<span>Her kutuya en az 1 ise önce birer tane koy, kalanı dağıt.</span>'),
    ornek(1, '5 birim sağ, 3 birim yukarı gidilecek ızgarada ilk adımı yukarı olan kaç en kısa yol vardır?',
          ['Kalan: 5 sağ, 2 yukarı', 'C(7, 2)'], '21'),
    ornek(2, '6 özdeş kalem 4 öğrenciye kaç farklı biçimde dağıtılır? (Kalem almayan olabilir.)',
          ['n = 6, r = 4', 'C(6 + 4 − 1, 3) = C(9, 3)'], '84'),
    hata('A’dan C’ye 3, C’den B’ye 4 yol; C’ye uğra', '3 + 4 = 7', '3 · 4 = 12'))

# ================= 7. Binom =================
tablo = ('<table class="tb"><tr><th>r</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td></tr>'
         '<tr><th>terim</th><td><b>x⁴</b></td><td><b>4x³y</b></td><td><b>6x²y²</b></td><td><b>4xy³</b></td><td><b>y⁴</b></td></tr>'
         '</table>')
tb = ('<div style="display:flex;flex-direction:column;align-items:center;gap:3px"><b style="color:var(--lacivert)">'
      '(x + y)⁴: 4 + 1 = 5 terim, üsler toplamı 4</b>' + tablo + '</div>')
assert [C(4, r) for r in range(5)] == [1, 4, 6, 4, 1]
assert C(6, 2) * (-2) ** 2 == 60
p4 = lambda x: (2 * x - 3) ** 4
assert p4(0) == 81 and p4(1) == 1
B7 = kutu(7, 'Binom Açılımı',
    'n + 1 terim vardır, her terimde üsler toplamı n’dir. x − y açılımında y’nin eksisi de üsse girer.',
    formul('<span>(x + y)ⁿ = C(n, 0)xⁿ + C(n, 1)xⁿ⁻¹y + … + C(n, n)yⁿ</span>')
    + formul('<span style="font-size:14px">(r + 1). terim: C(n, r) · xⁿ⁻ʳ · yʳ</span>',
             '<span style="font-size:14px">Sabit terim: x’in üssü 0</span>') + tb
    + formul('<span style="font-size:14px">Katsayılar toplamı: değişkenlere 1 yaz</span>'),
    ornek(1, '(x − 2)⁶ açılımında x’in azalan kuvvetlerine göre baştan 3. terim nedir?',
          ['r = 2: C(6, 2) · x⁴ · (−2)²', '15 · 4 · x⁴'], '60x⁴'),
    ornek(2, 'P(x) = (2x − 3)⁴ açılımında sabit terim, katsayılar toplamından kaç fazladır?',
          ['Sabit: P(0) = (−3)⁴ = 81', 'Toplam: P(1) = (−1)⁴ = 1'], '80'),
    hata('(x + 2)³ katsayılar toplamı', 'x = 0 yaz: 8', 'x = 1 yaz: 27'))

# ================= 8. Pascal =================
g = []
for n in range(6):
    y = 6 + n * 33
    g.append(yz(8, y + 19, f'n = {n}', GRI, 12, 'start'))
    for r in range(n + 1):
        x = 235 - n * 27 + r * 54
        vurgu = (n, r) in ((3, 1), (3, 2))
        sonuc = (n, r) == (4, 2)
        dolgu = '#ffe3c7' if vurgu else ('#d6f2e3' if sonuc else ACIK)
        cer = TURUNCU if vurgu else (YESIL if sonuc else KENAR)
        g.append(kt(x - 21, y, 42, 27, dolgu, cer, 1.6))
        g.append(yz(x, y + 19, C(n, r), LACIVERT, 14))
    g.append(yz(405, y + 19, f'toplam {2 ** n}', MAVI, 12, 'start'))
assert C(3, 1) + C(3, 2) == C(4, 2)
Gp = svg(490, 200, *g)
assert C(9, 4) + C(9, 5) == 252 and [C(10, r) for r in range(11)][2] + [C(10, r) for r in range(11)][-3] == 90
B8 = kutu(8, 'Pascal Üçgeni', 'Kenarlar 1’dir, içteki her sayı üstündeki ikisinin toplamıdır; numaralar 0’dan başlar, satır simetriktir.',
    formul('<span style="font-size:14px">C(n − 1, r − 1) + C(n − 1, r) = C(n, r),&nbsp; 0 &lt; r &lt; n</span>',
           '<span style="font-size:14px">n. satır toplamı: 2ⁿ</span>')
    + Gp.replace('width="490" height="200"', 'width="426" height="174"'),
    ornek(1, 'C(9, 4) + C(9, 5) toplamı kaçtır?',
          ['Pascal kuralı: C(10, 5)', f"{frc('10 · 9 · 8 · 7 · 6', '5!')}"], '252'),
    ornek(2, 'Pascal üçgeninin n = 10 satırında baştan 3. ve sondan 3. sayıların toplamı kaçtır?',
          ['Simetri: iki sayı eşittir.', '2 · C(10, 2) = 2 · 45'], '90'),
    hata('n = 5 satırında', '5 sayı vardır', '6 sayı vardır'))

# ================= 9. Olasılık =================
g = [yz(130, 14, '1. zar', GRI, 12), yz(8, 14, '2. zar', GRI, 12, 'start')]
for i in range(1, 7):
    g.append(yz(62 + 27 * (i - 1), 32, i, SIYAH, 12))
    g.append(yz(36, 52 + 18 * (i - 1), i, SIYAH, 12))
    for j in range(1, 7):
        s = i + j == 5
        g.append(nk(62 + 27 * (i - 1), 48 + 18 * (j - 1), 6 if s else 3.2, TURUNCU if s else '#9aa5de'))
Gz = svg(218, 146, *g)
sonuc = [(i, j) for i in range(1, 7) for j in range(1, 7)]
assert sum(1 for i, j in sonuc if i + j == 5) == 4
assert 1 - Fr(C(5, 3), C(9, 3)) == Fr(37, 42)
assert Fr(sum(1 for i, j in sonuc if i in (2, 3, 5) and j > 4), 36) == Fr(1, 6)
assert Fr(sum(1 for p in product('YT', repeat=2) if set(p) == {'Y', 'T'}), 4) == Fr(1, 2)
B9 = kutu(9, 'Olasılık', 'Tüm sonuçlar eş olasılıklıysa istenen ve tüm durumları aynı yöntemle say.',
    yandan((f"<span>P(A) = {frc('s(A)', 's(E)')},&nbsp; 0 ≤ P(A) ≤ 1</span>",
            '<span>P(A′) = 1 − P(A)</span>',
            '<span>Bağımsız: P(A ∩ B) = P(A) · P(B)</span>',
            f"<span>Deneysel: {frc('gözlenen sayı', 'deneme sayısı')}</span>"),
           f'<div style="display:flex;flex-direction:column;align-items:center">{Gz.replace(chr(34).join(["width=","218"," height=","146",""]), chr(34).join(["width=","200"," height=","134",""]))}'
           f'<b style="color:var(--lacivert);font-size:12.5px">Toplam 5: {frc(4, 36)}</b></div>'),
    ornek(1, '5 sarı, 4 yeşil toptan aynı anda 3 top çekiliyor. En az birinin yeşil olma olasılığı kaçtır?',
          [f"Hiç yeşil yok: {frc('C(5, 3)', 'C(9, 3)')} = {frc(5, 42)}"], f"1 − {frc(5, 42)} = {frc(37, 42)}"),
    ornek(2, 'Bir zar iki kez atılıyor. İlkinde asal sayı, ikincisinde 4’ten büyük sayı gelme olasılığı kaçtır?',
          ['Atışlar bağımsızdır.'], f"{frc(3, 6)} · {frc(2, 6)} = {frc(1, 6)}"),
    hata('İki parada bir yazı, bir tura', '1/3 (YY, TT, YT)', '2/4 (YT ve TY ayrı)'))

# ================= 10. Koşullu ve toplam =================
g = [cz(14, 80, 150, 38, MAVI, 2), cz(14, 80, 150, 122, MAVI, 2),
     cz(178, 38, 344, 15, MAVI, 2), cz(178, 38, 344, 61, MAVI, 2),
     cz(178, 122, 344, 99, MAVI, 2), cz(178, 122, 344, 145, MAVI, 2), nk(14, 80, 5, LACIVERT)]
g += [yz(164, 43, 'A', LACIVERT, 15), yz(164, 127, 'A′', LACIVERT, 15)]
g += [yz(360, y + 5, m, LACIVERT, 15) for y, m in ((15, 'B'), (61, 'B′'), (99, 'B'), (145, 'B′'))]
g += [yz(64, 44, 'P(A)', TURUNCU, 12), yz(64, 125, 'P(A′)', TURUNCU, 12),
      yz(244, 15, 'P(B|A)', TURUNCU, 12), yz(244, 99, 'P(B|A′)', TURUNCU, 12)]
Ga = svg(376, 160, *g).replace('width="376" height="160"', 'width="282" height="120"')
assert Fr(len([k for k in (1, 3, 5) if k > 3]), 3) == Fr(1, 3)
top = Fr(0)
for t in ('K', 'K', 'B'):
    iki = ['K', 'B', 'B', t]
    top += Fr(1, 3) * Fr(iki.count('K'), 4)
assert top == Fr(5, 12) and Fr(2, 10) / Fr(5, 10) == Fr(2, 5)
B10 = kutu(10, 'Koşullu ve Toplam Olasılık',
    '“… olduğu bilindiğine göre” sözüyle verilen olay paydaya yazılır. Ağaçta yol boyunca çarp, yolları topla.',
    formul(f"<span>P(A | B) = {frc('P(A ∩ B)', 'P(B)')},&nbsp; P(B) ≠ 0</span>")
    + formul('<span>P(B) = P(A) · P(B | A) + P(A′) · P(B | A′),&nbsp; 0 &lt; P(A) &lt; 1</span>') + Ga,
    ornek(1, 'Atılan bir zarın tek sayı geldiği biliniyor. Bu sayının 3’ten büyük olma olasılığı kaçtır?',
          ['{1, 3, 5} içinde yalnız 5 uygun.'], frc(1, 3)),
    ornek(2, 'I. torba: 2 kırmızı, 1 beyaz. II. torba: 1 kırmızı, 2 beyaz. I’den rastgele bir top II’ye atılıp II’den bir top çekiliyor. Kırmızı gelme olasılığı kaçtır?',
          ['Atılan top kırmızı ya da beyaz olabilir.'],
          f"{frc(2, 3)} · {frc(2, 4)} + {frc(1, 3)} · {frc(1, 4)} = {frc(5, 12)}"),
    hata('P(A ∩ B) = 0,2 ve P(B) = 0,5 ise P(A | B)', '0,2', '0,4'))


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
assert 4 * 3 == 12 and 3 * 2 * 1 * 2 == 12
assert sum(1 for p in perm('01234', 3) if p[0] != '0' and p[2] in '024') == 30
assert fk(5) == 120 and len(list(perm(range(6), 2))) == 30 and sum(1 for p in perm('ABCDE') if 'A' in (p[0], p[-1])) == 48
assert len(set(perm('ANNE'))) == 12 and fk(5) == 120
assert sum(1 for p in perm('ABCDE') if p[0] == 'A' and 'B' in (p[1], p[4])) == 12
assert C(7, 2) == 21 and C(8, 3) == 56 and C(5, 2) * 4 == 40 and C(7, 3) == 35
assert C(3, 2) * 4 + C(4, 2) * 3 == 30 and C(3, 2) * C(4, 2) == 18
assert C(5, 2) == 10 and C(3, 1) * C(4, 2) == 18
assert sum(1 for p in product(range(1, 9), repeat=3) if sum(p) == 8) == 21
assert C(5, 2) * 4 == 40 and C(6, 3) == 20 and 2 ** 7 == 128 and C(5, 1) + C(5, 2) == 15 and C(7, 2) + C(7, 3) == 56
assert Fr(C(5, 2), C(8, 2)) == Fr(5, 14) and Fr(sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == 7), 36) == Fr(1, 6)
assert yakin(.4 * .5 + .6 * .2, .32) and yakin(.2 / .32, 5 / 8)

EK = [
 ('“Ve” durumunda ilk işin her seçeneğine ikinci işin bütün seçenekleri gelir; bu yüzden sayılar çarpılır.',
  'Sıfır başta olamaz; kısıtlı basamaktan başla.',
  [('4 gömlek ve 3 pantolonla kaç farklı şekilde giyinilir?', '12'),
   ('A’dan C’ye gidip, gidişte kullanmadığın yollardan kaç farklı biçimde dönersin?', '12'),
   ('0, 1, 2, 3, 4 ile rakamları farklı üç basamaklı kaç çift sayı yazılır?', '30')]),
 ('İlk yere n seçenek kalır, sonrakine bir eksiği; hepsini çarpınca faktöriyel çıkar.',
  'Bloktaki iki kişi kendi arasında da yer değiştirir.',
  [('5 kişi bir sıraya kaç farklı biçimde dizilir?', '120'),
   ('6 kişiden bir birinci ve bir ikinci kaç farklı biçimde seçilir?', '30'),
   ('5 kişilik sırada Ali başta ya da sonda olacak biçimde kaç dizilim vardır?', '48')]),
 ('Özdeş harfler yer değiştirince yeni dizi oluşmaz; yuvarlak masada dönme de yeni oturuş oluşturmaz.',
  'Yuvarlak masada başlangıç yeri yoktur.',
  [('ANNE kelimesinin harfleriyle 4 harfli kaç dizi yazılır?', '12'),
   ('6 kişi yuvarlak masaya kaç farklı biçimde oturur?', '120'),
   ('5 kişi yuvarlak masada, A ile B yan yana olacak biçimde kaç farklı oturur?', '12')]),
 ('Sıralı saymada aynı grup r! kez sayılır; r!’e bölünce her grup bir kez kalır.',
  'Görevler farklıysa sıra önemlidir.',
  [('7 kişiden 2 kişilik kaç takım seçilir?', '21'),
   ('8 farklı kitaptan 3’ü kaç farklı biçimde seçilir?', '56'),
   ('5 kız ve 4 erkekten 2 kız, 1 erkek kaç farklı biçimde seçilir?', '40')]),
 ('Şekli belirleyen noktaları ya da çizgileri seçmek yeter; hangi sırayla seçtiğin şekli değiştirmez.',
  'Doğrusal üç nokta üçgen oluşturmaz.',
  [('Köşeleri bu noktalar olan kaç üçgen çizilir?', '35'),
   ('Köşeleri bu noktalar olan kaç üçgen çizilir?', '30'),
   ('Şekilde kaç dikdörtgen vardır?', '18')]),
 ('Her en kısa yol sağ ve yukarı adımların bir dizilişidir; yukarı adımların yerini seçmek yeter.',
  '“Ve sonra” ile bağlanan yollar çarpılır.',
  [('A’dan B’ye kaç farklı en kısa yol vardır?', '10'),
   ('C’den geçen kaç en kısa yol vardır?', '18'),
   ('8 özdeş bilye 3 çocuğa, her birine en az 1 tane düşecek biçimde kaç farklı dağıtılır?', '21')]),
 ('n parantezin her birinden x ya da y seçilir; y’nin kaç parantezden geldiği C(n, r) yolla belirlenir.',
  'Katsayılar toplamında değişkenlere 1 yazılır.',
  [('(x + y)⁷ açılımında kaç terim vardır?', '8'),
   ('(x + 2)⁵ açılımında x³’ün katsayısı kaçtır?', '40'),
   (f"(x + {kesir(1, 'x')})⁶ açılımında sabit terim kaçtır?", '20')]),
 ('Bir eleman ya seçilir ya seçilmez; bu iki durum üstteki iki sayıya karşılık gelir.',
  'Satır numarası 0’dan başlar, n. satırda n + 1 sayı vardır.',
  [('Pascal üçgeninin n = 7 satırındaki sayıların toplamı kaçtır?', '128'),
   ('Şekildeki a + b kaçtır?', '15'),
   ('C(7, 2) + C(7, 3) toplamı kaçtır?', '56')]),
 ('Sonuçlar eş olasılıklıysa olasılık, istenen sonuçların bütün sonuçlar içindeki payıdır.',
  'YT ve TY iki ayrı sonuçtur.',
  [('Ok durduğunda asal sayı gösterme olasılığı kaçtır?', kesir(1, 2)),
   ('3 kırmızı, 5 mavi toptan aynı anda 2 top çekiliyor. İkisinin de mavi olma olasılığı kaçtır?', kesir(5, 14)),
   ('İki zar atılıyor. Toplamın 7 olma olasılığı kaçtır?', kesir(1, 6))]),
 ('Bilgi gelince örnek uzay daralır: yalnız verilen olayın içindeki sonuçlar sayılır.',
  'Kesişim, koşul olayının olasılığına bölünür.',
  [('Ağaca göre P(B) kaçtır?', '0,32'),
   ('Bir zarın çift geldiği biliniyor. 2 olma olasılığı kaçtır?', kesir(1, 3)),
   ('Aynı ağaçta B’nin gerçekleştiği biliniyorsa A’nın olasılığı kaçtır?', kesir(5, 8))]),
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

import math as _m
sk_koy(1, 2, 'A’dan C’ye gidip, gidişte kullanmadığın yollardan kaç farklı biçimde dönersin?', sk_svg(170, 66,
       sk_p('M14 33Q48 -6 82 33', MAVI), sk_l(14, 33, 82, 33, MAVI, 2), sk_p('M14 33Q48 72 82 33', MAVI),
       sk_p('M82 33Q116 4 150 33', TURUNCU), sk_p('M82 33Q116 62 150 33', TURUNCU),
       sk_nokta(14, 33, LACIVERT), sk_nokta(82, 33, LACIVERT), sk_nokta(150, 33, LACIVERT),
       sk_t(6, 37, 'A'), sk_t(82, 22, 'B'), sk_t(161, 37, 'C')))
ic = [f'<circle cx="50" cy="50" r="40" fill="none" stroke="{GRI}" stroke-width="1.3"/>']
ic += [sk_nokta(*sk_uc(50, 50, 40, 90 + 360 * i_ / 7), KIRMIZI) for i_ in range(7)]
sk_koy(5, 1, 'Çember üzerindeki şekildeki noktalardan köşe seçerek kaç üçgen çizilir?', sk_svg(100, 100, *ic))
ic = [sk_l(6, 18, 140, 18, '#222', 1.3), sk_l(6, 70, 140, 70, '#222', 1.3)]
ic += [sk_nokta(x_, 18, KIRMIZI) for x_ in (30, 70, 110)] + [sk_nokta(x_, 70, KIRMIZI) for x_ in (20, 52, 88, 122)]
sk_koy(5, 2, 'Paralel iki doğru üzerindeki noktalardan köşe seçerek kaç üçgen çizilir?', sk_svg(146, 84, *ic))
ic = [sk_l(6, y_, 134, y_, LACIVERT, 1.6) for y_ in (14, 42, 70)] + [sk_l(x_, 6, x_, 78, LACIVERT, 1.6) for x_ in (20, 54, 88, 122)]
sk_koy(5, 3, 'Şekildeki çizgilerle kaç dikdörtgen oluşur?', sk_svg(140, 84, *ic))


def izgara_(m, n, c=None):
    w_, h_ = 30 * m + 36, 26 * n + 20
    ic = [sk_l(18 + 30 * i_, 10, 18 + 30 * i_, 10 + 26 * n, GRI, 1.2) for i_ in range(m + 1)]
    ic += [sk_l(18, 10 + 26 * j_, 18 + 30 * m, 10 + 26 * j_, GRI, 1.2) for j_ in range(n + 1)]
    ic += [sk_nokta(18, 10 + 26 * n, KIRMIZI), sk_nokta(18 + 30 * m, 10, YESIL),
           sk_t(8, 14 + 26 * n, 'A'), sk_t(28 + 30 * m, 14, 'B')]
    if c:
        ic += [sk_nokta(18 + 30 * c[0], 10 + 26 * (n - c[1]), TURUNCU), sk_t(27 + 30 * c[0], 6 + 26 * (n - c[1]), 'C', TURUNCU)]
    return sk_svg(w_, h_, *ic)


sk_koy(6, 1, 'Yalnız sağa ve yukarı giderek A’dan B’ye kaç farklı yol vardır?', izgara_(3, 2))
sk_koy(6, 2, 'Yalnız sağa ve yukarı giderek A’dan B’ye, C’den geçen kaç yol vardır?', izgara_(4, 3, (2, 1)))
ic = []
for n_, row in enumerate((('1',), ('1', '1'), ('1', '2', '1'), ('1', '3', '3', '1'), ('1', '4', '6', '4', '1'), ('1', 'a', 'b', '10', '5', '1'))):
    ic += [sk_t(90 - n_ * 13 + r_ * 26, 13 + 15 * n_, v_, TURUNCU if v_ in 'ab' else LACIVERT) for r_, v_ in enumerate(row)]
sk_koy(8, 2, 'Şekildeki Pascal üçgeninde a + b kaçtır?', sk_svg(180, 94, *ic))
ic = []
for i_ in range(8):
    p_, q_ = sk_uc(52, 52, 46, 45 * i_), sk_uc(52, 52, 46, 45 * i_ + 45)
    ic.append(sk_p(f'M52 52L{p_[0]:.1f} {p_[1]:.1f}A46 46 0 0 0 {q_[0]:.1f} {q_[1]:.1f}Z', MAVI, 1.3, '#eef1ff' if i_ % 2 else '#fff'))
    x_, y_ = sk_uc(52, 52, 32, 45 * i_ + 22.5)
    ic.append(sk_t(x_, y_ + 4, i_ + 1))
ic += [sk_l(52, 52, *sk_uc(52, 52, 22, 112), TURUNCU, 3), sk_nokta(52, 52, '#222')]
sk_koy(9, 1, 'Eş dilimli çarkta ok durduğunda asal sayı gösterme olasılığı kaçtır?', sk_svg(104, 104, *ic))
sk_koy(10, 1, 'Şekildeki olasılık ağacına göre P(B) kaçtır?', sk_svg(176, 96,
       sk_l(8, 48, 66, 24, MAVI), sk_l(8, 48, 66, 72, MAVI), sk_l(86, 22, 152, 10, MAVI), sk_l(86, 24, 152, 36, MAVI),
       sk_l(86, 72, 152, 60, MAVI), sk_l(86, 74, 152, 86, MAVI),
       sk_t(76, 27, 'A'), sk_t(76, 77, 'A′'), sk_t(162, 14, 'B'), sk_t(162, 40, 'B′'), sk_t(162, 64, 'B'), sk_t(162, 90, 'B′'),
       sk_t(30, 28, '0,4', TURUNCU, 11), sk_t(30, 76, '0,6', TURUNCU, 11), sk_t(114, 11, '0,5', TURUNCU, 11), sk_t(114, 60, '0,2', TURUNCU, 11)))
assert len(EK) == 10

KONU = 'Sayma ve Olasılık'
yaz_ozet(D, PID, KONU,
    ['Çarpma ilkesi', 'Permütasyon', 'Tekrarlı ve dairesel permütasyon', 'Kombinasyon ve geometri', 'En kısa yol',
     'Binom açılımı', 'Pascal üçgeni', 'Olasılık', 'Koşullu olasılık'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8, B9, B10], EK)], sinav='AYT')

# uzun konu adı başlık kutusuna sığsın: eski özetin başlık biçimi korunur
_yol = os.path.join(D, 'konu-ozeti.html')
_h = open(_yol, encoding='utf-8').read()
_eski = f'<br>{KONU} – Konu Özeti</h1>'
assert _eski in _h
open(_yol, 'w', encoding='utf-8').write(_h.replace(_eski, '<br>' + 'Sayma ve Olasılık – Konu Özeti' + '</h1>'))
