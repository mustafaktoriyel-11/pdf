"""TYT Geometri konu özeti: Açı–Kenar Bağıntıları (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'tyt-dogruda-acilar-konu-ozeti')); sys.dont_write_bytecode = True
from cizim import *
from ciz import *
S = sekiller(D)
renk = lambda s: s.replace('#1e3fd8', '#1f40d9')
R_ = lambda j, h=170, w=560: renk(S(2, j, h, w))
E = lambda j, m, no=2: renk(S(no, j, 165, 300)) + f'<div>{m}</div>'
say = lambda lo, hi: len(range(lo+1, hi))                     # lo < x < hi tam sayı adedi

# cevap denetimi
es(180-60-70, 50); es(180-50-60, 70); es(180-35-85, 60); es(180-100-50, 30)                                                   # 1
es(say(6, 14), 7); es(10+4, 14); es(say(3, 13), 9)                                                         # 2
es(say(3, 13), 9); es(6+11-1, 16); es(4+7+(7-4+1), 15); es(say(4, 8), 3); es(say(2, 12), 9); es(9+5-1, 13); es(5+9+5, 19)  # 3
es(sum(1 for x in range(1, 17) if x*x > 169 and x < 17), 3); es(sqrt(6**2+8**2), 10)                       # 4
es(sum(1 for x in range(1, 40) if 8**2+6**2 > x*x and 8 < x < 14), 1)
es(sum(1 for x in range(1, 40) if x*x > 7**2+24**2 and x < 31), 5)
es(say(5, 10), 4); es(min(17, 10)-1, 9); es(say(4, 8), 3); es(say(5, 11), 5); es(min(13, 9)-1, 8)          # 5
es(say(10, 16), 5); es(24//2+1, 13); es(18-1, 17); es(say(8, 14), 5)                                       # 7
es(9+4-1, 12); es(say(2, 8), 5); es(say(1, 15), 13); es(7+7+3, 17)                                         # 8

def ortak(a, b, c, d):
    """ABCD: |AB|=a, |AD|=b üst üçgen; |BC|=c, |CD|=d alt üçgen; ortak kenar BD = x."""
    f = F(h=108)
    x = 8.0
    A = kesis((0, 0), degrees(acos((a*a+x*x-b*b)/(2*a*x))), (x, 0), 180-degrees(acos((b*b+x*x-a*a)/(2*b*x))))
    C = kesis((0, 0), -degrees(acos((c*c+x*x-d*d)/(2*c*x))), (x, 0), 180+degrees(acos((d*d+x*x-c*c)/(2*d*x))))
    f.p('A', A).p('B', 0, 0).p('D', x, 0).p('C', C).l('A', 'B', 'C', 'D', 'A').l('B', 'D', renk=VURGU)
    return f.s('A', 'B', str(a)).s('A', 'D', str(b)).s('B', 'C', str(c)).s('C', 'D', str(d)).y('B', 'x', 60, -9)

B = [
 sayfa(1, 'Büyük Açı – Büyük Kenar', 'Bir üçgende büyük açının karşısında büyük kenar, küçük açının karşısında küçük kenar bulunur.',
  renk(S(1, 0, 170, 580)) + ff('A &gt; B &gt; C ⇔ a &gt; b &gt; c'),
  'Açı büyüdükçe kollarının uçları birbirinden uzaklaşır; karşısındaki kenar uzar.',
  (E(1, 'En uzun kenar?', 1), ['C = 180° − 50° − 60° = 70°'], 'AB'),
  (E(2, 'Açıları büyükten küçüğe sırala.', 1), ['9 &gt; 7 &gt; 5'], 'B &gt; A &gt; C'),
  [('A = 35°, B = 85° ise en uzun kenar hangisidir?', 'AC'),
   ('|AB| = 4, |BC| = 8, |AC| = 6 ise en küçük açı hangisidir?', 'C'),
   ('A = 100°, B = 50° ise kenarları büyükten küçüğe sırala.', 'BC &gt; AC &gt; AB')],
  ('A büyük açıysa en uzun kenar hangisi?', 'En uzun kenar A’nın karşısındaki BC’dir.', 'AB', 'BC')),
 sayfa(2, 'Üçgen Eşitsizliği', 'Her kenar, diğer iki kenarın farkından büyük, toplamından küçüktür.',
  R_(0, 130) + ff('|b − c| &lt; a &lt; b + c'),
  'İki nokta arasındaki en kısa yol doğru parçasıdır. Sınır değerlerde üçgen düz çizgiye döner.',
  (E(1, '3, 7, 9 ile üçgen olur mu?'), ['9 &lt; 3 + 7 = 10'], 'olur'),
  (E(2, 'x aşağıdakilerden hangisi olabilir: 6, 11, 14?'), ['10 − 4 &lt; x &lt; 10 + 4'], '11'),
  [('5, 6, 12 uzunlukları üçgen oluşturur mu?', 'hayır'),
   ('İki kenarı 4 ve 10 olan üçgende üçüncü kenar x için aralık?', '6 &lt; x &lt; 14'),
   ('İki kenarı 5 ve 8 olan üçgende üçüncü kenar kaç farklı tam sayı olabilir?', '9')],
  ('8 + 3 &gt; 4 yeter mi?', 'En uzun kenar, diğer ikisinin toplamından küçük olmalı: 3 + 4 &lt; 8.', 'olur', 'olmaz')),
 sayfa(3, 'Kenarın Tam Sayı Değerleri', 'Aralığı yaz, uçları alma, aradaki tam sayıları say.',
  R_(5, 130) + ff('5 ve 8 ⇒ 3 &lt; x &lt; 13', '12 − 4 + 1 = 9 değer'),
  'Uç değerlerde üçgen oluşmadığı için en küçük tam sayı alt sınırın bir fazlası, en büyük üst sınırın bir eksiğidir.',
  (E(6, 'x tam sayı ise en çok kaç?'), ['5 &lt; x &lt; 17'], '16'),
  (E(7, 'x tam sayı ise çevre en az kaç?'), ['3 &lt; x &lt; 11, x = 4', '4 + 7 + 4'], '15'),
  [('4 &lt; x &lt; 8 ise x kaç tam sayı değeri alır?', '3'),
   ('İki kenarı 7 ve 7 olan üçgende üçüncü kenar en çok kaç (tam sayı)?', '13'),
   ('Kenarları 5, 9 ve x (tam sayı) olan üçgenin çevresi en az kaçtır?', '19')],
  ('4 &lt; x &lt; 8 kaç değer?', '5, 6, 7 sayılır; farkı almak yetmez.', '4', '3')),
 sayfa(4, 'Dar ve Geniş Açı', 'a, A açısının karşısındaki kenar olsun. a² ile b² + c²’yi karşılaştır.',
  R_(10, 150) + ff('a² &lt; b² + c²: dar', 'a² = b² + c²: dik', 'a² &gt; b² + c²: geniş'),
  'b ve c sabitken A büyüdükçe a uzar; tam 90°’de Pisagor eşitliği sağlanır.',
  (E(11, 'Dar mı, geniş mi?'), ['9² = 81 &gt; 5² + 6² = 61'], 'geniş'),
  (E(12, 'x kaç tam sayı olabilir?'), ['x² &gt; 5² + 12² ve x &lt; 17', '14, 15, 16'], '3'),
  [('Kenarları 6, 8, 10 olan üçgenin en büyük açısı kaç derecedir?', '90°'),
   ('Kenarları 6, 8, x (x en uzun, x &gt; 8) ve x’in karşısı dar ise x kaç tam sayı alır?', '1'),
   ('Kenarları 7, 24, x ve x’in karşısı geniş açı ise x kaç tam sayı alır?', '5')],
  ('Hangi kenarın karesine bakılır?', 'Geniş açı ancak en uzun kenarın karşısında olabilir.', '4² ile', '8² ile')),
 sayfa(5, 'Ortak Kenarlı İki Üçgen', 'Ortak kenar iki üçgenin eşitsizliğini de sağlamalıdır: iki aralığın ortak kısmını al.',
  R_(15, 170) + ff('5 &lt; x &lt; 13 ve 1 &lt; x &lt; 11 ⇒ 5 &lt; x &lt; 11'),
  'Tek bir x uzunluğu iki üçgende birden kullanılır.',
  (E(16, 'x kaç tam sayı olabilir?'), ['5 &lt; x &lt; 11 ve 2 &lt; x &lt; 10', '5 &lt; x &lt; 10'], '4'),
  (E(17, 'x tam sayı ise en çok kaç?'), ['3 &lt; x &lt; 17 ve 6 &lt; x &lt; 10'], '9'),
  [('2 &lt; x &lt; 8 ve 4 &lt; x &lt; 12 ise x kaç tam sayı alır?', '3'),
   ('Ortak kenar x; bir üçgenin diğer kenarları 3, 8, öbürünün 6, 7. x kaç tam sayı alır?', '5'),
   ('ABCD’de |AB| = 6, |AD| = 7, |BC| = 4, |CD| = 5. |BD| = x en çok kaç (tam sayı)?', '8')],
  ('Tek üçgene bakmak yeter mi?', 'x iki üçgenin de kenarıdır.', 'yalnız biri', 'ikisi birden')),
 sayfa(6, 'En Uzun, En Kısa Kenar', 'Her üçgeni kendi içinde sırala, sonra ortak kenarla zinciri bağla.',
  R_(20, 185, 420) + ff('CD &gt; BC &gt; BD &gt; AD &gt; AB'),
  'Açıları karşılaştırmak yalnız aynı üçgenin içinde anlamlıdır; ortak kenar iki sıralamayı birleştirir.',
  (E(21, 'En uzun kenar?'), ['80° ve 75°’nin karşısı'], 'BD'),
  (E(22, 'En kısa kenar?'), ['CD &lt; BC &lt; BD &lt; AB &lt; AD'], 'CD'),
  [('AB &gt; BD ve BD &gt; CD ise AB, BD, CD’den en kısası?', 'CD'),
   ('ABD’de en uzun kenar BD, BCD’de en uzun kenar BC ise beş kenarın en uzunu?', 'BC'),
   ('ABD’de A = 70°, ABD açısı 60°; BCD’de C = 90°. En uzun kenar hangisi? (BD ortak)', 'BD')],
  ('100° en büyük açıysa karşısı en uzun kenar mı?', 'Yalnız kendi üçgeninin en uzunudur; diğer üçgene de bak.', 'BD her zaman', 'ikisini karşılaştır')),
 sayfa(7, 'Üçgenin İçindeki Nokta', 'P üçgenin içindeyse PA + PB + PC yarı çevreden büyük, çevreden küçüktür; BC &lt; PB + PC &lt; AB + AC.',
  R_(25, 160, 300) + ff('Çevre/2 &lt; PA + PB + PC &lt; Çevre', 'BC &lt; PB + PC &lt; AB + AC'),
  'P’nin oluşturduğu küçük üçgenlerin her birine üçgen eşitsizliği yazıp topla.',
  (E(26, 'PA + PB + PC = 11 olabilir mi?'), ['Toplam &gt; 24 / 2 = 12', '11 &lt; 12'], 'olmaz'),
  (E(27, 'PB + PC kaç tam sayı olabilir?'), ['10 &lt; PB + PC &lt; 16', '11, …, 15'], '5'),
  [('Çevresi 24 olan üçgende PA + PB + PC en az kaç (tam sayı)?', '13'),
   ('Çevresi 18 olan üçgende PA + PB + PC en çok kaç (tam sayı)?', '17'),
   ('|BC| = 8, |AB| = 6, |AC| = 8 ve P içeride. PB + PC kaç tam sayı alır?', '5')],
  ('P dışarıdayken kural geçer mi?', 'Kural yalnız P içerideyken geçerlidir.', 'geçer', 'yalnız içeride')),
 sayfa(8, 'Sık Tuzaklar', 'Uç değeri alma, gözle karşılaştırma, “tam sayı” şartını kaçırma.',
  tablo(('Soru', 'Yanlış', 'Doğru'), ('4 ve 9, x en çok?', '13', 'x &lt; 13 ⇒ 12'), ('2, 3, 5 üçgen mi?', 'olur', '2 + 3 = 5, olmaz'),
        ('A = 75°, B = 63°: BC mi AC mi?', 'gözle bak', 'BC &gt; AC'), ('3 ve 5, x kaç değer?', 'hep 5', 'sonsuz; tam sayı denirse 5')),
  'Eşitsizlik kesindir (&lt;): sınır değer üçgen oluşturmaz.',
  ('İki kenarı 9 ve 4 olan üçgende x tam sayı en çok kaç?', ['5 &lt; x &lt; 13'], '12'),
  ('A = 75°, B = 63° ise BC mi AC mi uzun?', ['75° &gt; 63°'], 'BC'),
  [('İki kenarı 8 ve 7 olan üçgende üçüncü kenar kaç tam sayı alır?', '13'),
   ('İkizkenar üçgenin kenarlarından ikisi 3 ve 7 ise çevresi kaçtır?', '17'),
   ('A = 60°, B = 70° olan üçgende en kısa kenar hangisidir?', 'AB')],
  ('2, 3, 5 üçgen olur mu?', 'Toplam eşit olunca üçgen düzleşir.', 'olur', 'olmaz')),
]
# ---------- Sen dene şekilleri ----------
from ciz import *
def tri(ab='', bc='', ac='', A='', Bm='', C='', abc=None, h=88):
    a, b, c = abc or (10, 8, 7)
    f = uc(kose(a, b, c), C=(a, 0), h=h)
    for u, v, m, t in (('A', 'B', ab, .5), ('B', 'C', bc, .5), ('A', 'C', ac, .5)):
        if m: f.s(u, v, m, t=t)
    if A: f.a('A', 'B', 'C', A, r=12)
    if Bm: f.a('B', 'A', 'C', Bm, r=14)
    if C: f.a('C', 'A', 'B', C, r=14)
    return f
def icte(ab='', ac='', bc='', not_=''):
    f = uc((4, 7), h=96).p('P', 4.6, 2.6, yon=20).l('A', 'P', 'B').l('P', 'C')
    for u, v, m in (('A', 'B', ab), ('A', 'C', ac), ('B', 'C', bc)):
        if m: f.s(u, v, m)
    if not_: f.y('A', not_, 90, 10)
    return f
def dort(sol='', sag='', alt='', A='', ABD='', C=''):
    f = F(h=104).p('A', 0, 0).p('B', 5, 4).p('C', 11, .5).p('D', 5, -4).l('A', 'B', 'C', 'D', 'A').l('B', 'D', renk=VURGU)
    if A: f.a('A', 'B', 'D', A, r=12)
    if ABD: f.a('B', 'A', 'D', ABD, r=12)
    if C: f.a('C', 'B', 'D', C, r=12)
    return f
SEKIL = {
 '1.1': tri(A='35°', Bm='85°', abc=(5.8, 10, 8.7)), '1.2': tri(ab='4', bc='8', ac='6', abc=(8, 6, 4)),
 '2.2': tri(ab='4', ac='10', bc='x', abc=(9, 10, 4)), '2.3': tri(ab='5', ac='8', bc='x', abc=(9, 8, 5)),
 '3.2': tri(ab='7', ac='7', bc='x', abc=(9, 7, 7)), '3.3': tri(ab='5', ac='9', bc='x', abc=(10, 9, 5)),
 '4.1': tri(ab='6', ac='8', bc='10', A='?', abc=(10, 8, 6)), '4.3': tri(ab='7', ac='24', bc='x', abc=(13, 10, 6)),
 '5.2': dort().s('A', 'B', '3').s('B', 'C', '6').s('C', 'D', '7').s('D', 'A', '8').y('B', 'x', 9, 40),
 '5.3': ortak(6, 7, 4, 5),
 '6.2': dort(), '6.3': dort(A='70°', ABD='60°', C='90°'),
 '7.1': icte(not_='çevre 24'), '7.3': icte('6', '8', '8'),
 '8.1': tri(ab='7', ac='8', bc='x', abc=(9, 8, 7)), '8.2': tri(A='75°', Bm='63°', abc=(9.7, 9, 6.8)),
}
SEK = [[SEKIL.get(f"{i}.{j}") for j in (1, 2, 3)] for i in range(1, len(B)+1)]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-aci-kenar-bagintilari-konu-ozeti', 'Açı–Kenar Bağıntıları',
    ['Büyük açı', 'Üçgen eşitsizliği', 'Tam sayı değerleri', 'Dar ve geniş açı', 'Ortak kenar', 'En uzun en kısa', 'İçteki nokta', 'Sık tuzaklar'], B, geometri=True)
