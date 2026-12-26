"""TYT Geometri konu özeti: Özel Üçgenler (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'tyt-dogruda-acilar-konu-ozeti')); sys.dont_write_bytecode = True
from cizim import *
S = sekiller(D)
r3 = sqrt(3)
h_ = lambda a, x: sqrt(a*a - x*x)
esk = lambda a: a*a*r3/4

# cevap denetimi
es(18/2, 9); es(10+10+14, 34); es(90-80/2, 50); es(2*5+4, 3*5-1); es(2*(2*5+4), 28)
es((36-30) + 0, 6); es(h_(13, 5), 12); es(13+13+10, 36); es(13+5+12, 30)
es(h_(10, 6), 8); es(10*h_(13, 5)/2, 60); es(h_(5, 4), 3); es(sqrt(12**2+9**2), 15); es(h_((32-12)/2, 6), 8)
es(12*8/10, 9.6); es(4*6/5, 4.8); es(4.8-1.8, 3); es(8-3, 5); es(10*12/13, 120/13); es(15*12/2, 90)
es(8*r3/2, 4*r3); es(6*r3*2/r3, 12); es(10*r3/2, 5*r3); es(9*2/r3, 6*r3); es(3*(3*r3*2/r3), 18)
es(esk(6), 9*r3); es(6*2/r3, 4*r3); es(esk(4*r3), 12*r3); es(esk(4), 4*r3); es(esk(10), 25*r3); es(esk(6), 9*r3)
es(12*r3/2-2*r3-3*r3, r3); es(esk(9*2/r3), 27*r3); es(10-3-4, 3); es(8*r3/2, 4*r3); es((r3+2*r3+3*r3)*2/r3, 12); es(esk(12), 36*r3)
es(8/2, 4); es(6*r3, sqrt(6*6+6*6+36)); es(6/2, 3); es((12/2)*2/r3, 4*r3); es(4*4*(r3/2)/2, 4*r3)
es(3*r3+h_(5, 3), 3*r3+4); es(esk(12)-esk(6), 27*r3); es(8*r3/2+h_(5, 4), 4*r3+3); es(8*r3/2-h_(5, 4), 4*r3-3); es(h_(13, 5)+10*r3/2, 12+5*r3)
es(13*0+h_(13, 5)*10/2, 60); es(esk(8), 16*r3); es(sqrt(9*r3*4/r3)*r3, 6*r3)

B = [
 sayfa(1, 'İkizkenarda Çakışan Doğrular', 'İkizkenar üçgende tepeden tabana inen yükseklik aynı zamanda kenarortay ve açıortaydır.',
  S(1, h=150) + ff('|AB| = |AC| ve AD ⊥ BC ⇒ |BD| = |DC|'),
  'Yükseklik ikizkenarı birbirinin aynası olan iki eş dik üçgene ayırır.',
  ('|AB| = |AC|, AD ⊥ BC ve |BC| = 18 m ise |BD| kaçtır?', ['18 : 2'], '9 m'),
  ('|AB| = |AC| = 10, AD ⊥ BC, |BD| = 7 ise çevre kaçtır?', ['|BC| = 14, çevre 10 + 10 + 14'], '34'),
  [('Tepe açısı 80° olan ikizkenarda AD ⊥ BC ise BAD kaçtır?', '40°'),
   ('AD ⊥ BC, |BD| = 2x + 4, |DC| = 3x − 1 ve |AB| = |AC| ise |BC| kaçtır?', '28'),
   ('|AB| = |AC|, AD ⊥ BC. ABC’nin çevresi 36, ABD’nin çevresi 30 ise |AD| kaçtır?', '12')],
  ('Yan kenara inen yükseklik karşı kenarı ortalar mı?', 'Çakışma yalnız tabana ait doğrular içindir.', 'ortalar', 'ortalamaz')),
 sayfa(2, 'İkizkenarda Pisagor', 'Yan kenar a, taban 2x ise tabana ait yükseklik h² = a² − x² ile bulunur.',
  S(2, h=150) + ff('a² = x² + h²'),
  'Yükseklik tabanı ortalar; tabanın yarısı, h ve yan kenar bir dik üçgen kurar.',
  ('Yan kenarları 10, tabanı 12 olan ikizkenarın yüksekliği kaçtır?', ['x = 6, h = √(100 − 36)'], '8'),
  ('Yan kenarları 13, tabanı 10 olan ikizkenarın alanı kaçtır?', ['x = 5, h = 12', f"Alan = {k('10 · 12', 2)}"], '60'),
  [('Yan kenarları 5, tabanı 8 olan ikizkenarın yüksekliği kaçtır?', '3'),
   ('Tabanı 18, yüksekliği 12 olan ikizkenarın yan kenarı kaçtır?', '15'),
   ('Çevresi 32, tabanı 12 olan ikizkenarın tabana ait yüksekliği kaçtır?', '8')],
  ('Yan kenar 10, taban 12 ise h²?', 'Pisagor’da tabanın yarısı kullanılır.', '10² − 12²', '10² − 6²')),
 sayfa(3, 'Taban Noktasından Dikmeler', 'İkizkenarda taban üzerindeki P’den yan kenarlara inen dikmelerin toplamı, yan kenara ait yüksekliğe eşittir.',
  S(3, h=150) + ff('|PE| + |PF| = |BG|'),
  'ABP ve APC alanlarını topla: yan kenar ortak olduğundan |PE| + |PF| = |BG| çıkar.',
  ('|AB| = |AC| = 10, |BC| = 12, P ∈ BC ise |PE| + |PF| kaçtır?', ['h = 8, alan 48', '10 · h′ = 96'], '9,6'),
  ('|AB| = |AC| = 5, |BC| = 6, P ∈ BC, |PE| = 1,8 ise |PF| kaçtır?', ['Yan yükseklik 4,8', '4,8 − 1,8'], '3'),
  [('Yan kenara ait yükseklik 8, |PE| = 3 ise |PF| kaçtır?', '5'),
   ('Kenarları 13, 13, 10 olan üçgende P tabandaysa |PE| + |PF| kaçtır?', k(120, 13)),
   ('P tabanda, |PE| + |PF| = 12 ve yan kenar 15 ise alan kaçtır?', '90')],
  ('P üçgenin içinde herhangi bir nokta olursa toplam aynı kalır mı?', 'P’nin tabanda olması şarttır.', 'kalır', 'değişir')),
 sayfa(4, 'Eşkenar Üçgenin Yüksekliği', 'Kenarı a olan eşkenar üçgenin yüksekliği aynı zamanda kenarortay ve açıortaydır.',
  S(4, h=150) + ff(f"h = {k('a√3', 2)}"),
  'Yükseklik tabanı ikiye böler: (a/2)² + h² = a², buradan h² = 3a²/4.',
  ('Kenarı 8 olan eşkenar üçgenin yüksekliği kaçtır?', [f"h = {k('8√3', 2)}"], '4√3'),
  ('Yüksekliği 6√3 olan eşkenar üçgenin kenarı kaçtır?', [f"{k('a√3', 2)} = 6√3"], '12'),
  [('Kenarı 10 olan eşkenar üçgenin yüksekliği kaçtır?', '5√3'), ('Yüksekliği 9 olan eşkenar üçgenin kenarı kaçtır?', '6√3'),
   ('Yüksekliği 3√3 olan eşkenar üçgenin çevresi kaçtır?', '18')],
  ('Kenarı a olan eşkenarın yüksekliği?', '“Kenar × √3 ÷ 2” diye hatırla.', 'a√3', 'a√3 / 2')),
 sayfa(5, 'Eşkenar Üçgenin Alanı', 'Kenarı a olan eşkenar üçgenin alanı a²√3 / 4’tür.',
  S(5, h=150) + ff(f"A = {k('a²√3', 4)}"),
  'Alan = ½ · taban · yükseklik = ½ · a · (a√3 / 2).',
  ('Kenarı 6 olan eşkenar üçgenin alanı kaçtır?', [k('36√3', 4)], '9√3'),
  ('Yüksekliği 6 olan eşkenar üçgenin alanı kaçtır?', ['a = 4√3, a² = 48', k('48√3', 4)], '12√3'),
  [('Kenarı 4 olan eşkenar üçgenin alanı kaçtır?', '4√3'), ('Alanı 25√3 olan eşkenar üçgenin kenarı kaçtır?', '10'),
   ('Çevresi 18 olan eşkenar üçgenin alanı kaçtır?', '9√3')],
  ('a = 6 ise alan?', 'Kenarın karesini al; √3 sonuçta kalır.', '9', '9√3')),
 sayfa(6, 'Viviani: Eşkenarda Dikmeler Toplamı', 'Eşkenar üçgenin içindeki bir noktadan kenarlara inen dikmelerin toplamı yüksekliğe eşittir.',
  S(6, h=155) + ff(f"d₁ + d₂ + d₃ = h = {k('a√3', 2)}"),
  'P’yi köşelere birleştir: üç üçgenin alanları toplamı büyük üçgenin alanıdır; a ortak olduğundan yalnız yükseklikler kalır.',
  ('Kenarı 12 olan eşkenarda uzaklıklar 2√3, 3√3 ve x ise x kaçtır?', ['h = 6√3', 'x = 6√3 − 5√3'], '√3'),
  ('İçteki noktanın kenarlara uzaklıkları toplamı 9 ise alan kaçtır?', ['h = 9, a = 6√3'], '27√3'),
  [('h = 10, iki uzaklık 3 ve 4 ise üçüncüsü kaçtır?', '3'), ('Kenarı 8 olan eşkenarda uzaklıklar toplamı kaçtır?', '4√3'),
   ('Uzaklıklar √3, 2√3, 3√3 ise eşkenar üçgenin alanı kaçtır?', '36√3')],
  ('Üç uzaklığın toplamı neye eşit?', 'Toplam kenar değil yüksekliktir.', 'kenara', 'yüksekliğe')),
 sayfa(7, '30° - 30° - 120° Üçgeni', 'Yan kenarları a, tepe açısı 120° olan ikizkenarda taban a√3, tepeden inen yükseklik a/2’dir.',
  S(7, h=140) + ff('taban = a√3', f"h = {k('a', 2)}"),
  'Yükseklik 120°’yi 60° + 60° böler; iki tane 30-60-90 üçgeni oluşur.',
  ('Yan kenarları 8, tepe açısı 120° ise taban ve yükseklik kaçtır?', ['taban 8√3, h = 8 : 2'], '8√3 ve 4'),
  ('6 cm’lik yelkovan 20 dakikada döner. Başlangıç ve bitiş uçları arası kaç cm’dir?', ['20 dk = 120°', '6 · √3'], '6√3 cm'),
  [('Yan kenarları 6 olan 30-30-120 üçgeninde tabana ait yükseklik kaçtır?', '3'),
   ('Tabanı 12 olan 30-30-120 üçgeninin yan kenarı kaçtır?', '4√3'),
   ('Yan kenarları 4, tepe açısı 120° olan üçgenin alanı kaçtır?', '4√3')],
  ('120° tepeli ikizkenarda yükseklik?', 'a√3/2 tabanın yarısıdır, yükseklik küçük kenardır.', 'a√3 / 2', 'a / 2')),
 sayfa(8, 'Karma: Eşkenar ve İkizkenar Birleşimi', 'Ortak tabanlı iki üçgende yükseklikler aynı doğru üzerindedir; parçaları ayrı bul, sonra topla ya da çıkar.',
  S(8, h=160) + ff('eşkenar: a√3/2', 'ikizkenar: Pisagor'),
  'İki üçgen de ortak tabanın orta noktasından geçen doğruya göre simetriktir; bu doğru ikisinde de yüksekliktir.',
  ('ABC eşkenar, |BC| = 6; |DB| = |DC| = 5, A ve D zıt tarafta ise |AD| kaçtır?', ['|AM| = 3√3, |DM| = 4'], '3√3 + 4'),
  ('Kenarı 12 olan eşkenar ABC’de DE ∥ BC, |DE| = 6 ise BCED yamuğunun alanı kaçtır?', ['36√3 − 9√3'], '27√3'),
  [('ABC eşkenar, |BC| = 8; |DB| = |DC| = 5, A ve D zıt tarafta ise |AD| kaçtır?', '4√3 + 3'),
   ('Aynı üçgenlerde D, ABC’nin içinde (A ile aynı tarafta) ise |AD| kaçtır?', '4√3 − 3'),
   ('|AB| = |AC| = 13, |BC| = 10; BCD eşkenar, A ve D zıt tarafta ise |AD| kaçtır?', '12 + 5√3')],
  ('İki yükseklik her zaman toplanır mı?', 'Köşeler aynı taraftaysa fark alınır.', 'hep toplanır', 'konuma bağlı')),
 sayfa(9, 'Sık Tuzaklar ve Karşılaştırma', 'Önce tabanı ve ona ait yüksekliği belirle, sonra alan = ½ · taban · yükseklik.',
  tablo(('Üçgen', 'Yükseklik', 'Alan'), ('İkizkenar (yan a, taban 2x)', '√(a² − x²)', 'x · h'), ('Eşkenar (kenar a)', 'a√3 / 2', 'a²√3 / 4'),
        ('30-30-120 (yan a)', 'a / 2', 'a²√3 / 4')),
  'Kenarı a olan eşkenar ile 30-30-120 üçgeninin alanları aynıdır (sin 60° = sin 120°); tabanları ve yükseklikleri farklıdır.',
  ('Yan kenar 10, taban 12: tabana ve yan kenara ait yükseklikler kaçtır?', ['h = 8, alan 48', '10 · h′ = 96'], '8 ve 9,6'),
  ('Kenarı 6 eşkenar ile yan kenarı 6 olan 30-30-120’nin yükseklik ve alanlarını karşılaştır.', ['h: 3√3 ve 3; alan: 9√3 ve 9√3'], 'alanlar eşit, yükseklikler farklı'),
  [('Yan kenarı 13, tabanı 10 olan ikizkenarın alanı kaçtır?', '60'), ('Kenarı 8 olan eşkenar üçgenin alanı kaçtır?', '16√3'),
   ('Alanı 9√3 olan 30-30-120 üçgeninin tabanı kaçtır?', '6√3')],
  ('Her üçgende h = a√3/2 yazılır mı?', 'Bu formül yalnız eşkenar üçgen içindir.', 'yazılır', 'yalnız eşkenarda')),
]
# ---------- Sen dene şekilleri ----------
from ciz import *
def ikiz(taban, yuk, **k):
    k.setdefault('h', 90)
    f = uc((taban/2, yuk), C=(taban, 0), **k).p('D', taban/2, 0).l('A', 'D', kesik=True).d('D', 'A', 'C').e('A', 'B').e('A', 'C')
    return f
def t80():
    return ikiz(10, 6).a('A', 'B', 'D', '?', r=15).y('A', 'A açısı 80°', 62, 4)
def bd():
    return ikiz(10, 8).s('B', 'D', '2x+4', taraf=1).s('D', 'C', '3x−1', taraf=1)
def cev():
    return ikiz(10, 12, h=96).y('D', '?', 9, -22).y('A', 'Ç(ABC) = 36', 78, 14).y('A', 'Ç(ABD) = 30', 78, 30)
def dikme(mp='', mf='', mg='', not_='', mt=''):
    A = kose(10, 9, 9); P = (3.3, 0)
    f = uc(A, h=124).p('P', P).p('E', ayak(P, (0, 0), A), yon=150).p('F', ayak(P, (10, 0), A), yon=30)
    f.l('P', 'E', renk=VURGU).l('P', 'F', renk=VURGU)
    if mg:
        f.p('G', ayak((0, 0), (10, 0), A), yon=30).l('B', 'G', kesik=True)
    if mp: f.y('E', mp, 17, -6)
    if mf: f.y('F', mf, -4, 20)
    if not_: f.y('A', not_, 92, 16)
    if mt: f.y('A', mt, -84, 16)
    return f
def esk(h_etiket='', ma='', ic='', not_=''):
    f = uc((5, 8.66), h=86)
    f.p('H', 5, 0)
    if h_etiket:
        f.l('A', 'H', kesik=True).d('H', 'A', 'C').y('H', h_etiket, 14, -12)
    if ma: f.s('A', 'B', ma)
    if ic: f.y('H', ic, 0, -20)
    if not_: f.y('A', not_, 76, 20)
    return f
def viv(m1, m2, m3, not_=''):
    f = uc((5, 8.66), h=132).p('P', 4.6, 3.1, gizli=True)
    A = (5, 8.66); P = (4.6, 3.1)
    f.p('_1', ayak(P, (0, 0), A)).p('_2', ayak(P, (10, 0), A)).p('_3', (4.6, 0))
    f.l('P', '_1', renk=VURGU).l('P', '_2', renk=VURGU).l('P', '_3', renk=VURGU)
    if m1: f.y('P', m1, -7, -14).y('P', m2, 16, -18 if len(m2) > 1 else -13).y('P', m3, 13, 14)
    if not_: f.y('A', not_, 82, 20)
    return f
def t120(m_yan='', m_taban='', m_h=''):
    f = uc((10, 5.77), C=(20, 0))
    f.p('D', 10, 0).l('A', 'D', kesik=True).d('D', 'A', 'C').a('B', 'A', 'C', '30°', r=20).a('C', 'A', 'B', '30°', r=20)
    if m_yan: f.s('A', 'B', m_yan)
    if m_taban: f.s('B', 'C', m_taban, t=.66)
    if m_h: f.y('D', m_h, 9, -12)
    return f
def karma(taban, ust, alt, ic=False, mb='', md='', mab=''):
    a = taban/2
    f = F(h=116).p('A', a, ust).p('B', 0, 0).p('C', taban, 0).p('D', a, alt if ic else -alt, yon=270)
    f.c('A', 'B', 'C').l('B', 'D', 'C').l('A', 'D', kesik=True)
    if mb: f.s('B', 'C', mb, t=.28, taraf=1)
    if md: f.s('D', 'C', md)
    if mab: f.s('A', 'B', mab)
    return f

SEK = [
 [t80(), bd(), cev()],
 [ikiz(8, 3).s('A', 'B', '5').s('B', 'C', 'BC = 8', t=.76).y('D', '?', 9, -10), ikiz(18, 12).s('A', 'C', '?').y('D', '12', 10, -24).s('B', 'C', 'BC = 18', t=.78),
  ikiz(12, 8).y('D', '?', 9, -20).s('B', 'C', 'BC = 12', t=.78).y('A', 'çevre 32', 66, 18)],
 [dikme('3', '?', mg=True, not_='|BG| = 8'), dikme(not_='13, 13, 10').y('P', 'PE + PF = ?', 0, 16), dikme(not_='PE + PF = 12', mt='yan kenar 15')],
 [esk('?', '10'), esk('9', '?'), esk('3√3', not_='çevre = ?')],
 [esk(ma='4'), esk(ma='?', not_='alan 25√3'), esk(not_='çevre 18')],
 [viv('3', '4', '?', 'h = 10'), viv('', '', '', 'd₁+d₂+d₃ = ?').s('A', 'B', '8'), viv('√3', '2√3', '3√3', 'alan = ?')],
 [t120(m_yan='6', m_h='?'), t120(m_yan='?', m_taban='BC = 12'), t120(m_yan='4').y('D', 'alan = ?', 56, 14)],
 [karma(8, 6.93, 3, mb='8', md='5'), karma(8, 6.93, 3, ic=True, mb='8', md='5'), karma(10, 12, 8.66, mb='10', mab='13')],
 [ikiz(10, 12, h=96).s('A', 'B', '13').s('B', 'C', 'BC = 10', t=.78), esk(ma='8'), t120(m_taban='BC = ?').y('D', 'alan 9√3', 0, 26)],
]
# Şekil yalnız metinden anlaşılmayan sorularda
TUT = '3.1 3.2 3.3 8.1 8.2 8.3'.split()
SEK = [[f if f'{i}.{j}' in TUT else None for j, f in enumerate(u, 1)] for i, u in enumerate(SEK, 1)]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-ozel-ucgenler-konu-ozeti', 'Özel Üçgenler',
    ['İkizkenar', 'İkizkenarda Pisagor', 'Dikmeler', 'Eşkenar yükseklik ve alan', 'Viviani', '30-30-120', 'Karma', 'Sık tuzaklar'], B, geometri=True)
