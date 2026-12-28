K = Konu(10, 'sayma-stratejileri', 'Sayma Stratejileri', ['Toplama ilkesi', 'Çarpma ilkesi', 'Ağaç ve liste', 'Sıralama', 'Seçme', 'Koşullu sayma', 'Tümleyenden sayma'], 271, 1013,
         testalt=['Toplama-çarpma', 'Sıralama', 'Seçme', 'Basamak', 'Koşullu durumlar', 'Tümleyen'])
k = K.kutu
k('Toplama İlkesi', 'Birbirinden ayrık seçeneklerden yalnız biri yapılacaksa sayılar toplanır.',
  formul('3 otobüs + 2 tren = 5 yol'), 'Her yol ayrı bir durumdur; iki kez sayılmaz.',
  ('4 çorba veya 6 salatadan biri seçilecek. Kaç seçenek?', ['4 + 6'], '10'),
  ('1–20 arasında 3’e veya 7’ye bölünen kaç sayı var?', ['6 + 2, ortak yok'], '8'),
  [('5 roman ya da 3 şiir: 1 kitap?', '8'), ('Ortak eleman varsa ne yapılır?', 'Bir kez çıkarılır'), ('“Ya da” hangi işlem?', 'Toplama')],
  ('Ortak olanı iki kez saymak', 'Ortak durumlar bir kez çıkarılır.', '6 + 4', '6 + 4 − ortak'))
k('Çarpma İlkesi', 'Arka arkaya yapılan seçimlerde seçenek sayıları çarpılır.',
  agac([['G', 'P'], ['1', '2', '3']]), 'İlk seçimin her sonucu için ikinci seçim yeniden yapılır.',
  ('3 gömlek 4 pantolonla kaç kombin?', ['3 · 4'], '12'),
  ('A’dan B’ye 3, B’den C’ye 5 yol varsa A–C?', ['3 · 5'], '15'),
  [('2 madeni para sonucu?', '4'), ('2 zar sonucu?', '36'), ('3 basamaklı şifre, 0–9 tekrar serbest?', '1000')],
  ('“Ve” için toplamak', 'Seçimler birlikte yapılıyorsa çarpılır.', '3 + 4', '3 · 4'))
k('Ağaç ve Liste ile Sayma', 'Durumlar küçükse ağaç ya da düzenli listeyle tek tek gösterilir.',
  liste_('ABC harflerinin sıralanışları:', 'ABC, ACB, BAC, BCA, CAB, CBA'),
  'Düzenli sıra izlenirse hiçbir durum atlanmaz, tekrar edilmez.',
  ('1, 2, 3 ile rakamları farklı iki basamaklı sayılar?', ['12 13 21 23 31 32'], '6'),
  ('Yazı-tura üç kez atılıyor. Kaç sonuç?', ['2 · 2 · 2'], '8'),
  [('AB harflerinin sıralanışı?', '2'), ('İki zarda toplamı 4 olan?', '3'), ('Üç kişiden ikisi: kaç çift?', '3')],
  ('Rastgele yazıp saymak', 'Sistemli liste eksik ve tekrarı önler.', 'gelişigüzel', 'sırayla'))
k('Sıralama', 'n farklı nesne yan yana n · (n − 1) · … · 1 = n! biçimde dizilir.',
  tab(['n', '1', '2', '3', '4', '5'], ['n!', '1', '2', '6', '24', '120']),
  'İlk yere n, sonraki yere n − 1 seçenek kalır.',
  ('4 kitap rafa kaç farklı biçimde dizilir?', ['4!'], '24'),
  ('5 kişiden başkan ve yardımcı?', ['5 · 4'], '20'),
  [('3!', '6'), ('6 · 5 · 4?', '120'), ('5 kişi sıraya?', '120')],
  ('5! = 5 · 4 = 20', 'Çarpım 1’e kadar sürer.', '20', '120'))
k('Seçme', 'Sıranın önemsiz olduğu seçimlerde, sıralı sayım tekrar sayısına bölünür.',
  formul('5 kişiden 2 kişilik ekip: (5 · 4) / 2 = 10'), 'AB ile BA aynı ekiptir; her ekip iki kez sayılır.',
  ('6 kişi birbiriyle birer kez tokalaşırsa?', ['6 · 5 / 2'], '15'),
  ('4 renkten 2’si seçilecek. Kaç yol?', ['4 · 3 / 2'], '6'),
  [('7 takım birer maç?', '21'), ('5 noktadan doğru (doğrusal üçlü yok)?', '10'), ('3 kişiden 2’li ekip?', '3')],
  ('Ekip seçiminde sırayı saymak', 'Görev yoksa sıra önemsizdir.', '30', '15'))
k('Koşullu Sayma', 'Kısıtlı yer önce doldurulur.',
  formul('rakamları farklı 3 basamaklı çift sayı (1,2,3,4,5)', '2 · 4 · 3 = 24'),
  'Kısıt en son bırakılırsa seçenek sayısı önceki seçime bağlı kalır.',
  ('0, 1, 2, 3 ile rakamları farklı üç basamaklı sayı?', ['yüzler 3, sonra 3, 2'], '18'),
  ('5 kişi sırada, A başta olmalı. Kaç dizi?', ['kalan 4!'], '24'),
  [('Yan yana 2 kişi bir blok: 4 kişi?', '12'), ('Sondaki yer için 3 seçenek, kalan 3!?', '18'), ('0 başa gelir mi?', 'Gelmez')],
  ('Sayının başına 0 koymak', 'Üç basamaklı sayı 0 ile başlamaz.', '4 · 3 · 2', '3 · 3 · 2'))
k('Tümleyenden Sayma', 'İstenen = tüm durumlar − istenmeyenler. “En az bir” sorularında kullanışlıdır.',
  formul('2 zar: en az bir 6 → 36 − 25 = 11'), 'İstenmeyen durumları saymak çoğu zaman daha kısadır.',
  ('3 para atışında en az bir tura?', ['8 − 1'], '7'),
  ('İki basamaklı sayılardan rakamları farklı olanlar?', ['90 − 9'], '81'),
  [('5 kişide iki arkadaş yan yana değil: 5! − 48?', '72'), ('2 zar, hiç 6 yok?', '25'), ('En az bir tek, 2 zar?', '27')],
  ('En az bir için yalnız bir kez saymak', 'Tümleyen: hiç olmama.', '6 + 6', '36 − 25'))

T = K.T
S(T, 'Bir lokantada 4 çorba, 5 ana yemek ve 3 tatlı vardır. Birer tane seçen kaç farklı menü oluşturur?', 60, '4 · 5 · 3.', (12, 20, 23, 120))
S(T, 'Bir şehirden diğerine 3 otobüs, 2 tren ve 1 uçak seferi vardır. Kaç farklı biçimde gidilir?', 6, '3 + 2 + 1.', (5, 7, 8, 12))
S(T, 'İki şehir arasında 6 sefer vardır. Gidişte kullanılan sefer dönüşte kullanılmayacaksa gidiş-dönüş kaç farklı biçimde yapılır?', 30, '6 · 5.', (12, 25, 36, 60))
S(T, '6 kitap rafa yan yana kaç farklı biçimde dizilir?', 720, '6!.', (36, 120, 360, 1440))
S(T, '5 kişilik gruptan bir başkan, bir sekreter seçilecektir. Kaç farklı seçim yapılır?', 20, '5 · 4.', (9, 10, 25, 60))
S(T, '8 kişiden 2 kişilik bir temsilci ekibi kaç farklı biçimde seçilir?', 28, '8 · 7 / 2.', (14, 16, 56, 64))
S(T, '10 kişilik toplantıda herkes birbiriyle bir kez tokalaşıyor. Toplam tokalaşma kaçtır?', 45, '10 · 9 / 2.', (20, 55, 90, 100))
S(T, '{1, 2, 3, 4, 5} rakamlarıyla rakamları farklı üç basamaklı kaç sayı yazılır?', 60, '5 · 4 · 3.', (10, 15, 100, 125))
S(T, '{0, 1, 2, 3, 4} rakamlarıyla rakamları farklı üç basamaklı kaç sayı yazılır?', 48, '4 · 4 · 3.', (24, 36, 60, 100))
S(T, '{1, 2, 3, 4, 5, 6} rakamlarıyla rakamları farklı üç basamaklı kaç çift sayı yazılır?', 60, '3 · 5 · 4.', (40, 90, 108, 120))
S(T, '3 kız, 2 erkek yan yana, kızlar bir arada olacak biçimde kaç farklı sıralanır?', 36, '3! (blok) · 3! = 36.', (12, 24, 72, 120))
S(T, '4 kişi yan yana oturacak; Ali ile Veli yan yana olmak zorundadır. Kaç oturuş vardır?', 12, '3! · 2.', (6, 8, 24, 48))
S(T, 'İki zar atıldığında üst yüzlerin toplamının 7 olduğu kaç sonuç vardır?', 6, '(1,6)…(6,1).', (5, 7, 8, 12))
S(T, 'Üç madeni para atılıyor. En az bir yazı gelen kaç sonuç vardır?', 7, '8 − 1.', (3, 4, 6, 8))
S(T, 'Rakamlarından en az biri 5 olan iki basamaklı kaç doğal sayı vardır?', 18, '90 − 8 · 9.', (9, 10, 19, 20))
S(T, '4 basamaklı bir şifrede her hane 0–9 olabilir ve rakamlar tekrarsızdır. Kaç şifre vardır?', 5040, '10 · 9 · 8 · 7.', (210, 3024, 4536, 10000))
S(T, 'Bir sınavda 5 soruluk doğru-yanlış bölümü kaç farklı biçimde cevaplanabilir?', 32, '2⁵.', (10, 25, 120, 10))
T.o(('Sayma için', 'Ayrık seçeneklerden biri seçilecekse toplanır.', 'Arka arkaya seçimlerde çarpılır.', 'Sıra önemsizse sıralı sayı artırılır.'), {1, 2}, 'Sıra önemsizse bölünür.')
S(T, 'Çember üzerinde 7 nokta vardır. Uçları bu noktalarda olan kaç kiriş çizilir?', 21, '7 · 6 / 2.', (14, 28, 35, 42))
S(T, 'Bir kafede 3 boy ve 5 çeşit kahve, isteğe bağlı süt (var/yok) seçeneğiyle satılıyor. Kaç farklı kahve siparişi verilebilir?', 30, '3 · 5 · 2.', (10, 15, 16, 45))
T.acik_uclu('{0, 1, 2, 3, 4, 5} rakamlarıyla rakamları farklı üç basamaklı sayılar yazılacaktır.', [('Toplam kaç sayı yazılır?', 3), ('Bunlardan kaçı çifttir?', 4), ('Kaçı 5 ile bölünür?', 3)],
  'a) 5 · 5 · 4 = 100.<br>b) birler 0: 20; birler 2 veya 4: 2 · 4 · 4 = 32; toplam 52.<br>c) birler 0: 20; birler 5: 16; toplam 36.')
T.acik_uclu('7 kişilik bir ekipten 2 kişi aynı projede çalışacak, 1 kişi de sunum yapacaktır (sunucu projede değil).', [('Proje ikilisi kaç farklı biçimde seçilir?', 3), ('İkili seçildikten sonra sunucu kaç farklı kişi olabilir?', 3), ('Toplam kaç farklı görev dağılımı vardır?', 4)],
  'a) 7 · 6 / 2 = 21.<br>b) 5.<br>c) 21 · 5 = 105.')
K.bitir('Durumları saymanın düzenli yolları: toplama ve çarpma ilkesi, ağaç ve liste, sıralama, seçme, koşullu sayma ve tümleyenden sayma. Formül ezberlemeden mantığıyla anlatıyorum.', 'Dört işlem, liste yapma.', 'n! = n·(n−1)·…·1', 'sayma stratejileri')
