K = Konu(10, 'kosullu-olasilik', 'Koşullu Olasılık', ['Olasılık hatırlatması', 'Koşullu olasılık', 'Tablodan okuma', 'Çarpma kuralı', 'Bağımsız olaylar', 'Bağımlı olaylar', 'Ağaç şeması'], 311, 1017,
         testalt=['Temel olasılık', 'Koşullu olasılık', 'Tablo', 'Çarpma kuralı', 'Bağımsızlık', 'Ağaç'])
k = K.kutu
def tb(): return tab(['', 'gözlüklü', 'gözlüksüz', 'toplam'], ['kız', '8', '12', '20'], ['erkek', '6', '14', '20'], ['toplam', '14', '26', '40'])
k('Olasılık Hatırlatması', 'Eş olası sonuçlarda P(A) = istenen sayısı / tüm sonuç sayısı; 0 ≤ P ≤ 1.',
  formul('P(A′) = 1 − P(A)'), 'Olay ya gerçekleşir ya gerçekleşmez; olasılıklar toplamı 1’dir.',
  ('Bir zarda 3’ten büyük gelme olasılığı?', ['{4, 5, 6}'], '1/2'),
  ('P(A) = 0,35 ise P(A′)?', ['1 − 0,35'], '0,65'),
  [('Tek gelme olasılığı (zar)?', '1/2'), ('İmkânsız olay?', '0'), ('Kesin olay?', '1')],
  ('Olasılığın 1’den büyük çıkması', 'Sayma hatası vardır.', '7/6', '≤ 1'))
k('Koşullu Olasılık', 'B’nin gerçekleştiği bilindiğinde A’nın olasılığı: P(A|B) = P(A ∩ B) / P(B).',
  formul('zarda çift geldiği biliniyor', 'P(4 | çift) = 1/3'), 'Bilgi, örnek uzayı yalnız B’nin sonuçlarına indirger.',
  ('Zar 3’ten büyük geldi. Çift olma olasılığı?', ['{4, 5, 6} içinde 4, 6'], '2/3'),
  ('P(A∩B) = 0,2, P(B) = 0,5 ise P(A|B)?', ['0,2/0,5'], '0,4'),
  [('P(B|B)?', '1'), ('Çift geldi; 5 olma olasılığı?', '0'), ('Uzay kaç elemanlı (çift)?', '3')],
  ('P(A|B) = P(B|A) sanmak', 'Paydalar farklıdır.', 'P(B|A)', 'P(A∩B)/P(B)'))
k('Tablodan Okuma', 'Koşul verilen satır veya sütun yeni örnek uzaydır.',
  tb(), 'Koşul dışında kalan kişiler hesaba katılmaz.',
  ('Kız olduğu bilinen birinin gözlüklü olma olasılığı?', ['8/20'], '2/5'),
  ('Gözlüklü olduğu bilinen birinin erkek olma olasılığı?', ['6/14'], '3/7'),
  [('Gözlüksüzlerde kız olasılığı?', '6/13'), ('Erkeklerde gözlüksüz?', '7/10'), ('Rastgele birinin gözlüklü olması?', '7/20')],
  ('Paydaya genel toplamı yazmak', 'Koşul grubunun toplamı yazılır.', '8/40', '8/20'))
k('Çarpma Kuralı', 'P(A ∩ B) = P(B) · P(A | B).',
  formul('5 kırmızı, 3 mavi: iade yok', 'P(KK) = (5/8) · (4/7) = 5/14'), 'İkinci adımın olasılığı, birinci adımda olanlara göre belirlenir.',
  ('Aynı torbadan art arda iki mavi çekme (iade yok)?', ['(3/8)(2/7)'], '3/28'),
  ('P(B) = 0,6, P(A|B) = 0,5 ise P(A∩B)?', ['0,6 · 0,5'], '0,3'),
  [('İlk kırmızı, ikinci mavi?', '15/56'), ('İade varsa iki kırmızı?', '25/64'), ('İade yoksa payda nasıl?', 'Bir azalır')],
  ('İadesiz çekişte aynı olasılığı kullanmak', 'Torbadaki sayı değişir.', '(5/8)²', '(5/8)(4/7)'))
k('Bağımsız Olaylar', 'Biri ötekinin olasılığını değiştirmiyorsa bağımsızdır: P(A∩B) = P(A) · P(B).',
  tab(['olay', 'bağımsız?'], ['iki ayrı zar', 'evet'], ['iadeli iki çekiş', 'evet'], ['iadesiz iki çekiş', 'hayır']),
  'P(A|B) = P(A) ise B bilgisi A için yenilik getirmez.',
  ('Para ve zar: yazı ve 6 gelme olasılığı?', ['(1/2)(1/6)'], '1/12'),
  ('P(A) = 0,4, P(B) = 0,5, bağımsızsa P(A∪B)?', ['0,4 + 0,5 − 0,2'], '0,7'),
  [('İki paranın ikisi tura?', '1/4'), ('Üç kez tura?', '1/8'), ('Bağımsız olayda P(A|B)?', 'P(A)')],
  ('Ayrık olayları bağımsız sanmak', 'Ayrık olaylar birlikte olamaz; bağımsız değildir.', 'ayrık = bağımsız', 'farklı kavramlar'))
k('Bağımlı Olaylar', 'Birinin gerçekleşmesi ötekinin olasılığını değiştiriyorsa bağımlıdır.',
  formul('P(2. kırmızı | 1. kırmızı) = 4/7', 'P(2. kırmızı | 1. mavi) = 5/7'), 'İlk seçim torbanın bileşimini değiştirir.',
  ('10 biletin 2’si ikramiyeli. İlk ikramiyesizse ikincinin ikramiyeli olma olasılığı?', ['2/9'], '2/9'),
  ('Aynı soruda ikisi de ikramiyeli?', ['(2/10)(1/9)'], '1/45'),
  [('İlk ikramiyeliyse ikinci?', '1/9'), ('İadeli ise bağımlı mı?', 'Hayır'), ('İki öğrenci seçimi iadesiz mi?', 'Evet')],
  ('Bağımlılığı unutmak', 'Koşullu olasılıkla çarpılır.', '(2/10)²', '(2/10)(1/9)'))
def ag():
    s = Sek(300, 160); s.daire(14, 80, 3.5, LACIVERT, LACIVERT, 1)
    for i, (y, a, p) in enumerate(((40, 'K', '5/8'), (120, 'M', '3/8'))):
        s.ln((18, 80), (100, y), MAVI, 1.4); s.yz(50, y + (8 if i == 0 else -2) + (4 if i == 0 else 8), p, TURUNCU, 12); s.yz(112, y + 4, a)
    for y0, br in ((40, (('K', '4/7', 18), ('M', '3/7', 62))), (120, (('K', '5/7', 98), ('M', '2/7', 142)))):
        for a, p, y in br:
            s.ln((124, y0), (222, y), MAVI, 1.4); s.yz(176, (y0 + y) / 2 - 4, p, TURUNCU, 12); s.yz(234, y + 4, a)
    return s.svg()
k('Ağaç Şeması', 'Dal boyunca olasılıklar çarpılır, farklı dallar toplanır.',
  ag(), 'Her dal ayrı bir durum dizisidir.',
  ('İki topun aynı renk olma olasılığı?', ['20/56 + 6/56'], '13/28'),
  ('İkinci topun kırmızı olma olasılığı?', ['(5/8)(4/7) + (3/8)(5/7)'], '5/8'),
  [('Farklı renk olasılığı?', '15/28'), ('MM dalı?', '3/28'), ('Bir düğümden çıkan dalların toplamı?', '1')],
  ('Dal boyunca toplamak', 'Aynı yolda çarpılır.', '5/8 + 4/7', '5/8 · 4/7'))

T = K.T
def fr(dogru, yan): return kes(dogru), [kes(y) for y in yan]
def Q_(metin, dogru, yan, coz, sekil=''):
    d, y = fr(dogru, yan); assert len(set([dogru] + yan)) == len(yan) + 1, metin; T.m(metin, d, y, coz, sekil=sekil)
Q_('Bir zar atılıyor. Üst yüze 2’den büyük sayı gelme olasılığı kaçtır?', F(2, 3), [F(1, 3), F(1, 2), F(5, 6), F(1, 6)], '4/6.')
Q_('Bir zar atılıyor ve tek sayı geldiği biliniyor. 3 gelme olasılığı kaçtır?', F(1, 3), [F(1, 6), F(1, 2), F(2, 3), F(1, 5)], '{1, 3, 5}.')
Q_('Bir zar atılıyor ve 4’ten küçük geldiği biliniyor. Çift olma olasılığı kaçtır?', F(1, 3), [F(1, 2), F(1, 6), F(2, 3), F(1, 4)], '{1, 2, 3}.')
Q_('İki zar atılıyor. Toplamın 8 olduğu biliniyorsa zarlardan birinin 6 olma olasılığı kaçtır?', F(2, 5), [F(1, 5), F(1, 3), F(1, 6), F(3, 5)], '5 sonuçtan 2’si.')
tt = tab(['', 'futbol', 'basketbol', 'toplam'], ['9. sınıf', '18', '12', '30'], ['10. sınıf', '10', '20', '30'], ['toplam', '28', '32', '60'])
Q_('Tabloya göre 10. sınıf olduğu bilinen bir öğrencinin basketbolu seçme olasılığı kaçtır?', F(2, 3), [F(1, 3), F(5, 8), F(1, 2), F(3, 5)], '20/30.', tt)
Q_('Aynı tabloda futbolu seçtiği bilinen öğrencinin 9. sınıf olma olasılığı kaçtır?', F(9, 14), [F(3, 5), F(3, 10), F(5, 14), F(1, 2)], '18/28.', tt)
Q_('Aynı tabloda rastgele seçilen öğrencinin 10. sınıf ve futbol seçen olma olasılığı kaçtır?', F(1, 6), [F(1, 3), F(5, 14), F(1, 2), F(7, 15)], '10/60.', tt)
Q_('4 beyaz, 6 siyah topun bulunduğu torbadan iadesiz iki top çekiliyor. İkisinin de beyaz olma olasılığı kaçtır?', F(2, 15), [F(4, 25), F(1, 5), F(4, 15), F(1, 15)], '(4/10)(3/9).')
Q_('Aynı torbadan iadeli iki çekişte ikisinin de siyah olma olasılığı kaçtır?', F(9, 25), [F(1, 3), F(3, 5), F(6, 25), F(16, 25)], '(6/10)².')
Q_('52 kartlık desteden iadesiz iki kart çekiliyor. İkisinin de as olma olasılığı kaçtır?', F(1, 221), [F(1, 169), F(1, 13), F(1, 52), F(2, 51)], '(4/52)(3/51).')
Q_('A ve B bağımsız, P(A) = 1/3 ve P(B) = 1/4’tür. P(A ∩ B) kaçtır?', F(1, 12), [F(7, 12), F(1, 2), F(1, 7), F(1, 4)], 'Çarpım.')
Q_('A ve B bağımsız, P(A) = 1/2 ve P(B) = 1/5’tir. P(A ∪ B) kaçtır?', F(3, 5), [F(7, 10), F(1, 10), F(1, 2), F(4, 5)], '1/2 + 1/5 − 1/10.')
Q_('P(B) = 0,8 ve P(A ∩ B) = 0,6 ise P(A | B) kaçtır?', F(3, 4), [F(12, 25), F(1, 5), F(4, 5), F(2, 3)], '0,6/0,8.')
Q_('Bir atıcının hedefi vurma olasılığı 2/3’tür. İki bağımsız atışta en az bir kez vurma olasılığı kaçtır?', F(8, 9), [F(4, 9), F(2, 3), F(5, 9), F(1, 9)], '1 − (1/3)².')
Q_('3 kırmızı, 2 mavi toptan iadesiz iki top çekiliyor. Farklı renk olma olasılığı kaçtır?', F(3, 5), [F(3, 10), F(12, 25), F(2, 5), F(1, 2)], '3/10 + 3/10.')
Q_('Aynı torbada ikinci topun mavi olma olasılığı (iadesiz) kaçtır?', F(2, 5), [F(1, 4), F(1, 2), F(3, 10), F(1, 5)], '(3/5)(1/2) + (2/5)(1/4).')
Q_('Bir sınıfta öğrencilerin %60’ı kız, kızların %30’u satranç biliyor. Rastgele bir öğrencinin satranç bilen bir kız olma olasılığı kaçtır?', F(9, 50), [F(3, 10), F(9, 10), F(1, 2), F(3, 25)], '0,6 · 0,3.')
T.o(('A ve B olayları için', 'P(A | B) = P(A) ise bağımsızdırlar.', 'Ayrık iki olayın P(A ∩ B) değeri 0’dır.', 'Her zaman P(A | B) = P(B | A) olur.'), {1, 2}, 'Paydalar farklı.')
Q_('İki madeni paradan en az birinin tura geldiği biliniyor. İkisinin de tura olma olasılığı kaçtır?', F(1, 3), [F(1, 4), F(1, 2), F(2, 3), F(3, 4)], '{TT, TY, YT}.')
Q_('1’den 20’ye numaralı kartlardan biri çekiliyor. Sayının 3’ün katı olduğu biliniyorsa çift olma olasılığı kaçtır?', F(1, 2), [F(3, 20), F(1, 3), F(3, 10), F(2, 3)], '{3,6,9,12,15,18}: 3’ü çift.')
T.acik_uclu('Bir kutuda 6 sağlam, 2 bozuk ampul var. İadesiz iki ampul çekiliyor.', [('İkisinin de sağlam olma olasılığını bul.', 3), ('En az birinin bozuk olma olasılığını bul.', 3), ('İkinci ampulün bozuk olduğu olasılığını ağaçla hesapla.', 4)],
  'a) (6/8)(5/7) = 15/28.<br>b) 13/28.<br>c) (6/8)(2/7) + (2/8)(1/7) = 1/4.')
T.acik_uclu('40 öğrencinin 24’ü kızdır. Kızların 9’u, erkeklerin 8’i servis kullanmaktadır.', [('İki yönlü tabloyu oluştur.', 4), ('Servis kullandığı bilinen birinin kız olma olasılığını bul.', 3), ('Kız olmak ile servis kullanmak bağımsız mı? Gerekçelendir.', 3)],
  'a) kız 9/15, erkek 8/8; toplam 17/23.<br>b) 9/17.<br>c) Hayır: P(servis | kız) = 3/8, P(servis) = 17/40 farklı.')
K.bitir('Yeni bir bilgi, olasılığı değiştirir. Koşullu olasılığı, iki yönlü tablodan okumayı, çarpma kuralını, bağımsız ve bağımlı olayları ve ağaç şemasını anlatıyorum.', 'Temel olasılık, oran, iki yönlü tablo.', 'P(A|B) = P(A∩B) / P(B)', 'kosullu olasilik')
