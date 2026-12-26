"""TYT Geometri konu özeti: Üçgende Alan (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'tyt-dogruda-acilar-konu-ozeti')); sys.dont_write_bytecode = True
from cizim import *
from ciz import *
from math import sin, radians
S = sekiller(D)
sn = lambda b, c, A: b*c*sin(radians(A))/2

# cevap denetimi (sayfa sayfa)
es(12*7/2, 42); es(10*6/12, 5); es(2*36/9, 8); es(14*5/2, 35); es(2*30/12, 5); es(8*9/12, 6)                              # 1
es(8*sqrt(5**2-3**2)/2, 16); es(27*2/6, 9); es(10*7/2, 35); es(12*sqrt(10**2-6**2)/2, 48); es(9*sqrt(13**2-5**2)/2, 54)   # 2
es(sn(8, 10, 30), 20); es(sn(6, 8, 120), 12*sqrt(3)); es(sn(4, 9, 30), 9); es(sn(6, 10, 150), 15); es(12/(8*sin(radians(30))/2), 6)  # 3
es(48*3/8, 18); es(48*5/8, 30); es(20*8/5, 32); es(12*7/3, 28); es(45*4/9, 20); es(14*(2+3)/2, 35)                         # 4
es(24*9/6, 36); es(35*8/20, 14); es(30*8/5, 48); es(18*6/27, 4); es(40*3/8, 15)                                           # 5
es(20-12, 8); es(25, 25); es(18-7, 11); es(8, 8)                                                                          # 6
es(5*4/2, 10); es(4*7/2, 14); es(6*8/2, 24); es((5-(-1))*(3-(-2))/2, 15); es((7-1)*(6-2)/2, 12)                           # 7
es(60/2/3, 10); es(60/2*2/3*2, 40); es(72/2/4, 9); es(5*3*2, 30); es(90/2*3/5, 27)                                        # 8
es(10*4/2 - sn(6, 10, 150), 5); es(12*6/2, 36); es(sn(8, 8, 150), 16); es(15*8/2, 60); es(2*(12*5/2)/13, 60/13)           # 9

def yam():
    f = F(h=104).p('A', 2, 6).p('D', 7, 6).p('B', 0, 0).p('C', 10, 0).c('A', 'B', 'C', 'D')
    E = kesis((0, 0), degrees(atan2(6, 7)), (10, 0), degrees(atan2(6, -8)))
    return f.l('A', 'C', renk=VURGU).l('B', 'D', renk=VURGU).p('E', E, yon=270)
def ae(x=1, y=2, soru=''):
    f = F(h=110).p('A', 3, 8).p('B', 0, 0).p('C', 10, 0).c('A', 'B', 'C').p('D', 5, 0).p('E', ara((3, 8), (5, 0), x/(x+y)), yon=20)
    return f.l('A', 'D', renk=VURGU).l('B', 'E', 'C', renk=VURGU)
def oran(m, n):
    f = F(h=100).p('A', 3, 7).p('B', 0, 0).p('C', 10, 0).c('A', 'B', 'C').p('D', 10*m/(m+n), 0).l('A', 'D', renk=VURGU)
    return f

B = [
 sayfa(1, 'Taban × Yükseklik / 2', 'Herhangi bir kenar taban seçilebilir. Yükseklik, karşı köşeden o tabana (ya da uzantısına) inen dik uzunluktur.',
  S(1, h=135) + ff(f"A = {k('a · h', 2)}", f"h = {k('2A', 'a')}"),
  'Üçgen, aynı tabanlı ve aynı yükseklikli paralelkenarın yarısıdır. Hangi tabanı seçersen seç alan aynı çıkar.',
  ('Tabanı 12 m, tabana ait yüksekliği 7 m olan arsanın alanı?', ['12 · 7 / 2'], '42 m²'),
  ('|BC| = 10, ona ait yükseklik 6, |AC| = 12 ise B’den AC’ye inen yükseklik?', ['A = 30', '12 · h / 2 = 30'], '5'),
  [('Alanı 36, tabanı 9 olan üçgende bu tabana ait yükseklik?', '8'),
   ('Tabanı 14, yüksekliği 5 olan üçgenin alanı?', '35'),
   ('İki kenarı 8 ve 12; 8’lik kenara ait yükseklik 9 ise 12’lik kenara ait yükseklik?', '6')],
  ('Eğik kenar yükseklik midir?', 'Yükseklik tabana dik iner.', 'eğik kenar', 'dik uzunluk')),
 sayfa(2, 'Dış Yükseklik', 'Geniş açılı üçgende bazı yükseklikler üçgenin dışına düşer; ayak, tabanın uzantısındadır.',
  S(2, h=135) + ff(f"A = {k('|BC| · h', 2)}"),
  'Yükseklik, köşenin taban doğrusuna dik uzaklığıdır. Ayağın içeride ya da dışarıda olması bunu değiştirmez.',
  ('|BC| = 8, |AC| = 5, AH ⊥ BH ve |CH| = 3 (C, B ile H arasında). Alan?', ['h = √(25 − 9) = 4', '8 · 4 / 2'], '16'),
  ('Alanı 27 m², A’nın BC doğrusuna uzaklığı 6 m ise |BC|?', ['|BC| · 6 / 2 = 27'], '9 m'),
  [('|BC| = 10, A’nın BC doğrusuna uzaklığı 7 ise alan?', '35'),
   ('|BC| = 12, |AC| = 10, AH ⊥ BH, |CH| = 6 (C, B ile H arasında). Alan?', '48'),
   ('|BC| = 9, |AC| = 13, AH ⊥ BH, |CH| = 5 (C, B ile H arasında). Alan?', '54')],
  ('Uzantı tabana eklenir mi?', 'Taban yalnız üçgenin kenarıdır.', 'taban |BH|', 'taban |BC|')),
 sayfa(3, 'Sinüslü Alan', 'İki kenar ve aralarındaki açı biliniyorsa alan, kenarların çarpımının yarısı ile açının sinüsünün çarpımıdır.',
  S(3, h=130) + ff('A = ½ · b · c · sin A') + tablo(('A', '30°', '45°', '60°', '90°', '120°', '150°'), ('sin A', '½', '√2/2', '√3/2', '1', '√3/2', '½')),
  'b tabanına ait yükseklik c · sin A’dır; taban × yükseklik / 2 yazınca formül çıkar.',
  ('İki kenarı 8 ve 10, aralarındaki açı 30° olan yelkenin alanı?', ['½ · 8 · 10 · ½'], '20'),
  ('6 ve 8 m’lik iki kenar 120° açı yapıyor. Alan?', ['½ · 6 · 8 · √3/2'], '12√3 m²'),
  [('Kenarları 4 ve 9, aradaki açı 30° ise alan?', '9'),
   ('Kenarları 6 ve 10, aradaki açı 150° ise alan?', '15'),
   ('Alanı 12, bir kenarı 8, bu kenarla diğeri arasındaki açı 30° ise diğer kenar?', '6')],
  ('Hangi açı kullanılır?', 'Kullandığın iki kenarın arasındaki açı.', 'herhangi biri', 'aradaki')),
 sayfa(4, 'Ortak Yükseklik → Taban Oranı', 'Tabanları aynı doğru üzerinde, tepeleri ortak iki üçgenin alanları tabanlarıyla orantılıdır.',
  S(4, h=135) + ff(f"{k('A(ABD)', 'A(ADC)')} = {k('|BD|', '|DC|')}"),
  'İki alanı bölünce ½ ve ortak yükseklik sadeleşir; geriye tabanların oranı kalır.',
  ('Alanı 48 olan ABC’de |BD| : |DC| = 3 : 5 ise iki alan?', ['48 · 3/8 ve 48 · 5/8'], '18 ve 30'),
  ('A(ABD) = 20, |BD| = 5, |DC| = 8 ise A(ADC)?', ['20 / A = 5 / 8'], '32'),
  [('D ∈ BC, |BD| = 3, |DC| = 7, A(ABD) = 12 ise A(ADC)?', '28'),
   ('A(ABC) = 45, |BD| : |DC| = 4 : 5 ise A(ABD)?', '20'),
   ('D ∈ BC, |BD| : |DC| = 2 : 3, A(ABD) = 14 ise A(ABC)?', '35')],
  ('Oran nasıl kurulur?', 'B’li alan, B’li tabanla eşleşir.', 'ters oran', 'aynı sıra')),
 sayfa(5, 'Ortak Taban → Yükseklik Oranı', 'Tabanı ortak iki üçgenin alanları, bu tabana ait yükseklikleriyle orantılıdır.',
  S(5, h=170) + ff(f"{k('A(ABC)', 'A(DBC)')} = {k('h₁', 'h₂')}"),
  'Ortak taban sadeleşir; geriye yüksekliklerin oranı kalır.',
  ('h₁ = 6, h₂ = 9, A(ABC) = 24 ise A(DBC)?', ['24 / A = 6 / 9'], '36'),
  ('Ortak tabanlı parçaların alanları 20 ve 35; küçüğün yüksekliği 8 ise büyüğün?', ['20 / 35 = 8 / h'], '14'),
  [('Ortak tabanlı iki üçgende h₁ = 5, h₂ = 8, küçük alan 30 ise büyük alan?', '48'),
   ('Ortak tabanlı iki üçgende alanlar 18 ve 27; büyüğün yüksekliği 6 ise küçüğün?', '4'),
   ('ABC ve DBC’de h₁ : h₂ = 3 : 5 ve alanlar toplamı 40 ise küçük alan?', '15')],
  ('Ortak olan ne?', 'Ortak olanı sadeleştir, öbürünü oranla.', 'hep taban oranı', 'ortak tabanda yükseklik')),
 sayfa(6, 'Paralel Doğrular ve Eşit Alan', 'Tabanı ortak olan ve tepeleri tabana paralel aynı doğru üzerinde bulunan üçgenlerin alanları eşittir.',
  S(6, h=135) + ff('d ∥ k ⇒ A(ABC) = A(DBC)'),
  'Paralel doğrular arası uzaklık sabittir: tabanlar da yükseklikler de aynıdır.',
  ('ABC tarlası 18 dönüm. D, A’dan geçen BC’ye paralel yolda. A(DBC)?', ['aynı taban, aynı yükseklik'], '18 dönüm'),
  ('AD ∥ BC yamuğunda köşegenler E’de kesişiyor. A(ABC) = 20, A(EBC) = 12 ise A(DEC)?', ['A(DBC) = 20', '20 − 12'], '8'),
  [('d ∥ BC, A ve D d üzerinde, A(ABC) = 25 ise A(DBC)?', '25'),
   ('AD ∥ BC, köşegenler E’de. A(ABC) = 18, A(EBC) = 11 ise A(DEC)? ', '7'),
   ('AD ∥ BC, köşegenler E’de. A(ABE) = 8 ise A(DEC)?', '8')],
  ('Her iki üçgenin alanı eşit mi?', 'Taban ortak ve tepeler paralel doğru üzerinde olmalı.', 'her zaman', 'paralellik gerekir')),
 sayfa(7, 'Koordinat Düzleminde Alan', 'Dik kenarları eksenlere paralel üçgende kenar uzunlukları koordinat farklarıdır.',
  S(7, h=175) + ff(f"A = {k('yatay · düşey', 2)}"),
  'Yatay kenar taban, ona dik olan düşey kenar yüksekliktir.',
  ('A(2, 1), B(7, 1), C(7, 5) üçgeninin alanı?', ['5 · 4 / 2'], '10'),
  ('K(−2, 3), L(−2, −1), M(5, −1) üçgeninin alanı?', ['4 · 7 / 2'], '14'),
  [('(0, 0), (6, 0), (0, 8) üçgeninin alanı?', '24'),
   ('(−1, −2), (5, −2), (5, 3) üçgeninin alanı?', '15'),
   ('A(1, 2), B(7, 2), C(4, 6) üçgeninin alanı?', '12')],
  ('5 ile −2 arası kaç birim?', 'Büyükten küçüğü çıkar.', '3', '7')),
 sayfa(8, 'Karma: Kenarortay ve Alan Oranı', 'Önce kenarortayla alanı yarıla, sonra ortak yükseklik kuralıyla parçayı orana göre böl.',
  S(8, h=140) + ff('A(ABD) = A(ADC) = ½ · A(ABC)'),
  'Kenarortayda tabanlar eşittir; AD üzerindeki noktada ise aynı köşeden bakan parçalar AD’nin parçalarıyla orantılıdır.',
  ('|BD| = |DC|, |AE| : |ED| = 1 : 2, A(ABC) = 60 ise A(ABE)?', ['A(ABD) = 30', '30 · ⅓'], '10'),
  ('Aynı koşullarda A(EBC)?', ['A(EBD) = 20 = A(EDC)'], '40'),
  [('|BD| = |DC|, |AE| : |ED| = 1 : 3, A(ABC) = 72 ise A(ABE)?', '9'),
   ('|BD| = |DC|, |AE| = |ED|, A(ABE) = 5 ise A(ABC)?', '20'),
   ('|BD| = |DC|, |AE| : |ED| = 2 : 3, A(ABC) = 90 ise A(EBD)?', '27')],
  ('E’den geçen parçalar eşit mi?', 'Önce yarıya, sonra verilen orana böl.', 'hepsi eşit', 'orana göre')),
 sayfa(9, 'Sık Tuzaklar ve Karşılaştırma', 'Önce ne verildiğine bak: taban + yükseklik, iki kenar + aradaki açı ya da ortak taban/yükseklik.',
  tablo(('Durum', 'Doğru', 'Sık hata'), ('Taban–yükseklik', 'ona dik yükseklik', 'eğik kenarı almak'), ('Dış yükseklik', 'taban = kenar', 'uzantıyı katmak'),
        ('Sinüs', 'aradaki açı', 'başka açı'), ('Alan oranı', 'ortak olanı bul', 'ikisini karıştırmak')),
  'Bütün kurallar ½ · taban · yükseklik formülüne dayanır; yalnız yüksekliği bulma yolu değişir.',
  ('Levha: kenarlar 6, 10, açı 150°. Bayrak: taban 10, yükseklik 4. Alan farkı?', ['15 ve 20'], '5'),
  ('|AB| = 9, |BC| = 12, BC’ye ait yükseklik 6 ise alan?', ['12 · 6 / 2'], '36'),
  [('İki kenarı 8 ve 8, aradaki açı 150° olan üçgenin alanı?', '16'),
   ('Dik kenarları 15 ve 8 olan üçgenin alanı?', '60'),
   ('Dik kenarları 5 ve 12 olan üçgende hipotenüse ait yükseklik?', k(60, 13))],
  ('9 · 12 / 2 alan mı?', 'Dik olmayan iki kenarı çarpma.', '54', '36')),
]
# ---------- Sen dene şekilleri ----------
from ciz import *
def yuk(ab='', ac='', bc='', h_='', A=(4, 6), hh=88):
    f = F(h=hh).p('A', A).p('B', 0, 0).p('C', 10, 0).c('A', 'B', 'C').p('H', A[0], 0).l('A', 'H', kesik=True).d('H', 'A', 'C')
    for u, v, m, t in (('A', 'B', ab, .5), ('A', 'C', ac, .5), ('B', 'C', bc, .72)):
        if m: f.s(u, v, m, t=t)
    if h_: f.y('H', h_, 9, -16)
    return f
def dis_(bc, ac='', ch='', ah=''):
    f = F(h=92).p('A', 14, 6).p('B', 0, 0).p('C', 9, 0).p('H', 14, 0).c('A', 'B', 'C').l('C', 'H', kesik=True).l('A', 'H', kesik=True).d('H', 'A', 'C')
    f.s('B', 'C', bc)
    if ac: f.s('A', 'C', ac)
    if ch: f.s('C', 'H', ch)
    if ah: f.y('H', ah, 14, -22)
    return f
def acili(b, c, A, mb, mc, mA):
    f = F(h=88).p('A', 0, 0).p('B', c, 0).p('C', pol((0, 0), A, b)).c('A', 'B', 'C').a('A', 'B', 'C', mA, r=14)
    return f.s('A', 'B', mc).s('A', 'C', mb)
def para():
    f = F(h=92).p('A', 3, 6).p('D', 12, 6).p('B', 0, 0).p('C', 9, 0).p('_a', -2, 6).p('_b', 14, 6).p('_c', -2, 0).p('_d', 14, 0)
    return f.l('_a', '_b').l('_c', '_d').c('A', 'B', 'C').l('B', 'D', 'C', renk=VURGU).y('_b', 'd', 8, 0)
def ortak_t(y1, y2, m1, m2):
    f = F(h=104).p('A', 3, y1).p('D', 7, -y2).p('B', 0, 0).p('C', 10, 0).c('A', 'B', 'C').l('B', 'D', 'C', renk=VURGU)
    f.p('_1', 3, 0).p('_2', 7, 0).l('A', '_1', kesik=True).l('D', '_2', kesik=True)
    return f.y('_1', m1, 24, -14).y('_2', m2, -24, 14)
def koor(noktalar):
    xs = [p[1] for p in noktalar]; ys = [p[2] for p in noktalar]
    f = F(h=100).p('_o', 0, 0).p('_x', max(xs)+2, 0).p('_y', 0, max(ys)+1).l('_o', '_x', renk=SOLUK).l('_o', '_y', renk=SOLUK)
    for n, x, y in noktalar:
        f.p(n, x, y, gizli=True)
    f.c(*[n for n, _, _ in noktalar])
    for i, (n, x, y) in enumerate(noktalar):
        f.y(n, f'({x}, {y})', (-24, 24, 24)[i], -10 if i == 2 else 14)
    return f
def ikz8():
    f = acili(8, 8, 150, '8', '8', '150°')
    return f
SEKIL = {
 '1.1': yuk(bc='9', h_='?'), '1.3': yuk(ab='8', ac='12'),
 '2.1': dis_('10', ah='7'), '2.2': dis_('12', '10', '6'), '2.3': dis_('9', '13', '5'),
 '3.1': acili(9, 4, 30, '9', '4', '30°'), '3.2': acili(6, 10, 150, '6', '10', '150°'), '3.3': acili(6, 8, 30, '?', '8', '30°'),
 '4.1': oran(3, 7).s('B', 'D', '3').s('D', 'C', '7'), '4.3': oran(2, 3).s('B', 'D', '2k').s('D', 'C', '3k'),
 '5.1': ortak_t(5, 8, 'h₁=5', 'h₂=8'), '5.3': ortak_t(3, 5, '3h', '5h'),
 '6.1': para(), '6.2': yam(), '6.3': yam(),
 '7.1': koor([('A', 0, 0), ('B', 6, 0), ('C', 0, 8)]), '7.3': koor([('A', 1, 2), ('B', 7, 2), ('C', 4, 6)]),
 '8.1': ae(1, 3), '8.2': ae(1, 1), '8.3': ae(2, 3),
 '9.1': ikz8(), '9.3': F(h=92).p('A', 0, 0).p('B', 0, 5).p('C', 12, 0).c('A', 'B', 'C').d('A', 'B', 'C').p('H', ayak((0, 0), (0, 5), (12, 0)), yon=60).l('A', 'H', kesik=True).s('A', 'B', '5').s('A', 'C', '12'),
}
SEK = [[SEKIL.get(f"{i}.{j}") for j in (1, 2, 3)] for i in range(1, len(B)+1)]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-ucgende-alan-konu-ozeti', 'Üçgende Alan',
    ['Taban × yükseklik', 'Dış yükseklik', 'Sinüslü alan', 'Taban oranı', 'Yükseklik oranı', 'Paralel doğrular', 'Koordinat', 'Karma', 'Tuzaklar'], B, geometri=True)
