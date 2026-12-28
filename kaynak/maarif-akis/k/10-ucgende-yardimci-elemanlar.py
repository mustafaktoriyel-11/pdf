K = Konu(10, 'ucgende-yardimci-elemanlar', 'Üçgenin Yardımcı Elemanları', ['Açıortay', 'İç teğet çember', 'Kenar orta dikme', 'Çevrel çember', 'Kenarortay', 'Ağırlık merkezi', 'Yükseklik'], 161, 1002,
         testalt=['Açıortay', 'Açıortay uzunlukları', 'Orta dikme', 'Kenarortay', 'Yükseklik', 'Merkezler'])
k = K.kutu
P3 = [(120, 26), (25, 140), (235, 140)]
def u3(tur, w=260):
    A, B, C = P3; s = Sek(w, 165); s.cok(P3); s.kose(P3, ('A', 'B', 'C'))
    d = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1])
    a, b, c = d(B, C), d(A, C), d(A, B)
    if tur == 'aciortay':
        I = ((a * A[0] + b * B[0] + c * C[0]) / (a + b + c), (a * A[1] + b * B[1] + c * C[1]) / (a + b + c))
        for V, U, W, lu, lw in ((A, B, C, c, b), (B, A, C, c, a), (C, A, B, b, a)): s.ln(V, orta_(U, W, lu / (lu + lw)), TURUNCU, 1.8)
        r = abs(I[1] - B[1]); s.daire(I[0], I[1], r, 'none', MAVI, 1.6); s.nk(I, 'I', 10, -4)
    elif tur == 'kenarortay':
        for V, U, W in ((A, B, C), (B, A, C), (C, A, B)): s.ln(V, orta_(U, W), TURUNCU, 1.8)
        G_ = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3); s.nk(G_, 'G', 10, -5)
        M = orta_(B, C); s.yz(M[0], M[1] + 15, 'D')
    elif tur == 'dikme':
        ax, ay = A; bx, by = B; cx, cy = C
        dd = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
        ox = ((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by)) / dd
        oy = ((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax)) / dd
        O = (ox, oy)
        for U, W in ((B, C), (A, C), (A, B)):
            M = orta_(U, W); s.ln(M, O, TURUNCU, 1.8); s.dikaci(M, W, O, 7, TURUNCU)
        for V in P3: s.ln(O, V, MAVI, 1.4, True)
        s.nk(O, 'O', 11, -5)
    elif tur == 'yukseklik':
        for V, U, W in ((A, B, C), (B, A, C), (C, A, B)):
            H = ayak(V, U, W); s.ln(V, H, TURUNCU, 1.8); s.dikaci(H, V, W, 7, TURUNCU)
    return s.svg()
def aci_o():
    s = Sek(270, 160); A, B, C = (100, 26), (25, 136), (245, 136)
    c, b = math.hypot(75, 110), math.hypot(145, 110); D = orta_(B, C, c / (c + b))
    s.cok([A, B, C]); s.ln(A, D, TURUNCU, 2.2); s.kose([A, B, C], ('A', 'B', 'C')); s.yz(D[0], D[1] + 16, 'D')
    s.aci(A, B, D, '', 22); s.aci(A, D, C, '', 27); s.kenar(A, B, 'c', C); s.kenar(A, C, 'b', B); return s.svg()
k('İç Açıortay Teoremi', 'AD iç açıortay ise |BD| / |DC| = |AB| / |AC|.',
  aci_o(), 'D’nin AB ve AC’ye uzaklıkları eşittir; iki üçgenin alan oranı hem c/b hem |BD|/|DC| olur.',
  ('|AB| = 6, |AC| = 9, |BD| = 4 ise |DC| kaçtır?', ['4/|DC| = 6/9'], '6'),
  ('|AB| = 8, |AC| = 12, |BC| = 10 ise |BD| kaçtır?', ['oran 2 : 3', '10 · 2/5'], '4'),
  [('|AB| = |AC| ise D neresi?', 'BC’nin orta noktası'), ('c = 5, b = 10, BD = 3: DC?', '6'), ('c : b = 3 : 4, BC = 14: DC?', '8')],
  ('|BD|/|BC| = c/b yazmak', 'Parça parçaya oranlanır.', 'BD/BC', 'BD/DC'))
k('Açıortayların Kesişimi', 'İç açıortaylar bir noktada kesişir: iç teğet çemberin merkezi I. I’nın kenarlara uzaklıkları eşittir (r).',
  u3('aciortay'), 'Açıortay üzerindeki her nokta açının iki koluna eşit uzaklıktadır.',
  ('Alanı 30, çevresi 30 olan üçgenin iç teğet çember yarıçapı?', ['A = r · u, u = 15'], '2'),
  ('m(A) = 70° ise m(BIC) kaç derecedir?', ['180 − (110/2)'], '125°'),
  [('r = 3, çevre 24: alan?', '36'), ('I üçgenin dışında olabilir mi?', 'Hayır'), ('m(A) = 90° ise m(BIC)?', '135°')],
  ('I köşelere eşit uzaklıkta mı?', 'I kenarlara eşit uzaklıktadır.', 'Köşelere', 'Kenarlara'))
k('Kenar Orta Dikmeler', 'Orta dikme üzerindeki her nokta parçanın uçlarına eşit uzaklıktadır. Üç orta dikme çevrel çemberin merkezi O’da kesişir.',
  u3('dikme'), '|OA| = |OB| = |OC| olduğundan bu üç köşeden aynı çember geçer.',
  ('d, AB’nin orta dikmesi; P ∈ d ve |PA| = 7 ise |PB|?', ['uçlara eşit uzaklık'], '7'),
  ('Dik kenarları 6 ve 8 olan üçgenin çevrel çember yarıçapı?', ['O hipotenüsün ortasında'], '5'),
  [('Dik üçgende O nerede?', 'Hipotenüsün ortasında'), ('Geniş açılı üçgende O nerede?', 'Dışarıda'), ('Hipotenüs 26 ise R?', '13')],
  ('Orta dikme köşeden geçmek zorunda mı?', 'Kenarın ortasından dik geçer; köşeden geçmeyebilir.', 'Zorunda', 'Değil'))
k('Kenarortay ve Ağırlık Merkezi', 'Kenarortaylar G’de kesişir: |AG| = 2 |GD|. Her kenarortay alanı ikiye böler.',
  u3('kenarortay'), 'G, her kenarortayı köşeden 2 : 1 oranında böler; üçgen bu noktada dengede durur.',
  ('|AD| = 12 kenarortaysa |AG| ve |GD|?', ['2 : 1'], '8 ve 4'),
  ('Alanı 36 olan üçgende ABD’nin alanı (D, BC’nin ortası)?', ['36/2'], '18'),
  [('|GD| = 5 ise |AD|?', '15'), ('G üçgeni eşit alanlı kaç parçaya böler (üç kenarortay)?', '6'), ('Hipotenüs 10 ise ona ait kenarortay?', '5')],
  ('|AG| = |GD| mi?', 'G köşeye daha uzaktır.', '1 : 1', '2 : 1'))
k('Yükseklikler', 'Köşeden karşı kenar doğrusuna inilen dikmedir. Üç yükseklik (ya da uzantıları) H’de kesişir.',
  u3('yukseklik'), 'Aynı alan üç farklı tabanla yazılabilir: a·hₐ = b·h_b = c·h_c.',
  ('a = 10, hₐ = 6, b = 12 ise h_b?', ['60 = 12 · h_b'], '5'),
  ('Kenarlar 3, 4, 5: hipotenüse ait yükseklik?', ['3 · 4 = 5h'], '12/5'),
  [('Uzun kenarın yüksekliği kısa mı?', 'Evet'), ('Dik üçgende H nerede?', 'Dik açı köşesinde'), ('Geniş açılı üçgende H?', 'Dışarıda')],
  ('Yükseklik hep üçgenin içinde mi?', 'Geniş açılı üçgende kenarın uzantısına iner.', 'İçinde', 'Dışında da olur'))
k('Dört Merkezi Ayırt Etme', 'I: açıortaylar (kenarlara eşit), O: orta dikmeler (köşelere eşit), G: kenarortaylar (2 : 1), H: yükseklikler.',
  tab(['merkez', 'doğrular', 'özelliği'], ['I', 'açıortay', 'iç teğet çember'], ['O', 'orta dikme', 'çevrel çember'], ['G', 'kenarortay', 'denge noktası'], ['H', 'yükseklik', 'dikmeler']),
  'Soru “neye eşit uzaklık” diye sorar; yanıt doğru merkezi seçtirir.',
  ('Üç köye eşit uzaklıkta depo nereye kurulur?', ['köşelere eşit'], 'O'),
  ('Üç yola eşit uzaklıkta park merkezi nedir?', ['kenarlara eşit'], 'I'),
  [('Eşkenar üçgende dört merkez?', 'Aynı noktadır'), ('Levhayı dengede tutan nokta?', 'G'), ('Çevrel çember merkezi?', 'O')],
  ('Eşit uzaklık denince hep I demek', 'Köşelere eşit uzaklık O’dur.', 'I', 'O ya da I, soruya göre'))

T = K.T
S(T, 'AD iç açıortaydır; |AB| = 10, |AC| = 15, |BD| = 6 ise |DC| kaçtır?', 9, '6/|DC| = 2/3.', (4, 8, 10, 12), aci_o())
S(T, '|AB| = 9, |AC| = 6 ve |BC| = 10 olan üçgende AD açıortay ise |BD| kaçtır?', 6, '3 : 2 oranı.', (4, 5, 7, 8))
S(T, 'AD açıortay, |BD| = 3, |DC| = 5 ve |AB| = 12 ise |AC| kaçtır?', 20, '12/|AC| = 3/5.', (15, 16, 18, 24))
S(T, 'AD açıortayında ABD’nin alanı 14, |AB| = 7, |AC| = 11 ise ADC’nin alanı kaçtır?', 22, 'Alan oranı 7/11.', (18, 20, 25, 33))
S(T, 'Çevresi 36 ve iç teğet çember yarıçapı 3 olan üçgenin alanı kaçtır?', 54, '3 · 18.', (36, 72, 108, 39))
S(T, 'I iç teğet çember merkezidir ve m(A) = 50° ise m(BIC) kaç derecedir?', 115, '90 + 25.', (100, 130, 65, 155), yaz=lambda v: ond(v) + '°')
S(T, 'AB’nin orta dikmesi üzerindeki P için |PA| = 2x + 3 ve |PB| = 15 ise x kaçtır?', 6, '2x + 3 = 15.', (4, 5, 9, 7))
S(T, 'Dik kenarları 10 ve 24 olan üçgenin çevrel çemberinin yarıçapı kaçtır?', 13, 'Hipotenüs 26.', (12, 17, 26, 5))
S(T, 'O çevrel çember merkezi ve |OA| = 7 ise |OA| + |OB| + |OC| toplamı kaçtır?', 21, 'Üçü de 7.', (14, 7, 28, 49))
S(T, 'AD kenarortayı 18 cm ve G ağırlık merkezi ise |AG| kaç cm’dir?', 12, '2/3 · 18.', (6, 9, 10, 15))
S(T, 'G ağırlık merkezi, |GD| = x + 1 ve |AG| = 3x − 4 ise x kaçtır?', 6, '3x − 4 = 2x + 2.', (2, 3, 5, 7))
S(T, 'Alanı 48 olan ABC üçgeninde G ağırlık merkezi ise GBC üçgeninin alanı kaçtır?', 16, '48/3.', (8, 12, 24, 32))
S(T, 'Dik üçgende hipotenüse ait kenarortay 8,5 ise hipotenüs kaçtır?', 17, 'İki katı.', (12, F(17, 2), 15, 25), yaz=ond)
S(T, 'a = 14, hₐ = 9 ve b = 21 ise h_b kaçtır?', 6, '14 · 9 = 21 · h_b.', (4, 8, F(27, 2), 12), yaz=ond)
S(T, 'Yükseklikleri 4, 6 ve h olan üçgende karşılık gelen ilk iki kenar 15 ve x ise x kaçtır?', 10, '4 · 15 = 6x.', (8, 12, 18, F(45, 2)), yaz=ond)
T.m('Bir belediye, üç mahalleye eşit uzaklıkta bir sağlık ocağı kurmak istiyor. Mahalleleri köşe kabul eden üçgende hangi nokta seçilmelidir?', 'Kenar orta dikmelerin kesişimi', ['Açıortayların kesişimi', 'Kenarortayların kesişimi', 'Yüksekliklerin kesişimi', 'En uzun kenarın herhangi bir noktası'], 'Köşelere eşit uzaklık.')
T.m('Üç düz yolun oluşturduğu üçgen alanda, yollara eşit uzaklıkta bir çeşme yapılacaktır. Hangi nokta seçilmelidir?', 'Açıortayların kesişimi', ['Orta dikmelerin kesişimi', 'Kenarortayların kesişimi', 'Yüksekliklerin kesişimi', 'En kısa kenarın ortası'], 'Kenarlara eşit uzaklık.')
T.m('Aşağıdaki üçgenlerden hangisinde yüksekliklerin kesişim noktası üçgenin <b>dışındadır</b>?', 'Açıları 110°, 40°, 30° olan', ['Açıları 60°, 60°, 60° olan', 'Açıları 90°, 45°, 45° olan', 'Açıları 80°, 60°, 40° olan', 'Açıları 70°, 70°, 40° olan'], 'Geniş açılı.')
T.o(('Eşkenar üçgende', 'Açıortay aynı zamanda kenarortaydır.', 'I, O, G ve H çakışır.', '|AG| = |GD| olur.'), {1, 2}, '|AG| = 2|GD|.')
S(T, 'Kenar uzunluğu 6√3 olan eşkenar üçgenin çevrel çember yarıçapı kaçtır?', 6, 'h = 9, R = 2/3 · 9.', (3, 9, 4, 12))
T.acik_uclu('ABC üçgeninde |AB| = 12, |AC| = 8, |BC| = 15 ve AD iç açıortaydır.', [('|BD| ve |DC| uzunluklarını bul.', 4), ('ABD ve ADC üçgenlerinin alanları oranını yaz.', 3), ('|AB| = |AC| olsaydı AD hangi yardımcı elemanlar olurdu?', 3)],
  'a) 9 ve 6.<br>b) 3/2.<br>c) Açıortay, kenarortay, yükseklik ve orta dikme.')
T.acik_uclu('Dik kenarları 9 ve 12 olan dik üçgen veriliyor.', [('Hipotenüsü ve ona ait yüksekliği bul.', 3), ('Hipotenüse ait kenarortay ve çevrel yarıçapı bul.', 3), ('İç teğet çember yarıçapını alandan bul.', 4)],
  'a) 15; h = 108/15 = 36/5.<br>b) 15/2 ve 15/2.<br>c) Alan 54, u = 18, r = 3.')
K.bitir('Açıortay, kenar orta dikme, kenarortay ve yükseklik üçgenin yardımcı elemanlarıdır. Her birinin özelliğini, kesiştikleri merkezi ve hangi problemde hangisinin kullanılacağını şekillerle anlatıyorum.', 'Üçgende açı, benzerlik, alan ve Pisagor.', '|AG| = 2|GD|', 'ucgenin yardimci elemanlari')
