"""TYT Geometri konu özeti: Kenarortay (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'tyt-dogruda-acilar-konu-ozeti')); sys.dont_write_bytecode = True
from cizim import *
from ciz import *
S = sekiller(D)
med = lambda a, b, c: sqrt(2*b*b + 2*c*c - a*a)/2      # a kenarına ait kenarortay

# cevap denetimi (sayfa sayfa)
es(2*6+1*0, 12); es(18/2, 9); es(2*(2*(4*1)-1*0)*0+2*(3*4-2), 20); es(3*4-2, 4+6); es(2*(2*5-1), 18); es(5+6, 11)      # 1
es(2/3*18, 12); es(2*4+4, 12); es(2/3*15, 10); es(15/3, 5); es(2*(2*4-1), 3*4+2); es((2*4-1)*3, 21); es(9+12/2*0+6, 15) # 2
es(80/2, 40); es(2*(3*6+5), 46); es(2*17, 34); es(2*3+4, 4*3-2); es(2*(2*3+4), 20); es(64/4, 16)                          # 3
es(60/6, 10); es(14/2*6, 42); es(4*6, 24); es(36/3, 12); es(20*3, 60); es(48/6*2, 16)                                     # 4
es(med(10, 6, 8), 5); es(med(12, 7, 11), 7); es(2*9**2+14**2/2, 260); es(med(8, 7, 9), 7); es(2*med(10, 9, 13)**0, 2)     # 5
es(med(14, 11, 9)**2, 52); es(sqrt(2*(4**2 + 7**2/1)-2*4**2), sqrt(98)); es(2*(5**2)+2*(6**2)-2*0, 122)
es(18/2, 9); es(2*(2*5+1), 5*5-3); es((10+14+16)/2, 20); es(14/2, 7); es(3*4-1, 4+7); es(2*(3*4-1)*0+4*(4+7)/2, 22)      # 6
es(16/2, 8); es(sqrt(26**2-10**2), 24); es(2*7, 14); es(sqrt(6**2+8**2)/2, 5); es(2/3*(30/2), 10)                         # 7
es(1.5*10+3*3, 24); es(3*20, 60); es(2/3*18, 12); es(3*3+3*4, 21); es(36/6, 6); es(2/3*24, 16); es((2/3)**2*45, 20)       # 8
es(18/3, 6); es(med(12, 10, 10), 8); es(2/3*med(10, 13, 13), 8); es(med(16, 10, 10), 6); es(24/3, 8)                      # 9

A_, B_, C_ = (3, 7), (0, 0), (10, 0)
Ga = ((A_[0]+10)/3, A_[1]/3)
def temel(h=110):
    return F(h=h).p('A', A_).p('B', B_).p('C', C_).c('A', 'B', 'C')
def dortgen():                      # CDGE
    f = temel().p('D', ara(B_, C_)).p('E', ara(A_, C_), yon=40).p('G', Ga, yon=100)
    return f.l('A', 'D', renk=VURGU).l('B', 'E', renk=VURGU)
def paralel_mn():
    f = temel().p('D', ara(B_, C_)).p('G', Ga, yon=130).p('M', ara(B_, A_, 1/3), yon=150).p('N', ara(C_, A_, 1/3), yon=30)
    return f.l('A', 'D', renk=VURGU).l('M', 'N', renk=VURGU)
def ortaE():
    f = temel().p('D', ara(B_, C_)).p('E', ara(A_, ara(B_, C_)), yon=20)
    return f.l('A', 'D', renk=VURGU).l('B', 'E', renk=VURGU)

B = [
 sayfa(1, 'Kenarortay Nedir?', 'Bir köşeyi karşısındaki kenarın orta noktasına birleştiren doğru parçasına kenarortay denir. Her üçgenin üç kenarortayı vardır.',
  S(1, h=140) + ff('|BD| = |DC| ⇔ AD kenarortay'),
  'Karşı kenarın tek bir orta noktası vardır; köşeden oraya giden parça o kenarı iki eş parçaya ayırır.',
  ('AD kenarortay, |BD| = 2x + 1 ve |DC| = 3x − 4 ise |BC| kaçtır?', ['2x + 1 = 3x − 4, x = 5', '|BC| = 2 · 11'], '22'),
  ('AD kenarortay, |BC| = 3x + 2 ve |DC| = x + 5 ise |BC| kaçtır?', ['3x + 2 = 2x + 10, x = 8'], '26'),
  [('AD kenarortay, |BC| = 18 ise |BD| kaçtır?', '9'),
   ('AD kenarortay, |BD| = 3x − 2 ve |DC| = x + 6 ise |BC| kaçtır?', '20'),
   ('AD kenarortay, |AB| = 9, |BD| = 2x − 1, |BC| = 18. x kaçtır?', '5')],
  ('Kenarortay karşı kenara dik midir?', 'Kenarı yalnız orta noktasından keser; diklik şart değildir.', 'her zaman dik', 'orta noktadan geçer')),
 sayfa(2, 'Ağırlık Merkezi ve 2 : 1 Kuralı', 'Üç kenarortay tek noktada kesişir: ağırlık merkezi (G). G, her kenarortayı köşeden başlayarak 2 : 1 böler.',
  S(2, h=140) + ff('|AG| = 2 · |GD|', '|AD| = 3 · |GD|'),
  'G üçgenin denge noktasıdır. İki orta noktayı birleştiren parça kenarın yarısıdır; bu yüzden oluşan küçük ve büyük üçgenler 1 : 2 oranında benzer olur.',
  ('|AD| = 18 kenarortayında G ağırlık merkezi ise |AG| kaçtır?', [f"|AG| = {k(2, 3)} · 18"], '12'),
  ('BE kenarortay, |BG| = 4x − 2 ve |GE| = x + 2 ise |BE| kaçtır?', ['4x − 2 = 2x + 4, x = 3', '10 + 5'], '15'),
  [('G ağırlık merkezi, |GD| = 4 ise |AD| kaçtır?', '12'),
   ('AD kenarortay, |AD| = 15 ise |AG| kaçtır?', '10'),
   ('CF kenarortay, |CG| = 3x + 2 ve |GF| = 2x − 1 ise |CF| kaçtır?', '21')],
  ('Hangi parça iki kattır?', 'Uzun parça köşe tarafındadır.', '|GD| = 2|AG|', '|AG| = 2|GD|')),
 sayfa(3, 'Kenarortay Alanı İkiye Böler', 'Bir kenarortay üçgeni alanları eşit iki üçgene ayırır.',
  S(3, h=140) + ff('A(ABD) = A(ADC) = ½ · A(ABC)'),
  'İki küçük üçgenin yüksekliği aynıdır, tabanları da eşittir: |BD| = |DC|.',
  ('AD kenarortay, A(ABD) = 3x + 5 ve A(ADC) = 5x − 7 ise A(ABC) kaçtır?', ['3x + 5 = 5x − 7, x = 6', '2 · 23'], '46'),
  ('D, BC’nin; E, AD’nin orta noktası. A(ABC) = 48 ise A(ABE) kaçtır?', ['A(ABD) = 24', 'BE kenarortay: 24 : 2'], '12'),
  [('AD kenarortay, A(ABD) = 17 ise A(ABC) kaçtır?', '34'),
   ('AD kenarortay, A(ABD) = 2x + 4 ve A(ADC) = 4x − 2 ise A(ABC) kaçtır?', '20'),
   ('D, BC’nin; E, AD’nin orta noktası. A(ABC) = 64 ise A(CDE) kaçtır?', '16')],
  ('Köşeden çizilen her doğru alanı yarılar mı?', 'Yalnız karşı kenarın ortasına giden doğru eşit böler.', 'evet', 'yalnız kenarortay')),
 sayfa(4, 'Altı Eşit Alanlı Üçgen', 'Üç kenarortay üçgeni alanları eşit altı küçük üçgene ayırır.',
  S(4, h=150) + ff(f"her parça = {k('A(ABC)', 6)}", f"A(ABG) = {k('A(ABC)', 3)}"),
  'A(ABD) yarım alandır. G, AD’yi 2 : 1 böldüğü için A(BGD) onun üçte biridir: ½ · ⅓ = ⅙.',
  ('G ağırlık merkezi ve A(ABG) = 14 ise A(ABC) kaçtır?', ['ABG iki parçadır', '14 · 3'], '42'),
  ('D ve E, BC ile AC’nin orta noktaları. A(CDGE) = 20 ise A(ABC) kaçtır?', ['CDGE iki parçadır', '20 · 3'], '60'),
  [('G ağırlık merkezi, A(BGD) = 4 (D, BC’nin ortası) ise A(ABC) kaçtır?', '24'),
   ('A(ABC) = 36 ise A(BGC) kaçtır?', '12'),
   ('D ve E, BC ile AC’nin orta noktaları. A(ABC) = 48 ise A(CDGE) kaçtır?', '16')],
  ('A(BGC) kaçta kaçtır?', 'BGC iki küçük parçadan oluşur.', '⅙', '⅓')),
 sayfa(5, 'Kenarortay Uzunluğu', '|BC| = a, |AC| = b, |AB| = c ve a kenarına ait kenarortay mₐ olsun.',
  S(5, h=140) + ff(f"b² + c² = 2mₐ² + {k('a²', 2)}"),
  'Kenarortay uzadıkça iki yan kenarın kareleri toplamı da büyür. TYT’de formülü yerine yazabilmen yeter.',
  ('|AB| = 8, |AC| = 6, |BC| = 10 ise |AD| kenarortayı kaçtır?', ['100 = 2m² + 50', 'm² = 25'], '5'),
  ('|AB| = 11, |AC| = 7, |BC| = 12 ise |AD| kenarortayı kaçtır?', ['170 = 2m² + 72', 'm² = 49'], '7'),
  [('|AB| = 9, |AC| = 7, |BC| = 8 ise |AD| kenarortayı kaçtır?', '7'),
   ('|AD| = 6, |BC| = 10 (AD kenarortay) ise |AB|² + |AC|² kaçtır?', '122'),
   ('|AD| = 9, |BC| = 14 (AD kenarortay) ise |AB|² + |AC|² kaçtır?', '260')],
  ('Formülde ne karesi alınır?', 'Kareleri topla: b + c değil, b² + c².', '2mₐ + a/2', '2mₐ² + a²/2')),
 sayfa(6, 'Orta Taban', 'İki kenarın orta noktalarını birleştiren parçaya orta taban denir; üçüncü kenara paraleldir ve onun yarısıdır.',
  S(6, h=140) + ff('DE ∥ BC', f"|DE| = {k('|BC|', 2)}"),
  'ADE, ABC’nin kenarları yarıya inmiş kopyasıdır; bu yüzden DE yarım boyda ve BC ile aynı yöndedir.',
  ('D, E orta noktalar, |DE| = 2x + 1 ve |BC| = 5x − 3 ise |BC| kaçtır?', ['5x − 3 = 4x + 2, x = 5'], '22'),
  ('Kenarları 10, 14, 16 olan üçgenin orta noktaları birleştiriliyor. Oluşan üçgenin çevresi?', ['(10 + 14 + 16) : 2'], '20'),
  [('D, E; AB ve AC’nin orta noktaları, |BC| = 14 ise |DE| kaçtır?', '7'),
   ('D, E; AB ve AC’nin orta noktaları, |DE| = 3x − 1, |BC| = 2(x + 7). |DE| kaçtır?', '11'),
   ('Bir üçgenin orta tabanlarının oluşturduğu üçgenin çevresi 11 ise büyük üçgenin çevresi?', '22')],
  ('Orta taban hangi kenarın yarısıdır?', 'Orta noktaların bulunmadığı üçüncü kenarın yarısıdır.', '|AB| : 2', '|BC| : 2')),
 sayfa(7, 'Hipotenüs Kenarortayı (Hatırlatma)', 'Dik üçgende hipotenüse ait kenarortay, hipotenüsün yarısıdır.',
  S(7, h=140) + ff(f"A = 90° ⇒ |AD| = |BD| = |DC| = {k('|BC|', 2)}"),
  'Hipotenüsü çap alan çember A’dan geçer; D merkez olduğundan üç uzaklık yarıçaptır.',
  ('Hipotenüsü 16 m olan çatıda hipotenüsün ortasından dik köşeye uzaklık?', ['16 : 2'], '8 m'),
  ('A = 90°, AD kenarortay, |AD| = 13, |AB| = 10 ise |AC| kaçtır?', ['|BC| = 26', '|AC|² = 676 − 100'], '24'),
  [('A = 90°, AD kenarortay, |AD| = 7 ise |BC| kaçtır?', '14'),
   ('Dik kenarları 6 ve 8 olan üçgende hipotenüse ait kenarortay kaçtır?', '5'),
   ('A = 90°, |BC| = 30, G ağırlık merkezi ise |AG| kaçtır?', '10')],
  ('Yarı kuralı her kenarortaya uyar mı?', 'Yalnız hipotenüse ait olana uyar.', 'uyar', 'yalnız hipotenüse')),
 sayfa(8, 'Karma: Ağırlık Merkezi ve Alan', 'Uzunluk sorulursa 2 : 1 kuralını, alan sorulursa altı eş parçayı kullan.',
  S(8, h=140) + ff('|AG| : |GD| = 2 : 1', 'her parça ⅙'),
  'Aynı G noktası iki işi birden yapar: uzunlukları 2 : 1, alanı altı eşit parçaya ayırır.',
  ('AD, BE kenarortay; |AG| = 10, |GE| = 3 ise |AD| + |BE| kaçtır?', ['|AD| = 15, |BE| = 9'], '24'),
  ('G’den BC’ye çizilen paralel AB ve AC’yi M, N’de kesiyor. |BC| = 18 ise |MN|?', ['AMN, ABC’nin ⅔ ölçeği'], '12'),
  [('G ağırlık merkezi, A(ABG) = 12 ise A(ABC) kaçtır?', '36'),
   ('G’den BC’ye paralel çizilen [MN] için |BC| = 24 ise |MN| kaçtır?', '16'),
   ('G’den geçen MN ∥ BC ve A(ABC) = 45 ise A(AMN) kaçtır?', '20')],
  ('Uzunluk oranı alan oranı mıdır?', 'GD kısa parçadır ama A(BGD) = ⅙, A(ABG) = ⅓.', '2 : 1 her şeyde', 'alanda ⅙ ve ⅓')),
 sayfa(9, 'Sık Tuzaklar ve Karşılaştırma', 'Önce hangi doğrunun çizildiğine bak: kenarortay, açıortay ve yükseklik farklı iş yapar.',
  tablo(('Doğru', 'Karşı kenara nasıl gider?', 'Neyi eşit böler?'), ('Kenarortay', 'orta noktaya', 'kenarı ve alanı'),
        ('Açıortay', 'açıyı bölerek', 'köşe açısını'), ('Yükseklik', 'dik olarak', '—')),
  'Üçü de köşeden çıkar; ikizkenarda tabana ait olanları çakışır, genel üçgende ayrıdır.',
  ('G ağırlık merkezi, |AD| = 18 ise |GD| kaçtır?', ['18 : 3'], '6'),
  ('|AB| = |AC| = 10, |BC| = 12 ise |AD| kenarortayı kaçtır?', ['200 = 2m² + 72', 'm² = 64'], '8'),
  [('G ağırlık merkezi, |AD| = 24 ise |GD| kaçtır?', '8'),
   ('|AB| = |AC| = 10, |BC| = 16 ise |AD| kenarortayı kaçtır?', '6'),
   ('|AB| = |AC| = 13, |BC| = 10, G ağırlık merkezi ise |AG| kaçtır?', '8')],
  ('Açıortay karşı kenarı ortalar mı?', 'Yalnız ikizkenarda tepeden inen açıortay ortalar.', 'her zaman', 'genelde hayır')),
]
# ---------- Sen dene şekilleri ----------
from ciz import *
def kr(bd='', dc='', ab='', ac='', ad='', h=88):
    f = temel(h).p('D', ara(B_, C_)).l('A', 'D', renk=VURGU)
    for u, v, m in (('B', 'D', bd), ('D', 'C', dc), ('A', 'B', ab), ('A', 'C', ac), ('A', 'D', ad)):
        if m: f.s(u, v, m)
    return f
def g_(h=92, ad_=True):
    f = temel(h).p('D', ara(B_, C_)).p('G', Ga, yon=40)
    return f.l('A', 'D', renk=VURGU)
def dik(h=92):
    f = F(h=h).p('A', 0, 0).p('B', 0, 6).p('C', 8, 0).c('A', 'B', 'C').d('A', 'B', 'C').p('D', 4, 3, yon=40)
    return f.l('A', 'D', renk=VURGU)
def ot(de='', bc=''):
    f = temel(88).p('D', ara(A_, B_), yon=160).p('E', ara(A_, C_), yon=30).l('D', 'E', renk=VURGU)
    if de: f.y('D', de, 62, -9)
    if bc: f.s('B', 'C', bc)
    return f
def ikz(yan_, bc, g=False):
    f = F(h=96).p('A', 5, 9).p('B', 0, 0).p('C', 10, 0).c('A', 'B', 'C').p('D', 5, 0).l('A', 'D', renk=VURGU)
    f.s('A', 'B', yan_).s('B', 'C', bc, t=.27)
    if g: f.p('G', 5, 3, yon=20)
    return f
SEKIL = {
 '1.1': kr(bd='?'), '1.2': kr('3x−2', 'x+6'),
 '2.1': g_().s('G', 'D', '4').y('A', 'AD = ?', 60, 8),
 '2.3': temel(92).p('F', ara(A_, B_), yon=160).p('G', Ga, yon=100).l('C', 'F', renk=VURGU).s('C', 'G', '3x+2').s('G', 'F', '2x−1'),
 '3.1': kr(),
 '3.3': temel().p('D', ara(B_, C_)).p('E', ara(A_, ara(B_, C_)), yon=160).l('A', 'D', renk=VURGU).l('C', 'E', renk=VURGU),
 '4.1': g_().l('B', 'G'),
 '4.2': temel(92).p('G', Ga, yon=90).l('B', 'G', 'C', renk=VURGU),
 '4.3': dortgen(),
 '5.1': kr(ab='9', ac='7', ad='?').s('B', 'C', 'BC = 8', t=.84),
 '5.2': kr(ad='6').s('B', 'C', 'BC = 10', t=.84),
 '6.1': ot('?', '14'), '6.2': ot('3x−1', '2(x+7)'),
 '7.1': dik().s('A', 'D', '7'), '7.3': dik().p('G', 8/3, 2, gizli=True).y('G', 'G', -9, -4).s('B', 'C', '30'),
 '8.1': g_().l('B', 'G'),
 '8.2': paralel_mn(), '8.3': paralel_mn(),
 '9.2': ikz('10', '16'), '9.3': ikz('13', '10', g=True),
}
SEK = [[SEKIL.get(f"{i}.{j}") for j in (1, 2, 3)] for i in range(1, len(B)+1)]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-kenarortay-konu-ozeti', 'Kenarortay',
    ['Kenarortay', 'Ağırlık merkezi', 'Alan', 'Altı eş alan', 'Uzunluk', 'Orta taban', 'Hipotenüs', 'Karma', 'Tuzaklar'], B, geometri=True)
