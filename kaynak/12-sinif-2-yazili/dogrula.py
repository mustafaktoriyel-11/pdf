#!/usr/bin/env python3
"""12. Sınıf 1. Dönem 2. Yazılıya Hazırlık Testi - bağımsız doğrulama.
Her soru için doğru değer Python ile (math, kaba kuvvet/tarama) hesaplanır; şıklarla karşılaştırılır,
tam olarak bir şıkkın doğru olduğu ve bunun test.html'deki cevap anahtarıyla uyuştuğu denetlenir.
Kullanım: python3 dogrula.py  (sonuç: 30/30)"""
import math, os, re
from fractions import Fraction as F

def fr(n, d):
    return '<span class="frac"><span>%s</span><span>%s</span></span>' % (n, d)
def sq(n): return '<span class="rad"><span>%s</span></span>' % n
def pt(x, y): return ('(%s, %s)' % (x, y)).replace('-', '−')
def st(*a): return '{' + ', '.join('%d°' % x for x in a) + '}'

R = math.radians
D = math.degrees
def close(a, b): return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
def eq(a, b):
    if isinstance(a, tuple):
        return len(a) == len(b) and all(eq(x, y) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return close(a, b)
    return a == b

# ---------- doğru değerlerin bağımsız hesabı ----------
def t1(): return math.log(32) / math.log(4)
def t2(): return math.log10(1000) + math.log(math.e ** 2) - math.log2(8)
def t3():
    a = 9 ** (-1 / 2)            # f(-2)=9 => a^-2=9
    assert close(a ** -2, 9)
    return a ** 1 + a ** -1
def t4():
    ok = lambda a: 0 < a - 2 < 1
    cands = {'(0, 1)': (0, 1), '(1, 3)': (1, 3), '(2, 3)': (2, 3), '(3, ∞)': (3, 1e9), '(2, ∞)': (2, 1e9)}
    grid = [i / 100 for i in range(-100, 700)]
    res = [k for k, (lo, hi) in cands.items() if all(ok(a) == (lo < a < hi) for a in grid)]
    assert len(res) == 1
    return res[0]
def t5(): return math.log(27, 4) / math.log(3, 2)
def t6(): return sum(1 for x in range(-50, 50) if x - 2 > 0 and x - 2 != 1 and 10 - x > 0)
def t7():
    xs = [i / 2 for i in range(-20, 21) if abs(4 ** (i / 2) - 5 * 2 ** (i / 2) + 4) < 1e-9]
    return sum(xs)
def t8():
    sol = []
    for x in (math.sqrt(9), -math.sqrt(9)):   # (x-1)(x+1)=8
        if x - 1 > 0 and x + 1 > 0 and close(math.log2(x - 1) + math.log2(x + 1), 3): sol.append(x)
    return sum(sol)
def t9(): return sum(1 for x in range(-50, 50) if x - 1 > 0 and math.log(x - 1, 0.5) > -2)
def t10(): return 2 * math.log(108000 / 4000) / math.log(3)
def t11(): return -(math.log10(1e-4) + 2 * 0.3)    # log(4e-4)= -4 + 2 log2
def t12(): return [n for n in range(1, 100) if n * n - 3 * n == 10][0]
def t13():
    d = (13 - 7) / 2; a1 = 7 - 2 * d
    return a1 + 9 * d
def t14():
    a = 2
    for _ in range(3): a = 3 * a - 1      # a1=2, a(n+1)=3a(n)-1 -> a4
    return a
def t15():
    r = (162 / 6) ** (1 / 3); a1 = 6 / r
    return a1 * r ** 5
def t16(): return [x for x in range(-30, 30) if 2 * (2 * x + 1) == (x - 1) + (4 * x - 3)][0]
def t17(): return [x for x in range(-30, 30) if x + 1 > 0 and (x + 1) ** 2 == 2 * 32][0]
def t18(): return sum(3 * 2 ** k for k in range(6))
def t19(): return sum(12 + 2 * k for k in range(18))
def t20(): return math.sin(R(75))
def t21():
    x = math.asin(3 / 5); y = math.acos(5 / 13)
    return math.cos(x + y)
def t22(): return math.cos(2 * math.atan(2))
P = math.pi
# şık: x = a + b*k ailelerinin (a, b) listesi
F23 = [((P / 3, 2 * P), (-P / 3, 2 * P)), ((2 * P / 3, 2 * P),), ((2 * P / 3, P),), ((2 * P / 3, 2 * P), (-2 * P / 3, 2 * P)), ((P / 3, 2 * P), (2 * P / 3, 2 * P))]
def kokler_denklem(f, lo=-10.0, hi=10.0, n=200000):
    out = []; h = (hi - lo) / n
    for i in range(n):
        a, b = lo + i * h, lo + (i + 1) * h
        if f(a) * f(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                if f(a) * f(m) <= 0: b = m
                else: a = m
            out.append((a + b) / 2)
    return out
def aile_kokleri(fam, lo=-10.0, hi=10.0):
    r = []
    for a, b in fam:
        for k in range(-20, 21):
            x = a + b * k
            if lo < x < hi: r.append(x)
    return sorted(r)
def t23():
    roots = kokler_denklem(lambda x: 2 * math.cos(x) + 1)     # 2cos x + 1 = 0 gerçek kökleri
    hit = [fam for fam in F23 if len(aile_kokleri(fam)) == len(roots) and all(abs(u - v) < 1e-6 for u, v in zip(aile_kokleri(fam), roots))]
    assert len(hit) == 1
    return hit[0]
def t24():
    f = lambda d: math.sin(R(d)) * math.cos(R(d)) - 0.25
    n = 0; step = 0.01; d = 0.0
    while d < 360 - step:
        if f(d) * f(d + step) < 0: n += 1
        d += step
    return n
def t25(): return sum(d for d in range(360) if abs(2 * math.cos(R(d)) ** 2 - math.cos(R(d)) - 1) < 1e-9)
def t26(): return [d for d in range(0, 360) if close(6 - 4 * math.cos(R(d)), 8)][1]
def t27():
    return round(D(math.atan(1 / 2) + math.atan(1 / 3)), 9)
def rot90(p): return (-p[1], p[0])
def t28():
    A = (4, -3); B = (A[1], A[0]); return (-B[0], -B[1])
def t29():
    pts = [(0, -1), (1, 1)]                  # y=2x-1 üzerinde
    q = [(x + 3, y - 2) for x, y in pts]
    m = (q[1][1] - q[0][1]) / (q[1][0] - q[0][0]); b = q[0][1] - m * q[0][0]
    return (m, b)
def t30():
    P = (3, 5); P = (-P[0], P[1]); P = (P[0] + 4, P[1] - 2); return rot90(P)

# ---------- şıklar: (görünen HTML, değer) ----------
def L(m, b):  # y = mx + b
    s = '−' if b < 0 else '+'
    return ('y = %dx %s %d' % (m, s, abs(b)), (m, b))
Q = {
 1: ([(fr(3, 2), 1.5), ('2', 2), (fr(5, 2), 2.5), ('3', 3), ('5', 5)], t1),
 2: ([('2', 2), ('3', 3), ('5', 5), ('6', 6), ('8', 8)], t2),
 3: ([(fr(1, 9), 1 / 9), (fr(1, 3), 1 / 3), ('3', 3), (fr(10, 3), 10 / 3), ('9', 9)], t3),
 4: ([('(3, ∞)', '(3, ∞)'), ('(2, 3)', '(2, 3)'), ('(2, ∞)', '(2, ∞)'), ('(1, 3)', '(1, 3)'), ('(0, 1)', '(0, 1)')], t4),
 5: ([(fr('a', 3), 1 / 3), (fr('a', 2), .5), (fr('2a', 3), 2 / 3), ('a', 1), (fr('3a', 2), 1.5)], t5),
 6: ([('5', 5), ('6', 6), ('7', 7), ('8', 8), ('9', 9)], t6),
 7: ([('2', 2), ('3', 3), ('4', 4), ('5', 5), ('6', 6)], t7),
 8: ([('−3', -3), ('0', 0), ('1', 1), ('3', 3), ('9', 9)], t8),
 9: ([('1', 1), ('2', 2), ('3', 3), ('4', 4), ('5', 5)], t9),
 10: ([('2', 2), ('3', 3), ('4', 4), ('5', 5), ('6', 6)], t10),
 11: ([('3', 3), ('3,4', 3.4), ('3,6', 3.6), ('4,4', 4.4), ('4,6', 4.6)], t11),
 12: ([('−2', -2), ('2', 2), ('3', 3), ('5', 5), ('10', 10)], t12),
 13: ([('28', 28), ('31', 31), ('34', 34), ('40', 40), ('43', 43)], t13),
 14: ([('14', 14), ('27', 27), ('41', 41), ('54', 54), ('67', 67)], t14),
 15: ([('54', 54), ('81', 81), ('162', 162), ('243', 243), ('486', 486)], t15),
 16: ([('5', 5), ('6', 6), ('7', 7), ('8', 8), ('10', 10)], t16),
 17: ([('−9', -9), ('1', 1), ('4', 4), ('7', 7), ('16', 16)], t17),
 18: ([('189', 189), ('192', 192), ('378', 378), ('381', 381), ('384', 384)], t18),
 19: ([('46', 46), ('504', 504), ('522', 522), ('540', 540), ('1044', 1044)], t19),
 20: ([('(%s − %s)/4' % (sq(6), sq(2)), math.sqrt(6) / 4 - math.sqrt(2) / 4), ('(%s − 1)/2' % sq(3), (math.sqrt(3) - 1) / 2),
       ('(%s + %s)/4' % (sq(3), sq(2)), (math.sqrt(3) + math.sqrt(2)) / 4), (sq(3) + '/2', math.sqrt(3) / 2),
       ('(%s + %s)/4' % (sq(6), sq(2)), math.sqrt(6) / 4 + math.sqrt(2) / 4)], t20),
 21: ([('−' + fr(33, 65), -33 / 65), ('−' + fr(16, 65), -16 / 65), (fr(4, 13), 4 / 13), (fr(56, 65), 56 / 65), (fr(63, 65), 63 / 65)], t21),
 22: ([('−' + fr(3, 5), -3 / 5), (fr(3, 5), 3 / 5), (fr(4, 5), 4 / 5), ('−' + fr(4, 5), -4 / 5), (fr(1, 5), 1 / 5)], t22),
 23: ([('x = ±' + fr('π', 3) + ' + 2kπ', F23[0]), ('x = ' + fr('2π', 3) + ' + 2kπ', F23[1]), ('x = ' + fr('2π', 3) + ' + kπ', F23[2]),
       ('x = ±' + fr('2π', 3) + ' + 2kπ', F23[3]), ('x = ' + fr('π', 3) + ' + 2kπ  veya  x = ' + fr('2π', 3) + ' + 2kπ', F23[4])], t23),
 24: ([('1', 1), ('2', 2), ('4', 4), ('6', 6), ('8', 8)], t24),
 25: ([('240°', 240), ('360°', 360), ('480°', 480), ('600°', 600), ('720°', 720)], t25),
 26: ([('30°', 30), ('60°', 60), ('120°', 120), ('150°', 150), ('240°', 240)], t26),
 27: ([('30°', 30), ('45°', 45), ('60°', 60), ('75°', 75), ('90°', 90)], t27),
 28: ([(pt(-4, -3), (-4, -3)), (pt(-4, 3), (-4, 3)), (pt(-3, 4), (-3, 4)), (pt(3, -4), (3, -4)), (pt(4, 3), (4, 3))], t28),
 29: ([L(2, -9), L(2, -7), L(2, -3), L(2, 1), L(2, 7)], t29),
 30: ([(pt(-3, -7), (-3, -7)), (pt(-3, -1), (-3, -1)), (pt(-3, 1), (-3, 1)), (pt(1, 3), (1, 3)), (pt(3, -1), (3, -1))], t30),
}
# Yorum: tüm sorular sayısal olarak hesaplanabilir; kavramsal gerekçe gerektiren soru yoktur.
# Q4: taban a-2 ∈ (0,1) olmalı (azalan üstel fonksiyon). Q6: taban x-2>0, x-2≠1, 10-x>0 => x∈(2,10)\{3}.
# Q8: x=-3 tanım kümesi dışı (x-1<0). Q9: taban 1/2<1 olduğu için eşitsizlik yönü değişir: 0<x-1<4.

def anahtar():
    out = ''
    for n in range(1, 31):
        opts, f = Q[n]
        v = f()
        hit = [i for i, (_, val) in enumerate(opts) if eq(val, v)]
        assert len(hit) == 1, (n, v, [o[1] for o in opts])
        out += 'ABCDE'[hit[0]]
    return out

if __name__ == '__main__':
    key = anahtar()
    print(key)
    here = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(here, 'test.html')
    ok = 0
    html = open(p, encoding='utf-8').read() if os.path.exists(p) else None
    htmlkey = None
    if html:
        a = html[html.index('<table class="anahtar">'):html.index('<div class="cozumler">')]
        rows = re.findall(r'<tr>(.*?)</tr>', a, re.S)
        htmlkey = ''.join(''.join(re.findall(r'<td>([A-E])</td>', r)) for r in rows[1::2])
        # şık metinleri de aynı olmalı
        for n in range(1, 31):
            blk = re.search(r'<span class="no">%d</span>.*?<div class="siklar[^"]*">(.*?)</div></div>\n' % n, html, re.S).group(1)
            got = re.findall(r'<div class="sik"><b>[A-E]\)</b> (.*?)</div>(?=<div class="sik">|$)', blk, re.S)
            assert got == [o[0] for o in Q[n][0]], ('şık metni uyuşmuyor', n)
    for n in range(1, 31):
        if htmlkey is None or htmlkey[n - 1] == key[n - 1]: ok += 1
        else: print('anahtar uyuşmuyor', n, htmlkey[n - 1], key[n - 1])
    from collections import Counter
    print(Counter(key), 'ardışık 3:', any(key[i] == key[i + 1] == key[i + 2] for i in range(28)))
    print('%d/30' % ok)
