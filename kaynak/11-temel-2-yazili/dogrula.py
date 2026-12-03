#!/usr/bin/env python3
"""11. Sınıf Temel Matematik 1. Dönem 2. Yazılıya Hazırlık Testi - bağımsız doğrulama.
test.html'deki şıkları ve cevap anahtarını okur; her sorunun doğru şıkkını Python ile hesaplar, anahtarla karşılaştırır,
diğer dört şıkkın YANLIŞ olduğunu denetler. Grafik sorularında SVG'deki eğri/nokta koordinatlarını ölçekten geri okuyup
soru metnindeki fonksiyonla karşılaştırır.   Kullanım: python3 dogrula.py   (sonuç: 10/10)"""
import re, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(HERE, 'test.html'), encoding='utf-8').read()
N = 10
BLK = {int(n): b for n, b in re.findall(r'<div class="soru" id="q(\d+)">(.*?)<!--/q\1-->', html, re.S)}
assert sorted(BLK) == list(range(1, N + 1))

def clean(s):
    s = re.sub(r'<span class="frac"><span>(.*?)</span><span>(.*?)</span></span>', r'(\1)/(\2)', s)
    s = re.sub(r'<[^>]+>', '', s)
    return s.replace('&lt;', '<').replace('&gt;', '>').strip()

OPTS = {}
for n, b in BLK.items():
    o = re.findall(r'<div class="sik"><b>[A-E]\)</b> (.*?)</div>', b, re.S)
    assert len(o) == 5, n
    OPTS[n] = [clean(t) for t in o]
ak = html[html.index('<table class="anahtar">'):html.index('<div class="cozumler">')]
rows = re.findall(r'<tr>(.*?)</tr>', ak, re.S)
KEY = dict(zip(map(int, re.findall(r'<th>(\d+)</th>', rows[0])), re.findall(r'<td>([A-E])</td>', rows[1])))
assert len(KEY) == N

def num(s): return float(s.replace('−', '-').replace(',', '.'))
def eq(o, v): return [abs(num(s) - v) < 1e-9 for s in o]
def metin(n): return clean(BLK[n])
def ara(n, pat): 
    m = re.search(pat, metin(n)); assert m, (n, pat); return m

# ---- SVG'den eğri okuma: tik etiketlerinden ölçek çıkar, çokçizgileri gerçek koordinata çevir ----
def svg_oku(n):
    b = BLK[n]
    xt = [(float(re.sub('−', '-', l)), float(x)) for x, l in re.findall(r'<line x1="([\d.]+)" y1="[\d.]+" x2="\1" y2="[\d.]+" stroke="#111"/><text x="[\d.]+" y="[\d.]+" text-anchor="middle"[^>]*>([^<]+)</text>', b)]
    yt = [(float(re.sub('−', '-', l)), float(y)) for y, l in re.findall(r'<line x1="[\d.]+" y1="([\d.]+)" x2="[\d.]+" y2="\1" stroke="#111"/><text x="[\d.]+" y="[\d.]+" text-anchor="end"[^>]*>([^<]+)</text>', b)]
    (v1, p1), (v2, p2) = xt[0], xt[-1]; sx = (p2 - p1) / (v2 - v1); X = lambda p: v1 + (p - p1) / sx
    (w1, q1), (w2, q2) = yt[0], yt[-1]; sy = (q2 - q1) / (w2 - w1); Y = lambda p: w1 + (p - q1) / sy
    pls = []
    for pts in re.findall(r'<polyline points="([^"]+)"', b):
        pls.append([(X(float(a)), Y(float(c))) for a, c in (t.split(',') for t in pts.split())])
    dots = [(X(float(a)), Y(float(c))) for a, c in re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="2.6" fill="#c45e07"/>', b)]
    return pls, dots

def egri_uyar(pls, f, tol=0.12):
    for pl in pls:
        for x, y in pl: assert abs(f(x) - y) < tol * max(1, abs(y)) + 0.05, (x, y, f(x))

CHECK = {}
def chk(n):
    def d(f): CHECK[n] = f; return f
    return d

@chk(1)
def _(o):
    pls, dots = svg_oku(1)
    assert len(dots) == 1 and abs(dots[0][0] - 2) < 0.05 and abs(dots[0][1] - 5) < 0.05, dots
    a = round(dots[0][1]) / round(dots[0][0])
    egri_uyar(pls, lambda x: a * x)
    assert '(2, 5)' in html
    return eq(o, a * 10)
@chk(2)
def _(o):
    m = ara(2, r'x\s*4\s*5\s*a\s*y\s*20\s*b\s*8')
    k = 4 * 20; b = k / 5; a = k / 8
    assert a * 8 == b * 5 == k == 80
    return eq(o, a + b)
@chk(3)
def _(o):
    pls, dots = svg_oku(3)
    assert len(dots) == 2 and any(abs(x - 3) < 0.05 and abs(y - 4) < 0.05 for x, y in dots) and any(abs(x - 6) < 0.05 and abs(y - 2) < 0.05 for x, y in dots), dots
    pts = [(3, 4), (6, 2)]
    assert 'A(3, 4)' in metin(3) and 'B(6, 2)' in metin(3)
    k = pts[0][0] * pts[0][1]; assert k == pts[1][0] * pts[1][1] == 12
    egri_uyar(pls, lambda x: k / x)
    res = []
    for s in o:
        e = s.replace('g(x) =', '').strip()
        e = re.sub(r'(\d)x', r'\1*x', e).replace('−', '-')
        ok = all(abs(eval(e, {'x': x}) - y) < 1e-9 for x, y in pts)
        res.append(ok)
    return res
@chk(4)
def _(o):
    g = lambda x: -8 / x
    xs = [i / 10 for i in range(1, 400)]
    artan = all(g(a) < g(b) for a, b in zip(xs, xs[1:])); azalan = all(g(a) > g(b) for a, b in zip(xs, xs[1:]))
    assert artan and not azalan
    pred = {
        'azalandır': azalan, 'artandır': artan,
        'I. bölge': all(g(x) > 0 for x in xs),          # I. bölge: x>0 ve y>0
        'g(x) > 0': all(g(x) > 0 for x in xs),
        'g(0) = 0': False,                                # x = 0'da tanımsız (0'a bölme)
    }
    res = []
    for s in o:
        keys = [k for k in pred if k in s]; assert len(keys) == 1, (s, keys)
        res.append(pred[keys[0]])
    return res
@chk(5)
def _(o):
    t = lambda v: 300 / v
    assert 'ortalama hız' in metin(5) and '(300)/(v)' in metin(5)
    return eq(o, (t(75) - t(100)) * 60)
@chk(6)
def _(o):
    f = lambda x: 3 * x; g = lambda x: 27 / x
    assert abs(f(3) - 9) < 1e-9 and abs(g(3) - 9) < 1e-9 and 'A(3, 9)' in html
    pls, dots = svg_oku(6)
    assert len(pls) == 2 and len(dots) == 1 and abs(dots[0][0] - 3) < 0.05 and abs(dots[0][1] - 9) < 0.05
    egri_uyar([pls[0]], f); egri_uyar([pls[1]], g)
    xs = [i / 100 for i in range(1, 3000)]
    sol = [g(x) > f(x) for x in xs]
    inf = 10 ** 9
    res = []
    for s in o:
        a, b = re.match(r'\((\d+), (\d+|∞)\)', s).groups(); a = float(a); b = inf if b == '∞' else float(b)
        res.append(all(((a < x < b) == v) for x, v in zip(xs, sol)))
    return res
@chk(7)
def _(o):
    sol = [x / 100 for x in range(1, 3000) if abs(2 * x / 100 - 32 / (x / 100)) < 0.05]
    x = 4; assert 2 * x == 32 / x
    assert len([r for r in range(1, 1000) if abs(2 * r - 32 / r) < 1e-9]) == 1  # x>0'da tek kesişim
    return eq(o, x + 2 * x)
@chk(8)
def _(o):
    x = min(k for k in range(1, 200) if 180 / k <= 9)
    assert 12 * 15 == 180
    return eq(o, x)
@chk(9)
def _(o):
    x = (180 + 20 - 40) / 5; A = 4 * x - 20; B = x + 40
    assert abs(A + B - 180) < 1e-9
    return eq(o, A)  # C = A (karşılıklı açılar)
@chk(10)
def _(o):
    d1, d2 = 24, 18
    assert re.search(r'24 cm ve 18 cm', metin(10))
    pls, dots = None, None
    side = math.hypot(d1 / 2, d2 / 2); assert abs(side - 15) < 1e-9
    return eq(o, 4 * side)

ok = 0
for n in range(1, N + 1):
    truth = CHECK[n](OPTS[n])
    assert len(truth) == 5, n
    assert sum(1 for t in truth if t) == 1, 'Soru %d: tam bir doğru şık olmalı, hesap: %s' % (n, truth)
    hesap = 'ABCDE'[truth.index(True)]
    assert hesap == KEY[n], 'Soru %d: anahtar %s, hesap %s' % (n, KEY[n], hesap)
    ok += 1
anahtar = ''.join(KEY[n] for n in range(1, N + 1))
assert all(c in anahtar for c in 'ABCDE'), 'dağılım'
assert not re.search(r'(.)\1\1', anahtar), 'ardışık 3 aynı harf'
assert html.count('class="yn">YENİ NESİL') >= 2
print('Anahtar:', anahtar, {c: anahtar.count(c) for c in 'ABCDE'})
print('%d/%d' % (ok, N))
