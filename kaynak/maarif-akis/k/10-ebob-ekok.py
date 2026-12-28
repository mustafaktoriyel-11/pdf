K = Konu(10, 'ebob-ekok', 'Asal Çarpanlar, EBOB ve EKOK', ['Asal çarpanlar', 'Bölen sayısı', 'EBOB', 'EKOK', 'Aralarında asal', 'EBOB × EKOK', 'Problemler'], 191, 1005,
         testalt=['Asal çarpanlar', 'Bölenler', 'EBOB', 'EKOK', 'Bağıntı', 'Problemler'])
k = K.kutu
def bolmec(n):
    s = []; m = n; p = 2
    while m > 1:
        if m % p == 0: s.append((m, p)); m //= p
        else: p += 1
    w = Sek(130, 20 * (len(s) + 1) + 8)
    for i, (a, p) in enumerate(s): w.yz(52, 20 + 20 * i, str(a), LACIVERT, 13, 'end'); w.yz(72, 20 + 20 * i, str(p), TURUNCU, 13, 'start')
    w.yz(52, 20 + 20 * len(s), '1', LACIVERT, 13, 'end'); w.ln((62, 6), (62, 20 * len(s) + 6), LACIVERT, 1.5); return w.svg()
def bs(n): return sum(1 for i in range(1, n + 1) if n % i == 0)
g_, l_ = math.gcd, math.lcm
k('Asal Çarpanlara Ayırma', '1’den büyük her tam sayı, asal sayıların çarpımı olarak tek biçimde yazılır.',
  bolmec(360) + liste_('360 = 2³ · 3² · 5'), 'Küçük asaldan başlayıp bölmeyi sürdürürsek hiçbir çarpan atlanmaz.',
  ('84 sayısını asal çarpanlarına ayır.', ['84 = 4 · 21'], '2² · 3 · 7'),
  ('150’nin kaç farklı asal çarpanı vardır?', ['2 · 3 · 5²'], '3'),
  [('2² · 5² kaçtır?', '100'), ('En küçük asal sayı?', '2'), ('1 asal mıdır?', 'Hayır')],
  ('90 = 9 · 10 asal çarpan yazımı mı?', 'Çarpanların hepsi asal olmalıdır.', '9 · 10', '2 · 3² · 5'))
k('Pozitif Bölen Sayısı', 'n = aˣ · bʸ ise pozitif bölen sayısı (x + 1)(y + 1) olur.',
  tab(['', '1', '2', '4'], ['1', '1', '2', '4'], ['3', '3', '6', '12']) + liste_('12 = 2² · 3: (2+1)(1+1) = 6 bölen'),
  'Her bölen, 2’nin 0–x arası bir kuvveti ile 3’ün 0–y arası bir kuvvetinin çarpımıdır.',
  ('72 = 2³ · 3² sayısının kaç pozitif böleni vardır?', ['4 · 3'], '12'),
  ('45’in pozitif bölenlerini yaz.', ['3² · 5: 6 tane'], '1, 3, 5, 9, 15, 45'),
  [('16’nın bölen sayısı?', '5'), ('Asal sayının bölen sayısı?', '2'), ('100’ün bölen sayısı?', '9')],
  ('Üsleri çarpmak', 'Her üsse 1 eklenip çarpılır.', '3 · 2', '4 · 3'))
k('EBOB', 'İki sayıyı da bölen en büyük sayı. Ortak asalların küçük üslüleri çarpılır.',
  formul('48 = 2⁴ · 3 &nbsp;&nbsp; 180 = 2² · 3² · 5', 'EBOB = 2² · 3 = 12'),
  'Ortak bölen iki sayıda da bulunan çarpanlardan fazlasını içeremez.',
  ('EBOB(36, 60) kaçtır?', ['2² · 3'], '12'),
  ('24 m ve 40 m’lik ipler eşit ve en uzun parçalara kesilecek. Parça boyu?', ['EBOB(24, 40)'], '8 m'),
  [('EBOB(15, 25)?', '5'), ('EBOB(7, 20)?', '1'), ('EBOB(18, 54)?', '18')],
  ('Bütün çarpanları çarpmak', 'EBOB’ta yalnız ortak olanlar alınır.', '2⁴ · 3² · 5', '2² · 3'))
k('EKOK', 'İki sayının da katı olan en küçük pozitif sayı. Bütün asalların büyük üslüleri çarpılır.',
  formul('48 = 2⁴ · 3 &nbsp;&nbsp; 180 = 2² · 3² · 5', 'EKOK = 2⁴ · 3² · 5 = 720'),
  'Ortak kat her iki sayının bütün çarpanlarını barındırmalıdır.',
  ('EKOK(12, 18) kaçtır?', ['2² · 3²'], '36'),
  ('8 ve 12 dakikada bir kalkan otobüsler birlikte kalktıktan kaç dk sonra yine birlikte kalkar?', ['EKOK(8, 12)'], '24'),
  [('EKOK(4, 6)?', '12'), ('EKOK(5, 7)?', '35'), ('EKOK(9, 27)?', '27')],
  ('“Birlikte yine” sorusunda EBOB almak', 'Tekrar eden olaylar ortak katla bulunur.', 'EBOB', 'EKOK'))
k('Aralarında Asal Sayılar', 'EBOB’u 1 olan sayılar aralarında asaldır; kendileri asal olmak zorunda değildir.',
  tab(['çift', 'EBOB', 'aralarında asal'], ['8, 15', '1', '✓'], ['14, 21', '7', '✗'], ['5, 6', '1', '✓']),
  'Ortak asal çarpan yoksa 1’den büyük ortak bölen de yoktur.',
  ('9 ile 16 aralarında asal mıdır?', ['3² ve 2⁴'], 'Evet'),
  ('a/b = 12/18 en sade hâliyle nedir?', ['EBOB 6’ya böl'], '2/3'),
  [('Ardışık iki sayı aralarında asal mı?', 'Evet'), ('EKOK(8, 15)?', '120'), ('21 ile 28?', 'Asal değil')],
  ('İki sayı da asal değilse aralarında asal olamaz', '8 ve 15 asal değildir ama aralarında asaldır.', 'Olamaz', 'Olabilir'))
k('EBOB · EKOK = a · b', 'İki pozitif tam sayı için EBOB(a, b) · EKOK(a, b) = a · b.',
  formul('a = 12, b = 18: 6 · 36 = 216 = 12 · 18'),
  'Her asalın küçük üssü EBOB’a, büyük üssü EKOK’a gider; toplamda iki sayının üsleri kullanılır.',
  ('EBOB = 4, EKOK = 120 ve a = 20 ise b?', ['4 · 120 = 20b'], '24'),
  ('Aralarında asal a, b için EKOK nedir?', ['EBOB = 1'], 'a · b'),
  [('a · b = 96, EBOB = 4: EKOK?', '24'), ('EBOB(a, a)?', 'a'), ('Üç sayı için de formül geçerli mi?', 'Genel olarak hayır')],
  ('EBOB + EKOK = a + b', 'Bağıntı çarpım için geçerlidir.', 'toplam', 'çarpım'))

T = K.T
T.m('540 sayısının asal çarpanlarına ayrılmış hâli hangisidir?', '2² · 3³ · 5', ['2³ · 3² · 5', '2² · 3² · 15', '4 · 27 · 5', '2 · 3³ · 10'], '4 · 135.')
S(T, '2⁴ · 3² sayısının kaç pozitif tam böleni vardır?', bs(144), '5 · 3.', (6, 8, 12, 24))
S(T, '200 sayısının kaç pozitif böleni vardır?', bs(200), '2³ · 5².', (6, 8, 10, 15))
S(T, 'EBOB(84, 126) kaçtır?', g_(84, 126), '2 · 3 · 7.', (6, 14, 21, 252))
S(T, 'EKOK(20, 35) kaçtır?', l_(20, 35), '4 · 5 · 7.', (70, 100, 175, 700))
S(T, 'EBOB(72, 96) + EKOK(6, 8) toplamı kaçtır?', 48, '24 + 24.', (26, 36, 72, 96))
S(T, 'İki sayının EBOB’u 6, EKOK’u 180’dir. Sayılardan biri 36 ise öteki kaçtır?', 30, '6 · 180/36.', (18, 24, 60, 90))
T.m('Aşağıdaki çiftlerden hangisi aralarında asaldır?', '25 ve 36', ['21 ve 35', '26 ve 39', '18 ve 27', '34 ve 51'], 'Ortak asal çarpan yok.')
S(T, '60 ve 84 litrelik iki bidondaki zeytinyağı karıştırılmadan eşit hacimli en büyük şişelere doldurulacaktır. Kaç şişe gerekir?', 12, 'EBOB 12; 5 + 7.', (6, 8, 24, 72))
S(T, '45 m × 75 m tarla eşit ve en büyük kare parsellere ayrılacaktır. Kaç parsel olur?', 15, 'EBOB 15; 3 · 5.', (8, 9, 25, 225))
S(T, '12 cm × 18 cm kartlarla en küçük kare oluşturmak için kaç kart gerekir?', 6, 'EKOK 36; 3 · 2.', (4, 9, 12, 36))
S(T, 'Üç zil 15, 20 ve 30 dakikada bir çalıyor. Birlikte çaldıktan kaç dakika sonra yine birlikte çalar?', 60, 'EKOK.', (30, 90, 120, 300))
S(T, '6, 8 ve 10 ile bölündüğünde hep 3 kalanını veren en küçük üç basamaklı sayı kaçtır?', 123, 'EKOK 120, +3.', (63, 117, 243, 120))
S(T, '18’e de 24’e de tam bölünen en küçük pozitif sayı kaçtır?', 72, '2³ · 3².', (6, 36, 144, 432))
S(T, '360 sayısını bir tam kare yapmak için en küçük hangi pozitif sayıyla çarpmak gerekir?', 10, '2³ · 3² · 5 → 2 · 5.', (2, 5, 6, 40))
S(T, 'x/y kesri en sade hâlde 5/7’dir ve EBOB(x, y) = 8’dir. x + y kaçtır?', 96, '40 + 56.', (12, 20, 48, 280))
S(T, 'a ve b aralarında asal, a · b = 143 ve a &lt; b ise b − a kaçtır (a &gt; 1)?', 2, '11 ve 13.', (1, 4, 24, 142))
T.o(('n = 2³ · 5 için', '8 böleni vardır.', '10 ile bölünür.', '16 ile bölünür.'), {1, 2}, '2⁴ çarpanı yoktur.')
S(T, 'Kenarları 24 m ve 36 m olan bahçenin köşelerine de gelecek biçimde eşit aralıklarla en az kaç fidan dikilir?', 10, 'Çevre 120 / 12.', (8, 12, 20, 60))
S(T, '48 sayısının asal olmayan pozitif bölen sayısı kaçtır?', bs(48) - 2, '10 bölenin 2’si asal.', (6, 7, 9, 10))
T.acik_uclu('168 kalem ve 120 silgi, her pakette aynı sayıda kalem ve aynı sayıda silgi olacak biçimde en çok sayıda pakete ayrılacaktır.', [('Kaç paket hazırlanır?', 4), ('Her pakette kaç kalem ve silgi bulunur?', 3), ('Paket sayısı EKOK ile mi EBOB ile mi bulunur? Neden?', 3)],
  'a) EBOB(168, 120) = 24.<br>b) 7 kalem, 5 silgi.<br>c) EBOB: her iki sayıyı da bölen en büyük sayı aranıyor.')
T.acik_uclu('Ayşe 6 günde, Berk 8 günde bir kütüphaneye gidiyor. Pazartesi günü birlikte gitmişlerdir.', [('Kaç gün sonra yine birlikte giderler?', 3), ('O gün haftanın hangi günüdür?', 3), ('120 gün içinde (ilk gün hariç) kaç kez daha birlikte giderler?', 4)],
  'a) 24 gün.<br>b) 24 = 21 + 3: perşembe.<br>c) 120/24 = 5 kez.')
K.bitir('Asal çarpanlar sayıların yapı taşlarıdır. Bölen sayısını, EBOB ve EKOK’u bulmayı, aralarında asallığı ve hangi problemde hangisinin kullanılacağını anlatıyorum.', 'Çarpma, bölme, üslü gösterim.', 'EBOB · EKOK = a · b', 'asal carpanlar ebob ekok')
