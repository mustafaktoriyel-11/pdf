"""TYT Olasılık testi (30 soru)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from tyt_yardim import *

T = TYT('tyt-olasilik-yeni-nesil-test', 'Olasılık',
        ['Örnek uzay ve olay', 'Basit olasılık', 'Bağımsız ve bağımlı olaylar', 'Koşullu olasılık', 'Geometrik olasılık'], 18)
def P(uzay, k):
    u = list(uzay); return Q(sum(1 for x in u if k(x)), len(u))
def soru(m, d, c, sekil='', sor='', aday=()):
    d = Q(d)
    ad = [Q(a) for a in aday] + [1 - d, d / 2, d + Q(1, d.denominator), d - Q(1, d.denominator), Q(1, 2), Q(1, 3), Q(1, 4), Q(2, 3), Q(1, 6), Q(3, 4), Q(1, 5)]
    sec = []
    for a in ad:
        if 0 < a < 1 and a != d and a not in sec: sec.append(a)
    az = [a for a in sec if a < d]; cok = [a for a in sec if a > d]
    h = T.harf(); h = max(4 - len(cok), min(h, len(az)))
    v = sorted(az[:h] + [d] + cok[:4 - h])
    T.soru(m, [(yaz_sayi(x), x) for x in v], d, c, sekil, sor)

zar = range(1, 7)
iki = list(product(zar, zar))
T.n('İki zar aynı anda atıldığında örnek uzayın eleman sayısı kaçtır?', 36, '6 · 6 = 36.', alt_sinir=1, adim=6)
T.n('Bir madeni para 4 kez atıldığında örnek uzay kaç elemanlıdır?', 16, '2⁴ = 16.', adim=4)
soru('Bir zar atılıyor. Üste gelen sayının asal olma olasılığı kaçtır?', P(zar, lambda x: x in (2, 3, 5)), '{2, 3, 5} → 1/2.')
soru('Torbadaki toplardan K harfliler kırmızı, M harfliler mavidir. Rastgele bir top çekiliyor.', Q(3, 8), '3/8.',
     torba([(3, '#ff9a9a', 'K'), (5, '#9cc4ff', 'M')]), 'Çekilen topun kırmızı olma olasılığı kaçtır?', aday=[Q(5, 8), Q(3, 5)])
soru('Şekildeki eş dilimli çark bir kez çevriliyor.', P(range(1, 9), lambda x: x % 3 == 0), '{3, 6} → 2/8 = 1/4.', cark(list(range(1, 9))),
     'Okun 3’ün katı olan bir sayıyı gösterme olasılığı kaçtır?', aday=[Q(3, 8), Q(1, 8)])
soru('İki zar atıldığında üste gelen sayıların toplamının 7 olma olasılığı kaçtır?', P(iki, lambda p: sum(p) == 7), '6/36 = 1/6.', aday=[Q(5, 36), Q(7, 36), Q(1, 12)])
soru('İki zar atıldığında üste gelen sayıların çarpımının tek olma olasılığı kaçtır?', P(iki, lambda p: p[0] * p[1] % 2), '1/2 · 1/2 = 1/4.', aday=[Q(3, 4)])
tablo_zar = '<table class="vt"><tr><th>+</th>' + ''.join(f'<th>{i}</th>' for i in zar) + '</tr>' + ''.join(
    f'<tr><th>{i}</th>' + ''.join(f'<td>{i+j}</td>' for j in zar) + '</tr>' for i in zar) + '</table>'
soru('Tabloda iki zar atıldığında oluşabilecek toplamlar verilmiştir.', P(iki, lambda p: sum(p) >= 10), '10, 11, 12: 3 + 2 + 1 = 6 → 1/6.', tablo_zar,
     'Toplamın en az 10 olma olasılığı kaçtır?', aday=[Q(1, 12), Q(5, 18)])
uc = list(product('YT', repeat=3))
soru('Bir madeni para 3 kez atılıyor. En az bir kez yazı gelme olasılığı kaçtır?', P(uc, lambda p: 'Y' in p), '1 − 1/8 = 7/8.', aday=[Q(1, 8), Q(5, 8), Q(3, 8)])
soru('Bir madeni para 3 kez atılıyor. Tam 2 kez tura gelme olasılığı kaçtır?', P(uc, lambda p: p.count('T') == 2), '3/8.', aday=[Q(1, 8), Q(5, 8), Q(1, 2)])
soru('“TÜRKİYE” kelimesinin harfleri birer karta yazılıp bir kart seçiliyor. Seçilen harfin sesli olma olasılığı kaçtır?',
     P('TÜRKİYE', lambda h: h in 'ÜİE'), '3/7.', aday=[Q(4, 7), Q(2, 7)])
soru('1’den 30’a kadar numaralı kartlardan biri çekiliyor. Numaranın 4 veya 6 ile bölünme olasılığı kaçtır?',
     P(range(1, 31), lambda x: x % 4 == 0 or x % 6 == 0), '7 + 5 − 2 = 10 → 1/3.', aday=[Q(2, 5), Q(3, 10)])
soru('A ve B ayrık olaylardır. P(A) = 1/4 ve P(B) = 1/3 olduğuna göre P(A ∪ B) kaçtır?', Q(7, 12), '1/4 + 1/3 = 7/12.', aday=[Q(1, 12), Q(5, 12)])
soru('A ve B bağımsız olaylardır. P(A) = 2/3, P(B) = 3/5 olduğuna göre P(A ∩ B) kaçtır?', Q(2, 5), '2/3 · 3/5 = 2/5.', aday=[Q(4, 15), Q(13, 15)])
soru('Bir olayın olma olasılığı, olmama olasılığının 3 katıdır. Bu olayın olma olasılığı kaçtır?', Q(3, 4), 'p = 3(1 − p) → p = 3/4.')
t = 'K' * 4 + 'M' * 2
soru('4 kırmızı ve 2 mavi bilyenin bulunduğu torbadan geri atılmaksızın art arda iki bilye çekiliyor. İkisinin de kırmızı olma olasılığı kaçtır?',
     P(permutations(t, 2), lambda p: p == ('K', 'K')), '4/6 · 3/5 = 2/5.', aday=[Q(4, 9), Q(1, 3)])
soru('Torbada 4 kırmızı, 2 mavi bilye vardır. Bir bilye çekilip rengine bakılarak torbaya geri atılıyor, sonra ikinci çekiliş yapılıyor. İkisinin de mavi olma olasılığı kaçtır?',
     P(product(t, t), lambda p: p == ('M', 'M')), '1/3 · 1/3 = 1/9.', torba([(4, '#ff9a9a', 'K'), (2, '#9cc4ff', 'M')]), '', aday=[Q(1, 15), Q(4, 9)])
soru('Torbada 3 beyaz ve 3 siyah top vardır. Aynı anda 2 top çekiliyor. Topların farklı renkte olma olasılığı kaçtır?',
     P(combinations('BBBSSS', 2), lambda p: p[0] != p[1]), '9/15 = 3/5.', aday=[Q(2, 5), Q(1, 2)])
soru('Ali’nin bir hedefi vurma olasılığı 3/4, Ece’nin 2/3’tür. İkisi birer atış yapıyor. Hedefin vurulma olasılığı kaçtır?', 1 - Q(1, 4) * Q(1, 3), '1 − 1/12 = 11/12.', aday=[Q(1, 2), Q(5, 12), Q(1, 12)])
veri = tablo(['', 'Gözlüklü', 'Gözlüksüz'], ['Kız', 6, 10], ['Erkek', 4, 12])
soru('Bir sınıftaki öğrencilerin dağılımı tabloda verilmiştir. Rastgele seçilen bir öğrencinin kız olduğu biliniyor.', Q(6, 16), '6/16 = 3/8.', veri,
     'Bu öğrencinin gözlüklü olma olasılığı kaçtır?', aday=[Q(6, 32), Q(3, 5), Q(5, 8)])
soru('Aynı sınıftan rastgele seçilen öğrencinin gözlüklü olduğu biliniyor.', Q(4, 10), 'Gözlüklü 10 kişinin 4’ü erkek → 2/5.', veri,
     'Bu öğrencinin erkek olma olasılığı kaçtır?', aday=[Q(1, 4), Q(1, 8), Q(3, 5)])
soru('İki zar atılıyor. Toplamın 8 olduğu bilindiğine göre zarlardan birinin 2 gelmiş olma olasılığı kaçtır?',
     P([p for p in iki if sum(p) == 8], lambda p: 2 in p), '5 durumdan 2’si → 2/5.', aday=[Q(1, 5), Q(3, 5)])
def kareli(boyali, m=4):
    c = Cizim(m * 36 + 4, m * 36 + 4)
    for i in range(m * m):
        c.dik(2 + 36 * (i % m), 2 + 36 * (i // m), 36, 36, TURUNCU if i in boyali else '#fff')
    return c.svg()
b = {0, 3, 5, 6, 9, 10}
soru('Şekildeki kare, 16 eş kareye ayrılmıştır. Kareye rastgele bir nokta işaretleniyor.', Q(len(b), 16), '6/16 = 3/8.', kareli(b),
     'Noktanın boyalı bölgede olma olasılığı kaçtır?', aday=[Q(5, 8), Q(5, 16)])
c = Cizim(170, 170)
c.daire(85, 85, 80, '#fff'); c.daire(85, 85, 40, TURUNCU)
c.cizgi(85, 85, 125, 85); c.yazi(105, 79, 'r', 12); c.cizgi(85, 85, 85, 5); c.yazi(96, 30, '2r', 12)
soru('Yarıçapları r ve 2r olan aynı merkezli iki daire şeklindeki hedefe isabetli bir atış yapılıyor.', Q(1, 4), 'Alan oranı r²/(4r²) = 1/4.', c.svg(),
     'Atışın boyalı bölgeye gelme olasılığı kaçtır?', aday=[Q(1, 2), Q(1, 3), Q(3, 4)])
c = Cizim(304, 56)
c.cizgi(20, 24, 284, 24, KOYU, 2); c.cizgi(20 + 264 * .3, 24, 20 + 264 * .7, 24, TURUNCU, 6)
for v, a in ((0, '0'), (3, '3'), (7, '7'), (10, '10')):
    c.cizgi(20 + 26.4 * v, 17, 20 + 26.4 * v, 31); c.yazi(20 + 26.4 * v, 48, a, 12)
soru('10 cm’lik bir çubuk üzerinde rastgele bir nokta seçiliyor.', Q(4, 10), '4/10 = 2/5.', c.svg(),
     'Noktanın boyalı parçada olma olasılığı kaçtır?', aday=[Q(3, 10), Q(3, 5), Q(7, 10)])
soru('3 kişi yan yana rastgele sıralanıyor. Ali ile Ece’nin yan yana olma olasılığı kaçtır? (Üçüncü kişi Can’dır.)',
     P(permutations('AEC'), lambda p: abs(p.index('A') - p.index('E')) == 1), '4/6 = 2/3.', aday=[Q(1, 3), Q(1, 2), Q(5, 6)])
soru('1, 2, 3, 4 rakamlarıyla yazılabilen rakamları farklı iki basamaklı sayılardan biri seçiliyor. Sayının çift olma olasılığı kaçtır?',
     P(permutations('1234', 2), lambda p: p[1] in '24'), '6/12 = 1/2.', aday=[Q(1, 4), Q(2, 3)])
soru('Bir torbada sarı ve yeşil toplam 20 top vardır. Sarı top çekme olasılığı 2/5’tir. Torbaya 4 sarı top daha atılırsa sarı top çekme olasılığı kaç olur?',
     Q(12, 24), '8 sarı + 4 = 12; 12/24 = 1/2.', aday=[Q(2, 5), Q(3, 5), Q(5, 12)])
h = [('Pzt', 3), ('Sal', 5), ('Çar', 2), ('Per', 6), ('Cum', 4)]
soru('Sütun grafiğinde bir kütüphaneden beş günde alınan kitap sayıları gösterilmiştir. Bu kitaplardan biri rastgele seçiliyor.',
     Q(6, 20), '6/20 = 3/10.', sutun_grafik([a for a, _ in h], [v for _, v in h], 1), 'Seçilen kitabın perşembe günü alınmış olma olasılığı kaçtır?', aday=[Q(1, 4), Q(1, 5), Q(2, 5)])
soru('Bir sınavda 4 seçenekli iki sorunun yanıtı rastgele işaretleniyor. İki sorunun da doğru olma olasılığı kaçtır?', Q(1, 16), '1/4 · 1/4 = 1/16.', aday=[Q(1, 8), Q(1, 2), Q(3, 16), Q(1, 4)])
T.yaz(D)
