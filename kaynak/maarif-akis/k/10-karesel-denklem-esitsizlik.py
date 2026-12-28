K = Konu(10, 'karesel-denklem-esitsizlik', 'Denklem ve Eşitsizlik Problemleri', ['Kare kök alma', 'Çarpanlarına ayırma', 'Tam kare', 'Kareli eşitsizlik', 'Grafikle çözüm', 'Kök ve kesirli', 'Problem kurma'], 261, 1012,
         testalt=['Karesel denklem', 'Tam kareye tamamlama', 'Eşitsizlik', 'Grafik', 'Kök ve rasyonel', 'Problemler'])
k = K.kutu
k('Karekökle Çözüm', '(x − r)² = m: m > 0 ise x = r ± √m; m = 0 ise x = r; m < 0 ise gerçek çözüm yok.',
  formul('(x − 3)² = 25', 'x − 3 = ±5 → x = 8 ya da x = −2'), 'Karesi m olan iki sayı vardır: √m ve −√m.',
  ('(x + 1)² = 36 çözüm kümesi?', ['x + 1 = ±6'], '{−7, 5}'),
  ('2x² − 50 = 0?', ['x² = 25'], 'x = ±5'),
  [('x² = 81?', '±9'), ('x² + 4 = 0?', 'Çözüm yok'), ('(x − 2)² = 0?', '2')],
  ('x² = 49 için yalnız 7', 'Negatif kök de sağlar.', '7', '±7'))
k('Ortak Çarpan ve Özdeşlikler', 'a · b = 0 ise a = 0 ya da b = 0. Ortak çarpan, iki kare farkı ve tam kare kullanılır.',
  tab(['denklem', 'çarpanlar', 'çözüm'], ['x² − 4x = 0', 'x(x − 4)', '0, 4'], ['x² − 9 = 0', '(x − 3)(x + 3)', '±3'], ['x² − 6x + 9 = 0', '(x − 3)²', '3']),
  'Çarpımın sıfır olması için çarpanlardan biri sıfır olmalıdır.',
  ('x² = 7x denkleminin çözümü?', ['x(x − 7) = 0'], '{0, 7}'),
  ('(x − 2)(x + 5) = 0?', ['her çarpan'], '{−5, 2}'),
  [('x² + 3x = 0?', '{−3, 0}'), ('x² − 100 = 0?', '±10'), ('x² + 2x + 1 = 0?', '−1')],
  ('x² = 7x’i x’e bölmek', 'x = 0 çözümü kaybolur.', 'x = 7', '{0, 7}'))
k('Tam Kareye Tamamlayarak', 'x² + bx + c = 0 → (x + b/2)² = (b/2)² − c.',
  formul('x² − 8x + 7 = 0', '(x − 4)² = 9 → x = 1 ya da 7'), 'Her karesel ifade tam kare biçimine getirilebilir; sonra karekök alınır.',
  ('x² + 6x + 5 = 0?', ['(x + 3)² = 4'], '{−5, −1}'),
  ('x² − 4x − 1 = 0?', ['(x − 2)² = 5'], '2 ± √5'),
  [('x² + 2x − 3 = 0?', '{−3, 1}'), ('x² − 2x + 5 = 0?', 'Çözüm yok'), ('x² + 10x için eklenecek?', '25')],
  ('Yalnız bir tarafa eklemek', 'Eşitliğin iki tarafına da eklenir.', '(x − 4)² = −7', '(x − 4)² = 9'))
k('Karesel Eşitsizlik', 'x² < a² ⇔ −a < x < a; x² > a² ⇔ x < −a ya da x > a.',
  formul('(x − 1)² ≤ 9', '−3 ≤ x − 1 ≤ 3 → [−2, 4]'), 'x²’nin küçük olması x’in sıfıra yakın olmasıdır.',
  ('x² < 16 çözümü?', ['−4 < x < 4'], '(−4, 4)'),
  ('(x − 5)² > 4?', ['x − 5 < −2 ya da > 2'], 'x < 3 ya da x > 7'),
  [('x² ≤ 0?', 'x = 0'), ('x² + 1 > 0?', 'Her x'), ('x² < −2?', 'Çözüm yok')],
  ('x² < 16 → x < 4', 'Negatif tarafta sınır vardır.', 'x < 4', '−4 < x < 4'))
k('Grafikle Çözüm', 'f(x) < 0 çözümü parabolün x ekseninin altında kaldığı x’lerdir.',
  grf([lambda x: x * x - 2 * x - 3], -3, 5, -5, 5, 15, [(-1, 0), (3, 0)]),
  'Önce sıfırlar bulunur; işaret yalnız sıfırlarda değişebilir.',
  ('Grafikte x² − 2x − 3 < 0 çözümü?', ['eksen altı'], '(−1, 3)'),
  ('x² − 2x − 3 ≥ 0?', ['eksen üstü ve sıfırlar'], 'x ≤ −1 ya da x ≥ 3'),
  [('Sıfırlar?', '−1 ve 3'), ('x = 0’da işaret?', 'Negatif'), ('En küçük değer?', '−4')],
  ('Uçları yanlış almak', '≤ ve ≥ sıfırları da alır; < ve > almaz.', '[−1, 3]', '(−1, 3)'))
k('Karekök ve Rasyonel Denklemler', 'Kare almadan önce koşul yazılır; paydanın sıfır olduğu değer çözüm olamaz.',
  formul('√(x + 3) = 5 → x = 22', '6/(x − 1) = 2 → x = 4'), 'Kare alma yanlış kök üretebilir; bu yüzden sonuç kontrol edilir.',
  ('√(2x − 1) = 3?', ['2x − 1 = 9'], '5'),
  ('12/(x + 2) = 3?', ['12 = 3x + 6'], '2'),
  [('√x = −1?', 'Çözüm yok'), ('1/x = 4?', '1/4'), ('√(x − 5) = 0?', '5')],
  ('Kontrol etmeden kök yazmak', '√(x) = x − 2 için x = 1 sağlamaz.', '{1, 4}', '{4}'))
k('Problem Kurma', 'Bilinmeyeni adlandır, ifadeyi yaz, çöz, anlamsız çözümü at.',
  tab(['adım', 'örnek'], ['bilinmeyen', 'kısa kenar x'], ['ifade', 'x(x + 3) = 40'], ['çöz', 'x = 5 (x = −8 atılır)']),
  'Uzunluk, sayı, süre gibi nicelikler koşul getirir.',
  ('Ardışık iki doğal sayının çarpımı 56. Küçük sayı?', ['x(x + 1) = 56'], '7'),
  ('Karenin alanı 3 artırılmış kenarla 100. Kenar?', ['(x + 3)² = 100'], '7'),
  [('x(x + 3) = 40, x > 0?', '5'), ('Negatif uzunluk olur mu?', 'Hayır'), ('“En az” hangi işaret?', '≥')],
  ('İki kökü de cevap yazmak', 'Problemin koşulu biri eleyebilir.', 'x = 7, −8', 'x = 7'))

T = K.T
T.m('(x − 4)² = 49 denkleminin çözüm kümesi hangisidir?', '{−3, 11}', ['{11}', '{−11, 3}', '{3, 11}', '{−45, 53}'], 'x − 4 = ±7.')
T.m('3x² − 12x = 0 denkleminin çözüm kümesi hangisidir?', '{0, 4}', ['{4}', '{0, −4}', '{3, 4}', '{0, 12}'], '3x(x − 4) = 0.')
T.m('x² + 4x − 12 = 0 denkleminin çözüm kümesi hangisidir?', '{−6, 2}', ['{−2, 6}', '{−12, 1}', '{2, 6}', '{−4, 3}'], '(x + 2)² = 16.')
T.m('x² − 6x + 2 = 0 denkleminin köklerinden biri hangisidir?', '3 + √7', ['3 + √2', '6 + √7', '−3 + √7', '3 + √11'], '(x − 3)² = 7.')
S(T, '(x + 2)² = m − 5 denkleminin tek çözümü olması için m kaçtır?', 5, 'Sağ taraf 0.', (-5, -2, 2, 7))
T.m('x² − 10x + 29 = 0 denklemi için hangisi doğrudur?', 'Gerçek çözümü yoktur.', ['Tek çözümü 5’tir.', 'Çözümleri 3 ve 7’dir.', 'Çözümleri ±2’dir.', 'Sonsuz çözümü vardır.'], '(x − 5)² = −4.')
T.m('x² ≤ 36 eşitsizliğinin çözüm kümesi hangisidir?', '[−6, 6]', ['(−∞, 6]', '(−6, 6)', '[0, 6]', '(−∞, −6] ∪ [6, ∞)'], '|x| ≤ 6.')
S(T, '(x − 1)² &lt; 16 eşitsizliğini sağlayan kaç tam sayı vardır?', 7, '−3 &lt; x &lt; 5.', (5, 6, 8, 9))
T.m('x² − 5x &gt; 0 eşitsizliğinin çözüm kümesi hangisidir?', '(−∞, 0) ∪ (5, ∞)', ['(0, 5)', '(5, ∞)', '(−∞, 5)', '(−∞, −5) ∪ (0, ∞)'], 'Kökler 0 ve 5.')
pg = grf([lambda x: -(x + 1) * (x - 3)], -3, 5, -5, 5, 12, [(-1, 0), (3, 0)])
T.m('Grafiği verilen f için f(x) &gt; 0 eşitsizliğinin çözüm kümesi hangisidir?', '(−1, 3)', ['[−1, 3]', '(−∞, −1) ∪ (3, ∞)', '(0, 4)', '(−3, 1)'], 'Eksenin üstü.', sekil=pg)
S(T, 'Aynı grafikte f(x) ≥ 0 koşulunu sağlayan tam sayıların toplamı kaçtır?', 5, '−1 + 0 + 1 + 2 + 3.', (2, 3, 6, 9), pg)
S(T, '√(3x + 4) = 7 denkleminin çözümü kaçtır?', 15, '3x = 45.', (1, 11, 17, 18))
S(T, '√(x + 6) = x denkleminin çözümü kaçtır?', 3, 'x² − x − 6 = 0; −2 sağlamaz.', (1, 2, 6, 10))
S(T, '20/(x − 3) = 4 denkleminin çözümü kaçtır?', 8, 'x − 3 = 5.', (2, 5, 7, 23))
S(T, 'Ardışık iki pozitif tek sayının çarpımı 143’tür. Toplamları kaçtır?', 24, '11 · 13.', (20, 22, 26, 28))
S(T, 'Uzun kenarı kısa kenarından 5 cm fazla olan dikdörtgenin alanı 84 cm²’dir. Çevresi kaç cm’dir?', 38, '7 · 12.', (19, 34, 42, 84))
S(T, 'Bir top için h(t) = 20t − 5t² metredir. Top kaç saniye boyunca 15 m ve daha yüksektedir?', 2, '1 ≤ t ≤ 3.', (1, 3, 4, 5))
S(T, 'Kenarı x olan karenin bir kenarı 2 artırılıp diğer kenarı 2 azaltılınca alan 60 oluyor. x kaçtır?', 8, 'x² − 4 = 60.', (6, 7, 10, 62))
T.o(('x² − 4x + 4 için', 'x = 2’de sıfırdır.', 'Her x için negatif değildir.', 'x² − 4x + 4 &gt; 0 her gerçek sayıda doğrudur.'), {1, 2}, 'x = 2’de eşitlik var.')
S(T, 'Kâr fonksiyonu K(x) = −(x − 30)² + 400’dür. Kâr hangi x değerinde 0’dır (büyük olan)?', 50, 'x − 30 = ±20.', (10, 30, 40, 430))
T.acik_uclu('Alanı 96 m² olan dikdörtgen bahçenin uzun kenarı kısa kenarından 4 m fazladır.', [('Denklemi yaz.', 3), ('Tam kareye tamamlayarak çöz.', 4), ('Bahçenin çevresini bul.', 3)],
  'a) x(x + 4) = 96.<br>b) (x + 2)² = 100 → x = 8 (−12 atılır).<br>c) 40 m.')
T.acik_uclu('Bir cismin yerden yüksekliği h(t) = −5t² + 40t metredir.', [('h(t) = 60 denklemini çöz.', 4), ('Cisim hangi aralıkta 60 m’den yüksektedir?', 3), ('En büyük yüksekliği bul.', 3)],
  'a) t² − 8t + 12 = 0: 2 ve 6.<br>b) (2, 6) saniye.<br>c) t = 4’te 80 m.')
K.bitir('Karesel denklem ve eşitsizlikleri karekök alma, özdeşlik ve tam kareye tamamlama ile çözüyoruz. Grafik yorumu, karekök ve rasyonel denklemler ve problem kurma da bu pakette.', 'Özdeşlikler, karesel fonksiyon, eşitsizlik.', '(x − r)² = m', 'denklem ve esitsizlik problemleri')
