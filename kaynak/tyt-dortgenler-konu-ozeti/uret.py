"""TYT Geometri konu özeti: Dörtgenler (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'tyt-dogruda-acilar-konu-ozeti')); sys.dont_write_bytecode = True
from cizim import *
from ciz import *
S = sekiller(D)
renk = lambda s: s.replace('#1e3fd8', '#1f40d9')
R_ = lambda no, j=0, h=165, w=560: renk(S(no, j, h, w))
E = lambda no, j, m='', h=150: renk(S(no, j, h, 300)) + f'<div>{m}</div>'
iki = lambda no: f'<div style="display:flex;gap:14px;justify-content:center;align-items:center">{R_(no, 0, 140, 260)}{R_(no, 1, 140, 260)}</div>'

from math import acos

es(360-(90+80+110), 80); es(4*36, 144); es(8*11/2, 44); es(100+121-25, 14**2)
es((8+14)/2, 11); es((5+11)*4/2, 32); es(sqrt(100-36), 8); es((4+16)*8/2, 80)
es(16*4/(12+4), 4); es(36/4, 9); es(1+9+2*3, 16)
es(180-70, 110); es(6+8+9, 23); es(2*(7+4), 22)
es(12*5, 60); es(2*(8+11), 38); es(15*6/10, 9)
es(8*10/2, 40); es(16*12/2, 96); es((5+16)*24/2, 252)
es(sqrt(36+64), 10); es(9+25-16, 18); es(8*12/2, 48); es(10*6, 60); es((6+10)/2, 8)

def dg(*P, kos=True, ad='ABCD', h=92):
    f = F(h=h)
    for n, p in zip(ad, P):
        f.p(n, p)
    f.c(*ad)
    if kos:
        f.l(ad[0], ad[2], renk=VURGU).l(ad[1], ad[3], renk=VURGU)
    return f
def ic(f, x, y, m):
    n = f'_m{len(f.pt)}'
    return f.p(n, x, y).y(n, m)
def dikk(p=4, q=4, r=6, s=4):
    return dg((-p, 0), (0, -q), (r, 0), (0, s)).p('_O', 0, 0).d('_O', 'C', 'D')
def yam(a=6, c=12, h=5, ikz=True):
    x = (c-a)/2 if ikz else (c-a)*.35
    return dg((0, 0), (c, 0), (x+a, h), (x, h), kos=False)
def yk(a=6, c=10, h=6):
    """ABCD yamuk, AB alt taban."""
    f = dg((0, 0), (c, 0), (2+a, h), (2, h))
    return f.p('O', kesis((0, 0), yon_((0, 0), (2+a, h)), (c, 0), yon_((c, 0), (2, h))), yon=180)
def pk(kos=False, a=10, b=6, aci=65, h=92):
    d = pol((0, 0), aci, b)
    return dg((0, 0), (a, 0), (d[0]+a, d[1]), d, kos=kos, h=h)
def yukseklik(a, b, aci=60):
    f = pk(a=a, b=b, aci=aci); d = pol((0, 0), aci, b)
    return f.p('H', d[0], 0).l('D', 'H', kesik=True).d('H', 'D', 'B')
def ekd(p, q, h=100):
    return dg((-p, 0), (0, -q), (p, 0), (0, q), h=h).p('_O', 0, 0).d('_O', 'C', 'D')
def delt(yarim, ust, alt, h=112):
    return dg((0, ust), (-yarim, 0), (0, -alt), (yarim, 0), h=h).p('K', 0, 0, yon=225).d('K', 'D', 'A')
def dd(a, b, kos=True, h=92):
    return dg((0, 0), (a, 0), (a, b), (0, b), kos=kos, h=h)

SEKIL = {
 '1.1': dg((0, 0), (10, 0), (8.6, 7), (1, 6), kos=False).a('A', 'B', 'D', '80°').a('B', 'C', 'A', '90°').a('D', 'A', 'C', '110°').a('C', 'D', 'B', 'x'),
 '1.2': dikk(4, 4, 7, 4).s('A', 'C', '11', taraf=1, t=.72).s('B', 'D', '8', taraf=1, t=.27), '1.3': dg((-sqrt(91), 0), (0, -3), (4, 0), (0, sqrt(105)), h=110).p('_O', 0, 0).d('_O', 'C', 'D').s('A', 'B', '10').s('B', 'C', '5').s('C', 'D', '11').s('D', 'A', 'x'),
 '2.1': yam(8, 14).p('M', ara((0, 0), (3, 5))).p('N', ara((14, 0), (11, 5))).l('M', 'N', renk=VURGU).s('D', 'C', '8').s('A', 'B', '14').s('M', 'N', '?', taraf=1),
 '2.2': yam(5, 11, 4, False).p('H', 2.1, 0).l('D', 'H', kesik=True).d('H', 'D', 'B').s('D', 'C', '5').s('A', 'B', '11').y('H', '4', 8, -18),
 '2.3': yam(4, 16, 8).s('D', 'C', '4').s('A', 'B', '16').s('B', 'C', '10').s('A', 'D', '10'),
 '3.1': yk(4, 12).s('D', 'C', '4').s('A', 'B', '12').s('O', 'D', '?'),
 '3.2': ic(ic(ic(yk(6, 9), 5, 4.9, '4'), 2.4, 2.9, '6'), 5.2, 1.1, '?'),
 '3.3': ic(ic(yk(4, 12, 7), 4, 6, '1'), 5, 1.1, '9'),
 '4.1': pk(aci=70).a('A', 'B', 'D', '70°').a('B', 'C', 'A', '?'),
 '4.2': pk(True, a=9, b=10.9, aci=73, h=112).p('O', ara((0, 0), (12.19, 10.42)), yon=90).s('A', 'B', '9').s('A', 'C', '16', t=.77).s('B', 'D', '12', t=.23),
 '4.3': dg((0, 0), (7, 0), (9, 3.464), (2, 3.464), kos=False).p('E', 6, 3.464, yon=90).l('A', 'E', renk=VURGU).s('D', 'E', '4').s('E', 'C', '3'),
 '5.1': yukseklik(12, 6).s('A', 'B', '12').y('H', '5', 8, -20),
 '5.2': ic(ic(pk().p('P', 6.5, 2.3, yon=180).l('A', 'P', 'B').l('D', 'P', 'C'), 6.6, .9, '8'), 6.4, 4.25, '11'),
 '5.3': yukseklik(15, 10, 37).s('A', 'B', '15').s('B', 'C', '10').y('H', '6', 8, -18).p('G', 9.6, 7.2, yon=90).l('D', 'G', kesik=True).l('B', 'G', kesik=True, renk=VURGU).d('G', 'A', 'B').s('B', 'G', '?', t=.6),
 '6.1': ekd(5, 4).s('A', 'C', '10', taraf=1, t=.27).s('B', 'D', '8', taraf=1, t=.72), '6.2': ekd(6, 8).s('A', 'B', '10').s('B', 'D', '16', taraf=1, t=.72),
 '6.3': delt(12, 5, 16).s('A', 'B', '13').s('B', 'C', '20').s('A', 'K', '5'),
 '7.1': dd(8, 6, False).l('A', 'C', renk=VURGU).s('A', 'B', '8').s('B', 'C', '6').s('A', 'C', 'x'),
 '7.2': dd(6, 6, False).l('A', 'C', renk=VURGU).s('A', 'C', 'x'),
 '7.3': dd(2+sqrt(11), sqrt(5)+sqrt(14), False, h=112).p('P', 2, sqrt(5), yon=180).l('A', 'P', 'C', renk=VURGU).l('B', 'P', 'D').s('A', 'P', '3', t=.55).s('B', 'P', '4').s('C', 'P', '5').s('D', 'P', '?'),
 '8.1': yam(6, 10).p('M', 1, 2.5).p('N', 9, 2.5).l('M', 'N', renk=VURGU).s('D', 'C', '6').s('A', 'B', '10').s('M', 'N', '?', taraf=1),
 '8.2': yukseklik(10, 7).s('A', 'B', '10').s('B', 'C', '7').y('H', '6', 8, -20),
 '8.3': ekd(6, 4).s('A', 'C', '12', taraf=1, t=.27).s('B', 'D', '8', taraf=1, t=.72),
}

B = [
 sayfa(1, 'Açı ve Köşegen', 'Dörtgenin iç açıları toplamı 360°’dir. Köşegenler dikse karşılıklı kenarların kareleri toplamı eşittir.',
  R_(1) + ff('a² + c² = b² + d²', f"Alan = {k('e · f', 2)}") + '<div style="font-size:12px">Bu iki bağıntı yalnız köşegenler <b>dikse</b> geçerlidir.</div>',
  'Köşegen dörtgeni iki üçgene ayırır: 180° + 180° = 360°.',
  (E(1, 1, 'x kaç derece?'), ['360° − (112° + 74° + 96°)'], '78°'),
  (E(1, 2, 'Köşegenler dik, x = ?'), ['6² + 3² = 5² + x²'], '2√5'),
  [('Dörtgenin üç açısı 80°, 90°, 110° ise dördüncüsü?', '80°'),
   ('Köşegenleri dik ve 8 ile 11 olan dörtgenin alanı?', '44'),
   ('Köşegenler dik; kenarlar sırayla 10, 5, 11, x. x = ?', '14')],
  ('Her dörtgende alan e · f / 2 mi?', 'Bu formül için köşegenler dik olmalı.', 'her dörtgende', 'yalnız dik köşegende')),
 sayfa(2, 'Yamuk', 'İki kenarı paralel olan dörtgene yamuk denir. Orta taban, iki tabanın ortalamasıdır.',
  R_(2) + ff(f"m = {k('a + c', 2)}", f"Alan = {k('(a + c) · h', 2)}") + '<div style="font-size:12px">İkizkenar yamukta iki dikme indir: uçlarda <b>(c − a) / 2</b> kalır.</div>',
  'Yamuğun yanına ters çevrilmiş eşini koyarsan tabanı a + c olan paralelkenar oluşur.',
  (E(2, 1, 'x kaç birim?'), ['(x + 15) / 2 = 11'], '7'),
  (E(2, 2, 'İkizkenar yamuğun alanı?'), ['(14 − 6) / 2 = 4, h = 3', '(6 + 14) · 3 / 2'], '30'),
  [('Tabanları 8 ve 14 olan yamuğun orta tabanı?', '11'),
   ('Tabanları 5 ve 11, yüksekliği 4 olan yamuğun alanı?', '32'),
   ('Tabanları 4 ve 16, yan kenarları 10 olan ikizkenar yamuğun alanı?', '80')],
  ('Alan (a + c) · h mi?', 'O, iki yamuğun alanıdır.', '(a + c) · h', '(a + c) · h / 2')),
 sayfa(3, 'Yamukta Köşegenler', 'Köşegenler yamuğu dört üçgene ayırır: yan alanlar eşittir, üst ve alt üçgen benzerdir.',
  R_(3) + ff('S² = S₁ · S₂', f"{k('OC', 'OA')} = {k('a', 'c')}") + '<div style="font-size:12px">a üst taban, c alt taban; benzerlik oranı a / c.</div>',
  'ABD ile ABC aynı tabanlı, aynı yüksekliklidir; ortak parçayı çıkarınca yan alanlar eşit kalır.',
  (E(3, 1, '|AC| = 10 ise |OC| = ?'), ['OC / OA = 6 / 9 = 2 / 3', '10 · 2 / 5'], '4'),
  (E(3, 2, 'Yamuğun alanı?'), ['S² = 4 · 25, S = 10', '4 + 25 + 10 + 10'], '49'),
  [('AB ∥ CD, |AB| = 12, |CD| = 4, |BD| = 16. O kesim noktası, |OD| = ?', '4'),
   ('Yamukta üst üçgen 4, bir yan üçgen 6. Alt üçgenin alanı?', '9'),
   ('Üst üçgen 1, alt üçgen 9 ise yamuğun alanı?', '16')],
  ('Hangi alanlar eşittir?', 'Üst ve alt üçgen benzerdir ama eşit değildir.', 'üst = alt', 'yan alanlar')),
 sayfa(4, 'Paralelkenar', 'Karşılıklı kenarlar paralel ve eşittir; karşılıklı açılar eşit, köşegenler birbirini ortalar.',
  R_(4) + ff('α + β = 180°', '|AO| = |OC|, |BO| = |OD|') + '<div style="font-size:12px">Açıortay, paralelkenardan <b>ikizkenar üçgen</b> ayırır.</div>',
  'Paralel doğrularda iç ters açılar eşit olur; köşegenin ayırdığı iki üçgen eştir.',
  (E(4, 1, 'AC = 10, BD = 8. Çevre(AOB)?'), ['|AO| = 5, |BO| = 4', '7 + 5 + 4'], '16'),
  (E(4, 2, 'AE açıortay, paralelkenarın çevresi?'), ['|DE| = 5, |AB| = 8', '2 · (8 + 5)'], '26'),
  [('Paralelkenarda A açısı 70° ise B açısı?', '110°'),
   ('Köşegenler 12 ve 16, |AB| = 9, O kesim noktası. Çevre(AOB)?', '23'),
   ('AE açıortay, E ∈ DC, |DE| = 4, |EC| = 3. Paralelkenarın çevresi?', '22')],
  ('Açıortay nereye gider?', 'Orta noktaya gitmek zorunda değil; |DE| = |AD| olur.', 'orta noktaya', '|DE| = |AD|')),
 sayfa(5, 'Paralelkenarda Alan', 'Alan, taban ile o tabana ait yüksekliğin çarpımıdır. İçteki P noktasında karşılıklı üçgenler alanın yarısıdır.',
  R_(5) + ff('Alan = taban · yükseklik', f"S₁ + S₃ = S₂ + S₄ = {k('Alan', 2)}") + '<div style="font-size:12px">İki köşegen çizilirse dört eşit alan oluşur.</div>',
  'S₁ ve S₃ üçgenlerinin tabanları eşittir, yükseklikleri toplamı paralelkenarın yüksekliğidir.',
  (E(5, 1, 'h kaç birim?'), ['20 · 18 = 24 · h'], '15'),
  (E(5, 2, 'x kaçtır? (yazılanlar alan)'), ['7 + x = 12 + 9'], '14'),
  [('Tabanı 12, bu tabana ait yüksekliği 5 olan paralelkenarın alanı?', '60'),
   ('İçteki P ile oluşan karşılıklı iki üçgen 8 ve 11. Paralelkenarın alanı?', '38'),
   ('Kenarlar 15 ve 10; 15’e ait yükseklik 6 ise 10’a ait yükseklik?', '9')],
  ('Hangi iki üçgen yarım alan eder?', 'Komşu değil, karşılıklı olanlar.', 'komşu ikisi', 'karşılıklı ikisi')),
 sayfa(6, 'Eşkenar Dörtgen ve Deltoid', 'İkisinde de köşegenler diktir. Eşkenar dörtgende iki köşegen de, deltoidde yalnız biri ortalanır.',
  iki(6) + ff(f"Alan = {k('e · f', 2)}"),
  'Köşegenler dik olduğundan şekil, alanı e · f olan dikdörtgenin yarısını doldurur.',
  (E(6, 2, 'Eşkenar dörtgenin alanı?'), ['yarımlar 5 ve 12, f = 24', '10 · 24 / 2'], '120'),
  (E(6, 3, 'Deltoidin alanı?'), ['dik kenarlar 6 ve 15', '16 · (6 + 15) / 2'], '168'),
  [('Köşegenleri 8 ve 10 olan eşkenar dörtgenin alanı?', '40'),
   ('Eşkenar dörtgende kenar 10, bir köşegen 16. Alan?', '96'),
   ('Deltoid: |AB| = 13, |BC| = 20, |AK| = 5; K köşegenlerin kesimi. Alan?', '252')],
  ('Köşegenler hep eşit mi?', 'Dik olurlar ama eşit olmak zorunda değiller.', 'eşit', 'dik')),
 sayfa(7, 'Dikdörtgen ve Kare', 'Dikdörtgende köşegenler eşittir ve birbirini ortalar. Kare hem dikdörtgen hem eşkenar dörtgendir.',
  iki(7) + ff('PA² + PC² = PB² + PD²', 'karede köşegen = a√2'),
  'P’den kenarlara dikme indirip Pisagor yazınca iki tarafta aynı dört kare çıkar.',
  (E(7, 2, 'ABCD dikdörtgen, x = ?'), ['9² + 13² = 15² + x²'], '5'),
  (E(7, 3, 'Köşegeni 10 olan karenin alanı?'), ['a√2 = 10, a² = 50'], '50'),
  [('Kenarları 6 ve 8 olan dikdörtgenin köşegeni?', '10'),
   ('Alanı 36 olan karenin köşegeni?', '6√2'),
   ('Dikdörtgen içinde |PA| = 3, |PB| = 4, |PC| = 5. |PD| = ?', '3√2')],
  ('Karenin köşegeni 2a mı?', 'Pisagor: a² + a² = (a√2)².', '2a', 'a√2')),
 sayfa(8, 'Sık Tuzaklar', 'Önce dörtgenin türünü tanı; sonra köşegeni çiz ya da dikmeyi indir.',
  tablo(['Soru', 'Yanlış', 'Doğru'], ['Orta taban (4 ve 16)', '16 − 4 = 12', '(4 + 16) / 2 = 10'], ['Paralelkenar alanı (taban 8, yan 5, h 4)', '8 · 5 = 40', '8 · 4 = 32'],
        ['Eşkenar dörtgen (14 ve 6)', '14 · 6 = 84', '14 · 6 / 2 = 42'], ['Deltoid: |AC| = 12, |AK| = 3, |KC| = ?', '12 / 2 = 6', '12 − 3 = 9']),
  'Her formül belli bir ölçü ister: dik yükseklik, dik köşegen ya da paralel taban.',
  (E(8, 0, 'Orta taban kaç?'), ['(4 + 16) / 2'], '10'),
  (E(8, 3, 'Deltoidde |AC| = 12, |KC| = ?'), ['12 − 3'], '9'),
  [('Tabanları 6 ve 10 olan yamuğun orta tabanı?', '8'),
   ('Paralelkenarda taban 10, yan kenar 7, yükseklik 6. Alan?', '60'),
   ('Köşegenleri 8 ve 12 olan eşkenar dörtgenin alanı?', '48')],
  ('Paralelkenarda yan kenar yükseklik mi?', 'Yükseklik tabana dik uzaklıktır.', 'taban · yan kenar', 'taban · yükseklik')),
]

SEK = [[SEKIL.get(f'{i}.{j}') for j in (1, 2, 3)] for i in range(1, len(B)+1)]
for f_ in SEK[0]:
    if f_: f_.H = min(f_.H, 78)
for s_ in SEK:
    for f_ in s_:
        if f_: f_.ad = [a_ for a_ in f_.ad if not (a_[0] == 'O' and f_.__dict__.get('gizle'))]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-dortgenler-konu-ozeti', 'Dörtgenler',
         ['Açı ve köşegen', 'Yamuk', 'Paralelkenar', 'Eşkenar dörtgen', 'Deltoid', 'Dikdörtgen ve kare', 'Sık tuzaklar'], B, geometri=True)
