K = Konu(11, 'cokgenler', 'Çokgenler', ['Dışbükey-içbükey', 'İç açılar', 'Dış açılar', 'Köşegenler', 'Düzgün çokgen', 'Simetri', 'Alan'], 361, 1104,
         testalt=['İç açılar', 'Dış açılar', 'Köşegen', 'Düzgün çokgen', 'Simetri', 'Alan'])
k = K.kutu
def dz(n, R=58, kos=False, mer=False, aks=False, w=150, h=130):
    s = Sek(w, h); c = (w / 2, h / 2 + (3 if n == 3 else 0))
    P = [(c[0] + R * math.cos(-math.pi / 2 + 2 * math.pi * i / n), c[1] + R * math.sin(-math.pi / 2 + 2 * math.pi * i / n)) for i in range(n)]
    s.cok(P)
    if kos:
        for i in range(n):
            for j in range(i + 2, n - (i == 0)): s.ln(P[i], P[j], TURUNCU, 1.1)
    if mer:
        for p in P: s.ln(c, p, '#8890b5', 1.1)
        s.nk(c)
    if aks:
        for i in range(n):
            a = -math.pi / 2 + math.pi * i / n
            s.ln((c[0] - 66 * math.cos(a), c[1] - 66 * math.sin(a)), (c[0] + 66 * math.cos(a), c[1] + 66 * math.sin(a)), TURUNCU, 1, True)
    return s.svg()
def icbukey():
    s = Sek(150, 130); s.cok([(20, 20), (130, 25), (75, 65), (125, 115), (25, 105)]); s.yz(96, 70, '> 180°', TURUNCU, 12); return s.svg()
k('Dışbükey ve İçbükey', 'Bütün iç açıları 180°’den küçükse dışbükey, en az biri büyükse içbükey çokgendir.',
  yanyana_(dz(5), icbukey()), 'Dışbükeyde herhangi iki noktayı birleştiren parça içeride kalır.',
  ('Açılarından biri 200° olan beşgen nasıldır?', ['200° > 180°'], 'İçbükey'),
  ('Düzgün altıgen dışbükey midir?', ['her açı 120°'], 'Evet'),
  [('Üçgen içbükey olabilir mi?', 'Hayır'), ('En az kenar sayısı?', '3'), ('İçbükeyde bir köşegen dışarı taşabilir mi?', 'Evet')],
  ('İçbükeyi kenar sayısından anlamak', 'Açılara bakılır.', 'kenar sayısı', 'iç açılar'))
k('İç Açılar Toplamı', 'n kenarlı dışbükey çokgende (n − 2) · 180°.',
  yanyana_(dz(6), tab(['n', '3', '4', '5', '6'], ['toplam', '180°', '360°', '540°', '720°'])),
  'Bir köşeden çizilen köşegenler n − 2 üçgen oluşturur.',
  ('Sekizgenin iç açıları toplamı?', ['6 · 180'], '1080°'),
  ('Toplamı 1440° olan çokgen kaç kenarlıdır?', ['n − 2 = 8'], '10'),
  [('Beşgen?', '540°'), ('12 kenarlı?', '1800°'), ('Bir köşeden kaç üçgen (n = 9)?', '7')],
  ('n · 180 almak', 'Üçgen sayısı n − 2’dir.', 'n · 180', '(n − 2) · 180'))
k('Dış Açılar', 'Dışbükey çokgende dış açıların toplamı her zaman 360°’dir.',
  formul('iç açı + dış açı = 180°'), 'Çokgenin çevresini dolaşan biri toplamda tam bir tur döner.',
  ('Düzgün dokuzgenin bir dış açısı?', ['360/9'], '40°'),
  ('Bir dış açısı 24° olan düzgün çokgen kaç kenarlı?', ['360/24'], '15'),
  [('Yirmigenin dış açıları toplamı?', '360°'), ('Dış açı 72° ise iç açı?', '108°'), ('İç açı 150° ise n?', '12')],
  ('Dış açı toplamını n ile büyütmek', 'Kenar sayısından bağımsızdır.', 'n · 180', '360'))
k('Köşegen Sayısı', 'n kenarlı dışbükey çokgende n(n − 3)/2 köşegen vardır.',
  dz(6, kos=True), 'Her köşeden n − 3 köşegen çıkar; her köşegen iki kez sayılır.',
  ('Yedigenin köşegen sayısı?', ['7 · 4/2'], '14'),
  ('Bir köşesinden 9 köşegen çıkan çokgen?', ['n − 3 = 9'], '12 kenarlı'),
  [('Beşgen?', '5'), ('Altıgen?', '9'), ('Dörtgen?', '2')],
  ('2’ye bölmeyi unutmak', 'AC ile CA aynı köşegendir.', 'n(n − 3)', 'n(n − 3)/2'))
k('Düzgün Çokgen', 'Bütün kenarları ve açıları eşit; iç açı = (n − 2) · 180°/n, merkez açı = 360°/n.',
  dz(8, mer=True), 'Merkez, köşelere eşit uzaklıktadır; n eş ikizkenar üçgen oluşur.',
  ('Düzgün sekizgenin bir iç açısı?', ['6 · 180/8'], '135°'),
  ('Düzgün beşgenin merkez açısı?', ['360/5'], '72°'),
  [('Düzgün altıgende kenar = yarıçap mı?', 'Evet'), ('Düzgün ongen iç açı?', '144°'), ('Eşkenar ama düzgün olmayan?', 'Eşkenar dörtgen')],
  ('Kenarları eşitse düzgün sanmak', 'Açılar da eşit olmalı.', 'yalnız kenar', 'kenar ve açı'))
k('Simetri', 'Düzgün n-genin n simetri ekseni vardır ve 360°/n döndürülünce kendisiyle çakışır.',
  dz(5, aks=True), 'Merkez etrafında eş parçalar tekrar eder.',
  ('Düzgün altıgenin simetri ekseni sayısı?', ['n'], '6'),
  ('Düzgün beşgenin en küçük dönme açısı?', ['360/5'], '72°'),
  [('Kare ekseni?', '4'), ('Eşkenar üçgen dönme açısı?', '120°'), ('n çiftse merkez simetrisi var mı?', 'Evet')],
  ('Tek kenarlıda merkez simetrisi aramak', 'n tekse 180° dönme çakıştırmaz.', 'beşgen ✓', 'altıgen ✓'))
k('Alan', 'Düzgün n-genin alanı = çevre · iç teğet yarıçapı / 2. Düzgün altıgen 6 eşkenar üçgendir.',
  dz(6, mer=True), 'Merkezden köşelere çizgiler n eş üçgen verir.',
  ('Kenarı 4 olan düzgün altıgenin alanı?', ['6 · 16√3/4'], '24√3'),
  ('Çevresi 30, iç yarıçapı 4 olan düzgün çokgenin alanı?', ['30 · 4/2'], '60'),
  [('Kenarı 2 altıgen?', '6√3'), ('Kenarı 6 kare?', '36'), ('Bir dilimin merkez açısı (n = 6)?', '60°')],
  ('Yarıçap ile iç yarıçapı karıştırmak', 'İç yarıçap kenara dik uzaklıktır.', 'köşeye', 'kenara'))

T = K.T
def A_(metin, d, yan, coz, sekil=''): T.m(metin, f'{d}°', [f'{y}°' for y in yan], coz, sekil=sekil)
A_('Dokuzgenin iç açıları toplamı kaç derecedir?', 1260, [1080, 1440, 1620, 900], '7 · 180.')
S(T, 'İç açıları toplamı 1980° olan çokgen kaç kenarlıdır?', 13, 'n − 2 = 11.', (9, 11, 12, 15))
A_('Beşgenin dört açısı 100°, 110°, 95° ve 120° ise beşinci açı kaç derecedir?', 115, [105, 110, 125, 135], '540 − 425.')
A_('Düzgün onikigenin bir iç açısı kaç derecedir?', 150, [120, 135, 144, 160], '180 − 30.')
S(T, 'Bir iç açısı 156° olan düzgün çokgen kaç kenarlıdır?', 15, 'Dış açı 24°.', (12, 14, 18, 24))
S(T, 'İç açısı dış açısının 3 katı olan düzgün çokgen kaç kenarlıdır?', 8, 'Dış açı 45°.', (4, 6, 9, 12))
A_('Altıgenin dış açılarından beşi 50°, 65°, 70°, 40°, 80° ise altıncısı kaç derecedir?', 55, [45, 65, 75, 125], '360 − 305.')
S(T, 'Ongenin köşegen sayısı kaçtır?', 35, '10 · 7/2.', (20, 30, 40, 70))
S(T, 'Köşegen sayısı 27 olan çokgen kaç kenarlıdır?', 9, '9 · 6/2.', (8, 10, 12, 27))
S(T, 'Bir köşesinden 7 köşegen çıkan çokgenin toplam köşegen sayısı kaçtır?', 35, 'n = 10.', (14, 28, 44, 70))
A_('Düzgün beşgen ABCDE’de ABC açısı kaç derecedir?', 108, [72, 100, 120, 144], '540/5.', dz(5))
A_('Düzgün beşgen ABCDE’de AB = BC olduğundan BAC açısı kaç derecedir?', 36, [30, 45, 54, 72], '(180 − 108)/2.')
S(T, 'Düzgün altıgenin bir kenarı 5 ise en uzun köşegeni kaçtır?', 10, '2a.', (5, 8, 15, 30), dz(6, mer=True))
T.m('Kenarı 6 olan düzgün altıgenin alanı kaçtır?', '54√3', ['36√3', '9√3', '54', '108√3'], '6 · 9√3.')
S(T, 'Düzgün çokgenin 18 simetri ekseni varsa bir dış açısı kaç derecedir?', 20, '360/18.', (10, 18, 36, 160))
A_('Kendisiyle en küçük 45° dönmeyle çakışan düzgün çokgenin bir iç açısı kaç derecedir?', 135, [45, 120, 140, 150], 'n = 8.')
T.m('Aşağıdakilerden hangisi içbükey bir çokgen için doğrudur?', 'En az bir iç açısı 180°’den büyüktür.', ['Tüm açıları 180°’den küçüktür.', 'Kenar sayısı tektir.', 'Köşegeni yoktur.', 'Dış açıları eşittir.'], 'Tanım.')
T.o(('Dışbükey çokgenler için', 'Dış açılar toplamı 360°’dir.', 'Kenar sayısı artınca iç açı toplamı artar.', 'Eşkenar olan her çokgen düzgündür.'), {1, 2}, 'Eşkenar dörtgen düzgün değildir.')
S(T, 'Çevresi 48 cm olan düzgün çokgenin bir dış açısı 45°’dir. Bir kenarı kaç cm’dir?', 6, 'n = 8.', (4, 8, 12, 16))
S(T, 'Kenar sayısı 2 artırılınca iç açılar toplamı kaç derece artar?', 360, '2 · 180.', (180, 270, 540, 720))
T.acik_uclu('Bir düzgün çokgenin bir iç açısı, bir dış açısından 100° fazladır.', [('Dış açıyı bul.', 3), ('Kenar sayısını ve köşegen sayısını bul.', 4), ('Kaç simetri ekseni vardır?', 3)],
  'a) 40°.<br>b) n = 9; 27 köşegen.<br>c) 9.')
T.acik_uclu('Kenarı 8 cm olan düzgün altıgen biçiminde bir masa yapılacaktır.', [('Karşılıklı iki köşe arasındaki uzaklığı bul.', 3), ('Alanını bul.', 4), ('Kenarlarına çekilecek şeridin uzunluğunu yaz.', 3)],
  'a) 16 cm.<br>b) 96√3 cm².<br>c) 48 cm.')
K.bitir('Dışbükey ve içbükey çokgenler, iç ve dış açı toplamları, köşegen sayısı, düzgün çokgen, simetri ve alan.', 'Üçgende açı, eşkenar üçgen, alan.', 'iç açılar = (n − 2)·180°', 'cokgenler')
