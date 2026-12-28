K = Konu(10, 'bolunebilme', 'Bölünebilme ve Kalanlar', ['Kalanlı bölme', '2, 5, 10', '4 ve 8', '3 ve 9', 'Birleşik kurallar', 'Kalan aritmetiği', 'Basamak problemleri'], 201, 1006,
         testalt=['Kalanlı bölme', '2, 4, 5, 8, 10', '3 ve 9', 'Kalan bulma', 'Basamak', 'Problemler'])
k = K.kutu
k('Kalanlı Bölme', 'a = b · q + r, 0 ≤ r < b.',
  formul('47 = 5 · 9 + 2', 'bölünen = bölen · bölüm + kalan'),
  'Kalan bölene eşit ya da büyük olsaydı bölen bir kez daha çıkarılabilirdi.',
  ('Bölen 8, bölüm 13, kalan 5 ise bölünen?', ['8 · 13 + 5'], '109'),
  ('Bölen 7 iken kalan hangi değerleri alabilir?', ['0 ≤ r < 7'], '0, 1, …, 6'),
  [('100 : 9 kalanı?', '1'), ('Kalan 0 ise ne denir?', 'Tam bölünür'), ('Bölen 6, en büyük kalan?', '5')],
  ('29 = 5 · 4 + 9 yazımı', 'Kalan bölenden küçük olmalıdır.', 'kalan 9', '29 = 5 · 5 + 4'))
k('2, 5 ve 10 ile Kalan', 'Yalnız birler basamağı yeter: 2 ve 5 için birler basamağının kalanı; 10 için birler basamağının kendisi.',
  tab(['sayı', ':2', ':5', ':10'], ['3 478', '0', '3', '8'], ['915', '1', '0', '5']),
  '10, hem 2’ye hem 5’e bölünür; onlar ve üstü basamaklar kalan bırakmaz.',
  ('7 236 sayısının 5 ile bölümünden kalan?', ['6 : 5'], '1'),
  ('4a7 sayısının 10 ile kalanı?', ['birler basamağı'], '7'),
  [('128’in 2 ile kalanı?', '0'), ('999’un 5 ile kalanı?', '4'), ('Son rakam 0 veya 5: neye tam bölünür?', '5')],
  ('5 ile kalanda rakam toplamı', '5 için yalnız birler basamağına bakılır.', 'rakam toplamı', 'birler basamağı'))
k('4 ve 8 ile Kalan', '4 için son iki basamağın, 8 için son üç basamağın kalanı alınır.',
  formul('5 1<u>38</u> : 4 → 38 = 36 + 2', '7 <u>125</u> : 8 → 125 = 120 + 5'),
  '100 sayısı 4’e, 1000 sayısı 8’e tam bölündüğünden üst basamaklar kalan bırakmaz.',
  ('6 714 sayısının 4 ile kalanı?', ['14 : 4'], '2'),
  ('23 432 sayısının 8 ile kalanı?', ['432 = 8 · 54'], '0'),
  [('1 000 4 ile bölünür mü?', 'Evet'), ('5 003’ün 4 ile kalanı?', '3'), ('9 010’un 8 ile kalanı?', '2')],
  ('4 için yalnız son rakam', 'Son iki basamak gerekir: 14 ≠ 4.', 'son rakam', 'son iki basamak'))
k('3 ve 9 ile Kalan', 'Sayının rakamları toplamının 3’e (9’a) bölümünden kalan, sayının kalanıdır.',
  formul('4 728: 4+7+2+8 = 21', '21 : 3 → 0 &nbsp;&nbsp; 21 : 9 → 3'),
  '10, 100, 1000… 9’a bölününce 1 kalır; her rakam kalana kendisi kadar katkı yapar.',
  ('5 2a1 sayısı 9 ile tam bölünüyorsa a?', ['8 + a = 9'], '1'),
  ('12 345’in 3 ile kalanı?', ['rakam toplamı 15'], '0'),
  [('2 222’nin 9 ile kalanı?', '8'), ('111 3 ile bölünür mü?', 'Evet'), ('9’a bölünen her sayı 3’e bölünür mü?', 'Evet')],
  ('3’e bölünen her sayı 9’a da bölünür', '12 üçe bölünür, dokuza bölünmez.', 'Her zaman', 'Tersi doğru'))
k('Birleşik Kurallar', 'Aralarında asal iki sayıya tam bölünen sayı çarpımlarına da tam bölünür: 15 → 3 ve 5; 36 → 4 ve 9.',
  tab(['bölen', 'kontrol'], ['15', '3 ve 5'], ['18', '2 ve 9'], ['36', '4 ve 9'], ['40', '5 ve 8']),
  'Aralarında asal çarpanlar birbirinden bağımsız koşullardır.',
  ('423a dört basamaklı sayısı 15 ile bölünüyorsa a kaçtır?', ['5 için a = 0 ya da 5', '9 + a, 3’ün katı olmalı'], '0'),
  ('720 sayısı 36 ile bölünür mü?', ['20 → 4 ✓, 9 ✓'], 'Evet'),
  [('45 için hangi ikili?', '5 ve 9'), ('24 için hangi ikili?', '3 ve 8'), ('12 için 2 ve 6 olur mu?', 'Hayır, 3 ve 4')],
  ('36 için 6 ve 6 kontrolü', 'Kontrol edilen sayılar aralarında asal olmalıdır.', '6 ve 6', '4 ve 9'))
k('Kalanlarla İşlem', 'Toplamın ve çarpımın kalanı, kalanların toplamı ve çarpımından bulunur.',
  formul('a : 7 kalanı 3, b : 7 kalanı 5', '(a+b) → 8 → 1 &nbsp;&nbsp; (a·b) → 15 → 1'),
  'Bölenin katları sonucu etkilemez; yalnız kalanlar iz bırakır.',
  ('x’in 9 ile kalanı 4 ise 3x’in kalanı?', ['12 : 9'], '3'),
  ('n’nin 5 ile kalanı 2 ise n²’nin kalanı?', ['4'], '4'),
  [('kalanlar 6 ve 6, bölen 8: toplamın kalanı?', '4'), ('x kalanı 1 ise x¹⁰?', '1'), ('Saat 14’ten 50 saat sonra?', '16')],
  ('Kalanı bölenden büyük bırakmak', 'Sonuç yeniden bölüne indirgenir.', '8', '1'))

T = K.T
S(T, 'Bir sayı 12 ile bölündüğünde bölüm 25, kalan 7’dir. Sayı kaçtır?', 307, '300 + 7.', (293, 300, 312, 182))
S(T, '58 371 sayısının 4 ile bölümünden kalan kaçtır?', 58371 % 4, '71 = 68 + 3.', (0, 1, 2, 4))
S(T, '47 258 sayısının 9 ile bölümünden kalan kaçtır?', 47258 % 9, 'Rakam toplamı 26.', (2, 5, 7, 6))
S(T, '6 135 746 sayısının 8 ile bölümünden kalan kaçtır?', 6135746 % 8, '746 = 744 + 2.', (0, 4, 6, 5))
T.m('Aşağıdakilerden hangisi 3 ile tam bölünür fakat 9 ile bölünmez?', '5 1 2 4', ['4 5 9 9', '3 6 9', '8 1 0', '2 7 0 0'], '5+1+2+4 = 12.')
S(T, '7a4 üç basamaklı sayısı 9 ile tam bölünüyorsa a kaçtır?', 7, '11 + a = 18.', (2, 5, 6, 9))
S(T, '35a4 sayısı 4 ile tam bölünüyorsa a’nın alabileceği değerlerin sayısı kaçtır?', len([a for a in range(10) if int(f'35{a}4') % 4 == 0]), 'a = 0, 2, 4, 6, 8.', (2, 3, 4, 6))
S(T, '2a6b sayısı 10 ile tam bölünüyor ve 3 ile bölümünden kalan 1’dir. a’nın alabileceği değerler toplamı kaçtır?', sum(a for a in range(10) if (2 + a + 6) % 3 == 1), 'b = 0; a = 2, 5, 8.', (12, 18, 9, 7))
S(T, '41a2 sayısı 3 ile bölünebiliyorsa a’nın alabileceği en büyük rakam kaçtır?', 8, '7 + a 3’ün katı.', (2, 5, 7, 9))
T.m('Aşağıdakilerden hangisi 45 ile tam bölünür?', '6 3 4 5', ['5 4 3 0 5', '1 2 3 5', '9 9 0 9', '4 5 4 6'], '5’e ve 9’a bölünür: 6+3+4+5 = 18.')
S(T, 'x’in 11 ile bölümünden kalan 8 ise 2x + 3’ün 11 ile bölümünden kalan kaçtır?', 8, '19 → 8.', (3, 5, 9, 19))
S(T, 'a’nın 7 ile kalanı 4, b’nin 7 ile kalanı 6 ise a · b’nin 7 ile kalanı kaçtır?', 3, '24 → 3.', (1, 2, 4, 10))
S(T, '4 ile bölümünden 3, 5 ile bölümünden 4 kalanını veren en küçük doğal sayı kaçtır?', 19, 'x + 1, 20’nin katı.', (9, 14, 23, 39))
S(T, 'Bugün salıysa 100 gün sonrası hangi günün sırasıdır? (pazartesi = 1 … pazar = 7)', (2 - 1 + 100) % 7 + 1, '100 = 14·7 + 2: perşembe.', (1, 2, 3, 5))
S(T, '250 yumurta 8’li kolilere konuluyor. En az kaç yumurta daha gerekir ki açıkta kalmasın?', 6, '250 = 8·31 + 2.', (2, 4, 8, 5))
S(T, 'İki basamaklı kaç doğal sayı hem 4 hem 5 ile tam bölünür?', len([n for n in range(10, 100) if n % 20 == 0]), '20, 40, 60, 80.', (3, 5, 9, 18))
T.o(('n = 3 960 için', '8 ile tam bölünür.', '9 ile tam bölünür.', '11 rakam kuralı olmadan 5 ile bölünür.'), {1, 2, 3}, '960 = 8·120; rakam toplamı 18; sonu 0.')
S(T, 'Bir sayının 9 ile bölümünden kalan 7’dir. Sayının 3 ile bölümünden kalan kaçtır?', 1, '7 : 3.', (0, 2, 4, 7))
S(T, '123 123 sayısının 5 ile ve 10 ile bölümünden kalanların toplamı kaçtır?', 6, '3 + 3.', (3, 5, 8, 9))
S(T, '5 ile bölündüğünde 2 kalanı veren en büyük üç basamaklı sayı kaçtır?', 997, '995 + 2.', (992, 995, 998, 999))
T.acik_uclu('4a3b dört basamaklı sayısı 5 ile bölümünden 2 kalanını veriyor ve 9 ile tam bölünüyor.', [('b’nin alabileceği değerleri yaz.', 3), ('Her b için a’yı bul.', 4), ('Oluşan sayıları yaz ve 4 ile kalanlarını bul.', 3)],
  'a) 2 ve 7.<br>b) b = 2: a = 0 ya da 9; b = 7: a = 4.<br>c) 4032 (0), 4932 (0), 4437 (1).')
T.acik_uclu('Bir okulda öğrenciler 6’şarlı, 8’erli ve 9’arlı sıraya girdiğinde her defasında 5 kişi artıyor. Mevcut 200 ile 300 arasındadır.', [('6, 8 ve 9’un EKOK’unu bul.', 3), ('Öğrenci sayısını bul.', 4), ('Bu sayının 11’li sıralarda kaç kişi artar?', 3)],
  'a) 72.<br>b) 3 · 72 + 5 = 221.<br>c) 221 = 11 · 20 + 1: 1 kişi.')
K.bitir('Bölme yapmadan kalanı bulmak mümkündür. 2, 3, 4, 5, 8, 9 ve 10 kurallarının neden çalıştığını, kalanlarla toplama-çarpmayı ve basamak problemlerini anlatıyorum.', 'Bölme işlemi, basamak değeri, asal çarpanlar.', 'a = b · q + r', 'bolunebilme ve kalanlar')
