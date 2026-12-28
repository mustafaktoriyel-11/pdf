K = Konu(10, 'bayes', 'Bayes Teoremi', ['Geriye doğru soru', 'Ağaç şeması', 'Toplam olasılık', 'Bayes formülü', 'Sıklık tablosu', 'Tanı testi', 'Yorumlama'], 321, 1018,
         testalt=['Toplam olasılık', 'Bayes', 'Tablo', 'Ağaç', 'Test sonuçları', 'Yorum'])
k = K.kutu
def ag(a=('A', '0,6'), b=('B', '0,4'), ad=('0,05', '0,10'), son=('bozuk', 'sağlam'), es=('0,95', '0,90')):
    s = Sek(320, 170); s.daire(14, 85, 3.5, LACIVERT, LACIVERT, 1)
    for y, (n, p), d, e in ((45, a, ad[0], es[0]), (125, b, ad[1], es[1])):
        s.ln((18, 85), (90, y), MAVI, 1.4); s.yz(44, (85 + y) / 2 + (-4 if y < 85 else 14), p, TURUNCU, 12); s.yz(103, y + 4, n)
        for t, q, yy in ((son[0], d, y - 24), (son[1], e, y + 24)):
            s.ln((115, y), (215, yy), MAVI, 1.4); s.yz(165, (y + yy) / 2 - 4, q, TURUNCU, 12); s.yz(250, yy + 4, t, LACIVERT, 12.5)
    return s.svg()
k('Geriye Doğru Soru', 'Sonucu gördük; hangi nedenden geldi? P(neden | sonuç) istenir.',
  tab(['bilinen', 'istenen'], ['P(bozuk | A)', 'P(A | bozuk)'], ['P(pozitif | hasta)', 'P(hasta | pozitif)']),
  'İki olasılık farklı paydalara sahiptir; biri ötekinin yerine geçmez.',
  ('“Yağmurda trafik %80 yoğun” hangi olasılık?', ['koşul yağmur'], 'P(yoğun | yağmur)'),
  ('“Trafik yoğunsa yağmur olma” hangisidir?', ['koşul trafik'], 'P(yağmur | yoğun)'),
  [('P(A|B) ile P(B|A) eşit mi?', 'Genelde hayır'), ('Bayes neyi ters çevirir?', 'Koşulu'), ('Koşul nerede yazılır?', 'Çizginin sağında')],
  ('Ters olasılığı doğrudan almak', 'Taban oranı hesaba katılmalıdır.', 'P(A|B) = P(B|A)', 'Bayes uygula'))
k('Ağaç Şeması', 'İlk dallar nedenler, ikinci dallar sonuçlardır.',
  ag(), 'Her yol boyunca olasılıklar çarpılır.',
  ('A makinesinden ve bozuk olma olasılığı?', ['0,6 · 0,05'], '0,03'),
  ('B’den ve bozuk?', ['0,4 · 0,10'], '0,04'),
  [('A’dan sağlam?', '0,57'), ('B’den sağlam?', '0,36'), ('Dört yolun toplamı?', '1')],
  ('Dalları toplamak yerine çarpmak', 'Aynı yolda çarp, farklı yolları topla.', '0,6 + 0,05', '0,6 · 0,05'))
k('Toplam Olasılık', 'P(sonuç) = her nedenden o sonuca giden yolların toplamı.',
  formul('P(bozuk) = 0,6·0,05 + 0,4·0,10', '= 0,07'), 'Sonuç yalnız bu nedenlerden biriyle oluşabilir.',
  ('Yukarıdaki fabrikada bir ürünün sağlam olma olasılığı?', ['1 − 0,07'], '0,93'),
  ('İki torbadan biri yazı-tura ile seçiliyor: I’de 3K 1M, II’de 1K 3M. Kırmızı olasılığı?', ['(1/2)(3/4) + (1/2)(1/4)'], '1/2'),
  [('Nedenler toplamı?', '1'), ('Yollardan biri 0 ise toplama katılır mı?', 'Katkısı 0'), ('0,3·0,2 + 0,7·0,1?', '0,13')],
  ('Yolların ortalamasını ağırlıksız almak', 'Her neden kendi olasılığıyla ağırlıklanır.', '(0,05+0,10)/2', '0,07'))
k('Bayes Formülü', 'P(A | S) = P(A) · P(S | A) / P(S).',
  formul('P(A | bozuk) = 0,03 / 0,07 = 3/7'), 'Sonuca giden tüm yollar içinde A’dan geçenin payı bulunur.',
  ('Aynı fabrikada bozuk ürünün B’den gelme olasılığı?', ['0,04 / 0,07'], '4/7'),
  ('Sağlam ürünün A’dan gelme olasılığı?', ['0,57 / 0,93'], '19/31'),
  [('P(A|S) + P(B|S)?', '1'), ('Payda nedir?', 'P(S)'), ('Pay nedir?', 'A yolunun olasılığı')],
  ('Paydaya P(A) yazmak', 'Paydada sonucun toplam olasılığı olur.', '0,03/0,6', '0,03/0,07'))
k('Sıklık Tablosu ile Bayes', 'Olasılıkları 1 000 kişilik düşünce deneyine çevirmek hesabı kolaylaştırır.',
  tab(['', 'bozuk', 'sağlam', 'toplam'], ['A', '30', '570', '600'], ['B', '40', '360', '400'], ['toplam', '70', '930', '1000']),
  'Sayılar, ağaç yollarının 1 000 katıdır; oran değişmez.',
  ('Tabloya göre bozuk ürünün A’dan olma olasılığı?', ['30/70'], '3/7'),
  ('Sağlam ürünün B’den olma olasılığı?', ['360/930'], '12/31'),
  [('Toplam bozuk?', '70'), ('A’nın toplamı?', '600'), ('Payda nereden alınır?', 'Koşul sütunundan')],
  ('Satır toplamına bölmek', 'Koşul sütunsa sütun toplamına bölünür.', '30/600', '30/70'))
k('Tanı Testi', 'Nadir durumlarda pozitif sonuçların çoğu yanlış pozitif olabilir.',
  tab(['1000 kişi', 'pozitif', 'negatif'], ['hasta (10)', '9', '1'], ['sağlam (990)', '99', '891']),
  'Sağlam grup çok büyük olduğundan küçük bir hata oranı bile çok kişi eder.',
  ('Tabloya göre pozitif çıkanın hasta olma olasılığı?', ['9 / (9 + 99)'], '1/12'),
  ('Negatif çıkanın sağlam olma olasılığı?', ['891/892'], '891/892'),
  [('Toplam pozitif?', '108'), ('Hasta oranı?', '%1'), ('Pozitif = hasta demek mi?', 'Hayır')],
  ('%90 doğru test → %90 hasta', 'Yaygınlık hesaba katılır.', '%90', 'yaklaşık %8'))
k('Sonucu Yorumlama', 'Bayes, eldeki inancı yeni bilgiyle günceller: önsel olasılık → sonsal olasılık.',
  liste_('önsel: P(hasta) = %1', 'pozitif testten sonra: yaklaşık %8'), 'Bilgi olasılığı değiştirir ama kesinlik vermez.',
  ('Test sonrası olasılık öncekinden büyük mü?', ['%1 → %8'], 'Evet'),
  ('İkinci bağımsız pozitif test olasılığı yükseltir mi?', ['yeni önsel %8'], 'Yükseltir'),
  [('Önsel nedir?', 'Bilgiden önceki'), ('Sonsal nedir?', 'Bilgiden sonraki'), ('Kesinlik sağlar mı?', 'Hayır')],
  ('Taban oranını görmezden gelmek', 'Nadir olayda bu büyük hataya yol açar.', 'yalnız test', 'test + yaygınlık'))

T = K.T
def Q_(metin, dogru, yan, coz, sekil=''):
    assert len(set([dogru] + yan)) == len(yan) + 1, metin; T.m(metin, kes(dogru), [kes(y) for y in yan], coz, sekil=sekil)
def yz(v): return '%' + ond(v)
def P_(metin, dogru, yan, coz, sekil=''):
    assert len(set([dogru] + yan)) == 5, metin; T.m(metin, yz(dogru), [yz(y) for y in yan], coz, sekil=sekil)
on = 'Bir fabrikada ürünlerin %70’i A, %30’u B makinesinde üretiliyor. Bozuk ürün oranı A’da %2, B’de %4’tür. '
P_(on + 'Rastgele bir ürünün bozuk olma olasılığı kaçtır?', F(26, 10), [F(6), F(3), F(14, 10), F(12, 10)], '0,7·2 + 0,3·4.')
Q_(on + 'Bozuk olduğu bilinen ürünün A’dan gelme olasılığı kaçtır?', F(7, 13), [F(6, 13), F(7, 10), F(1, 2), F(2, 3)], '14/26.')
Q_(on + 'Bozuk olduğu bilinen ürünün B’den gelme olasılığı kaçtır?', F(6, 13), [F(7, 13), F(3, 10), F(2, 3), F(1, 3)], '12/26.')
Q_('Yazı-tura ile iki torbadan biri seçilip top çekiliyor. I. torbada 2 kırmızı 2 mavi, II. torbada 3 kırmızı 1 mavi var. Kırmızı çekme olasılığı kaçtır?', F(5, 8), [F(1, 2), F(3, 4), F(2, 3), F(3, 8)], '(1/2)(1/2) + (1/2)(3/4).')
Q_('Aynı deneyde kırmızı top çekildiği biliniyor. II. torbadan olma olasılığı kaçtır?', F(3, 5), [F(2, 5), F(1, 2), F(3, 4), F(3, 8)], '(3/8)/(5/8).')
Q_('Aynı deneyde mavi top çekildiği biliniyor. I. torbadan olma olasılığı kaçtır?', F(2, 3), [F(1, 3), F(1, 2), F(1, 4), F(3, 4)], '(1/4)/(3/8).')
tb = tab(['', 'sigara içen', 'içmeyen', 'toplam'], ['öksürüklü', '30', '30', '60'], ['öksürüksüz', '20', '120', '140'], ['toplam', '50', '150', '200'])
Q_('Tabloya göre öksürüklü olduğu bilinen birinin sigara içme olasılığı kaçtır?', F(1, 2), [F(3, 5), F(3, 20), F(1, 4), F(3, 10)], '30/60.', tb)
Q_('Aynı tabloda sigara içtiği bilinen birinin öksürüklü olma olasılığı kaçtır?', F(3, 5), [F(1, 2), F(3, 10), F(3, 20), F(1, 4)], '30/50.', tb)
P_('Bir kentte günlerin %20’si yağmurlu. Yağmurlu günde servis %50, yağmursuz günde %10 olasılıkla gecikiyor. Servisin gecikme olasılığı kaçtır?', F(18), [F(30), F(60), F(12), F(10)], '0,2·50 + 0,8·10.')
Q_('Aynı kentte servis geciktiğine göre o günün yağmurlu olma olasılığı kaçtır?', F(5, 9), [F(1, 5), F(4, 9), F(1, 2), F(5, 6)], '10/18.')
tt = tab(['1000 kişi', 'pozitif', 'negatif'], ['hasta (20)', '19', '1'], ['sağlam (980)', '49', '931'])
Q_('Tabloya göre testi pozitif çıkan birinin hasta olma olasılığı kaçtır?', F(19, 68), [F(19, 20), F(19, 1000), F(49, 68), F(1, 20)], '19/(19 + 49).', tt)
Q_('Aynı tabloda hasta olan birinin testinin pozitif çıkma olasılığı kaçtır?', F(19, 20), [F(19, 68), F(17, 250), F(19, 980), F(1, 20)], '19/20.', tt)
P_('Aynı tabloda rastgele birinin testinin pozitif çıkma olasılığı yüzde kaçtır?', F(68, 10), [F(2), F(95), F(49, 10), F(5)], '68/1000.', tt)
ag1 = ag(('X', '0,5'), ('Y', '0,5'), ('0,2', '0,6'), ('geçti', 'kaldı'), ('0,8', '0,4'))
Q_('Ağaca göre “geçti” sonucunun Y dalından gelme olasılığı kaçtır?', F(3, 4), [F(1, 4), F(3, 5), F(1, 2), F(2, 5)], '0,30/0,40.', ag1)
Q_('Aynı ağaçta “kaldı” sonucunun X dalından gelme olasılığı kaçtır?', F(2, 3), [F(1, 3), F(4, 5), F(1, 2), F(2, 5)], '0,40/0,60.', ag1)
P_('Bir okulda öğrencilerin %40’ı kız. Kızların %20’si, erkeklerin %30’u gözlüklü. Gözlüklü olma olasılığı yüzde kaçtır?', F(26), [F(25), F(50), F(24), F(8)], '8 + 18.')
Q_('Aynı okulda gözlüklü olduğu bilinen öğrencinin kız olma olasılığı kaçtır?', F(4, 13), [F(2, 5), F(9, 13), F(1, 5), F(2, 13)], '8/26.')
T.o(('Bayes teoreminde', 'Payda, sonucun toplam olasılığıdır.', 'P(A | S) her zaman P(S | A)’ya eşittir.', 'Önsel olasılık sonucu etkiler.'), {1, 3}, 'İki koşullu olasılık farklıdır.')
T.m('Nadir bir hastalık için pozitif test sonucuyla ilgili en doğru yorum hangisidir?', 'Doğrulayıcı inceleme gerekir.', ['Kişi kesin hastadır.', 'Test hiçbir bilgi vermez.', 'Olasılık test doğruluğu kadardır.', 'Kişi kesin sağlamdır.'], 'Yanlış pozitifler çok olabilir.')
Q_('E-postaların %25’i istenmeyendir. “Kazandınız” sözcüğü istenmeyenlerin %40’ında, diğerlerinin %2’sinde geçiyor. Bu sözcüğü içeren e-postanın istenmeyen olma olasılığı kaçtır?', F(20, 23), [F(2, 5), F(1, 4), F(3, 23), F(20, 21)], '10/(10 + 1,5).')
T.acik_uclu('Bir depodaki ürünlerin %50’si X, %30’u Y, %20’si Z firmasındandır. Kusur oranları sırasıyla %2, %3, %5’tir.', [('Rastgele bir ürünün kusurlu olma olasılığını bul.', 4), ('Kusurlu ürünün Z’den gelme olasılığını bul.', 4), ('Hangi firmadan gelme olasılığı en yüksektir?', 2)],
  'a) 0,01 + 0,009 + 0,01 = 0,029.<br>b) 10/29.<br>c) X ve Z eşit (10/29); Y 9/29.')
T.acik_uclu('10 000 kişide 100 kişi hastadır. Test hastaların 95’inde, sağlamların %4’ünde pozitif çıkıyor.', [('Tabloyu oluştur.', 4), ('Pozitif çıkanın hasta olma olasılığını bul.', 4), ('Sonucu bir cümleyle yorumla.', 2)],
  'a) hasta: 95+, 5−; sağlam: 396+, 9504−.<br>b) 95/491 (yaklaşık %19).<br>c) Pozitif sonuç tek başına tanı koydurmaz.')
K.bitir('Bayes teoremi, sonuçtan nedene geri gitmeyi sağlar. Ağaç şeması ve sıklık tablosuyla toplam olasılığı, Bayes bağıntısını ve test sonuçlarının yorumunu anlatıyorum.', 'Koşullu olasılık, iki yönlü tablo, yüzde.', 'P(A|S) = P(A)·P(S|A) / P(S)', 'bayes teoremi')
