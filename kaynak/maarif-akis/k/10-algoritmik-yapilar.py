K = Konu(10, 'algoritmik-yapilar', 'Algoritmik Yapılar ve Fonksiyonlar', ['Girdi-işlem-çıktı', 'Sözde kod', 'Koşul', 'Döngü', 'Fonksiyon hesaplama', 'Parçalı fonksiyon', 'İzleme tablosu'], 281, 1014,
         testalt=['Akış okuma', 'Koşul', 'Döngü', 'Fonksiyon', 'İzleme', 'Tasarım'])
k = K.kutu
def kod(*s): return '<div style="font-family:monospace;font-size:13px;line-height:19px;text-align:left;display:inline-block;background:#f3f5fd;border:1px solid #c9d2f5;border-radius:8px;padding:7px 14px;color:#16235a;white-space:pre">' + '\n'.join(s) + '</div>'
def orta(h): return '<div style="text-align:center">' + h + '</div>'
k('Girdi, İşlem, Çıktı', 'Algoritma; bir problemi sonlu ve sıralı adımlarla çözen yoldur.',
  akis(['Başla', 'x oku', 'y ← 2x + 3', 'y yaz', 'Bitir']), 'Sıra önemlidir: değer okunmadan işlem yapılamaz.',
  ('Akışta x = 4 ise çıktı?', ['2 · 4 + 3'], '11'),
  ('Çıktı 17 ise girdi?', ['2x + 3 = 17'], '7'),
  [('y ← x + 5, x = 2?', '7'), ('Akışta x = 0?', '3'), ('Algoritma sonlu olmalı mı?', 'Evet')],
  ('← işaretini eşitlik sanmak', 'Sağdaki hesaplanıp soldakine yazılır.', 'x = x + 1 imkânsız', 'x ← x + 1'))
k('Sözde Kod', 'Adımlar programlama diline benzer sade bir dille yazılır: oku, yaz, eğer, iken, için.',
  orta(kod('oku a, b', 's ← a + b', 'yaz s / 2')), 'Dil ayrıntıları olmadan mantık görünür.',
  ('a = 8, b = 14 ise çıktı?', ['(8 + 14)/2'], '11'),
  ('Bu algoritma ne bulur?', ['toplamın yarısı'], 'İki sayının ortalaması'),
  [('t ← 5; t ← t · 2; t?', '10'), ('a = 3: yaz a · a?', '9'), ('“oku” ne yapar?', 'Girdi alır')],
  ('Atama sırasını unutmak', 'Sonraki adım güncel değeri kullanır.', 't eski', 't güncel'))
k('Koşul Yapısı', 'Eğer koşul doğruysa bir yol, değilse başka yol izlenir.',
  akis(['Başla', 'n oku', ('n çift mi?', 'n ← n / 2', 'n ← 3n + 1'), 'n yaz', 'Bitir']), 'Her girdi koşula göre tek bir yola düşer.',
  ('“n çiftse n/2, değilse 3n + 1” için n = 10?', ['çift'], '5'),
  ('Aynı kuralda n = 7?', ['tek'], '22'),
  [('n = 4 sonucu?', '2'), ('n = 1 sonucu?', '4'), ('Koşul kaç sonuç verir?', 'İki: doğru/yanlış')],
  ('İki yolu da uygulamak', 'Yalnız koşulun sonucu olan yol izlenir.', 'ikisi', 'biri'))
k('Döngü Yapısı', 'Koşul sağlandığı sürece adımlar tekrarlanır.',
  orta(kod('t ← 0', 'i ← 1 den 5 e:', '    t ← t + i', 'yaz t')), 'Tekrarlı işlemleri tek tek yazmak yerine döngü kurulur.',
  ('Yukarıdaki kodun çıktısı?', ['1+2+3+4+5'], '15'),
  ('“t ← t·2, t = 1’den başlayıp 4 kez” sonucu?', ['1→2→4→8→16'], '16'),
  [('i = 1..3 toplamı?', '6'), ('Sonsuz döngü ne zaman olur?', 'Koşul hep doğru'), ('x ← 2 üç kez çarpım: 2³?', '8')],
  ('Sayacı başlatmamak', 't ← 0 olmadan toplam belirsizdir.', 'başlatmaz', 't ← 0'))
k('Fonksiyon Hesaplayan Algoritma', 'f(x) kuralı adımlara ayrılır; ters algoritma adımları sondan başa geri alır.',
  tab(['adım', 'f', 'ters'], ['1', '3 ile çarp', '5 çıkar'], ['2', '5 ekle', '3’e böl']),
  'Sonuca uygulanan işlemlerin tersi ters sırayla yapılır.',
  ('“Kare al, sonra 1 çıkar” x = 6 için?', ['36 − 1'], '35'),
  ('“3 ile çarp, 5 ekle” çıktısı 23 ise girdi?', ['(23 − 5)/3'], '6'),
  [('Kare al (x = −3)?', '9'), ('“2 ekle, 4 ile çarp”, x = 1?', '12'), ('Ters algoritma ne verir?', 'Girdiyi')],
  ('Ters sırayı unutmak', 'En son yapılan önce geri alınır.', '3’e böl, 5 çıkar', '5 çıkar, 3’e böl'))
k('Parçalı Fonksiyon', 'Farklı aralıklarda farklı kural; algoritmada koşulla yazılır.',
  orta(kod('oku x', 'eğer x < 0: y ← −x', 'değilse:    y ← x²', 'yaz y')), 'Koşul, hangi kuralın kullanılacağını belirler.',
  ('x = −4 için y?', ['x < 0'], '4'),
  ('x = 3 için y?', ['değilse'], '9'),
  [('x = 0 için y?', '0'), ('x = −1?', '1'), ('x = 5?', '25')],
  ('x = 0’ı yanlış kola koymak', '0 < 0 yanlıştır.', 'y = −0 kolu', 'x² kolu'))
k('İzleme Tablosu', 'Her tekrarda değişkenlerin değerleri tabloda tutulur.',
  tab(['i', '1', '2', '3', '4'], ['çarpım p', '1', '2', '6', '24']), 'Hata ve çıktı adım adım görülür.',
  ('p ← 1, i = 1..4, p ← p·i: çıktı?', ['tabloyu izle'], '24'),
  ('a ← 3, b ← 7, a ← a+b, b ← a−b: b?', ['a = 10, b = 3'], '3'),
  [('s ← 0; i = 2, 4, 6 için s ← s + i?', '12'), ('x ← 10; x ← x − 3 iki kez?', '4'), ('p ← 1, 2’şer çarp 3 kez?', '8')],
  ('Eski değeri kullanmak', 'Atamadan sonra yeni değer geçerlidir.', 'b = 7 − 7', 'b = a − b'))

T = K.T
def y(x): return f'{x}'
S(T, '“x oku; y ← 5x − 2; y yaz” algoritmasında x = 6 için çıktı kaçtır?', 28, '30 − 2.', (20, 26, 30, 32), akis(['Başla', 'x oku', 'y ← 5x − 2', 'y yaz', 'Bitir']))
S(T, 'Aynı algoritmanın çıktısı 43 ise girdi kaçtır?', 9, '5x = 45.', (7, 8, 11, 213))
S(T, 'Akış şemasına göre n = 15 girilirse çıktı kaçtır?', 46, '15 tek: 3 · 15 + 1.', (7, 16, 45, 48), akis(['Başla', 'n oku', ('n çift mi?', 'n ← n / 2', 'n ← 3n + 1'), 'n yaz', 'Bitir']))
S(T, 'Aynı kural n = 6’dan başlayıp çıktıya yeniden uygulanarak 1’e ulaşılıyor. Kaç uygulama gerekir?', 8, '6→3→10→5→16→8→4→2→1.', (6, 7, 9, 10))
S(T, 't ← 0; i = 1’den 10’a kadar t ← t + i. Çıktı kaçtır?', 55, '10 · 11/2.', (45, 50, 66, 100), kod('t ← 0', 'i ← 1 den 10 a:', '    t ← t + i', 'yaz t'))
S(T, 'p ← 1; i = 1’den 5’e kadar p ← p · i. Çıktı kaçtır?', 120, '5!.', (15, 24, 60, 625))
S(T, 't ← 0; i = 1’den 9’a kadar (yalnız tek i) t ← t + i. Çıktı kaçtır?', 25, '1+3+5+7+9.', (16, 20, 36, 45))
S(T, 'x ← 100; x &gt; 10 iken x ← x/2. Döngü bitince x kaçtır?', F(25, 4), '50, 25, 12,5, 6,25.', (F(25, 2), F(25, 8), 10, 5), kod('x ← 100', 'iken x > 10:', '    x ← x / 2', 'yaz x'), yaz=lambda v: ond(v), adim=F(1, 4))
S(T, 's ← 1; s &lt; 100 iken s ← 3s. Son s kaçtır?', 243, '1,3,9,27,81,243.', (81, 99, 100, 729))
S(T, '“Kare al, 4 ekle, 2’ye böl” algoritmasında girdi 6 ise çıktı kaçtır?', 20, '(36 + 4)/2.', (8, 16, 40, 50))
S(T, '“7 ile çarp, 3 çıkar” algoritmasının çıktısı 46 ise girdi kaçtır?', 7, '49/7.', (6, 8, 49, 319))
T.m('f(x) = 2x + 9 fonksiyonunun tersini hesaplayan algoritma hangisidir?', 'Sayıdan 9 çıkar, sonra 2’ye böl.', ['Sayıyı 2’ye böl, sonra 9 çıkar.', 'Sayıya 9 ekle, sonra 2 ile çarp.', 'Sayıdan 2 çıkar, sonra 9’a böl.', 'Sayıyı 2 ile çarp, sonra 9 çıkar.'], 'Ters işlem, ters sıra.')
S(T, 'eğer x ≥ 0 ise y ← x − 4, değilse y ← x² . f(−5) + f(5) kaçtır?', 26, '25 + 1.', (2, 10, 24, 34))
T.m('Aşağıdaki koşullardan hangisi “x 10 ile 20 arasında (uçlar dahil)” durumunu verir?', 'x ≥ 10 ve x ≤ 20', ['x ≥ 10 veya x ≤ 20', 'x &gt; 10 ve x &lt; 20', 'x ≤ 10 ve x ≥ 20', 'x = 10 veya x = 20'], 'İki koşul birlikte.')
S(T, 'a ← 5, b ← 8; c ← a; a ← b; b ← c. Son durumda a − b kaçtır?', 3, 'Değerler yer değiştirir: 8 − 5.', (-3, 0, 5, 13))
T.m('Akış şemasında altı dalgalı dikdörtgen neyi gösterir?', 'Çıktıyı (sonucu yazdırmayı)', ['Veri girişini', 'Karar vermeyi', 'Matematiksel işlemi', 'Algoritmanın başlangıcını'], 'Dalgalı şekil çıktıdır.')
S(T, '“n oku; k ← 0; n &gt; 0 iken n ← n div 10, k ← k+1; yaz k” (div: tam bölüm). n = 52 307 için çıktı kaçtır?', 5, 'Basamak sayısı.', (4, 6, 7, 17))
S(T, 'i = 1’den 30’a kadar, i hem 2’ye hem 3’e bölünüyorsa sayaç artıyor. Sayaç kaç olur?', 5, '6’nın katları.', (3, 6, 10, 15))
T.o(('Bir algoritmada', 'Adımlar sıralı olmalıdır.', 'Döngünün sonlanacağı koşul olmalıdır.', 'Koşulun iki yolu da her çalışmada uygulanır.'), {1, 2}, 'Yalnız bir yol.')
S(T, 'Fonksiyon g(x): x’i 3 ile çarp, sonra 2 çıkar. g(g(4)) kaçtır?', 28, 'g(4) = 10; g(10) = 28.', (10, 26, 30, 34))
T.acik_uclu('Bir sayının mutlak değerini yazdıran algoritma tasarlanacaktır.', [('Sözde kodu yaz.', 5), ('x = −8 ve x = 3 için izle.', 3), ('Kullandığın yapının adını yaz.', 2)],
  'a) oku x; eğer x &lt; 0: y ← −x; değilse y ← x; yaz y.<br>b) 8 ve 3.<br>c) Koşul (seçim) yapısı.')
T.acik_uclu('1’den n’e kadar çift sayıların toplamını bulan algoritma yazılacaktır.', [('Sözde kodu yaz.', 5), ('n = 10 için çıktıyı bul.', 3), ('n tek olsaydı algoritma çalışır mıydı? Açıkla.', 2)],
  'a) t ← 0; i = 2’den n’e 2’şer: t ← t + i; yaz t.<br>b) 30.<br>c) Evet; döngü n’i geçmeyen son çift sayıda durur.')
K.bitir('Algoritma, fonksiyon hesaplamayı adımlara ayırır. Sözde kod, koşul, döngü, parçalı fonksiyon, ters algoritma ve izleme tablosunu anlatıyorum.', 'Fonksiyon kavramı, dört işlem.', 'girdi → işlem → çıktı', 'algoritmik yapilar')
