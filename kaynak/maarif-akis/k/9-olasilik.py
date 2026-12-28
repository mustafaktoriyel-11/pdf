K = Konu(9, 'olasilik', 'Deneysel ve Teorik Olasılık', ['Deney ve çıktı', 'Deneysel olasılık', 'Göreli sıklık', 'Teorik olasılık', 'İki aşamalı deney', 'Üç aşamalı deney', 'Tümleyen'], 141, 914,
         testalt=['Örnek uzay', 'Deneysel olasılık', 'Teorik olasılık', 'Ağaç şeması', 'Tümleyen', 'Yorumlama'])
k = K.kutu
def torba(r, m, w=200):
    n = r + m; s = Sek(w, 90); s.dik(10, 8, w - 20, 74, '#f4f6ff', LACIVERT, 1.6, 18)
    for i in range(n):
        x = 30 + (i % 5) * (w - 60) / 4; y = 30 + (i // 5) * 28
        s.daire(x, y, 10, LACIVERT, TURUNCU if i < r else MAVI, 1.4)
    return s.svg()
def zar_t():
    return '<table class="tb">' + '<tr><th>+</th>' + ''.join(f'<th>{j}</th>' for j in range(1, 7)) + '</tr>' + ''.join('<tr><th>' + str(i) + '</th>' + ''.join(f'<td>{i+j}</td>' for j in range(1, 7)) + '</tr>' for i in range(1, 7)) + '</table>'
k('Deney, Örnek Uzay, Olay', 'Yapılabilecek bütün sonuçların kümesi örnek uzaydır; olay onun bir alt kümesidir.',
  formul('zar: E = {1, 2, 3, 4, 5, 6}', '“çift gelmesi”: A = {2, 4, 6}'),
  'Sonuçları eksiksiz ve yinelemesiz yazmak doğru saymanın ilk adımıdır.',
  ('Bir zar atılıyor. “4’ten büyük” olayı nedir?', ['4 dahil değil'], '{5, 6}'),
  ('İki para atılınca örnek uzayda kaç sonuç vardır?', ['YY, YT, TY, TT'], '4'),
  [('Bir paranın örnek uzayı?', '{Y, T}'), ('Zarda asal gelme olayı?', '{2, 3, 5}'), ('Zarda 7 gelmesi nasıl bir olay?', 'İmkânsız')],
  ('YT ile TY aynı mı?', 'Paralar farklıdır; iki ayrı sonuçtur.', 'Aynı', 'Farklı'))
k('Deneysel Olasılık', 'Deneysel olasılık = olayın gerçekleşme sayısı / deneme sayısı.',
  tab(['atış', '10', '100', '1000'], ['yazı', '7', '54', '503'], ['göreli sıklık', '0,70', '0,54', '0,503']),
  'Deneme sayısı arttıkça göreli sıklık genellikle teorik değere yaklaşır.',
  ('Raptiye 200 kez atılmış, 120 kez sivri ucu yukarı gelmiş. Deneysel olasılık?', ['120/200'], '0,6'),
  ('Deneysel olasılığı 0,35 olan olay 400 denemede yaklaşık kaç kez beklenir?', ['0,35 · 400'], '140'),
  [('50 atışta 20 basket: deneysel olasılık?', '0,4'), ('Daha güvenilir: 20 deneme mi 2000 mi?', '2000'), ('Göreli sıklık 1’den büyük olur mu?', 'Hayır')],
  ('10 atışta 7 yazı → para hileli', 'Az denemede sapma normaldir.', 'Kesin hileli', 'Daha çok deneme gerekir'))
k('Teorik Olasılık', 'Eş olasılıklı sonuçlarda P(A) = istenen sonuç sayısı / tüm sonuç sayısı. 0 ≤ P(A) ≤ 1.',
  torba(3, 5) + liste_('3 turuncu, 5 mavi: P(turuncu) = 3/8'),
  'Her top aynı şansa sahip olduğundan olasılık sayma işine döner.',
  ('Torbada 4 kırmızı, 6 sarı bilye var. Kırmızı çekme olasılığı?', ['4/10'], '2/5'),
  ('1’den 20’ye numaralı kartlardan 5’in katı çekme olasılığı?', ['5, 10, 15, 20 → 4/20'], '1/5'),
  [('Zarda 3’ten küçük?', '1/3'), ('Kesin olayın olasılığı?', '1'), ('İmkânsız olayın olasılığı?', '0')],
  ('İki renk var, olasılık 1/2', 'Renk sayısı değil, top sayısı önemlidir.', '1/2', '3/8'))
k('Tümleyen Olay', 'A’nın gerçekleşmemesi A′ dir: P(A′) = 1 − P(A).',
  formul('P(yağmur) = 0,3 → P(yağmur yok) = 0,7'),
  'Bir olay ya olur ya olmaz; iki olasılığın toplamı 1’dir.',
  ('Kazanma olasılığı 3/11 olan oyunda kazanamama olasılığı?', ['1 − 3/11'], '8/11'),
  ('İki parada “en az bir yazı” olasılığı?', ['1 − P(TT) = 1 − 1/4'], '3/4'),
  [('P(A) = 0,85 ise P(A′)?', '0,15'), ('Zarda 6 gelmeme?', '5/6'), ('P(A) + P(A′)?', '1')],
  ('“En az bir” yerine “tam bir” saymak', 'En az bir, iki yazı durumunu da içerir.', '1/2', '3/4'))
k('İki Aşamalı Deneyler', 'Tablo ya da ağaç şemasıyla bütün sonuçlar yazılır.',
  zar_t(), 'İki zar atıldığında 36 eş olasılıklı sonuç vardır; toplamlar ise eş olasılıklı değildir.',
  ('İki zarın toplamının 7 olma olasılığı?', ['6 sonuç / 36'], '1/6'),
  ('İki zarın toplamının 11 olma olasılığı?', ['(5,6), (6,5)'], '1/18'),
  [('Toplam 2 olasılığı?', '1/36'), ('Çift (aynı sayı) gelme?', '1/6'), ('En olası toplam?', '7')],
  ('Toplamlar 2…12, her biri 1/11', 'Toplamların oluşma yolları farklıdır.', '1/11', 'yola göre sayılır'))
k('Üç Aşamalı Deneyler', 'Ağaç şemasında her aşama yeni dallar açar.',
  agac([['Y', 'T'], ['Y', 'T'], ['Y', 'T']], 250, 150),
  'Üç paradaki 2 · 2 · 2 = 8 dalın her biri eş olasılıklıdır.',
  ('Üç para atılınca tam iki yazı olasılığı?', ['YYT, YTY, TYY'], '3/8'),
  ('Üç para atılınca hiç yazı gelmeme olasılığı?', ['yalnız TTT'], '1/8'),
  [('En az bir tura?', '7/8'), ('Üçü aynı?', '1/4'), ('İlk atış yazı?', '1/2')],
  ('3 atışta yazı sayısı 0,1,2,3: her biri 1/4', 'Tam 1 ve tam 2 üçer yolla olur.', '1/4', 'dallar sayılır'))

T = K.T
def Q_(m, v, coz, aday, sek=''):
    a = [F(x) for x in aday]; ek = sorted({F(i, n) for n in (2, 3, 4, 5, 6, 8, 9, 12, 36) for i in range(1, n)} - {F(v)} - set(a), key=lambda x: (x.denominator, abs(x - F(v))))
    alt = [x for x in a if x < F(v)]; ust = [x for x in a if x > F(v)]
    a = a + [x for x in ek if x < F(v)][:max(0, 4 - len(alt))] + [x for x in ek if x > F(v)][:max(0, 4 - len(ust))]
    S(T, m, F(v), coz, a, sek, yaz=kes)
Q_('Bir zar atıldığında asal sayı gelme olasılığı kaçtır?', F(1, 2), '{2, 3, 5}.', (F(1, 3), F(1, 6), F(2, 3), F(5, 6)))
Q_('Torbada 5 kırmızı, 7 beyaz, 3 yeşil top vardır. Rastgele çekilen topun yeşil olma olasılığı kaçtır?', F(1, 5), '3/15.', (F(1, 3), F(1, 4), F(3, 8), F(7, 15)))
Q_('Aynı torbada (5 kırmızı, 7 beyaz, 3 yeşil) çekilen topun beyaz <b>olmama</b> olasılığı kaçtır?', F(8, 15), '1 − 7/15.', (F(7, 15), F(1, 3), F(3, 5), F(4, 5)))
S(T, 'Bir raptiye 500 kez atılıyor ve 310 kez sivri ucu yukarı geliyor. Deneysel olasılık yüzde kaçtır?', 62, '310/500.', (31, 38, 60, 69), yaz=lambda v: '%' + ond(v))
S(T, 'Deneysel olasılığı 0,15 olan bir olay 600 denemede yaklaşık kaç kez gerçekleşir?', 90, '0,15 · 600.', (15, 40, 150, 510))
Q_('1’den 30’a kadar numaralı kartlardan biri çekiliyor. Numaranın 4’ün katı olma olasılığı kaçtır?', F(7, 30), '4, 8, …, 28.', (F(1, 4), F(2, 15), F(4, 15), F(1, 5)))
Q_('İki zar atılıyor. Toplamın 8 olma olasılığı kaçtır?', F(5, 36), '(2,6), (3,5), (4,4), (5,3), (6,2).', (F(1, 9), F(1, 6), F(1, 8), F(7, 36)))
Q_('İki zar atılıyor. İkisinin de tek gelme olasılığı kaçtır?', F(1, 4), '3 · 3/36.', (F(1, 2), F(1, 6), F(1, 3), F(3, 4)))
Q_('İki zar atılıyor. Çarpımın 12 olma olasılığı kaçtır?', F(1, 9), '(2,6), (3,4), (4,3), (6,2).', (F(1, 12), F(1, 18), F(1, 6), F(5, 36)))
Q_('Üç para atılıyor. En az iki tura gelme olasılığı kaçtır?', F(1, 2), '4/8.', (F(3, 8), F(1, 4), F(5, 8), F(7, 8)))
Q_('1, 2, 3 rakamları yazılı kartlardan geri koyarak arka arkaya iki kart çekiliyor. Sayıların toplamının 4 olma olasılığı kaçtır?', F(1, 3), '(1,3), (2,2), (3,1) / 9.', (F(2, 9), F(1, 9), F(4, 9), F(1, 2)))
Q_('2 mavi ve 2 sarı toptan geri koymadan iki top çekiliyor. İki topun aynı renk olma olasılığı kaçtır?', F(1, 3), '4/12.', (F(1, 2), F(1, 4), F(1, 6), F(2, 3)))
Q_('Üç çocuklu bir ailede çocukların hepsinin aynı cinsiyette olma olasılığı kaçtır (kız ve erkek eş olasılıklı)?', F(1, 4), 'KKK, EEE.', (F(1, 8), F(3, 8), F(1, 2), F(1, 3)))
Q_('Şekildeki torbadan rastgele çekilen bir topun turuncu olma olasılığı kaçtır?', F(2, 5), '4/10.', (F(2, 3), F(3, 5), F(1, 4), F(1, 2)), torba(4, 6))
T.m('Bir para 20 kez atılmış ve 14 kez yazı gelmiştir. Aşağıdakilerden hangisi doğrudur?', 'Deneysel olasılık 0,7’dir.', ['Teorik olasılık 0,7’dir.', 'Sonraki atış kesin turadır.', 'Para kesinlikle hilelidir.', 'Sonraki 6 atış tura olur.'], '14/20; teorik değer değişmez.')
S(T, 'Bir çarkta kırmızı gelme olasılığı 1/6’dır. 240 çevirmede kırmızının yaklaşık kaç kez gelmesi beklenir?', 40, '240/6.', (6, 30, 60, 200))
T.o(('Bir A olayı için', '0 ≤ P(A) ≤ 1', 'P(A) + P(A′) = 1', 'P(A) = 1,2 olabilir.'), {1, 2}, 'Olasılık 1’i geçemez.')
S(T, 'Torbada 6 kırmızı ve bir miktar mavi top vardır. Kırmızı çekme olasılığı 1/4 ise mavi top sayısı kaçtır?', 18, '6/n = 1/4, n = 24.', (12, 20, 24, 4))
Q_('A, B, C harfli üç kart rastgele yan yana diziliyor. A’nın başta olma olasılığı kaçtır?', F(1, 3), '6 dizilişin 2’si.', (F(1, 6), F(1, 2), F(2, 3), F(1, 4)))
Q_('Bir zar ile bir para birlikte atılıyor. Zarın 4’ten büyük ve paranın yazı gelme olasılığı kaçtır?', F(1, 6), '2/12.', (F(1, 4), F(1, 3), F(1, 12), F(5, 12)))
T.acik_uclu('İki zar atılıyor ve gelen sayıların farkı (büyükten küçüğü) alınıyor.', [('Farkın 0 olma olasılığını bul.', 3), ('Farkın 1 olma olasılığını bul.', 3), ('En olası fark hangisidir? Gerekçele.', 4)],
  'a) 6/36 = 1/6.<br>b) 10/36 = 5/18.<br>c) 1: 10 yolla en çok oluşan fark.')
T.acik_uclu('Bir öğrenci bir çarkı 200 kez çevirip 88 kez mavi, 62 kez sarı, 50 kez kırmızı elde ediyor.', [('Her rengin deneysel olasılığını yaz.', 3), ('1000 çevirmede kırmızı yaklaşık kaç kez beklenir?', 3), ('Çark dört eş dilimden 2 mavi, 1 sarı, 1 kırmızı ise sonuçlar teorik değerlerle uyumlu mu? Yorumla.', 4)],
  'a) 0,44; 0,31; 0,25.<br>b) 250.<br>c) Teorik 0,50; 0,25; 0,25. Kırmızı aynı, mavi ve sarı yakın değil ama daha çok denemeyle yaklaşması beklenir.')
K.bitir('Olasılık, belirsizliği sayıyla anlatır. Deney yaparak bulunan deneysel olasılık ile sayarak bulunan teorik olasılığı ayırıp iki ve üç aşamalı deneyleri tablo ve ağaç şemasıyla çözüyorum.', 'Kesir, oran, yüzde.', 'P(A) + P(A′) = 1', 'deneysel ve teorik olasilik')
