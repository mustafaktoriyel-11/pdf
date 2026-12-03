#!/usr/bin/env python3
"""Konu özetindeki çözümlü örneklerin hesaplarını Python ile kontrol eder ve sonuçların konu-ozeti.html'de yazıldığını doğrular.
Kullanım: python3 ozet_kontrol.py   (sonuç: tamam)"""
import math, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
html = re.sub(r'<[^>]+>', '', open(os.path.join(HERE, 'konu-ozeti.html'), encoding='utf-8').read())
def var(s): assert s in html, 'özette yok: ' + s
def yakin(a, b): assert abs(a - b) < 1e-9, (a, b)

# 1. Çokgenler: yedigen
yakin((7 - 2) * 180, 900); yakin(7 * (7 - 3) / 2, 14)
n = 1980 // 180 + 2; yakin(n, 13); assert (n - 2) * 180 == 1980
var('900°'); var('= 14'); var('n = 13')
# 2. Düzgün çokgen: iç açı 156
d = 180 - 156; n = 360 / d; yakin(n, 15); assert (n - 2) * 180 / n == 156
var('24°'); var('15 kenarlı')
yakin(3 * 120, 360); yakin((6 - 2) * 180 / 6, 120)
# 4. Paralelkenar: ardışık açı farkı 40; açıortay
x = (180 - 40) / 2; yakin(x, 70); yakin(x + 40, 110)
AD, DC = 7, 12; DE = AD; yakin(DC - DE, 5)
var('x = 70°'); var('110°'); var('|EC| = 12 − 7 = 5')
# 5. Eşkenar dörtgen: kenar 10, köşegen 16
y = math.sqrt(10 ** 2 - 8 ** 2); yakin(y, 6); yakin(2 * y, 12); yakin(16 * 12 / 2, 96)
var('96 cm²'); var('köşegen 12 cm')
# 6. Kare / dikdörtgen
yakin(10 ** 2 / 2, 50); yakin(math.sqrt(50), 5 * math.sqrt(2)); yakin(math.hypot(6, 8), 10)
var('50 cm²'); var('5√2 cm'); var('= 10 cm')
# 7. İkizkenar yamuk 14, 8, bacak 5
dy = (14 - 8) / 2; h = math.sqrt(25 - dy ** 2); yakin(dy, 3); yakin(h, 4); yakin((14 + 8) / 2 * h, 44)
# koordinatla doğrula (şekil: A(0,0) B(14,0) C(11,4) D(3,4))
A, B, C, D = (0, 0), (14, 0), (11, 4), (3, 4)
yakin(math.dist(A, D), 5); yakin(math.dist(B, C), 5); yakin(math.dist(D, C), 8); yakin(math.dist(A, B), 14)
var('= 44')
# 8. Deltoit köşegenler 12 ve 9; |BE|=6, |AE|=3
yakin(12 * 9 / 2, 54); yakin(math.hypot(6, 3), 3 * math.sqrt(5))
A, B, C, D = (-3, 0), (0, 6), (6, 0), (0, -6)
yakin(math.dist(A, C), 9); yakin(math.dist(B, D), 12); yakin(math.dist(A, B), math.dist(A, D)); yakin(math.dist(C, B), math.dist(C, D))
var('alan 12·9/2 = 54'); var('3√5')
# 9. Köşegenle alan: 8, 10, 150°
yakin(0.5 * 8 * 10 * math.sin(math.radians(150)), 20); var('= 20')
# 10. Veri örneği: araç yaşı / fiyat -> negatif, çok güçlü
xs = [1, 3, 5, 7, 9]; ys = [90, 74, 58, 45, 30]
mx, my = sum(xs) / 5, sum(ys) / 5
r = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
assert r < -0.99, r
# 11. |-0,6| > |0,35|
assert abs(-0.6) > abs(0.35)
# 12. Radyan/derece, esas ölçü
yakin(300 * math.pi / 180, 5 * math.pi / 3); yakin(7 * math.pi / 6 * 180 / math.pi, 210)
assert 1110 % 360 == 30 and (-100) % 360 == 260; yakin(1110 - 3 * 360, 30)
var('5π/3'); var('210°'); var('260°')
# 13. cos x = -5/13, III. bölge
c = -5 / 13; s = -math.sqrt(1 - c * c); yakin(s, -12 / 13); yakin(s / c, 12 / 5)
assert math.pi < math.atan2(s, c) % (2 * math.pi) < 3 * math.pi / 2
yakin(math.sin(math.radians(210)), -0.5); yakin(math.cos(math.radians(135)), -math.sqrt(2) / 2)
var('12/5')
# 14. y = 2 sin 3x - 1
f = lambda t: 2 * math.sin(3 * t) - 1
xs_ = [i * 2 * math.pi / 30000 for i in range(30001)]
yakin(round(max(map(f, xs_)), 6), 1); yakin(round(min(map(f, xs_)), 6), -3); yakin(f(0.0), f(2 * math.pi / 3))
var('2π/3')
print('tamam')
