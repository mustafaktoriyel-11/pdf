K = Konu(9, 'mantik', 'Mantık Bağlaçları ve Niceleyiciler', ['Önerme', 'Değil', 've – veya', 'ya da', 'İse', 'Ancak ve ancak', 'Her – bazı'], 121, 912,
         testalt=['Önerme', 've, veya, ya da', 'İse', 'Ancak ve ancak', 'Niceleyiciler', 'Karşı örnek'])
k = K.kutu
def dt(*s): return tab(*s)
k('Önerme ve Değili', 'Doğru ya da yanlış olduğu kesin söylenebilen cümleye önerme denir. p’nin değili p′ ile gösterilir.',
  dt(['p', 'D', 'Y'], ['p′', 'Y', 'D']), 'Soru, emir ve kişiden kişiye değişen cümleler önerme değildir.',
  ('“7 asal sayıdır.” önerme midir, değeri nedir?', ['kesin yargı'], 'Önerme, doğru'),
  ('“x > 3” önermesinin değili nedir?', ['büyük değil'], 'x ≤ 3'),
  [('“Kapıyı kapat.” önerme mi?', 'Hayır'), ('“2 + 2 = 5” önermesinin değeri?', 'Yanlış'), ('(p′)′ neye denk?', 'p')],
  ('“x > 3”ün değili “x < 3” mü?', 'Eşitlik durumu da değile aittir.', 'x < 3', 'x ≤ 3'))
k('ve (∧) – veya (∨)', 'p ∧ q yalnız ikisi de doğruysa doğrudur; p ∨ q yalnız ikisi de yanlışsa yanlıştır.',
  dt(['p', 'D', 'D', 'Y', 'Y'], ['q', 'D', 'Y', 'D', 'Y'], ['p ∧ q', 'D', 'Y', 'Y', 'Y'], ['p ∨ q', 'D', 'D', 'D', 'Y']),
  '“Ve” iki koşulu birden ister; “veya” en az birinin sağlanmasıyla yetinir.',
  ('“6 çifttir ve 6 asaldır.” doğru mu?', ['D ∧ Y'], 'Yanlış'),
  ('“6 çifttir veya 6 asaldır.” doğru mu?', ['D ∨ Y'], 'Doğru'),
  [('Y ∧ Y?', 'Y'), ('D ∨ D?', 'D'), ('(p ∨ q)′ neye denk?', 'p′ ∧ q′')],
  ('“veya” yalnız biri demek mi?', 'Matematikte ikisi birden de olabilir.', 'Yalnız biri', 'En az biri'))
k('ya da (⊻)', 'p ⊻ q: ikisinden yalnız biri doğruysa doğrudur.',
  dt(['p', 'D', 'D', 'Y', 'Y'], ['q', 'D', 'Y', 'D', 'Y'], ['p ⊻ q', 'Y', 'D', 'D', 'Y']),
  '“Ya çay ya da kahve” cümlesinde ikisini birden seçmek istenmez.',
  ('p: “3 tektir”, q: “4 tektir” için p ⊻ q?', ['D ⊻ Y'], 'Doğru'),
  ('p: “2 çifttir”, q: “2 asaldır” için p ⊻ q?', ['D ⊻ D'], 'Yanlış'),
  [('Y ⊻ Y?', 'Y'), ('Y ⊻ D?', 'D'), ('p ⊻ p?', 'Y')],
  ('∨ ile ⊻ aynı mı?', 'İkisi de doğruyken sonuç değişir.', 'Aynı', 'Farklı'))
k('İse (⇒)', 'p ⇒ q yalnız p doğru, q yanlışken yanlıştır.',
  dt(['p', 'D', 'D', 'Y', 'Y'], ['q', 'D', 'Y', 'D', 'Y'], ['p ⇒ q', 'D', 'Y', 'D', 'D']),
  '“Yağmur yağarsa yer ıslanır” sözü yalnız yağmur yağıp yer ıslanmazsa bozulur.',
  ('“4 tek sayı ise 4 asaldır.” doğru mu?', ['Y ⇒ Y'], 'Doğru'),
  ('“Kare ise dikdörtgendir” önermesinin karşıtı nedir?', ['p ile q yer değiştirir'], 'Dikdörtgen ise karedir'),
  [('D ⇒ Y?', 'Y'), ('p ⇒ q’nun karşıt tersi?', 'q′ ⇒ p′'), ('p ⇒ q neye denk?', 'p′ ∨ q')],
  ('Karşıtı da doğru olmak zorunda mı?', 'Her dikdörtgen kare değildir.', 'Zorunda', 'Zorunda değil'))
k('Ancak ve Ancak (⇔)', 'p ⇔ q, iki değer aynıysa doğrudur: (p ⇒ q) ∧ (q ⇒ p).',
  dt(['p', 'D', 'D', 'Y', 'Y'], ['q', 'D', 'Y', 'D', 'Y'], ['p ⇔ q', 'D', 'Y', 'Y', 'D']),
  'İki yönlü koşul: biri olmadan öteki de olmaz.',
  ('“n çifttir ⇔ n² çifttir” (n tam sayı) doğru mu?', ['iki yön de sağlanır'], 'Doğru'),
  ('“x = 2 ⇔ x² = 4” doğru mu?', ['x = −2 için x² = 4'], 'Yanlış'),
  [('D ⇔ Y?', 'Y'), ('Y ⇔ Y?', 'D'), ('Eşkenar ⇔ açılar 60° mi?', 'Evet')],
  ('⇒ görünce ⇔ saymak', 'Ters yön ayrıca gösterilmelidir.', 'x = 2 ⇔ x² = 4', 'x = 2 ⇒ x² = 4'))
k('Niceleyiciler: Her (∀) – Bazı (∃)', '∀x: her x için; ∃x: en az bir x için. (∀x, p)′ = ∃x, p′ &nbsp;•&nbsp; (∃x, p)′ = ∀x, p′',
  formul('“Her kuş uçar” ifadesinin değili: “Uçmayan en az bir kuş vardır.”'),
  '“Her” iddiasını çürütmek için tek karşı örnek yeter.',
  ('“∀x ∈ ℝ, x² > 0” doğru mu?', ['x = 0 için 0 > 0 değil'], 'Yanlış'),
  ('“∃x ∈ ℕ, x + 3 = 1” doğru mu?', ['x = −2 doğal sayı değil'], 'Yanlış'),
  [('“Her asal sayı tektir” için karşı örnek?', '2'), ('(∃x, x > 5)′ nedir?', '∀x, x ≤ 5'), ('“∃x ∈ ℤ, x² = 9” doğru mu?', 'Doğru')],
  ('“Her”in değili “hiçbiri” mi?', 'Uymayan bir tane bulunması yeter.', 'Hiçbiri', 'En az biri değil'))

T = K.T
import itertools as it
AD = lambda p: 'D' if p else 'Y'
T.m('Aşağıdakilerden hangisi bir önermedir?', '15 sayısı 4’e tam bölünür.', ['Pencereyi aç.', 'Saat kaç?', 'Matematik ne güzel!', 'Lütfen sessiz olun.'], 'Doğruluk değeri kesindir (yanlış).')
T.m('“Her öğrenci ödevini yaptı.” önermesinin değili hangisidir?', 'Ödevini yapmayan en az bir öğrenci vardır.', ['Hiçbir öğrenci ödevini yapmadı.', 'Bazı öğrenciler ödevini yaptı.', 'Her öğrenci ödevini yapmadı.', 'Ödevini yapan en az bir öğrenci vardır.'], '∀ değili ∃ olur.')
T.m('“x ≤ −4” önermesinin değili aşağıdakilerden hangisidir?', 'x &gt; −4', ['x ≥ −4', 'x &lt; −4', 'x &gt; 4', 'x = −4'], 'Eşitlik ilk önermededir.')
T.m('p: D, q: Y ise aşağıdakilerden hangisi doğrudur?', 'p ∨ q', ['p ∧ q', 'p ⇒ q', 'p ⇔ q', 'p′ ∨ q'], 'Biri doğruysa “veya” doğrudur.')
T.m('p: Y, q: Y ise aşağıdakilerden hangisi yanlıştır?', 'p ⊻ q', ['p ⇒ q', 'p ⇔ q', 'p′ ∧ q′', 'p ∨ q′'], 'Yalnız biri doğru olmalıydı.')
T.m('(p ∨ q′)′ önermesi aşağıdakilerden hangisine denktir?', 'p′ ∧ q', ['p′ ∨ q', 'p ∧ q′', 'p′ ∧ q′', 'p ∨ q'], 'De Morgan.')
T.m('(p ⇒ q)′ önermesi aşağıdakilerden hangisine denktir?', 'p ∧ q′', ['p′ ∨ q', 'p′ ∧ q', 'q ⇒ p', 'p′ ⇒ q′'], 'Yalnız p doğru, q yanlışken.')
T.m('“Bir sayı 6’ya bölünüyorsa 3’e de bölünür.” önermesinin karşıt tersi hangisidir?', '3’e bölünmüyorsa 6’ya bölünmez.', ['3’e bölünüyorsa 6’ya bölünür.', '6’ya bölünmüyorsa 3’e bölünmez.', '6’ya bölünüyorsa 3’e bölünmez.', '3’e bölünmüyorsa 6’ya bölünür.'], 'q′ ⇒ p′.')
T.m('p ⇒ q yanlış olduğuna göre p ve q’nun değerleri sırasıyla nedir?', 'D, Y', ['D, D', 'Y, D', 'Y, Y', 'Bulunamaz'], 'Tek yanlış durum.')
T.m('p ∧ q′ önermesi doğru ise p ⇔ q ile p ∨ q’nun değerleri sırasıyla nedir?', 'Y, D', ['D, D', 'D, Y', 'Y, Y', 'Bulunamaz'], 'p = D, q = Y.')
S(T, 'p, q, r önermelerinin doğruluk tablosunda kaç satır bulunur?', 8, '2³.', (3, 6, 9, 16))
sayi = sum(1 for p, q, r in it.product((1, 0), repeat=3) if (p and q) or r)
S(T, 'p, q, r için oluşturulan tabloda (p ∧ q) ∨ r kaç satırda doğrudur?', sayi, 'r doğru 4 satır, bir satır daha.', (3, 4, 6, 7))
T.m('Aşağıdakilerden hangisi p ne olursa olsun her zaman doğrudur?', 'p ∨ p′', ['p ∧ p′', 'p ⇔ p′', 'p ⇒ p′', 'p ⊻ p'], 'Biri mutlaka doğrudur.')
T.m('Aşağıdaki önermelerden hangisi doğrudur?', '∃x ∈ ℤ, 2x + 6 = 0', ['∀x ∈ ℝ, x² &gt; x', '∃x ∈ ℕ, x² = 2', '∀x ∈ ℕ, x − 1 ∈ ℕ', '∀x ∈ ℤ, x² ≥ 1'], 'x = −3.')
T.m('“Her tek sayı asaldır.” iddiasını çürüten karşı örnek hangisidir?', '9', ['3', '5', '2', '4'], '9 tektir ama asal değil.')
T.m('“Üçgen eşkenar ise ikizkenardır.” önermesinin karşıtı hangisidir ve doğru mudur?', 'İkizkenar ise eşkenardır; yanlış', ['İkizkenar ise eşkenardır; doğru', 'Eşkenar değilse ikizkenar değildir; doğru', 'İkizkenar değilse eşkenar değildir; doğru', 'Eşkenar ise ikizkenar değildir; yanlış'], '5, 5, 8 üçgeni karşı örnek.')
T.m('Ali: “Yağmur yağarsa maça gitmem.” diyor. Hangi durumda Ali sözünü tutmamış olur?', 'Yağmur yağdı ve maça gitti.', ['Yağmur yağmadı, maça gitti.', 'Yağmur yağmadı, maça gitmedi.', 'Yağmur yağdı, maça gitmedi.', 'Hava kapalıydı, maça gitmedi.'], 'p doğru, q yanlış.')
T.o(('x bir tam sayı olmak üzere', 'x² tek ⇔ x tek', 'x &gt; 3 ⇒ x² &gt; 9', 'x² &gt; 9 ⇒ x &gt; 3'), {1, 2}, 'x = −4 üçüncüsünü bozar.')
T.m('“∀x ∈ ℝ, x + 1 &gt; x” önermesinin değili hangisidir?', '∃x ∈ ℝ, x + 1 ≤ x', ['∀x ∈ ℝ, x + 1 ≤ x', '∃x ∈ ℝ, x + 1 &gt; x', '∃x ∈ ℝ, x + 1 &lt; x', '∀x ∈ ℝ, x + 1 &lt; x'], '∀ → ∃, &gt; → ≤.')
T.m('Bir kapı “kart okutuldu ∧ (şifre doğru ∨ parmak izi tanındı)” doğruysa açılıyor. Hangi durumda <b>açılmaz</b>?', 'Kart yok, şifre doğru, parmak izi tanındı', ['Kart var, şifre doğru, parmak izi yok', 'Kart var, şifre yanlış, parmak izi tanındı', 'Kart var, ikisi de doğru', 'Kart var, şifre doğru, parmak izi tanındı'], 'Kart koşulu şarttır.')
T.acik_uclu('p: “12 sayısı 3’e tam bölünür”, q: “12 asal sayıdır” önermeleri veriliyor.', [('p ve q’nun doğruluk değerlerini yaz.', 2), ('p ∧ q, p ∨ q, p ⇒ q, q ⇒ p değerlerini bul.', 4), ('(p ∧ q)′ önermesini cümleyle yaz.', 4)],
  'a) p: D, q: Y.<br>b) Y, D, Y, D.<br>c) “12, 3’e tam bölünmez veya 12 asal değildir.”')
T.acik_uclu('“Her doğal sayı n için n² + n + 11 asaldır.” iddiası veriliyor.', [('n = 1, 2, 3 için değerleri hesapla.', 3), ('Bu örnekler iddiayı kanıtlar mı? Açıkla.', 3), ('Bir karşı örnek bul.', 4)],
  'a) 13, 17, 23.<br>b) Kanıtlamaz; her n için gösterilmeli.<br>c) n = 10: 121 = 11².')
K.bitir('Mantık, matematikte “ve”, “veya”, “ise”, “her”, “bazı” sözlerinin tam olarak ne demek olduğunu belirler. Doğruluk tabloları, değil alma ve karşı örnekle adım adım anlatıyorum.', 'Sayı kümeleri ve temel eşitsizlikler.', '(∀x, p)′ ≡ ∃x, p′', 'mantik baglaclari')
