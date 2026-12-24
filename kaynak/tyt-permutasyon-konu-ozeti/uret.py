"""TYT Permütasyon konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from itertools import permutations as perm, product
from math import factorial as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-permutasyon-konu-ozeti'
ACIK, KOYU_T = '#eef1ff', '#a65003'


# ---------- SVG yardımcıları ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def T(x, y, m, renk=LACIVERT, boy=14, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def R(x, y, w, h, dolgu=ACIK, renk=MAVI, rx=7, k=1.8, ek=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}" {ek}/>'


def L(a, b, c, d, renk=MAVI, k=1.8, ek=''):
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}" {ek}/>'


def C(x, y, r, dolgu='#fff', renk=MAVI, k=1.8):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>'


def harf(x, y, m, renk=MAVI, dolgu='#fff', r=17):
    return C(x, y, r, dolgu, renk, 2.2) + T(x, y + 5.5, m, LACIVERT, 15)


KES = 'stroke-dasharray="5 4"'

# ================= 1. Toplama ve çarpma =================
g = [C(36, 72, 6, LACIVERT, LACIVERT)]
yaprak = 0
for ad, y in (('G₁', 32), ('G₂', 92)):
    g += [L(36, 72, 150, y), R(150, y - 13, 44, 26), T(172, y + 5, ad)]
    for j, p in enumerate(('P₁', 'P₂', 'P₃')):
        yy = y + (j - 1) * 20
        g += [L(194, y, 290, yy, MAVI, 1.4), R(290, yy - 9, 40, 18, ACIK, MAVI, 5), T(310, yy + 4.5, p, boy=12)]
        yaprak += 1
for ad, y in (('E₁', 136), ('E₂', 159)):
    g += [L(36, 72, 150, y, TURUNCU), R(150, y - 10, 44, 20, '#fff6ec', TURUNCU, 5), T(172, y + 5, ad, KOYU_T, 13)]
    yaprak += 1
assert yaprak == 2 * 3 + 2
g += [T(352, 36, 'gömlek VE pantolon', MAVI, 14, 'start'), T(352, 58, '2 · 3 = 6', LACIVERT, 16, 'start'),
      T(352, 106, 'YA DA elbise', KOYU_T, 14, 'start'), T(352, 128, '+ 2', LACIVERT, 16, 'start'),
      T(352, 162, 'toplam 8 kıyafet', LACIVERT, 15, 'start')]
S1 = svg(540, 170, *g)
kit = ['r'] * 4 + ['o'] * 3 + ['s'] * 2
c1 = sum(1 for i in range(9) for j in range(i + 1, 9) if kit[i] != kit[j]); assert c1 == 26
kiy = [(a, b) for a in range(5) for b in range(3)] + ['t1', 't2', 't3', 't4']; assert len(kiy) == 19
B1 = kutu(1, 'Toplama ve Çarpma Kuralı', 'Ayrı seçenekleri (ya da) topla, art arda yapılan adımları (ve) çarp.',
    S1,
    ornek(1, '5 çanta ve 3 şapkadan birer tane ya da yalnızca 4 atkıdan biri alınacak. Kaç seçim var?',
          ['Çanta ve şapka: 5 · 3 = 15', 'Atkı ayrı durum: 15 + 4'], f'{len(kiy)}'),
    ornek(2, '4 roman, 3 öykü, 2 şiir kitabı (hepsi farklı) arasından türleri farklı 2 kitap kaç türlü seçilir?',
          ['roman-öykü, roman-şiir, öykü-şiir', '4·3 + 4·2 + 3·2'], f'{c1}'),
    hata('3 tost ya da 2 poğaçadan biri', '3 · 2 = 6', '3 + 2 = 5'))

# ================= 2. Tekrarlı seçim ve boyama =================
g = [T(100, 17, '5 renk, komşular farklı')]
for x, y, w, ad, n in ((30, 24, 70, 'A', '5'), (100, 24, 70, 'B', '4'), (30, 66, 140, 'C', '3')):
    g += [R(x, y, w, 42, ACIK, MAVI, 0), T(x + w / 2 - 12, y + 27, ad), T(x + w / 2 + 12, y + 28, n, TURUNCU, 20)]
g += [T(100, 134, '5 · 4 · 3 = 60', MAVI, 16), L(230, 8, 230, 136, '#c9d1f5', 1.5),
      T(400, 17, 'tekrar serbest: 5 harften 3’lü dizi')]
for i in range(3):
    x = 310 + i * 68
    g += [R(x, 34, 46, 46), T(x + 23, 64, '5', TURUNCU, 20)]
    if i < 2:
        g.append(T(x + 57, 63, '·', LACIVERT, 22))
g += [T(400, 107, '5 · 5 · 5 = 125', MAVI, 16), T(400, 134, 'r seçim, her birinde n seçenek: nʳ', KOYU_T, 13)]
S2 = svg(570, 142, *g)
assert sum(1 for a, b, c in product(range(5), repeat=3) if len({a, b, c}) == 3) == 60
assert len(list(product(range(5), repeat=3))) == 125
durak = sum(1 for d in product(range(3), repeat=4) if d.count(0) == 1); assert durak == 32
lamba = sum(1 for d in product((0, 1), repeat=5) if any(d)); assert lamba == 31
B2 = kutu(2, 'Tekrarlı Seçim ve Boyama', 'Her adımın seçeneğini ayrı say: tekrar serbestse sayı azalmaz, yasaksa azalır.',
    S2,
    ornek(1, '4 yolcu 3 durakta inecek. İlk durakta tam 1 yolcu inecekse kaç farklı iniş olur?',
          ['İlk durakta inen: 4 seçenek', 'Diğer 3 yolcu 2 durakta: 4 · 2<sup>3</sup>'], f'{durak}'),
    ornek(2, '5 farklı lambanın en az biri açık olacak biçimde kaç farklı durum vardır?',
          ['Her lamba açık/kapalı: 2<sup>5</sup> = 32', 'Hepsi kapalı çıkar: 32 − 1'], f'{lamba}'),
    hata('2 kişinin her biri 3 kapıdan birini seçiyor', '2³ = 8', '3² = 9'))

# ================= 3. Faktöriyel =================
g = []
for r, n in enumerate((5, 4, 3)):
    y = 14 + r * 46
    g.append(T(60, y + 24, f'{n}!', LACIVERT, 18, 'end'))
    g.append(T(80, y + 24, '=', LACIVERT, 18))
    for i, v in enumerate(range(5, 0, -1)):
        if v <= n:
            g += [R(98 + i * 58, y, 48, 36, '#fff6ec' if v == n else ACIK, TURUNCU if v == n else MAVI), T(122 + i * 58, y + 24, v, LACIVERT, 17)]
    g.append(T(400, y + 24, f'= {F(n)}', MAVI, 17, 'start'))
g += [T(238, 164, '5! = 5 · 4!   ve   4! = 4 · 3!', KOYU_T, 15)]
S3 = svg(480, 176, *g)
c3 = (F(8) - F(7)) // F(6); assert c3 == 49
c4 = sum(F(k) for k in range(1, 21)) % 10; assert c4 == 3
B3 = kutu(3, 'Faktöriyel', 'n doğal sayı; n!, 1’den n’ye kadar sayıların çarpımıdır ve 0! = 1 kabul edilir.',
    formul('n! = n · (n − 1)!  (n ≥ 1)', '0! = 1! = 1') + S3,
    ornek(1, f"{kesir('8! − 7!', '6!')} işleminin sonucu kaçtır?",
          ['8! = 8 · 7 · 6!,  7! = 7 · 6!', '8 · 7 − 7'], f'{c3}'),
    ornek(2, '1! + 2! + 3! + … + 20! toplamının birler basamağı kaçtır?',
          ['5! ve sonrası 0 ile biter.', '1 + 2 + 6 + 24 = 33'], f'{c4}'),
    hata('2! · 3! işlemi', '6! = 720', '2 · 6 = 12'))

# ================= 4. Permütasyon =================
g = [T(20, 33, '5 kart:', LACIVERT, 14, 'start')]
for i, h_ in enumerate('ABCDE'):
    g.append(harf(120 + i * 52, 28, h_))
for i, n in enumerate((5, 4)):
    x = 173 + i * 90
    g += [R(x, 82, 64, 54), T(x + 32, 117, n, TURUNCU, 24), T(x + 32, 157, f'{i+1}. yer', LACIVERT, 13)]
g += [T(250, 116, '·', LACIVERT, 24), T(355, 115, '= 20', MAVI, 20, 'start'),
      T(242, 69, 'sırayla 2 yere diz', GRI, 13)]
S4 = svg(480, 168, *g)
assert len(list(perm('ABCDE', 2))) == 20
kisi = 'N123456'
c5 = sum(1 for p in perm(kisi, 3) if p[0] != 'N'); assert c5 == 180
c6 = sum(1 for p in perm(range(1, 7), 3) if 1 not in p); assert c6 == 60
B4 = kutu(4, 'Permütasyon: Sıralama', 'n farklı nesneden r tanesini sırayla dizmek permütasyondur (0 ≤ r ≤ n).',
    formul(f"<span>P(n, r) = {kesir('n!', '(n − r)!')}</span>", 'P(n, n) = n!') + S4,
    ornek(1, '7 kişiden başkan, yazman ve sayman seçilecek. Nil başkan olmayacaksa kaç seçim var?',
          ['Başkan 6 seçenek', 'Sonra 6 · 5: 6 · 6 · 5'], f'{c5}'),
    ornek(2, 'Yan yana 6 sandalyeye 3 kişi oturacak. En soldaki sandalye boş kalacaksa kaç oturuş var?',
          ['Kalan 5 sandalyeden sırayla: P(5, 3)', '5 · 4 · 3'], f'{c6}'),
    hata('P(9, 2)', '9 · 2 = 18', '9 · 8 = 72'))

# ================= 5. Rakamlar =================
g = [T(240, 20, '0, 1, 2, …, 9 ile rakamları farklı üç basamaklı sayı')]
for i, (n, ad, ac) in enumerate((('9', 'yüzler', '0 gelemez'), ('9', 'onlar', '0 serbest'), ('8', 'birler', '2 rakam gitti'))):
    x = 80 + i * 130
    g += [R(x, 38, 70, 66, '#fff6ec' if i == 0 else ACIK, TURUNCU if i == 0 else MAVI), T(x + 35, 81, n, LACIVERT, 28),
          T(x + 35, 127, ad), T(x + 35, 147, ac, KIRMIZI if i == 0 else GRI, 12)]
g += [T(180, 79, '·', LACIVERT, 26), T(310, 79, '·', LACIVERT, 26), T(420, 79, '= 648', MAVI, 18, 'start')]
S5 = svg(500, 156, *g)
assert sum(1 for x in range(100, 1000) if len(set(str(x))) == 3) == 648
c7 = sum(1 for x in range(100, 1000) if set(str(x)) <= set('012345') and str(x) == str(x)[::-1]); assert c7 == 30
c8 = sum(1 for p in perm((1, 2, 3, 4, 5), 3) if p[0] % 2 != p[1] % 2 and p[1] % 2 != p[2] % 2); assert c8 == 18
B5 = kutu(5, 'Rakamlarla Sayı Yazma', 'Her basamağa bir kutu çiz ve önce koşulu olan basamağı doldur.',
    formul('en soldaki basamak ≠ 0', 'çift sayı → birler çift') + S5,
    ornek(1, '0, 1, 2, 3, 4, 5 ile tersten okunuşu da aynı olan kaç üç basamaklı sayı yazılır?',
          ['Yüzler 0 olamaz: 5; onlar: 6', 'Birler = yüzler: 5 · 6 · 1'], f'{c7}'),
    ornek(2, '1, 2, 3, 4, 5 ile rakamları farklı, tek ve çift rakamları sırayla değişen kaç üç basamaklı sayı yazılır?',
          ['Tek-çift-tek: 3 · 2 · 2 = 12', 'Çift-tek-çift: 2 · 3 · 1 = 6'], f'{c8}'),
    hata('0, 1, 2 ile rakamları farklı iki basamaklı sayılar', '3 · 2 = 6', '2 · 2 = 4'))

# ================= 6. Yan yana =================
g = [R(36, 22, 112, 52, '#fff6ec', TURUNCU, 26, 2, KES)]
for x, h_ in ((66, 'A'), (118, 'B')):
    g.append(harf(x, 48, h_, TURUNCU))
for x, h_ in ((194, 'C'), (250, 'D'), (306, 'E')):
    g.append(harf(x, 48, h_))
g += [T(92, 98, 'tek öğe say', KOYU_T), T(250, 98, '+ 3 kişi', MAVI), T(362, 45, '4 öğe: 4!', LACIVERT, 16, 'start'),
      T(362, 68, 'blok içi: 2!', KOYU_T, 16, 'start'), harf(150, 138, 'A', TURUNCU), harf(188, 138, 'B', TURUNCU),
      T(232, 143, 'ya da', GRI, 13), harf(278, 138, 'B', TURUNCU), harf(316, 138, 'A', TURUNCU)]
S6 = svg(500, 164, *g)
assert sum(1 for p in perm('ABCDE') if abs(p.index('A') - p.index('B')) == 1) == F(4) * 2 == 48
c9 = sum(1 for p in perm('ABCDE') if (lambda i: 0 < i < 4 and {p[i-1], p[i+1]} == {'B', 'C'})(p.index('A'))); assert c9 == 12
c10 = 0
for p in perm(range(6)):          # 0,1: Ali ile Can; 0 ve 1 yan yana, blok başta
    if {p[0], p[1]} == {0, 1}: c10 += 1
assert c10 == 48
B6 = kutu(6, 'Yan Yana Olanlar', 'Yan yana duracakları tek öğe say, sonra bloğun kendi içini de sırala.',
    formul('k kişi yan yana (n kişi): (n − k + 1)! · k!  (1 ≤ k ≤ n)') + S6,
    ornek(1, 'A, B, C, D, E sıralanacak. B, A, C yan yana olacak ve A ortada kalacaksa kaç sıra var?',
          ['Blok + D + E: 3! = 6', 'Blok içi BAC, CAB: 6 · 2'], f'{c9}'),
    ornek(2, '6 kişilik sırada Ali ile Can yan yana ve sıranın en başında olacaksa kaç sıra var?',
          ['İlk iki yer: 2! = 2', 'Kalan 4 kişi: 2 · 4!'], f'{c10}'),
    hata('3 kişi sırada, K ile M yan yana', '2! = 2', '2! · 2! = 4'))

# ================= 7. Yan yana olmasın =================
g = []
for i in range(5):
    g += [R(40 + i * 96, 48, 34, 34, '#fff6ec', TURUNCU, 6, 1.8, KES), T(57 + i * 96, 71, '?', KOYU_T, 16)]
for i, h_ in enumerate(('E₁', 'E₂', 'E₃', 'E₄')):
    g.append(harf(105 + i * 96, 65, h_))
g += [T(250, 25, 'Önce diğerlerini diz, ayrılacakları boşluklara koy'), T(250, 112, '4 kişi → 5 boşluk', KOYU_T, 15),
      T(250, 140, 'Her boşluğa en fazla 1 kişi', GRI, 13)]
S7 = svg(500, 152, *g)
c11 = sum(1 for p in perm(range(7))
          if all(not (a > 3 and b > 3) for a, b in zip(p, p[1:]))); assert c11 == 1440
c12 = sum(1 for p in perm(['K1', 'K2', 'K3', 'E1', 'E2']) if all(a[0] != b[0] for a, b in zip(p, p[1:]))); assert c12 == 12
B7 = kutu(7, 'Yan Yana Olmasın', 'Ayrı duracak kişileri, diğerlerinin arasındaki ve uçlardaki boşluklara yerleştir.',
    formul('iki kişi için: tüm sıralar − yan yana olanlar') + S7,
    ornek(1, '4 erkek ve 3 kız, hiçbir iki kız yan yana gelmeyecek biçimde kaç türlü sıralanır?',
          ['Erkekler 4! = 24, kızlar 5 · 4 · 3 = 60', '24 · 60'], f'{c11}'),
    ornek(2, '3 kız ve 2 erkek, bir kız bir erkek düzeninde kaç türlü sıralanır?',
          ['Düzen K E K E K olmalı.', '3! · 2!'], f'{c12}'),
    hata('3 kişiden A ile B yan yana olmasın', '3! − 2! = 4', '3! − 2! · 2! = 2'))

# ================= 8. Belirli yer ve sıra =================
g = [T(140, 20, 'Belirli yer: önce onu koy')]
for i in range(5):
    u = i in (0, 4)
    g += [R(20 + i * 50, 38, 40, 44, '#fff5f5' if u else ACIK, KIRMIZI if u else MAVI), T(40 + i * 50, 66, '✗' if u else 'A?', KIRMIZI if u else LACIVERT, 15)]
g += [T(140, 108, 'A uçta değil: 3 yer', MAVI), T(140, 132, 'kalan 4 kişi: 4!', LACIVERT), L(285, 10, 285, 145, '#c9d1f5', 1.5),
      T(400, 20, 'Belirli sıra: yarısı')]
for y, a, b, ok in ((55, 'A', 'B', True), (105, 'B', 'A', False)):
    g += [harf(340, y, a, TURUNCU), harf(382, y, 'C'), harf(424, y, b, TURUNCU),
          T(468, y + 7, '✓' if ok else '✗', YESIL if ok else KIRMIZI, 22)]
g.append(T(400, 142, 'A, B’nin solunda', GRI, 13))
S8 = svg(500, 152, *g)
c13 = sum(1 for p in perm(range(6)) if p[0] != 0 and p[-1] != 0); assert c13 == 480
c14 = sum(1 for p in perm(range(6)) if p.index(0) < p.index(1)); assert c14 == 360
B8 = kutu(8, 'Belirli Yer ve Sıra', 'Yeri kısıtlı olanı önce yerleştir; iki kişinin sırası belliyse tüm sıraların yarısını al.',
    formul(f"<span>A, B’nin solunda: {kesir('n!', '2')}  (n ≥ 2)</span>") + S8,
    ornek(1, '6 kişilik sırada Ada başta ya da sonda olmayacaksa kaç sıra var?',
          ['Ada için 4 yer, diğerleri 5!', '4 · 120'], f'{c13}'),
    ornek(2, '6 koşucu yan yana dizilecek. Efe, Mira’nın solunda (bitişik olması gerekmez) kaç dizilişte bulunur?',
          ['Her dizilişin Efe–Mira takaslı eşi var.', '6! / 2'], f'{c14}'),
    hata('4 kişide A, B’nin solunda', '3! = 6', '4! / 2 = 12'))

# ================= 9. Tekrarlı permütasyon =================
g = [T(95, 18, '2 kırmızı, 1 mavi')]
for r, dz in enumerate(('KKM', 'KMK', 'MKK')):
    for i, ch in enumerate(dz):
        g.append(C(55 + i * 40, 42 + r * 35, 16, '#ffd9d9' if ch == 'K' else '#cfd9ff', KIRMIZI if ch == 'K' else MAVI, 2.2))
        g.append(T(55 + i * 40, 47 + r * 35, ch))
g.append(T(95, 150, '3! / 2! = 3', MAVI, 16))
assert len(set(perm('KKM'))) == 3
ax, ay, a_ = 250, 124, 45
for i in range(5):
    g.append(L(ax + i * a_, ay, ax + i * a_, ay - 2 * a_, GRI, 1.4))
for j in range(3):
    g.append(L(ax, ay - j * a_, ax + 4 * a_, ay - j * a_, GRI, 1.4))
g += [C(ax, ay, 6, KIRMIZI, KIRMIZI), C(ax + 4 * a_, ay - 2 * a_, 6, YESIL, YESIL),
      T(ax - 16, ay + 6, 'A'), T(ax + 4 * a_ + 16, ay - 2 * a_ - 4, 'B'), T(ax + 2 * a_, 154, 'en kısa yol: 4 sağ, 2 yukarı → 6! / (4! · 2!)', GRI, 13)]
pts = [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (4, 2)]
for (i, j), (k, m) in zip(pts, pts[1:]):
    g.insert(-6, L(ax + i * a_, ay - j * a_, ax + k * a_, ay - m * a_, TURUNCU, 4))
S9 = svg(490, 160, *g)
c15 = len({p for p in perm('0112') if p[0] != '0'}); assert c15 == 9
bayrak = {p for p in perm('SSSYY')}
c16 = sum(1 for p in bayrak if 'YY' not in ''.join(p)); assert len(bayrak) == 10 and c16 == 6
assert len(set(perm('SSSSYY'))) == 15
B9 = kutu(9, 'Tekrarlı Permütasyon', 'n nesnede aynı olanların kendi aralarındaki yer değişimi yeni diziliş vermez.',
    formul(f"<span>{kesir('n!', 'n₁! · n₂! · …')}</span>", '<span>(n₁, n₂: aynı nesne sayıları)</span>') + S9,
    ornek(1, '0, 1, 1, 2 rakamlarının tümüyle kaç farklı dört basamaklı sayı yazılır?',
          [f"Tüm dizilişler {kesir('4!', '2!')} = 12", f"0 başta: {kesir('3!', '2!')} = 3 → 12 − 3"], f'{c15}'),
    ornek(2, '3 özdeş sarı ve 2 özdeş yeşil bayrak yan yana dizilecek. Yeşiller yan yana gelmeyecekse kaç diziliş olur?',
          [f"Tümü {kesir('5!', '3! · 2!')} = 10", f"Yeşiller yan yana {kesir('4!', '3!')} = 4 → 10 − 4"], f'{c16}'),
    hata('1, 1, 1, 2 ile dört basamaklı sayılar', '4! = 24', '4! / 3! = 4'))

# ================= 10. Dairesel =================
import math
g = []
for k, dz in enumerate(('ABCD', 'DABC', 'CDAB')):
    cx = 75 + k * 165
    g.append(C(cx, 74, 28, '#f3e6cf', '#c9a96b', 2))
    for i, h_ in enumerate(dz):
        t = math.radians(-90 + 90 * i)
        g.append(harf(round(cx + 50 * math.cos(t), 1), round(74 + 50 * math.sin(t), 1), h_, TURUNCU if h_ == 'A' else MAVI, r=15))
    if k < 2:
        g.append(T(cx + 82, 81, '=', LACIVERT, 24))
g.append(T(240, 156, 'Döndürünce aynı oturuş: bir kişiyi sabitle', GRI, 13))
S10 = svg(480, 162, *g)


def daire(n):
    """n kişinin yuvarlak masa oturuşları (0 numaralı kişi sabit)."""
    return [(0,) + p for p in perm(range(1, n))]


c17 = sum(1 for p in daire(6) if (p.index(1) - p.index(0)) % 6 == 3); assert c17 == 24
c18 = sum(1 for p in daire(6) if all((p[i] < 3) != (p[(i + 1) % 6] < 3) for i in range(6))); assert c18 == 12
B10 = kutu(10, 'Dairesel Permütasyon', 'Döndürünce aynı olan dizilişler bir sayılır; ters çevrilebiliyorsa yarısı alınır.',
    formul('masa: (n − 1)!', f"<span>bileklik: {kesir('(n − 1)!', '2')} (n ≥ 3, farklı boncuk)</span>") + S10,
    ornek(1, '6 kişilik eşit aralıklı yuvarlak masada Ali ile Veli karşılıklı oturacaksa kaç oturuş var?',
          ['Ali’yi sabitle: Veli’nin yeri 1 tane.', 'Kalan 4 kişi: 4!'], f'{c17}'),
    ornek(2, '3 kadın ve 3 erkek yuvarlak masaya bir kadın bir erkek düzeninde kaç türlü oturur?',
          ['Kadınlar: (3 − 1)! = 2', 'Erkekler aralara 3!: 2 · 6'], f'{c18}'),
    hata('4 farklı boncuklu bileklik', '3! = 6', '3! / 2 = 3'))

yaz(D, PID, 'Permütasyon', 'Permütasyon – Konu Özeti',
    ['Toplama ve çarpma', 'Faktöriyel', 'Permütasyon', 'Sayı yazma', 'Yan yana ve ayrı', 'Tekrarlı permütasyon', 'Dairesel permütasyon'],
    '', 'PERMÜTASYON', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
