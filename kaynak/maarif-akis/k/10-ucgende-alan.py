K = Konu(10, 'ucgende-alan', 'Üçgende Alan', ['Taban · yükseklik', 'Ortak yükseklik', 'Ortak taban', 'Paralel doğrular', 'Benzerlik ve alan', 'İki kenar ve açı', 'Değişimin etkisi'], 171, 1003,
         testalt=['Alan formülü', 'Ortak yükseklik', 'Ortak taban', 'Benzerlik', 'İki kenar ve açı', 'Değişim'])
k = K.kutu
def at(h='h', a='a', w=250):
    s = Sek(w, 150); A, B, C = (95, 26), (25, 124), (225, 124); H = (95, 124)
    s.cok([A, B, C]); s.ln(A, H, TURUNCU, 1.8, True); s.dikaci(H, A, C, 8, TURUNCU); s.kose([A, B, C], ('A', 'B', 'C'))
    s.yz(105, 80, h, TURUNCU, 13, 'start'); s.yz(140, 140, a); return s.svg()
def bol(m='', n='', s1='', s2='', w=250):
    s = Sek(w, 150); A, B, C = (90, 26), (25, 118), (225, 118); D = (B[0] + 200 * .4, 118)
    s.cok([A, B, C]); s.ln(A, D, TURUNCU, 2); s.kose([A, B, C], ('A', 'B', 'C')); s.yz(D[0], 134, 'D')
    if m: s.yz((B[0] + D[0]) / 2, 134, m)
    if n: s.yz((D[0] + C[0]) / 2, 134, n)
    if s1: s.yz(68, 98, s1, LACIVERT, 14)
    if s2: s.yz(130, 98, s2, LACIVERT, 14)
    return s.svg()
k('Temel Alan Bağıntısı', 'Alan = taban · o tabana ait yükseklik / 2.',
  at(), 'Üçgen, aynı taban ve yükseklikli dikdörtgenin yarısıdır.',
  ('Tabanı 14, yüksekliği 9 olan üçgenin alanı?', ['14 · 9 / 2'], '63'),
  ('Alanı 40, tabanı 16 olan üçgenin yüksekliği?', ['16h = 80'], '5'),
  [('Dik kenarları 6 ve 11 olanın alanı?', '33'), ('a = 10, h = 10: alan?', '50'), ('Kenarları 3, 4, 5 olanın alanı?', '6')],
  ('Yan kenarı yükseklik saymak', 'Yükseklik tabana diktir.', '14 · 10 / 2', 'dik uzaklık kullanılır'))
k('Ortak Yükseklik', 'Tepeleri aynı, tabanları aynı doğru üzerinde olan üçgenlerin alanları tabanlarıyla orantılıdır.',
  bol('2k', '3k', '2S', '3S'), 'Yükseklik sadeleşir; alan oranı taban oranına eşit kalır.',
  ('|BD| = 4, |DC| = 6 ve ABD alanı 20 ise ADC alanı?', ['20 · 6/4'], '30'),
  ('D, BC’nin orta noktası ve ABC alanı 50 ise ABD alanı?', ['yarısı'], '25'),
  [('BD : DC = 1 : 4, ABC = 40: ABD?', '8'), ('Kenarortay alanı nasıl böler?', 'İki eşit parçaya'), ('BD = DC/2, ADC = 18: ABD?', '9')],
  ('Açıortay da alanı ikiye böler mi?', 'Yalnız kenarlar eşitse böler.', 'Her zaman', 'AB = AC ise'))
def par():
    s = Sek(260, 140); s.ln((10, 28), (250, 28), '#8890b5', 1.5); s.ln((10, 115), (250, 115), '#8890b5', 1.5)
    B, C = (50, 115), (170, 115); s.cok([(70, 28), B, C]); s.cok([(215, 28), B, C], 'none', TURUNCU); s.kose([(70, 28), B, C], ('A', 'B', 'C')); s.yz(215, 19, 'D'); return s.svg()
k('Paralel Doğrular ve Ortak Taban', 'Tabanı ortak, tepeleri tabana paralel aynı doğru üzerinde olan üçgenlerin alanları eşittir.',
  par(), 'Paralel doğrular arasındaki uzaklık her yerde aynıdır; yükseklik değişmez.',
  ('AD ∥ BC ve ABC alanı 24 ise DBC alanı?', ['taban ve yükseklik aynı'], '24'),
  ('Tepe tabana paralel kaydırılırsa çevre sabit kalır mı?', ['kenarlar uzayabilir'], 'Kalmaz'),
  [('Aynı tabanda yükseklik 2 katsa alan?', '2 katı'), ('Yamukta köşegenlerin oluşturduğu yan üçgenler?', 'Eşit alanlı'), ('Tepe paralel kayınca alan?', 'Değişmez')],
  ('Uzun görünen üçgenin alanı büyük sanmak', 'Taban ve yükseklik aynıysa alan aynıdır.', 'DBC büyük', 'Eşit'))
k('Benzerlik ve Alan', 'Benzerlik oranı k ise alanlar oranı k²’dir.',
  tab(['kenar oranı', '1/2', '2/3', '3/5'], ['alan oranı', '1/4', '4/9', '9/25']),
  'Taban da yükseklik de k katına çıkar.',
  ('DE ∥ BC, AD/AB = 1/3, ADE alanı 5 ise ABC alanı?', ['5 · 9'], '45'),
  ('Aynı durumda DECB yamuğunun alanı?', ['45 − 5'], '40'),
  [('k = 1/2: küçük/büyük alan?', '1/4'), ('Alanlar 16 ve 81: k?', '4/9'), ('Orta taban üçgeni / tüm alan?', '1/4')],
  ('Alan oranı = kenar oranı', 'Alan iki boyutludur.', '1/3', '1/9'))
def kaa():
    s = Sek(250, 150); C, B, A = (30, 130), (220, 130), (30 + 120 * .5, 130 - 120 * .866)
    s.cok([C, B, A]); s.kose([C, B, A], ('C', 'B', 'A')); s.aci(C, B, A, 'C', 22, mr=36); s.kenar(C, B, 'a', A); s.kenar(C, A, 'b', B); return s.svg()
k('İki Kenar ve Aradaki Açı', 'Alan = a · b · sin C / 2.',
  kaa(), 'a tabanına ait yükseklik b · sin C’dir.',
  ('a = 8, b = 5, m(C) = 30° ise alan?', ['8 · 5 · 1/2 / 2'], '10'),
  ('a = 6, b = 4, m(C) = 60° ise alan?', ['24 · √3/2 / 2'], '6√3'),
  [('a = b = 4, C = 90°: alan?', '8'), ('C ve 180° − C için sinüsler?', 'Eşittir'), ('a = 10, b = 6, C = 150°: alan?', '15')],
  ('Açı kenarların arasında olmasa da kullanmak', 'Formüldeki açı iki kenarın arasındadır.', 'herhangi açı', 'aradaki açı'))
k('Kenar ve Yükseklik Değişirse', 'Taban k₁, yükseklik k₂ katına çıkarsa alan k₁ · k₂ katına çıkar.',
  tab(['taban', 'yükseklik', 'alan'], ['×2', '×1', '×2'], ['×2', '×3', '×6'], ['×1,2', '×0,8', '×0,96']),
  'Alan iki çarpana bağlıdır; yüzdeler toplanmaz, çarpılır.',
  ('Taban %20 artar, yükseklik %20 azalırsa alan?', ['1,2 · 0,8 = 0,96'], '%4 azalır'),
  ('İki kenar 2 katına, aradaki açı sabitse alan?', ['2 · 2'], '4 katı'),
  [('Taban yarıya, yükseklik 2 katı?', 'Değişmez'), ('Taban ×3, yükseklik ×3?', '×9'), ('Yükseklik %50 artarsa?', '%50 artar')],
  ('%10 + %10 = %20 artış', 'Çarpanlar çarpılır: 1,1 · 1,1.', '%20', '%21'))

T = K.T
S(T, 'Tabanı 18 cm, bu tabana ait yüksekliği 7 cm olan üçgenin alanı kaç cm²’dir?', 63, '18 · 7/2.', (126, 56, 72, 50))
S(T, 'Şekildeki üçgende |BC| = 20 ve |AH| = 11 ise alan kaçtır?', 110, '20 · 11/2.', (220, 100, 31, 121), at('11', '20'))
S(T, 'Alanı 84 olan üçgenin bir kenarı 24’tür. Bu kenara ait yükseklik kaçtır?', 7, '168/24.', (6, F(7, 2), 12, 14), yaz=ond)
S(T, 'Şekilde |BD| = 5, |DC| = 8 ve ABD’nin alanı 30’dur. ADC’nin alanı kaçtır?', 48, '30 · 8/5.', (36, 40, 45, 50), bol('5', '8', '30', '?'))
S(T, '|BD| : |DC| = 3 : 7 ve ABC’nin alanı 90 ise ABD’nin alanı kaçtır?', 27, '90 · 3/10.', (30, 36, 45, 63))
S(T, 'AD kenarortay ve E, AD’nin orta noktasıdır. ABC’nin alanı 64 ise ABE’nin alanı kaçtır?', 16, '64/2/2.', (8, 32, 24, 12))
S(T, 'AD ∥ BC olmak üzere ABC’nin alanı 35’tir. DBC’nin alanı kaçtır?', 35, 'Ortak taban, eşit yükseklik.', (30, 40, 70, F(35, 2)), yaz=ond)
S(T, 'DE ∥ BC, |AD| = 2, |DB| = 3 ve ADE’nin alanı 8 ise ABC’nin alanı kaçtır?', 50, 'k = 2/5.', (20, 18, 32, 72))
S(T, 'Aynı durumda (k = 2/5, küçük alan 8) DECB yamuğunun alanı kaçtır?', 42, '50 − 8.', (12, 40, 50, 58))
S(T, 'Benzer iki üçgenin alanları 27 ve 75’tir. Küçüğün bir kenarı 12 ise büyükte karşılığı kaçtır?', 20, 'k = 3/5.', (15, 18, 36, F(100, 3)), yaz=ond)
S(T, 'Kenarları 10 ve 12 olan, aradaki açı 30° olan üçgenin alanı kaçtır?', 30, '10 · 12 · 1/2 / 2.', (60, 22, 45, 120))
T.m('Kenarları 8 ve 9, aradaki açı 120° olan üçgenin alanı kaçtır?', '18√3', ['18', '36√3', '36', '9√3'], 'sin 120° = √3/2.')
S(T, 'Kenarları 7 ve 8 olan üçgenin alanı en fazla kaç olabilir?', 28, 'Açı 90° iken.', (56, 15, 30, 24))
S(T, '|AB| = 6, |AC| = 10 ve alan 15 ise m(A)’nın dar açı değeri kaç derecedir?', 30, 'sin A = 1/2.', (45, 60, 15, 90), yaz=lambda v: ond(v) + '°')
S(T, 'Bir üçgenin tabanı 3 katına, yüksekliği 2 katına çıkarılırsa alanı kaç katına çıkar?', 6, '3 · 2.', (5, 9, 4, 12))
T.m('Bir üçgenin tabanı %30 artırılıp yüksekliği %30 azaltılırsa alanı nasıl değişir?', '%9 azalır', ['Değişmez', '%9 artar', '%60 azalır', '%6 azalır'], '1,3 · 0,7 = 0,91.')
S(T, 'Her kenarı 2 katına çıkarılan üçgen biçimli bahçeye eski bahçede 45 kg olan gübre aynı yoğunlukta kaç kg gerekir?', 180, '45 · 4.', (90, 135, 360, 45))
T.o(('Sabit uzunlukta iki kenarı olan üçgende aradaki açı 0°’den 180°’ye büyürken', 'Alan hep artar.', 'Alan 90°’de en büyüktür.', '60° ve 120°’de alanlar eşittir.'), {2, 3}, 'sin 90° en büyük; sin 60° = sin 120°.')
S(T, 'Dik kenarları 5 ve 12 olan üçgende hipotenüse ait yükseklik h ise 13h kaçtır?', 60, 'İki alan yazımı eşit.', (30, 65, 120, 17))
S(T, 'Alanı 72 olan üçgende üç kenarın orta noktaları birleştiriliyor. Ortadaki üçgenin alanı kaçtır?', 18, '72/4.', (24, 36, 12, 9))
T.acik_uclu('ABC üçgeninde D ∈ [BC], |BD| = 4, |DC| = 6; E, AD’nin orta noktasıdır. ABC’nin alanı 60’tır.', [('ABD ve ADC alanlarını bul.', 4), ('ABE alanını bul.', 3), ('EDC alanını bul.', 3)],
  'a) 24 ve 36.<br>b) 12.<br>c) 18.')
T.acik_uclu('İki kenarı 20 m ve 30 m olan üçgen bir arsada aradaki açı 30°’dir.', [('Arsanın alanını bul.', 4), ('Açı 90° olsaydı alan ne olurdu?', 3), ('Alanın 300 m² olması için açı 90° iken kenarlardan biri ne olmalıydı (öteki 20 m)?', 3)],
  'a) 150 m².<br>b) 300 m².<br>c) 30 m.')
K.bitir('Üçgende alan yalnız bir formülden ibaret değildir: ortak yükseklik, ortak taban, paralel doğrular, benzerlik ve açı ile alanın nasıl değiştiğini anlatıyorum.', 'Alan formülü, benzerlik, dik üçgende trigonometri.', 'Alan = a · b · sin C / 2', 'ucgende alan')
