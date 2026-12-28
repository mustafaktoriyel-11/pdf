K = Konu(11, 'logaritma', 'Logaritma', ['Tanım', 'Temel değerler', 'Onluk ve doğal', 'Çarpım-bölüm', 'Üs kuralı', 'Taban değiştirme', 'Koşullar'], 401, 1108,
         testalt=['Tanım', 'Değer bulma', 'Çarpım-bölüm', 'Üs kuralı', 'Taban değiştirme', 'Koşul ve yaklaşık değer'])
k = K.kutu
L = lambda b: f'log<sub>{b}</sub>'
k('Logaritmanın Tanımı', f'a > 0, a ≠ 1, x > 0 için {L("a")} x = y ⇔ aʸ = x.',
  formul('2⁵ = 32 &nbsp;⇔&nbsp; log₂ 32 = 5'), 'Logaritma, üstel fonksiyonun tersidir: “a’nın kaçıncı kuvveti x?” sorusunu cevaplar.',
  (f'{L(3)} 81 kaçtır?', ['3⁴ = 81'], '4'),
  (f'{L(5)} (1/25)?', ['5⁻² = 1/25'], '−2'),
  [('log₂ 8?', '3'), ('log₇ 7?', '1'), ('log₄ 2?', '1/2')],
  ('log₂ 8 = 4 (8/2)', 'Bölme değil kuvvet aranır.', '4', '3'))
k('Temel Değerler', f'{L("a")} 1 = 0, {L("a")} a = 1, {L("a")} aⁿ = n, a^({L("a")} x) = x.',
  tab(['x', '1/2', '1', '2', '8'], ['log₂ x', '−1', '0', '1', '3']), 'Üstel ile logaritma birbirini geri alır.',
  ('log₆ 1 + log₆ 6?', ['0 + 1'], '1'),
  ('3^(log₃ 10)?', ['geri alma'], '10'),
  [('log₉ 9⁵?', '5'), ('5^(log₅ 2)?', '2'), ('log₁₀ 1?', '0')],
  ('log<sub>a</sub> 0 = 1', '0 için logaritma tanımsızdır.', '1', 'tanımsız'))
k('Onluk ve Doğal Logaritma', 'log x tabanı 10, ln x tabanı e ≈ 2,718 olan logaritmadır.',
  tab(['x', '10', '100', '1000', '0,01'], ['log x', '1', '2', '3', '−2']), 'Büyüklük mertebesi ve doğal büyüme hesaplarında en sık bu iki taban kullanılır.',
  ('log 10 000?', ['10⁴'], '4'),
  ('ln e³?', ['taban e'], '3'),
  [('ln 1?', '0'), ('log 0,1?', '−1'), ('log 250 hangi tam sayılar arasında?', '2 ile 3')],
  ('ln ile log’u karıştırmak', 'Tabanları farklıdır.', 'ln 10 = 1', 'log 10 = 1'))
k('Çarpım ve Bölüm', f'{L("a")}(xy) = {L("a")} x + {L("a")} y; {L("a")}(x/y) = {L("a")} x − {L("a")} y.',
  formul('log₂ (8 · 4) = 3 + 2 = 5'), 'Çarparken üsler toplanır.',
  ('log₆ 4 + log₆ 9?', ['log₆ 36'], '2'),
  ('log₃ 54 − log₃ 2?', ['log₃ 27'], '3'),
  [('log 4 + log 25?', '2'), ('log₂ 40 − log₂ 5?', '3'), ('log 2 ≈ 0,301 ise log 20?', '1,301')],
  ('log(x + y) = log x + log y', 'Kural çarpım içindir.', 'x + y', 'x · y'))
k('Üs Kuralı', f'{L("a")} xⁿ = n · {L("a")} x.',
  formul('log₃ 9⁵ = 5 · 2 = 10'), 'xⁿ, x’in n kez çarpımıdır; n tane aynı logaritma toplanır.',
  ('log₂ 4⁶?', ['6 · 2'], '12'),
  ('log √1000?', ['3/2'], '3/2'),
  [('log₅ 25³?', '6'), ('2 · log 5 + log 4?', '2'), ('log₂ √2?', '1/2')],
  ('(log x)² = 2 log x', 'Kural, x’in kuvveti içindir.', '(log x)²', 'log x² = 2 log x'))
k('Taban Değiştirme', f'{L("a")} b = {L("c")} b / {L("c")} a. Özel olarak {L("a")} b · {L("b")} a = 1.',
  formul('log₄ 32 = log₂ 32 / log₂ 4 = 5/2'), 'İki tarafı ortak bir tabanda ifade edince bölüm ortaya çıkar.',
  ('log₉ 27?', ['3/2'], '3/2'),
  ('log₂ 5 · log₅ 8?', ['log₂ 8'], '3'),
  [('log₈ 2?', '1/3'), ('log₃ 7 · log₇ 3?', '1'), ('log 8 / log 2?', '3')],
  ('log a / log b = log(a/b)', 'Bölüm taban değiştirmedir.', 'log(a − b)', 'log<sub>b</sub> a'))
k('Tanımlı Olma Koşulu', f'{L("a")} x için x > 0, a > 0, a ≠ 1.',
  tab(['ifade', 'koşul'], ['log(x − 2)', 'x > 2'], ['log<sub>x</sub> 5', 'x > 0, x ≠ 1'], ['log(9 − x²)', '−3 < x < 3']), 'Pozitif tabanın kuvvetleri yalnız pozitif sayı verir.',
  ('log₂(3x − 6) tanımlı olduğu x?', ['3x − 6 > 0'], 'x > 2'),
  ('log(5 − x) tanım kümesi?', ['5 − x > 0'], '(−∞, 5)'),
  [('log(−4) var mı?', 'Hayır'), ('log<sub>1</sub> 3 var mı?', 'Hayır'), ('log x², x = −3?', 'Tanımlı')],
  ('x ≥ 0 yazmak', '0 da alınmaz.', 'x ≥ 2', 'x > 2'))

T = K.T
S(T, 'log₂ 64 kaçtır?', 6, '2⁶.', (4, 5, 8, 32))
T.m('log₃ (1/27) kaçtır?', '−3', ['3', '1/3', '−1/3', '−9'], '3⁻³.')
T.m('log₁₆ 2 kaçtır?', '1/4', ['4', '1/8', '1/2', '8'], '16^(1/4) = 2.')
S(T, 'log₅ x = 3 ise x kaçtır?', 125, '5³.', (15, 25, 243, 625))
S(T, 'log<sub>x</sub> 49 = 2 ise x kaçtır?', 7, 'x² = 49.', (5, 6, 24, 98))
S(T, 'log₂ (log₃ 81) kaçtır?', 2, 'log₂ 4.', (1, 3, 4, 8))
S(T, 'log₁₂ 4 + log₁₂ 36 kaçtır?', 2, 'log₁₂ 144.', (1, 3, 4, 12))
S(T, 'log₂ 96 − log₂ 3 kaçtır?', 5, 'log₂ 32.', (3, 4, 6, 31))
S(T, 'log 2 + log 50 kaçtır?', 2, 'log 100.', (1, 3, 10, 52))
S(T, 'log₇ 49⁴ kaçtır?', 8, '4 · 2.', (4, 6, 16, 2))
T.m('log 2 = a ve log 3 = b ise log 72 aşağıdakilerden hangisidir?', '3a + 2b', ['2a + 3b', 'a³ + b²', '6ab', '3a · 2b'], '72 = 2³ · 3².')
T.m('log 2 = a ise log 5 aşağıdakilerden hangisidir?', '1 − a', ['1 + a', '10 − a', '5a', 'a/2'], 'log(10/2).')
S(T, '2 · log₄ 8 ifadesinin değeri kaçtır?', 3, '(3/2) · 2.', (1, 2, 4, 6))
S(T, 'log₃ 5 · log₅ 7 · log₇ 9 kaçtır?', 2, 'log₃ 9.', (1, 3, 5, 9))
T.m('ln(e⁵ / e²) kaçtır?', '3', ['7', '10', '5/2', 'e³'], '5 − 2.')
T.m('f(x) = log₃ (2x − 10) fonksiyonunun tanım kümesi hangisidir?', '(5, ∞)', ['[5, ∞)', '(10, ∞)', '(0, ∞)', '(−∞, 5)'], '2x − 10 &gt; 0.')
S(T, 'log(x − 1) + log(7 − x) ifadesinin tanımlı olduğu kaç tam sayı x değeri vardır?', 5, '1 &lt; x &lt; 7.', (4, 6, 7, 8))
S(T, 'log 3 ≈ 0,477 alınırsa 3²⁰ sayısı kaç basamaklıdır?', 10, '20 · 0,477 = 9,54.', (9, 11, 20, 21))
T.o(('Pozitif x, y ve a ≠ 1 için', 'log<sub>a</sub> (xy) = log<sub>a</sub> x + log<sub>a</sub> y', 'log<sub>a</sub> (x + y) = log<sub>a</sub> x + log<sub>a</sub> y', 'log<sub>a</sub> xⁿ = n·log<sub>a</sub> x'), {1, 3}, 'Toplam için kural yoktur.')
S(T, '2^(log₂ 5) + 9^(log₃ 2) kaçtır?', 9, '5 + 4.', (7, 8, 11, 14))
T.acik_uclu('log 2 ≈ 0,30 ve log 3 ≈ 0,48 alınacaktır.', [('log 6 değerini bul.', 3), ('log 45 değerini bul.', 4), ('log₂ 3 değerini yaklaşık hesapla.', 3)],
  'a) 0,78.<br>b) 2 log 3 + log 5 = 0,96 + 0,70 = 1,66.<br>c) 0,48/0,30 = 1,6.')
T.acik_uclu('x = log₂ 24 sayısı veriliyor.', [('x’i 3 + log₂ 3 biçiminde yaz.', 3), ('x’in hangi iki ardışık tam sayı arasında olduğunu bul.', 4), ('2^(x − 3) değerini bul.', 3)],
  'a) log₂ (8·3).<br>b) 4 ile 5.<br>c) 3.')
K.bitir('Logaritma, üslü ifadede üssü bulmaktır. Tanımı, onluk ve doğal logaritmayı, özellikleri, taban değiştirmeyi ve tanım koşullarını anlatıyorum.', 'Üslü ve köklü gösterim, üstel fonksiyon.', 'log<sub>a</sub> x = y ⇔ aʸ = x', 'logaritma')
