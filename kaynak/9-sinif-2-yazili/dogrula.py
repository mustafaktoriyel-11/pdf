# -*- coding: utf-8 -*-
"""9. Sınıf 2. Yazılı hazırlık testi: bağımsız doğrulama.
Her soru için doğru şık test.html'deki seçeneklerden okunur, burada Python (fractions) ile hesaplanan değerle karşılaştırılır
ve diğer şıkların yanlış olduğu ayrıca denetlenir. Grafikler SVG'deki data-pts değerleriyle karşılaştırılır.
Kullanım: python3 dogrula.py"""
import re, os, sys
from fractions import Fraction as F

D = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(D, "test.html"), encoding="utf-8").read()

# ---- test.html'den soru/şık/anahtar oku
def strip(t):
    t = re.sub(r"<[^>]+>", "", t)
    for a, b in (("&lt;", "<"), ("&gt;", ">"), ("&nbsp;", " "), (" ", " ")): t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()

body = html.split('<div class="sayfa-sonu"></div>')[0]
parts = re.split(r'<div class="soru"><span class="no">(\d+)</span>', body)
SORU = {}
for i in range(1, len(parts), 2):
    n = int(parts[i]); blk = parts[i + 1]
    opts = dict(re.findall(r'<div class="sik"><b>([A-E])\)</b> (.*?)</div>', blk))
    assert len(opts) == 5, n
    SORU[n] = {"opts": {k: strip(v) for k, v in opts.items()}, "raw": blk}
assert sorted(SORU) == list(range(1, 31))
ans = html.split('<table class="anahtar">')[1].split("</table>")[0]
cells = re.findall(r"<td>([A-E])</td>", ans)
assert len(cells) == 30
KEY = {i + 1: c for i, c in enumerate(cells)}

def num(t):
    t = t.replace("−", "-").replace(",", ".").replace(" ", "")
    t = re.sub(r"[^0-9.\-/]", "", t)
    return F(t)

def pts_of(n):
    m = re.search(r'data-pts="([^"]+)"', SORU[n]["raw"])
    return [tuple(F(v) for v in p.split(",")) for p in m.group(1).split(";")]

ok = 0
def kontrol(n, dogru_harfler):
    """dogru_harfler: hesaplanan değere uyan şıkların kümesi; tek ve anahtarla aynı olmalı."""
    global ok
    assert len(dogru_harfler) == 1, f"Soru {n}: doğru şık sayısı {sorted(dogru_harfler)}"
    assert KEY[n] in dogru_harfler, f"Soru {n}: anahtar {KEY[n]}, hesap {sorted(dogru_harfler)}"
    ok += 1

def sayisal(n, deger):
    return {k for k, v in SORU[n]["opts"].items() if num(v) == F(deger)}

def metin(n, parca):
    return {k for k, v in SORU[n]["opts"].items() if parca in v}

# ---- parçalı doğrusal grafik yardımcıları
def f_at(P, x):
    for (x1, y1), (x2, y2) in zip(P, P[1:]):
        if x1 <= x <= x2: return y1 + (y2 - y1) * (x - x1) / (x2 - x1)
    raise ValueError
def grid(P, k=24):  # köşeler dahil ince örnekleme
    out = set(p[0] for p in P)
    for (x1, _), (x2, _) in zip(P, P[1:]):
        for j in range(1, k): out.add(x1 + (x2 - x1) * F(j, k))
    return sorted(out)
def monoton(P, a, b, tur):
    xs = [x for x in grid(P) if a <= x <= b]
    v = [f_at(P, x) for x in xs]
    if tur == "art": return all(v[i] < v[i + 1] for i in range(len(v) - 1))
    if tur == "az": return all(v[i] > v[i + 1] for i in range(len(v) - 1))
    return all(v[i] == v[i + 1] for i in range(len(v) - 1))
def pozitif(P, a, b):  # (a,b) açık aralıkta f>0 mı
    return all(f_at(P, x) > 0 for x in grid(P, 48) if a < x < b)
def sifirlar(P):
    z = set()
    for (x1, y1), (x2, y2) in zip(P, P[1:]):
        if y1 == 0: z.add(x1)
        if y2 == 0: z.add(x2)
        if y1 * y2 < 0: z.add(x1 + (0 - y1) * (x2 - x1) / (y2 - y1))
    return sorted(z)
def bire_bir(P):
    v = {}
    for x in grid(P, 12):
        y = f_at(P, x)
        if y in v and v[y] != x: return False
        v[y] = x
    return True
def egimler(P): return [((x1, x2), (y2 - y1) / (x2 - x1)) for (x1, y1), (x2, y2) in zip(P, P[1:])]

# ---- aralık metni çözümleyici: "[a, b]" "(a, b)"
def aralik(t):
    m = re.fullmatch(r"([\[(])\s*(-?[\d,]+)\s*,\s*(-?[\d,]+)\s*([\])])", t.replace("−", "-"))
    if not m: return None
    return (m.group(1) == "[", num(m.group(2)), num(m.group(3)), m.group(4) == "]")
def uye(I, x):
    kl, a, b, kr = I
    return (a < x or (kl and a == x)) and (x < b or (kr and b == x))

# ================= SORULAR =================
# S1: |x-3|<=5 çözüm kümesi, rasyonel örneklemeyle (uçlar dahil, 1/4 adım)
dogru = set()
xs = [F(k, 4) for k in range(-80, 81)]
gercek = {x for x in xs if abs(x - 3) <= 5}
for k, v in SORU[1]["opts"].items():
    I = aralik(v)
    if I and {x for x in xs if uye(I, x)} == gercek: dogru.add(k)
kontrol(1, dogru)

# S2: A=[-2,5), B=(1,8]: kesişimin tam sayı toplamı
s = sum(n for n in range(-50, 50) if -2 <= n < 5 and 1 < n <= 8)
kontrol(2, sayisal(2, s))

# S3: kavramsal. Rasyonel/gerçekte arada olma var (ortalama), ℤ'de 2-3 arasında yok, ℕ'de 3-4 arası yok,
# (0,1)'de sonsuz çok gerçek sayı var, ℤ sıralıdır. Yalnız ilk ifade doğru.
assert F(1, 3) < (F(1, 3) + F(1, 2)) / 2 < F(1, 2)           # rasyonellerin ortalaması rasyonel ve arada
assert not [n for n in range(-5, 10) if 2 < n < 3]            # ℤ'de arada olma yok
kontrol(3, metin(3, "Rasyonel sayılarda, birbirinden farklı iki sayı arasında her zaman en az bir rasyonel"))

# S4: -3,2 < x < 4,7 tam sayı sayısı
kontrol(4, sayisal(4, sum(1 for n in range(-20, 20) if F(-32, 10) < n < F(47, 10))))

# S5: ayar a, sapma d∈[-8,8]; a+d her zaman [170,194]'te
def her_durumda(a): return all(170 <= a + F(d, 4) <= 194 for d in range(-32, 33))
kontrol(5, {k for k, v in SORU[5]["opts"].items() if her_durumda(num(v))})

# S6: kavramsal: (36,6+36,7)/2 = 36,65 yalnız iki ondalık basamaklı termometre (III) ile gösterilir
orta = (F("36.6") + F("36.7")) / 2
assert orta == F("36.65")
gosterir = {"I": orta.denominator == 1, "II": (orta * 10).denominator == 1, "III": (orta * 100).denominator == 1}
assert gosterir == {"I": False, "II": False, "III": True}
kontrol(6, metin(6, "Yalnız III"))

# S7: f(-1)=7, f(2)=-2 -> f(5)
m_ = F(-2 - 7, 2 + 1); b_ = 7 - m_ * (-1)
kontrol(7, sayisal(7, m_ * 5 + b_))

# S8: tablo (-1,1) (2,7) (5,13) (k,25); tablo doğrusal mı
tab = [(-1, 1), (2, 7), (5, 13)]
m_ = F(7 - 1, 2 + 1); assert F(13 - 7, 5 - 2) == m_
b_ = 1 + m_
kontrol(8, sayisal(8, (25 - b_) / m_))

# S9: taksi f(4)=90, f(10)=180, f(x)=270
a_ = F(180 - 90, 10 - 4); b_ = 90 - 4 * a_
kontrol(9, sayisal(9, (270 - b_) / a_))

# S10: G grafiği, tanım/görüntü
G = [(-4, -2), (-2, 2), (1, 2), (4, -4), (6, -1)]
assert pts_of(10) == [(F(a), F(b)) for a, b in G] and pts_of(11) == pts_of(10)
Gp = [(F(a), F(b)) for a, b in G]
T = (min(p[0] for p in Gp), max(p[0] for p in Gp)); R = (min(p[1] for p in Gp), max(p[1] for p in Gp))
exp = f"T = [{T[0]}, {T[1]}] ve G = [{R[0]}, {R[1]}]".replace("-", "−")
kontrol(10, {k for k, v in SORU[10]["opts"].items() if v == exp})

# S11: G üzerinde ifadeler (hesapla)
ifade = {
    "A": monoton(Gp, F(-2), F(1), "art"),   # [-2,1] artan
    "B": monoton(Gp, F(1), F(6), "az"),     # [1,6] azalan
    "C": pozitif(Gp, F(-3), F(3)),          # (-3,3) pozitif
    "D": monoton(Gp, F(-4), F(-2), "art"),  # [-4,-2] artan
    "E": monoton(Gp, F(-2), F(4), "sabit"), # [-2,4] sabit
}
assert "[−4, −2] aralığında artandır" in SORU[11]["opts"]["D"]
kontrol(11, {k for k, v in ifade.items() if v})

# S13/S14: H grafiği
H = [(-3, 2), (-1, -2), (2, 4), (6, 0)]
Hp = [(F(a), F(b)) for a, b in H]
assert pts_of(12) == Hp and pts_of(13) == Hp
v06 = [f_at(Hp, x) for x in grid(Hp, 48) if 0 <= x <= 6]
kontrol(12, sayisal(12, min(v06) + max(v06)))
eg = egimler(Hp)
ifade = {
    "A": sifirlar(Hp) == [F(-2), F(0), F(6)],
    "B": bire_bir(Hp),
    "C": monoton(Hp, F(-1), F(2), "az"),
    "D": (min(p[1] for p in Hp), max(p[1] for p in Hp)) == (F(-3), F(4)),
    "E": max(eg, key=lambda t: t[1])[0] == (F(2), F(6)),
}
assert "sıfırları −2, 0 ve 6" in SORU[13]["opts"]["A"]
kontrol(13, {k for k, v in ifade.items() if v})

# S14: yürüyüş grafiği; eğim = hız
Y = [(0, 0), (10, 600), (15, 600), (25, 1400)]
assert pts_of(14) == [(F(a), F(b)) for a, b in Y]
e = egimler([(F(a), F(b)) for a, b in Y])
(ia, ib), hiz = max(e, key=lambda t: t[1])
exp = f"{ia} – {ib} dk arasında, {hiz} m/dk"
kontrol(14, {k for k, v in SORU[14]["opts"].items() if v == exp})

# S15: g(x) = -3 f(x-2) + 6, f(x)=x; sıfır
g = lambda x: -3 * (x - 2) + 6
a_ = g(F(1)) - g(F(0)); b_ = g(F(0))
kontrol(15, sayisal(15, -b_ / a_))

# S16: g(x) = -f(x+3)+1 ; seçenekleri fonksiyon olarak karşılaştır
g = lambda x: -(x + 3) + 1
sec = {"A": lambda x: -x + 4, "B": lambda x: x + 4, "C": lambda x: -x - 2, "D": lambda x: -x - 4, "E": lambda x: x - 2}
sec_ok = set()
for k, f in sec.items():
    t = SORU[16]["opts"][k].split("=")[1].replace("−", "-").replace(" ", "")
    t = re.sub(r"^x", "1*x", t); t = re.sub(r"^-x", "-1*x", t)
    assert all(F(eval(t, {"x": F(x)})) == f(F(x)) for x in range(-5, 6)), (k, t)
    if all(f(F(x)) == g(F(x)) for x in range(-5, 6)): sec_ok.add(k)
kontrol(16, sec_ok)

# S17: g(x)=a(x+2)+1, g(1)=-8
kontrol(17, sayisal(17, F(-8 - 1, 1 + 2)))

# S18: g(12)-h(12)
g = lambda x: 5 * x + 20; h = lambda x: 5 * (x - 2) + 20
kontrol(18, sayisal(18, g(12) - h(12)))

# S19: |2x-6|
f = lambda x: abs(2 * x - 6)
kontrol(19, sayisal(19, f(-1) + f(5)))

# S20: |3x+6| parçalı yazılış; seçenekleri fonksiyon olarak çalıştır
def parca(t):  # "f(x) = A, x ≥ c ve f(x) = B, x < c"
    t = t.replace("−", "-")
    m = re.fullmatch(r"f\(x\) = (.+?), x ([≥≤<>]) (-?\d+) ve f\(x\) = (.+?), x ([≥≤<>]) (-?\d+)", t)
    assert m, t
    e1, o1, c1, e2, o2, c2 = m.groups()
    ops = {"≥": lambda a, b: a >= b, "≤": lambda a, b: a <= b, "<": lambda a, b: a < b, ">": lambda a, b: a > b}
    def fx(x):
        for e_, o_, c_ in ((e1, o1, c1), (e2, o2, c2)):
            if ops[o_](x, int(c_)):
                e_ = re.sub(r"^-x", "-1*x", re.sub(r"(\d)x", r"\1*x", e_)); return eval(e_, {"x": x})
    return fx
kontrol(20, {k for k, v in SORU[20]["opts"].items() if all(parca(v)(F(x, 2)) == abs(3 * F(x, 2) + 6) for x in range(-30, 31))})

# S21: V grafiği: tepe (2,0), (0,4),(4,4); a>0 için |ax+b|
V = [(-1, 6), (2, 0), (5, 6)]
assert pts_of(21) == [(F(a), F(b)) for a, b in V]
cevap = set()
for a_ in range(1, 20):
    for b_ in range(-40, 41):
        f = lambda x: abs(a_ * x + b_)
        if all(f(F(x)) == y for x, y in V + [(0, 4), (4, 4)]): cevap.add(a_ * b_)
assert len(cevap) == 1
kontrol(21, sayisal(21, cevap.pop()))

# S23: 3|x-12|+9 = 36
kons = [x for x in range(-100, 150) if 3 * abs(x - 12) + 9 == 36]
kontrol(23, sayisal(23, max(kons) - min(kons)))

# S24: kâr için en az ürün: 200x > 7200 + 120x
kontrol(24, sayisal(24, min(x for x in range(0, 1000) if 200 * x > 7200 + 120 * x)))

# S25: 300+100x < 100+140x en küçük tam ay
kontrol(25, sayisal(25, min(x for x in range(0, 100) if 300 + 100 * x < 100 + 140 * x)))

# S26: d(t)=|150-20t|; ikinci kez 50. d(t) = |(150+40t) - 60t| doğrulaması
d = lambda t: abs((150 + 40 * t) - (60 * t))
assert all(d(F(t, 2)) == abs(150 - 20 * F(t, 2)) for t in range(0, 40))
tt = [F(t, 2) for t in range(0, 100) if d(F(t, 2)) == 50]
assert len(tt) == 2
kontrol(26, sayisal(26, tt[1]))

# S27: 5, 9, x üçgen eşitsizliği
kontrol(27, sayisal(27, sum(1 for x in range(1, 100) if x + 5 > 9 and x + 9 > 5 and 5 + 9 > x)))

# S28: 50°, 70°, 60°; büyük açının karşısı uzun
ac = {"A": 50, "B": 70, "C": 60}
karsi = {"BC": ac["A"], "AC": ac["B"], "AB": ac["C"]}
sirala = sorted(karsi, key=lambda k: karsi[k])
exp = " < ".join(f"|{k}|" for k in sirala)
assert sum(ac.values()) == 180
kontrol(28, {k for k, v in SORU[28]["opts"].items() if v == exp})

# S30: |AB|=7,|BC|=10, B en büyük açı => |AC| > |BC| ve > |AB|; üçgen eşitsizliği
cnt = sum(1 for x in range(1, 100) if x > 10 and x > 7 and x < 17 and x + 7 > 10 and x + 10 > 7)
kontrol(30, sayisal(30, cnt))


# S22: f(x) = -|2x-4|+6 ; ifadeler hesapla (ters V: tepe (2,6))
f = lambda x: -abs(2 * x - 4) + 6
xs = [F(k, 4) for k in range(-80, 81)]
ifade = {
    "A": min(f(x) for x in xs) >= 6,
    "B": min(f(x) for x in xs) == 6,
    "C": all(f(a) < f(b) for a, b in zip(xs, xs[1:]) if a >= 2),
    "D": max(f(x) for x in xs) == 6 and f(F(2)) == 6 and all(f(x) < 6 for x in xs if x != 2),
    "E": f(F(0)) == 4,
}
assert f(F(0)) == 2
assert SORU[22]["opts"]["D"].startswith("En büyük değeri 6'dır ve bu değeri x = 2'de alır")
kontrol(22, {k for k, v in ifade.items() if v})

# S29: ikizkenar ABC (|AB|=|AC|), A=40 -> B=C=70, dış açı ACD = 180-70 = A+B
A_ = 40; B_ = C_ = F(180 - A_, 2); dis = 180 - C_
assert dis == A_ + B_
kontrol(29, sayisal(29, dis))

# ---- Anahtar dengesi
from collections import Counter
c = Counter(KEY.values()); seq = "".join(KEY[i] for i in range(1, 31))
assert all(4 <= c[h] <= 8 for h in "ABCDE"), c
assert not any(seq[i] == seq[i + 1] == seq[i + 2] for i in range(28)), seq
print(f"{ok}/30", seq, dict(c))
