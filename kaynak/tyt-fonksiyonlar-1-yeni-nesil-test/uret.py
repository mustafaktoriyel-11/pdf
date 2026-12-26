"""TYT Fonksiyonlar 1 testi (30 soru)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from tyt_yardim import *

T = TYT('tyt-fonksiyonlar-1-yeni-nesil-test', 'Fonksiyonlar 1',
        ['Fonksiyon kavramı', 'Tanım ve görüntü kümesi', 'Fonksiyon değeri', 'Fonksiyon türleri', 'Grafik okuma'], 14)
def bul(f, a=-500, b=1000):
    s = [x for x in range(a, b + 1) if f(x)]
    assert len(s) == 1, s
    return s[0]
def fonk(sol, ok): return all(sum(a == s for a, _ in ok) == 1 for s in sol)

A, B = [1, 2, 3], ['a', 'b', 'c']
sema = {'I': [(1, 'a'), (2, 'a'), (3, 'b')], 'II': [(1, 'a'), (1, 'b'), (2, 'c'), (3, 'c')], 'III': [(1, 'c'), (2, 'b'), (3, 'a')]}
d = {i for i, k in enumerate(sema, 1) if fonk(A, sema[k])}
sek = ''.join(f'<div style="margin-bottom:4px"><b>{k}.</b>{ok_semasi(A, B, v, "")}</div>' for k, v in sema.items() if k != 'III')
T.o((f'A’dan B’ye üç bağıntı: I. ve II. aşağıdaki şemalarla, III. ise {{(1, c), (2, b), (3, a)}} kümesiyle verilmiştir.' + sek,
     'I. şema', 'II. şema', 'III. küme'), d, 'II’de 1’in iki görüntüsü vardır.', sor='Buna göre hangileri A’dan B’ye fonksiyondur?')
f = lambda x: 3*x - 4
T.n('f(x) = 3x − 4 olduğuna göre f(5) + f(1) kaçtır?', f(5) + f(1), f'11 + (−1) = {f(5)+f(1)}.', alt_sinir=None)
T.n('f(x) = x² − 2x + 3 olduğuna göre f(−2) kaçtır?', 4 + 4 + 3, 'f(−2) = 4 + 4 + 3 = 11.')
v = [2*x + 1 for x in (-1, 0, 1, 2)]
T.n('f : A → ℝ, f(x) = 2x + 1 ve A = {−1, 0, 1, 2} olduğuna göre f(A) kümesinin elemanları toplamı kaçtır?', sum(v), f'f(A) = {{−1, 1, 3, 5}} → {sum(v)}.')
T.n('f(x + 2) = 3x + 1 olduğuna göre f(5) kaçtır?', 3*3 + 1, 'x = 3 yazılır: f(5) = 10.')
a = bul(lambda a: 2*a + 3 == 17)
T.n('f(x) = 2x + 3 fonksiyonunda f(a) = 17 olduğuna göre a kaçtır?', a, f'2a + 3 = 17 → a = {a}.')
T.n('Aşağıdaki makineye bir x sayısı girildiğinde f(x) = x² − 1 sayısı çıkmaktadır. Makineden çıkan sayı tekrar makineye atılıyor.',
    (3*3 - 1)**2 - 1, 'f(3) = 8, f(8) = 63.', serit([('3', 1, '#fff'), ('f', 1), ('?', 1, '#ffe6cc'), ('f', 1), ('?', 1, '#ffe6cc')]),
    'Başlangıçta 3 atıldığına göre en son çıkan sayı kaçtır?', aday=[48, 80], adim=8)
a_ = 3
T.n('f(x) = (a − 3)x² + 5x + a fonksiyonu doğrusal olduğuna göre f(2) kaçtır?', 5*2 + a_, 'a = 3 → f(2) = 13.')
T.n('f(x) = (a − 3)x + b + 2 birim fonksiyon olduğuna göre a + b kaçtır?', 4 + (-2), 'a − 3 = 1, b + 2 = 0 → a + b = 2.')
T.n('f(x) = (m − 2)x + m + 5 sabit fonksiyon olduğuna göre f(10) kaçtır?', 7, 'm = 2 → f(x) = 7.')
T.m('f : ℝ → ℝ olmak üzere aşağıdakilerden hangisi birebir bir fonksiyondur?', 'f(x) = 2x − 5',
    ['f(x) = x²', 'f(x) = |x|', 'f(x) = 4', 'f(x) = x² − 1'], 'Diğerlerinde farklı iki x aynı değeri verir.')
from math import factorial, perm
T.n('s(A) = 3 ve s(B) = 4 olduğuna göre A’dan B’ye kaç farklı fonksiyon yazılabilir?', 4**3, '4³ = 64.', adim=8, aday=[12, 24, 81])
T.n('s(A) = 3 ve s(B) = 4 olduğuna göre A’dan B’ye kaç farklı birebir fonksiyon yazılabilir?', perm(4, 3), '4 · 3 · 2 = 24.', adim=4, aday=[12, 64])
T.s('Aşağıdaki şemada verilen f fonksiyonu için hangisi doğrudur?',
    ['Birebir ve örtendir.', 'Birebirdir, örten değildir.', 'Örtendir, birebir değildir.', 'Birebir de örten de değildir.', 'Sabit fonksiyondur.'],
    'Birebirdir, örten değildir.', 'Görüntüler farklı; B’de 7 açıkta.', ok_semasi([1, 2, 3], [4, 5, 6, 7], [(1, 4), (2, 6), (3, 5)]))
T.n('f : A → B fonksiyonu aşağıdaki şemayla verilmiştir.', 5 + 8 + 5, 'f(1) = 5, f(2) = 8, f(3) = 5 → 18.',
    ok_semasi([1, 2, 3], [5, 8, 9], [(1, 5), (2, 8), (3, 5)]), 'Buna göre f(1) + f(2) + f(3) kaçtır?')
dom = [x for x in range(-3, 10) if x == 2]
T.s('f(x) = (x + 1)/(x − 2) kuralıyla verilen fonksiyonun en geniş tanım kümesi hangisidir?',
    ['ℝ', 'ℝ − {−1}', 'ℝ − {2}', 'ℝ − {−2}', 'ℝ − {−1, 2}'], 'ℝ − {2}', 'Payda 0 olamaz: x ≠ 2.')
n = [x for x in range(1, 100) if 10 - x >= 0 and x - 3 >= 0]
T.n('f(x) = √(x − 3) + √(10 − x) fonksiyonunun tanım kümesinde kaç tam sayı vardır?', len(n), f'3 ≤ x ≤ 10 → {len(n)}.')
g = lambda x: x + 4 if x < 2 else x*x
T.n('f(x) parçalı fonksiyonu x < 2 için x + 4, x ≥ 2 için x² olarak tanımlanıyor.', g(-1) + g(3), 'f(−1) = 3, f(3) = 9 → 12.', sor='Buna göre f(−1) + f(3) kaçtır?')
xs, ys = (-3, 0, 2, 5), (1, 4, 0, 3)
p = parcali_f(xs, ys); G = dgraf(list(zip(xs, ys)), -4, 6, -1, 5, 24)
T.n('Aşağıda [−3, 5] aralığında tanımlı f fonksiyonunun grafiği verilmiştir.', p(0) + p(5), 'f(0) = 4, f(5) = 3 → 7.', G, 'Buna göre f(0) + f(5) kaçtır?')
h = parcali_f((-2, 1, 4, 6), (3, 0, 3, 1))
n = [Q(k, 2) for k in range(-4, 13) if h(Q(k, 2)) == 1]
assert len(n) == 3
T.n('Aşağıda [−2, 6] aralığında tanımlı f fonksiyonunun grafiği verilmiştir.', len(n),
    'y = 1 doğrusu grafiği üç noktada keser.', dgraf([(-2, 3), (1, 0), (4, 3), (6, 1)], -3, 7, -1, 4, 24), 'Buna göre f(x) = 1 eşitliğini sağlayan kaç x değeri vardır?')
T.n('Grafiği aşağıda verilen f fonksiyonunun görüntü kümesindeki tam sayılar kaç tanedir?', 6, 'Görüntü [−1, 4] → 6 tam sayı.',
    dgraf([(-3, -1), (-1, 2), (2, 1), (4, 4)], -4, 5, -2, 5, 24))
w = lambda t: 150 + 20*t
T.n('Bir su deposunda başlangıçta 150 litre su vardır ve depoya her dakika 20 litre su dolmaktadır. t dakika sonraki su miktarı f(t) ile gösteriliyor.',
    w(12), 'f(t) = 150 + 20t → f(12) = 390.', sor='Buna göre f(12) kaçtır?', adim=20)
T.n('Bir taksimetrede açılış ücreti 25 TL, her kilometre 12 TL’dir. 145 TL ödeyen yolcunun gittiği yol x km’dir.',
    bul(lambda x: 25 + 12*x == 145), '12x = 120 → x = 10.', sor='Buna göre x kaçtır?')
a, b = next((a, b) for a in range(-20, 21) for b in range(-20, 21) if a + b == 5 and 3*a + b == 11)
T.n('f doğrusal fonksiyonunda f(1) = 5 ve f(3) = 11 olduğuna göre f(6) kaçtır?', 6*a + b, f'f(x) = {a}x + {b} → f(6) = {6*a+b}.')
T.n('f(x) + f(x − 1) = 4x ve f(1) = 3 olduğuna göre f(3) kaçtır?', 4*3 - (4*2 - 3), 'f(2) = 8 − 3 = 5, f(3) = 12 − 5 = 7.')
T.n('f(x) = 2ˣ olduğuna göre f(x + 3) / f(x) kaçtır?', 8, '2³ = 8.', adim=2)
T.n('f tek fonksiyon ve f(3) = 7 olduğuna göre f(−3) + f(0) kaçtır?', -7, 'f(−3) = −7, f(0) = 0.', alt_sinir=None)
T.n('f(x) = x³ + (a − 2)x² + 4x tek fonksiyon olduğuna göre a kaçtır?', 2, 'Çift dereceli terim olmamalı: a = 2.')
T.n('Tabloda f fonksiyonunun bazı değerleri verilmiştir.', 4, 'f(2) = 5, f(5) = 4 → f(f(2)) = 4.',
    tablo(['x', 1, 2, 3, 4, 5], ['f(x)', 3, 5, 1, 2, 4]), 'Buna göre f(f(2)) kaçtır?')
T.n('f(x) = 4x − 1 olduğuna göre f(x + 1) − f(x) kaçtır?', 4, '4(x + 1) − 1 − (4x − 1) = 4.')
T.yaz(D)
