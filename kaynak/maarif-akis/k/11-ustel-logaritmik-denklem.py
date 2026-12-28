K = Konu(11, 'ustel-logaritmik-denklem', 'Üstel ve Logaritmik Denklemler', ['Aynı taban', 'Logaritma alma', 'Log denklemi', 'Toplam-fark', 'Değişken değiştirme', 'Eşitsizlik', 'Modelleme'], 421, 1110,
         testalt=['Üstel denklem', 'Logaritmik denklem', 'Koşul', 'Değişken değiştirme', 'Eşitsizlik', 'Problemler'])
k = K.kutu
k('Aynı Tabana Yazma', 'aᵘ = aᵛ ⇒ u = v (a > 0, a ≠ 1).',
  formul('8^(x − 1) = 4ˣ', '3x − 3 = 2x → x = 3'), 'Üstel fonksiyon birebirdir.',
  ('5^(2x) = 125?', ['2x = 3'], '3/2'),
  ('(1/2)ˣ = 16?', ['2^(−x) = 2⁴'], '−4'),
  [('3ˣ = 1?', '0'), ('2^(x + 2) = 8?', '1'), ('10^(2x) = 0,01?', '−1')],
  ('Tabanlar farklıyken üsleri eşitlemek', 'Önce ortak taban.', '8ˣ = 4 → x = 4', 'x = 2/3'))
k('Logaritma Alarak Çözme', 'aˣ = b (b > 0) ⇒ x = logₐ b.',
  formul('3ˣ = 7', 'x = log₃ 7 = log 7 / log 3'), 'Logaritma üstel işlemin tersidir.',
  ('2ˣ = 5 çözümü?', ['tanım'], 'log₂ 5'),
  ('5^(x − 1) = 3 çözümü?', ['x − 1 = log₅ 3'], '1 + log₅ 3'),
  [('eˣ = 4?', 'ln 4'), ('10ˣ = 30?', 'log 30'), ('2ˣ = −3?', 'Çözüm yok')],
  ('log (a)/log (b) sırasını karıştırmak', 'x = log b / log a.', 'log 3/log 7', 'log 7/log 3'))
k('Logaritmik Denklem', 'logₐ u = c ⇔ u = aᶜ. Bulunan kök koşulu sağlamalıdır.',
  formul('log₂ (x − 3) = 4', 'x − 3 = 16 → x = 19'), 'Tanımdan doğrudan üslü biçime geçilir.',
  ('log₃ (2x + 1) = 2?', ['2x + 1 = 9'], '4'),
  ('log (x − 5) = 1?', ['x − 5 = 10'], '15'),
  [('ln x = 0?', '1'), ('log₅ x = −1?', '1/5'), ('logₓ 36 = 2?', '6')],
  ('aᶜ yerine a · c yazmak', 'Üs alınır.', '2 · 4', '2⁴'))
k('Toplam ve Farklı Logaritmalar', 'Önce tek logaritmada birleştir, sonra çöz; kökleri koşulla sına.',
  formul('log₂ x + log₂ (x − 2) = 3', 'x(x − 2) = 8 → x = 4 (−2 alınmaz)'), 'Birleştirme koşulları gizleyebilir.',
  ('log x + log (x − 3) = 1?', ['x(x − 3) = 10 → 5, −2'], '5'),
  ('log₃ (x + 6) − log₃ x = 1?', ['(x + 6)/x = 3'], '3'),
  [('log₂ x + log₂ 4 = 5?', '8'), ('log x² = 2, x > 0?', '10'), ('log (x) = log (2x − 7)?', '7')],
  ('Negatif kökü de almak', 'log içi pozitif olmalı.', '{−2, 4}', '{4}'))
k('Değişken Değiştirme', 't = aˣ (t > 0) ya da t = logₐ x yazılır.',
  formul('4ˣ − 6 · 2ˣ + 8 = 0', 't = 2ˣ: (t − 2)(t − 4) = 0 → x = 1, 2'), 'Denklem karesel biçime döner.',
  ('(log₂ x)² − 5 log₂ x + 6 = 0?', ['t = 2 ya da 3'], '4 ve 8'),
  ('9ˣ − 2 · 3ˣ − 3 = 0?', ['t = 3 (−1 olmaz)'], '1'),
  [('t = 2ˣ ≤ 0 olabilir mi?', 'Hayır'), ('t = log x negatif olabilir mi?', 'Evet'), ('(ln x)² = 1 kökleri?', 'e ve 1/e')],
  ('t’nin negatif kökünü kullanmak', 'aˣ pozitiftir.', '3ˣ = −1', 'atılır'))
k('Eşitsizlikler', 'a > 1: yön aynı; 0 < a < 1: yön değişir. Logaritmada içi pozitif koşulu eklenir.',
  formul('log₂ (x − 1) < 3', '0 < x − 1 < 8 → 1 < x < 9'), 'Fonksiyonun artan-azalanlığı yönü belirler.',
  ('2ˣ ≥ 16?', ['x ≥ 4'], '[4, ∞)'),
  ('log<sub>0,5</sub> x > 2?', ['0 < x < 0,25'], '(0; 0,25)'),
  [('log₃ x > 2?', 'x > 9'), ('(0,1)ˣ < 0,01?', 'x > 2'), ('log x ≤ 0?', '0 < x ≤ 1')],
  ('Koşulu unutmak', 'log₂ x < 3 için x > 0 da gerekir.', 'x < 8', '0 < x < 8'))
k('Modelleme', '“Kaç yıl sonra?” sorusunda bilinmeyen üstedir; logaritma alınır.',
  formul('1000 · 1,1ᵗ = 2000', 't = log 2 / log 1,1 ≈ 7,3'), 'Üssü aşağı indirmenin yolu logaritmadır.',
  ('100 · 2ᵗ = 1600?', ['2ᵗ = 16'], '4'),
  ('200 · (0,5)ᵗ = 25?', ['(0,5)ᵗ = 1/8'], '3'),
  [('%10 artışla 2 kat: yaklaşık?', '8 yıl (7,3)'), ('500 · 3ᵗ = 4500?', '2'), ('log 2/log 2?', '1')],
  ('Üssü bölerek bulmak', 'Logaritma gerekir.', 't = 2/1,1', 't = log 2 / log 1,1'))

T = K.T
S(T, '2^(x + 3) = 64 denkleminde x kaçtır?', 3, 'x + 3 = 6.', (2, 4, 6, 9))
S(T, '9^(x + 1) = 27ˣ denkleminde x kaçtır?', 2, '2x + 2 = 3x.', (1, 3, 4, 6))
T.m('7ˣ = 12 denkleminin çözümü hangisidir?', 'log₇ 12', ['log₁₂ 7', '12/7', 'log (12 − 7)', '⁷√12'], 'Tanım.')
T.m('3^(x − 2) = 5 denkleminin çözümü hangisidir?', '2 + log₃ 5', ['log₃ 5 − 2', 'log₅ 3 + 2', 'log₃ 7', '2 · log₃ 5'], 'x − 2 = log₃ 5.')
S(T, 'log₅ (x + 4) = 2 denkleminde x kaçtır?', 21, 'x + 4 = 25.', (6, 14, 29, 36))
S(T, 'log₂ (3x − 1) = 3 denkleminde x kaçtır?', 3, '3x = 9.', (2, 4, 7, 9))
S(T, 'log x + log (x − 21) = 2 denklemini sağlayan x kaçtır?', 25, '25 · 4 = 100.', (4, 20, 29, 121))
S(T, 'log₂ (x + 14) − log₂ x = 3 denkleminde x kaçtır?', 2, '(x + 14)/x = 8.', (1, 4, 7, 14))
T.m('log (x² − 5x) = log 6 denkleminin çözüm kümesi hangisidir?', '{−1, 6}', ['{6}', '{2, 3}', '{−6, 1}', '{−1}'], 'x² − 5x − 6 = 0; ikisinde de içi 6.')
T.m('log₃ x + log₃ (x + 6) = 3 denkleminin çözüm kümesi hangisidir?', '{3}', ['{−9, 3}', '{−9}', '{9}', '{3, 9}'], 'x(x + 6) = 27; −9 alınmaz.')
T.m('4ˣ − 5 · 2ˣ + 4 = 0 denkleminin çözüm kümesi hangisidir?', '{0, 2}', ['{1, 4}', '{2}', '{1, 2}', '{0, 4}'], 't = 1, 4.')
S(T, '25ˣ − 4 · 5ˣ − 5 = 0 denkleminde x kaçtır?', 1, '5ˣ = 5.', (-1, 0, 2, 5))
S(T, '(log₃ x)² − 3·log₃ x + 2 = 0 denkleminin kökler toplamı kaçtır?', 12, 'x = 3 ve 9.', (3, 6, 9, 27))
T.m('log₂ (x − 2) ≤ 3 eşitsizliğinin çözüm kümesi hangisidir?', '(2, 10]', ['(−∞, 10]', '[2, 10]', '(2, 8]', '(0, 10]'], '0 &lt; x − 2 ≤ 8.')
T.m('(1/3)ˣ &lt; 27 eşitsizliğinin çözüm kümesi hangisidir?', '(−3, ∞)', ['(−∞, −3)', '(3, ∞)', '(−∞, 3)', '(0, 3)'], '3^(−x) &lt; 3³.')
S(T, 'log<sub>1/2</sub> (x) &gt; −3 eşitsizliğini sağlayan kaç tam sayı x vardır?', 7, '0 &lt; x &lt; 8.', (6, 8, 9, 10))
S(T, '300 · 2ᵗ = 9600 denkleminde t kaçtır?', 5, '2ᵗ = 32.', (4, 6, 16, 32))
S(T, '640 g madde her 3 saatte yarıya iniyor. Kaç saat sonra 40 g kalır?', 12, '4 yarılanma.', (4, 8, 16, 48))
T.o(('Logaritmik denklem çözerken', 'Logaritmanın içi pozitif olmalıdır.', 'Bulunan kökler koşulda denenmelidir.', 'log (u + v) = log u + log v kullanılır.'), {1, 2}, 'Toplam kuralı yoktur.')
S(T, '5 · 3ˣ = 3^(x + 1) + 18 denkleminde x kaçtır?', 2, '2 · 3ˣ = 18.', (1, 3, 6, 9))
T.acik_uclu('log₂ (x + 1) + log₂ (x − 1) = 3 denklemi veriliyor.', [('Koşulu yaz.', 3), ('Denklemi çöz.', 5), ('Elenen değeri ve nedenini yaz.', 2)],
  'a) x &gt; 1.<br>b) x² − 1 = 8 → x = 3.<br>c) x = −3: logaritmanın içi negatif olur.')
T.acik_uclu('Bir hesapta 5000 TL yıllık %8 bileşik artışla büyüyor. log 2 ≈ 0,301 ve log 1,08 ≈ 0,0334 alınacaktır.', [('t yıl sonraki tutarı veren kuralı yaz.', 3), ('Paranın iki katına çıkması için denklemi kur.', 3), ('t’yi yaklaşık bul ve en az kaç tam yıl gerektiğini yaz.', 4)],
  'a) 5000 · 1,08ᵗ.<br>b) 1,08ᵗ = 2.<br>c) t ≈ 9,01; en az 10 tam yıl.')
K.bitir('Üstel ve logaritmik denklem ve eşitsizlikler: aynı taban, logaritma alma, koşul kontrolü, değişken değiştirme ve modelleme.', 'Üstel ve logaritmik fonksiyonlar, karesel denklem.', 'logₐ u = c ⇔ u = aᶜ', 'ustel ve logaritmik denklemler')
