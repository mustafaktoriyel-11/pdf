"""TYT Veri ve İstatistik testi (30 soru)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from tyt_yardim import *
import statistics as st

T = TYT('tyt-veri-ve-istatistik-yeni-nesil-test', 'Veri ve İstatistik',
        ['Merkezi eğilim ölçüleri', 'Yayılım ölçüleri', 'Sütun ve çizgi grafiği', 'Daire grafiği', 'Tablo yorumlama'], 19)
def ort(v): return Q(sum(v), len(v))
def med(v):
    s = sorted(v); n = len(s)
    return Q(s[n // 2]) if n % 2 else Q(s[n // 2 - 1] + s[n // 2], 2)
def mod(v): (m,) = st.multimode(v); return m
def soru(m, d, c, sekil='', sor='', aday=(), adim=1): T.n(m, d, c, sekil, sor, aday=aday, adim=adim, alt_sinir=0)
def liste(v): return ', '.join(map(str, v))

v = [8, 12, 7, 15, 8]
soru(f'{liste(v)} veri grubunun aritmetik ortalaması kaçtır?', ort(v), '50/5 = 10.')
v = [9, 3, 14, 7, 11, 5]
soru(f'{liste(v)} veri grubunun ortancası (medyanı) kaçtır?', med(v), '3, 5, 7, 9, 11, 14 → (7 + 9)/2 = 8.')
v = [4, 6, 6, 9, 4, 6, 10]
soru(f'{liste(v)} veri grubunun tepe değeri (modu) kaçtır?', mod(v), 'En çok 6 tekrar eder.')
v = [23, 17, 31, 19, 28]
soru(f'{liste(v)} veri grubunun açıklığı (ranjı) kaçtır?', max(v) - min(v), '31 − 17 = 14.')
x = next(x for x in range(0, 200) if ort([70, 80, 65, x]) == 75)
soru('Bir öğrencinin ilk üç sınav notu 70, 80 ve 65’tir. Dört sınavın ortalamasının 75 olması için dördüncü sınavdan kaç almalıdır?', x, '300 − 215 = 85.', adim=5)
soru('5 sayının ortalaması 18’dir. Bu sayılara 30 eklenirse yeni ortalama kaç olur?', Q(5 * 18 + 30, 6), '(90 + 30)/6 = 20.')
soru('8 kişinin yaş ortalaması 25’tir. Gruptan 32 yaşındaki bir kişi ayrılırsa kalanların yaş ortalaması kaç olur?', Q(200 - 32, 7), '168/7 = 24.')
soru('12 kız öğrencinin ortalaması 70, 8 erkek öğrencinin ortalaması 80’dir. Sınıfın ortalaması kaçtır?', Q(12 * 70 + 8 * 80, 20), '(840 + 640)/20 = 74.', aday=[75])
x = next(x for x in range(6, 13) if ort([2, 6, x, 11, 13]) == x)
soru('2, 6, x, 11, 13 sayıları küçükten büyüğe sıralıdır. Ortalama ortancaya eşit olduğuna göre x kaçtır?', x, f'(32 + x)/5 = x → x = {x}.')
v = [2, 4, 6, 8, 10]
s2 = Q(sum((a - ort(v)) ** 2 for a in v), len(v) - 1)
assert s2 == 10
T.s(f'{liste(v)} veri grubunun standart sapması kaçtır?', ['2', '√8', '3', '√10', '4'], '√10', 'Kareler toplamı 40; 40/4 = 10 → √10.')
T.s('Aşağıdaki veri gruplarından hangisinin standart sapması en küçüktür?', ['1, 5, 9', '2, 5, 8', '4, 5, 6', '0, 5, 10', '3, 5, 7'], '4, 5, 6', 'Ortalamaya en yakın değerler.')
T.o(('Bir veri grubundaki her sayıya 5 ekleniyor. Buna göre', 'Ortalama 5 artar.', 'Açıklık 5 artar.', 'Standart sapma değişmez.'), {1, 3}, 'Yayılım ölçüleri değişmez.')
g = (('Pzt', 'Sal', 'Çar', 'Per', 'Cum'), (30, 45, 25, 50, 40))
G = sutun_grafik(*g, 10)
soru('Sütun grafiğinde bir kafede beş günde satılan çay sayıları verilmiştir.', ort(g[1]), '190/5 = 38.', G, 'Günlük ortalama satış kaçtır?', aday=[40], adim=2)
soru('Bir ürünün satışı bir günde 25 adetten ertesi gün 50 adede çıkmıştır. Satış yüzde kaç artmıştır?', 100, '25 artış / 25 = %100.', adim=25, aday=[25, 50, 200])
soru('4, 8, 9, 11 ve 18 sayılarından kaç tanesi bu grubun aritmetik ortalamasından büyüktür?', 2, 'Ortalama 10: 11 ve 18.')
soru('40 öğrencinin ulaşım biçimini gösteren bir daire grafiğinde, yürüyerek gelen 10 öğrenciye ayrılan dilimin merkez açısı kaç derecedir?', Q(10, 40) * 360, '360 · 1/4 = 90°.', adim=15, aday=[36, 100])
soru('5 doğal sayının ortalaması 12’dir. Sayılar birbirinden farklı olduğuna göre en büyüğü en çok kaç olabilir?', 60 - (0 + 1 + 2 + 3), '60 − (0 + 1 + 2 + 3) = 54.')
d = [('Futbol', 144, DOLGU), ('Basket', 90, '#ffe6cc'), ('Voleybol', 72, '#fff'), ('Tenis', 54, '#e8f5e9')]
DG = daire_grafik(d)
soru('Daire grafiğinde 200 öğrencinin en sevdiği spor dalları gösterilmiştir.', Q(200 * 144, 360), '200 · 144/360 = 80.', DG, 'Futbolu seven kaç öğrenci vardır?', adim=5, aday=[72, 144])
soru('360 kişilik bir grubun %35’i gözlük kullanmaktadır. Gözlük kullanmayan kaç kişidir?', 234, '360 · 0,65 = 234.', adim=9, aday=[126])
ay = [(1, 3), (2, 5), (3, 4), (4, 7), (5, 6)]
cg = dgraf(ay, -.5, 6, -1, 8, 26, '', True)
soru('Çizgi grafiğinde bir fidanın 5 ay boyunca ölçülen boyu (dm) verilmiştir. Yatay eksen ayı gösterir.',
     max(b[1] - a[1] for a, b in zip(ay, ay[1:])), '3. aydan 4. aya 4 → 7: 3 dm.', cg, 'Ardışık iki ay arasındaki en büyük artış kaç dm’dir?')
soru('Bir bitkinin boyu beş ay boyunca 3, 5, 4, 7 ve 6 dm ölçülmüştür. Ölçümlerin ortalaması kaç dm’dir?', 5, '25/5 = 5.')
notlar = tablo(['Not', 1, 2, 3, 4, 5], ['Kişi', 2, 3, 6, 5, 4])
veri = sum(([n] * k for n, k in zip((1, 2, 3, 4, 5), (2, 3, 6, 5, 4))), [])
soru('Tabloda bir sınıftaki öğrencilerin proje notlarının dağılımı verilmiştir.', len(veri), '2 + 3 + 6 + 5 + 4 = 20.', notlar, 'Sınıfta kaç öğrenci vardır?')
soru('1, 2, 2, 3, 3, 3, 4, 4, 5, 5 veri grubunun ortancası kaçtır?', 3, '5. ve 6. değer 3.')
soru('Aşağıdaki tabloya göre 4 ve üzeri not alanların sayısı tüm sınıfın yüzde kaçıdır?', Q(9, 20) * 100, '9/20 = %45.', notlar, '', adim=5)
u = [6, 9, 4, 9, 12]
soru(f'{liste(u)} veri grubunda aritmetik ortalama, tepe değer ve ortancanın toplamı kaçtır?', ort(u) + mod(u) + med(u), '8 + 9 + 9 = 26.')
x = next(x for x in range(1, 50) if x - 3 == 12 and x > 9)
soru('3, 7, 9 ve x sayılarından oluşan grubun açıklığı 12 ve x > 9 olduğuna göre x kaçtır?', x, 'x − 3 = 12 → x = 15.')
soru('Ardışık 7 çift sayının ortalaması 20’dir. Bu sayıların en büyüğü kaçtır?', 26, 'Ortadaki 20; en büyük 20 + 6 = 26.', adim=2)
a, b = [72, 75, 78], [60, 75, 90]
T.s('İki öğrencinin üç deneme puanı tabloda verilmiştir.', ['Ortalaması yüksek olan Ada’dır.', 'Ortalaması yüksek olan Bora’dır.', 'Ada’nın puanları daha tutarlıdır.', 'Bora’nın puanları daha tutarlıdır.', 'Açıklıkları eşittir.'],
    'Ada’nın puanları daha tutarlıdır.', 'Ortalamalar 75; Ada’nın açıklığı 6, Bora’nın 30.', tablo(['Deneme', 1, 2, 3], ['Ada'] + a, ['Bora'] + b), 'Buna göre hangisi doğrudur?')
x = next(x for x in range(1, 20) if st.multimode([2, 3, 3, 5, 5, x]) == [5])
soru('2, 3, 3, 5, 5, x veri grubunun tek tepe değeri 5 olduğuna göre x kaçtır?', x, 'x = 5 olmalı.')
har = [('Kira', 120, DOLGU), ('Gıda', 108, '#ffe6cc'), ('Diğer', 90, '#fff'), ('Birikim', 42, '#e8f5e9')]
soru('Daire grafiğinde bir ailenin aylık bütçesinin dağılımı verilmiştir. Gıdaya 9000 TL ayrılmıştır.', Q(9000 * 120, 108), '1° = 250/3 TL → kira 10 000 TL.', daire_grafik(har),
     'Kiraya kaç TL ayrılmıştır?', adim=500, aday=[12000])
T.yaz(D)
