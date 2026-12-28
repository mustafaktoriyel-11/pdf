import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from maarif import *
from fractions import Fraction as Q
B = []
def iki_nokta(p, q): a = Q(q[1]-p[1], q[0]-p[0]); return a, p[1]-a*p[0]

# 1
g = G(-3, 3, -3, 3, 20, xs=(2,), ys=(2,)).d(1, 0); g.ex(-2, 'su'); g.ey(-2, 'ga')
for v in (-2, 0, 2): g.nokta(v, v)
g.yazi(3, 3, 'f(x) = x', MAVI, 13, 'start', 6, 4); g.w += 56
s = '<div class="yandan">' + g.svg() + '<div>' + tab(['x', '−2', '−1', '0', '1', '2'], ['f(x)', '−2', '−1', '0', '1', '2']) + '<div style="text-align:center;font-weight:700;color:var(--lacivert);margin-top:8px">x her 1 arttığında f(x) de 1 artar.</div></div></div>'
B.append(blok(1, 'Doğrusal Değişim ve f(x) = x', 'Girdi eşit adımlarla artarken çıktı da eşit miktarda değişiyorsa değişim doğrusaldır.', s,
 'Eşit adıma eşit değişim, noktaları aynı doğru üzerinde tutar. Bütün doğrusal fonksiyonlar f(x) = x’ten türetilir.',
 ornek(1, tab(['x', 0, 2, 4, 6], ['y', 5, 11, 17, 23]) + 'Bu değişim doğrusal mıdır?', ['x hep 2 artıyor', 'y hep 6 artıyor'], 'Doğrusaldır'),
 ornek(2, tab(['x', 1, 2, 3, 4], ['y', 1, 4, 9, 16]) + 'Bu değişim doğrusal mıdır?', ['x hep 1 artıyor', 'y önce 3, sonra 5, sonra 7 artıyor'], 'Doğrusal değildir'),
 (('x: 0, 1, 2, 3 iken y: 7, 5, 3, 1 oluyor. Değişim doğrusal mıdır?', 'Evet'), ('f(x) = x ise f(−4) + f(9) kaçtır?', '5'), ('x: 0, 5, 10 iken y: 3, 4, k oluyor. Değişim doğrusal ise k kaçtır?', '5')),
 ('x: 1, 2, 4 ve y: 3, 5, 9', 'x’in adımları eşit değil; artışları oranla: 2/1 = 4/2.', 'Doğrusal değil', 'Doğrusal')))
# 2
g = G(-2, 4, -1, 6, 20, xs=(2,)).d(2, 1, -1, 2.5); g.ey(1, 'su'); g.nokta(0, 1); g.nokta(2, 5)
g.parca((0, 1), (2, 1), TURUNCU, 2.2); g.parca((2, 1), (2, 5), TURUNCU, 2.2)
g.yazi(1, 1, 'Δx = 2', TURUNCU, 12, dy=-7, dx=14) if 0 else g.yazi(3.1, 1, 'Δx = 2', TURUNCU, 12, 'start', 0, 4); g.yazi(2, 3, 'Δy = 4', TURUNCU, 12, 'start', 7, 4); g.w += 34
a, b = iki_nokta((2, 3), (5, 12)); assert (a, b) == (3, -3); a, b = iki_nokta((0, 4), (2, 0)); assert (a, b) == (-2, 4)
s = '<div class="yandan">' + g.svg() + formul(f'a = {kesir("Δy", "Δx")} = {kesir("4", "2")} = 2', 'b = f(0) = 1', 'f(x) = 2x + 1').replace('class="fs"', 'class="fs" style="flex-direction:column"') + '</div>'
B.append(blok(2, 'Doğrusal Fonksiyonun Kuralı', 'f(x) = ax + b: a, x 1 artınca f(x)’in ne kadar değiştiğini; b, y eksenini kestiği yeri gösterir.', s,
 'x yerine 0 yazınca ax yok olur, geriye b kalır. x’i 1 artırınca f(x) tam a kadar değişir.',
 ornek(1, 'f doğrusal, f(2) = 3 ve f(5) = 12 ise f(x) nedir?', [f'a = {kesir("12 − 3", "5 − 2")} = 3', '3 = 3 · 2 + b, b = −3'], 'f(x) = 3x − 3'),
 ornek(2, 'Grafiği (0, 4) ve (2, 0) noktalarından geçen doğrusal fonksiyon nedir?', [f'a = {kesir("0 − 4", "2 − 0")} = −2', 'b = f(0) = 4'], 'f(x) = −2x + 4'),
 (('f doğrusal, f(0) = −1 ve f(3) = 5 ise f(x) nedir?', '2x − 1'), ('f(x) = −4x + 7 için x 3 artarsa f(x) nasıl değişir?', '12 azalır'), ('f(x) = ax + 2 ve f(−2) = 8 ise a kaçtır?', '−3')),
 ('(1, 2) ve (3, 10) noktalarından geçen doğru', 'Üste y’lerin farkı, alta x’lerin farkı yazılır.', f'a = {kesir(2, 8)}', f'a = {kesir(8, 2)} = 4')))
# 3
g = G(-4, 4, -4, 4, 19); g.ex(-3, 'su'); g.ex(2, 'ga'); g.ey(3, 'su'); g.ey(-2, 'ga'); g.d(1, 0, renk=GRI, kesik=True, k=2); g.d(1, 3, renk=YESIL); g.d(1, -2, renk=KIRMIZI); g.ok((-1.5, -1.5), (-1.5, 1.4)); g.ok((2.6, 2.6), (2.6, .7))
s = '<div class="yandan">' + g.svg() + f'<div style="font-weight:700;font-size:14.5px;line-height:27px"><div style="color:{YESIL}">f(x) + 3: 3 birim yukarı</div><div style="color:{GRI}">f(x) = x (kesikli)</div><div style="color:{KIRMIZI}">f(x) − 2: 2 birim aşağı</div></div></div>'
B.append(blok(3, 'Yukarı ve Aşağı Öteleme', 'f(x) + k: k birim yukarı &nbsp;•&nbsp; f(x) − k: k birim aşağı &nbsp;(k &gt; 0)', s,
 'f(x)’e 3 eklemek her noktanın yalnız y değerini 3 artırır. x değerleri yerinde kalır.',
 ornek(1, 'f(x) = x grafiği 5 birim aşağı ötelenirse hangi fonksiyon elde edilir?', ['g(x) = f(x) − 5'], 'g(x) = x − 5'),
 ornek(2, 'h(x) = 2x + 1 grafiği 4 birim yukarı ötelenirse hangi fonksiyon elde edilir?', ['g(x) = h(x) + 4 = 2x + 1 + 4'], 'g(x) = 2x + 5'),
 (('f(x) = x grafiği 7 birim yukarı ötelenerek g elde ediliyor. g(−2) kaçtır?', '5'), ('g(x) = x − 3 grafiği nasıl ötelenirse f(x) = x olur?', '3 birim yukarı'), ('g(x) = x + k grafiği (2, −4) noktasından geçiyorsa k kaçtır?', '−6')),
 ('y = x ile y = x + 3 karşılaştırılıyor.', 'Öteleme doğruyu kaydırır, eğimini değiştirmez.', 'Daha dik olur', 'Paralel kalır')))
# 4
g = G(-4, 5, -4, 4, 19); g.ex(-2, 'su'); g.ex(3, 'ga'); g.ey(2, 'su'); g.ey(-3, 'ga'); g.d(1, 0, renk=GRI, kesik=True, k=2); g.d(1, 2, renk=YESIL); g.d(1, -3, renk=KIRMIZI); g.ok((-2.6, -2.6), (-4.0, -2.6), TURUNCU) if 0 else None; g.ok((3, 3), (1.15, 3)); g.ok((1.5, 1.5), (4.35, 1.5))
s = '<div class="yandan">' + g.svg() + f'<div style="font-weight:700;font-size:14.5px;line-height:27px"><div style="color:{YESIL}">f(x + 2): 2 birim sola</div><div style="color:{GRI}">f(x) = x (kesikli)</div><div style="color:{KIRMIZI}">f(x − 3): 3 birim sağa</div></div></div>'
assert all(2*(x+2)+1 == 2*x+5 for x in range(9))
B.append(blok(4, 'Sağa ve Sola Öteleme', 'f(x − r): r birim sağa &nbsp;•&nbsp; f(x + r): r birim sola &nbsp;(r &gt; 0)', s,
 'f(x − 3) aynı değeri almak için 3 fazla x ister. Örneğin sıfırı 0’dan 3’e kayar; bu, sağa gitmektir.',
 ornek(1, 'f(x) = x grafiği 3 birim sağa ötelenirse hangi fonksiyon elde edilir?', ['g(x) = f(x − 3)'], 'g(x) = x − 3'),
 ornek(2, 'h(x) = 2x + 1 grafiği 2 birim sola ötelenirse hangi fonksiyon elde edilir?', ['g(x) = h(x + 2)', '= 2(x + 2) + 1'], 'g(x) = 2x + 5'),
 (('f(x) = x grafiği 6 birim sola ötelenerek g elde ediliyor. g(1) kaçtır?', '7'), ('h(x) = 3x grafiği 2 birim sağa ötelenirse hangi fonksiyon elde edilir?', '3x − 6'), ('f(x) = x için 4 birim sağa öteleme, hangi düşey ötelemeyle aynı sonucu verir?', '4 birim aşağı')),
 ('f(x + 2) grafiği nereye kayar?', 'İşaret ters çalışır: sıfırı x = −2 olur.', '2 birim sağa', '2 birim sola')))
# 5
g1 = G(-3, 3, -3, 3, 19); g1.d(1, 0, renk=GRI, kesik=True, k=2); g1.d(2, 0); g1.d(.5, 0, renk=YESIL); g1.w += 40
g1.yazi(1.5, 3, '2x', MAVI, 13, 'start', 5, 0); g1.yazi(3, 3, 'x', GRI, 13, 'start', 6, 4); g1.yazi(3, 1.5, 'x/2', YESIL, 13, 'start', 6, 4)
g2 = G(-3, 3, -3, 3, 19); g2.d(1, 0, renk=GRI, kesik=True, k=2); g2.d(-1, 0, renk=KIRMIZI); g2.w += 40; g2.ok((1.6, 1.6), (1.6, -1.45))
g2.yazi(3, 3, 'x', GRI, 13, 'start', 6, 4); g2.yazi(3, -3, '−x', KIRMIZI, 13, 'start', 6, 4)
B.append(blok(5, 'a Katsayısı: Diklik ve Yansıma', '|a| büyüdükçe doğru dikleşir &nbsp;•&nbsp; −f(x), grafiğin x eksenine göre yansımasıdır.', yanyana((g1.svg(), '2 ile çarpınca dikleşir, 1/2 ile çarpınca yatıklaşır'), (g2.svg(), 'Eksi işareti x eksenine göre yansıtır')),
 'a · f(x) her y değerini a ile çarpar. a negatifse yukarıdaki noktalar aşağı, aşağıdakiler yukarı geçer.',
 ornek(1, 'f(x) = x’in y değerleri 3 ile çarpılıyor, sonra grafik x eksenine göre yansıtılıyor. Yeni fonksiyon nedir?', ['3 · f(x) = 3x', '−(3x)'], 'g(x) = −3x'),
 ornek(2, 'h(x) = 2x + 6 grafiği x eksenine göre yansıtılırsa hangi fonksiyon elde edilir?', ['g(x) = −h(x)', '= −(2x + 6)'], 'g(x) = −2x − 6'),
 ((f'y = 3x, y = −4x ve y = {kesir("x", "2")} doğrularından en dik olanı hangisidir?', 'y = −4x'), ('f(x) = x − 5 ise −f(x) nedir?', '−x + 5'), ('g(x) = a · x grafiği (−2, 6) noktasından geçiyorsa a kaçtır?', '−3')),
 ('y = 3x mi, y = −4x mi daha dik?', 'Dikliği |a| belirler; işaret yalnız yönü gösterir.', '3 &gt; −4, yani y = 3x', '|−4| &gt; |3|, yani y = −4x')))
# 6
def ad(a, r, k, et, onc=None):
    g = G(-3, 3, -3, 3, 15); 
    if onc: g.d(*onc, renk=GRI, kesik=True, k=1.8)
    g.d(a, a*r+k); return (g.svg(), et)
B.append(blok(6, 'Dönüşümleri Birleştir', 'g(x) = a · f(x ± r) ± k: önce sağ–sol öteleme, sonra a ile çarpma, en son yukarı–aşağı öteleme', yanyana(ad(1, 0, 0, 'x'), ad(1, 1, 0, 'x + 1<br>1 sola', (1, 0)), ad(2, 1, 0, '2(x + 1)<br>2 ile çarp', (1, 1)), ad(2, 1, -3, '2(x + 1) − 3<br>3 aşağı', (2, 2))),
 'Bu sıra işlem önceliğinin aynısıdır: önce parantezin içi, sonra çarpma, en son toplama ve çıkarma.',
 ornek(1, 'f(x) = x ve g(x) = −2 · f(x − 1) + 3 ise g(x) nedir?', ['f(x − 1) = x − 1', '−2(x − 1) + 3'], 'g(x) = −2x + 5'),
 ornek(2, 'f(x) = x ve g(x) = 3x + 6 = 3 · f(x + r) ise r kaçtır?', ['3x + 6 = 3(x + 2)', '= 3 · f(x + 2)'], 'r = 2'),
 (('f(x) = x ve g(x) = 4 · f(x + 1) − 9 ise g(x) nedir?', '4x − 5'), ('f(x) = x önce 2 birim sağa öteleniyor, sonra x eksenine göre yansıtılıyor, sonra 5 birim yukarı öteleniyor. Sonuç nedir?', '−x + 7'), ('f(x) = x, g(x) = a · f(x − 3) + 1 ve g(5) = 9 ise a kaçtır?', '4')),
 ('f(x) = x ise 2 · f(x − 3) nedir?', '2, parantezin tamamıyla çarpılır.', '2x − 3', '2x − 6')))
# 7
g = G(-1, 5, -4, 4, 18, ys=(-4,)); g.ex(2, 'su'); g.d(2, -4, 0, 2, KIRMIZI, 3); g.d(2, -4, 2, 4, YESIL, 3); g.nokta(2, 0, LACIVERT); g.yazi(4, 3, 'pozitif', YESIL, 12, 'start', 2, 4) if 0 else g.yazi(5, 2.5, '+', YESIL, 20, dx=-14, dy=4); g.yazi(1.6, -2.5, '−', KIRMIZI, 20, 'start', 2, 4)
s = '<div class="yandan">' + g.svg() + '<div style="text-align:center"><div style="font-weight:700;margin-bottom:8px;color:var(--lacivert)">f(x) = 2x − 4</div>' + tab(['x', 'x &lt; 2', '2', 'x &gt; 2'], ['f(x)', f'<b style="color:{KIRMIZI}">−</b>', '0', f'<b style="color:{YESIL}">+</b>']) + '</div></div>'
assert [x for x in range(-20, 20) if -3*x+12 > 0][-1] == 3
B.append(blok(7, 'Sıfır ve İşaret', f'a ≠ 0 iken ax + b = 0 &nbsp;⇒&nbsp; x = −{kesir("b", "a")}. Fonksiyonun işareti yalnız bu sayıda değişir.', s,
 'Sıfır, grafiğin x eksenini kestiği yerdir. Bir yanında grafik eksenin üstünde (+), öbür yanında altındadır (−).',
 ornek(1, 'f(x) = −3x + 12 hangi aralıkta pozitiftir?', ['−3x + 12 &gt; 0', '12 &gt; 3x, x &lt; 4'], '(−∞, 4)'),
 ornek(2, 'f(x) = 2x + 10 hangi aralıkta negatiftir?', ['2x + 10 &lt; 0', '2x &lt; −10, x &lt; −5'], '(−∞, −5)'),
 (('f(x) = 5x − 20 fonksiyonunun sıfırı kaçtır?', '4'), ('f(x) = −x + 3 hangi aralıkta negatiftir?', '(3, ∞)'), ('f(x) = ax + 8 fonksiyonunun sıfırı −2 ise a kaçtır?', '4')),
 ('−2x + 6 &gt; 0 eşitsizliği çözülüyor.', 'Negatif sayıya bölünce eşitsizliğin yönü değişir.', 'x &gt; 3', 'x &lt; 3')))
# 8
def yon(a, b, et, r): g = G(-3, 3, -2, 3, 17); g.d(a, b, renk=r); return (g.svg(), et)
B.append(blok(8, 'Artan, Azalan, Sabit ve Bire Bir', 'a &gt; 0: artan &nbsp;•&nbsp; a &lt; 0: azalan &nbsp;•&nbsp; a = 0: sabit', yanyana(yon(1, .5, 'a &gt; 0: artan<br>bire bir', YESIL), yon(-1, .5, 'a &lt; 0: azalan<br>bire bir', KIRMIZI), yon(0, 2, 'a = 0: sabit<br>bire bir değil', MAVI)),
 'Artan ya da azalan bir doğruda farklı x’ler farklı değer verir; fonksiyon bire birdir. Sabit fonksiyonda hepsi aynı değeri verir.',
 ornek(1, 'h(x) = 3x − 2 fonksiyonunun artan olduğunu göster.', ['x₁ &lt; x₂ ise 3x₁ &lt; 3x₂', '3x₁ − 2 &lt; 3x₂ − 2'], 'h(x₁) &lt; h(x₂)'),
 ornek(2, 'f(x) = (m − 4)x + 1 azalan ise m’nin alabileceği en büyük tam sayı kaçtır?', ['m − 4 &lt; 0', 'm &lt; 4'], 'm = 3'),
 (('f(x) = (2 − k)x + 5 sabit fonksiyon ise k kaçtır?', '2'), ('f azalan bir doğrusal fonksiyondur. f(−1) ile f(3)’ten hangisi büyüktür?', 'f(−1)'), ('f(x) = 7 fonksiyonu bire bir midir?', 'Hayır')),
 ('f(x) = x − 10 için f(0) = −10’dur.', 'Artan ya da azalan olmayı f(x)’in işareti değil, a belirler.', 'Negatif, o hâlde azalan', 'a = 1 &gt; 0, artan')))
# 9
g = G(-3, 4, -1, 6, 18, xs=(-2, 3), ys=(5,), ysag=(5,)); g.d(-1, 3, -2, 3, LACIVERT); g.nokta(-2, 5, LACIVERT); g.nokta(3, 0, LACIVERT)
g.cizgi_px(g.X(-2), g.Y(0), g.X(3), g.Y(0), TURUNCU, 4); g.cizgi_px(g.X(0), g.Y(0), g.X(0), g.Y(5), YESIL, 4); g.cizgi_px(g.X(-2), g.Y(0), g.X(-2), g.Y(5), GRI, 1, True); g.cizgi_px(g.X(-2), g.Y(5), g.X(0), g.Y(5), GRI, 1, True); g.nokta(3, 0, LACIVERT)
s = '<div class="yandan">' + g.svg() + f'<div style="font-weight:700;font-size:14.5px;line-height:27px"><div style="color:var(--lacivert)">f(x) = −x + 3</div><div style="color:{TURUNCU}">Tanım kümesi: [−2, 3]</div><div style="color:{YESIL}">Görüntü kümesi: [0, 5]</div><div style="color:var(--lacivert)">En büyük değer 5, en küçük değer 0</div></div></div>'
assert (2*1-3, 2*5-3) == (-1, 7) and (-3*-1+4, -3*2+4) == (7, -2) and -6+1 == -5
B.append(blok(9, 'Tanım Kümesi, Görüntü Kümesi, En Büyük ve En Küçük Değer', 'Tanım kümesi [p, q] ise en büyük ve en küçük değer uçlardadır: f(p) ve f(q).', s,
 'Doğru hep aynı yönde gider; en uç değerlere en uç noktalarda varır. Tanım kümesi ℝ ve <span style="white-space:nowrap">a ≠ 0</span> ise görüntü de ℝ’dir, en büyük ya da en küçük değer yoktur.',
 ornek(1, 'f: [1, 5] → ℝ, f(x) = 2x − 3 fonksiyonunun görüntü kümesi nedir?', ['f(1) = −1, f(5) = 7'], '[−1, 7]'),
 ornek(2, 'f: [−1, 2) → ℝ, f(x) = −3x + 4 fonksiyonunun görüntü kümesi nedir?', ['f(−1) = 7 (dâhil)', 'x = 2 için −2 (dâhil değil)'], '(−2, 7]'),
 (('f: [0, 6] → ℝ, f(x) = x − 4 fonksiyonunun en büyük değeri kaçtır?', '2'), ('f: (−1, 3) → ℝ, f(x) = 2x fonksiyonunun görüntü kümesi nedir?', '(−2, 6)'), ('f: [−2, k] → ℝ, f(x) = −x + 1 fonksiyonunun en küçük değeri −5 ise k kaçtır?', '6')),
 ('[1, 4] aralığında f(x) = −2x + 9’un en büyük değeri', 'a &lt; 0 ise fonksiyon azalır; en büyük değer sol uçtadır.', 'f(4) = 1', 'f(1) = 7')))
# 10
g = Graf(0, 10, 0, 24, 24, 5, 26); g.parca((0, 24), (8, 0)); g.nokta(0, 24); g.nokta(8, 0); g.isaret_x(8); g.isaret_y(24); g.g = [x for x in g.g if '>x<' not in x and '>y<' not in x]
g.yazi_px(g.X(10)+6, g.Y(0)+16, 'saat', '#222', 12, 'end'); g.yazi_px(g.X(0)+12, g.Y(24)-6, 'boy (cm)', '#222', 12, 'start'); s = '<div class="yandan">' + g.svg() + '<div style="font-weight:700;font-size:14px;line-height:25px;color:var(--lacivert)">24 cm’lik mum saatte 3 cm eriyor.<br>f(t) = 24 − 3t<br>Sıfırı t = 8: mum 8 saatte biter.<br>Tanım kümesi: [0, 8]</div></div>'
assert 60-4*15 == 0 and 80+35*5 == 255 and 240/30 == 8 and 45+12*5 == 105 and 24-3*10 == -6
B.append(blok(10, 'Gerçek Yaşamda Doğrusal Model', 'Başlangıç değeri b, birim başına değişim a olur. Tanım kümesini olayın kendisi belirler.', s,
 'Model, değişim hızı aynı kaldığı sürece işe yarar. Hız değişirse ya da olay biterse aynı kural kullanılamaz.',
 ornek(1, '60 L su bulunan depodan dakikada 4 L su boşalıyor. Kuralı yaz, deponun ne zaman boşalacağını bul.', ['f(t) = 60 − 4t', '60 − 4t = 0'], 't = 15 dakika'),
 ornek(2, 'Boyu 80 cm olan bir fidan yılda 35 cm uzuyor. 5 yıl sonraki boyu kaç cm olur?', ['f(t) = 80 + 35t', 'f(5) = 80 + 175'], '255 cm'),
 (('Şarjı %100 olan telefon saatte %8 şarj harcıyor. t saat sonraki şarj yüzdesi f(t) nedir?', '100 − 8t'), ('240 sayfalık kitabın her gün 30 sayfası okunuyor. Kalan sayfayı veren f(t) = 240 − 30t modelinin tanım kümesi hangi aralıktır?', '[0, 8]'), ('Bir kargonun ücreti 45 TL ve kilogram başına 12 TL’dir. 5 kg’lık paket kaç TL tutar?', '105')),
 ('Yukarıdaki mumun 10. saatteki boyu soruluyor.', '10, tanım kümesi [0, 8]’de değildir; mum bitmiştir.', 'f(10) = −6 cm', 'Model geçersiz')))

yaz_ozet(D, '9-sinif-dogrusal-fonksiyon-konu-ozeti', 'Doğrusal Fonksiyonlar', ['Doğrusal değişim', 'Kural', 'Öteleme ve yansıma', 'Sıfır ve işaret', 'Artan, azalan', 'Görüntü kümesi', 'Model'], B, sinav='9. Sınıf')
y = os.path.join(D, 'konu-ozeti.html'); h = open(y, encoding='utf-8').read()
h = h.replace('</style></head>', '.yan>div>span{text-align:center}.tb{font-size:13px}.tb td,.tb th{height:24px;padding:0 11px}.h .tb{margin:3px 0 5px}.yandan .formul{align-self:stretch}</style></head>'); open(y, 'w', encoding='utf-8').write(h)
