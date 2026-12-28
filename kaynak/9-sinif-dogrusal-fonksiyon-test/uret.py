import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from maarif import *
from ayt_test import tablo
from fractions import Fraction as Q
def dg(p, q): a = Q(q[1]-p[1])/Q(q[0]-p[0]); return lambda x: a*(Q(x)-p[0])+p[1]
T = SinifTest(9, '9-sinif-dogrusal-fonksiyon-test', 'Doğrusal Fonksiyonlar', ['Kural', 'Öteleme ve yansıma', 'Sıfır ve işaret', 'Artan, azalan', 'Görüntü kümesi', 'Model'], 11)
n = lambda *a, **k: T.n(*a, alt_sinir=k.pop('alt', None), **k)
f = dg((-1, 9), (1, 5)); assert f(3) == 1
n('Tabloda f doğrusal fonksiyonunun bazı değerleri verilmiştir.', f(5), 'x her 2 arttığında f(x) 4 azalır: 1 − 4 = −3.', tablo(['x', '−1', '1', '3', '5'], ['f(x)', '9', '5', '1', 'k']), 'Buna göre k kaçtır?', aday=(-5, -4, -1, 0))
f = dg((1, 4), (4, -5))
n('f doğrusal bir fonksiyondur. f(1) = 4 ve f(4) = −5 olduğuna göre f(6) kaçtır?', f(6), 'a = −9 ÷ 3 = −3 ve f(x) = −3x + 7. f(6) = −11.', aday=(-14, -8, -5, 11))
g = G(-3, 4, -1, 6, 24, xs=()); g.ex(-2, 'su'); g.ey(3, 'su'); g.d(1.5, 3); g.nokta(-2, 0); g.nokta(0, 3); f = dg((-2, 0), (0, 3))
n('Şekilde f doğrusal fonksiyonunun grafiği verilmiştir.', f(4), 'a = 3 ÷ 2 ve b = 3. f(4) = 6 + 3 = 9.', g.svg(), 'Buna göre f(4) kaçtır?', aday=(6, 7, 8, 10))
T.m('f(x) = x fonksiyonunun grafiği 3 birim sola, sonra 5 birim aşağı öteleniyor. Elde edilen g fonksiyonu aşağıdakilerden hangisidir?', 'g(x) = x − 2', ['g(x) = x − 8', 'g(x) = x + 2', 'g(x) = x + 8', 'g(x) = −x − 2'], 'f(x + 3) − 5 = x + 3 − 5 = x − 2.')
assert all(-2*(x+3)+4 == -2*x-2 for x in range(9))
T.m('f(x) = x ve g(x) = −2 · f(x + 3) + 4 olduğuna göre g(x) aşağıdakilerden hangisidir?', '−2x − 2', ['−2x + 7', '−2x + 10', '−2x + 1', '2x − 2'], '−2(x + 3) + 4 = −2x − 6 + 4.')
g = G(-3, 4, -3, 4, 22); g.ex(2, 'gu'); g.ey(2, 'gu'); g.d(1, 0, renk=GRI, kesik=True, k=2); g.d(-1, 2); g.nokta(0, 2); g.nokta(2, 0); g.yazi(4, 4, 'f', GRI, 14, 'start', 6, 6); g.yazi(-2, 4, 'g', MAVI, 14, 'start', 10, 6)
T.m('Şekilde f(x) = x (kesikli) ve g doğrusal fonksiyonlarının grafikleri verilmiştir.', '−f(x − 2)', ['f(x − 2)', '−f(x + 2)', 'f(x) + 2', '−2 · f(x) + 2'], 'g(x) = −x + 2 = −(x − 2) = −f(x − 2).', g.svg(), 'Buna göre g(x) aşağıdakilerden hangisine eşittir?')
f = lambda x: -3*x+6
T.o(('f(x) = −3x + 6 fonksiyonu için', 'Sıfırı 2’dir.', '(2, ∞) aralığında pozitiftir.', 'Azalandır.'), {i for i, z in ((1, f(2) == 0), (2, f(3) > 0), (3, f(1) < f(0))) if z}, 'f(3) = −3 olduğundan (2, ∞) aralığında negatiftir; II yanlıştır.', sor='ifadelerinden hangileri doğrudur?')
n('f(x) = (m − 2)x + m + 1 fonksiyonu sabit fonksiyon olduğuna göre f(9) kaçtır?', 3, 'm − 2 = 0, m = 2 ve f(x) = 3.', aday=(2, 9, 10, 12), alt=0)
n('f(x) = (5 − a)x + 2 fonksiyonu artan olduğuna göre a’nın alabileceği kaç farklı doğal sayı değeri vardır?', sum(5-a > 0 for a in range(50)), '5 − a &gt; 0, a &lt; 5: 0, 1, 2, 3, 4.', aday=(3, 4, 6), alt=1)
f = lambda x: -2*x+1
n('f: [−3, 2] → ℝ, f(x) = −2x + 1 fonksiyonunun en büyük değeri ile en küçük değerinin toplamı kaçtır?', max(f(-3), f(2))+min(f(-3), f(2)), 'Azalan: en büyük f(−3) = 7, en küçük f(2) = −3.', aday=(-3, 1, 7, 10))
g = G(-3, 5, -2, 3, 25, xs=(-2, 4), ys=(2, -1), ysag=(-1,), xust=(-2,)); g.d(.5, 0, -2, 4); g.nokta(-2, -1); g.nokta(4, 2, bos=True); g.cizgi_px(g.X(4), g.Y(0), g.X(4), g.Y(2)+5, GRI, 1, True); g.cizgi_px(g.X(0), g.Y(2), g.X(4)-5, g.Y(2), GRI, 1, True); g.cizgi_px(g.X(-2), g.Y(0), g.X(-2), g.Y(-1), GRI, 1, True); g.cizgi_px(g.X(-2), g.Y(-1), g.X(0), g.Y(-1), GRI, 1, True)
T.m('Şekilde f fonksiyonunun grafiği verilmiştir.', '[−1, 2)', ['[−2, 4)', '(−1, 2]', '[−1, 2]', '(−2, 4]'], 'Alt uç (−2, −1) dâhil, üst uç (4, 2) hariçtir.', g.svg(), 'Buna göre f’nin görüntü kümesi aşağıdakilerden hangisidir?')
a = Q(-12, 3)
n('f(x) = ax + 12 fonksiyonunun işaret tablosu verilmiştir.', a*1+12, 'Sıfırı 3: 3a + 12 = 0, a = −4. f(1) = 8.', tablo(['x', 'x &lt; 3', '3', 'x &gt; 3'], ['f(x)', '+', '0', '−']), 'Buna göre f(1) kaçtır?', aday=(4, 9, 15, 16))
T.m('Aşağıdaki fonksiyonlardan hangisi bire bir değildir?', 'f(x) = 4', ['f(x) = −x', 'f(x) = x − 4', f'f(x) = {kesir("x", "4")}', 'f(x) = 4 − 4x'], 'Sabit fonksiyonda farklı x’ler aynı değeri verir.')
n('9000 m yükseklikteki bir uçak, dakikada 450 m alçalmaya başlıyor. Alçalma hızı değişmediğine göre uçağın yüksekliği kaçıncı dakikada 3600 m olur?', Q(9000-3600, 450), '9000 − 450t = 3600, t = 12.', aday=(8, 10, 15, 20))
g = Graf(0, 14, 0, 60, 16, 2.1, 20); g.parca((0, 15), (13, 54)); g.nokta(0, 15); g.nokta(10, 45); g.g = [x for x in g.g if '>x<' not in x and '>y<' not in x]; 
g.isaret_x(10); g.cizgi_px(g.X(10), g.Y(0), g.X(10), g.Y(45), GRI, 1, True); g.cizgi_px(g.X(0), g.Y(45), g.X(10), g.Y(45), GRI, 1, True); g.yazi_px(g.X(0)-8, g.Y(15)+4, '15', '#222', 12, 'end'); g.yazi_px(g.X(0)-8, g.Y(45)+4, '45', '#222', 12, 'end')
g.yazi_px(g.X(14)+8, g.Y(0)+17, 'dakika', '#222', 11.5, 'end'); g.yazi_px(g.X(0)+11, g.Y(60)-3, 'ücret (TL)', '#222', 11.5, 'start')
def kaydir(g, d=10): return g.svg().replace(f'viewBox="0 0 {g.w:g}', f'viewBox="{-d} 0 {g.w+d:g}').replace(f'width="{g.w:g}"', f'width="{g.w+d:g}"', 1)
f = dg((0, 15), (10, 45))
n('Kiralık bir bisikletin ücreti, açılış ücreti ile kullanılan her dakika için eşit miktarda artan tutarın toplamıdır. Grafikte ücretin süreye göre değişimi verilmiştir.', f(22), 'Dakikası 3 TL: 15 + 3 · 22 = 81.', kaydir(g), 'Buna göre 22 dakikalık kullanımın ücreti kaç TL’dir?', aday=(66, 75, 78, 99))
f = dg((1, 12), (5, 18)); dp = '1 bardak 12 cm, iç içe geçirilmiş 5 bardak 18 cm yüksekliğindedir.'
n('Özdeş karton bardaklar iç içe geçirilip üst üste diziliyor. ' + dp + ' Yükseklik, bardak sayısına göre doğrusal değiştiğine göre 17 bardağın yüksekliği kaç cm’dir?', f(17), 'Her bardak 6 ÷ 4 = 1,5 cm ekler: 12 + 16 · 1,5 = 36.', aday=(30, 34, Q(75, 2), 42), yaz=lambda v: str(float(v)).replace('.0', '').replace('.', ','))
assert abs(48-.06*800) < 1e-9
T.m('Deposunda 48 L yakıt bulunan bir araç her 100 km’de 6 L yakıt tüketiyor. x km sonra depoda kalan yakıt f(x) = 48 − 0,06x ile modelleniyor. Araca yakıt eklenmediğine göre bu modelin en geniş tanım kümesi aşağıdakilerden hangisidir?', '[0, 800]', ['[0, 48]', '[0, 100]', '[0, ∞)', '[48, 800]'], 'Yakıt x = 48 ÷ 0,06 = 800 km’de biter.')
assert 18-6*3 == 0
T.m('Yerde sıcaklığın 18 °C olduğu bir günde, yükseklik her 1 km arttığında sıcaklık 6 °C azalıyor. x km yükseklikteki sıcaklık f(x) = 18 − 6x (°C) ile modelleniyor. f’nin sıfırı ne anlama gelir?', '3 km yükseklikte sıcaklık 0 °C’dir.', ['Yerde sıcaklık 0 °C’dir.', '6 km yükseklikte sıcaklık 0 °C’dir.', '3 km yükseklikte sıcaklık 3 °C’dir.', '18 km yükseklikte sıcaklık 0 °C’dir.'], '18 − 6x = 0, x = 3.')
sf = lambda a, b: Q(-b, a)
d = {i for i, z in ((1, all(sf(a, b+k) < sf(a, b) for a in range(1, 6) for b in range(-5, 6) for k in range(1, 5))), (2, all(sf(-a, -b) == sf(a, b) for a in range(1, 6) for b in range(-5, 6))), (3, False)) if z}
T.o(('f artan bir doğrusal fonksiyondur. Buna göre', 'f’nin grafiği yukarı ötelenirse sıfırı küçülür.', 'f’nin grafiği x eksenine göre yansıtılırsa sıfırı değişmez.', 'f’nin grafiği sağa ötelenirse doğru daha dik olur.'), d, 'Öteleme eğimi değiştirmez; III yanlıştır. Yukarı ötelenen artan doğru, x eksenini daha solda keser.', sor='ifadelerinden hangileri her zaman doğrudur?')
n('f(x) = 2x fonksiyonunun grafiğini 4 birim sağa ötelemek, aynı grafiği k birim aşağı ötelemekle aynı sonucu veriyor. Buna göre k kaçtır?', 8, 'f(x − 4) = 2(x − 4) = 2x − 8.', aday=(2, 4, 6, 10), alt=1)
f = dg((2, 30), (5, 90)); assert (f(0), f(Q(1, 2)), f(25)) == (-10, 0, 490)
T.acik_uclu('Bir yazıcı açıldıktan sonra kısa bir süre ısınıyor, ardından sabit hızla baskı yapıyor. Açıldıktan 2 dakika sonra toplam 30 sayfa, 5 dakika sonra toplam 90 sayfa basmış oluyor. Yazıcı açıldıktan t dakika sonra basılmış olan toplam sayfa sayısı, baskının başladığı andan itibaren f(t) doğrusal fonksiyonuyla modelleniyor.',
 [('f(t) fonksiyonunun kuralını bul.', 4), ('f’nin sıfırını bul ve bu olayda ne anlama geldiğini yaz.', 3), ('Yazıcıda 490 yaprak var ve her yaprağa bir sayfa basılıyor. Modelin tanım kümesini aralık olarak yaz.', 3)],
 'a) Dakikada (90 − 30) ÷ (5 − 2) = 20 sayfa. 30 = 20 · 2 + b, b = −10. f(t) = 20t − 10.<br>b) 20t − 10 = 0, t = 0,5. Yazıcı yarım dakika ısınır, sonra baskıya başlar.<br>c) 20t − 10 = 490, t = 25. Tanım kümesi [0,5; 25].')
h = lambda x: -2*(x-1)+4; assert all(h(x) == -2*x+6 for x in range(9)) and (h(0), h(5)) == (6, -4)
T.acik_uclu('f(x) = x ve g(x) = −2 · f(x − 1) + 4 fonksiyonları veriliyor.',
 [('g(x)’i ax + b biçiminde yaz.', 2), ('f’nin grafiğinden g’nin grafiğine geçmek için yapılan dönüşümleri sırayla yaz.', 3), ('x₁ &lt; x₂ alarak g’nin azalan olduğunu göster.', 3), ('g’nin [0, 5] aralığındaki en büyük ve en küçük değerini bul.', 2)],
 'a) −2(x − 1) + 4 = −2x + 6.<br>b) 1 birim sağa ötele; y değerlerini 2 ile çarp; x eksenine göre yansıt; 4 birim yukarı ötele.<br>c) x₁ &lt; x₂ ise −2x₁ &gt; −2x₂ ve −2x₁ + 6 &gt; −2x₂ + 6, yani g(x₁) &gt; g(x₂).<br>d) En büyük g(0) = 6, en küçük g(5) = −4.')
T.kota = [3, 3, 4, 3, 3, 4]
T.yaz(D)
