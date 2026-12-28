K = Konu(9, 'denklem-esitsizlik-problemleri', 'Denklem ve Eşitsizlik Problemleri', ['Denklem kurma', 'Yaş ve sayı', 'Yüzde ve ücret', 'Hareket', 'Eşitsizlik', 'Grafikle çözüm', 'Tarife karşılaştırma'], 61, 906,
         testalt=['Denklem kurma', 'Sayı ve yaş', 'Ücret', 'Hareket', 'Eşitsizlik', 'Grafikle çözüm'])
k = K.kutu
def iki(f, g_, x1, y1, ys=1, by=None, ad=('', '')):
    g = G(0, x1, 0, y1, b=20, by=by or 20 / ys)
    for fn, renk in ((f, MAVI), (g_, TURUNCU)):
        b0 = fn(0); g.d(fn(1) - b0, b0, 0, x1, renk)
    g.ex(4, 'gu'); g.ey(8, 'sa'); g.w += 6; return g.svg()
k('Denklem Kurma', 'Bilinmeyene harf ver, cümleyi eşitliğe çevir, çöz ve cevabı kontrol et.',
  tab(['cümle', 'ifade'], ['bir sayının 3 katının 5 fazlası', '3x + 5'], ['bir sayının 5 fazlasının 3 katı', '3(x + 5)']),
  'Cümledeki işlem sırası parantezin yerini belirler.',
  ('Bir sayının 4 katının 7 eksiği 29’dur. Sayı kaçtır?', ['4x − 7 = 29', '4x = 36'], '9'),
  ('Ardışık üç tam sayının toplamı 72 ise en büyüğü kaçtır?', ['x + (x+1) + (x+2) = 72', 'x = 23'], '25'),
  [('2x + 9 = 31 ise x?', '11'), ('Yarısının 6 fazlası 20 olan sayı?', '28'), ('Toplamı 50, farkı 8 olan sayıların büyüğü?', '29')],
  ('“5 eksiğinin 2 katı” ifadesi', 'Önce çıkarma yapılır, sonra 2 ile çarpılır.', '2x − 5', '2(x − 5)'))
k('Sayı ve Yaş Problemleri', 't yıl sonra herkesin yaşı t artar; yaş farkı değişmez.',
  tab(['', 'bugün', '6 yıl sonra'], ['anne', '3x', '3x + 6'], ['kız', 'x', 'x + 6']),
  'İki kişi birlikte yaşlandığı için aradaki fark sabit kalır.',
  ('Bir anne kızının 3 katı yaşındadır; 12 yıl sonra 2 katı olacak. Kız kaç yaşındadır?', ['3x + 12 = 2(x + 12)'], '12'),
  ('Yaşları toplamı 30 olan iki kardeşin 5 yıl sonraki toplamı kaçtır?', ['30 + 2 · 5'], '40'),
  [('4 yıl önce 9 yaşında olan bugün kaç yaşında?', '13'), ('Yaş farkı 7 olanların 20 yıl sonraki farkı?', '7'), ('Toplam 26, biri diğerinden 4 büyük: küçüğü?', '11')],
  ('t yıl sonra toplam yaş kaç artar?', 'Kişi sayısı kadar t eklenir.', 't', 'kişi sayısı · t'))
k('Ücret ve Yüzde Problemleri', 'Sabit ücret + birim ücret × miktar. %p indirim: fiyat × (1 − p/100).',
  formul('taksi: 30 + 25x', '%20 indirim: 0,8 · F'),
  'Sabit kısım bir kez, birim ücret her birim için ödenir.',
  ('Açılışı 40 TL, km’si 22 TL olan takside 172 TL ödeyen kaç km gitmiştir?', ['40 + 22x = 172'], '6 km'),
  ('%25 indirimle 360 TL olan ürünün eski fiyatı nedir?', ['0,75F = 360'], '480 TL'),
  [('200 TL’nin %15’i?', '30 TL'), ('500 TL’ye %10 zam: yeni fiyat?', '550 TL'), ('12 + 3x = 30 ise x?', '6')],
  ('%20 zam + %20 indirim', 'İkinci yüzde yeni fiyat üzerinden hesaplanır.', 'Fiyat aynı', '%4 azalır'))
k('Hareket Problemleri', 'yol = hız × zaman. Karşılaşmada yollar toplanır, yetişmede yollar eşitlenir.',
  formul('karşılıklı: v₁t + v₂t = uzaklık', 'aynı yön: v₁t = v₂t + ara'),
  'Aynı süre boyunca giden araçların aldığı yollar hızlarıyla orantılıdır.',
  ('350 km arayla karşılıklı 80 ve 60 km/sa ile yola çıkan araçlar kaç saatte karşılaşır?', ['140t = 350'], '2,5 saat'),
  ('60 km önde 50 km/sa ile giden aracı 70 km/sa ile giden kaç saatte yakalar?', ['20t = 60'], '3 saat'),
  [('90 km/sa ile 3 saatte yol?', '270 km'), ('240 km’yi 3 saatte alanın hızı?', '80 km/sa'), ('45 dk kaç saattir?', '0,75')],
  ('Yetişmede hızlar toplanır mı?', 'Aynı yönde fark alınır.', '70 + 50', '70 − 50'))
k('Eşitsizlik Problemleri', '“En az” ≥, “en çok” ≤. Negatif sayıyla çarpınca ya da bölünce yön değişir.',
  tab(['söz', 'sembol'], ['en az 5', 'x ≥ 5'], ['en çok 5', 'x ≤ 5'], ['5’ten fazla', 'x > 5'], ['5’ten az', 'x < 5']),
  '−2 < 1 doğrudur; iki tarafı −1 ile çarparsak 2 > −1 olur, yön döner.',
  ('150 TL ile tanesi 18 TL olan defterden 24 TL’lik kalemin yanında en çok kaç tane alınır?', ['24 + 18x ≤ 150', 'x ≤ 7'], '7'),
  ('7 − 3x > 19 eşitsizliğinin çözümü nedir?', ['−3x > 12', 'yön döner'], 'x < −4'),
  [('2x + 1 ≥ 9 ise x?', 'x ≥ 4'), ('−x < 3 ise x?', 'x > −3'), ('40 kg + 5x kg ≤ 75 kg: en çok x?', '7')],
  ('−2x < 8 ise x < −4 mü?', 'Negatife bölünce yön değişir.', 'x < −4', 'x > −4'))
k('Grafikle Çözüm ve Tarife Seçimi', 'İki doğrunun kesim noktası denklemin çözümüdür; hangisi altta ise o tarife ucuzdur.',
  iki(lambda x: x + 4, lambda x: 2 * x, 8, 14, 2) + liste_('mavi: 4 + x &nbsp; turuncu: 2x &nbsp; kesim: x = 4'),
  'Kesimden önce bir, sonra öteki daha az öder.',
  ('A: 100 + 5x, B: 25x TL. Kaç kullanımda eşit olurlar?', ['100 + 5x = 25x'], '5'),
  ('Aynı tarifelerde 8 kullanım için hangisi ucuz?', ['A: 140, B: 200'], 'A'),
  [('3x = x + 10 ise x?', '5'), ('y = 2x + 1 ile y = 7 kesimi?', 'x = 3'), ('50 + 2x < 3x için x?', 'x > 50')],
  ('Sabit ücreti yüksek tarife hep pahalı mı?', 'Birim ücreti düşükse bir yerden sonra ucuzlar.', 'Evet', 'Hayır'))

T = K.T
S(T, 'Bir sayının 5 katının 8 fazlası 63’tür. Sayı kaçtır?', 11, '5x = 55.', (9, 13, 14, 15))
S(T, 'Ardışık dört çift sayının toplamı 100 olduğuna göre en küçüğü kaçtır?', 22, '4x + 12 = 100.', (20, 24, 26, 28))
S(T, 'Bir baba 38, oğlu 8 yaşındadır. Kaç yıl sonra babanın yaşı oğlunun yaşının 3 katı olur?', 7, '38 + t = 3(8 + t).', (5, 6, 8, 10))
S(T, 'İki kardeşin yaşları toplamı 34, farkı 6’dır. Büyük kardeş kaç yaşındadır?', 20, '(34 + 6)/2.', (14, 17, 23, 28))
S(T, 'Üyelik ücreti 250 TL, her ders 90 TL olan bir kursa toplam 1330 TL ödeyen kişi kaç ders almıştır?', 12, '250 + 90n = 1330.', (10, 11, 14, 15))
S(T, '%30 indirimli fiyatı 840 TL olan montun indirimsiz fiyatı kaç TL’dir?', 1200, '0,7F = 840.', (1092, 1120, 1260, 870))
S(T, 'Bir sınıfta kızların sayısı erkeklerin 2 katından 3 eksiktir. Sınıf mevcudu 33 ise kız sayısı kaçtır?', 21, 'e + 2e − 3 = 33, e = 12.', (12, 18, 22, 24))
S(T, '420 km uzaklıktaki iki şehirden aynı anda karşılıklı yola çıkan araçların hızları 75 ve 65 km/sa’tir. Kaç saat sonra karşılaşırlar?', 3, '140t = 420.', (2, 4, 6, 7))
S(T, 'Saatte 4 km yürüyen Elif’ten 1 saat sonra aynı yerden 12 km/sa hızla bisikletle yola çıkan Can, Elif’i yola çıktıktan kaç dakika sonra yakalar?', 30, '12t = 4(t + 1), t = 1/2.', (20, 40, 45, 60))
T.m('3 − 2x ≤ 11 eşitsizliğinin çözüm kümesi hangisidir?', '[−4, ∞)', ['(−∞, −4]', '(−∞, 4]', '[4, ∞)', '(−4, ∞)'], '−2x ≤ 8, x ≥ −4.')
S(T, '4x − 7 &lt; 2x + 9 eşitsizliğini sağlayan en büyük tam sayı kaçtır?', 7, 'x &lt; 8.', (8, 6, 9, 1))
S(T, 'En çok 600 kg taşıyan bir asansöre 75 kg’lık bir görevli ile 35 kg’lık kolilerden en çok kaç tanesi birlikte binebilir?', 15, '75 + 35k ≤ 600.', (14, 16, 17, 13))
S(T, 'Bir öğrencinin ilk üç sınav notu 68, 74 ve 81’dir. Ortalamasının en az 75 olması için dördüncü sınavdan en az kaç almalıdır?', 77, '223 + x ≥ 300.', (75, 76, 78, 80))
T.m('A tarifesi 120 + 2x, B tarifesi 5x TL’dir (x: dakika). Hangi aralıkta A tarifesi daha ucuzdur?', 'x &gt; 40', ['x &lt; 40', 'x &gt; 24', 'x &lt; 24', 'x &gt; 60'], '120 + 2x &lt; 5x.')
T.m('Grafikte mavi doğru y = x + 2, turuncu doğru y = 8 − x’tir. Mavinin turuncudan yukarıda olduğu aralık hangisidir?', 'x &gt; 3', ['x &lt; 3', 'x &gt; 5', 'x &lt; 5', 'x &gt; 2'], 'Kesim x = 3.',
    sekil=(lambda g: (g.cizgi(g.X(0), g.Y(2), g.X(7), g.Y(9), MAVI, 2.4), g.cizgi(g.X(0), g.Y(8), g.X(8), g.Y(0), TURUNCU, 2.4), g.ex(3, 'gu'), g.ey(5, 'gu'), g.svg())[-1])(G(0, 8, 0, 9, b=17)))
S(T, 'Bir otoparkta ilk saat 60 TL, sonraki her saat 25 TL’dir. 185 TL ödeyen araç kaç saat kalmıştır?', 6, '60 + 25(n − 1) = 185.', (5, 7, 4, 8))
S(T, 'Bir çiftlikte tavuk ve koyunların toplam 30 başı ve 84 ayağı vardır. Koyun sayısı kaçtır?', 12, '2t + 4k = 84, t + k = 30.', (18, 10, 14, 16))
S(T, '48 cm’lik bir telle kenarlarından biri diğerinden 6 cm uzun bir dikdörtgen yapılıyor. Kısa kenar kaç cm’dir?', 9, '2(2x + 6) = 48.', (8, 12, 15, 21))
T.o(('a &lt; b &lt; 0 olduğuna göre', 'a + b &lt; 0', 'a · b &lt; 0', '−a &gt; −b'), {1, 3}, 'İki negatifin çarpımı pozitiftir.')
S(T, 'Bir depodaki su her gün 45 L azalıyor. 900 L su bulunan depoda 270 L’den az su kalması için en az kaç gün geçmelidir?', 15, '900 − 45n &lt; 270, n &gt; 14.', (14, 13, 16, 20))
T.acik_uclu('Bir sinemada tam bilet 180 TL, öğrenci bileti 120 TL’dir. 40 bilet satılıp 5760 TL toplanmıştır.', [('x tam bilet sayısı olmak üzere denklemi yaz.', 3), ('Tam ve öğrenci bilet sayılarını bul.', 4), ('Aynı gelire en az kaç öğrenci biletiyle ulaşılırdı?', 3)],
  'a) 180x + 120(40 − x) = 5760.<br>b) x = 16 tam, 24 öğrenci.<br>c) 5760/120 = 48.')
T.acik_uclu('Bir spor salonunda A planı aylık 400 TL ve her giriş 20 TL; B planı ise her giriş 70 TL’dir.', [('n giriş için iki planın ücretini yaz.', 3), ('Ücretlerin eşit olduğu giriş sayısını bul.', 3), ('Bütçesi 900 TL olan biri hangi planla daha çok giriş yapar?', 4)],
  'a) A: 400 + 20n, B: 70n.<br>b) n = 8.<br>c) A: n ≤ 25; B: n ≤ 12. A planı.')
K.bitir('Denklem ve eşitsizlik problemlerinde zor olan işlem değil, cümleyi matematiğe çevirmektir. Yaş, ücret, hareket ve tarife sorularında bu çeviriyi adım adım gösteriyorum.', 'Birinci dereceden denklem ve eşitsizlik çözümü, yüzde, oran.', 'ax + b ≤ c', 'denklem esitsizlik problem ozeti')
