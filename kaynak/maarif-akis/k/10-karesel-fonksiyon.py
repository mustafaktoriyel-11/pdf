K = Konu(10, 'karesel-fonksiyon', 'Karesel Fonksiyonlar', ['f(x) = x²', 'a katsayısı', 'Tepe biçimi', 'Ötelemeler', 'Tam kareye tamamlama', 'Sıfırlar ve simetri', 'En büyük-en küçük'], 231, 1009,
         testalt=['Grafik', 'Tepe noktası', 'Dönüşüm', 'Tam kare', 'Sıfırlar', 'Modelleme'])
k = K.kutu
def g(fs, x0=-4, x1=4, y0=-4, y1=6, b=15, n=(), **kw): return grf(fs, x0, x1, y0, y1, b, n, **kw)
def y2(x): return x * x
k('Referans Fonksiyon: f(x) = x²', 'Grafiği tepesi orijinde, y eksenine göre simetrik bir paraboldür.',
  yanyana_(g([y2], y0=-1, y1=9, b=14, yi=4, xi=2), tab(['x', '−2', '0', '3'], ['x²', '4', '0', '9'])),
  '(−x)² = x² olduğundan sağ ve sol aynı yüksekliktedir.',
  ('f(x) = x² için f(−5) kaçtır?', ['(−5)²'], '25'),
  ('f(x) = x²’nin en küçük değeri?', ['kare negatif olamaz'], '0'),
  [('Tepe noktası?', '(0, 0)'), ('x² = 36 ise x?', '±6'), ('Simetri ekseni?', 'x = 0')],
  ('(−3)² = −9', 'Negatif sayının karesi pozitiftir.', '−9', '9'))
k('a Katsayısı', 'f(x) = ax²: a > 0 kollar yukarı, a < 0 aşağı; |a| büyüdükçe parabol daralır.',
  g([y2, (lambda x: x * x / 3, TURUNCU), (lambda x: -x * x, '#2e7d32')], y0=-6, y1=6, b=14),
  'Her x için yükseklik a ile çarpılır.',
  ('f(x) = −2x² için f(3)?', ['−2 · 9'], '−18'),
  ('(2, 12) noktası y = ax² üzerindeyse a?', ['12 = 4a'], '3'),
  [('y = 5x² kolları?', 'Yukarı'), ('y = x²/4, y = x²’den geniş mi?', 'Evet'), ('y = −x²’nin en büyük değeri?', '0')],
  ('a büyüdükçe parabol genişler', '|a| büyüdükçe kollar daralır.', 'genişler', 'daralır'))
k('Tepe Biçimi', 'f(x) = a(x − r)² + k parabolünün tepe noktası T(r, k), simetri ekseni x = r’dir.',
  g([lambda x: (x - 1) ** 2 - 3], -3, 5, -4, 6, 15, [(1, -3)]),
  'Kare terimi en küçük değeri olan 0’ı x = r’de alır.',
  ('f(x) = (x − 4)² + 7 tepe noktası?', ['r = 4, k = 7'], '(4, 7)'),
  ('f(x) = −(x + 2)² + 5 en büyük değeri?', ['x = −2’de'], '5'),
  [('(x + 3)² − 1 tepesi?', '(−3, −1)'), ('(x − 6)² simetri ekseni?', 'x = 6'), ('2(x − 1)² + 4’ün minimumu?', '4')],
  ('(x + 3)² için r = 3 almak', 'x − r = x + 3 → r = −3.', 'r = 3', 'r = −3'))
k('Ötelemeler', 'y = x² grafiği r birim sağa, k birim yukarı ötelenirse y = (x − r)² + k olur.',
  g([y2, (lambda x: (x - 2) ** 2 + 1, TURUNCU)], -3, 5, -1, 8, 15, yi=4, xi=3),
  'Aynı çıktıyı elde etmek için girdi r kadar büyümelidir.',
  ('y = x², 3 sola ve 2 aşağı ötelenirse kural?', ['r = −3, k = −2'], '(x + 3)² − 2'),
  ('y = (x − 1)² grafiği 4 yukarı ötelenirse?', ['k = 4'], '(x − 1)² + 4'),
  [('x² + 5 hangi yöne?', 'Yukarı'), ('(x − 7)² hangi yöne?', 'Sağa'), ('y = x²’nin x eksenine yansıması?', 'y = −x²')],
  ('(x − 2)² sola ötelemedir', 'x − 2, tepe x = 2’ye taşınır: sağa.', 'sola', 'sağa'))
k('Tam Kareye Tamamlama', 'x² + bx + c = (x + b/2)² + c − (b/2)².',
  formul('x² − 6x + 5 = (x − 3)² − 4'), 'x’in katsayısının yarısının karesi eklenip çıkarılır.',
  ('x² + 8x + 10 ifadesini tepe biçiminde yaz.', ['(x + 4)² − 16 + 10'], '(x + 4)² − 6'),
  ('f(x) = x² − 10x + 30 en küçük değeri?', ['(x − 5)² + 5'], '5'),
  [('x² + 4x + 4?', '(x + 2)²'), ('x² − 2x: tam kare için ne eklenir?', '1'), ('x² − 4x + 7 tepesi?', '(2, 3)')],
  ('b’nin karesini eklemek', 'b/2’nin karesi eklenir.', '(x + 8)²', '(x + 4)²'))
k('Sıfırlar ve Simetri', 'Sıfırlar x eksenini kestiği noktalardır; simetri ekseni iki sıfırın tam ortasıdır.',
  g([lambda x: (x + 1) * (x - 3)], -3, 5, -5, 5, 15, [(-1, 0), (3, 0), (1, -4)]),
  'Parabol eksenine göre simetrik olduğundan eşit yükseklikli noktalar eksene eşit uzaklıktadır.',
  ('Sıfırları 2 ve 8 olan parabolün simetri ekseni?', ['(2 + 8)/2'], 'x = 5'),
  ('(x − 2)² − 9 = 0 çözümleri?', ['x − 2 = ±3'], '−1 ve 5'),
  [('x² − 16 = 0?', '±4'), ('x² + 1 eksenini keser mi?', 'Hayır'), ('f(0), y-kesişimi: x² − 5x + 6?', '6')],
  ('(x − 2)² = 9’dan yalnız x = 5', 'Karekök iki işaret verir.', '5', '−1 ve 5'))
k('En Büyük ve En Küçük Değer', 'a > 0 ise tepe minimum, a < 0 ise maksimumdur; kapalı aralıkta uçlar da denetlenir.',
  formul('h(t) = −5(t − 2)² + 20', 'en büyük yükseklik 20 (t = 2)'),
  'Kare terimi a < 0 iken değeri yalnız azaltabilir.',
  ('Çevresi 20 m olan dikdörtgenin en büyük alanı?', ['A = x(10 − x) = 25 − (x − 5)²'], '25 m²'),
  ('f(x) = (x − 1)² için [2, 4] aralığında minimum?', ['tepe aralık dışında; x = 2'], '1'),
  [('−x² + 9 maksimum?', '9'), ('(x − 3)² + 2, [0, 3] minimum?', '2'), ('x², [−2, 1] maksimum?', '4')],
  ('Tepe aralıkta değilken tepe değerini almak', 'Önce tepenin aralıkta olup olmadığına bak.', 'f(1) = 0', 'f(2) = 1'))

T = K.T
T.m('f(x) = (x − 3)² + 2 parabolünün tepe noktası hangisidir?', '(3, 2)', ['(−3, 2)', '(3, −2)', '(2, 3)', '(−3, −2)'], 'r = 3, k = 2.')
T.m('y = x² grafiği 4 birim sola ve 1 birim yukarı ötelenirse hangi kural elde edilir?', 'y = (x + 4)² + 1', ['y = (x − 4)² + 1', 'y = (x + 1)² + 4', 'y = (x + 4)² − 1', 'y = x² − 3'], 'r = −4, k = 1.')
S(T, 'f(x) = 2(x − 1)² − 5 için f(4) kaçtır?', 13, '18 − 5.', (1, 4, 11, 45))
pg = g([lambda x: (x - 1) ** 2 - 4], -3, 5, -5, 5, 11, [(1, -4), (-1, 0), (3, 0)])
T.m('Grafiği verilen parabolün kuralı hangisidir?', 'y = (x − 1)² − 4', ['y = (x + 1)² − 4', 'y = (x − 1)² + 4', 'y = x² − 4', 'y = −(x − 1)² − 4'], 'Tepe (1, −4), a = 1.', sekil=pg)
S(T, 'Aynı grafikte sıfırların toplamı kaçtır?', 2, '−1 + 3.', (-2, 1, 3, 4), pg)
S(T, 'f(x) = x² − 8x + 19 fonksiyonunun en küçük değeri kaçtır?', 3, '(x − 4)² + 3.', (-4, 4, 16, 19))
S(T, 'f(x) = −x² + 6x − 4 fonksiyonunun en büyük değeri kaçtır?', 5, '−(x − 3)² + 5.', (-4, 3, 9, 14))
T.m('x² + 10x + 7 ifadesinin tam kare biçimi hangisidir?', '(x + 5)² − 18', ['(x + 5)² + 7', '(x + 10)² − 93', '(x − 5)² − 18', '(x + 5)² + 18'], '25 eklenip çıkarılır.')
S(T, '(1, 2) tepe noktalı y = a(x − 1)² + 2 parabolü (3, 14) noktasından geçiyor. a kaçtır?', 3, '14 = 4a + 2.', (2, 4, 6, 12))
T.m('(x − 3)² = 16 denkleminin çözüm kümesi hangisidir?', '{−1, 7}', ['{7}', '{−7, 1}', '{−1}', '{19, −13}'], 'x − 3 = ±4.')
S(T, 'x² + 6x − 7 = 0 denklemini tam kareye tamamlayarak çözünüz. Büyük kök kaçtır?', 1, '(x + 3)² = 16.', (-7, 3, 4, 7))
S(T, 'y = x² + bx + 3 parabolünün simetri ekseni x = 2 ise b kaçtır?', -4, '(x − 2)² − 1.', (4, -2, 2, -8))
S(T, 'Sıfırları −2 ve 6 olan parabolün tepe noktasının apsisi kaçtır?', 2, 'Orta nokta.', (-2, 3, 4, 8))
T.m('Aşağıdakilerden hangisi y = x² parabolünden daha dar ve kolları aşağıdır?', 'y = −3x²', ['y = 3x²', 'y = −x²/3', 'y = x²/3', 'y = −x²'], '|a| &gt; 1 ve a &lt; 0.')
S(T, 'f(x) = (x − 2)² − 1 fonksiyonunun [3, 5] aralığında en küçük değeri kaçtır?', 0, 'Tepe aralık dışında; f(3).', (-1, 1, 3, 8))
S(T, 'Bir topun yüksekliği h(t) = −5t² + 30t metredir. Top en çok kaç metreye çıkar?', 45, '−5(t − 3)² + 45.', (25, 30, 60, 90))
S(T, 'Aynı top atıldıktan kaç saniye sonra yere düşer?', 6, '−5t(t − 6) = 0.', (3, 5, 9, 30))
S(T, 'Bir kenarı duvar olan dikdörtgen bahçenin diğer üç kenarına 24 m tel çekilecektir. En büyük alan kaç m² olur?', 72, 'x(24 − 2x) = 72 − 2(x − 6)².', (36, 64, 96, 144))
T.o(('f(x) = −(x + 1)² + 4 için', 'Tepe noktası (−1, 4)’tür.', 'En küçük değeri 4’tür.', 'Sıfırları −3 ve 1’dir.'), {1, 3}, '4 en büyük değerdir.')
S(T, 'f(x) = x² − 4x + k parabolü x eksenine teğet ise k kaçtır?', 4, '(x − 2)² + k − 4.', (-4, 2, 8, 16))
T.acik_uclu('f(x) = x² − 2x − 8 fonksiyonu veriliyor.', [('Tam kareye tamamlayıp tepe noktasını yaz.', 4), ('Sıfırlarını bul.', 3), ('f(x) &lt; 0 olan aralığı yaz.', 3)],
  'a) (x − 1)² − 9; T(1, −9).<br>b) x − 1 = ±3: −2 ve 4.<br>c) (−2, 4).')
T.acik_uclu('Bir sinemada bilet 100 TL iken 200 kişi geliyor. Fiyat her 5 TL artışta 5 kişi azalıyor.', [('x artış sayısı olmak üzere geliri veren fonksiyonu yaz.', 4), ('En büyük geliri veren x’i bul.', 4), ('Bu durumda bilet fiyatı kaç TL olur?', 2)],
  'a) G(x) = (100 + 5x)(200 − 5x).<br>b) sıfırlar −20 ve 40: x = 10.<br>c) 150 TL.')
K.bitir('Karesel fonksiyonun grafiği paraboldür. a katsayısının etkisini, tepe biçimini, ötelemeleri, tam kareye tamamlamayı, sıfırları ve en büyük-en küçük değer problemlerini anlatıyorum.', 'Fonksiyon kavramı, koordinat düzlemi, özdeşlikler.', 'f(x) = a(x − r)² + k', 'karesel fonksiyonlar')
