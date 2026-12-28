K = Konu(9, 'eslik-benzerlik', 'Eşlik ve Benzerlik', ['Eşlik koşulları', 'Benzerlik oranı', 'AA benzerliği', 'KAK benzerliği', 'KKK benzerliği', 'Çevre ve alan', 'Gölge ve ölçme'], 91, 909,
         testalt=['Eşlik', 'Benzerlik oranı', 'AA, KAK, KKK', 'Paralel doğrular', 'Çevre ve alan', 'Uygulama'])
k = K.kutu
def ikiu(e=1.0, o=1.5, k1=('', '', ''), k2=('', '', ''), a1=None, a2=None, w=300):
    """iki benzer üçgen: k = (BC, CA, AB) etiketleri"""
    s = Sek(w, 140)
    def ciz(x, f, ad, kn, ac):
        B, C, A = (x, 112), (x + 62 * f, 112), (x + 20 * f, 112 - 52 * f); P = [A, B, C]; s.cok(P); s.kose(P, ad, 11)
        for p, q, o_, m in ((B, C, A, kn[0]), (C, A, B, kn[1]), (A, B, C, kn[2])):
            if m: s.kenar(p, q, m, o_, r=13, boy=12)
        if ac:
            for v, p, q, m in ((A, B, C, ac[0]), (B, A, C, ac[1]), (C, A, B, ac[2])):
                if m: s.aci(v, p, q, m, 13, mr=25, boy=10.5)
    ciz(30, e, ('A', 'B', 'C'), k1, a1); ciz(30 + 62 * e + 62, o, ('D', 'E', 'F'), k2, a2); return s.svg()
def paralel(ad='', db='', ae='', ec='', de='', bc='', w=260):
    s = Sek(w, 175); A, B, C = (110, 24), (30, 148), (230, 148); D, E = orta_(A, B, .55), orta_(A, C, .55)
    s.cok([A, B, C]); s.ln(D, E, TURUNCU, 2.4); s.kose([A, B, C], ('A', 'B', 'C'))
    s.yz(D[0] - 12, D[1] + 4, 'D'); s.yz(E[0] + 12, E[1] + 4, 'E')
    if ad: s.kenar(A, D, ad, C, r=20)
    if db: s.kenar(D, B, db, C, r=20)
    if ae: s.kenar(A, E, ae, B, r=20)
    if ec: s.kenar(E, C, ec, B, r=20)
    if de: s.yz((D[0] + E[0]) / 2, D[1] - 6, de, TURUNCU, 12.5)
    if bc: s.yz(130, 166, bc, LACIVERT, 12.5)
    return s.svg()
k('Eşlik Koşulları', 'Üç bilgi yeter: KKK, KAK (açı iki kenarın arasında), AKA (kenar iki açının arasında).',
  ikiu(1.2, 1.2, ('7', '5', '4'), ('7', '5', '4')),
  'Bu bilgilerle yalnız tek bir üçgen çizilebilir; o yüzden iki üçgen üst üste çakışır.',
  ('İki üçgende iki kenar ve aralarındaki açı eşit. Hangi koşulla eştirler?', ['açı arada'], 'KAK'),
  ('Üç açısı eşit iki üçgen her zaman eş midir?', ['boyutları farklı olabilir'], 'Hayır'),
  [('Üç kenarı eşit üçgenler için koşul?', 'KKK'), ('ABC ≅ DEF ise |AB| = ?', '|DE|'), ('Eş üçgenlerin alanları?', 'Eşittir')],
  ('AAA eşlik için yeter mi?', 'Açılar boyutu belirlemez.', 'Yeter', 'Yalnız benzerlik verir'))
k('Benzerlik ve Benzerlik Oranı', 'Benzer üçgenlerde karşılıklı açılar eşit, karşılıklı kenarlar orantılıdır: a/d = b/e = c/f = k.',
  ikiu(1.0, 1.5, ('6', '', '4'), ('9', '', '6')) + liste_('k = 4/6 = 6/9 = 2/3'),
  'Benzerlik, şekli aynı oranda büyütmek ya da küçültmektir; açılar değişmez.',
  ('ABC ∼ DEF, |AB| = 4, |DE| = 10, |BC| = 6 ise |EF| kaçtır?', ['oran 10/4 = 2,5', '6 · 2,5'], '15'),
  ('Kenarları 3, 4, 5 olan üçgene benzer üçgenin en kısa kenarı 12 ise en uzunu?', ['k = 4'], '20'),
  [('Oran 1 olan benzer üçgenler?', 'Eştir'), ('2/x = 5/15 ise x?', '6'), ('Bütün eşkenar üçgenler benzer mi?', 'Evet')],
  ('Karşılıklı kenarları rastgele eşlemek', 'Eşit açıların karşısındaki kenarlar eşlenir.', 'AB ↔ EF', 'AB ↔ DE'))
k('AA Benzerliği', 'İki açısı karşılıklı eşit olan üçgenler benzerdir.',
  ikiu(1.0, 1.45, a1=('', '70°', '45°'), a2=('', '70°', '45°')),
  'İki açı eşitse üçüncüsü de 180’den çıkarılınca eşit olur.',
  ('Açıları 50°, 60° olan ile 60°, 70° olan üçgenler benzer mi?', ['ikisi de 50, 60, 70'], 'Benzerdir'),
  ('Paralel kesenle oluşan küçük üçgen büyüğe neden benzer?', ['yöndeş açılar eşit'], 'AA'),
  [('Açıları 90°, 30° olanlar benzer mi?', 'Evet'), ('Bir açısı eşit iki üçgen benzer mi?', 'Şart değil'), ('İkizkenar iki üçgenin tepe açıları eşitse?', 'Benzerdir')],
  ('Tek açı eşitliği yeter mi?', 'En az iki açı gerekir.', 'Yeter', 'Yetmez'))
k('KAK ve KKK Benzerliği', 'KAK: iki kenar orantılı, aradaki açılar eşit. KKK: üç kenar orantılı.',
  yanyana_(formul('6/9 = 8/12 ve açı eşit → benzer'), formul('3/6 = 4/8 = 5/10 → benzer')),
  'Oran sabit kalınca üçgenin biçimi tek türlü belirlenir.',
  ('Kenarları 4, 6, 8 ve 6, 9, 12 olan üçgenler benzer mi?', ['4/6 = 6/9 = 8/12'], 'Benzerdir'),
  ('Kenarları 2, 3, 4 ve 4, 6, 9 olan üçgenler benzer mi?', ['2/4 = 3/6 ≠ 4/9'], 'Benzer değil'),
  [('5, 7 ve 10, 14 kenarları arasında açılar eşitse koşul?', 'KAK'), ('3, 3, 3 ile 7, 7, 7 benzer mi?', 'Evet'), ('Oran farklı çıkarsa?', 'Benzer değil')],
  ('Kenar farkları eşitse benzer mi?', 'Oran eşit olmalı, fark değil.', 'Benzer', 'Oranlara bakılır'))
k('Paralel Doğru ve Benzerlik', 'DE ∥ BC ise ADE ∼ ABC: |AD|/|AB| = |AE|/|AC| = |DE|/|BC|.',
  paralel('4', '2', '6', '3'),
  'Paralellik yöndeş açıları eşitler; A açısı da ortaktır.',
  ('|AD| = 4, |DB| = 2, |BC| = 12 ise |DE| kaçtır?', ['4/6 = |DE|/12'], '8'),
  ('|AD| = 3, |AB| = 9, |AE| = 5 ise |AC| kaçtır?', ['3/9 = 5/|AC|'], '15'),
  [('k = 1/2 ise |DE|/|BC|?', '1/2'), ('D ve E orta noktaysa |BC| = 14 için |DE|?', '7'), ('|AD|/|DB| = |AE|/|EC| mi?', 'Evet')],
  ('|AD|/|DB| = |DE|/|BC|', 'DE/BC oranında kenarın tamamı AB kullanılır.', 'AD/DB', 'AD/AB'))
k('Benzerlikte Çevre ve Alan', 'Benzerlik oranı k ise çevreler oranı k, alanlar oranı k²’dir.',
  tab(['oran', 'k', '2', '3'], ['çevre', 'k', '2', '3'], ['alan', 'k²', '4', '9']),
  'Hem taban hem yükseklik k ile çarpılır; alan k · k kadar büyür.',
  ('Oranı 2/3 olan üçgenlerden küçüğün alanı 20 ise büyüğünki?', ['alan oranı 4/9'], '45'),
  ('Alanları 25 ve 64 olan benzer üçgenlerin çevre oranı?', ['√(25/64)'], '5/8'),
  [('k = 3 ise alan kaç katı?', '9'), ('Çevre 12 → 30: k?', '5/2'), ('Alan oranı 16 ise k?', '4')],
  ('Kenarlar 2 katına çıkınca alan 2 katı mı?', 'Alan oranı k²’dir.', '2 katı', '4 katı'))
k('Gölge ile Yükseklik Ölçme', 'Aynı anda ölçülen boy ve gölge orantılıdır: güneş ışınları paralel olduğundan üçgenler benzerdir.',
  tab(['', 'boy', 'gölge'], ['çubuk', '1 m', '1,5 m'], ['ağaç', 'h', '9 m']) + liste_('h/9 = 1/1,5 → h = 6 m'),
  'İki dik üçgende güneş açısı ortaktır (AA).',
  ('1,6 m boyundaki kişinin gölgesi 2 m iken 15 m gölgeli direğin boyu?', ['1,6/2 = h/15'], '12 m'),
  ('2 m’lik çubuk 3 m gölge veriyor. 21 m’lik kulenin gölgesi?', ['2/3 = 21/g'], '31,5 m'),
  [('1 m → 2 m gölge; 10 m gölge için boy?', '5 m'), ('Ölçümler farklı saatte yapılabilir mi?', 'Hayır'), ('Haritada 1:100: 3 cm kaç m?', '3 m')],
  ('Gölge farkından boy bulmak', 'Toplama değil, oran kurulur.', 'h = 1 + 7,5', 'h/9 = 1/1,5'))

T = K.T
S(T, 'ABC ∼ DEF, |AB| = 5, |DE| = 15 ve |AC| = 7 ise |DF| kaç birimdir?', 21, 'k = 3.', (17, 14, 24, 35))
S(T, 'ABC ≅ DEF, |AB| = 2x + 1, |DE| = 13 ise x kaçtır?', 6, '2x + 1 = 13.', (5, 7, 12, 13))
T.m('İki üçgende ikişer açı karşılıklı eşitse aşağıdakilerden hangisi kesinlikle söylenir?', 'Üçgenler benzerdir.', ['Üçgenler eştir.', 'Alanları eşittir.', 'Çevreleri eşittir.', 'Kenarları eşittir.'], 'AA benzerliği.')
T.m('Kenar uzunlukları 6, 8, 12 olan üçgene benzer olan üçgen aşağıdakilerden hangisidir?', '9, 12, 18', ['8, 10, 14', '3, 4, 5', '12, 16, 20', '7, 9, 13'], 'Oran 3/2.')
S(T, 'DE ∥ BC, |AD| = 6, |DB| = 3 ve |DE| = 10 ise |BC| kaçtır?', 15, '6/9 = 10/|BC|.', (13, 12, 18, 20), paralel('6', '3', de='10', bc='x'))
S(T, 'DE ∥ BC, |AD| = 8, |DB| = 4 ve |AE| = 10 ise |EC| kaçtır?', 5, '8/4 = 10/|EC|.', (6, 8, 15, 20), paralel('8', '4', '10', 'x'))
S(T, 'DE ∥ BC, |DE| = 4, |BC| = 14 ve |AD| = 6 ise |DB| kaçtır?', 15, '6/|AB| = 4/14, |AB| = 21.', (21, 12, 9, 10))
S(T, 'Benzerlik oranı 3/5 olan iki üçgenden küçüğünün çevresi 36 cm ise büyüğünün çevresi kaç cm’dir?', 60, '36 · 5/3.', (38, 48, 100, 54))
S(T, 'Benzerlik oranı 1/4 olan iki üçgenden küçüğünün alanı 7 cm² ise büyüğünün alanı kaç cm²’dir?', 112, '7 · 16.', (28, 56, 11, 49))
S(T, 'Alanları 18 ve 50 olan benzer iki üçgende küçüğün bir kenarı 9 ise büyükte karşılık gelen kenar kaçtır?', 15, 'k² = 9/25, k = 3/5.', (25, 41, 12, 21))
S(T, 'Bir üçgende iki kenarın orta noktaları birleştiriliyor. Oluşan küçük üçgenin alanı 9 ise büyük üçgenin alanı kaçtır?', 36, 'Alan oranı 1/4.', (18, 27, 45, 81))
S(T, 'Boyu 1,8 m olan bir kişinin gölgesi 2,4 m’dir. Aynı anda gölgesi 16 m olan binanın boyu kaç m’dir?', 12, '1,8/2,4 = h/16.', (9, 14, 18, 21))
S(T, 'ABC üçgeninde m(A) = 40°, m(B) = 75°; ABC ∼ DEF ise m(F) kaç derecedir?', 65, 'C ile F karşılıklıdır.', (40, 75, 105, 115))
S(T, '1 : 200 ölçekli bir planda kenarı 6 cm olan duvar gerçekte kaç metredir?', 12, '6 · 200 = 1200 cm.', (6, 8, 120, 3))
S(T, 'Bir fotoğraf 10 cm × 15 cm’dir. Benzer biçimde büyütülünce kısa kenarı 24 cm oluyor. Uzun kenarı kaç cm olur?', 36, 'k = 2,4.', (29, 30, 40, 16))
S(T, 'Bir pizzanın çapı 2 katına çıkarılırsa alanı kaç katına çıkar?', 4, 'k² = 4.', (2, 3, 6, 8))
T.o(('Benzer iki üçgende benzerlik oranı k ise', 'Karşılıklı yükseklikler oranı k olur.', 'Çevreler oranı k² olur.', 'Alanlar oranı k² olur.'), {1, 3}, 'Çevre uzunluktur, oranı k’dir.')
T.m('ABC ve DEF üçgenlerinde |AB|/|DE| = |AC|/|DF| veriliyor. KAK ile benzerlik için hangi bilgi gerekir?', 'm(A) = m(D)', ['m(B) = m(E)', 'm(C) = m(F)', '|BC| = |EF|', 'm(A) = m(E)'], 'Açı, orantılı kenarların arasında olmalı.')
S(T, 'DE ∥ BC, |AD| = x, |DB| = 6, |AE| = 4, |EC| = x − 2 ise x’in pozitif değeri kaçtır?', 6, 'x(x − 2) = 24.', (4, 5, 8, 12))
S(T, 'Yerden yüksekliği 3 m olan lamba direğinden 4 m uzakta duran 1 m boyundaki çocuğun gölgesi kaç m’dir?', 2, 'g/(g + 4) = 1/3.', (1, 3, 4, 6))
T.acik_uclu('ABC üçgeninde DE ∥ BC’dir; |AD| = 5, |DB| = 10, |BC| = 18 ve ADE’nin alanı 8’dir.', [('|DE| uzunluğunu bul.', 3), ('ABC’nin alanını bul.', 4), ('DECB yamuğunun alanını bul.', 3)],
  'a) 5/15 = |DE|/18, |DE| = 6.<br>b) k = 1/3, alan 8 · 9 = 72.<br>c) 72 − 8 = 64.')
T.acik_uclu('Bir öğrenci okul direğinin boyunu ölçmek istiyor. 1,5 m’lik çubuğun gölgesi 2 m, direğin gölgesi 12 m ölçülüyor.', [('Oluşan üçgenler neden benzerdir?', 3), ('Direğin boyunu bul.', 4), ('Gölgesi 6 m olan bir ağacın boyunu bul.', 3)],
  'a) Güneş ışınları paralel, iki üçgende dik açı var: AA.<br>b) h = 12 · 1,5/2 = 9 m.<br>c) 4,5 m.')
K.bitir('Eş şekiller tıpatıp aynıdır; benzer şekiller ise aynı biçimin büyüğü ya da küçüğüdür. Eşlik ve benzerlik koşullarını, paralel doğrularla benzerliği, alan oranını ve gölge ile ölçmeyi anlatıyorum.', 'Üçgende açılar, oran ve orantı.', 'alan oranı = k²', 'eslik ve benzerlik')
