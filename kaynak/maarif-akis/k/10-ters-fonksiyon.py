K = Konu(10, 'ters-fonksiyon', 'Ters Fonksiyon', ['Ters nedir?', 'Ne zaman var?', 'Doğrusalın tersi', 'Grafik', 'Karesel ve karekök', 'Rasyonelin tersi', 'Problemler'], 251, 1011,
         testalt=['Ters değer', 'Doğrusal', 'Karesel-karekök', 'Rasyonel', 'Grafik', 'Problemler'])
k = K.kutu
def ok(A, B, ba, bb):
    s = Sek(200, 34 * len(A) + 34); s.yz(45, 15, ba); s.yz(155, 15, bb)
    for i, (a, b) in enumerate(zip(A, B)):
        y = 40 + 34 * i; s.yz(45, y + 5, a); s.yz(155, y + 5, b); s.ok_((60, y), (140, y), MAVI)
    return s.svg()
k('Ters Fonksiyon', 'f(a) = b ise f⁻¹(b) = a. Ters fonksiyon yapılan işi geri alır.',
  yanyana_(ok(['1', '2', '3'], ['5', '7', '9'], 'x', 'f(x)'), ok(['5', '7', '9'], ['1', '2', '3'], 'y', 'f⁻¹(y)')),
  'Girdi ile çıktı yer değiştirince okların yönü tersine döner.',
  ('f(3) = 11 ise f⁻¹(11)?', ['girdi geri gelir'], '3'),
  ('f(x) = 2x + 1 için f⁻¹(9)?', ['2x + 1 = 9'], '4'),
  [('f(0) = 6 ise f⁻¹(6)?', '0'), ('f⁻¹(f(12))?', '12'), ('f(x) = x − 5 için f⁻¹(1)?', '6')],
  ('f⁻¹(x) = 1/f(x) sanmak', '−1 burada üs değil, ters eşleme demektir.', '1/f(x)', 'geri alan fonksiyon'))
k('Ters Ne Zaman Var?', 'f birebir ve örten ise tersi de fonksiyondur.',
  tab(['fonksiyon', 'küme', 'tersi'], ['x²', 'ℝ', 'yok'], ['x²', '[0, ∞)', '√x'], ['2x − 3', 'ℝ', 'var']),
  'İki girdi aynı çıktıyı verirse geri dönüşte hangisinin alınacağı belirsiz olur.',
  ('f(x) = x², f: ℝ → ℝ tersi var mı?', ['f(2) = f(−2)'], 'Yoktur'),
  ('Tanım [1, ∞) seçilirse f(x) = (x − 1)² için ters?', ['her değer bir kez'], 'Vardır'),
  [('Sabit fonksiyonun tersi?', 'Yok'), ('x³ tersi var mı?', 'Var'), ('f⁻¹’in tanım kümesi?', 'f’nin görüntüsü')],
  ('Her fonksiyonun tersi vardır', 'Birebirlik ve örtenlik gerekir.', 'her zaman', 'koşullu'))
k('Doğrusal Fonksiyonun Tersi', 'y = ax + b (a ≠ 0): x çekilir, sonra harfler değiştirilir: f⁻¹(x) = (x − b)/a.',
  formul('y = 3x − 6', 'x = (y + 6)/3', 'f⁻¹(x) = (x + 6)/3'),
  'İşlemler ters sırada ve ters işlemle geri alınır.',
  ('f(x) = 5x + 2 tersi?', ['y − 2 = 5x'], '(x − 2)/5'),
  ('f(x) = x/4 − 1 tersi?', ['y + 1 = x/4'], '4x + 4'),
  [('f(x) = x + 9 tersi?', 'x − 9'), ('f(x) = −x tersi?', '−x'), ('f(x) = 2x tersi?', 'x/2')],
  ('3x − 6’nın tersi x/3 − 6', 'Önce +6, sonra :3.', 'x/3 − 6', '(x + 6)/3'))
k('Grafikte Simetri', 'f ile f⁻¹ grafikleri y = x doğrusuna göre simetriktir.',
  grf([lambda x: 2 * x - 2, lambda x: (x + 2) / 2, (lambda x: x, '#8890b5')], -4, 4, -4, 4, 18, [(1, 0), (0, 1)]),
  '(a, b) noktası f üzerindeyse (b, a) noktası f⁻¹ üzerindedir.',
  ('(2, 7) f üzerinde ise f⁻¹ grafiğindeki nokta?', ['yer değiştir'], '(7, 2)'),
  ('f’nin y-kesişimi 4 ise f⁻¹ nereden geçer?', ['(0, 4) → (4, 0)'], 'x-ekseni, 4'),
  [('(−1, 3)’ün simetriği?', '(3, −1)'), ('y = x üzerindeki nokta?', 'Sabit kalır'), ('f(x) = x tersi?', 'x')],
  ('x eksenine göre simetri almak', 'Ters grafik y = x’e göre simetriktir.', 'y = −f(x)', 'y = x simetrisi'))
k('Karesel ve Karekök', '[0, ∞) üzerinde f(x) = x² ile g(x) = √x birbirinin tersidir.',
  grf([lambda x: x * x if x >= 0 else None, lambda x: math.sqrt(x) if x >= 0 else None, (lambda x: x, '#8890b5')], -1, 5, -1, 5, 24),
  'Kare alma ile karekök, negatif olmayan sayılarda birbirini geri alır.',
  ('x ≥ 2 için f(x) = (x − 2)² tersi?', ['√y = x − 2'], '√x + 2'),
  ('f(x) = √(x + 1) tersi (x ≥ 0 için)?', ['x² = y + 1'], 'x² − 1'),
  [('x ≥ 0, x² + 3 tersi?', '√(x − 3)'), ('√x − 4 tersi?', '(x + 4)²'), ('f(x) = x², x ≥ 0 ise f⁻¹(36)?', '6')],
  ('Ters kök alırken ± bırakmak', 'Tanım kümesi tek işareti seçer.', '±√x', '√x'))
k('Rasyonel Fonksiyonun Tersi', 'y = a/(x − r) + k eşitliğinden x yalnız bırakılır: f⁻¹(x) = a/(x − k) + r.',
  formul('y = 2/(x − 1) + 3', 'f⁻¹(x) = 2/(x − 3) + 1'),
  'Asimptotlar x = r, y = k yer değiştirir.',
  ('f(x) = 1/(x + 2) tersi?', ['x + 2 = 1/y'], '1/x − 2'),
  ('f(x) = 6/x tersi?', ['x = 6/y'], '6/x'),
  [('f(x) = 1/x tersi?', '1/x'), ('f(x) = 4/(x − 5), f⁻¹(2)?', '7'), ('1/x + 8 tersi?', '1/(x − 8)')],
  ('Yalnız sabitin işaretini değiştirmek', 'r ile k yer de değiştirir.', '2/(x + 1) − 3', '2/(x − 3) + 1'))
k('Problemlerde Ters', 'Sonuç verilip başlangıç istendiğinde ters fonksiyon kullanılır.',
  tab(['', 'kural'], ['°C → °F', 'F = 1,8C + 32'], ['°F → °C', 'C = (F − 32)/1,8']),
  'Aynı ilişkinin iki yönü birbirinin tersidir.',
  ('Taksi: f(x) = 40 + 25x. 190 TL kaç km?', ['(190 − 40)/25'], '6'),
  ('F = 68 ise C?', ['36/1,8'], '20'),
  [('f(x) = 3x, sonuç 27 ise x?', '9'), ('Çevre 4a = 52 ise a?', '13'), ('Alan a² = 121 ise a?', '11')],
  ('Sonucu yine f’de yerine koymak', 'Girdi aranıyorsa f(x) = sonuç çözülür.', 'f(190)', 'f⁻¹(190)'))

T = K.T
S(T, 'f(x) = 4x − 5 için f⁻¹(11) kaçtır?', 4, '4x = 16.', (2, 6, 16, 39))
T.m('f(x) = 2x + 8 fonksiyonunun tersi hangisidir?', 'f⁻¹(x) = (x − 8)/2', ['f⁻¹(x) = x/2 − 8', 'f⁻¹(x) = (x + 8)/2', 'f⁻¹(x) = 1/(2x + 8)', 'f⁻¹(x) = 2x − 8'], 'x = (y − 8)/2.')
T.m('f(x) = (3x − 1)/5 fonksiyonunun tersi hangisidir?', 'f⁻¹(x) = (5x + 1)/3', ['f⁻¹(x) = (5x − 1)/3', 'f⁻¹(x) = (3x + 1)/5', 'f⁻¹(x) = 5/(3x − 1)', 'f⁻¹(x) = (x + 1)/15'], '5y = 3x − 1.')
S(T, 'f(x + 2) = 3x + 1 ise f⁻¹(13) kaçtır?', 6, 'x = 4.', (4, 8, 13, 40))
S(T, 'f doğrusal, f(1) = 4 ve f(3) = 10 ise f⁻¹(19) kaçtır?', 6, '3x + 1 = 19.', (5, 7, 9, 58))
T.m('Aşağıdakilerden hangisinin ℝ’den ℝ’ye tersi <b>yoktur</b>?', 'f(x) = |x|', ['f(x) = x³', 'f(x) = 2x', 'f(x) = x − 7', 'f(x) = 5 − x'], 'Birebir değil.')
T.m('x ≥ 3 için f(x) = (x − 3)² fonksiyonunun tersi hangisidir?', '√x + 3', ['√x − 3', '√(x + 3)', '√(x − 3)', '(x + 3)²'], '√y = x − 3.')
T.m('x ≥ 0 için f(x) = x² − 4 fonksiyonunun tersi hangisidir?', '√(x + 4)', ['√x + 2', '√(x − 4)', '√x + 4', '(x + 4)²'], 'x² = y + 4.')
T.m('f(x) = √(x − 1) + 2 fonksiyonunun tersi (x ≥ 2) hangisidir?', '(x − 2)² + 1', ['(x + 2)² + 1', '(x − 2)² − 1', '(x − 1)² + 2', 'x² − 3'], '(y − 2)² = x − 1.')
S(T, 'x ≥ 1 için f(x) = x² − 2x + 5 ise f⁻¹(13) kaçtır?', 4, '(x − 1)² = 9 → x = 4.', (2, 3, 5, 7))
T.m('f(x) = 3/(x − 2) fonksiyonunun tersi hangisidir?', '3/x + 2', ['3/x − 2', '3/(x + 2)', 'x/3 + 2', '(x − 2)/3'], 'x − 2 = 3/y.')
S(T, 'f(x) = 10/(x + 1) için f⁻¹(2) kaçtır?', 4, '10 = 2x + 2.', (3, 5, 6, 9))
T.m('f(x) = 1/(x − 4) + 7 fonksiyonunun ters fonksiyonunun tanımsız olduğu değer hangisidir?', '7', ['4', '−7', '−4', '0'], 'f’nin görüntüsünde 7 yok.')
tg = grf([lambda x: 2 * x + 2], -4, 4, -4, 4, 14, [(-1, 0), (0, 2), (1, 4)])
S(T, 'Grafiği verilen doğrusal f için f⁻¹(4) kaçtır?', 1, 'f(1) = 4.', (-1, 0, 2, 10), tg)
T.m('(2, −5) noktası f grafiği üzerindeyse aşağıdakilerden hangisi f⁻¹ grafiği üzerindedir?', '(−5, 2)', ['(5, −2)', '(−2, 5)', '(2, 5)', '(−5, −2)'], 'Bileşenler yer değiştirir.')
S(T, 'f(x) = ax + 3 ve f⁻¹(15) = 4 ise a kaçtır?', 3, 'f(4) = 15.', (2, 4, 12, 18))
S(T, 'Bir kurs ücreti f(n) = 200 + 150n TL’dir. 1 400 TL ödeyen kaç ders almıştır?', 8, '150n = 1200.', (6, 9, 10, 12))
T.o(('f birebir ve örten ise', 'f⁻¹(f(x)) = x olur.', 'f ile f⁻¹ grafikleri y = x’e göre simetriktir.', 'f⁻¹(x) = 1/f(x) olur.'), {1, 2}, '−1 üs değildir.')
S(T, 'f(x) = 2x − 9 ise f(x) = f⁻¹(x) eşitliğini sağlayan x kaçtır?', 9, '2x − 9 = x.', (3, 6, 12, 18))
S(T, 'f(x) = x³ + 2 için f⁻¹(29) kaçtır?', 3, 'x³ = 27.', (2, 5, 9, 27))
T.acik_uclu('f(x) = 2x − 6 fonksiyonu veriliyor.', [('f⁻¹(x) kuralını yaz.', 4), ('f ve f⁻¹’in eksenleri kestiği noktaları bul.', 4), ('İki grafiğin kesişim noktasını bul.', 2)],
  'a) (x + 6)/2.<br>b) f: (3, 0), (0, −6); f⁻¹: (0, 3), (−6, 0).<br>c) 2x − 6 = x → (6, 6).')
T.acik_uclu('Bir su deposunda t dakika sonra su miktarı V(t) = 120 + 15t litredir (0 ≤ t ≤ 40).', [('V’nin ters fonksiyonunu yaz.', 4), ('Depoda 495 L su kaçıncı dakikada olur?', 3), ('Ters fonksiyonun tanım kümesini yaz.', 3)],
  'a) t(V) = (V − 120)/15.<br>b) 25. dakika.<br>c) [120, 720].')
K.bitir('Ters fonksiyon, sonucu bilip başlangıca dönmeyi sağlar. Ne zaman var olduğunu, doğrusal, karesel, karekök ve rasyonel fonksiyonların tersini, grafikteki y = x simetrisini anlatıyorum.', 'Fonksiyon kavramı, birebir-örten, denklem çözme.', 'f(a) = b ⇔ f⁻¹(b) = a', 'ters fonksiyon')
