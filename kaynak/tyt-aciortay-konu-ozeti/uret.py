"""TYT Geometri konu özeti: Açıortay (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'tyt-dogruda-acilar-konu-ozeti')); sys.dont_write_bytecode = True
from cizim import *
S = sekiller(D)
ic = lambda c, b, a: a*c/(b+c)          # |BD|  (c=|AB|, b=|AC|, a=|BC|)
dis = lambda c, b, a: a*b/(c-b)         # |CE|, c>b

# cevap denetimi
es(3*3+2, 5*3-4); es(2*sqrt(13**2-5**2), 24); es(2*6+1, 6+7); es(6*8, 48)
es(ic(6, 4, 5), 3); es(ic(8, 12, 10), 4); es(6*6/9, 4); es(ic(8, 12, 15), 6); es(ic(6, 8, 10), 30/7)
es(dis(6, 3, 5), 5); es(dis(10, 6, 8), 12); es(dis(8, 4, 5), 5); es(10*(9-6)/6, 5); es(ic(6, 4, 5)*0+5-ic(6, 4, 5)+dis(6, 4, 5), 12)
es(90-25, 65); es((2*19+5)+(3*19-10), 90); es(2*(2*19+5), 86); es(90-70/2, 55); es(sqrt(3**2+4**2), 5); es(sqrt(6**2+8**2)/2, 5)
es(9+5, 14); es(2*35, 70); es(180/2-80/2, 50); es(80/2, 40); es(3*(6+4)/6, 5)
es(8-sqrt(4**2+3**2), 3); es((15-9)/2, 3); es(11-7, 4); es(5*2, 10); es(10+2*4, 18)
es(2*3+3, 5*3-6); es(sqrt(3**2+4**2), 5); es(90+70/2, 125); es(10*3/2, 15)
es(10*3/6, 5); es(10-6, 4); es(3/1*2, 6); es(3*3, 9); es(4*12/8, 6); es(12-8, 4); es(ic(4, 6, 5)+(6-4), 4)
es(ic(12, 8, 10), 6); es(dis(12, 8, 10), 20); es(5*6/(9-6), 10); es(ic(10, 5, 9), 6); es(dis(10, 5, 9), 9); es((9-ic(10, 5, 9))+dis(10, 5, 9), 12)

B = [
 sayfa(1, 'Açıortay Üzerindeki Nokta', 'Açıortay üzerindeki her nokta açının iki koluna eşit uzaklıktadır. Tersi de doğrudur.',
  S(1, h=155) + ff('P açıortayda ⇔ |PK| = |PL|') + '<div>Uzaklık, noktadan kola inilen dikme ile ölçülür.</div>',
  '|OP| ortak ve açılar eşit olduğundan OKP ile OLP dik üçgenleri eştir.',
  ('P açıortayda, |PK| = 3x + 2, |PL| = 5x − 4 ise |PK| kaçtır?', ['3x + 2 = 5x − 4, x = 3'], '11'),
  ('P açıortayda, |PK| = 5, |OP| = 13 ise |OK| + |OL| kaçtır?', ['|OK| = 12 = |OL|'], '24'),
  [('P açıortayda ve |PK| = 8 ise |PL| kaçtır?', '8'), ('P açıortayda, |PK| = 2x + 1, |PL| = x + 7 ise |PL| kaçtır?', '13'),
   ('P açıortayda, |PK| = 6, |OP| = 10 ise OKPL dörtgeninin alanı kaçtır?', '48')],
  ('P’nin kola uzaklığı hangi uzunluktur?', '|OP| uzaklık değildir; kola dik ölçülür.', '|OP|', '|PK| (dikme)')),
 sayfa(2, 'İç Açıortay Teoremi', 'A’dan çıkan iç açıortay BC’yi D’de keserse BC, yan kenarların oranında bölünür.',
  S(2, h=150) + ff(f"{k('|AB|', '|AC|')} = {k('|BD|', '|DC|')}"),
  'D, AB ve AC’ye eşit uzaktır (|AB| = |AC| ise D, BC’nin ortasıdır). ABD ve ADC alanlarının oranı bu yüzden |AB|/|AC|’dir; aynı oran |BD|/|DC| olur.',
  ('|AB| = 6, |AC| = 4, |BC| = 5 ise |BD| ve |DC| kaçtır?', ['3k + 2k = 5, k = 1'], '3 ve 2'),
  ('|BD| = 4, |DC| = 6, |AB| + |AC| = 20 ise |AB| ve |AC| kaçtır?', ['2k + 3k = 20, k = 4'], '8 ve 12'),
  [('|AB| = 9, |AC| = 6, |BD| = 6 ise |DC| kaçtır?', '4'), ('|AB| = 8, |AC| = 12, |BC| = 15 ise |BD| kaçtır?', '6'),
   ('A = 90°, |AB| = 6, |AC| = 8 ve AD açıortay ise |BD| kaçtır?', k(30, 7))],
  ('Oran nasıl kurulur?', 'B’li kenar, B’li parçayla eşleşir.', 'AB/AC = DC/BD', 'AB/AC = BD/DC')),
 sayfa(3, 'Dış Açıortay Teoremi', 'A’daki dış açının açıortayı BC doğrusunu E’de keserse oran iç açıortaydaki gibidir; E, kısa kenar tarafında ve BC’nin dışındadır.',
  S(3, h=130) + ff(f"{k('|AB|', '|AC|')} = {k('|BE|', '|EC|')}") + '<div>|AB| = |AC| ise E oluşmaz.</div>',
  'E de AB ve AC doğrularına eşit uzaktır; alanlar iç açıortaydaki gibi karşılaştırılır.',
  ('|AB| = 6, |AC| = 3, |BC| = 5 ise |CE| kaçtır?', [k('5 + x', 'x') + ' = 2'], '5'),
  ('|AB| = 10, |AC| = 6, |BC| = 8 ise |CE| kaçtır?', [k('8 + x', 'x') + ' = ' + k(5, 3), '24 + 3x = 5x'], '12'),
  [('|AB| = 8, |AC| = 4, |BC| = 5 ise |CE| kaçtır?', '5'), ('|AB| = 9, |AC| = 6, |CE| = 10 ise |BC| kaçtır?', '5'),
   ('|AB| = 6, |AC| = 4, |BC| = 5; D iç, E dış açıortayın ayağı ise |DE| kaçtır?', '12')],
  ('E uzantıdayken oran?', '|BE| = |BC| + |CE|; oranda |BC| değil |BE| yazılır.', 'AB/AC = BC/CE', 'AB/AC = BE/CE')),
 sayfa(4, 'İç ve Dış Açıortay Dikliği', 'Aynı köşeden çıkan iç açıortay ile dış açıortay birbirine diktir.',
  S(4, h=155) + ff('AD iç, AE dış ⇒ AD ⊥ AE'),
  'İç açı 2α ise dış açı 180° − 2α’dır. Yarıları α ve 90° − α; toplamları 90°.',
  ('AD iç, AE dış açıortay ve DAC = 25° ise CAE kaçtır?', ['90° − 25°'], '65°'),
  ('DAC = 2x + 5°, CAE = 3x − 10° ise BAC kaçtır?', ['5x − 5 = 90, x = 19', '2 · 43°'], '86°'),
  [('BAC = 70° ise CAE kaçtır? (AE dış açıortay)', '55°'), ('AD ⊥ AE, |AD| = 3, |AE| = 4 ise |DE| kaçtır?', '5'),
   ('AD iç, AE dış açıortay, |AD| = 6, |AE| = 8 ise A’nın DE’nin orta noktasına uzaklığı?', '5')],
  ('Hangi iki açıortay her zaman diktir?', 'B ve C’nin iç açıortayları arasındaki açı 90° + A/2’dir.', 'iki iç açıortay', 'aynı köşenin iç ve dışı')),
 sayfa(5, 'Açıortaya Paralel Doğru', 'C’den AD açıortayına çizilen paralel, BA’nın uzantısını E’de keserse AEC ikizkenar olur.',
  S(5, h=160) + ff('CE ∥ AD ⇒ |AE| = |AC|'),
  'Yöndeş açıdan AEC = BAD, iç ters açıdan ACE = DAC. BAD = DAC olduğundan iki açı eşittir.',
  ('|AB| = 9, |AC| = 5 ise |BE| kaçtır?', ['|AE| = 5, |BE| = 9 + 5'], '14'),
  ('AEC = 35° ise BAC kaç derecedir?', ['BAD = 35°, BAC = 2 · 35°'], '70°'),
  [('|AC| = 7 ise |AE| kaçtır?', '7'), ('BAC = 80° ise ACE kaç derecedir?', '40°'),
   ('|AB| = 6, |AC| = 4, |AD| = 3 ise |CE| kaçtır?', '5')],
  ('Hangi üçgen ikizkenardır?', 'Eşit kenarlar köşeden çıkan |AE| ve |AC|’dir.', 'ABC', 'AEC')),
 sayfa(6, 'Açıortaya Dik İniş', 'B’den iç açıortaya inilen dik, açıortayı H’de, AC’yi K’de keserse ABK ikizkenar olur ve H, BK’nın ortasıdır.',
  S(6, h=160) + ff('|AK| = |AB|', '|BH| = |HK|', '|KC| = |AC| − |AB|'),
  'ABH ile AKH’de |AH| ortak, A açıları eşit, H açıları dik: üçgenler eştir.',
  ('|AH| = 4, |BH| = 3, |AC| = 8 ise |KC| kaçtır?', ['|AB| = 5 = |AK|', '8 − 5'], '3'),
  ('|AB| = 9, |AC| = 15, M BC’nin ortası ise |HM| kaçtır?', ['|KC| = 6, HM orta taban'], '3'),
  [('|AB| = 7, |AC| = 11 ise |KC| kaçtır?', '4'), ('|BH| = 5 ise |BK| kaçtır?', '10'),
   ('|AB| = 10, |HM| = 4 (M, BC’nin ortası, |AC| &gt; |AB|) ise |AC| kaçtır?', '18')],
  ('Hangi uzunluk |AB|’ye eşittir?', 'A’dan çıkan iki kenar eşittir; |KC| için fark al.', '|KC|', '|AK|')),
 sayfa(7, 'İç Açıortayların Kesişimi', 'Üçgenin üç iç açıortayı bir I noktasında kesişir; I üç kenara eşit uzaklıktadır.',
  S(7, h=150) + ff('|IF| = |ID| = |IE|'),
  'I, A’daki açıortayda olduğundan AB ve AC’ye, B’dekinde olduğundan AB ve BC’ye eşit uzaktır.',
  ('I’nın AB ve BC’ye uzaklıkları 2x + 3 ve 5x − 6 ise AC’ye uzaklığı kaçtır?', ['x = 3', '2 · 3 + 3'], '9'),
  ('F ∈ AB, D ∈ BC, |IF| = 3, |BF| = 4 ise |BI| ve |BD| kaçtır?', ['|BI| = 5; BFI ≅ BDI'], '5 ve 4'),
  [('I’nın AB’ye uzaklığı 4 ise BC’ye uzaklığı kaçtır?', '4'), ('A = 70° ise BIC açısı kaçtır?', '125°'),
   ('I’nın kenarlara uzaklığı 3, |BC| = 10 ise BIC üçgeninin alanı kaçtır?', '15')],
  ('I neye eşit uzaklıktadır?', '|AI|, |BI|, |CI| genelde farklıdır.', 'köşelere', 'kenarlara')),
 sayfa(8, 'Karma: İç Açıortay ve Dik İniş', 'İki bilgiyi sırayla kullan: AD açıortay BC’yi |AB|/|AC| oranında böler; BH ⊥ AD uzatılınca |AK| = |AB| olur.',
  S(8, h=160) + ff(f"{k('|BD|', '|DC|')} = {k('|AB|', '|AC|')}", '|AK| = |AB|'),
  'İkisi de açıortayın iki yanındaki eşitlikten gelir; biri BC’yi, diğeri AC’yi böler.',
  ('|AB| = 6, |AC| = 10, |BD| = 3 ise |DC| = x ve |KC| = y kaçtır?', ['6/10 = 3/x, x = 5', 'y = 10 − 6'], 'x = 5, y = 4'),
  ('|BD| = 4, |DC| = 6, |KC| = 3 ise |AB| ve |AC| kaçtır?', ['|AB| = 2k, |AC| = 3k', '3k − 2k = 3'], '6 ve 9'),
  [('|AB| = 8, |AC| = 12, |BD| = 4 ise |DC| kaçtır?', '6'), ('|AB| = 8, |AC| = 12 ise |KC| kaçtır?', '4'),
   ('|AB| = 4, |AC| = 6, |BC| = 5 ise |BD| + |KC| kaçtır?', '4')],
  ('|AB|/|AC| oranı hangi parçaları verir?', '|KC| orana değil, farka bağlıdır.', 'AK / KC', 'BD / DC')),
 sayfa(9, 'Sık Tuzaklar ve Karşılaştırma', 'Bölme noktası kenarın içindeyse iç, uzantıdaysa dış açıortaydır. Oranın bir yanı hep |AB|/|AC|’dir.',
  tablo(('', 'İç açıortay', 'Dış açıortay'), ('Nokta', 'D, BC üzerinde', 'E, BC’nin dışında'), ('Oran', 'AB/AC = BD/DC', 'AB/AC = BE/EC'),
        ('Uzunluk', 'BD + DC = BC', '|BE − EC| = BC'), ('Açı', 'A’yı böler', 'dış açıyı böler')),
  'İki durumda da nokta açının kollarına eşit uzaktır; fark yalnız noktanın BC üzerinde ya da uzantısında olmasıdır.',
  ('|AB| = 12, |AC| = 8, |BC| = 10. |BD| ve |CE| kaçtır?', ['3k + 2k = 10 → |BD| = 6', '(10 + x)/x = 3/2'], '6 ve 20'),
  ('|AB| = 6, |AC| = 9, |BC| = 5; dış açıortay BC’yi E’de keser. |BE| kaçtır?', ['BE/(BE + 5) = 2/3'], '10'),
  [('|AB| = 10, |AC| = 5, |BC| = 9 ise iç açıortayda |BD| kaçtır?', '6'), ('Aynı üçgende dış açıortay için |CE| kaçtır?', '9'),
   ('Aynı üçgende iki açıortayın ayakları arasındaki |DE| kaçtır?', '12')],
  ('Dış açıortayda |EC| nedir? (E, B’nin ötesinde)', 'İçte parçalar toplanır, dışta uzantı vardır.', 'BC − BE', 'BE + BC')),
]
# ---------- Sen dene şekilleri ----------
from ciz import *
def pk(t, mk='', ml='', mo=''):
    P = (10, 0)
    f = F(h=96).p('O', 0, 0).p('P', P, yon=0)
    K = ayak(P, (0, 0), pol((0, 0), t, 1)); L = (K[0], -K[1])
    f.p('K', K, yon=90).p('L', L, yon=270).p('_1', pol((0, 0), t, 12)).p('_2', pol((0, 0), -t, 12))
    f.l('O', '_1').l('O', '_2').l('O', 'P', kesik=True).l('P', 'K', renk=VURGU).l('P', 'L', renk=VURGU).d('K', 'O', 'P').d('L', 'O', 'P')
    if mk: f.s('P', 'K', mk)
    if ml: f.s('P', 'L', ml)
    if mo: f.y('O', mo, 34, -8)
    return f
def ica(c, b, a, mc='', mb='', mbd='', mdc='', dikA=False, not_=''):
    A = kose(a, b, c); D = (a*c/(b+c), 0)
    f = uc(A, C=(a, 0), h=96).p('D', D).l('A', 'D', renk=VURGU).a('A', 'B', 'D', '', r=13).a('A', 'D', 'C', '', r=17)
    if dikA: f.d('A', 'B', 'C')
    if mc: f.s('A', 'B', mc)
    if mb: f.s('A', 'C', mb)
    if mbd: f.s('B', 'D', mbd, taraf=1)
    if mdc: f.s('D', 'C', mdc, taraf=1)
    if not_: f.y('A', not_, 70, 8)
    return f
def disa(c, b, a, mc='', mb='', mbc='', mce='', ic=False, not_=''):
    A = kose(a, b, c); E = (a + a*b/(c-b), 0)
    f = uc(A, C=(a, 0), h=100).p('E', E).l('C', 'E').l('A', 'E', renk=VURGU)
    f.p('_F', ara((0, 0), A, 1.3)).l('A', '_F')
    f.a('A', '_F', 'E', '', r=12).a('A', 'E', 'C', '', r=15)
    if ic:
        f.p('D', a*c/(b+c), 0).l('A', 'D', renk=VURGU)
    if mc: f.s('A', 'B', mc)
    if mb: f.s('A', 'C', mb, t=.6, taraf=1 if ic else 0)
    if mbc: f.s('B', 'C', mbc, taraf=1)
    if mce: f.s('C', 'E', mce, taraf=1)
    if not_: f.y('E', not_, -40, -34)
    return f
def dik70():
    f = F(h=96).p('A', 0, 0).p('B', pol((0, 0), 235, 9)).p('C', pol((0, 0), 305, 9)).p('D', pol((0, 0), 270, 8)).p('E', pol((0, 0), 0, 8))
    f.p('_F', pol((0, 0), 55, 5)).l('B', 'A', 'C').l('A', 'D', renk=VURGU).l('A', 'E', renk=VURGU).l('A', '_F', kesik=True)
    return f.a('A', 'C', 'E', '?', r=17).y('A', 'BAC = 70°', -62, 4)
def ade(md, me, mde='', med=False):
    f = dikucgen(3, 4)
    f = F(h=92).p('A', 0, 0).p('D', 0, -3).p('E', 4, 0).c('A', 'D', 'E').d('A', 'D', 'E')
    f.s('A', 'D', md).s('A', 'E', me)
    if med:
        f.p('M', 2, -1.5, yon=300).l('A', 'M', renk=VURGU).y('M', '?', -18, -2)
    else:
        f.s('D', 'E', mde)
    return f
def paralelE(c, b, a, mb='', me='', bac='', mc='', mad='', mce=''):
    A = kose(a, b, c); D = (a*c/(b+c), 0)
    E = ara((0, 0), A, (c+b)/c)
    f = uc(A, C=(a, 0), h=112).p('D', D).p('E', E).l('A', 'D', renk=VURGU).l('A', 'E').l('C', 'E', renk=VURGU)
    if mb: f.s('A', 'C', mb, t=.55)
    if me: f.s('A', 'E', me)
    if bac: f.a('C', 'A', 'E', '?', r=14).y('A', 'BAC = 80°', -66, 0)
    if mc: f.s('A', 'B', mc)
    if mad: f.y('D', mad, -9, -14)
    if mce: f.s('C', 'E', mce, taraf=-1)
    return f
def inis(c, b, t=37, mab='', mbh='', mkc='', mbk='', mhm='', mac='', not_=''):
    A = (0, 0); B = pol(A, 270-t, c); K = pol(A, 270+t, c); C = pol(A, 270+t, b)
    H = ara(B, K)
    f = F(h=140).p('A', A).p('B', B).p('C', C).p('K', K, yon=20).p('H', H, gizli=True).y('H', 'H', 10, -10)
    D = kesis(A, 270, B, yon_(B, C))
    f.p('D', D).c('A', 'B', 'C').l('A', 'D', renk=VURGU).l('B', 'K', kesik=True).d('H', 'A', 'K')
    if mab: f.s('A', 'B', mab)
    if mkc: f.s('K', 'C', mkc)
    if mbh: f.s('B', 'H', mbh, taraf=1)
    if mbk: f.y('B', mbk, -32, -14)
    if mhm:
        f.p('M', ara(B, C)).l('H', 'M', renk=VURGU).y('M', mhm, -6, -16)
    if mac: f.y('C', mac, 30, -14)
    return f
def merkez(m1='', m2='', A=70, B=60, golge=False):
    C = 180-A-B
    Ap = kesis((0, 0), B, (10, 0), 180-C); I = kesis((0, 0), B/2, (10, 0), 180-C/2)
    f = uc(Ap, h=108).p('I', I, gizli=golge is None)
    return f, I, Ap
def m1():
    f, I, A = merkez()
    f.p('F', ayak(I, (0, 0), A), yon=150).p('D', (I[0], 0)).l('I', 'F', renk=VURGU).l('I', 'D', renk=VURGU).d('F', 'I', 'B').d('D', 'I', 'C')
    return f.y('I', '4', -4, -16).y('I', '?', 9, 12)
def m2():
    f, I, A = merkez()
    return f.l('B', 'I', 'C', renk=VURGU).a('A', 'B', 'C', '70°').a('I', 'B', 'C', '?', r=9)
def m3():
    f, I, A = merkez()
    f.p('D', (I[0], 0)).l('B', 'I', 'C', renk=VURGU).l('I', 'D', kesik=True).d('D', 'I', 'C')
    return f.y('I', '3', 9, 12).y('D', '|BC| = 10', 0, 15)

SEK = [
 [pk(30, '8', '?'), pk(30, '2x+1', 'x+7'), pk(36.87, '6', '', '10')],
 [ica(9, 6, 10, '9', '6', '6', '?'), ica(8, 12, 15, '8', '12', '?', not_='|BC| = 15'), ica(6, 8, 10, '6', '8', '?', dikA=True)],
 [disa(8, 4, 5, '8', '4', '5', '?'), disa(9, 6, 5, '9', '6', '?', '10'), disa(6, 4, 5, '6', '4', ic=True, not_='DE = ?').y('B', '|BC| = 5', 30, 26)],
 [dik70(), ade('3', '4', '?'), ade('6', '8', med=True)],
 [paralelE(9, 7, 10, '7', '?'), paralelE(8, 6, 9, bac=True), paralelE(6, 4, 5, '4', mc='6', mad='3', mce='?')],
 [inis(7, 11, mab='7', mkc='?').y('C', '|AC| = 11', 34, -16), inis(7, 11, mbh='5', mbk='BK = ?'), inis(10, 16, t=34, mab='10', mhm='4', mac='AC = ?')],
 [m1(), m2(), m3()],
 [ica(8, 12, 10, '8', '12', '4', '?'), inis(8, 12, mab='8', mkc='?').y('C', '|AC| = 12', 34, -16), inis(4, 6, mab='4').y('C', '|AC| = 6, |BC| = 5', 52, -30).y('C', 'BD + KC = ?', 52, -15)],
 [ica(10, 5, 9, '10', '5', '?', not_='|BC| = 9'), disa(10, 5, 9, '10', '5', '9', '?'), disa(10, 5, 9, '10', '5', ic=True, not_='DE = ?').y('B', '|BC| = 9', 40, 26)],
]
# Şekil yalnız metinden anlaşılmayan sorularda
TUT = '1.3 3.1 3.3 4.3 5.1 5.2 5.3 6.1 6.2 6.3 8.2 8.3'.split()
SEK = [[f if f'{i}.{j}' in TUT else None for j, f in enumerate(u, 1)] for i, u in enumerate(SEK, 1)]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-aciortay-konu-ozeti', 'Açıortay',
    ['Açıortayda nokta', 'İç açıortay', 'Dış açıortay', 'Diklik', 'Paralel', 'Dik iniş', 'Kesişim', 'Karma', 'Karşılaştırma'], B, geometri=True)
