K = Konu(9, 'uslu-koklu', 'Üslü ve Köklü Gösterimler', ['Tam sayı üs', 'Üs kuralları', 'Karekök', 'n. dereceden kök', 'Rasyonel üs', 'Köklü işlemler', 'Bilimsel gösterim'], 21, 901)
k = K.kutu
k('Üslü Gösterim', 'aⁿ, a sayısının n tane çarpımıdır. a ≠ 0 için a⁰ = 1.',
  tab(['üs', '3', '2', '1', '0', '−1', '−2'], ['2ⁿ', '8', '4', '2', '1', '1/2', '1/4']) + liste_('Üs 1 azaldıkça değer 2’ye bölünür.'),
  'Örüntü bozulmasın diye 2⁰ = 1 ve 2⁻¹ = 1/2 olur.',
  ('(−3)⁴ ile −3⁴ sayıları eşit midir?', ['(−3)⁴ = 81', '−3⁴ = −81'], 'Eşit değildir'),
  ('2⁻³ + 4⁰ kaçtır?', [f'2⁻³ = {kesir(1,8)}, 4⁰ = 1'], kesir(9, 8)),
  [('(−2)⁵ kaçtır?', '−32'), ('5⁻² kaçtır?', '1/25'), ('(−1)¹⁰ + (−1)⁷ kaçtır?', '0')],
  ('(−5)² ile −5² aynı mı?', 'Üs yalnız parantezin içindekine ya da hemen altındaki sayıya aittir.', '−5² = 25', '−5² = −25'))
k('Üs Kuralları', 'aᵐ · aⁿ = aᵐ⁺ⁿ &nbsp;•&nbsp; aᵐ : aⁿ = aᵐ⁻ⁿ &nbsp;•&nbsp; (aᵐ)ⁿ = aᵐⁿ',
  formul('2³ · 2² = (2·2·2)·(2·2) = 2⁵', '(2³)² = 2³ · 2³ = 2⁶'),
  'Çarpanları saymak yeterlidir: aynı tabanlar birleşince üsler toplanır.',
  ('3⁵ · 3⁻² ifadesinin değeri nedir?', ['3⁵⁻² = 3³'], '27'),
  ('(2⁴)² : 2⁵ ifadesinin değeri nedir?', ['2⁸ : 2⁵', '= 2³'], '8'),
  [('5⁷ : 5⁵ kaçtır?', '25'), ('4³ sayısı 2’nin kaçıncı kuvvetidir?', '6'), ('2ˣ · 2³ = 2¹⁰ ise x kaçtır?', '7')],
  ('2³ + 2³ işlemi', 'Toplamada üsler toplanmaz.', '2⁶', '2 · 2³ = 2⁴'))
k('Karekök', '√a, karesi a olan negatif olmayan sayıdır (a ≥ 0). √(x²) = |x|.',
  formul('√49 = 7 çünkü 7² = 49', '√((−7)²) = 7'),
  'Karekök sembolü tek bir değer versin diye negatif olmayan kök seçilir.',
  ('√144 − √25 kaçtır?', ['12 − 5'], '7'),
  ('√((−8)²) + √(9²) kaçtır?', ['|−8| + |9|'], '17'),
  [('√81 + √16 kaçtır?', '13'), ('√((−5)²) kaçtır?', '5'), ('√x = 6 ise x kaçtır?', '36')],
  ('√(9 + 16) işlemi', 'Toplamın karekökü, kareköklerin toplamı değildir.', '3 + 4 = 7', '√25 = 5'))
k('Köklü İfadelerde İşlemler', 'a, b ≥ 0 için √a · √b = √(ab) &nbsp;•&nbsp; √(a²·b) = a√b',
  formul('√72 = √(36 · 2) = 6√2', '3√2 + 5√2 = 8√2'),
  'Kök içini tam kare çarpan ile ayırmak, benzer kökleri görünür kılar.',
  ('√50 + √18 kaçtır?', ['5√2 + 3√2'], '8√2'),
  ('√3 · √12 kaçtır?', ['√36'], '6'),
  [('√48 sayısını a√b biçiminde yaz.', '4√3'), ('√75 − √27 kaçtır?', '2√3'), ('√20 · √5 kaçtır?', '10')],
  ('√8 + √2 işlemi', 'Kök içleri aynı olmadan toplanmaz; önce sadeleştirilir.', '√10', '3√2'))
k('Paydayı Rasyonel Yapma', 'Paydadaki kökten kurtulmak için pay ve paydayı aynı kökle çarp.',
  formul(f'{kesir(6, "√3")} = {kesir("6√3", 3)} = 2√3', f'(√5 − 1)(√5 + 1) = 5 − 1 = 4'),
  'Kök kendisiyle çarpılınca kök kalkar; iki terimlide eşleniği kullanılır.',
  (f'{kesir(10, "√5")} kaçtır?', [f'{kesir("10√5", 5)}'], '2√5'),
  (f'{kesir(4, "√3 − 1")} ifadesini paydasız yaz.', ['eşlenik √3 + 1 ile çarp', f'{kesir("4(√3 + 1)", 2)}'], '2√3 + 2'),
  [(f'{kesir(12, "√6")} kaçtır?', '2√6'), (f'{kesir(3, "√3")} kaçtır?', '√3'), (f'{kesir(2, "√5 − √3")} kaçtır?', '√5 + √3')],
  (f'{kesir(1, "√2")} ifadesi', 'Pay ve payda birlikte aynı sayıyla çarpılmalıdır.', '√2', kesir('√2', 2)))
k('n. Dereceden Kök ve Rasyonel Üs', 'a ≥ 0 için a<sup>m/n</sup> = <sup>n</sup>√(aᵐ). Tek dereceli kök negatif sayıda da vardır.',
  formul('8<sup>1/3</sup> = ³√8 = 2', '³√(−27) = −3', '16<sup>3/4</sup> = (⁴√16)³ = 8'),
  '(a<sup>1/n</sup>)ⁿ = a¹ olur; bu yüzden 1/n üssü n. dereceden köktür.',
  ('27<sup>2/3</sup> kaçtır?', ['(³√27)² = 3²'], '9'),
  ('⁵√32 + ³√(−8) kaçtır?', ['2 + (−2)'], '0'),
  [('4<sup>3/2</sup> kaçtır?', '8'), ('⁴√81 kaçtır?', '3'), ('125<sup>−1/3</sup> kaçtır?', '1/5')],
  ('⁴√(−16) sayısı', 'Çift dereceli kökün içi negatif olamaz.', '−2', 'Gerçek sayı değildir'))
k('Bilimsel Gösterim', 'a · 10ⁿ biçiminde; 1 ≤ |a| &lt; 10 ve n tam sayı.',
  formul('45 000 = 4,5 · 10⁴', '0,0032 = 3,2 · 10⁻³'),
  'Çok büyük ve çok küçük sayılar böylece kısalır ve karşılaştırılması kolaylaşır.',
  ('Işık saniyede yaklaşık 300 000 km yol alır. Bu sayıyı bilimsel gösterimle yaz.', ['virgül 5 basamak sola'], '3 · 10⁵'),
  ('(2 · 10³) · (4 · 10⁵) bilimsel gösterimle nedir?', ['8 · 10³⁺⁵'], '8 · 10⁸'),
  [('720 000 bilimsel gösterimle nedir?', '7,2 · 10⁵'), ('0,000 56 bilimsel gösterimle nedir?', '5,6 · 10⁻⁴'), ('(6 · 10⁷) : (3 · 10²) kaçtır?', '2 · 10⁵')],
  ('12 · 10⁴ bilimsel gösterim mi?', 'Katsayı 1 ile 10 arasında olmalıdır.', 'Evet', '1,2 · 10⁵'))
k('Katlanarak Değişim', 'Her adımda aynı sayıyla çarpılan miktar üslü ifadeyle yazılır: başlangıç · çarpanⁿ.',
  tab(['saat', '0', '1', '2', '3'], ['bakteri', '50', '100', '200', '400']) + liste_('n saat sonra: 50 · 2ⁿ'),
  'Toplamak yerine her adımda çarptığımız için üs ortaya çıkar.',
  ('Bir kâğıt her katlamada kalınlığını 2 katına çıkarıyor. 0,1 mm kâğıt 6 kez katlanırsa kalınlık kaç mm olur?', ['0,1 · 2⁶ = 0,1 · 64'], '6,4 mm'),
  ('8 kg’lık bir maddenin yarısı her yıl yok oluyor. 3 yıl sonra kaç kg kalır?', [f'8 · ({kesir(1,2)})³'], '1 kg'),
  [('200 TL her yıl 3 katına çıkarsa 3 yıl sonra kaç TL olur?', '5400'), ('1 mg bakteri her saat 4 katına çıkıyorsa 4 saatte kaç mg olur?', '256'), ('2ⁿ = 128 ise n kaçtır?', '7')],
  ('50 · 2³ işlemi', 'Önce üs alınır, sonra çarpılır.', '100³', '50 · 8 = 400'))

T = K.T
assert (-3)**4 == 81 and 2**-2 == .25
S(T, '2⁵ · 2⁻³ ifadesinin değeri kaçtır?', 2**2, '2⁵⁻³ = 4.', (1, 2, 8, 16))
S(T, '3⁻² + 3⁰ ifadesinin değeri kaçtır?', F(1, 9) + 1, '1/9 + 1 = 10/9.', (F(8, 9), F(1, 9), F(2, 9), F(4, 3)), yaz=kes)
S(T, '(−2)⁴ − 2⁴ + (−2)³ ifadesinin değeri kaçtır?', (-2)**4 - 2**4 + (-2)**3, '16 − 16 − 8 = −8.', (-32, -24, 8, 24))
S(T, '(9²)³ : 3¹⁰ ifadesinin değeri kaçtır?', (9**2)**3 // 3**10, '3¹² : 3¹⁰ = 9.', (3, 27, 81, 1))
S(T, '√98 − √32 ifadesi a√2 biçiminde yazılırsa a kaç olur?', 7 - 4, '7√2 − 4√2 = 3√2.', (2, 4, 5, 11))
S(T, '√6 · √24 ifadesinin değeri kaçtır?', math.isqrt(144), '√144 = 12.', (6, 10, 18, 24))
S(T, '√((−11)²) − √(4²) ifadesinin değeri kaçtır?', 11 - 4, '|−11| − 4 = 7.', (-15, -7, 15, 9))
S(T, '81<sup>3/4</sup> ifadesinin değeri kaçtır?', round(81 ** .75), '(⁴√81)³ = 27.', (9, 12, 18, 54))
S(T, '³√(−64) + √49 ifadesinin değeri kaçtır?', -4 + 7, '−4 + 7 = 3.', (-11, 11, 1, 7))
assert abs(6 / (3 - math.sqrt(3)) - (3 + math.sqrt(3))) < 1e-9
T.m(f'{kesir(6, "3 − √3")} ifadesinin paydasız hâli aşağıdakilerden hangisidir?', '3 + √3', ['3 − √3', '1 + √3', '2 + 2√3', '6 + 2√3'], 'Eşlenik 3 + √3 ile çarpılır: 6(3 + √3)/6.')
T.m('0,000 000 25 sayısının bilimsel gösterimi aşağıdakilerden hangisidir?', '2,5 · 10⁻⁷', ['25 · 10⁻⁸', '2,5 · 10⁻⁶', '2,5 · 10⁷', '0,25 · 10⁻⁶'], 'Virgül 7 basamak sağa kayar.')
S(T, '(4 · 10⁶) · (5 · 10⁻²) çarpımı 2 · 10ⁿ olduğuna göre n kaçtır?', 5, '20 · 10⁴ = 2 · 10⁵.', (3, 4, 6, 12))
S(T, '2ˣ = 32 ve 3ʸ = 81 olduğuna göre x + y kaçtır?', 5 + 4, 'x = 5, y = 4.', (7, 8, 10, 12))
S(T, 'Bir bakteri sayısı her 20 dakikada 2 katına çıkıyor. Başlangıçta 300 bakteri varsa 2 saat sonra kaç bakteri olur?', 300 * 2**6, '2 saatte 6 kez ikiye katlanır: 300 · 64.', (3600, 9600, 38400, 4800))
S(T, 'Alanı 200 cm² olan bir karenin bir kenar uzunluğu a√2 cm’dir. a kaçtır?', 10, '√200 = 10√2.', (5, 8, 20, 100))
S(T, 'Kenar uzunlukları √12 cm ve √27 cm olan dikdörtgenin çevresi k√3 cm’dir. k kaçtır?', 2 * (2 + 3), '2(2√3 + 3√3) = 10√3.', (5, 6, 12, 15))
T.o(('a = 2<sup>30</sup>, b = 3<sup>20</sup>, c = 5<sup>10</sup> veriliyor. Buna göre', 'a &lt; b', 'c &lt; a', 'b &lt; c'), {i for i, z in ((1, 2**30 < 3**20), (2, 5**10 < 2**30), (3, 3**20 < 5**10)) if z}, 'a = 8<sup>10</sup>, b = 9<sup>10</sup>, c = 5<sup>10</sup>.')
T.m('a pozitif bir gerçek sayı olmak üzere √a · ⁴√a ifadesi aşağıdakilerden hangisine eşittir?', 'a<sup>3/4</sup>', ['a<sup>1/8</sup>', 'a<sup>1/6</sup>', 'a<sup>2/6</sup>', 'a<sup>5/4</sup>'], 'a<sup>1/2</sup> · a<sup>1/4</sup> = a<sup>3/4</sup>.')
S(T, '1 bayt yaklaşık 2³ bittir. 2<sup>10</sup> baytlık bir dosyada 2ⁿ bit varsa n kaçtır?', 13, '2<sup>10</sup> · 2³ = 2<sup>13</sup>.', (7, 10, 30, 11))
S(T, 'Kütlesi 3,2 · 10⁻⁴ g olan bir kum tanesinden 5 · 10⁶ tanesinin toplam kütlesi kaç gramdır?', 1600, '3,2 · 5 · 10² = 1600.', (16, 160, 16000, 640))
T.acik_uclu('a = √12 + √27 ve b = √48 veriliyor.', [('a’yı k√3 biçiminde yaz.', 3), ('a − b farkını bul.', 3), ('a · b çarpımını bul.', 4)],
  'a) 2√3 + 3√3 = 5√3.<br>b) b = 4√3, a − b = √3.<br>c) 5√3 · 4√3 = 60.')
T.acik_uclu('Bir laboratuvarda bir hücre her 3 saatte bölünerek 2 hücre oluyor. Başlangıçta 2<sup>4</sup> hücre vardır.',
  [('t saat sonra (t, 3’ün katı) hücre sayısını üslü biçimde yaz.', 4), ('15 saat sonra kaç hücre olur?', 3), ('Hücre sayısı 2<sup>12</sup> olduğunda kaç saat geçmiştir?', 3)],
  'a) 2<sup>4 + t/3</sup>.<br>b) 2<sup>9</sup> = 512.<br>c) 4 + t/3 = 12, t = 24.')
K.bitir('Üslü ve köklü sayılar, 9. sınıfın ilk konusudur ve sonraki pek çok konunun temelidir. Aşağıda üs kurallarından köklü işlemlere, rasyonel üsten bilimsel gösterime kadar her şeyi sade örneklerle anlatıyorum.', 'Tam sayılarda dört işlem, kuvvet ve karekök kavramı.', 'a<sup>m/n</sup> = ⁿ√aᵐ', 'uslu koklu')
