"""TYT Permütasyon testi (30 soru). Sayılar kaba kuvvetle doğrulanır."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from tyt_yardim import *
from math import factorial as F

T = TYT('tyt-permutasyon-yeni-nesil-test', 'Permütasyon',
        ['Saymanın temel ilkeleri', 'Faktöriyel', 'Permütasyon', 'Tekrarlı permütasyon', 'Dairesel permütasyon'], 16)
def say(it, k=lambda x: True): return sum(1 for x in it if k(x))
def soru(m, d, c, sekil='', sor='', aday=(), adim=1):
    T.n(m, d, c, sekil, sor, aday=aday, adim=adim)

soru('Bir öğrencinin 4 farklı tişörtü ve 3 farklı pantolonu vardır. Bir tişört ve bir pantolonu kaç farklı biçimde giyebilir?', 12, '4 · 3 = 12.')
soru('Bir lokantada 3 çorba, 4 ana yemek ve 2 tatlı vardır. Her türden birer tane seçilerek kaç farklı menü oluşturulur?', 24, '3 · 4 · 2 = 24.', aday=[9, 12, 18], adim=4)
c = Cizim(304, 100)
for x, ad in ((24, 'K'), (152, 'L'), (280, 'M')):
    c.daire(x, 50, 13, DOLGU); c.yazi(x, 55, ad)
for dy in (-32, 0, 32):
    c.yol(f'M37 50Q88 {50+dy*1.6} 139 50', renk=MAVI)
for dy in (-22, 22):
    c.yol(f'M165 50Q216 {50+dy*1.6} 267 50', renk=TURUNCU)
soru('Şekilde K, L ve M kentleri arasındaki yollar gösterilmiştir.', 36, 'Gidiş 3 · 2 = 6, dönüş 6 → 36.', c.svg(),
     'K’den L’ye uğrayarak M’ye gidip yine L’den geçerek K’ye dönen biri kaç farklı yol izleyebilir?', aday=[12, 24, 30], adim=6)
r = '12345'
soru('1, 2, 3, 4, 5 rakamlarıyla rakamları farklı üç basamaklı kaç doğal sayı yazılabilir?', say(permutations(r, 3)), '5 · 4 · 3 = 60.', adim=12, aday=[125, 20])
s = say(permutations('01234', 3), lambda p: p[0] != '0')
soru('0, 1, 2, 3, 4 rakamlarıyla rakamları farklı üç basamaklı kaç sayı yazılabilir?', s, '4 · 4 · 3 = 48.', adim=12, aday=[60, 100])
s = say(permutations('012345', 3), lambda p: p[0] != '0' and p[2] in '024')
soru('0, 1, 2, 3, 4, 5 rakamlarıyla rakamları farklı üç basamaklı kaç çift sayı yazılabilir?', s, f'Birler 0 ise 20, 2 veya 4 ise 32 → {s}.', adim=4, aday=[48, 60])
n = next(n for n in range(2, 20) if F(n + 1) // F(n - 1) == 56)
soru(f'{kesir("(n + 1)!", "(n − 1)!")} = 56 olduğuna göre n kaçtır?', n, f'(n + 1) · n = 56 → n = {n}.')
soru(f'{kesir("8! − 7!", "7!")} işleminin sonucu kaçtır?', (F(8) - F(7)) // F(7), '8 − 1 = 7.')
z = len(str(F(12))) - len(str(F(12)).rstrip('0'))
soru('12! sayısının sonunda kaç tane sıfır vardır?', z, '12’ye kadar iki tane 5 çarpanı (5, 10) → 2.')
soru('5 farklı kitap bir rafa yan yana kaç farklı biçimde dizilebilir?', F(5), '5! = 120.', adim=24, aday=[25, 60])
s = say(permutations('MMMFF'), lambda p: True) and say(permutations(range(5)), lambda p: abs(p.index(0) - p.index(1)) == 1)
soru('Aralarında Ali ile Ece’nin de bulunduğu 5 kişi yan yana 5 koltuğa oturacaktır. Ali ile Ece yan yana oturmak istiyor.', s,
     '2! · 4! = 48.', kutular(['', '', '', '', '']), 'Buna göre kaç farklı oturuş vardır?', adim=12, aday=[24, 120])
s = say(permutations(range(5)), lambda p: abs(p.index(0) - p.index(1)) > 1)
soru('5 kişilik bir grupta iki kişi yan yana durmak istemiyor. Bu 5 kişi yan yana kaç farklı biçimde sıralanabilir?', s, '120 − 48 = 72.', adim=12, aday=[48, 96])
s = say(permutations(range(5)), lambda p: p[0] == 0)
soru('5 koşucudan biri olan Can’ın sırası 1. olarak belirlenmiştir. Diğerleriyle birlikte başlangıç çizgisindeki sıra kaç farklı olabilir?', s, '4! = 24.',
     kutular(['Can', '', '', '', '']), aday=[120, 20], adim=4)
s = say(permutations(range(6), 3))
soru('6 sporcunun katıldığı bir yarışta altın, gümüş ve bronz madalyalar kaç farklı biçimde dağıtılabilir?', s, '6 · 5 · 4 = 120.', adim=20, aday=[18, 20, 216])
s = say(permutations(range(3 + 2)), lambda p: all(x < 3 for x in (p[0], p[2], p[4])))
soru('3 kız ve 2 erkek yan yana, kız ve erkekler birer atlayarak (K E K E K) sıralanacaktır.', s, '3! · 2! = 12.',
     kutular(['K', 'E', 'K', 'E', 'K']), 'Buna göre kaç farklı sıralama yapılabilir?', adim=6, aday=[24, 60, 120])
s = say(permutations('ABCDE'), lambda p: p.index('A') < p.index('B'))
soru('A, B, C, D, E harflerinin tüm sıralanışlarının kaçında A, B’den öncedir?', s, '5!/2 = 60.', adim=12, aday=[24, 120])
def tekr(k): return len(set(permutations(k)))
soru('“KALEM” kelimesinin harfleri yer değiştirilerek anlamlı ya da anlamsız beş harfli kaç kelime yazılabilir?', tekr('KALEM'), '5! = 120.', adim=24, aday=[60, 24])
soru('“ANKARA” kelimesinin harfleriyle altı harfli kaç farklı kelime yazılabilir?', tekr('ANKARA'), '6!/3! = 120.', adim=60, aday=[720, 360])
soru('1, 1, 2, 2, 2 rakamlarının tümü kullanılarak kaç farklı beş basamaklı sayı yazılabilir?', tekr('11222'), '5!/(2! · 3!) = 10.', adim=2, aday=[20, 60])
soru('3 özdeş kırmızı ve 3 özdeş mavi bayrak bir direğe alt alta kaç farklı biçimde asılabilir?', tekr('KKKMMM'), '6!/(3! · 3!) = 20.', adim=4, aday=[36, 720])
s = say(set(permutations('RRRUU')))
soru('Şekildeki çizgiler üzerinde yalnız sağa ve yukarı giderek A’dan B’ye ulaşılacaktır.', s, '5!/(3! · 2!) = 10.', yol_izgara(3, 2),
     'Buna göre kaç farklı yol izlenebilir?', adim=2, aday=[5, 6])
s = say(set(permutations('RRRUUU')), lambda p: ''.join(p[:2]).count('R') == 1)
assert s == 2 * 6
soru('Şekildeki çizgiler üzerinde yalnız sağa ve yukarı gidilerek A’dan B’ye, C noktasından geçilerek ulaşılacaktır.', s,
     'A→C: 2, C→B: 4!/(2!2!) = 6 → 12.', yol_izgara(3, 3, nokta=(1, 1)), 'Buna göre kaç farklı yol vardır?', adim=4, aday=[8, 20])
soru('6 kişi yuvarlak bir masanın etrafına kaç farklı biçimde oturabilir?', F(5), '(6 − 1)! = 120.', cember_noktalar(6), adim=24, aday=[720, 60])
s = say(permutations(range(5)), lambda p: p[0] == 0 and abs(p.index(0) - p.index(1)) in (1, 4))
soru('Ali ile Ece’nin yan yana olması koşuluyla 5 kişi yuvarlak masaya kaç farklı biçimde oturabilir?', s, '2! · 3! = 12.', adim=6, aday=[24, 48])
s = F(4) // 2
soru('5 farklı boncuk halka biçiminde bir bilekliğe kaç farklı biçimde dizilebilir? (Bileklik ters çevrilebilir.)', s, '(5 − 1)!/2 = 12.', adim=6, aday=[24, 60, 120])
s = say(product(range(10), repeat=3), lambda p: len(set(p)) < 3)
soru('0’dan 9’a kadar rakamlarla oluşturulan üç haneli şifrelerin kaçında en az iki hane aynıdır?', s, '1000 − 10 · 9 · 8 = 280.',
     kutular(['', '', '']), adim=10, aday=[720, 300])
soru('3 mektup 4 farklı posta kutusuna kaç farklı biçimde atılabilir?', 4**3, '4³ = 64.', adim=8, aday=[12, 24, 81])
s = say(permutations(range(6)), lambda p: p[0] in (0, 1) and p[5] in (0, 1))
soru('2 öğretmen ve 4 öğrenci, öğretmenler iki uçta olacak biçimde yan yana fotoğraf çektirecektir.', s, '2! · 4! = 48.',
     kutular(['Ö', '', '', '', '', 'Ö'], 36), 'Buna göre kaç farklı poz verilebilir?', adim=12, aday=[24, 720])
p = next(n for n in range(3, 30) if n * (n - 1) == 72)
soru('n farklı nesnenin ikili permütasyonlarının sayısı 72 olduğuna göre n kaçtır?', p, 'n(n − 1) = 72 → n = 9.')
soru('3 farklı matematik ve 2 farklı fizik kitabı, aynı dersin kitapları yan yana olacak biçimde bir rafa kaç farklı dizilebilir?',
     say(permutations(range(5)), lambda p: max(p.index(i) for i in (0, 1, 2)) - min(p.index(i) for i in (0, 1, 2)) == 2 and abs(p.index(3) - p.index(4)) == 1),
     '2! · 3! · 2! = 24.', aday=[12, 48, 120], adim=12)
T.yaz(D)
