"""TYT Geometri konu özeti: Doğruda Açılar (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.dont_write_bytecode = True
from cizim import *
S = sekiller(D)

# cevap denetimi
es(90-65, 25); es(180-65, 115); es(180-(90-40), 130); es(180-38, 142); es(180-45, 3*(90-45))
es(25+(2*25+15), 90); es(180-(2*25+15), 115)
es(5*30+30, 180); es(2*20+10, 4*20-30); es(180-112, 68); es(3*20-5, 2*20+15); es(2*(3*20-5), 110); es(36+4*36, 180); es(36/2+144/2, 90)
es(3*30+20, 5*30-40); es(5*20+20+60, 180); es(180-47, 133); es(4*24-12, 2*24+36); es(4*24-12, 84); es(360-290, 70)
es(3*20+10, 5*20-30); es(5*28+40, 180); es(180-64, 116); es(2*20+18, 4*20-22); es(70, 110/2+15); es(70+110, 180)
es(35+50, 85); es(70+130, 140+60); es(40+25, 65); es(3*30+5, (30+20)+45); es(40+70, 75+35)
es(140+90+130, 360); es(75-35, 40); es(360-150-100, 110); es(80-32, 48); es(2*70+(70+30)+(70+50), 360)
es(4*15+5, 2*15+35); es((3*27-10)+(2*27+55), 180); es((2*50+20)+(50+10), 180); es(5*15-20, 3*15+10); es(5*15-20, 55)
es(180-2*35, 110); es(abs(30*11-5.5*20), 220); es((180-70)/2, 55); es(abs(30*7-5.5*40), 10)

B = [
 sayfa(1, 'Açı Türleri, Tümler ve Bütünler',
  'İki ışının başlangıç noktasında oluşturduğu şekle açı denir; ışınlara kol denir. Toplamı 90° olan iki açı tümler, 180° olan iki açı bütünlerdir.',
  S(1, h=80) + ff('Tümler: x + y = 90°', 'Bütünler: x + y = 180°') + '<div>Doğru açı 180°, tam açı 360°’dir. x’in tümleri 90° − x, bütünleri 180° − x.</div>',
  'Dik açı 90°, düz çizgi 180°’dir. İki açı yan yana gelip dik açı oluşturuyorsa tümler, düz çizgi oluşturuyorsa bütünlerdir.',
  ('65°’nin tümleri ve bütünleri kaçtır?', ['Tümleri: 90° − 65° = 25°', 'Bütünleri: 180° − 65°'], '25° ve 115°'),
  ('Bir açının tümlerinin bütünleri 130° ise açı kaç derecedir?', ['İçten dışa: 180° − (90° − x) = 90° + x', '90° + x = 130°'], '40°'),
  [('38°’nin bütünleri kaç derecedir?', '142°'),
   ('Bir açının bütünleri, tümlerinin 3 katıdır. Açı kaç derecedir?', '45°'),
   ('Tümler iki açıdan büyüğü, küçüğünün 2 katından 15° fazladır. Büyük açının bütünleri kaç derecedir?', '115°')],
  ('35°’nin tümleri kaç derecedir?', 'Tümler 90°’ye, bütünler 180°’ye tamamlar.', '145°', '55°')),
 sayfa(2, 'Komşu Açılar ve Açıortay',
  'Ortak köşesi ve ortak kolu olan, iç içe girmeyen açılar komşudur. Açıortay açıyı iki eş parçaya böler.',
  S(2, h=130) + ff('Doğru üzerinde: a + b = 180°', 'Açı 2x ise her parça x') + '<div>Doğru üzerindeki iki komşu açının açıortayları arasındaki açı 90°’dir.</div>',
  f"Açıortaylar a ve b’nin yarısını gösterir: {k('a', 2)} + {k('b', 2)} = {k('180°', 2)} = 90°.",
  ('Bir doğru üzerindeki iki komşu açı 3x + 10° ve 2x + 20° ise x kaçtır?', ['5x + 30° = 180°', '5x = 150°'], 'x = 30°'),
  ('[OC açıortaydır. m(AOC) = 2x + 10°, m(COB) = 4x − 30° ise m(AOB) kaçtır?', ['2x + 10° = 4x − 30°, x = 20°', 'Her parça 50°'], '100°'),
  [('Doğru üzerindeki iki komşu açıdan biri 112° ise diğeri kaçtır?', '68°'),
   ('[OC açıortaydır. m(AOC) = 3x − 5°, m(COB) = 2x + 15° ise m(AOB) kaçtır?', '110°'),
   ('Doğru üzerindeki iki komşu açıdan biri diğerinin 4 katıdır. Açıortayları arasındaki açı kaçtır?', '90°')],
  ('Doğru oluşturmayan iki komşu açı 70° ve 80°. Toplamları?', 'Toplam yalnız açılar bir doğru oluşturuyorsa 180°’dir.', '180°', '150°')),
 sayfa(3, 'Ters Açılar',
  'İki doğru kesişince karşı karşıya duran açılara ters açı denir. Ters açılar eşit, yan yana açılar bütünlerdir.',
  S(3, h=150) + ff('α = α, β = β', 'α + β = 180°') + '<div>Dört açının toplamı 360°’dir.</div>',
  'Yan yana iki açı düz çizgi oluşturur. Karşılıklı iki α, aynı β’yı 180°’ye tamamladığı için eşittir.',
  ('Ters iki açı 3x + 20° ve 5x − 40° ise bu açılar kaç derecedir?', ['3x + 20° = 5x − 40°, x = 30°', 'Açı = 3 · 30° + 20°'], '110°'),
  ('Kesişen iki doğruda yan yana açılar 5x ve x + 60° ise küçük açı kaçtır?', ['6x + 60° = 180°, x = 20°', 'Açılar 100° ve 80°'], '80°'),
  [('Ters açılardan biri 47° ise yanındaki açı kaçtır?', '133°'),
   ('Ters iki açı 4x − 12° ve 2x + 36° ise açı kaç derecedir?', '84°'),
   ('Kesişen iki doğrunun oluşturduğu açılardan üçünün toplamı 290°’dir. En büyük açı kaçtır?', '110°')],
  ('Kesişen doğrularda bir açı 70° ise yanındaki açı?', 'Eşit olanlar karşı karşıya duranlardır (X şekli).', '70°', '110°')),
 sayfa(4, 'Paralel İki Doğru ve Bir Kesen',
  'd₁ ∥ d₂ ise kesenle 8 açı oluşur. Şekilde dar açıların hepsi α, geniş açıların hepsi β’dır.',
  S(4, h=135) + tablo(('Ad', 'Konumu', 'Sonuç'), ('Yöndeş', 'aynı konumda', 'eşit'), ('İç ters', 'arada, zıt yanlarda', 'eşit'),
     ('Dış ters', 'dışta, zıt yanlarda', 'eşit'), ('Karşı durumlu', 'arada, aynı yanda', 'toplam 180°'))
  + '<div>İç ters açılar “Z”, karşı durumlu açılar “C” harfini andırır.</div>',
  'Kesen iki paralele de aynı eğimle gelir; bu yüzden iki yerde de aynı açılar oluşur.',
  ('d₁ ∥ d₂. Yöndeş açılar 3x + 10° ve 5x − 30° ise açı kaçtır?', ['3x + 10° = 5x − 30°, x = 20°', 'Açı = 3 · 20° + 10°'], '70°'),
  ('d₁ ∥ d₂. Karşı durumlu açılar 3x + 15° ve 2x + 25° ise açılar kaçtır?', ['5x + 40° = 180°, x = 28°'], '99° ve 81°'),
  [('d₁ ∥ d₂. Karşı durumlu açılardan biri 64° ise diğeri kaçtır?', '116°'),
   ('d₁ ∥ d₂. İç ters açılar 2x + 18° ve 4x − 22° ise açı kaçtır?', '58°'),
   ('d₁ ∥ d₂. Oluşan dar açı, geniş açının yarısından 15° fazladır. Dar açı kaçtır?', '70°')],
  ('Paralel olmayan iki doğruda yöndeş açılardan biri 70°. Diğeri?', 'Bu eşitlikler yalnız paralel doğrularda geçerlidir.', '70°', 'bilinemez')),
 sayfa(5, 'Zigzag (M) Kuralı',
  'Paraleller arasındaki kırık çizgide her açı ağzının açık olduğu tarafa “bakar”. Sağa bakanların toplamı, sola bakanların toplamına eşittir.',
  yan((S(5, 0, h=130, w=300), 'Kural'), (S(5, 1, h=170, w=300), 'Örnek 2 şekli')) + ff('sağa bakanlar = sola bakanlar')
  + '<div>Üç paralel doğru varsa her aralıkta kuralı ayrı uygula.</div>',
  'Köşeden paralel çizersen köşedeki açı ikiye ayrılır; iç ters açılardan parçalar a ve b olur.',
  ('Tek köşeli kırık çizgide köşe 85°, üstteki açı 35° ise alttaki açı kaçtır?', ['85° = 35° + b'], '50°'),
  ('d₁ ∥ d₂. Sağa bakanlar 70° ve 130°, sola bakanlar x ve 60° ise x kaçtır?', ['x + 60° = 70° + 130°'], '140°'),
  [('Tek köşeli zigzagda uçlardaki açılar 40° ve 25° ise köşedeki açı kaçtır?', '65°'),
   ('Köşedeki açı 3x + 5°, uçlardaki açılar x + 20° ve 45° ise köşedeki açı kaçtır?', '95°'),
   ('İki köşeli zigzagda sağa bakanlar 40° ve x, sola bakanlar 75° ve 35°’dir. x kaçtır?', '70°')],
  ('Uçlar 35° ve 50° ise köşedeki açı kaçtır?', 'Köşe tek başına bir yöne, iki uç öbür yöne bakar.', '50° − 35° = 15°', '35° + 50° = 85°')),
 sayfa(6, 'U Kuralı ve Dış Bölgedeki Köşe',
  'Kırık çizginin ağzının açık olduğu tarafta kalan üç açının toplamı 360°’dir. Köşe paralellerin dışındaysa köşedeki açı iki açının farkıdır.',
  yan((S(6, 0, h=135, w=300), 'U kuralı'), (S(6, 2, h=135, w=300), 'Köşe dışarıda')) + ff('a + b + c = 360°', 'x = büyük − küçük'),
  'U’da köşeden paralel çizince iki karşı durumlu çift oluşur: 180° + 180°. Dışarıdaki köşede küçük açıyı yöndeş olarak taşırsan büyük = küçük + x olur.',
  ('d₁ ∥ d₂. U biçimli çizgide açılar 140°, x ve 130° ise x kaçtır?', ['140° + x + 130° = 360°'], '90°'),
  ('Köşesi dışarıda olan şekilde büyük açı 75°, küçük açı 35° ise x kaçtır?', ['x = 75° − 35°'], '40°'),
  [('U kuralında açılardan ikisi 150° ve 100° ise üçüncüsü kaçtır?', '110°'),
   ('Köşe dışarıda: büyük açı 80°, köşedeki açı 32° ise küçük açı kaçtır?', '48°'),
   ('U biçiminde açılar sırayla 2x, x + 30° ve x + 50°’dir. Ortadaki açı kaçtır?', '100°')],
  ('U biçimli kırık çizgide üç açının toplamı?', 'İki ayrı karşı durumlu çift vardır: 2 · 180°.', '180°', '360°')),
 sayfa(7, 'Kolları Paralel ya da Dik Açılar',
  'Kolları aynı yönde paralel açılar eşit; bir çift kolu zıt yöndeyse bütünlerdir. Kolları dik açılar ikisi de dar (ya da geniş) ise eşit, biri dar biri geniş ise bütünlerdir.',
  S(7, h=160) + ff('eşit: α = α', 'bütünler: α + (180° − α) = 180°'),
  'Aynı yönde paralel kollu açı, açının kaydırılmış halidir; bir kolu ters çevirirsen 180° − α olur. Dik kollu açı, 90° döndürülmüş açıdır.',
  ('Kolları paralel, aynı yönde iki açı 4x + 5° ve 2x + 35° ise açı kaçtır?', ['4x + 5° = 2x + 35°, x = 15°'], '65°'),
  ('Kolları karşılıklı dik; dar açı 3x − 10°, geniş açı 2x + 55° ise geniş açı kaçtır?', ['5x + 45° = 180°, x = 27°', '2 · 27° + 55°'], '109°'),
  [('Kolları aynı yönde paralel iki açıdan biri 72° ise diğeri kaçtır?', '72°'),
   ('Kolları paralel, bir çifti zıt yönde iki açı 2x + 20° ve x + 10° ise büyük açı kaçtır?', '120°'),
   ('Kolları karşılıklı dik iki dar açı 5x − 20° ve 3x + 10° ise açı kaçtır?', '55°')],
  ('Kolları paralel, bir çifti zıt yönde; biri 70° ise diğeri?', 'Önce kolların yönüne bak.', '70°', '110°')),
 sayfa(8, 'Yansıma, Saat ve Yön Açıları',
  'Işık düz yüzeyden yansırken gelen ve giden ışın yüzeyle eşit açı yapar. Kuzey doğruları paralel olduğundan yön sorularında iç ters açılar eşittir.',
  yan((S(8, 0, h=90, w=200), 'Yansıma'), (S(8, 1, h=140, w=160), 'Saat'), (S(8, 2, h=130, w=200), 'Yön: x = 50°'))
  + ff('Saat h.m: |30 · h − 5,5 · m|') + '<div>Sonuç 180°’den büyükse 360°’den çıkar.</div>',
  'Akrep dakikada 0,5°, yelkovan 6° döner: 30h + 0,5m − 6m = 30h − 5,5m.',
  ('Bir ışın aynaya yüzeyle 35° yaparak gelip yansıyor. İki ışın arasındaki açı kaçtır?', ['180° − 35° − 35°'], '110°'),
  ('Saat 11.20’de akrep ile yelkovan arasındaki küçük açı kaçtır?', ['|330 − 110| = 220°', '360° − 220°'], '140°'),
  [('Gelen ve yansıyan ışın arasındaki açı 70° ise ışın yüzeyle kaç derece yapar?', '55°'),
   ('A’dan kuzeyle 65° doğuya giden yolla B’ye varılıyor. B’den A’ya bakan doğrultu güneyle kaç derece yapar?', '65°'),
   ('Saat 7.40’ta akrep ile yelkovan arasındaki küçük açı kaçtır?', '10°')],
  ('Saat 11.20’de küçük açı kaçtır?', 'Küçük açı en çok 180° olabilir.', '220°', '140°')),
]
# ---------- Sen dene şekilleri ----------
from ciz import *
def yk(f):  # doğru üstünde komşu açılar
    return f
def dik_ikili(a1, a2, m1, m2):
    return isinlar((0, a1, a1+a2), (m1, m2))
def kol(t1, m1, m2, ters=False):
    f = F(h=78)
    f.p('_A', 0, 0).p('_a', 10, 0).p('_b', pol((0, 0), t1, 7)).l('_a', '_A', '_b').a('_A', '_a', '_b', m1)
    o = (15, 0)
    f.p('_B', o).p('_c', 25, 0).p('_e', pol(o, t1 if not ters else 180-t1, 7))
    if ters:
        pass
    f.l('_c', '_B', '_e').a('_B', '_c', '_e', m2)
    return f
def yansima(giris, m1, m2):
    f = F().p('_O', 0, 0).p('_l', -10, 0).p('_r', 10, 0).l('_l', '_O', '_r')
    f.p('_g', pol((0, 0), 180-giris, 8)).p('_c', pol((0, 0), giris, 8)).l('_g', '_O', '_c', renk=VURGU)
    if m1:
        f.a('_O', '_l', '_g', m1)
    if m2:
        f.a('_O', '_g', '_c', m2)
    return f
def u_(t1, t2, m1, m2, m3):
    A = (0.0, 10.0); V = (10*0 + 5/tan(R(t1)), 5.0); Bx = V[0] - 5/tan(R(t2))
    f, n = zig([A, V, (Bx, 0.0)], None, h=105)
    f.a(n[0], '_a', n[1], m1).a(n[1], n[0], n[2], m2).a(n[2], n[1], '_c', m3)
    return f
def dis(buyuk, kucuk, mb, mk, mx):
    f = F(h=112).p('_a', -4, 5).p('_b', 20, 5).p('_c', -4, 0).p('_e', 20, 0)
    L1 = (0, 0); L2 = (7, 0)
    T = kesis(L1, kucuk, L2, buyuk)
    P = kesis(L1, kucuk, (0, 5), 0); Q = kesis(L2, buyuk, (0, 5), 0)
    f.p('_T', T).p('_P', P).p('_Q', Q).p('_1', L1).p('_2', L2)
    f.l('_a', '_P', '_Q', '_b').l('_c', '_1', '_2', '_e').l('_1', '_P', '_T').l('_2', '_Q', '_T')
    f.y('_b', 'd₁', 11, 0, CIZGI).y('_e', 'd₂', 11, 0, CIZGI)
    f.a('_1', '_e', '_P', mk, r=12).a('_2', '_e', '_Q', mb, r=12).a('_T', '_1', '_2', '', r=16).y('_T', mx, 22, 2)
    return f
def zz(acilar, etiket):
    f, n = zig(zikzak(acilar), None)
    tum = ['_a'] + n
    f.a(n[0], '_b' if cos(R(acilar[0])) > 0 else '_a', n[1], etiket[0])
    for i in range(1, len(n)-1):
        f.a(n[i], n[i-1], n[i+1], etiket[i])
    f.a(n[-1], '_e' if cos(R(acilar[-1])) < 0 else '_c', n[-2], etiket[-1])
    return f
def zz3():
    f, n = zig(zikzak((320, 215, 325)), None, h=92)
    f.a(n[0], '_b', n[1], '40°').a(n[1], n[0], n[2], '75°').a(n[2], n[1], n[3], 'x').a(n[3], '_c', n[2], '35°')
    return f
def yon(a, m_giris, m_x):
    f = F(h=100).p('A', 0, 0).p('B', pol((0, 0), 90-a, 10))
    B = f.pt['B']
    f.p('_k', 0, 9).p('_g', B[0], B[1]-9).l('_k', 'A', 'B', '_g').y('_k', 'K', 0, -8, CIZGI)
    f.a('A', '_k', 'B', m_giris).a('B', '_g', 'A', m_x)
    return f
def nokta3(t, m1, m2):
    return isinlar((0, t, 180), (m1, m2))

SEK = [
 [isinlar((0, 142, 180), ('?', '38°'), h=52), isinlar((0, 45, 90, 180), (None, 'x', None), h=52), isinlar((0, 25, 90), ('x', '2x+15°'), h=52)],
 [nokta3(68, '?', '112°'), isinlar((0, 55, 110), ('3x−5°', '2x+15°')).y('_2', 'B', -8, -2, CIZGI).y('_1', 'C', 9, -3, CIZGI).y('_0', 'A', 9, 0, CIZGI),
  isinlar((0, 18, 36, 108, 180), (None,)*4, h=78).y('_0', 'açıortaylar arası ?', -30, 24).l('O', '_1', kesik=True, renk=VURGU).l('O', '_3', kesik=True, renk=VURGU)],
 [kesisen(47, ust='?', sag='47°'), kesisen(84, sag=' ', sol=' ', h=76).y('_O', '4x−12°', 34, -12).y('_O', '2x+36°', -34, 12), kesisen(70, sag='?', ust='', h=76)],
 [paralel(64, {4: '64°'}, {1: '?'}), paralel(58, {4: '2x+18°'}, {2: '4x−22°'}), paralel(70, {4: ''}, {1: 'x'})],
 [zz((-40+360, 205+0) if False else (320, 205), ('40°', '?', '25°')), zz((310, 225), ('x+20°', '3x+5°', '45°')),
  zz((320, 215, 320, 215), ('40°', '85°', 'x', '35°')) if False else zz3()],
 [u_(50, 50, '150°', '?', '100°'), dis(80, 48, '80°', '?', '32°'), u_(50, 50, '2x', 'x+30°', 'x+50°', )],
 [kol(72, '72°', '?'), kol(60, 'x+10°', '2x+20°', ters=True), kol(50, '', '').y('_A', '5x−20°', 34, 9).y('_B', '3x+10°', 34, 9)],
 [yansima(55, 'x', '70°'), yon(65, '65°', 'x'), saat(7, 40)],
]
# Şekil yalnız metinden anlaşılmayan sorularda
TUT = '5.1 5.2 5.3 6.1 6.2 6.3 8.2'.split()
SEK = [[f if f'{i}.{j}' in TUT else None for j, f in enumerate(u, 1)] for i, u in enumerate(SEK, 1)]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-dogruda-acilar-konu-ozeti', 'Doğruda Açılar',
    ['Açı türleri', 'Tümler ve bütünler', 'Açıortay', 'Ters açılar', 'Paralel doğrular', 'Zigzag ve U', 'Paralel/dik kollar', 'Yansıma, saat, yön'], B, geometri=True)
