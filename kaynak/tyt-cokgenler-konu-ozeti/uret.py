"""TYT Geometri konu özeti: Çokgenler (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'tyt-dogruda-acilar-konu-ozeti')); sys.dont_write_bytecode = True
from cizim import *
from ciz import ekle
S = sekiller(D)
renk = lambda s: s.replace('#1e3fd8', '#1f40d9')
R_ = lambda j, h=185, w=560: renk(S(2, j, h, w))
E = lambda j, m, no=2: renk(S(no, j, 165, 300)) + f'<div>{m}</div>'
kos = lambda n: n*(n-3)//2
ic = lambda n: 180*(n-2)/n

# cevap denetimi
es(kos(8), 20); es(kos(9), 27); es(kos(7), 14); es(9-2, 7); es(kos(10), 35)                                   # 1
es(540-440, 100); es((10-2)*180, 1440); es((6-2)*180, 720); es(360-(80+90+110), 80); es(1080/180+2, 8)        # 2
es(360-260, 100); es(3*360/9, 120); es(180-105, 75); es(360-4*70, 80); es(2*180/(1+2), 120); es(360/(180-120), 6)  # 3
es(ic(12), 150); es(360/(180-156), 15); es(ic(9), 140); es(360/40, 9); es(180*(8-2), 1080); es(360/(180/5), 10)    # 4
es(108-36, 72); es(2+2*2**.5, 2*2**.5/2*2+2); es(180-2*36, 108); es(180-135, 45); es(4+4*2**.5, 2*(4*2**.5/2)+4)  # 5
es(6*4**2*3**.5/4, 24*3**.5); es(6*6*3**.5/3**.5, 36); es(2*7, 14); es(3*3**.5*2**2/2, 6*3**.5); es(24/6, 4)      # 6
es(360-2*75-60, 150); es((180-30)/2, 75); es(360-108-120, 132); es(360-90-108, 162); es(360-90-60, 210); es(360-135-135, 90); es((180-150)/2, 15)  # 7
es(kos(6), 9); es(ic(10), 144); es(5*3**.5, 3**.5*5); es(kos(5), 5); es(ic(8), 135)                               # 8

B = [
 sayfa(1, 'Köşegen Sayısı', 'n kenarlı çokgende bir köşeden n − 3 köşegen çizilir ve çokgen n − 2 üçgene ayrılır.',
  renk(S(1, 0, 185, 580)) + ff(f"köşegen sayısı = {k('n(n − 3)', 2)}"),
  'Her köşeden n − 3 köşegen çıkar; her köşegen iki köşeden sayıldığı için 2’ye bölünür.',
  (E(1, 'Sekizgenin kaç köşegeni vardır?', 1), [k('8 · 5', 2)], '20'),
  (E(2, 'Bir köşeden 6 köşegen çiziliyorsa toplam kaç köşegen vardır?', 1), ['n − 3 = 6, n = 9', k('9 · 6', 2)], '27'),
  [('Yedigenin kaç köşegeni vardır?', '14'),
   ('Bir köşeden çizilen köşegenlerle 7 üçgen oluşuyorsa kenar sayısı?', '9'),
   ('Bir köşeden 7 köşegen çizilen çokgenin toplam köşegen sayısı?', '35')],
  ('Altıgende bir köşeden kaç köşegen çıkar?', 'Kendisine ve iki komşusuna köşegen çizilmez: n − 3.', '4', '3')),
 sayfa(2, 'İç Açılar Toplamı', 'n kenarlı çokgenin iç açıları toplamı (n − 2) · 180°’dir.',
  R_(0) + ff('(n − 2) · 180°'),
  'Bir köşeden köşegen çizince n − 2 üçgen oluşur; her biri 180°’dir.',
  (E(1, 'x kaç derece?'), ['(5 − 2) · 180° = 540°', '540° − 440°'], '100°'),
  (E(2, 'Çokgen kaç kenarlıdır?'), ['(n − 2) · 180° = 1440°', 'n − 2 = 8'], '10'),
  [('Altıgenin iç açıları toplamı kaç derecedir?', '720°'),
   ('Dörtgenin üç açısı 80°, 90°, 110° ise dördüncüsü?', '80°'),
   ('İç açıları toplamı 1080° olan çokgen kaç kenarlıdır?', '8')],
  ('Beşgende toplam kaç?', 'Üçgen sayısı n − 2 = 3’tür.', '900°', '540°')),
 sayfa(3, 'Dış Açılar Toplamı', 'Her dışbükey çokgende, her köşeden birer tane alınan dış açıların toplamı 360°’dir.',
  R_(5) + ff('dış açılar toplamı = 360°', 'iç + dış = 180°'),
  'Kenarlar boyunca yürüyüp her köşede dış açı kadar dönersin; bir turun sonunda toplam 360° olur.',
  (E(6, 'x kaç derece?'), ['x = 360° − (70° + 110° + 80°)'], '100°'),
  (E(7, 'En büyük dış açı kaç derece?'), ['9x = 360°, x = 40°', '3x'], '120°'),
  [('Bir köşedeki iç açı 105° ise dış açı kaçtır?', '75°'),
   ('Beşgenin dört dış açısı 70°’şer ise beşincisi?', '80°'),
   ('Bir köşede iç açı dış açının 2 katı ise iç açı kaçtır?', '120°')],
  ('Dış açı hangisidir?', 'Kenar ile komşu kenarın uzantısı arasındaki açı.', 'dışarıdaki büyük açı', 'uzantıyla olan')),
 sayfa(4, 'Düzgün Çokgen', 'Bütün kenarları ve bütün açıları eşit olan çokgene düzgün çokgen denir.',
  R_(10) + ff(f"dış = merkez açı = {k('360°', 'n')}", f"iç = 180° − {k('360°', 'n')}"),
  '360°’lik dış açı toplamı n köşeye eşit paylaşılır.',
  (E(11, 'Düzgün onikigenin bir iç açısı?'), [f"180° − {k('360°', 12)}"], '150°'),
  (E(12, 'Kenar sayısı kaçtır?'), ['dış açı 180° − 156° = 24°', f"n = {k('360°', '24°')}"], '15'),
  [('Düzgün dokuzgenin bir iç açısı kaçtır?', '140°'),
   ('Bir dış açısı 40° olan düzgün çokgen kaç kenarlıdır?', '9'),
   ('Bir iç açısı dış açısının 4 katı olan düzgün çokgen kaç kenarlıdır?', '10')],
  ('Kenarları eşit olmak yeter mi?', 'Açılar da eşit olmalı (eşkenar dörtgen düzgün değildir).', 'yeter', 'açılar da eşit')),
 sayfa(5, 'Düzgün Beşgen ve Sekizgen', 'Beşgende iç açı 108°, sekizgende 135°’dir. Beşgende köşegen çiz, sekizgende kenarları uzat.',
  R_(15, 160, 270) + R_(16, 140, 250) + ff('beşgen: 36°-72°-72°', f"sekizgen köşesi: dik kenar {k('a√2', 2)}"),
  'Beşgende bir köşeden çıkan köşegenler 108°’yi üç tane 36°’ye böler; sekizgenin kenarları uzayınca köşelerde ikizkenar dik üçgen oluşur.',
  (E(17, 'Düzgün beşgende ACD açısı kaç derece?'), ['ACB = 36°', '108° − 36°'], '72°'),
  (E(18, 'Düzgün sekizgende |PQ| kaçtır?'), ['dik kenar √2', '√2 + 2 + √2'], '2 + 2√2'),
  [('Düzgün beşgen ABCDE’de ABC açısı kaç derecedir?', '108°'),
   ('Düzgün sekizgenin bir dış açısı kaç derecedir?', '45°'),
   ('Kenarı 4 olan düzgün sekizgeni çevreleyen karenin bir kenarı?', '4 + 4√2')],
  ('Köşedeki dik kenar a/2 midir?', 'Köşe üçgeni ikizkenar dik üçgendir.', 'a/2', 'a√2/2')),
 sayfa(6, 'Düzgün Altıgen', 'Merkezi köşelere birleştirince kenarı a olan altı eşkenar üçgen oluşur.',
  R_(21) + ff('köşegenler: 2a ve a√3', f"alan = {k('3√3 a²', 2)}"),
  'Merkez açı 360° : 6 = 60°’dir; iki yarıçap eşit olduğundan her dilim eşkenar üçgendir.',
  (E(22, 'Düzgün altıgenin alanı kaç br²?'), [f"6 · {k('4²√3', 4)}"], '24√3'),
  (E(23, 'Düzgün altıgenin çevresi kaç birim?'), ['a√3 = 6√3, a = 6', '6 · 6'], '36'),
  [('Kenarı 7 olan düzgün altıgende en uzun köşegen?', '14'),
   ('Çevresi 24 olan düzgün altıgende kenar kaçtır?', '4'),
   ('Kenarı 2 olan düzgün altıgenin alanı?', '6√3')],
  ('Dilimin alanı a²/2 midir?', 'Dilim eşkenar üçgendir: a²√3/4.', '6 · a²/2', '6 · a²√3/4')),
 sayfa(7, 'Yan Yana Çokgenler', 'Ortak kenar, eşitliği bir çokgenden diğerine taşır. İkizkenar üçgen ara; bir noktanın çevresi 360°’dir.',
  R_(26, 170) + ff('bir noktada toplam 360°', 'kare + altıgen: 360° − 90° − 120° = 150°'),
  'Düzgün çokgenlerin kenarları eşit olduğundan ortak kenarlı şekillerin tüm kenarları eşit olur.',
  (E(27, 'ABCD kare, ABE eşkenar. AED açısı?'), ['DAE = 30°, |AD| = |AE|', '(180° − 30°) : 2'], '75°'),
  (E(28, 'Düzgün beşgen ve altıgen: x = ?'), ['360° − 108° − 120°'], '132°'),
  [('Bir noktada kare ile düzgün beşgen yan yana. Dışta kalan açı?', '162°'),
   ('Bir noktada iki düzgün sekizgen yan yana. Kalan açı kaç derecedir?', '90°'),
   ('ABCD kare, ABE karenin içinde eşkenar üçgen. DEC açısı?', '150°')],
  ('Noktanın çevresindeki açı nasıl bulunur?', 'x, iç açıların toplamı değil, 360°’den kalandır.', '90° + 108°', '360° − 90° − 108°')),
 sayfa(8, 'Sık Tuzaklar', 'Köşegeni iki kez sayma, iç ve dış açıyı karıştırma, kısa köşegeni a√3 al.',
  tablo(('Soru', 'Yanlış', 'Doğru'), ('Altıgende köşegen', '6 · 3 = 18', '6 · 3 : 2 = 9'), ('Düzgün ongenin iç açısı', '36°', '180° − 36° = 144°'),
        ('Yedigenin dış açıları toplamı', '7 · 360°', '360°'), ('Kenarı 5 altıgende |AC|', '2 · 5 = 10', '5√3')),
  'Formülün neyi saydığını bil: dış açı toplamı kenar sayısına bağlı değildir.',
  ('Düzgün ongenin bir iç açısı kaçtır?', ['180° − 36°'], '144°'),
  ('Kenarı 5 olan düzgün altıgende kısa köşegen |AC|?', ['a√3'], '5√3'),
  [('Beşgenin kaç köşegeni vardır?', '5'),
   ('Onikigenin dış açıları toplamı kaç derecedir?', '360°'),
   ('Bir iç açısı 135° olan düzgün çokgenin köşegen sayısı?', '20')],
  ('Köşegen sayısında 2’ye bölmeyi unutursan?', 'Her köşegen iki kez sayılır.', '6 · 3', '6 · 3 : 2')),
]
# ---------- Sen dene şekilleri ----------
from ciz import *
def reg(n, r=10):
    return [pol((0, 0), 270 - 180/n + 360*i/n, r) for i in range(n)]
def cok(n, adlar=None, h=96):
    f = F(h=h)
    ad = adlar or [f'_{i}' for i in range(n)]
    for a_, p in zip(ad, reg(n)):
        f.p(a_, p)
    return f.c(*ad), ad
def aci(n, i, m, h=96):
    f, ad = cok(n, h=h)
    return f.a(ad[i], ad[i-1], ad[(i+1) % n], m, r=11)
def dortgen4():
    f = F(h=96).p('_a', 0, 0).p('_b', 10, 0).p('_d', pol((0, 0), 80, 7))
    f.p('_c', kesis((10, 0), 90, pol((0, 0), 80, 7), -10))
    f.c('_a', '_b', '_c', '_d')
    return f.a('_a', '_b', '_d', '80°').a('_b', '_c', '_a', '90°').a('_d', '_a', '_c', '110°').a('_c', '_d', '_b', 'x')
def dis1(m_ic, m_dis):
    f = F(h=92).p('_a', 0, 0).p('_b', 8, 0).p('_c', pol((8, 0), 75, 6)).p('_x', 13, 0).p('_s', 0, 4)
    f.l('_s', '_a', '_b', '_c').l('_b', '_x', kesik=True)
    return f.a('_b', '_a', '_c', m_ic, r=12).a('_b', '_x', '_c', m_dis, r=18)
def dis5():
    f, ad = cok(5, h=110)
    P = reg(5)
    for i, m in enumerate(('70°', '70°', '70°', '70°', '?')):
        f.p(f'_u{i}', ara(P[i-1], P[i], 1.45)).l(ad[i], f'_u{i}', kesik=True).a(ad[i], f'_u{i}', ad[(i+1) % 5], m, r=9)
    return f
def alti(kose_='', kenar=''):
    f, ad = cok(6, list('ABCDEF'), h=100)
    if kose_: f.l('A', 'D', renk=VURGU).s('A', 'D', kose_, t=.62)
    if kenar: f.s('A', 'B', kenar)
    return f
def kare8():
    f, ad = cok(8, h=104)
    r = 10*cos(R(22.5))
    for n_, p in zip(('_k1', '_k2', '_k3', '_k4'), ((-r, -r), (r, -r), (r, r), (-r, r))):
        f.p(n_, p)
    f.l('_k1', '_k2', '_k3', '_k4', '_k1', kesik=True)
    return f.s(ad[0], ad[1], '4').y('_k4', '?', 52, -8)
def nokta(n1, n2):
    """Ortak bir noktada yan yana iki düzgün çokgen (ortak kenar yukarı)."""
    f = F(h=108)
    for onek, n, yon_i in (('s', n1, 1), ('t', n2, -1)):
        pts, a_ = [(0, 0), (0, 6)], 90
        for i in range(n-2):
            a_ += yon_i*360/n
            pts.append(pol(pts[-1], a_, 6))
        ad = [f'_{onek}{i}' for i in range(n)]
        for a1, p in zip(ad, pts):
            f.p(a1, p)
        f.c(*ad)
    return f.a('_s0', f'_s{n1-1}', f'_t{n2-1}', '?', r=12)
def karede():
    f = F(h=108).p('A', 0, 0).p('B', 10, 0).p('C', 10, 10).p('D', 0, 10).p('E', 5, 8.66, yon=90)
    return f.c('A', 'B', 'C', 'D').l('A', 'E', 'B').l('D', 'E', 'C', renk=VURGU).a('E', 'D', 'C', '', r=10)
SEKIL = {
 '1.1': cok(7)[0],
 '2.1': cok(6)[0], '2.2': dortgen4(),
 '3.1': dis1('105°', '?'), '3.2': dis5(),
 '4.1': aci(9, 0, '?'), '4.2': dis1('', '40°'),
 '5.1': aci(5, 0, '?'), '5.3': kare8(),
 '6.1': alti(kose_='?', kenar='7'), '6.3': alti(kenar='2'),
 '7.1': nokta(4, 5), '7.2': nokta(8, 8), '7.3': karede(),
 '8.1': cok(5)[0], '8.3': aci(8, 0, '135°'),
}
SEK = [[SEKIL.get(f"{i}.{j}") for j in (1, 2, 3)] for i in range(1, len(B)+1)]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-cokgenler-konu-ozeti', 'Çokgenler',
    ['Köşegen sayısı', 'İç açılar', 'Dış açılar', 'Düzgün çokgen', 'Beşgen ve sekizgen', 'Düzgün altıgen', 'Yan yana çokgenler', 'Sık tuzaklar'], B, geometri=True)
