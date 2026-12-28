K = Konu(9, 'sayi-kumeleri', 'Sayı Kümeleri ve İşlem Özellikleri', ['ℕ, ℤ, ℚ, ℝ', 'Ondalık gösterim', 'Sıralama', 'Arada olma', 'Değişme ve birleşme', 'Dağılma', 'Kapalılık'], 41, 903,
         testalt=['ℕ, ℤ, ℚ, ℝ', 'Ondalık gösterim', 'Sıralama', 'Arada olma', 'İşlem özellikleri', 'Dağılma'])
k = K.kutu
def ic():
    c = Sek(320, 176)
    for x, y, w, h, m, d in ((6, 4, 308, 168, 'ℝ', '#eef1fc'), (14, 26, 224, 138, 'ℚ', '#e2e8fb'), (22, 48, 158, 108, 'ℤ', '#d6defa'), (30, 70, 86, 78, 'ℕ', '#c9d4f8')):
        c.dik(x, y, w, h, d, LACIVERT, 1.4, 12); c.yz(x + 14, y + 18, m, LACIVERT, 14)
    c.yz(73, 116, '0, 7', LACIVERT, 13); c.yz(148, 116, '−3', LACIVERT, 13); c.yz(209, 108, f'0,5', LACIVERT, 13); c.yz(209, 128, '−2/3', LACIVERT, 13); c.yz(276, 100, '√2', TURUNCU, 14); c.yz(276, 124, 'π', TURUNCU, 14)
    return c.svg()
k('Sayı Kümeleri', 'ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ. ℚ’da olmayan gerçek sayılara irrasyonel sayı denir.',
  ic(), 'Çıkarma için negatifler, bölme için kesirler, √2 gibi uzunluklar için irrasyoneller gerekir.',
  ('−5, 0, 3/4, √9, √7 sayılarından kaçı tam sayıdır?', ['−5, 0, √9 = 3'], '3'),
  ('Aynı sayılardan hangisi irrasyoneldir?', ['√9 = 3 rasyoneldir'], '√7'),
  [('−8/2 sayısı tam sayı mıdır?', 'Evet'), ('Her tam sayı rasyonel midir?', 'Evet'), ('√16 irrasyonel midir?', 'Hayır')],
  ('Her köklü sayı irrasyonel mi?', 'Tam kare sayıların kökü tam sayıdır.', 'Evet', '√25 = 5'))
k('Ondalık Gösterim', 'Rasyonel sayıların ondalık açılımı ya biter ya da devreder.',
  formul('3/4 = 0,75', f'1/3 = 0,333… = 0,<span style="text-decoration:overline">3</span>'),
  'Bölmede kalanlar sınırlı sayıda olduğu için bir süre sonra tekrar eder.',
  (f'0,<span style="text-decoration:overline">4</span> sayısını kesirle yaz.', ['x = 0,444…', '10x − x = 4'], kesir(4, 9)),
  (f'0,<span style="text-decoration:overline">27</span> sayısını kesirle yaz.', ['100x − x = 27', 'x = 27/99'], kesir(3, 11)),
  [('5/8 ondalık olarak nedir?', '0,625'), ('0,<span style="text-decoration:overline">6</span> kesir olarak nedir?', '2/3'), ('0,101001000… (devretmiyor) rasyonel mi?', 'Hayır')],
  ('π = 22/7 mi?', '22/7 yalnız yaklaşık değerdir; π irrasyoneldir.', 'Eşittir', 'Yaklaşık eşittir'))
k('Sıralama ve Arada Olma', 'İki farklı rasyonel (ya da gerçek) sayının arasında her zaman başka sayılar vardır.',
  formul('a < b ise a < (a + b)/2 < b', '1/3 < 0,35 < 0,4'),
  'Ortalama iki sayının tam ortasına düşer; bunu tekrar tekrar yapabiliriz.',
  ('1/4 ile 1/2 arasında paydası 8 olan bir kesir yaz.', ['2/8 < 3/8 < 4/8'], kesir(3, 8)),
  ('√10 hangi ardışık iki tam sayı arasındadır?', ['9 < 10 < 16'], '3 ile 4'),
  [('−0,5 mi büyük, −0,45 mi?', '−0,45'), ('2 ile 3 arasında bir irrasyonel sayı yaz.', '√5'), ('0,2 ile 0,3’ün ortası kaçtır?', '0,25')],
  ('−3 > −2 mi?', 'Negatiflerde mutlak değeri büyük olan daha küçüktür.', 'Evet', '−3 < −2'))
k('Değişme ve Birleşme', 'Toplama ve çarpmada a ∘ b = b ∘ a ve (a ∘ b) ∘ c = a ∘ (b ∘ c).',
  formul('25 · 37 · 4 = (25 · 4) · 37 = 3700', '8 − 3 ≠ 3 − 8'),
  'Sırayı ve gruplamayı değiştirebildiğimiz için kolay çiftleri önce işleriz; çıkarma ve bölmede bu yapılamaz.',
  ('5 · 49 · 2 işlemini kısa yoldan yap.', ['(5 · 2) · 49'], '490'),
  ('(20 − 8) − 2 ile 20 − (8 − 2) eşit mi?', ['10 ve 14'], 'Eşit değil'),
  [('125 · 13 · 8 kaçtır?', '13 000'), ('37 + 58 + 63 kaçtır?', '158'), ('24 : 6 = 6 : 24 mü?', 'Hayır')],
  ('Bölmede sıra değişir mi?', 'Bölme değişmeli değildir.', '12 : 4 = 4 : 12', '3 ≠ 1/3'))
k('Dağılma Özelliği', 'a · (b + c) = a·b + a·c',
  yanyana_(formul('7 · 102 = 700 + 14 = 714'), formul('3 · (x + 5) = 3x + 15')),
  'Eni a, boyu b + c olan dikdörtgen iki parçaya bölünür; toplam alan değişmez.',
  ('6 · 98 işlemini dağılma ile yap.', ['6 · (100 − 2)'], '588'),
  ('2(x − 3) + 4x ifadesini sadeleştir.', ['2x − 6 + 4x'], '6x − 6'),
  [('9 · 1001 kaçtır?', '9009'), ('−(a − b) nedir?', '−a + b'), ('5x + 5y ifadesini çarpan biçiminde yaz.', '5(x + y)')],
  ('−2(x − 4) işlemi', 'Eksi, parantezdeki iki terime de dağılır.', '−2x − 8', '−2x + 8'))
k('Etkisiz, Ters Eleman ve Kapalılık', '0 toplamanın, 1 çarpmanın etkisizidir. a’nın toplama tersi −a, a ≠ 0 için çarpma tersi 1/a’dır. Sonuç hep aynı kümedeyse küme o işleme göre kapalıdır.',
  tab(['küme', 'toplama', 'çıkarma', 'çarpma'], ['ℕ', '✓', '✗', '✓'], ['ℤ', '✓', '✓', '✓']),
  'Kapalı olmayan kümede tek bir karşı örnek yeter: 2 − 5 = −3 doğal sayı değildir.',
  ('2/5 sayısının toplama ve çarpma tersini yaz.', ['toplama: −2/5', 'çarpma: 5/2'], '−2/5 ve 5/2'),
  ('Tek tam sayılar toplamaya göre kapalı mıdır?', ['3 + 5 = 8 çift'], 'Kapalı değildir'),
  [('0’ın çarpma tersi var mı?', 'Yoktur'), ('Çift sayılar çarpmaya göre kapalı mı?', 'Evet'), ('ℤ bölmeye göre kapalı mı?', 'Hayır')],
  ('Bir örnek doğruysa özellik kanıtlanmış mı olur?', 'Kanıt her sayı için gösterilmelidir; tek karşı örnek ise çürütür.', 'Evet', 'Hayır'))

T = K.T
T.m('Aşağıdakilerden hangisi irrasyonel sayıdır?', '√12', ['√36', '0,75', '−9/3', '2,4444…'], '12 tam kare değildir.')
S(T, '{−7, −2/3, 0, √4, √5, π, 5/1} kümesinde kaç tane tam sayı vardır?', 4, '−7, 0, √4, 5.', (3, 5, 6, 2))
T.m('Aşağıdakilerden hangisi <b>yanlıştır</b>?', 'Her rasyonel sayı bir tam sayıdır.', ['Her doğal sayı bir tam sayıdır.', 'Her tam sayı rasyoneldir.', 'Her rasyonel sayı gerçek sayıdır.', 'Her irrasyonel sayı gerçek sayıdır.'], '1/2 karşı örnektir.')
assert F(5, 9) + F(4, 9) == 1
T.m('0,<span style="text-decoration:overline">5</span> + 4/9 işleminin sonucu aşağıdakilerden hangisidir?', '1', ['0,9', '0,99', '8/9', '10/9'], '5/9 + 4/9 = 1.')
assert F(18, 99) == F(2, 11)
T.m('0,<span style="text-decoration:overline">18</span> sayısına eşit kesir hangisidir?', kesir(2, 11), [kesir(9, 50), kesir(1, 6), kesir(18, 100), kesir(2, 9)], '18/99 = 2/11.')
T.m('a = −5/6, b = −4/5, c = −0,9 sayıları için doğru sıralama hangisidir?', 'c &lt; a &lt; b', ['a &lt; b &lt; c', 'b &lt; a &lt; c', 'c &lt; b &lt; a', 'a &lt; c &lt; b'], '−0,9 &lt; −0,833… &lt; −0,8.')
T.m('1/3 ile 1/2 arasında olan sayı aşağıdakilerden hangisidir?', '0,4', ['0,3', '0,55', '0,25', '0,6'], '0,333… &lt; 0,4 &lt; 0,5.')
S(T, '√30 ile √110 arasında kaç tam sayı vardır?', 5, '6, 7, 8, 9, 10.', (3, 4, 6, 7))
S(T, '2/7 ile 5/7 arasında, paydası 14 olan ve sadeleşmemiş biçimde yazılan kaç kesir vardır (uçlar hariç)?', 5, '4/14 &lt; k/14 &lt; 10/14: k = 5…9.', (2, 3, 4, 6))
T.m('25 · 17 · 4 = (25 · 4) · 17 eşitliğinde hangi özellikler kullanılmıştır?', 'Değişme ve birleşme', ['Yalnız dağılma', 'Etkisiz ve ters eleman', 'Yalnız kapalılık', 'Dağılma ve ters eleman'], 'Sıra ve gruplama değişmiştir.')
S(T, '47 · 36 + 47 · 64 işleminin sonucu kaçtır?', 47 * 36 + 47 * 64, '47 · 100.', (4600, 4747, 5700, 3600))
S(T, '8 · 999 işleminin sonucu kaçtır?', 7992, '8000 − 8.', (7991, 8008, 7982, 8992))
T.m('5(2x − 3) − 2(x − 4) ifadesinin en sade biçimi hangisidir?', '8x − 7', ['8x − 23', '12x − 7', '8x − 19', '8x + 7'], '10x − 15 − 2x + 8.')
assert all(5*(2*x-3)-2*(x-4) == 8*x-7 for x in range(-3, 4))
T.m('Aşağıdaki kümelerden hangisi çıkarma işlemine göre kapalıdır?', 'Tam sayılar', ['Doğal sayılar', 'Pozitif tam sayılar', 'Tek tam sayılar', 'Pozitif rasyonel sayılar'], 'İki tam sayının farkı tam sayıdır.')
T.m('Aşağıdakilerden hangisi “iki irrasyonel sayının toplamı irrasyoneldir” ifadesine <b>karşı örnektir</b>?', '√2 + (−√2)', ['√2 + √3', '√2 + √2', '√5 + 1', '2 + 3'], 'Toplam 0, rasyoneldir.')
T.m('a ∘ b = a + b − 3 işleminde etkisiz eleman kaçtır?', '3', ['0', '−3', '1', '6'], 'a + e − 3 = a ise e = 3.')
S(T, 'a ∘ b = a + b − 3 işleminde 8’in tersi kaçtır?', -2, '8 + x − 3 = 3 ise x = −2.', (-8, 2, -5, 11), yaz=lambda v: ond(v))
T.o(('x ve y tek tam sayılar olsun. Buna göre', 'x + y çifttir.', 'x · y tektir.', 'x − y tektir.'), {1, 2}, 'Farkları çifttir: 5 − 3 = 2.')
S(T, 'x · y = 12 ve x · z = 8 olduğuna göre x · (y + z) kaçtır?', 20, 'Dağılma: 12 + 8.', (4, 10, 24, 96))
T.o(('a rasyonel, b irrasyonel olsun. Buna göre', 'a + b irrasyoneldir.', 'a · b her zaman irrasyoneldir.', 'b − a irrasyoneldir.'), {1, 3}, 'a = 0 ise a · b = 0 rasyoneldir.')
T.acik_uclu('x = 0,<span style="text-decoration:overline">7</span> ve y = 2/9 veriliyor.', [('x’i kesir olarak yaz.', 3), ('x + y toplamını bul ve hangi sayı kümelerinde olduğunu yaz.', 4), ('x ile 1 arasında bir rasyonel sayı yaz.', 3)],
  'a) 7/9.<br>b) 7/9 + 2/9 = 1: ℕ, ℤ, ℚ, ℝ.<br>c) örneğin 8/9.')
T.acik_uclu('“Ardışık iki tam sayının toplamı tektir.” ifadesi veriliyor.', [('İki örnek yaz.', 2), ('Sayıları n ve n + 1 alarak ifadeyi gerekçele.', 5), ('“Ardışık iki tam sayının çarpımı tektir” ifadesine karşı örnek ver.', 3)],
  'a) 2 + 3 = 5; 7 + 8 = 15.<br>b) n + (n + 1) = 2n + 1, tektir.<br>c) 2 · 3 = 6 çifttir.')
K.bitir('Doğal sayılardan gerçek sayılara kadar kümeleri, sıralamayı ve işlem özelliklerini bir arada ele alıyorum: hangi sayı nerede durur, bir özellik ne zaman geçerlidir, karşı örnek nasıl verilir.', 'Kesirler, ondalık gösterim, tam sayılarda işlemler.', 'ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ', 'sayi kumeleri')
