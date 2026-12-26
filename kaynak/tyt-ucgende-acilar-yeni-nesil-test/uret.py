"""TYT Geometri: Üçgende Açılar testi (30 soru)."""
import os, sys, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from tyt_yardim import *

T = Geometri('tyt-ucgende-acilar-yeni-nesil-test', 'Üçgende Açılar',
        ['İç ve dış açılar', 'İkizkenar ve eşkenar üçgen', 'Açıortaylar', 'Yükseklik', 'Açı–kenar bağıntıları'], 21)
def bul(f, a=1, b=180):
    s = [x for x in range(a, b) if f(x)]
    assert len(s) == 1, s
    return s[0]
der = lambda v: f'{yaz_sayi(v)}°'
def soru(m, d, c, sekil='', sor='x kaç derecedir?', adim=5, aday=()):
    T.n(m, d, c, sekil, sor, adim=adim, yaz=der, aday=aday)
UC = 'Şekildeki ABC üçgeninde verilenlere göre'

def tik(c, p, q):
    mx, my = (p[0]+q[0])/2, (p[1]+q[1])/2
    dx, dy = q[0]-p[0], q[1]-p[1]; L = math.hypot(dx, dy)
    nx, ny = -dy/L*6, dx/L*6
    c.cizgi(mx-nx, my-ny, mx+nx, my+ny, KOYU, 1.6)
def ikiz(c, P):
    tik(c, P['A'], P['B']); tik(c, P['A'], P['C'])
def yayla(c, v, p, q, yazi, r=18):
    a, b = yon(v, p), yon(v, q)
    if (b - a) % 360 > 180: a, b = b, a
    yay(c, v, a, b, yazi, r)
def kes(p, a1, q, a2):
    """p'den a1, q'dan a2 yönündeki doğruların kesişimi."""
    d1 = (math.cos(math.radians(a1)), -math.sin(math.radians(a1)))
    d2 = (math.cos(math.radians(a2)), -math.sin(math.radians(a2)))
    t = ((q[0]-p[0])*d2[1] - (q[1]-p[1])*d2[0]) / (d1[0]*d2[1] - d1[1]*d2[0])
    return (p[0]+t*d1[0], p[1]+t*d1[1])
def aciortaylar(B, C, orta):
    def ek(c, P):
        A_, B_, C_ = P['A'], P['B'], P['C']
        D_ = kes(B_, B/2, C_, 180 - C/2)
        c.cizgi(*B_, *D_, MAVI, 2); c.cizgi(*C_, *D_, MAVI, 2)
        c.yazi(D_[0], D_[1] - 7, 'D')
        yayla(c, D_, B_, C_, orta, 14)
        for v, p, ac in ((B_, C_, '•'), ):
            pass
        for v, a0, a1, yazi in ((B_, 0, B/2, 'a'), (B_, B/2, B, 'a'), (C_, 180-C, 180-C/2, 'b'), (C_, 180-C/2, 180, 'b')):
            yay(c, v, a0, a1, yazi, 24 if a0 in (0, 180-C/2) else 28, 10)
    return ek

x = bul(lambda x: x + 65 + 48 == 180)
soru(UC + ' x kaç derecedir?', x, f'180 − 113 = {x}°.', ucgen(x, 65, yazilar=('x', '65°', '48°')), '', aday=[113])
soru('Bir üçgenin iç açıları 2, 3 ve 4 sayılarıyla orantılıdır.', 80, '9k = 180 → k = 20; 4k = 80°.', sor='En büyük açı kaç derecedir?', adim=10, aday=[40, 60])
x = bul(lambda x: x + (x + 15) + (x + 30) == 180)
soru(UC + '', x, f'3x + 45 = 180 → x = {x}°.', ucgen(x + 30, x, yazilar=('x + 30°', 'x', 'x + 15°')))
soru('Şekilde [BC kenarı C yönünde uzatılmıştır.', 125, 'Dış açı = 70 + 55 = 125°.', ucgen(70, 55, yazilar=('70°', '55°', ''), dis='x'), aday=[55, 110])
soru('Şekilde [BC kenarı C yönünde uzatılmıştır.', 112 - 48, '112 − 48 = 64°.', ucgen(48, 64, yazilar=('48°', 'x', ''), dis='112°'), aday=[68])
x = bul(lambda x: (2*x + 5) + (x + 25) == 4*x)
soru('Şekilde [BC kenarı C yönünde uzatılmıştır.', x, f'2x + 5 + x + 25 = 4x → x = {x}°.', ucgen(2*x + 5, x + 25, yazilar=('2x + 5°', 'x + 25°', ''), dis='4x'))
soru('Bir üçgenin dış açılarından ikisi 130° ve 110°’dir.', 180 - 50 - 70, 'İç açılar 50° ve 70°; üçüncüsü 60°.', sor='Üçüncü iç açı kaç derecedir?', adim=10, aday=[120])
soru('Şekildeki ABC üçgeninde |AB| = |AC|’dir.', 70, '(180 − 40)/2 = 70°.', ucgen(40, 70, yazilar=('40°', 'x', ''), ekler=ikiz), aday=[40, 140])
soru('Şekildeki ABC üçgeninde |AB| = |AC|’dir.', 180 - 2*52, 'Taban açıları 52°: 180 − 104 = 76°.', ucgen(76, 52, yazilar=('x', '52°', ''), ekler=ikiz), aday=[52, 128], adim=12)
soru('Şekildeki ABC üçgeninde |AB| = |AC| olup [BC kenarı uzatılmıştır.', 180 - 2*(180 - 122), 'C iç açısı 58°; x = 180 − 116 = 64°.', ucgen(64, 58, yazilar=('x', '', ''), dis='122°', ekler=ikiz), aday=[58, 122], adim=6)
soru('İkizkenar bir üçgenin açılarından biri 100°’dir.', 40, '100° tepe açısıdır: (180 − 100)/2 = 40°.', sor='Diğer açılardan biri kaç derecedir?', aday=[80, 100])
def eskenar_sekil():
    c = Cizim(270, 140)
    B_, C_, A_, E_ = (24, 112), (124, 112), (74, 112 - 50*math.sqrt(3)), (224, 112)
    c.cokgen([A_, B_, C_], ACIK); c.cizgi(*C_, *E_); c.cizgi(*A_, *E_, MAVI, 2)
    for p, q in ((A_,B_), (B_,C_), (A_,C_), (C_,E_)): tik(c, p, q)
    for p, ad, dx, dy in ((A_,'A',0,-8), (B_,'B',-10,14), (C_,'C',0,18), (E_,'D',10,14)):
        c.yazi(p[0]+dx, p[1]+dy, ad)
    yayla(c, E_, C_, A_, 'x', 26)
    return c.svg()
soru('Şekilde ABC eşkenar üçgen, B, C, D doğrusal ve |CD| = |BC|’dir.', 30, 'ACD açısı 120°, ACD ikizkenar: (180 − 120)/2 = 30°.', eskenar_sekil(), aday=[60, 45])
soru('Şekildeki ABC üçgeninde [BD] ve [CD] iç açıortaylardır. A açısı 70°’dir.', 90 + 35, '90 + 70/2 = 125°.', ucgen(70, 60, yazilar=('70°', '', ''), ekler=aciortaylar(60, 50, 'x')), aday=[110])
soru('Şekildeki ABC üçgeninde [BD] ve [CD] iç açıortaylardır. BDC açısı 118°’dir.', 2*(118 - 90), '118 = 90 + x/2 → x = 56°.', ucgen(56, 70, yazilar=('x', '', ''), ekler=aciortaylar(70, 54, '')), aday=[62, 28], adim=6)
soru('Bir ABC üçgeninde B ve C köşelerindeki dış açıortaylar E noktasında kesişiyor. A açısı 50°’dir.', 65, '90 − 50/2 = 65°.', sor='BEC açısı kaç derecedir?', aday=[115, 25])
soru('Bir ABC üçgeninde B açısının iç açıortayı ile C köşesindeki dış açıortay E noktasında kesişiyor. A açısı 64°’dir.', 32, '64/2 = 32°.', sor='BEC açısı kaç derecedir?', adim=8, aday=[58, 122])
def yuk(c, P):
    A_, B_, C_ = P['A'], P['B'], P['C']
    H = (A_[0], B_[1]); c.cizgi(*A_, *H, MAVI, 2); c.yazi(H[0], H[1]+16, 'H')
    c.yol(f'M{H[0]:.1f} {H[1]-9:.1f}h9v9', renk=TURUNCU)
    yayla(c, A_, B_, H, '', 24)
    yayla(c, A_, B_, H, 'x', 24)
soru('Şekildeki ABC üçgeninde [AH] ⊥ [BC] ve B açısı 58°’dir.', 32, '90 − 58 = 32°.', ucgen(70, 58, yazilar=('', '58°', ''), ekler=yuk), 'BAH açısı x kaç derecedir?', adim=6, aday=[58])
def yuk_ort(c, P):
    A_, B_, C_ = P['A'], P['B'], P['C']
    H = (A_[0], B_[1]); c.cizgi(*A_, *H, MAVI, 2); c.yazi(H[0]-5, H[1]+16, 'H')
    c.yol(f'M{H[0]:.1f} {H[1]-9:.1f}h-9v9', renk=TURUNCU)
    A, B, C = 80, 70, 30
    N = kes(A_, 180 + B + A/2, B_, 0)
    c.cizgi(*A_, *N, KOYU, 1.6); c.yazi(N[0]+5, N[1]+16, 'N')
    yayla(c, A_, H, N, 'x', 46)
soru('Şekilde [AH] yükseklik, [AN] açıortaydır. B açısı 70°, C açısı 30°’dir.', 20, '(70 − 30)/2 = 20°.', ucgen(80, 70, yazilar=('', '70°', '30°'), ekler=yuk_ort), 'HAN açısı x kaç derecedir?', aday=[40, 50])
def ic_nokta(c, P):
    A_, B_, C_ = P['A'], P['B'], P['C']
    D_ = kes(B_, 30, C_, 180 - 25)
    c.cizgi(*B_, *D_, MAVI, 2); c.cizgi(*C_, *D_, MAVI, 2); c.yazi(D_[0], D_[1]-8, 'D')
    yayla(c, D_, B_, C_, 'x', 14)
    yayla(c, B_, D_, A_, '35°', 24); yayla(c, C_, D_, A_, '20°', 28)
soru('Şekildeki ABC üçgeninin içindeki D noktası için verilenlere göre', 70 + 35 + 20, 'x = A + B’deki + C’deki açı = 70 + 35 + 20 = 125°.', ucgen(70, 65, yazilar=('70°', '', ''), ekler=ic_nokta), aday=[110, 55])
def cevian(oran_aci, etiketler):
    def ek(c, P):
        A_, B_, C_ = P['A'], P['B'], P['C']
        D_ = kes(B_, 0, A_, oran_aci)
        c.cizgi(*A_, *D_, MAVI, 2); c.yazi(D_[0], D_[1]+16, 'D')
        etiketler(c, A_, B_, C_, D_)
    return ek
def nokta_D(B, A, C, BAD, etiket):
    def ek(c, P):
        A_, B_, C_ = P['A'], P['B'], P['C']
        D_ = kes(B_, 0, A_, 180 + B + BAD)
        c.cizgi(*A_, *D_, MAVI, 2); c.yazi(D_[0], D_[1]+16, 'D')
        etiket(c, A_, B_, C_, D_)
    return ek
soru('Şekildeki ABC üçgeninde |AD| = |BD|’dir.', 40, 'ADC = 40 + 40 = 80°; x = 180 − 80 − 60 = 40°.',
     ucgen(80, 40, yazilar=('', '40°', '60°'), ekler=nokta_D(40, 80, 60, 40, lambda c, A_, B_, C_, D_: (tik(c, A_, D_), tik(c, B_, D_), yayla(c, A_, D_, C_, 'x', 24)))), aday=[60, 80], adim=10)
soru('Şekildeki ABC üçgeninde |AB| = |AD| = |DC|’dir. C açısı 34°’dir.', 68, 'ADB = 34 + 34 = 68°; |AB| = |AD| olduğundan x = 68°.',
     ucgen(78, 68, yazilar=('', 'x', '34°'), ekler=nokta_D(68, 78, 34, 44, lambda c, A_, B_, C_, D_: (tik(c, A_, B_), tik(c, A_, D_), tik(c, D_, C_)))), aday=[34, 56], adim=6)
T.m('ABC üçgeninde A açısı 80°, B açısı 60°’dir. Kenar uzunlukları a, b, c olduğuna göre hangi sıralama doğrudur?', 'c < b < a', ['a < b < c', 'b < c < a', 'a < c < b', 'c < a < b'], 'C = 40°; açı büyüdükçe karşı kenar büyür.')
def kenarli(A, B, yz):
    return ucgen(A, B, yazilar=yz)
T.m('Şekildeki ABC üçgeninde en uzun kenar hangisidir?', '[BC]', ['[AB]', '[AC]', '[AB] ve [AC]', 'Belirlenemez'], 'En büyük açı A (75°), karşısındaki kenar [BC].', kenarli(75, 60, ('75°', '60°', '45°')))
soru('ABC üçgeninde |AB| < |AC| < |BC|’dir.', 59, 'C < B < A; A en büyük açı, B = 60° ise C < 60°: en çok 59°.', sor='B açısı 60° ise C açısı tam sayı olarak en çok kaç derece olur?', adim=1, aday=[60, 61])
T.n('Kenar uzunlukları 5 ve 9 olan bir üçgenin üçüncü kenarı tam sayıdır.', 9, '4 < c < 14 → 9 değer.', sor='Üçüncü kenar kaç farklı değer alabilir?')
def dik_sekil():
    c = Cizim(260, 150)
    A_, B_, C_ = (40, 22), (40, 120), (220, 120)
    c.cokgen([A_, B_, C_], ACIK); c.yol('M40 108h12v12', renk=TURUNCU)
    H = kes(B_, math.degrees(math.atan2(180, 98)), A_, yon(A_, C_))
    c.cizgi(*B_, *H, MAVI, 2)
    u = (math.cos(math.radians(yon(H, A_))), -math.sin(math.radians(yon(H, A_))))
    v = (math.cos(math.radians(yon(H, B_))), -math.sin(math.radians(yon(H, B_))))
    c.yol(f'M{H[0]+u[0]*9:.1f} {H[1]+u[1]*9:.1f}l{v[0]*9:.1f} {v[1]*9:.1f}l{-u[0]*9:.1f} {-u[1]*9:.1f}', renk=TURUNCU)
    for p, ad, dx, dy in ((A_,'A',-10,0), (B_,'B',-10,14), (C_,'C',10,14), (H,'H',8,-8)):
        c.yazi(p[0]+dx, p[1]+dy, ad)
    yayla(c, C_, A_, B_, '29°', 34); yayla(c, B_, A_, H, 'x', 24)
    return c.svg()
soru('Şekilde B açısı 90°, [BH] ⊥ [AC] ve C açısı 29°’dir.', 29, 'A = 61°; x = 90 − 61 = 29°.', dik_sekil(), 'ABH açısı x kaç derecedir?', adim=16, aday=[61, 45])
x = bul(lambda x: x + 2*x + 90 == 180)
soru('Bir dik üçgende dar açılardan biri diğerinin 2 katıdır.', x, '3x = 90 → 30°.', sor='Küçük dar açı kaç derecedir?', aday=[60, 45])
def yildiz():
    c = Cizim(240, 210)
    P = [uc((120, 112), 90 + 72*i, 92) for i in range(5)]
    for i in range(5):
        c.cizgi(*P[i], *P[(i+2) % 5], LACIVERT, 1.8)
    for i, y in enumerate(['35°', '40°', '30°', '45°', 'x']):
        yayla(c, P[i], P[(i+2) % 5], P[(i+3) % 5], y, 24)
    return c.svg()
soru('Şekildeki beş köşeli yıldızın uç açıları verilmiştir.', 30, 'Uç açıların toplamı 180°: x = 180 − 150 = 30°.', yildiz(), aday=[35, 40])
def kelebek():
    c = Cizim(260, 150)
    O = (130, 75)
    A_, B_ = uc(O, 140, 90), uc(O, 215, 80); C_, D_ = uc(O, 320, 90), uc(O, 35, 80)
    c.cokgen([A_, B_, O], ACIK); c.cokgen([O, C_, D_], ACIK)
    for p, ad, dx in ((A_,'A',-10), (B_,'B',-10), (C_,'C',10), (D_,'D',10)):
        c.yazi(p[0]+dx, p[1]+4, ad)
    yayla(c, A_, B_, C_, '50°', 24); yayla(c, B_, A_, D_, '60°', 22); yayla(c, C_, D_, A_, '45°', 24); yayla(c, D_, C_, B_, 'x', 22)
    return c.svg()
soru('Şekilde [AC] ile [BD] doğru parçaları kesişmektedir.', 65, '50 + 60 = 45 + x → x = 65°.', kelebek(), aday=[55, 70])
soru('Bir üçgenin açıları x, 2x ve x + 20°’dir.', 80, '4x + 20 = 180 → x = 40; en büyük 2x = 80°.', sor='En büyük açı kaç derecedir?', adim=10, aday=[40, 60])
T.yaz(D)
