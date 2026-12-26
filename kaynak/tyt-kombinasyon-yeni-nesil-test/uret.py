"""TYT Kombinasyon testi (30 soru)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from tyt_yardim import *
from math import comb as C

T = TYT('tyt-kombinasyon-yeni-nesil-test', 'Kombinasyon',
        ['Kombinasyon kavramı', 'Seçme problemleri', 'Geometrik sayma', 'Gruplara ayırma', 'Pascal ve Binom'], 17)
def sec(n, r, k=lambda s: True): return sum(1 for s in combinations(range(n), r) if k(s))
def soru(m, d, c, sekil='', sor='', aday=(), adim=1): T.n(m, d, c, sekil, sor, aday=aday, adim=adim)

soru('7 kişilik bir gruptan 3 kişilik bir ekip kaç farklı biçimde seçilebilir?', sec(7, 3), 'C(7, 3) = 35.', adim=7, aday=[21, 210])
soru('C(8, 2) + C(8, 8) işleminin sonucu kaçtır?', C(8, 2) + 1, '28 + 1 = 29.')
n = next(n for n in range(2, 40) if C(n, 2) == 45)
soru('C(n, 2) = 45 olduğuna göre n kaçtır?', n, 'n(n − 1) = 90 → n = 10.')
n = next(n for n in range(5, 30) if C(n, 3) == C(n, 5))
soru('C(n, 3) = C(n, 5) olduğuna göre n kaçtır?', n, 'n = 3 + 5 = 8.')
soru('Bir toplantıdaki 9 kişinin her biri diğerleriyle birer kez tokalaşıyor. Toplam kaç tokalaşma olur?', C(9, 2), 'C(9, 2) = 36.', adim=9, aday=[18, 72])
n = next(n for n in range(2, 40) if C(n, 2) == 66)
soru('Her takımın diğer takımlarla birer kez karşılaştığı bir turnuvada 66 maç oynanmıştır. Turnuvaya kaç takım katılmıştır?', n, 'C(n, 2) = 66 → n = 12.')
soru('5 kız ve 4 erkek arasından 2 kız ve 2 erkekten oluşan bir ekip kaç farklı biçimde seçilebilir?', C(5, 2) * C(4, 2), '10 · 6 = 60.', adim=10, aday=[16, 126])
s = sec(9, 3, lambda s: any(x < 4 for x in s))
soru('4’ü kız 9 öğrenciden 3 kişi seçilecektir. Seçilenlerde en az bir kız olması koşuluyla kaç farklı seçim yapılır?', s, 'C(9, 3) − C(5, 3) = 84 − 10 = 74.', adim=10, aday=[40, 84])
soru('8 kişi arasından, içinde Ali’nin bulunduğu 4 kişilik bir ekip kaç farklı biçimde kurulabilir?', sec(8, 4, lambda s: 0 in s), 'C(7, 3) = 35.', adim=7, aday=[70, 56])
soru('8 kişi arasından, Ali ile Ece’nin birlikte bulunmadığı 3 kişilik kaç ekip kurulabilir?', sec(8, 3, lambda s: not (0 in s and 1 in s)), '56 − 6 = 50.', adim=2, aday=[36, 56])
soru('Bir sınavda 8 sorudan 5’i yanıtlanacaktır. İlk iki sorunun yanıtlanması zorunlu olduğuna göre kaç farklı seçim yapılabilir?', sec(8, 5, lambda s: 0 in s and 1 in s), 'C(6, 3) = 20.', adim=5, aday=[56, 10])
soru('Bir dondurmacıda 6 çeşit dondurma vardır. Farklı çeşitlerden iki toplu bir külah kaç farklı biçimde hazırlanabilir? (Topların sırası önemsiz.)', C(6, 2), 'C(6, 2) = 15.', adim=3, aday=[12, 30, 36])
soru('Şekilde bir çember üzerinde 7 nokta verilmiştir.', C(7, 2), 'C(7, 2) = 21.', cember_noktalar(7), 'Uçları bu noktalar olan kaç kiriş çizilebilir?', adim=7, aday=[14, 42])
soru('Şekildeki çember üzerinde 7 nokta vardır.', C(7, 3), 'C(7, 3) = 35.', cember_noktalar(7), 'Köşeleri bu noktalar olan kaç üçgen çizilebilir?', adim=7, aday=[21, 210])
c = Cizim(260, 108)
c.cizgi(8, 20, 252, 20); c.cizgi(8, 88, 252, 88); c.yazi(250, 12, 'd₁', 12); c.yazi(250, 104, 'd₂', 12)
for i in range(4): c.daire(40 + 55 * i, 20, 4.5, MAVI, MAVI)
for i in range(3): c.daire(62 + 66 * i, 88, 4.5, TURUNCU, TURUNCU)
soru('Paralel d₁ doğrusu üzerinde 4, d₂ doğrusu üzerinde 3 nokta vardır.', C(7, 3) - C(4, 3) - 1, '35 − 4 − 1 = 30.', c.svg(),
     'Köşeleri bu noktalardan seçilen kaç üçgen çizilebilir?', adim=2, aday=[35, 12])
def cizgiler(m, n):
    c = Cizim(240, 130)
    for i in range(m): c.cizgi(14, 22 + i * 86 / (m - 1), 226, 22 + i * 86 / (m - 1))
    for j in range(n): c.cizgi(40 + j * 160 / (n - 1), 6, 40 + j * 160 / (n - 1), 124, MAVI)
    return c.svg()
soru('Şekilde 3 yatay ve 4 dikey doğru çizilmiştir.', C(3, 2) * C(4, 2), 'C(3, 2) · C(4, 2) = 18.', cizgiler(3, 4), 'Şekilde toplam kaç dikdörtgen vardır?', adim=3, aday=[6, 12])
soru('Bir düzlemde herhangi üçü doğrusal olmayan 6 nokta vardır. Bu noktalardan geçen kaç farklı doğru çizilebilir?', C(6, 2), 'C(6, 2) = 15.', adim=3, aday=[12, 30])
soru('Altıgenin köşegen sayısı kaçtır?', C(6, 2) - 6, 'C(6, 2) − 6 = 9.', '<svg class="graf" viewBox="0 0 130 116" width="130" height="116"><polygon points="35,8 95,8 126,58 95,108 35,108 4,58" fill="#dfe5ff" stroke="#0b1a7a" stroke-width="1.8"/></svg>', adim=3)
soru('En fazla kaç noktada kesişecekleri soruluyor: farklı 5 doğru en çok kaç noktada kesişir?' if False else 'Düzlemdeki farklı 5 doğru en çok kaç noktada kesişir?', C(5, 2), 'C(5, 2) = 10.', adim=2)
soru('6 kişi 3’er kişilik iki odaya (A ve B odaları) kaç farklı biçimde yerleştirilebilir?', C(6, 3), 'C(6, 3) = 20.', adim=5, aday=[10, 40])
soru('6 kişi adsız iki gruba, her grupta 3 kişi olacak biçimde kaç farklı ayrılabilir?', C(6, 3) // 2, '20/2 = 10.', adim=5, aday=[20, 40])
soru('5 farklı oyuncak 2 çocuğa, birine 2 diğerine 3 tane verilecek biçimde kaç farklı paylaştırılabilir?', 2 * C(5, 2), 'Kimin 2 alacağı 2, seçim C(5, 2) → 20.', adim=5, aday=[10, 40])
soru('{1, 2, 3, 4, 5, 6} kümesinin en az 4 elemanlı alt küme sayısı kaçtır?', C(6, 4) + C(6, 5) + 1, '15 + 6 + 1 = 22.', adim=3, aday=[15, 42])
s = sec(9, 3, lambda s: sum(x + 1 for x in s) % 2 == 1)
soru('1’den 9’a kadar numaralanmış kartlardan 3 tanesi seçiliyor. Kaç seçimde numaralar toplamı tektir?', s, f'Üç tek (10) veya bir tek iki çift (30) → {s}.',
     serit([(str(i), 1, DOLGU if i % 2 else '#ffe6cc') for i in range(1, 10)]), adim=4, aday=[44, 84])
soru('Aşağıda bir Pascal üçgeninin ilk satırları verilmiştir.', 10 + 10, '5. satır 1 5 10 10 5 1 → A = B = 10.',
     '<div style="text-align:center;line-height:1.7;font-weight:700">1<br>1 &nbsp; 1<br>1 &nbsp; 2 &nbsp; 1<br>1 &nbsp; 3 &nbsp; 3 &nbsp; 1<br>1 &nbsp; 4 &nbsp; 6 &nbsp; 4 &nbsp; 1<br>1 &nbsp; 5 &nbsp; A &nbsp; B &nbsp; 5 &nbsp; 1</div>', 'Buna göre A + B kaçtır?', adim=2, aday=[10, 16])
soru('(x + 2)⁵ açılımında kaç terim vardır?', 6, 'n + 1 = 6.')
soru('(x + y)⁷ açılımının katsayılar toplamı kaçtır?', 2**7, '2⁷ = 128.', adim=32, aday=[64, 14])
soru('(x + 2)⁴ açılımında x² teriminin katsayısı kaçtır?', C(4, 2) * 4, 'C(4, 2) · 2² = 24.', adim=4, aday=[6, 12, 32])
s = sec(10, 3, lambda s: sum(1 for x in s if x < 4) == 1)
soru('Bir torbadaki 10 ampulden 4’ü bozuktur. 3 ampul seçildiğinde tam 1 tanesinin bozuk olduğu kaç farklı seçim vardır? (B: bozuk, S: sağlam)', s, 'C(4, 1) · C(6, 2) = 60.',
     torba([(4, '#ddd', 'B'), (6, '#ffe27a', 'S')]), '', adim=10, aday=[36, 120])
soru('5 evli çift arasından, aralarında evli çift bulunmayan 2 kişi kaç farklı biçimde seçilebilir?', sec(10, 2, lambda s: s[0] // 2 != s[1] // 2), 'C(10, 2) − 5 = 40.', adim=5, aday=[45, 20])
T.yaz(D)
