"""TYT Fonksiyonlar 2 testi (30 soru)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from tyt_yardim import *

T = TYT('tyt-fonksiyonlar-2-yeni-nesil-test', 'Fonksiyonlar 2',
        ['Bileşke fonksiyon', 'Ters fonksiyon', 'Grafikte bileşke ve ters', 'Dört işlem', 'Fonksiyon uygulamaları'], 15)
def bul(f, a=-500, b=1000):
    s = [x for x in range(a, b + 1) if f(x)]
    assert len(s) == 1, s
    return s[0]
N = dict(alt_sinir=None)
f = lambda x: 2*x + 1; g = lambda x: x*x - 3
T.n('f(x) = 2x + 1 ve g(x) = x² − 3 olduğuna göre (f ∘ g)(2) kaçtır?', f(g(2)), 'g(2) = 1 → f(1) = 3.')
T.n('f(x) = 2x + 1 ve g(x) = x² − 3 olduğuna göre (g ∘ f)(2) kaçtır?', g(f(2)), 'f(2) = 5 → g(5) = 22.')
T.s('f(x) = x + 4 ve g(x) = 3x olduğuna göre (g ∘ f)(x) hangisidir?', ['3x + 4', '3x + 12', 'x + 12', '3x² + 12x', '4x + 4'], '3x + 12', 'g(x + 4) = 3x + 12.')
T.n('A, B ve C kümeleri arasındaki f ve g fonksiyonları şemalarla verilmiştir.' + ok_semasi([1, 2, 3], [4, 5, 6], [(1, 5), (2, 6), (3, 4)], 'f') +
    ok_semasi([4, 5, 6], [7, 8, 9], [(4, 8), (5, 9), (6, 7)], 'g', 'B', 'C'), 9 + 7, '(g∘f)(1) = g(5) = 9, (g∘f)(2) = g(6) = 7.',
    sor='Buna göre (g ∘ f)(1) + (g ∘ f)(2) kaçtır?')
x = bul(lambda x: 3*(2*x - 1) + 2 == 29)
T.n('f(x) = 3x + 2 ve g(x) = 2x − 1 olmak üzere (f ∘ g)(a) = 29’dur.', x, f'f(2a − 1) = 6a − 1 = 29 → a = {x}.', sor='Buna göre a kaçtır?')
T.n('f(x) = x − 5 olduğuna göre (f ∘ f ∘ f)(20) kaçtır?', 5, '20 → 15 → 10 → 5.')
T.n('Aşağıdaki iki makine art arda çalışmaktadır: birinci makine sayının 3 katını alıyor, ikinci makine 4 ekliyor. İkinci makineden 31 çıkmıştır.',
    bul(lambda x: 3*x + 4 == 31), '3x + 4 = 31 → x = 9.', serit([('x', 1, '#fff'), ('3 katı', 2), ('4 fazlası', 2), ('31', 1, '#fff')]), 'Buna göre x kaçtır?')
# ters
T.s('f(x) = 3x − 6 fonksiyonunun tersi olan f⁻¹(x) hangisidir?', ['(x − 6)/3', '3x + 6', '(x + 6)/3', '6 − 3x', 'x/3 − 6'], '(x + 6)/3', 'y = 3x − 6 → x = (y + 6)/3.')
T.n('f(x) = 5x − 3 olduğuna göre f⁻¹(17) kaçtır?', bul(lambda x: 5*x - 3 == 17), '5x − 3 = 17 → x = 4.')
T.n('f(x) = (2x + 1)/(x − 3) olduğuna göre f⁻¹(9) kaçtır?', bul(lambda x: x != 3 and 2*x + 1 == 9*(x - 3)), '2x + 1 = 9x − 27 → x = 4.')
T.n('f⁻¹(2x − 1) = x + 4 olduğuna göre f(7) kaçtır?', 2*3 - 1, 'x + 4 = 7 → x = 3 → f(7) = 5.')
T.n('f(x) = ax + 3 ve f⁻¹(11) = 2 olduğuna göre a kaçtır?', bul(lambda a: a*2 + 3 == 11), 'f(2) = 11 → a = 4.')
T.n('f(x) = x³ + 2 olduğuna göre f⁻¹(10) kaçtır?', 2, 'x³ = 8 → x = 2.')
T.n('Aşağıdaki şemada f fonksiyonu verilmiştir.', 3 + 1, 'f⁻¹(6) = 3, f⁻¹(4) = 1 → 4.',
    ok_semasi([1, 2, 3], [4, 5, 6], [(1, 4), (2, 5), (3, 6)]), 'Buna göre f⁻¹(6) + f⁻¹(4) kaçtır?')
T.n('f(x) = 2x + 3 ve g(x) = x − 1 olduğuna göre (f⁻¹ ∘ g)(10) kaçtır?', 3, 'g(10) = 9 → f⁻¹(9) = 3.')
T.n('(f ∘ g)(x) = 6x + 5 ve f(x) = 2x + 1 olduğuna göre g(3) kaçtır?', bul(lambda k: 2*k + 1 == 23), '2g(3) + 1 = 23 → g(3) = 11.')
T.n('(f ∘ g)(x) = 4x + 7 ve g(x) = 2x + 1 olduğuna göre f(9) kaçtır?', 4*4 + 7, 'g(x) = 9 → x = 4 → f(9) = 23.')
T.n('f(x) = 2x + k ve (f ∘ f)(x) = 4x + 9 olduğuna göre k kaçtır?', bul(lambda k: 3*k == 9), '2(2x + k) + k = 4x + 3k → k = 3.')
# dört işlem
T.n('f(x) = x + 3 ve g(x) = 2x − 1 olduğuna göre (f + g)(4) kaçtır?', 7 + 7, 'f(4) + g(4) = 14.')
T.n('f = {(1, 2), (2, 5), (3, 7)} ve g = {(2, 1), (3, 4), (4, 6)} olduğuna göre (f · g) fonksiyonunun görüntülerinin toplamı kaçtır?',
    5*1 + 7*4, 'Ortak elemanlar 2 ve 3: 5 + 28 = 33.')
# grafik
xs, ys = (-2, 0, 2, 4), (-1, 1, 4, 6)
p = parcali_f(xs, ys); G = dgraf(list(zip(xs, ys)), -3, 5, -2, 7, 16)
assert p(p(0)) is not None
T.n('Aşağıda birebir ve örten f : [−2, 4] → [−1, 6] fonksiyonunun grafiği verilmiştir.', 2 + 4, 'f⁻¹(4) = 2 ve f⁻¹(6) = 4 → 6.', G, 'Buna göre f⁻¹(4) + f⁻¹(6) kaçtır?')
u = (0, 2, 4, 6); w = (4, 6, 2, 0); h = parcali_f(u, w)
T.n('Aşağıda f fonksiyonunun grafiği verilmiştir.', h(h(0)) + h(h(2)), 'f(f(0)) = f(4) = 2, f(f(2)) = f(6) = 0.' , dgraf(list(zip(u, w)), -1, 7, -1, 7, 17),
    'Buna göre (f ∘ f)(0) + (f ∘ f)(2) kaçtır?', alt_sinir=0)
fx, fy, gy = (0, 2, 4), (1, 3, 5), (4, 2, 0)
F_, G_ = parcali_f(fx, fy), parcali_f(fx, gy)
iki = dgraf(list(zip(fx, fy)), -1, 6, -1, 6, 20, ek=((list(zip(fx, gy)), TURUNCU, 'g'),))
T.n('Aşağıda f ve g fonksiyonlarının grafikleri verilmiştir.', F_(G_(2)) , 'g(2) = 2 → f(2) = 3.', iki, 'Buna göre (f ∘ g)(2) kaçtır?')
dg = dgraf([(0, -2), (3, 0), (5, 4)], -1, 6, -3, 5, 18)
T.n('Aşağıda birebir f fonksiyonunun grafiği verilmiştir.', 3 + 0, 'f⁻¹(0) = 3, f⁻¹(−2) = 0 → 3.', dg, 'Buna göre f⁻¹(0) + f⁻¹(−2) kaçtır?')
# uygulama
T.n('Bir mağazada etiket fiyatı x TL olan ürüne önce f(x) = 0,8x indirimi, sonra kasada g(x) = x − 30 indirimi uygulanıyor. Etiket fiyatı 400 TL’dir.',
    int(0.8*400) - 30, '(g ∘ f)(400) = 320 − 30 = 290.', sor='Buna göre kaç TL ödenir?', adim=10)
T.n('Santimetreyi metreye çeviren f(x) = x/100 ve metreyi kilometreye çeviren g(x) = x/1000 fonksiyonları veriliyor.',
    Q(250000, 100000), '250 000 cm = 2,5 km.', sor='Buna göre (g ∘ f)(250 000) kaçtır?', adim=Q(1, 2))
T.n('Bir kuryenin kazancı f(x) = 15x + 200 TL’dir (x: paket sayısı). 650 TL kazanan kurye kaç paket dağıtmıştır?',
    bul(lambda x: 15*x + 200 == 650), 'f⁻¹(650) = 30.', adim=5)
T.n('Aşağıda f ve g fonksiyonlarının grafikleri verilmiştir.', F_(0) + G_(4) + 2, 'f(0) = 1, g(4) = 0, g⁻¹(2) = 2 → 3.', iki,
    'Buna göre f(0) + g(4) + g⁻¹(2) kaçtır?')
T.n('f(x) = 2x − a fonksiyonu için f(x) = f⁻¹(x) eşitliğini x = 5 sağlıyor.', bul(lambda a: (10 - a) == Q(5 + a, 2)), '10 − a = (5 + a)/2 → a = 5.', sor='Buna göre a kaçtır?')
T.n('f(x) = 3x + 1 olduğuna göre (f ∘ f⁻¹)(12) + (f⁻¹ ∘ f)(5) kaçtır?', 17, 'Bileşke birim fonksiyondur: 12 + 5.')
T.yaz(D)
