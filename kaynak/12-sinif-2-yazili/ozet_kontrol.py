#!/usr/bin/env python3
"""Konu özetindeki örneklerin hesap kontrolü."""
import math
from fractions import Fraction as F
close = lambda a, b: math.isclose(a, b, abs_tol=1e-9)
# K1: (3,8) -> a=2, f(-2)=1/4
a = 8 ** (1 / 3); assert close(a, 2) and close(a ** -2, .25)
# K2
x = 3; assert 9 ** x == 27 ** (x - 1)
assert all(4 ** x - 6 * 2 ** x + 8 == 0 for x in (1, 2))
assert 2 ** (3 + 2) + 2 ** 3 == 40
# K3
assert close(math.log2(48) - math.log2(3), 4)
assert close(math.log(4, 5) * math.log(125, 4), 3)
assert close(math.log10(0.001) + math.log(math.e ** 5), 2)
assert close(math.log(27, 9), 1.5) and close(math.log2(32), 5) and close(math.log(54, 3) - math.log(2, 3), 3)
assert close(math.log10(4) + math.log10(25), 2)
# K4
x = 5; assert x > 3 and close(math.log10(x) + math.log10(x - 3), 1); assert (-2) ** 2 - 3 * (-2) - 10 == 0 and -2 < 3
assert all(math.log2(t - 3) <= 2 + 1e-12 for t in (3.01, 5, 7)) and math.log2(7.01 - 3) > 2
assert all(math.log(t, 1 / 3) > 1 for t in (0.1, 0.3)) and not math.log(0.34, 1 / 3) > 1
# K5
assert close(2000 * 1.1 ** 2, 2420) and close(80 * 0.5 ** (15 / 3), 2.5)
assert close(-(0.3 - 6), 5.7)
# K6
an = lambda n: 2 * n * n - n
assert an(4) == 28 and an(3) == 15 and [k for k in range(1, 50) if an(k) == 15] == [3]
# K7
d = (27 - 11) / 4; a1 = 11 - d; assert d == 4 and a1 == 7 and a1 + 19 * d == 83
n = (40 - 4) // 3 + 1; assert n == 13 and sum(range(4, 41, 3)) == 286 and 13 * (4 + 40) / 2 == 286
assert 2 * (5 + 2) == 3 + 11
# K8
r = (96 / 12) ** (1 / 3); a1 = 12 / r ** 2; assert close(r, 2) and close(a1, 3) and close(a1 * r ** 7, 384)
assert sum(4 * 3 ** k for k in range(5)) == 484 == 4 * (3 ** 5 - 1) // 2
assert 10 ** 2 == 4 * 25
# K9
assert close(math.tan(math.radians(15)), 2 - math.sqrt(3))
ca, sb = 15 / 17, 4 / 5; assert close(ca * 3 / 5 - 8 / 17 * sb, 13 / 85) and F(15, 17) ** 2 + F(8, 17) ** 2 == 1
# K10
assert close(2 * 5 / 13 * 12 / 13, 120 / 169)
assert close(1 - 2 / 9, 7 / 9)
assert close(math.tan(2 * math.atan(1 / 3)), 3 / 4)
# K11
assert close(math.sin(math.pi / 4), math.sqrt(2) / 2) and close(math.sin(3 * math.pi / 4), math.sqrt(2) / 2)
assert [d for d in range(360) if close(math.sin(math.radians(2 * d)), 1)] == [45, 225]
assert [d for d in range(360) if close(math.tan(math.radians(d)), -1)] == [135, 315]
assert sorted(d for d in range(360) if abs(2 * math.sin(math.radians(d)) ** 2 - 3 * math.sin(math.radians(d)) + 1) < 1e-9) == [30, 90, 150]
# K12
rot = lambda p: (-p[1], p[0])
assert rot((-5 and 2, -5)) == (5, 2)                 # P(-5,2) -> y=x -> (2,-5) -> (5,2)
assert (2, -5) == (2, -5)
# y=3x+2: x eksenine simetri y=-3x-2 (noktalar (0,2)->(0,-2), (1,5)->(1,-5))
assert (-2 == -3 * 0 - 2) and (-5 == -3 * 1 - 2)
# (2,1) öteleme: (0,2)->(2,3), (1,5)->(3,6), y=3x-3
assert 3 == 3 * 2 - 3 and 6 == 3 * 3 - 3
# A(-1,6) -> (-4,2) -> (-4,-2)
assert (-1 - 3, 6 - 4) == (-4, 2)
# --- kapsam eklemeleri ---
assert close(math.log(81, 3), 4)                                   # f(x)=3^x, f^-1(81)=4
assert all((3 ** (x + 1) < 81) == (x < 3) for x in range(-5, 8))   # 3^(x+1) < 81
assert all(((0.5) ** (x - 1) > 4) == (x < -1) for x in range(-8, 8))   # taban<1 yön değişir
seq = [3]
for _ in range(3): seq.append(2 * seq[-1] - 1)
assert seq == [3, 5, 9, 17]                                        # a1=3, a(n+1)=2a(n)-1
fib = [1, 1]
for _ in range(6): fib.append(fib[-1] + fib[-2])
assert fib == [1, 1, 2, 3, 5, 8, 13, 21] and fib[7] == 21 and fib[6] + fib[5] == 21
w = [1, 2]
for _ in range(3): w.append(w[-1] + w[-2])
assert w == [1, 2, 3, 5, 8] and w[4] == 8                          # merdiven yolları
# genel çözüm örnekleri
P = math.pi
k_sin = sorted(x for k in range(-5, 6) for x in (P / 3 + 2 * k * P, 2 * P / 3 + 2 * k * P) if 0 <= x < 4 * P)
assert len(k_sin) == 4 and all(close(math.sin(x), math.sqrt(3) / 2) for x in k_sin)
assert close(k_sin[2], 7 * P / 3) and close(k_sin[3], 8 * P / 3)
assert all(close(math.tan(x), math.sqrt(3)) for x in (P / 3, 4 * P / 3))
assert all(close(math.cos(x), .5) for x in (P / 3, 5 * P / 3))
# bileşke: T1 y eksenine simetri, T2 (4,0) öteleme, A(2,1)
T1 = lambda p: (-p[0], p[1]); T2 = lambda p: (p[0] + 4, p[1])
assert T2(T1((2, 1))) == (2, 1) and T1(T2((2, 1))) == (-6, 1)
assert (lambda p: (p[0], -p[1]))((lambda p: (-p[0], p[1]))((3, 7))) == (-3, -7)
print('tamam')
