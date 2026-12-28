K = Konu(9, 'veri-analizi', 'Veri Analizi', ['Araştırma sorusu', 'Ortalama', 'Ortanca ve mod', 'Açıklık', 'Çeyrekler', 'Kutu grafiği', 'Standart sapma'], 131, 913,
         testalt=['Ortalama', 'Ortanca ve mod', 'Açıklık ve çeyrek', 'Kutu grafiği', 'Yayılım', 'Yorumlama'])
k = K.kutu
def nokta_g(v, x0, x1, w=280, ad=''):
    from collections import Counter
    c = Counter(v); h = 14 * max(c.values()) + 34; s = Sek(w, h + (16 if ad else 0)); u = 16 if ad else 0
    if ad: s.yz(w / 2, 12, ad, LACIVERT, 12.5)
    X = lambda t: 18 + (t - x0) / (x1 - x0) * (w - 36)
    s.ln((8, u + h - 22), (w - 8, u + h - 22), '#222', 1.2)
    for t in range(x0, x1 + 1):
        s.ln((X(t), u + h - 25), (X(t), u + h - 19), '#222', 1); s.yz(X(t), u + h - 5, str(t), '#222', 11)
    for t, n in c.items():
        for i in range(n): s.daire(X(t), u + h - 31 - 13 * i, 5, MAVI, MAVI, 1)
    return s.svg()
import statistics as st
k('İstatistiksel Araştırma', 'Araştırma sorusu veriye göre yanıtlanır ve cevabın kişiden kişiye değişmesi beklenir. Süreç: soru → veri toplama → düzenleme → yorum.',
  tab(['adım', 'örnek'], ['soru', 'Sınıfımız kaç saat uyuyor?'], ['veri', '30 öğrenciye sor'], ['görselleştir', 'nokta grafiği, histogram'], ['yorum', 'çoğunluk 6–7 saat']),
  'Soru baştan net olursa hangi verinin, kimden toplanacağı belli olur.',
  ('“Dünya’nın kaç uydusu var?” araştırma sorusu mudur?', ['tek ve sabit cevap'], 'Hayır'),
  ('“9. sınıflar okula kaç dakikada geliyor?” sorusunda veri nicel midir?', ['sayıyla ölçülür'], 'Evet'),
  [('Boy uzunluğu nicel mi?', 'Evet'), ('Göz rengi nicel mi?', 'Hayır'), ('Yalnız arkadaşlarına sormak yansız mı?', 'Hayır')],
  ('Her soru istatistik sorusu mu?', 'Verilerde değişkenlik beklenmelidir.', 'Evet', 'Hayır'))
V = [3, 5, 6, 6, 7, 9, 13]
k('Ortalama, Ortanca, Mod', 'Ortalama: toplam / sayı. Ortanca: sıralı verinin ortası. Mod: en çok tekrar eden.',
  nokta_g(V, 3, 13) + liste_('3, 5, 6, 6, 7, 9, 13 → ortalama 7, ortanca 6, mod 6'),
  'Uç değer (13) ortalamayı yukarı çeker, ortancayı ise pek etkilemez.',
  ('4, 8, 6, 10 verisinin ortalaması ve ortancası?', ['28/4 = 7', '(6 + 8)/2 = 7'], '7 ve 7'),
  ('2, 9, 2, 5, 7 verisinin ortancası ve modu?', ['sırala: 2, 2, 5, 7, 9'], '5 ve 2'),
  [('1, 2, 3, 4, 5 ortalaması?', '3'), ('Ortalaması 10 olan 4 sayının toplamı?', '40'), ('7, 7, 1, 1 kaç modlu?', '2')],
  ('Sıralamadan ortanca almak', 'Ortanca sıralı veride bulunur.', 'Sırasız orta', 'Önce sırala'))
k('Açıklık ve Çeyrekler', 'Açıklık = en büyük − en küçük. Ç₁ alt yarının, Ç₃ üst yarının ortancasıdır. Çeyrekler açıklığı = Ç₃ − Ç₁.',
  formul('2, 4, 5 | 7 | 8, 10, 15', 'Ç₁ = 4, ortanca = 7, Ç₃ = 10'),
  'Çeyrekler açıklığı verinin ortadaki yarısının ne kadar yayıldığını gösterir; uç değerlerden etkilenmez.',
  ('3, 6, 7, 9, 12, 14, 18 verisinin çeyrekler açıklığı?', ['Ç₁ = 6, Ç₃ = 14'], '8'),
  ('Aynı verinin açıklığı?', ['18 − 3'], '15'),
  [('5, 5, 5 açıklığı?', '0'), ('1, 3, 5, 7: ortanca?', '4'), ('Ç₃ = 20, Ç₁ = 12: ÇA?', '8')],
  ('Tek sayıdaki veride ortancayı yarılara katmak', 'Ortanca, alt ve üst yarının dışında tutulur.', 'Yarılara ekle', 'Dışarıda tut'))
k('Kutu Grafiği', 'En küçük, Ç₁, ortanca, Ç₃ ve en büyük değerle çizilir.',
  kutu_grafik([(10, 20, 25, 35, 50)], 10, 50, 10),
  'Her bölüm (bıyıklar ve kutunun iki yarısı) verinin yaklaşık dörtte birini taşır.',
  ('Şekilde ortanca ve çeyrekler açıklığı kaçtır?', ['Ç₁ = 20, Ç₃ = 35'], '25 ve 15'),
  ('Verinin yaklaşık yüzde kaçı 35’in üstündedir?', ['en üst dörtte bir'], '%25'),
  [('Şekilde açıklık?', '40'), ('Kutunun içindeki veri oranı?', '%50'), ('Ortanca kutunun tam ortasında olmak zorunda mı?', 'Hayır')],
  ('Uzun bölümde daha çok veri var sanmak', 'Uzunluk yayılımı gösterir, sayıyı değil.', 'Daha çok veri', 'Daha yaygın veri'))
k('Standart Sapma: Kavram', 'Verilerin ortalamadan uzaklaşma ölçüsüdür. Küçükse veriler ortalamaya yakın, büyükse dağınıktır.',
  nokta_g([4, 5, 5, 5, 6], 1, 9, ad='A') + nokta_g([1, 3, 5, 7, 9], 1, 9, ad='B'),
  'İki grubun ortalaması 5 olsa da B’nin noktaları merkezden daha uzaktır.',
  ('A ve B’den hangisinin standart sapması büyüktür?', ['B daha dağınık'], 'B'),
  ('7, 7, 7, 7 verisinin standart sapması kaçtır?', ['hepsi ortalamada'], '0'),
  [('Her veriye 3 eklenirse standart sapma?', 'Değişmez'), ('Daha istikrarlı sporcu: sapması küçük olan mı?', 'Evet'), ('Standart sapma negatif olabilir mi?', 'Hayır')],
  ('Ortalaması büyük olanın sapması büyük mü?', 'Sapma yayılımla ilgilidir, büyüklükle değil.', 'Evet', 'İlgisizdir'))
k('Sonuçları Tartışma', 'Grafikte eksenin başlangıcı, örneklemin kimlerden ve kaç kişiden oluştuğu sorgulanır.',
  sutun(['A', 'B'], [52, 50], 200, 110, ymax=52) + liste_('Fark yalnız 2; eksen kesilirse dev görünür.'),
  'Küçük ya da yanlı bir örneklem bütün topluluk için genelleme yapmaya yetmez.',
  ('Yalnız basketbol takımına sorularak “okulun en sevilen sporu” bulunabilir mi?', ['yanlı örneklem'], 'Hayır'),
  ('3 kişiye sorup “herkes böyle” demek doğru mu?', ['örneklem çok küçük'], 'Hayır'),
  [('Rastgele seçim yanlılığı azaltır mı?', 'Evet'), ('Uç değer varsa hangi merkez ölçüsü?', 'Ortanca'), ('Ekseni 0’dan başlamayan grafiğe dikkat mi?', 'Evet')],
  ('Ortalama her şeyi anlatır mı?', 'Yayılım da verilmelidir.', 'Yeter', 'Yayılımla birlikte'))

T = K.T
S(T, '7, 12, 9, 15, 7 verisinin aritmetik ortalaması kaçtır?', 10, '50/5.', (9, 11, 12, 7))
S(T, '14, 3, 9, 11, 6, 17 verisinin ortancası kaçtır?', 10, '3, 6, 9, 11, 14, 17 → (9 + 11)/2.', (9, 11, 12, 14))
S(T, '4, 8, 8, 5, 4, 8, 6 verisinin modu kaçtır?', 8, '8 üç kez.', (4, 5, 6, 7))
S(T, '23, 41, 18, 35, 29 verisinin açıklığı kaçtır?', 23, '41 − 18.', (6, 18, 29, 41))
S(T, '2, 5, 6, 8, 11, 13, 14, 19 verisinin çeyrekler açıklığı kaçtır?', 8, 'Ç₁ = 5,5; Ç₃ = 13,5.', (7, 9, 17, 6))
S(T, 'Ortalaması 16 olan 5 sayıdan dördü 12, 18, 15 ve 21’dir. Beşincisi kaçtır?', 14, '80 − 66.', (12, 16, 18, 15))
S(T, '6 kişinin yaş ortalaması 20’dir. Gruba 34 yaşında biri katılırsa ortalama kaç olur?', 22, '154/7.', (21, 24, 27, 23))
S(T, 'Kutu grafiğine göre ortanca kaçtır?', 45, 'Kutudaki turuncu çizgi.', (30, 40, 60, 75), kutu_grafik([(20, 30, 45, 60, 80)], 20, 80, 10))
S(T, 'Kutu grafiğine göre çeyrekler açıklığı kaçtır?', 30, '60 − 30.', (15, 45, 60, 40), kutu_grafik([(20, 30, 45, 60, 80)], 20, 80, 10))
T.m('Aşağıdaki veri gruplarından hangisinin standart sapması sıfırdır?', '9, 9, 9, 9', ['0, 1, 2, 3', '−2, 0, 2', '1, 1, 9, 9', '5, 6, 5, 6'], 'Bütün değerler eşit.')
T.m('Aşağıdaki veri gruplarından hangisinin standart sapması en büyüktür?', '2, 2, 18, 18', ['9, 10, 10, 11', '8, 10, 10, 12', '7, 9, 11, 13', '10, 10, 10, 10'], 'Değerler ortalamadan en uzak.')
T.m('Bir veri grubundaki her sayıya 5 ekleniyor. Aşağıdakilerden hangisi <b>değişmez</b>?', 'Açıklık', ['Ortalama', 'Ortanca', 'Mod', 'En küçük değer'], 'Uzaklıklar aynı kalır.')
S(T, 'Ortalaması 12 olan bir veri grubunun her elemanı 3 ile çarpılırsa yeni ortalama kaç olur?', 36, '3 · 12.', (12, 15, 24, 39))
T.m('A: ortalama 70, standart sapma 4. B: ortalama 70, standart sapma 12. Hangisi doğrudur?', 'A’nın notları ortalamaya daha yakındır.', ['B daha istikrarlıdır.', 'A’nın en yüksek notu kesin büyüktür.', 'B’de kimse 70 altında değildir.', 'İki sınıfın dağılımı aynıdır.'], 'Küçük sapma, az yayılım.')
T.m('Bir mahallede aylık gelirler sorulurken çok yüksek gelirli bir kişi de vardır. Tipik geliri en iyi hangi ölçü anlatır?', 'Ortanca', ['Ortalama', 'Açıklık', 'En büyük değer', 'Toplam'], 'Uç değerden az etkilenir.')
S(T, 'Nokta grafiğindeki verilerin ortancası kaçtır?', st.median([2, 3, 3, 4, 4, 4, 5, 8, 9]), '9 verinin 5.’si.', (3, 5, 6, 8), nokta_g([2, 3, 3, 4, 4, 4, 5, 8, 9], 2, 9))
T.m('Okulda spor tercihini araştırmak için en uygun örneklem hangisidir?', 'Her sınıftan rastgele seçilen öğrenciler', ['Yalnız voleybol takımı', 'Yalnız 9. sınıflar', 'Öğretmenin arkadaşları', 'Spor salonundakiler'], 'Temsil gücü en yüksek.')
T.o(('1, 4, 6, 9, 30 veri grubu için', 'Ortalama ortancadan büyüktür.', 'Açıklık 29’dur.', 'Mod 30’dur.'), {1, 2}, 'Ortalama 10, ortanca 6; tekrar eden yok.')
S(T, '5, 8, x, 12, 15 sıralı verisinin ortalaması 10 ise ortanca kaçtır?', 10, 'x = 10.', (8, 9, 11, 12))
S(T, 'Bir öğrencinin 4 sınav ortalaması 72’dir. Ortalamayı 75’e çıkarmak için 5. sınavdan kaç almalıdır?', 87, '375 − 288.', (75, 78, 84, 90))
T.acik_uclu('Bir sınıftaki 9 öğrencinin bir haftada okuduğu sayfa sayıları: 40, 55, 30, 70, 55, 90, 45, 55, 100.', [('Ortalama, ortanca ve modu bul.', 4), ('Açıklık ve çeyrekler açıklığını bul.', 4), ('Hangi merkez ölçüsünü seçerdin, neden?', 2)],
  'a) 60; 55; 55.<br>b) 70; Ç₁ = 42,5, Ç₃ = 80, ÇA = 37,5.<br>c) Ortanca: büyük değerler ortalamayı yükseltiyor.')
T.acik_uclu('İki basketbolcunun 5 maçtaki sayıları: Ece 14, 15, 16, 15, 15; Duru 5, 25, 10, 20, 15.', [('İki oyuncunun ortalamasını bul.', 3), ('Hangisinin standart sapması büyüktür? Açıkla.', 4), ('Son saniyede istikrarlı bir oyuncu isteyen antrenör kimi seçmeli?', 3)],
  'a) 15 ve 15.<br>b) Duru: değerleri ortalamadan uzak.<br>c) Ece.')
K.bitir('Veri analizi, sayı yığınından anlamlı bir sonuç çıkarmaktır. Merkez ve yayılım ölçülerini, kutu grafiğini, standart sapmanın ne söylediğini ve bir sonucu nasıl sorgulayacağını anlatıyorum.', 'Ortalama hesabı, sıralama, grafik okuma.', 'ÇA = Ç₃ − Ç₁', 'veri analizi')
