K = Konu(11, 'trigonometrik-fonksiyonlar', 'Trigonometrik Fonksiyonlar', ['Radyan', 'Birim çember', 'İşaretler', 'Sinüs grafiği', 'Kosinüs grafiği', 'Dönüşümler', 'Tanjant-kotanjant'], 371, 1105,
         testalt=['Radyan', 'Birim çember', 'Değer ve işaret', 'Periyot-genlik', 'Grafik', 'Tanjant-kotanjant'])
k = K.kutu
def bc(a=50, lab=True):
    s = Sek(190, 180); c = (92, 90); R = 66
    s.daire(c[0], c[1], R, 'none', '#8890b5', 1.4); s.ln((12, 90), (178, 90), '#222', 1.2); s.ln((92, 10), (92, 172), '#222', 1.2)
    t = math.radians(a); P = (c[0] + R * math.cos(t), c[1] - R * math.sin(t))
    s.ln(c, P, TURUNCU, 2); s.ln(P, (P[0], 90), MAVI, 1.6, True); s.aci(c, (178, 90), P, 'θ', 18); s.nk(P)
    if lab: s.yz(P[0] + 4, P[1] - 7, '(cos θ, sin θ)', LACIVERT, 12)
    s.yz(168, 104, '1', '#222', 12); s.yz(102, 20, '1', '#222', 12); return s.svg()
PI = math.pi
def tg(fs, y0=-2.4, y1=2.4, w=250, h=130, x1=2 * PI):
    s = Sek(w, h + 12); X = lambda x: 22 + x / x1 * (w - 34); Y = lambda y: 6 + (y1 - y) / (y1 - y0) * h
    s.ln((14, Y(0)), (w - 4, Y(0)), '#222', 1.2); s.ln((22, 2), (22, h + 8), '#222', 1.2)
    for v, ad in ((PI / 2, 'π/2'), (PI, 'π'), (3 * PI / 2, '3π/2'), (2 * PI, '2π')):
        if v <= x1 + .01: s.ln((X(v), Y(0) - 3), (X(v), Y(0) + 3), '#222', 1); s.yz(X(v), Y(0) + 15, ad, '#222', 10.5)
    for v in range(int(y0), int(y1) + 1):
        if v: s.ln((19, Y(v)), (25, Y(v)), '#222', 1); s.yz(11, Y(v) + 4, str(v).replace('-', '−'), '#222', 10.5)
    for f, renk in fs:
        o = None
        for i in range(241):
            x = x1 * i / 240
            try: y = f(x)
            except ZeroDivisionError: y = None
            p = (X(x), Y(y)) if y is not None and y0 <= y <= y1 else None
            if p and o: s.ln(o, p, renk, 2)
            o = p
    return s.svg()
k('Radyan Ölçüsü', 'π radyan = 180°. Dereceden radyana π/180 ile, radyandan dereceye 180/π ile çarpılır.',
  tab(['derece', '30°', '45°', '90°', '180°', '360°'], ['radyan', 'π/6', 'π/4', 'π/2', 'π', '2π']),
  '1 radyan, yarıçap uzunluğundaki yayı gören merkez açıdır.',
  ('120° kaç radyandır?', ['120 · π/180'], '2π/3'),
  ('5π/6 radyan kaç derecedir?', ['5 · 180/6'], '150°'),
  [('60°?', 'π/3'), ('3π/2?', '270°'), ('Yarıçap 4, açı 2 rad: yay?', '8')],
  ('π = 180 yazmak', 'π sayısı 3,14’tür; π radyan 180° eder.', 'π = 180', 'π rad = 180°'))
k('Birim Çember', 'Yarıçapı 1 olan çemberde θ açısının noktası (cos θ, sin θ)’dir.',
  bc(), 'Dik üçgende hipotenüs 1 olunca komşu kenar cos, karşı kenar sin olur; tanım her açıya genişler.',
  ('θ = 90° noktasının koordinatları?', ['çemberin tepesi'], '(0, 1)'),
  ('cos π kaçtır?', ['en sol nokta'], '−1'),
  [('sin 0?', '0'), ('sin²θ + cos²θ?', '1'), ('sin 270°?', '−1')],
  ('sin x’in 1’den büyük olabileceğini sanmak', 'Birim çemberde koordinatlar −1 ile 1 arasındadır.', 'sin x = 2', '−1 ≤ sin x ≤ 1'))
k('Bölgelerde İşaret', 'I: tümü +; II: sin +; III: tan, cot +; IV: cos +.',
  tab(['bölge', 'I', 'II', 'III', 'IV'], ['sin', '+', '+', '−', '−'], ['cos', '+', '−', '−', '+'], ['tan', '+', '−', '+', '−']),
  'İşaretler noktanın x ve y koordinatlarından gelir.',
  ('sin 150° kaçtır?', ['II. bölge; referans 30°'], '1/2'),
  ('cos 240° kaçtır?', ['III. bölge; referans 60°'], '−1/2'),
  [('tan 135°?', '−1'), ('cos 300°?', '1/2'), ('sin 210°?', '−1/2')],
  ('Referans açıyı bulup işareti unutmak', 'İşaret bölgeden gelir.', 'cos 120° = 1/2', 'cos 120° = −1/2'))
k('Sinüs Fonksiyonu', 'f(x) = sin x: periyot 2π, görüntü [−1, 1], orijine göre simetrik.',
  tg([(math.sin, MAVI)]), 'Açı bir tam tur artınca nokta aynı yere gelir.',
  ('sin x en büyük değerini [0, 2π]’de nerede alır?', ['tepe'], 'x = π/2'),
  ('sin(x + 2π) neye eşittir?', ['periyot'], 'sin x'),
  [('sin(−x)?', '−sin x'), ('[0, 2π]’de sıfırlar?', '0, π, 2π'), ('En küçük değer?', '−1')],
  ('sin(2x) = 2 sin x sanmak', 'Açının katsayısı dışarı çıkmaz.', '2 sin x', 'sin(2x) ayrı fonksiyon'))
k('Kosinüs Fonksiyonu', 'f(x) = cos x: periyot 2π, görüntü [−1, 1], y eksenine göre simetrik.',
  tg([(math.cos, TURUNCU)]), 'cos x, sin x grafiğinin π/2 kadar sola ötelenmiş hâlidir.',
  ('cos x, [0, π] aralığında artan mı?', ['1’den −1’e iner'], 'Azalan'),
  ('cos x = 0 olan x’ler ([0, 2π])?', ['eksen kesişimleri'], 'π/2 ve 3π/2'),
  [('cos(−x)?', 'cos x'), ('cos 0?', '1'), ('cos 2π?', '1')],
  ('cos 0 = 0 almak', 'θ = 0 noktası (1, 0)’dır.', '0', '1'))
k('Genlik, Periyot, Öteleme', 'y = a · sin(bx) + c: genlik |a|, periyot 2π/|b|, orta çizgi y = c.',
  tg([(math.sin, '#8890b5'), (lambda x: 2 * math.sin(2 * x), MAVI)]), 'b açıyı hızlandırır, a yüksekliği büyütür, c grafiği kaydırır.',
  ('y = 3 sin x + 1 görüntü kümesi?', ['1 ∓ 3'], '[−2, 4]'),
  ('y = cos 4x periyodu?', ['2π/4'], 'π/2'),
  [('y = 5 sin x genliği?', '5'), ('y = sin(x/2) periyodu?', '4π'), ('y = cos x − 2 en büyük?', '−1')],
  ('Periyodu 2πb sanmak', 'b büyüdükçe periyot küçülür.', '2π·b', '2π/b'))
k('Tanjant ve Kotanjant', 'tan x = sin x / cos x, cot x = cos x / sin x; periyotları π, görüntüleri ℝ.',
  tg([(lambda x: math.tan(x), MAVI)], -3.4, 3.4), 'Payda sıfır olduğunda fonksiyon tanımsızdır; grafikte düşey asimptot oluşur.',
  ('tan x hangi x’lerde tanımsız ([0, 2π])?', ['cos x = 0'], 'π/2, 3π/2'),
  ('cot x hangi x’lerde tanımsız?', ['sin x = 0'], 'kπ'),
  [('tan π/4?', '1'), ('tan(x + π)?', 'tan x'), ('tan x · cot x?', '1')],
  ('tan’ın periyodunu 2π almak', 'Yarım turda oran aynı olur.', '2π', 'π'))

T = K.T
def A_(metin, d, yan, coz, sekil=''): T.m(metin, d, yan, coz, sekil=sekil)
h = lambda a, b: kesir(a, b)
A_('150° kaç radyandır?', h('5π', 6), [h('2π', 3), h('3π', 4), h('7π', 6), h('π', 6)], '150/180.')
A_(f'{h("7π", 4)} radyan kaç derecedir?', '315°', ['210°', '225°', '300°', '330°'], '7 · 45.')
A_('cos 120° + sin 30° kaçtır?', '0', ['1', '−1', h(1, 2), h('√3', 2)], '−1/2 + 1/2.')
A_('sin 225° kaçtır?', '−' + h('√2', 2), [h('√2', 2), '−' + h(1, 2), '−1', '−' + h('√3', 2)], 'III. bölge.')
A_('tan 120° kaçtır?', '−√3', ['√3', '−' + h('√3', 3), '−1', h('√3', 3)], 'II. bölge.')
A_('θ açısı III. bölgede ise aşağıdakilerden hangisi pozitiftir?', 'tan θ', ['sin θ', 'cos θ', 'sin θ + cos θ', 'sin θ · tan θ'], 'x ve y negatif.')
A_('θ dar açı olmayan II. bölge açısı ve sin θ = 3/5 ise cos θ kaçtır?', '−' + h(4, 5), [h(4, 5), '−' + h(3, 5), h(2, 5), '−' + h(3, 4)], 'II. bölgede cos negatif.')
S(T, 'sin²40° + cos²40° + sin 90° ifadesinin değeri kaçtır?', 2, '1 + 1.', (0, 1, 3, 4))
A_('f(x) = 4 sin 3x fonksiyonunun periyodu kaçtır?', h('2π', 3), ['2π', h('3π', 2), h('π', 3), '6π'], '2π/3.')
A_('y = 2 cos x − 3 fonksiyonunun görüntü kümesi hangisidir?', '[−5, −1]', ['[−2, 2]', '[−3, 2]', '[1, 5]', '[−1, 1]'], '−3 ∓ 2.')
g1 = tg([(lambda x: 2 * math.sin(x), MAVI)], w=220, h=110)
A_('Grafiği verilen fonksiyon hangisidir?', 'y = 2 sin x', ['y = sin 2x', 'y = 2 cos x', 'y = sin x + 2', 'y = −2 sin x'], 'Genlik 2, orijinden başlar.', g1)
g2 = tg([(lambda x: math.cos(2 * x), MAVI)], w=220, h=110)
A_('Grafiği verilen fonksiyonun periyodu kaçtır?', 'π', ['2π', h('π', 2), '4π', h('3π', 2)], 'İki tam dalga 2π’de.', g2)
A_('Aynı grafiğin kuralı hangisi olabilir?', 'y = cos 2x', ['y = 2 cos x', 'y = sin 2x', 'y = cos(x/2)', 'y = −cos 2x'], '1’den başlar.', g2)
S(T, 'y = 5 sin x + 2 fonksiyonunun en büyük değeri kaçtır?', 7, '5 + 2.', (2, 3, 5, 10))
A_('Aşağıdakilerden hangisi orijine göre simetriktir?', 'y = sin x', ['y = cos x', 'y = sin x + 1', 'y = cos 2x', 'y = cos x − 1'], 'sin(−x) = −sin x.')
A_('f(x) = tan 2x fonksiyonunun periyodu kaçtır?', h('π', 2), ['π', '2π', h('π', 4), '4π'], 'π/2.')
A_('cot θ = −1 ve θ, (0, π) aralığında ise θ kaçtır?', h('3π', 4), [h('π', 4), h('π', 2), h('2π', 3), h('5π', 6)], '135°.')
T.o(('f(x) = sin x için', 'Periyodu 2π’dir.', '[0, π/2] aralığında artandır.', 'En büyük değeri 2’dir.'), {1, 2}, 'En büyük değer 1.')
A_('sin 70°, sin 110° ve sin 250° için doğru sıralama hangisidir?', 'sin 250° &lt; sin 70° = sin 110°', ['sin 70° &lt; sin 110° &lt; sin 250°', 'sin 110° &lt; sin 70° = sin 250°', 'sin 70° = sin 250° &lt; sin 110°', 'Üçü eşittir.'], 'sin 250° negatif.')
S(T, 'Yarıçapı 6 cm olan çemberde 2,5 radyanlık merkez açının gördüğü yay kaç cm’dir?', 15, 's = r·θ.', (12, 18, 24, 30))
T.acik_uclu('f(x) = 3 cos 2x + 1 fonksiyonu veriliyor.', [('Periyodunu ve görüntü kümesini yaz.', 4), ('f(0) ve f(π/2) değerlerini bul.', 3), ('[0, π] aralığında en küçük değeri nerede alır?', 3)],
  'a) π; [−2, 4].<br>b) 4 ve −2.<br>c) x = π/2.')
T.acik_uclu('Bir dönme dolapta bir koltuğun yerden yüksekliği h(t) = 12 − 10 cos(πt/30) metredir (t saniye).', [('Başlangıç yüksekliğini bul.', 2), ('En büyük yüksekliği ve ilk kez ne zaman ulaşıldığını bul.', 4), ('Bir tam turun süresini bul.', 4)],
  'a) 2 m.<br>b) 22 m, t = 30.<br>c) 60 s.')
K.bitir('Trigonometri dik üçgenden birim çembere taşınıyor. Radyan, bölge işaretleri, sinüs, kosinüs, tanjant ve kotanjant grafikleri, periyot ve genlik.', 'Dik üçgende trigonometrik oranlar, fonksiyon kavramı.', '(cos θ, sin θ)', 'trigonometrik fonksiyonlar')
