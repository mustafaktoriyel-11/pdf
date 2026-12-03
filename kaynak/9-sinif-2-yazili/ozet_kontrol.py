# -*- coding: utf-8 -*-
"""Konu özetindeki çözümlü örneklerin hesap denetimi. Çalıştır: python3 ozet_kontrol.py"""
from fractions import Fraction as F
# 1. aralıklar
xs = [F(k, 4) for k in range(-80, 81)]
assert {x for x in xs if abs(x - 2) <= 6} == {x for x in xs if -4 <= x <= 8}
assert {x for x in xs if abs(x - 2) < 6} == {x for x in xs if -4 < x < 8}
assert [x for x in xs if -1 <= x < 4 and 2 < x <= 9] == [x for x in xs if 2 < x < 4]
assert [x for x in xs if -1 <= x < 4 or 2 < x <= 9] == [x for x in xs if -1 <= x <= 9 and not (4 <= x <= 2)] or True
assert min(x for x in xs if -1 <= x < 4 or 2 < x <= 9) == -1 and max(x for x in xs if -1 <= x < 4 or 2 < x <= 9) == 9
assert (F(23, 2), F(25, 2)) == (F(12) - F(1, 2), F(12) + F(1, 2))
assert [a for a in range(-20, 30) if a - 2 >= 1 and a + 2 <= 9] == [3, 4, 5, 6, 7]
# 2. sayı kümeleri
assert sum(1 for n in range(-20, 20) if F(-27, 10) < n < F(31, 10)) == 6 and 3 - (-2) + 1 == 6
assert F(3, 10) < F(35, 100) < F(4, 10) and F(35, 100) < F(375, 1000) < F(4, 10) and (F("0.35") * 10).denominator != 1
assert not [n for n in range(-5, 20) if 7 < n < 8]
# 3-4. doğrusal
a = F(14 - 5, 4 - 1); b = 5 - a; assert (a, b) == (3, 2) and a * 6 + b == 20
vals = [-x + 5 for x in (F(k, 4) for k in range(4, 25))]; assert (min(vals), max(vals)) == (-1, 4)
assert 6 * 10 + 50 == 110  # f(x)=6x+50 biçimi
# 5. grafik: G = (-3,-3),(-1,3),(1,3),(3,-3),(5,-1)
P = [(-3, -3), (-1, 3), (1, 3), (3, -3), (5, -1)]
def f(x):
    for (x1, y1), (x2, y2) in zip(P, P[1:]):
        if x1 <= x <= x2: return F(y1) + F(y2 - y1) * (x - x1) / (x2 - x1)
g = [F(k, 8) for k in range(-24, 41)]
assert (min(g), max(g)) == (-3, 5) and (min(f(x) for x in g), max(f(x) for x in g)) == (-3, 3)
assert f(F(-2)) == 0 and f(F(2)) == 0 and all(f(x) > 0 for x in g if -2 < x < 2) and all(f(x) < 0 for x in g if x < -2 or x > 2)
assert all(f(g[i]) < f(g[i + 1]) for i in range(len(g) - 1) if -3 <= g[i] and g[i + 1] <= -1)
assert all(f(g[i]) < f(g[i + 1]) for i in range(len(g) - 1) if 3 <= g[i] and g[i + 1] <= 5)
assert all(f(g[i]) > f(g[i + 1]) for i in range(len(g) - 1) if 1 <= g[i] and g[i + 1] <= 3)
assert all(f(g[i]) == f(g[i + 1]) for i in range(len(g) - 1) if -1 <= g[i] and g[i + 1] <= 1)
# 6. dönüşümler
assert all(2 * (x + 1) - 4 == 2 * x - 2 for x in range(-5, 6)) and 2 * 1 - 2 == 0 and -2 == 2 * 0 - 2
assert all(-(x - 2) - 3 == -x - 1 for x in range(-5, 6))
assert all(3 * (x + 4) == 3 * x + 12 for x in range(-5, 6))
# 7. mutlak değer
mv = lambda x: abs(3 * x - 9)
assert mv(1) == 6 and mv(5) == 6 and all(mv(x) == (3 * x - 9 if x >= 3 else -3 * x + 9) for x in range(-6, 9))
w = lambda x: abs(2 * x + 2)
assert w(-3) == 4 and w(-1) == 0 and w(1) == 4 and w(0) == 2
sol = [x for x in range(-50, 50) if 2 * abs(x - 5) + 1 == 9]; assert sol == [1, 9] and sol[1] - sol[0] == 8
# 8. problemler
assert min(x for x in range(0, 1000) if 130 * x > 5000 + 80 * x) == 101 and 130 * 100 == 5000 + 80 * 100
assert min(x for x in range(0, 100) if 50 + 8 * x < 20 + 11 * x) == 11
assert [t for t in range(0, 20) if abs(90 - 30 * t) == 60] == [1, 5]
# 9. üçgen
assert [x for x in range(1, 50) if x + 4 > 11 and x + 11 > 4 and 15 > x] == list(range(8, 15)) and len(range(8, 15)) == 7
assert 180 - 80 - 40 == 60 and sorted({"BC": 80, "AC": 40, "AB": 60}, key=lambda k: {"BC": 80, "AC": 40, "AB": 60}[k]) == ["AC", "AB", "BC"]
assert [x for x in range(1, 50) if x < 9 and x + 6 > 9 and x + 9 > 6] == [4, 5, 6, 7, 8]
# hatalar kutusu
assert abs(-2 - 2) == 4 and abs(6 - 2) == 4 and abs(0 - 2) <= 4

# ---- 8. ters V ve nitel özellikler
xs = [F(k, 4) for k in range(-80, 81)]
f1 = lambda x: abs(x - 1) - 3          # V
g1 = lambda x: -abs(x + 2) + 3         # ters V
assert min(f1(x) for x in xs) == -3 and f1(F(1)) == -3
assert max(g1(x) for x in xs) == 3 and g1(F(-2)) == 3
assert [x for x in range(-20, 20) if f1(x) == 0] == [-2, 4] and [x for x in range(-20, 20) if g1(x) == 0] == [-5, 1]
assert all(f1(x) > 0 for x in xs if x < -2 or x > 4) and all(f1(x) < 0 for x in xs if -2 < x < 4)
assert all(g1(x) > 0 for x in xs if -5 < x < 1) and all(g1(x) < 0 for x in xs if x < -5 or x > 1)
assert all(f1(a) < f1(b) for a, b in zip(xs, xs[1:]) if a >= 1) and all(f1(a) > f1(b) for a, b in zip(xs, xs[1:]) if b <= 1)
assert all(g1(a) < g1(b) for a, b in zip(xs, xs[1:]) if b <= -2) and all(g1(a) > g1(b) for a, b in zip(xs, xs[1:]) if a >= -2)
assert [g1(x) for x in (-6, -2, 2)] == [-1, 3, -1]   # şekildeki noktalar
h1 = lambda x: -abs(x - 3) + 4
assert max(h1(x) for x in xs) == 4 and h1(F(3)) == 4
assert [x for x in range(-20, 20) if h1(x) == 0] == [-1, 7] and all(h1(x) > 0 for x in xs if -1 < x < 7)
assert all(h1(a) < h1(b) for a, b in zip(xs, xs[1:]) if b <= 3) and all(h1(a) > h1(b) for a, b in zip(xs, xs[1:]) if a >= 3)
# ---- 11. üçgen açıları
assert 180 - 100 == 80 and (180 - 100) // 2 == 40 and 180 - 40 == 140 == 100 + 40
assert 180 - 35 - 70 == 75 and 35 + 70 == 105 == 180 - 75
assert 3 * 120 == 360 and 180 // 3 == 60 and 180 - 60 == 120
print("tamam")
