K = Konu(9, 'algoritma', 'Algoritma ve Akış Şeması', ['Algoritma', 'Akış şeması', 'Sözde kod', 'Koşul', 'Döngü', 'İz sürme', 'Çizge ile modelleme'], 111, 911,
         testalt=['Adım izleme', 'Koşul', 'Döngü', 'Sözde kod', 'Akış şeması', 'Çizge'])
k = K.kutu
def kod(*s): return '<div style="font-family:DejaVu Sans Mono,monospace;font-size:13px;line-height:21px;text-align:left;background:#f4f6ff;border:1px solid #cfd8f8;border-radius:8px;padding:6px 14px;white-space:pre">' + '<br>'.join(s) + '</div>'
def cizge(P, E, w=260, h=130, et=None):
    s = Sek(w, h)
    for i, (a, b) in enumerate(E):
        s.ln(P[a], P[b], MAVI, 1.8)
        if et: s.yz((P[a][0] + P[b][0]) / 2 + et[i][1], (P[a][1] + P[b][1]) / 2 + et[i][2], et[i][0], TURUNCU, 12.5)
    for a, p in P.items(): s.daire(p[0], p[1], 13, ACIK, LACIVERT, 1.8); s.yz(p[0], p[1] + 5, a)
    return s.svg()
PG = {'A': (30, 65), 'B': (100, 20), 'C': (100, 110), 'D': (185, 65), 'E': (235, 20)}
EG = [('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'D'), ('D', 'E'), ('B', 'C')]
k('Algoritma Nedir?', 'Bir problemi çözen, sırası belli, sonlu ve açık adımlar dizisidir. Girdi alır, işlem yapar, çıktı verir.',
  akis(['Başla', 'a ve b’yi al', 'T = a + b', 'O = T / 2', 'O’yu yaz', 'Bitir']),
  'Adımlar belirsiz olmazsa herkes (ya da bilgisayar) aynı sonuca ulaşır.',
  ('Şemada a = 6, b = 10 girilirse çıktı nedir?', ['T = 16'], '8'),
  ('Bu algoritma ne hesaplar?', ['toplamın yarısı'], 'İki sayının ortalaması'),
  [('a = 7, b = 7 için çıktı?', '7'), ('Girdiler hangileri?', 'a ve b'), ('Algoritma sonsuza kadar sürebilir mi?', 'Hayır')],
  ('Adım sırası önemsiz mi?', 'T hesaplanmadan O bulunamaz.', 'Önemsiz', 'Önemli'))
k('Akış Şeması', 'Oval: başla/bitir. Paralelkenar: veri girişi. Dikdörtgen: işlem. Eşkenar dörtgen: karar. Dalgalı şekil: çıktı.',
  akis_lejant(akis(['Başla', 'n’yi al', ('n > 0 mı?', '“pozitif” yaz', '“değil” yaz'), 'Bitir'])),
  'Şekiller adımın türünü bir bakışta ayırır.',
  ('Karar kutusundan kaç yol çıkar?', ['evet ve hayır'], '2'),
  ('“Fiyatı KDV ile çarp” hangi kutuya yazılır?', ['bu bir işlemdir'], 'Dikdörtgen'),
  [('Karar kutusunun şekli?', 'Eşkenar dörtgen'), ('n = −3 için bu şema “pozitif” yazar mı?', 'Hayır'), ('Akış yönünü ne gösterir?', 'Oklar')],
  ('Karar kutusuna işlem yazmak', 'Karar kutusunda evet/hayır diye yanıtlanan soru olur.', 'T = a + b', 'T > 50 mi?'))
k('Koşullu Yapı: eğer – değilse', 'Koşul doğruysa bir yol, yanlışsa öteki yol çalışır.',
  kod('n al', 'eğer n mod 2 = 0 ise', '    "çift" yaz', 'değilse', '    "tek" yaz'),
  '“n mod 2” n’nin 2 ile bölümünden kalandır; kalan sıfırsa sayı çifttir.',
  ('n = 17 için çıktı nedir?', ['17 mod 2 = 1'], 'tek'),
  ('29 mod 5 kaçtır?', ['29 = 5 · 5 + 4'], '4'),
  [('n = 0 için çıktı?', 'çift'), ('15 mod 4?', '3'), ('not ≥ 50 ise geçti: 50 için?', 'geçti')],
  ('“≥” yerine “>” yazmak', 'Sınır değeri ayrıca denenmelidir.', 'n > 50', 'n ≥ 50'))
k('Döngü: tekrar et', 'Aynı adımlar koşul sağlandığı sürece tekrarlanır.',
  kod('T ← 0', 'i = 1’den 4’e kadar', '    T ← T + i', 'T’yi yaz') + tab(['i', '1', '2', '3', '4'], ['T', '1', '3', '6', '10']),
  'Tekrar eden işi bir kez yazıp döngüye almak algoritmayı kısaltır.',
  ('Döngü 1’den 10’a kadar olsaydı T kaç olurdu?', ['1 + 2 + … + 10'], '55'),
  ('T ← 1, i = 1…5 için T ← T · 2 sonucu?', ['2⁵'], '32'),
  [('i = 1…3 için T ← T + 2i (T = 0)?', '12'), ('i = 2, 4, 6 toplamı?', '12'), ('Koşul hiç bozulmazsa?', 'Sonsuz döngü')],
  ('T ← T + i eşitlik mi?', 'Atamadır: yeni T, eski T’ye i eklenerek bulunur.', 'Denklem', 'Atama'))
k('İz Sürme ve Hata Bulma', 'Değişkenlerin her adımdaki değerini tabloya yaz; yanlış adımı bulursun.',
  kod('a ← 3, b ← 5', 'a ← b', 'b ← a') + liste_('Sonuç: a = 5, b = 5 (yer değişmedi)'),
  'İkinci satırda a’nın eski değeri silindi; yer değiştirmek için yardımcı değişken gerekir: t ← a, a ← b, b ← t.',
  ('a ← 4, b ← a + 3, a ← a · b sonunda a kaçtır?', ['b = 7', 'a = 4 · 7'], '28'),
  ('t ← a, a ← b, b ← t; a = 1, b = 9 ise son durum?', ['t = 1'], 'a = 9, b = 1'),
  [('x ← 2, x ← x · x, x ← x · x?', '16'), ('s ← 10, s ← s − 3 (iki kez)?', '4'), ('Test için sınır değer denenmeli mi?', 'Evet')],
  ('Yalnız tek örnekle denemek', 'Farklı ve sınır değerlerle denenmelidir.', 'Bir örnek yeter', 'Birkaç durum gerekir'))
k('Çizge ile Modelleme', 'Nesneler düğüm, aralarındaki ilişkiler ayrıt olur. Bir düğümün derecesi ona bağlı ayrıt sayısıdır.',
  cizge(PG, EG), 'Yol, arkadaşlık, görev sırası gibi ilişkiler çizge ile sade biçimde görülür.',
  ('Şekilde B düğümünün derecesi kaçtır?', ['A, C, D ile bağlı'], '3'),
  ('A’dan E’ye en az kaç ayrıtla gidilir?', ['A–B–D–E'], '3'),
  [('E’nin derecesi?', '1'), ('Ayrıt sayısı?', '6'), ('Derecelerin toplamı?', '12')],
  ('Çizgide uzunluk önemli mi?', 'Yalnız hangi düğümlerin bağlı olduğu önemlidir.', 'Önemli', 'Bağlantı önemli'))

T = K.T
def al(a, b): return kod(*a) if not b else kod(*a)
def calistir(n):
    k_ = 0
    while n > 1: n = n // 2 if n % 2 == 0 else 3 * n + 1; k_ += 1
    return k_
S(T, 'x ← 5, y ← 2x + 1, x ← y − x işlemlerinden sonra x kaçtır?', 6, 'y = 11, x = 6.', (5, 11, 16, 4))
S(T, '47 mod 6 işleminin sonucu kaçtır?', 47 % 6, '47 = 6 · 7 + 5.', (1, 7, 4, 3))
S(T, 'Aşağıdaki sözde kod n = 8 için ne yazar?', 21, '8 > 5 olduğundan 8 · 2 + 5.', (13, 16, 3, 26), kod('n al', 'eğer n > 5 ise', '    s ← 2·n + 5', 'değilse', '    s ← n − 5', 's yaz'))
S(T, 'Akış şemasına göre n = 3 ve n = 9 girildiğinde yazılan iki sayının toplamı kaçtır?', 21, '−2 + 23.', (13, 19, 26, 31), akis(['Başla', 'n al', ('n > 5 mi?', '2n + 5 yaz', 'n − 5 yaz'), 'Bitir']))
S(T, 'Döngü sonunda yazılan T kaçtır?', sum(range(1, 8)), '1’den 7’ye toplam.', (21, 36, 49, 7), kod('T ← 0', 'i = 1’den 7’ye kadar', '    T ← T + i', 'T yaz'))
S(T, 'Döngü sonunda yazılan P kaçtır?', 120, '1 · 2 · 3 · 4 · 5.', (15, 24, 60, 720), kod('P ← 1', 'i = 1’den 5’e kadar', '    P ← P · i', 'P yaz'))
S(T, 'Kod çalıştığında kaç kez “merhaba” yazılır?', len(range(3, 20, 4)), 'i = 3, 7, 11, 15, 19.', (4, 6, 16, 17), kod('i ← 3', 'i < 20 olduğu sürece', '    "merhaba" yaz', '    i ← i + 4'))
S(T, 'n ← 6 ile başlayıp “n > 1 iken: çiftse n/2, tekse 3n + 1” kuralı uygulanıyor. n = 1 oluncaya kadar kaç adım yapılır?', calistir(6), '6, 3, 10, 5, 16, 8, 4, 2, 1.', (6, 7, 9, 10))
T.m('Akış şemasında “kullanıcıdan sayı al” adımı hangi şekille gösterilir?', 'Paralelkenar', ['Dikdörtgen', 'Eşkenar dörtgen', 'Oval', 'Altı dalgalı dikdörtgen'], 'Veri girişi paralelkenardır.')
T.m('“Girilen iki sayıdan büyüğünü yaz” algoritmasında karar kutusuna ne yazılmalıdır?', 'a &gt; b mi?', ['a + b', 'b ← a', 'a’yı yaz', 'başla'], 'Karar bir sorudur.')
T.m('Akış şemasında X ile gösterilen şeklin görevi hangisidir?', 'Koşulu sınayıp akışı iki kola ayırmak', ['Algoritmayı başlatmak', 'Kullanıcıdan veri almak', 'Matematiksel işlem yapmak', 'Sonucu ekrana yazmak'], 'Eşkenar dörtgen karar şeklidir.', sekil=akis(['X'], kosul=(0,)))
T.m('a ← 7, b ← 2 için a ile b’nin değerlerini doğru biçimde yer değiştiren adımlar hangisidir?', 't ← a, a ← b, b ← t', ['a ← b, b ← a', 'b ← a, a ← b', 't ← a, b ← t, a ← b', 'a ← b, t ← a, b ← t'], 'Yardımcı değişken önce a’yı saklar.')
S(T, 'Bir otopark algoritması: saat ≤ 2 ise ücret 50; değilse 50 + 20 · (saat − 2). saat = 6 için ücret kaç TL’dir?', 130, '50 + 80.', (120, 170, 80, 110))
S(T, 'Not ortalaması algoritması 3 notu toplayıp 3’e bölüyor ve “O ≥ 50 ise geçti” diyor. Notlar 40, 45 ve x ise geçmek için x en az kaçtır?', 65, '85 + x ≥ 150.', (50, 55, 60, 70))
S(T, 'Şekildeki çizgede C düğümünün derecesi kaçtır?', 3, 'A, D, B.', (1, 2, 4, 5), cizge(PG, EG))
S(T, 'Bir çizgede 7 ayrıt vardır. Düğümlerin derecelerinin toplamı kaçtır?', 14, 'Her ayrıt iki düğüme sayılır.', (7, 12, 16, 21))
S(T, '5 kişilik bir grupta herkes herkesle bir kez tokalaşıyor. Bu durumun çizgesinde kaç ayrıt olur?', 10, '4 + 3 + 2 + 1.', (5, 8, 20, 25))
S(T, 'Şekildeki yol ağında ayrıtların üzerindeki sayılar km’dir. A’dan D’ye en kısa yol kaç km’dir?', 9, 'A–C–B–D: 2 + 3 + 4.', (10, 11, 12, 7), cizge({'A': (30, 65), 'B': (130, 18), 'C': (130, 112), 'D': (230, 65)}, [('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'D'), ('B', 'C')], et=[('6', -8, -8), ('2', -8, 16), ('4', 8, -8), ('10', 10, 16), ('3', 10, 4)]))
T.o(('İyi bir algoritma için', 'Adımlar açık olmalıdır.', 'Sonlu adımda bitmelidir.', 'Yalnız tek bir girdide çalışmalıdır.'), {1, 2}, 'Uygun bütün girdilerde çalışmalıdır.')
S(T, 'x ← 1 ile başlayıp “x < 50 iken x ← 3x” uygulanıyor. Döngü bittiğinde x kaçtır?', 81, '1, 3, 9, 27, 81.', (27, 50, 243, 54))
T.acik_uclu('Bir sinemada yaşı 12’den küçük olanlara 80 TL, 65 yaş ve üstüne 90 TL, diğerlerine 140 TL bilet kesiliyor.', [('Bu kuralı sözde kodla yaz.', 4), ('Yaşı 12, 65 ve 8 olan üç kişinin toplam ücretini bul.', 3), ('Algoritmayı hangi yaş değerleriyle denemelisin, neden?', 3)],
  'a) eğer y &lt; 12: 80; değilse eğer y ≥ 65: 90; değilse 140.<br>b) 140 + 90 + 80 = 310 TL.<br>c) Sınırlar: 11, 12, 64, 65.')
T.acik_uclu('1’den n’ye kadar olan çift sayıların toplamını bulan bir algoritma isteniyor.', [('Adımları sözde kodla yaz.', 4), ('n = 10 için iz tablosu yap ve sonucu bul.', 4), ('Aynı sonucu daha az tekrarla nasıl bulursun?', 2)],
  'a) T ← 0; i = 2’den n’ye 2’şer: T ← T + i; T yaz.<br>b) 2, 6, 12, 20, 30.<br>c) Çift sayı adedi k ise T = k(k + 1) = 5 · 6 = 30.')
K.bitir('Algoritma, bir işi adım adım tarif etmenin matematiksel yoludur. Akış şeması, sözde kod, koşul, döngü, iz sürme ve çizge ile modellemeyi küçük örneklerle anlatıyorum.', 'Dört işlem, bölmede kalan, temel eşitsizlikler.', 'Girdi → işlem → çıktı', 'algoritma ve akis semasi')
