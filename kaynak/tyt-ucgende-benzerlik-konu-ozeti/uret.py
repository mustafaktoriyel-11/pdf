"""TYT Geometri konu özeti: Üçgende Benzerlik (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'tyt-dogruda-acilar-konu-ozeti')); sys.dont_write_bytecode = True
from cizim import *
from ciz import *
S = sekiller(D)
renk = lambda s: s.replace('#1e3fd8', '#1f40d9')      # eski şekillerdeki mavi kenar turuncuya boyanmasın
R_ = lambda j, h=170, w=560: renk(S(2, j, h, w))
E = lambda j, m, no=2: renk(S(no, j, 165, 300)) + f'<div>{m}</div>'

# cevap denetimi (sayfa sayfa)
es(9*8/6, 12); es(4*12/6, 8); es(6*2, 12); es(7*3, 21); es(24*3/2, 36)                     # 1
es(12*2/3, 8); es(4*10/8, 5); es(5*24/4, 30); es(9*8/6, 12); es(9*8/6, 12); es(1.8*20/2.4, 15)         # 2
es(6*(5+3)/4, 12); es(7*16/8, 14); es(6*3, 18); es(10*2/5, 4); es(15*8/10, 12)                       # 3
es(12*2, 24); es(15*6/9, 10); es(45/15*6, 18)                            # 4
es(8*3/6, 4); es(15*4/10, 6); es(5*9/3, 15); es(6*(4+2)/4, 9); es(10*3/(3+2), 6)                           # 5
es(8*9/6, 12); es(60/90*30, 20); es(10*3/6, 5); es(7*12/4, 21); es(18*2/(2+1), 12)                         # 6
es(12*(6/4)**2, 27); es(8*(6/4)**2-8, 10); es(5*(3)**2, 45); es(20*5/4, 25); es(50*(2/5)**2, 8); es(32*(1-1/4), 24)  # 7
es(2*6/1.5, 8); es(6*5/3, 10); es(4/6*9, 6); es(1.6*9/1.2, 12); es(sqrt(16/49)*21, 12); es(3*120/200, 1.8)   # 8

def kel(ab='', de='', ac='', ce='', bc='', cd=''):
    f = F(h=112).p('A', 2, 7).p('B', 7, 7).p('D', 0, 0).p('E', 12.5, 0)
    C = ara((2, 7), (12.5, 0), 5/12.5)
    f.p('C', C, yon=0).l('A', 'B', 'D', 'E', 'A', renk=CIZGI)
    for u, v, m in (('A', 'B', ab), ('D', 'E', de), ('A', 'C', ac), ('C', 'E', ce), ('B', 'C', bc), ('C', 'D', cd)):
        if m:
            f.s(u, v, m)
    return f

B = [
 sayfa(1, 'Benzerlik ve Benzerlik Oranı', 'Açıları eşit, karşılıklı kenarları orantılı üçgenler benzerdir. Eşleşen kenarların oranı benzerlik oranıdır (k).',
  renk(S(1, 0, 170, 580)) + ff(f"ABC ~ DEF ⇒ {k(4, 8)} = {k(5, 10)} = {k(6, 12)} = k"),
  'Benzer üçgenler aynı şeklin büyütülmüş ya da küçültülmüşüdür; her kenar aynı sayıyla çarpılır. Eşit açıların karşısındaki kenarlar eşleşir.',
  (E(1, 'x = ?', 1), [k(6, 9) + ' = ' + k(8, 'x')], '12'),
  (E(2, 'x = ?', 1), [k(4, 'x') + ' = ' + k(6, 12)], '8'),
  [('ABC ~ DEF, k = ½ (küçük/büyük). |AB| = 6 ise |DE| kaçtır?', '12'),
   ('ABC ~ DEF, |AB| = 5, |DE| = 15, |BC| = 7 ise |EF| kaçtır?', '21'),
   ('ABC ~ DEF, |AB| : |DE| = 2 : 3 ve ABC’nin çevresi 24 ise DEF’nin çevresi?', '36')],
  ('Hangi kenarlar eşleşir?', 'Konuma değil, karşıdaki açıya bak.', 'sol ile sol', 'eşit açı karşısı')),
 sayfa(2, 'Açı – Açı (A.A.) Benzerliği', 'İki üçgenin ikişer açısı eşitse üçgenler benzerdir.',
  R_(0, 130) + ff('2 açı eşit ⇒ benzer'),
  'İki açı eşitse üçüncü açı da 180°’den eşit çıkar; küçük üçgen büyüğün köşesine tam oturur.',
  (E(1, 'Ağacın boyu x = ?'), [k(2, 'x') + ' = ' + k(3, 12)], '8 m'),
  (E(2, 'x = ?'), [k(4, 8) + ' = ' + k('x', 10)], '5'),
  [('5 m’lik direğin gölgesi 4 m iken gölgesi 24 m olan kule kaç m’dir?', '30'),
   ('D ∈ AB, E ∈ AC, ∠ADE = ∠ACB. |AD| = 6, |AC| = 9, |DE| = 8 ise |BC| kaçtır?', '12'),
   ('Boyu 1,8 m olan kişinin gölgesi 2,4 m iken gölgesi 20 m olan bina kaç m’dir?', '15')],
  ('Eğik çizgi paralel mi?', 'Paralellik verilmediyse eşit açıyı ara.', 'paralel say', 'açıları eşle')),
 sayfa(3, 'Kenar – Açı – Kenar (K.A.K.) Benzerliği', 'İki kenar orantılı ve bu kenarların arasındaki açılar eşitse üçgenler benzerdir.',
  R_(5, 140) + ff(f"{k(4, 6)} = {k(6, 9)} = {k(2, 3)} + aradaki açı"),
  'Açı ile iki yanındaki oran sabitlenince üçgenin biçimi belli olur; üçüncü kenar da aynı oranda çıkar.',
  (E(6, 'x = ?'), [k(4, '5 + 3') + ' = ' + k(5, '4 + 6') + ' = ' + k(6, 'x')], '12'),
  (E(7, 'x = ?'), [k(6, 12) + ' = ' + k(8, 16) + ' = ' + k(7, 'x')], '14'),
  [('|AB| = 4, |AC| = 6; |DE| = 12, |DF| = 18, ∠A = ∠D. |BC| = 6 ise |EF| kaçtır?', '18'),
   ('D ∈ AB, E ∈ AC; |AD| = 4, |AB| = 10, |AE| = 6, |AC| = 15, |BC| = 10 ise |DE|?', '4'),
   ('|AB| = 10, |AC| = 15; D ∈ AB, E ∈ AC, |AD| = 8, |AE| = 12 ve |BC| = 15 ise |DE| kaçtır?', '12')],
  ('Açı nerede olmalı?', 'Açı, oranladığın iki kenarın arasında olmalı.', 'herhangi açı', 'aradaki açı')),
 sayfa(4, 'Kenar – Kenar – Kenar (K.K.K.) Benzerliği', 'Üç kenarın üçü de aynı oranda ise üçgenler benzerdir.',
  R_(10, 150) + ff(f"{k(10, 15)} = {k(12, 18)} = {k(14, 21)} = {k(2, 3)}"),
  'Üç kenar oranı eşitse biri öbürünün büyütülmüşüdür; açılar kendiliğinden eşit olur.',
  (E(11, 'Benzer mi?'), [k(4, 8) + ' = ' + k(6, 12) + ' = ' + k(7, 14)], 'benzer'),
  (E(12, 'x açısı = ?'), [k(5, 10) + ' = ' + k(8, 16) + ' = ' + k(7, 14)], '60°'),
  [('Kenarları 7, 9, 12 ve 14, 18, x olan üçgenler benzer (x en büyük). x = ?', '24'),
   ('Kenarları 9, 12, 15 olan üçgene benzer üçgenin en kısa kenarı 6 ise en uzun kenarı?', '10'),
   ('Kenarları 4, 5, 6 olan üçgene benzer üçgenin çevresi 45 ise en uzun kenarı?', '18')],
  ('İki oran yeter mi?', 'K.K.K. için üç oran da eşit olmalı.', 'iki oran', 'üç oran')),
 sayfa(5, 'Temel Orantı', 'Bir kenara paralel doğru, diğer iki kenarı aynı oranda böler. Paralel doğrular kesenleri de orantılı böler.',
  R_(15, 150, 300) + R_(16, 140, 260) + ff(f"DE ∥ BC ⇒ {k('|AD|', '|AB|')} = {k('|AE|', '|AC|')} = {k('|DE|', '|BC|')}", f"{k('|AD|', '|DB|')} = {k('|AE|', '|EC|')}"),
  'DE ∥ BC olunca yöndeş açılar eşittir; ADE ~ ABC olur (A.A.).',
  (E(17, 'DE ∥ BC, x = ?'), [k(6, 3) + ' = ' + k(8, 'x')], '4'),
  (E(18, 'DE ∥ BC, x = ?'), [k(4, '4 + 6') + ' = ' + k('x', 15)], '6'),
  [('DE ∥ BC, |AD| = 3, |DB| = 9, |AE| = 5 ise |EC| kaçtır?', '15'),
   ('DE ∥ BC, |AD| = 4, |DB| = 2, |DE| = 6 ise |BC| kaçtır?', '9'),
   ('DE ∥ BC, |AE| = 3, |EC| = 2, |BC| = 10 ise |DE| kaçtır?', '6')],
  ('Taban oranı nasıl kurulur?', 'Tabanda üst parçayı tüm kenara böl.', 'AD/DB = DE/BC', 'AD/AB = DE/BC')),
 sayfa(6, 'Kelebek Benzerliği', 'Paralel iki doğru parçasının uçlarını çapraz birleştiren doğrular kelebek biçimli benzer üçgenler oluşturur.',
  R_(21, 170, 360) + ff(f"AB ∥ DE ⇒ {k('|AB|', '|DE|')} = {k('|AC|', '|CE|')} = {k('|BC|', '|CD|')}"),
  'İç ters açılar eşittir; C’deki ters açılar da eşittir. Aynı doğru üstündeki kollar eşleşir.',
  (E(22, 'AB ∥ DE, x = ?'), [k(6, 9) + ' = ' + k(8, 'x')], '12'),
  (E(23, 'Sehpanın boyu x = ? (cm)'), [k(60, 90) + ' = ' + k(20, 'h') + ', h = 30', 'x = 20 + 30'], '50'),
  [('AB ∥ DE, AE ∩ BD = C. |AC| = 3, |CE| = 6, |AB| = 5 ise |DE|?', '10'),
   ('AB ∥ DE, AE ∩ BD = C. |AB| = 4, |DE| = 12, |BC| = 7 ise |CD|?', '21'),
   ('AB ∥ DE, AE ∩ BD = C. |AB| : |DE| = 1 : 2 ve |AE| = 18 ise |CE|?', '12')],
  ('Hangi kollar eşleşir?', '|AC| ile |CE|, |BC| ile |CD|.', 'aynı yandakiler', 'aynı doğrudakiler')),
 sayfa(7, 'Çevre ve Alan Oranı', 'Benzerlik oranı k ise çevrelerin oranı k, alanların oranı k² olur.',
  R_(26, 140) + tablo(('Kenar', 'Çevre', 'Alan'), ('k', 'k', 'k²'), ('½', '½', '¼')),
  'Alanda taban da yükseklik de k ile çarpılır: k · k = k². Yükseklik, açıortay ve kenarortayların oranı da k’dir.',
  (E(27, 'Büyük alan x = ?'), [k(12, 'x') + f" = ({k(4, 6)})² = {k(4, 9)}"], '27'),
  (E(28, 'Boyalı alan x = ?'), [k(8, 'S') + f" = ({k(4, 6)})², S = 18", 'x = 18 − 8'], '10'),
  [('k = 3 (büyük/küçük), küçük alan 5 ise büyük alan?', '45'),
   ('Alanları 16 ve 25 olan benzer üçgenlerde küçüğün çevresi 20 ise büyüğün çevresi?', '25'),
   ('DE ∥ BC, |AD| : |AB| = 1 : 2, A(ABC) = 32 ise BCED yamuğunun alanı?', '24')],
  ('Kenar 2 kat olunca alan?', 'Alan oranı kenar oranının karesidir.', '2 kat', '4 kat')),
 sayfa(8, 'Sık Tuzaklar', 'Birimi eşitle, açının yerini kontrol et, alandan kenara geçerken karekök al, sırayı bozma.',
  tablo(('Durum', 'Yanlış', 'Doğru'), ('2 m çubuk, 150 cm gölge; 6 m gölge', f"{k(2, 'x')} = {k(150, 6)}", f"{k(2, 'x')} = {k('1,5', 6)}, x = 8 m"),
        ('İki ikizkenarda 40° var', 'benzer de', '40-70-70 ile 40-40-100 benzer değil'),
        ('Alanlar 9 ve 25, küçük kenar 6', f"{k(6, 'x')} = {k(9, 25)}", f"{k(6, 'x')} = {k(3, 5)}, x = 10"),
        ('Küçük kenar 4 ve x; büyük 6 ve 9', f"{k(4, 6)} = {k(9, 'x')}", f"{k(4, 6)} = {k('x', 9)}, x = 6")),
  'Orantıda iki tarafta da aynı sıra (küçük/büyük) ve aynı birim kullanılır.',
  ('1,6 m boyundaki birinin gölgesi 120 cm. Gölgesi 9 m olan ağaç kaç m?', ['120 cm = 1,2 m', k('1,6', 'x') + ' = ' + k('1,2', 9)], '12 m'),
  ('Alanları 16 ve 49 olan benzer üçgenlerde büyüğün kenarı 21 ise küçüğün eşleşen kenarı?', ['k = ' + k(4, 7)], '12'),
  [('3 m’lik direğin gölgesi 200 cm iken gölgesi 120 cm olan çubuk kaç m?', '1,8'),
   ('Tepe açısı 70° olan ikizkenar ile taban açısı 55° olan ikizkenar benzer mi?', 'evet'),
   ('Alanları 4 ve 36 olan benzer üçgenlerde küçüğün çevresi 7 ise büyüğün çevresi?', '21')],
  ('Alan oranı kenar oranı mı?', 'Kenara geçerken karekök al.', '9 : 25', '3 : 5')),
]
SEK = [[None]*3 for _ in B]
SEK[5][0] = kel('5', '?', '3', '6')
# ---------- Sen dene şekilleri ----------
from ciz import *
def ikili(sol, sag, h=80, k_=1.6, aci=False):
    """sol/sag: (|AB|, |BC|, |AC|) yazıları."""
    f = F(h=h)
    f.p('A', 2, 4).p('B', 0, 0).p('C', 6, 0).c('A', 'B', 'C')
    ox = 10
    f.p('D', ox+2*k_, 4*k_).p('E', ox, 0).p('F', ox+6*k_, 0).c('D', 'E', 'F')
    for u, v, m in (('A', 'B', sol[0]), ('B', 'C', sol[1]), ('A', 'C', sol[2]), ('D', 'E', sag[0]), ('E', 'F', sag[1]), ('D', 'F', sag[2])):
        if m: f.s(u, v, m)
    if aci: f.a('A', 'B', 'C', '', r=10).a('D', 'E', 'F', '', r=10)
    return f
def paralelde(t, ad='', db='', ae='', ec='', de='', bc='', h=96):
    A, B_, C_ = (4, 8), (0, 0), (11, 0)
    f = F(h=h).p('A', A).p('B', B_).p('C', C_).c('A', 'B', 'C').p('D', ara(A, B_, t), yon=170).p('E', ara(A, C_, t), yon=20).l('D', 'E', renk=VURGU)
    for u, v, m in (('A', 'D', ad), ('D', 'B', db), ('A', 'E', ae), ('E', 'C', ec), ('B', 'C', bc)):
        if m: f.s(u, v, m)
    if de: f.y('D', de, 30, -9)
    return f
def golge(b1, g1, b2, g2):
    f = F(h=92).p('_a', 0, 0).p('_b', 0, 3).p('_c', 4, 0).p('_d', 8, 0).p('_e', 8, 7).p('_f', 17.3, 0)
    f.l('_a', '_b').l('_a', '_c').l('_b', '_c', kesik=True).l('_d', '_e').l('_d', '_f').l('_e', '_f', kesik=True)
    return f.s('_a', '_b', b1, taraf=1).s('_a', '_c', g1).s('_d', '_e', b2, taraf=1).s('_d', '_f', g2)
def adeacb():
    A, B_, C_ = (3, 8), (0, 0), (11, 0)
    f = F(h=100).p('A', A).p('B', B_).p('C', C_).c('A', 'B', 'C')
    f.p('D', ara(A, B_, .72), yon=170).p('E', ara(A, C_, .5), yon=30).l('D', 'E', renk=VURGU)
    return f.a('D', 'A', 'E', '', r=9).a('C', 'A', 'B', '', r=14).s('A', 'D', '6').y('C', 'AC = 9', -4, -34).y('D', '8', 34, -12)
SEKIL = {
 '1.1': ikili(('6', '', ''), ('?', '', '')), '1.2': ikili(('5', '7', ''), ('15', '?', '')),
 '2.1': golge('5', '4', '?', '24'), '2.2': adeacb(), '2.3': golge('1,8', '2,4', '?', '20'),
 '3.1': ikili(('4', '6', '6'), ('12', '?', '18'), aci=True),
 '3.3': paralelde(.8, ad='8', ae='12', de='?', bc='15'),
 '4.1': ikili(('7', '12', '9'), ('14', 'x', '18'), k_=2), '4.3': ikili(('4', '6', '5'), ('', '?', ''), k_=1.8),
 '5.1': paralelde(.3, ad='3', db='9', ae='5', ec='?'), '5.2': paralelde(.66, ad='4', db='2', de='6', bc='?'),
 '5.3': paralelde(.6, ae='3', ec='2', de='?', bc='10'),
 '6.1': kel('5', '?', '3', '6'), '6.2': kel('4', '12', bc='7', cd='?'), '6.3': kel(ce='?'),
 '7.1': ikili(('', '', ''), ('', '', ''), k_=2),
 '7.3': paralelde(.5),
 '8.1': golge('3', '200 cm', '?', '120 cm'),
}
SEK = [[SEKIL.get(f"{i}.{j}") for j in (1, 2, 3)] for i in range(1, len(B)+1)]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-ucgende-benzerlik-konu-ozeti', 'Üçgende Benzerlik',
    ['Benzerlik oranı', 'A.A.', 'K.A.K.', 'K.K.K.', 'Temel orantı', 'Kelebek', 'Çevre ve alan', 'Sık tuzaklar'], B, geometri=True)
