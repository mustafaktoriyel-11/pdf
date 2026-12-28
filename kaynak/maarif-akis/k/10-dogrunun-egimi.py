K = Konu(10, 'dogrunun-egimi', 'Doğrunun Eğimi ve Durumları', ['Eğim açısı', 'İki noktadan eğim', 'Doğru denklemi', 'Eksen kesişimleri', 'Paralel doğrular', 'Dik doğrular', 'Kesişim noktası'], 301, 1016,
         testalt=['Eğim', 'Eğim açısı', 'Doğru denklemi', 'Paralel-dik', 'Grafik', 'Kesişim'])
k = K.kutu
def gr(fs, **kw): return grf(fs, kw.pop('x0', -4), kw.pop('x1', 4), kw.pop('y0', -4), kw.pop('y1', 5), kw.pop('b', 17), **kw)
k('Eğim Açısı ve Eğim', 'Doğrunun x ekseninin pozitif yönüyle yaptığı açı α ise eğim m = tan α.',
  tab(['α', '0°', '30°', '45°', '60°', '135°'], ['m = tan α', '0', '√3/3', '1', '√3', '−1']),
  'Eğim, yatayda 1 birim ilerleyince dikeyde ne kadar çıkıldığıdır.',
  ('Eğim açısı 45° olan doğrunun eğimi?', ['tan 45°'], '1'),
  ('Eğimi √3 olan doğrunun eğim açısı?', ['tan α = √3'], '60°'),
  [('Yatay doğrunun eğimi?', '0'), ('Dikey doğrunun eğimi?', 'Tanımsız'), ('m < 0 ise açı?', 'Geniş')],
  ('Dikey doğrunun eğimi 0', 'Yatay değişim sıfır olduğundan tanımsızdır.', '0', 'tanımsız'))
k('İki Noktadan Eğim', 'm = (y₂ − y₁) / (x₂ − x₁).',
  gr([lambda x: (x + 1) / 2 + 0.5], noktalar=[(-2, 0), (2, 2)]), 'Dik kenarların oranı her iki noktada aynıdır; eğim doğru boyunca sabittir.',
  ('(1, 2) ve (4, 11) noktalarından geçen doğrunun eğimi?', ['9/3'], '3'),
  ('(−2, 5) ve (4, −7)?', ['−12/6'], '−2'),
  [('(0, 0), (5, 10)?', '2'), ('(3, 4), (7, 4)?', '0'), ('(2, 1), (2, 9)?', 'Tanımsız')],
  ('Δx/Δy almak', 'Eğim dikey değişimin yatay değişime oranıdır.', 'Δx/Δy', 'Δy/Δx'))
k('Doğru Denklemi', 'Eğimi m, (x₁, y₁)’den geçen: y − y₁ = m(x − x₁). Eğim-kesim biçimi: y = mx + n.',
  formul('m = 2, (1, 5)', 'y − 5 = 2(x − 1) → y = 2x + 3'), 'Doğru üzerindeki her noktanın bu sabit noktayla eğimi m’dir.',
  ('Eğimi −3, (0, 4) noktasından geçen doğru?', ['n = 4'], 'y = −3x + 4'),
  ('(2, 1) ve (4, 7) doğrusu?', ['m = 3'], 'y = 3x − 5'),
  [('y = 5x − 1 eğimi?', '5'), ('2x + y = 7 eğimi?', '−2'), ('y = 4 eğimi?', '0')],
  ('ax + by + c = 0’da eğim a/b', 'Eğim −a/b’dir.', 'a/b', '−a/b'))
k('Eksenleri Kestiği Noktalar', 'x = 0 verilince y-kesişimi, y = 0 verilince x-kesişimi bulunur.',
  gr([lambda x: -x + 3], noktalar=[(0, 3), (3, 0)]), 'Eksen üzerinde diğer koordinat sıfırdır.',
  ('3x + 2y = 12 eksenleri nerede keser?', ['(4, 0), (0, 6)'], '4 ve 6'),
  ('Bu doğrunun eksenlerle oluşturduğu üçgenin alanı?', ['4 · 6 / 2'], '12'),
  [('y = 2x − 8 x-kesişimi?', '4'), ('y = 2x − 8 y-kesişimi?', '−8'), ('y = x nereden geçer?', 'Orijin')],
  ('x-kesişimi için x = 0 almak', 'x ekseninde y = 0’dır.', 'x = 0', 'y = 0'))
k('Paralel Doğrular', 'm₁ = m₂ ve farklı kesim noktaları: paralel. Aynı kesim: çakışık.',
  gr([lambda x: x + 2, lambda x: x - 1]), 'Aynı eğim aynı yön demektir; doğrular birbirine yaklaşmaz.',
  ('y = 2x + 1’e paralel, (1, 7)’den geçen doğru?', ['y − 7 = 2(x − 1)'], 'y = 2x + 5'),
  ('kx + y = 3 ile y = 4x paralel ise k?', ['−k = 4'], '−4'),
  [('y = 3x ve y = 3x + 9?', 'Paralel'), ('y = x ve y = −x?', 'Kesişir'), ('2y = 4x, y = 2x?', 'Çakışık')],
  ('Eğimleri eşit olan her doğru paralel', 'Sabit terim de eşitse çakışırlar.', 'paralel', 'kesime bak'))
k('Dik Doğrular', 'Eğimi tanımlı iki doğru dikse m₁ · m₂ = −1.',
  gr([lambda x: 2 * x - 1, lambda x: -x / 2 + 1.5]), 'Bir eğim üçgeni 90° döndürülünce Δx ve Δy yer değiştirir, biri işaret değiştirir.',
  ('Eğimi 3 olan doğruya dik doğrunun eğimi?', ['3 · m = −1'], '−1/3'),
  ('y = −x/4 + 2’ye dik, orijinden geçen doğru?', ['m = 4'], 'y = 4x'),
  [('m = 1 doğrusuna dik eğim?', '−1'), ('y = 5 doğrusuna dik?', 'Dikey doğru'), ('m = −2/3 için dik eğim?', '3/2')],
  ('Yalnız işaret değiştirmek', 'Ters çevrilip işareti değiştirilir.', '−2', '−1/2'))
k('Kesişim Noktası', 'İki denklem birlikte çözülür.',
  formul('y = 2x − 1 = −x + 5', 'x = 2, y = 3'), 'Kesişim iki doğruyu da sağlayan tek noktadır.',
  ('y = x + 1 ve y = 3x − 5 kesişimi?', ['2x = 6'], '(3, 4)'),
  ('x + y = 10, x − y = 4?', ['2x = 14'], '(7, 3)'),
  [('Paralel doğruların kesişimi?', 'Yok'), ('Çakışık doğruların?', 'Sonsuz'), ('x = 2, y = −1 kesişimi?', '(2, −1)')],
  ('Yalnız x’i yazmak', 'Kesişim bir noktadır.', 'x = 3', '(3, 4)'))

T = K.T
S(T, '(2, 3) ve (5, 15) noktalarından geçen doğrunun eğimi kaçtır?', 4, '12/3.', (3, 6, 9, 12))
T.m('(−1, 6) ve (3, −2) noktalarından geçen doğrunun eğimi kaçtır?', '−2', ['2', '−1/2', '−4', '1/2'], '−8/4.')
T.m('Eğim açısı 135° olan doğrunun eğimi kaçtır?', '−1', ['1', '−√3', '√3', '0'], 'tan 135° = −1.')
T.m('Eğimi √3 olan doğrunun eğim açısı kaç derecedir?', '60°', ['30°', '45°', '120°', '150°'], 'tan 60°.')
T.m('(1, −2) noktasından geçen ve eğimi 3 olan doğrunun denklemi hangisidir?', 'y = 3x − 5', ['y = 3x − 2', 'y = 3x + 1', 'y = −2x + 3', 'y = 3x + 5'], 'y + 2 = 3(x − 1).')
T.m('4x − 2y + 6 = 0 doğrusunun eğimi kaçtır?', '2', ['−2', '4', '1/2', '−3'], 'y = 2x + 3.')
S(T, '2x + 5y = 20 doğrusunun eksenlerle oluşturduğu üçgenin alanı kaç birimkaredir?', 20, '10 · 4/2.', (10, 14, 40, 100))
T.m('y = 4x − 1 doğrusuna paralel, (2, 3) noktasından geçen doğru hangisidir?', 'y = 4x − 5', ['y = 4x + 3', 'y = −x/4 + 3', 'y = 4x − 1', 'y = 4x + 11'], 'n = 3 − 8.')
T.m('y = 2x + 7 doğrusuna dik olan bir doğrunun eğimi kaçtır?', '−1/2', ['1/2', '−2', '2', '−7'], 'm₁m₂ = −1.')
S(T, '(a − 1)x + y = 5 doğrusu y = 3x + 2 doğrusuna paraleldir. a kaçtır?', -2, '−(a − 1) = 3.', (-4, 2, 3, 4))
S(T, 'kx + 4y = 1 doğrusu y = 2x doğrusuna diktir. k kaçtır?', 2, '(−k/4)·2 = −1.', (-8, -2, 4, 8))
eg = gr([lambda x: 1.5 * x + 1], noktalar=[(0, 1), (2, 4)], b=14)
T.m('Grafiği verilen doğrunun eğimi kaçtır?', '3/2', ['2/3', '3', '−3/2', '1/2'], '3/2.', sekil=eg)
T.m('Aynı doğrunun denklemi hangisidir?', 'y = (3/2)x + 1', ['y = (2/3)x + 1', 'y = x + 1', 'y = (3/2)x − 1', 'y = 3x + 1'], 'm = 3/2, n = 1.', sekil=eg)
T.m('y = 2x − 3 ile y = −x + 9 doğrularının kesişim noktası hangisidir?', '(4, 5)', ['(3, 6)', '(5, 4)', '(2, 1)', '(6, 3)'], '3x = 12.')
S(T, '(1, 2), (3, 8) ve (5, k) noktaları doğrusaldır. k kaçtır?', 14, 'Eğim 3.', (10, 11, 16, 18))
T.m('A(0, 0) ve B(4, 2) noktalarından geçen doğruya dik olan bir doğrunun eğimi kaçtır?', '−2', ['2', '1/2', '−1/2', '−4'], 'AB eğimi 1/2.')
T.m('Aşağıdaki doğru çiftlerinden hangisi paraleldir?', 'y = 3x + 1 ve 6x − 2y = 5', ['y = 2x ve y = −2x', 'x + y = 1 ve x − y = 1', 'y = x/2 ve y = 2x', 'y = 4 ve x = 4'], 'İkisinin de eğimi 3.')
T.o(('Eğim için', 'Yatay doğrunun eğimi 0’dır.', 'Dikey doğrunun eğimi tanımsızdır.', 'Eğimi negatif doğru soldan sağa yükselir.'), {1, 2}, 'Negatif eğim alçalır.')
S(T, 'Bir rampa 6 m yatayda 0,9 m yükseliyor. Eğimi yüzde kaçtır?', 15, '0,9/6 = 0,15.', (9, 12, 18, 54))
S(T, 'y = mx + 2 doğrusu (4, 10) noktasından geçiyor. m kaçtır?', 2, '4m = 8.', (1, 3, 4, 8))
T.acik_uclu('A(1, 2) ve B(5, 10) noktalarından geçen d doğrusu veriliyor.', [('d’nin eğimini ve denklemini yaz.', 4), ('(3, 1) noktasından geçen d’ye dik doğrunun denklemini yaz.', 4), ('d’nin y eksenini kestiği noktayı bul.', 2)],
  'a) m = 2; y = 2x.<br>b) y − 1 = −(x − 3)/2 → x + 2y = 5.<br>c) (0, 0).')
T.acik_uclu('Bir taksi ücreti 3 km’de 135 TL, 8 km’de 260 TL’dir ve ücret yola göre doğrusaldır.', [('Eğimi bul ve neyi gösterdiğini söyle.', 3), ('Ücret kuralını yaz.', 4), ('410 TL ile kaç km gidilir?', 3)],
  'a) 125/5 = 25 TL/km.<br>b) y = 25x + 60.<br>c) 14 km.')
K.bitir('Eğim, doğrunun yönünü ve dikliğini ölçer. Eğim açısı, iki noktadan eğim, doğru denklemi, eksen kesişimleri, paralel ve dik doğruları ve kesişim noktasını anlatıyorum.', 'Koordinat düzlemi, trigonometrik oranlar, denklem.', 'm = tan α = Δy/Δx', 'dogrunun egimi')
