K = Konu(11, 'sacilim-korelasyon', 'Serpme Diyagramı ve Korelasyon', ['İki nicel değişken', 'Serpme diyagramı', 'Yön', 'Güç', 'Korelasyon katsayısı', 'Uç değer', 'Neden-sonuç'], 331, 1101,
         testalt=['Diyagram okuma', 'Yön ve güç', 'Katsayı', 'Eğilim doğrusu', 'Uç değer', 'Yorumlama'])
k = K.kutu
def sp(P, xm=10, ym=10, w=150, h=120, dog=None, ad=('x', 'y')):
    s = Sek(w, h + 8); ox, oy = 18, h - 12
    X = lambda v: ox + v / xm * (w - ox - 10); Y = lambda v: oy - v / ym * (oy - 10)
    s.ln((ox, oy), (w - 4, oy), '#222', 1.2); s.ln((ox, oy), (ox, 6), '#222', 1.2); s.yz(w - 7, oy + 14, ad[0], '#222', 12); s.yz(8, 12, ad[1], '#222', 12)
    if dog: s.ln((X(dog[0][0]), Y(dog[0][1])), (X(dog[1][0]), Y(dog[1][1])), TURUNCU, 1.8)
    for a, b in P: s.daire(X(a), Y(b), 3.2, LACIVERT, MAVI, 1)
    return s.svg()
ART = [(1, 2), (2, 2.5), (3, 4), (4, 4), (5, 5.5), (6, 6), (7, 7.5), (8, 7.5), (9, 9)]
AZ = [(x, 10 - y) for x, y in ART]
YOK = [(1, 6), (2, 2), (3, 8), (4, 4), (5, 9), (6, 3), (7, 6), (8, 2), (9, 7)]
ZAYIF = [(1, 3), (2, 6), (3, 2), (4, 5), (5, 7), (6, 3), (7, 8), (8, 5), (9, 8)]
k('İki Nicel Değişken', 'Aynı kişi ya da nesne için iki sayısal ölçüm alınır; her veri bir (x, y) ikilisidir.',
  tab(['öğrenci', 'A', 'B', 'C', 'D'], ['çalışma (saat)', '1', '2', '4', '5'], ['not', '50', '55', '70', '80']),
  'İki ölçümün birlikte nasıl değiştiği ancak eşleştirilerek görülür.',
  ('Boy ve kütle ölçümü nasıl bir veridir?', ['ikisi de sayısal'], 'İki nicel değişken'),
  ('Tabloda C öğrencisinin noktası?', ['(saat, not)'], '(4, 70)'),
  [('“Kan grubu” nicel mi?', 'Hayır'), ('Her nokta neyi gösterir?', 'Bir kişiyi'), ('Yaş ve uyku süresi nicel mi?', 'Evet')],
  ('İki listeyi ayrı ayrı sıralamak', 'Eşleşme bozulur.', 'ayrı sırala', 'çiftleri koru'))
k('Serpme Diyagramı', 'Her veri ikilisi koordinat düzleminde bir nokta olarak işaretlenir.',
  sp(ART, w=220, h=150), 'Noktaların genel dağılımı tablodan daha hızlı fikir verir.',
  ('Bağımsız değişken hangi eksene yazılır?', ['açıklayan değişken'], 'x'),
  ('Diyagramda noktaları birleştirir miyiz?', ['her biri ayrı gözlem'], 'Hayır'),
  [('Nokta sayısı neye eşit?', 'Gözlem sayısı'), ('Ölçek eşit aralıklı olmalı mı?', 'Evet'), ('Aynı x iki noktada olabilir mi?', 'Evet')],
  ('Noktaları çizgi grafiği gibi birleştirmek', 'Sıralı zaman verisi değildir.', 'birleştir', 'yalnız noktala'))
k('İlişkinin Yönü', 'x arttıkça y genelde artıyorsa pozitif, azalıyorsa negatif; düzen yoksa ilişki görülmez.',
  yanyana_(sp(ART), sp(AZ), sp(YOK)), 'Yön, noktaların genel eğiliminden okunur; tek tek noktalardan değil.',
  ('Soldaki diyagramın yönü?', ['x artınca y artıyor'], 'Pozitif'),
  ('Ortadaki diyagramın yönü?', ['y azalıyor'], 'Negatif'),
  [('Hız ile varış süresi?', 'Negatif'), ('Boy ile ayakkabı numarası?', 'Pozitif'), ('Sağdaki diyagram?', 'Belirgin ilişki yok')],
  ('Tek noktaya bakıp yön söylemek', 'Genel eğilime bakılır.', 'bir nokta', 'tüm bulut'))
k('İlişkinin Gücü', 'Noktalar bir doğrunun çevresinde ne kadar sıkı toplanmışsa doğrusal ilişki o kadar güçlüdür.',
  yanyana_(sp(ART, dog=((0, 1), (10, 10))), sp(ZAYIF, dog=((0, 2.8), (10, 8.5)))),
  'Doğruya yakınlık, x’ten y’yi tahmin etme isabetini gösterir.',
  ('Hangisi daha güçlü ilişkidir?', ['noktalar doğruya yakın'], 'Soldaki'),
  ('Tüm noktalar bir doğru üzerindeyse?', ['dağılma yok'], 'Tam doğrusal'),
  [('Güçlü olması için eğim dik mi olmalı?', 'Hayır'), ('Eğri biçim: doğrusal mı?', 'Hayır'), ('Dağınık bulut?', 'Zayıf')],
  ('Eğimi büyük olanı güçlü sanmak', 'Güç yakınlıkla ilgilidir.', 'dik = güçlü', 'sıkı = güçlü'))
k('Korelasyon Katsayısı r', '−1 ≤ r ≤ 1. İşaret yönü, |r| doğrusal ilişkinin gücünü gösterir.',
  tab(['r', '−1', '−0,8', '0', '0,3', '0,95'], ['yorum', 'tam negatif', 'güçlü negatif', 'doğrusal yok', 'zayıf pozitif', 'çok güçlü pozitif']),
  'r birimden bağımsız bir ölçüdür; cm yerine m kullanmak onu değiştirmez.',
  ('r = −0,92 nasıl yorumlanır?', ['işaret ve büyüklük'], 'Güçlü negatif'),
  ('r = 0,6 ile r = −0,8 hangisi güçlü?', ['|−0,8| > |0,6|'], 'r = −0,8'),
  [('r = 1,4 olur mu?', 'Hayır'), ('r = 0 ilişki hiç yok demek mi?', 'Doğrusal yok'), ('En güçlü iki değer?', '1 ve −1')],
  ('Negatif r’yi zayıf sanmak', 'Güç mutlak değerle ölçülür.', '−0,9 < 0,2', '0,9 > 0,2'))
k('Uç Değer', 'Genel düzenden belirgin ayrılan nokta. r’yi ve eğilim doğrusunu çok değiştirebilir.',
  sp(ART[:7] + [(9, 1.5)], w=220, h=150), 'Hesap bütün noktaları kullanır; uzak nokta ağır basar.',
  ('Diyagramda hangi nokta uç değerdir?', ['genel düzenin altında'], '(9; 1,5)'),
  ('Uç değer hemen silinmeli mi?', ['ölçüm hatası mı, gerçek mi?'], 'Önce incelenir'),
  [('Uç değer r’yi küçültebilir mi?', 'Evet'), ('Hatalı kayıt ise?', 'Düzeltilir'), ('Gerçek değerse?', 'Raporda belirtilir')],
  ('Beğenilmeyen veriyi atmak', 'Gerekçesiz veri silmek sonucu çarpıtır.', 'sil', 'incele ve bildir'))
k('Korelasyon Neden-Sonuç Değildir', 'İki değişken birlikte değişebilir; bunun nedeni üçüncü bir değişken olabilir.',
  formul('dondurma satışı ↔ güneş yanığı', 'ortak etken: sıcak ve güneşli günler'),
  'Nedensellik için denetimli deney gerekir.',
  ('Kitap sayısı ile not arasında r = 0,7: kitap almak notu yükseltir mi?', ['aile ilgisi gibi etkenler'], 'Bu veri kanıtlamaz'),
  ('Yalnız 10–12 yaş verisinden yetişkinlere genelleme yapılır mı?', ['aralık dışı'], 'Yapılmaz'),
  [('İlişki güçlü ise neden kesin mi?', 'Hayır'), ('Veri aralığı dışı tahmin güvenilir mi?', 'Az güvenilir'), ('Kaynak ve örneklem sorulmalı mı?', 'Evet')],
  ('“r yüksek, o hâlde sebebi bu”', 'Korelasyon birlikte değişimi ölçer.', 'neden budur', 'ilişki var'))

T = K.T
T.m('Aşağıdakilerden hangisi iki nicel değişkene örnektir?', 'Kol uzunluğu ve boy', ['Göz rengi ve boy', 'Cinsiyet ve kan grubu', 'Takım ve ders', 'Şehir ve meslek'], 'İkisi de ölçüm.')
g1 = sp(AZ, w=180, h=130)
T.m('Grafikteki serpme diyagramı için en uygun yorum hangisidir?', 'Güçlü negatif ilişki', ['Güçlü pozitif ilişki', 'İlişki yok', 'Zayıf pozitif ilişki', 'Sabit değer'], 'x artarken y azalıyor.', sekil=g1)
T.m('Aynı diyagram için korelasyon katsayısı aşağıdakilerden hangisine en yakındır?', '−0,9', ['0,9', '0', '−0,2', '−1,8'], 'Güçlü ve negatif.', sekil=g1)
T.m('Aşağıdaki r değerlerinden hangisi en güçlü doğrusal ilişkiyi gösterir?', '−0,93', ['0,85', '0,40', '−0,12', '0,05'], 'En büyük mutlak değer.')
T.m('Aşağıdakilerden hangisi korelasyon katsayısı <b>olamaz</b>?', '1,2', ['−1', '0', '0,99', '−0,45'], '−1 ile 1 arası.')
T.m('Araç yaşı arttıkça satış fiyatı düşüyorsa r için hangisi beklenir?', 'r &lt; 0', ['r &gt; 0', 'r = 0', 'r = 1', 'r &gt; 1'], 'Negatif yön.')
S(T, 'Eğilim doğrusu y = 5x + 40 ile verilmiştir (x: çalışma saati, y: not). 6 saat için tahmin edilen not kaçtır?', 70, '30 + 40.', (45, 65, 75, 90))
S(T, 'Aynı doğruya göre tahmini notu 85 olan öğrenci kaç saat çalışmıştır?', 9, '5x = 45.', (7, 8, 17, 25))
T.m('y = 5x + 40 doğrusundaki 5 sayısı neyi gösterir?', 'Her ek saatte tahmini not 5 artar.', ['Not her zaman 5 artar.', 'Hiç çalışmayanın notu 5’tir.', 'r değeri 5’tir.', 'En yüksek not 5’tir.'], 'Eğim yorumu.')
S(T, 'Gerçek notu 78 olan ve 7 saat çalışan öğrenci için gerçek − tahmin farkı kaçtır? (y = 5x + 40)', 3, '78 − 75.', (-3, 1, 5, 8))
g2 = sp(ART[:7] + [(9, 1.5)], w=180, h=130)
T.m('Grafikteki uç değer çıkarılırsa r için ne beklenir?', 'r’nin artması', ['r’nin azalması', 'r’nin negatif olması', 'r’nin değişmemesi', 'r’nin 1’den büyük olması'], 'Düzen sıkılaşır.', sekil=g2)
T.m('Aynı diyagramdaki uç değerle ilgili en doğru davranış hangisidir?', 'Kaydın doğruluğunu denetlemek', ['Hemen silmek', 'Değeri değiştirmek', 'Tüm veriyi atmak', 'Görmezden gelmek'], 'Önce incelenir.', sekil=g2)
T.m('Boy santimetre yerine metre ile ölçülürse boy–kütle için r nasıl değişir?', 'Değişmez.', ['100’e bölünür.', '100 ile çarpılır.', 'İşaret değiştirir.', 'Sıfır olur.'], 'Birimden bağımsız.')
T.m('“Bir ilde itfaiyeci sayısı ile yangın hasarı arasında pozitif korelasyon var.” Bu ilişkiyi en iyi hangisi açıklar?', 'Büyük yangınlara daha çok itfaiyeci gider.', ['İtfaiyeciler hasarı artırır.', 'Hasar azsa itfaiyeci yoktur.', 'r hatalı hesaplanmıştır.', 'İki değişken niteldir.'], 'Üçüncü değişken: yangın büyüklüğü.')
T.m('Aşağıdaki değişken çiftlerinden hangisinde negatif ilişki beklenir?', 'Dış sıcaklık ve doğal gaz tüketimi', ['Boy ve kulaç uzunluğu', 'Alışveriş tutarı ve ürün sayısı', 'Yol ve harcanan yakıt', 'Kenar uzunluğu ve çevre'], 'Sıcaklık artınca tüketim azalır.')
T.o(('Serpme diyagramı için', 'Her nokta bir gözlemi gösterir.', 'Noktalar mutlaka birleştirilir.', 'Eğilimin yönü okunabilir.'), {1, 3}, 'Noktalar birleştirilmez.')
T.m('r = 0 bulunan bir veride noktalar parabol biçiminde dizilmiştir. Hangisi doğrudur?', 'Doğrusal olmayan bir ilişki vardır.', ['Hiçbir ilişki yoktur.', 'Güçlü doğrusal ilişki vardır.', 'r yanlış hesaplanmıştır.', 'Veri niteldir.'], 'r yalnız doğrusal ilişkiyi ölçer.')
S(T, 'x: 1, 2, 3, 4 ve y: 3, 5, 7, 9 verisi için tam doğrusal ilişki vardır. x = 10 için doğrunun verdiği y kaçtır?', 21, 'y = 2x + 1.', (19, 20, 23, 30))
T.m('x: 1, 2, 3, 4 ve y: 9, 7, 5, 3 verisi için r kaçtır?', '−1', ['1', '0', '−0,5', '−2'], 'Tam doğrusal, azalan.')
T.m('6–10 yaş çocukların yaş–boy verisinden bulunan doğru ile 40 yaşındaki birinin boyunu tahmin etmek neden yanlıştır?', 'Veri aralığının dışına çıkılmıştır.', ['Yaş nitel değişkendir.', 'Boy ölçülemez.', 'r negatiftir.', 'Örneklem yansızdır.'], 'Aralık dışı tahmin.')
T.acik_uclu('5 öğrencinin günlük telefon süresi (saat) ve uyku süresi (saat): (1, 9), (2, 8,5), (3, 8), (4, 7), (5, 6).', [('Serpme diyagramını çiz.', 4), ('İlişkinin yönünü ve gücünü yorumla.', 3), ('Bu veriden “telefon uykuyu azaltır” sonucu kesin çıkar mı?', 3)],
  'a) Noktalar azalan bir çizgiye yakındır.<br>b) Güçlü negatif.<br>c) Hayır; başka etkenler olabilir ve örneklem küçüktür.')
T.acik_uclu('Bir dükkânda sıcaklık (°C) ile satılan limonata sayısı için eğilim doğrusu y = 4x − 20 bulunmuştur (x: 15–35).', [('30 °C için satış tahmini nedir?', 3), ('Eğimi yorumla.', 4), ('x = 0 için sonucu yorumla.', 3)],
  'a) 100.<br>b) Sıcaklık 1 °C artınca tahmini satış 4 artar.<br>c) −20 anlamsızdır; veri aralığının dışındadır.')
K.bitir('İki sayısal değişken birlikte nasıl değişir? Serpme diyagramını, ilişkinin yönünü ve gücünü, korelasyon katsayısını, uç değeri ve neden-sonuç yanılgısını anlatıyorum.', 'Koordinat düzlemi, doğrunun eğimi, veri toplama.', '−1 ≤ r ≤ 1', 'serpme diyagrami korelasyon')
