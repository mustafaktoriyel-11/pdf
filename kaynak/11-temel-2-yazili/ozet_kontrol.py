#!/usr/bin/env python3
"""Konu özetindeki çözümlü örneklerin hesaplarını Python ile kontrol eder, sonuçların konu-ozeti.html'de yazıldığını ve
özet örneklerinin test sorularıyla AYNI sayıları kullanmadığını doğrular.   Kullanım: python3 ozet_kontrol.py   (sonuç: tamam)"""
import math, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
raw = open(os.path.join(HERE, 'konu-ozeti.html'), encoding='utf-8').read()
html = re.sub(r'<span class="frac"><span>(.*?)</span><span>(.*?)</span></span>', r'\1/\2', raw)
html = re.sub(r'<[^>]+>', '', html)
def var(s): assert s in html, 'özette yok: ' + s
def yakin(a, b): assert abs(a - b) < 1e-9, (a, b)

# 1. Doğru orantı tekrarı
a = 12 / 4; yakin(a, 3); yakin(a * 7, 21); var('= 3'); var('f(7) = 21')
# 2. Ters orantı tablosu
xs, ys = [3, 4, 6], [24, 18, 12]; assert len({x * y for x, y in zip(xs, ys)}) == 1; k = 72; yakin(k / 9, 8)
var('= 72 = k'); var('y = 8')
# 3. Yol-hız-süre
assert 40 * 3 == 60 * 2 == 120; yakin(120 / 80, 1.5); var('= 1,5 saat')
# 4. g(x)=6/x grafiği: (2,3), (6,1)
assert 2 * 3 == 6 * 1 == 6; var('(2, 3)'); var('(6, 1)')
# 5. f(x)=x, g(x)=16/x
x = 4; yakin(x, 16 / x); assert all((16 / t > t) == (t < 4) for t in [i / 10 for i in range(1, 100) if i != 40]); var('A(4, 4)'); var('(0, 4)')
# 6. En az / en çok
assert min(x for x in range(1, 100) if 48 / x <= 6) == 8; var('x ≥ 8')
assert max(x for x in range(1, 100) if 60 / x >= 5) == 12; var('x ≤ 12')
# 8. Dörtgen açıları
yakin(360 - (70 + 95 + 110), 85); var('= 85°'); assert [36 * i for i in (1, 2, 3, 4)] == [36, 72, 108, 144] and sum([36, 72, 108, 144]) == 360
# 10. Paralelkenar, eşkenar dörtgen
yakin((180 - 50) / 2, 65); yakin(65 + 50, 115); var('x = 65°'); var('115°')
yakin(math.hypot(8, 15), 17); yakin(4 * 17, 68); yakin(16 * 30 / 2, 240); yakin(9 * 5, 45)
var('= 17 cm'); var('= 68 cm'); var('= 240 cm²'); var('45 cm²')

# --- Özet örnekleri test sorularıyla aynı sayıları kullanmamalı ---
test = open(os.path.join(HERE, 'test.html'), encoding='utf-8').read()
tq = re.sub(r'<svg.*?</svg>', ' ', test, flags=re.S)
tq = re.sub(r'<span class="frac"><span>(.*?)</span><span>(.*?)</span></span>', r'\1/\2', tq)
tq = re.sub(r'<[^>]+>', ' ', tq)
tq = tq.split('Cevap Anahtarı ve Kısa Çözümler')[0]
# Özet örneklerindeki (ornek kutusu) sayı kümeleri ile soru metinlerinin "veri" sayılarını karşılaştır: ayırt edici kombinasyonlar
yasak = ['4·20', '4, 5, a', '(3, 4)', '(6, 2)', '27/x', '32/x', '180/x', '300/v', '−8/x', '(3, 9)', '24 cm ve 18 cm', '(4x − 20)']
for y in yasak: assert y not in html, 'özet, test verisini kullanıyor: ' + y
print('tamam')
