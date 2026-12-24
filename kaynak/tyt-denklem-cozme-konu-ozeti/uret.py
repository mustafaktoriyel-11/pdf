"""TYT Denklem Çözme konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-denklem-cozme-konu-ozeti'


def coz(f, aralik=range(-200, 201), payda=(1,)):
    """f(x) == 0 olan bütün x değerleri (tarama)."""
    return sorted({F(n, d) for n in aralik for d in payda if f(F(n, d)) == 0})


def svg(w, h, ic):
    return (f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans" font-weight="700">{ic}</svg>')


def T(x, y, m, renk=LACIVERT, boy=13, hiza='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-size="{boy}" fill="{renk}">{m}</text>'


def L(a, b, c, d, renk='#222', k=1.4):
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"/>'


def R(x, y, w, h, dolgu, kenar='none', rx=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{dolgu}" stroke="{kenar}" stroke-width="1.3"/>'


# ================= 1. Denge =================
def terazi(x0, sol, sag):
    s = L(x0, 30, x0 + 310, 30, LACIVERT, 3) + L(x0 + 155, 30, x0 + 155, 96, LACIVERT, 3) + L(x0 + 125, 97, x0 + 185, 97, LACIVERT, 4)
    for cx, (n, sayi) in ((x0 + 75, sol), (x0 + 235, sag)):
        s += L(cx - 75, 30, cx - 75, 79, GRI, 1) + L(cx + 75, 30, cx + 75, 79, GRI, 1) + L(cx - 76, 79, cx + 76, 79, LACIVERT, 3)
        gen = n * 22 + 30
        x = cx - gen / 2
        for _ in range(n):
            s += R(x, 56, 19, 21, MAVI, rx=3) + T(x + 9.5, 71, 'x', '#fff', 13)
            x += 22
        s += R(x + 2, 56, 28, 21, TURUNCU, rx=3) + T(x + 16, 71, sayi, '#fff', 12)
    return s


# sadeleşmiş terazi
def terazi2(x0):
    s = L(x0, 30, x0 + 310, 30, LACIVERT, 3) + L(x0 + 155, 30, x0 + 155, 96, LACIVERT, 3) + L(x0 + 125, 97, x0 + 185, 97, LACIVERT, 4)
    for cx in (x0 + 75, x0 + 235):
        s += L(cx - 75, 30, cx - 75, 79, GRI, 1) + L(cx + 75, 30, cx + 75, 79, GRI, 1) + L(cx - 76, 79, cx + 76, 79, LACIVERT, 3)
    for i in range(3):
        x = x0 + 43 + 22 * i
        s += R(x, 56, 19, 21, MAVI, rx=3) + T(x + 9.5, 71, 'x', '#fff', 13)
    return s + R(x0 + 215, 56, 40, 21, TURUNCU, rx=3) + T(x0 + 235, 71, '12', '#fff', 12)


G1 = svg(656, 124, terazi(0, (5, 2), (2, 14)) + terazi2(346) + T(328, 62, '→', TURUNCU, 24)
         + T(155, 117, '5x + 2 = 2x + 14', LACIVERT, 14) + T(501, 117, '3x = 12', LACIVERT, 14))
assert coz(lambda x: 5 * x + 2 - 2 * x - 14) == [4] and 3 * 4 == 12
assert coz(lambda x: 7 * x - 9 - 4 * x - 12) == [7]
assert coz(lambda x: 4 - 3 * x - 19) == [-5]
assert coz(lambda x: -x - 8) == [-8]
B1 = kutu(1, 'Denklem Bir Terazidir', 'İki tarafa aynı işlemi uygula (0 ile çarpma ve bölme yok), x’i yalnız bırak.',
    G1 + formul(f"ax + b = 0, a ≠ 0 &nbsp;⇒&nbsp; <span>x = −{kesir('b', 'a')}</span>"),
    ornek(1, '7x − 9 = 4x + 12 ise x kaçtır?', ['7x − 4x = 12 + 9', '3x = 21'], 'x = 7'),
    ornek(2, '4 − 3x = 19 ise x kaçtır?', ['−3x = 19 − 4 = 15', 'İki tarafı −3’e böl.'], 'x = −5'),
    hata('−x = 8', 'x = 8', 'x = −8'))

# ================= 2. Parantez ve kesir =================
def akis():
    s = ''
    adlar = [('Parantezi', 'aç'), ('Paydayı', 'yok et'), ('x’leri bir', 'yana topla'), ('Katsayıya', 'böl')]
    for i, (a, b) in enumerate(adlar):
        x = 2 + i * 168
        s += R(x, 2, 132, 58, '#eef1ff', MAVI, 9) + f'<circle cx="{x+18}" cy="31" r="11" fill="{TURUNCU if i == 1 else MAVI}"/>'
        s += T(x + 18, 35.5, i + 1, '#fff', 12) + T(x + 80, 27, a) + T(x + 80, 45, b)
        if i < 3:
            s += T(x + 150, 37, '→', TURUNCU, 22)
    return svg(640, 62, s)


assert coz(lambda x: 2 * (3 - (x - 4)) - x - 5) == [3]
assert coz(lambda x: (x + 1) / 4 - (x - 3) / 6 - 2) == [15]
assert all(-2 * (x - 7) == -2 * x + 14 for x in range(-9, 10))
B2 = kutu(2, 'Parantezli ve Kesirli Denklem', 'Kesirli denklemde her terimi paydaların EKOK’uyla çarp.',
    akis() + formul('a(b + c) = ab + ac', '−(a − b) = −a + b'),
    ornek(1, '2 · [3 − (x − 4)] = x + 5 ise x kaçtır?', ['İçten dışa: 2(7 − x) = x + 5', '14 − 2x = x + 5'], 'x = 3'),
    ornek(2, f"{kesir('x + 1', 4)} − {kesir('x − 3', 6)} = 2 ise x kaçtır?",
          ['12 ile çarp: 3(x + 1) − 2(x − 3) = 24', 'x + 9 = 24'], 'x = 15'),
    hata('−2(x − 7)', '−2x − 14', '−2x + 14'))

# ================= 3. Çözüm sayısı =================
def dogrular(f, g, kesik=False, nokta=None):
    gr = Graf(-.6, 4.4, -.6, 4.4, 27)
    gr.egri(f, 0, 3.8)
    gr.egri(g, 0, 3.8, TURUNCU)
    if kesik:
        gr.g[-1] = gr.g[-1].replace('stroke-width="2.4"', 'stroke-width="2.4" stroke-dasharray="6 6"')
    if nokta:
        gr.nokta(*nokta, KIRMIZI)
    return gr.svg()


assert coz(lambda x: (x + 6) / 2 - x / 2 - 3) == [F(n) for n in range(-200, 201)]
assert len([m for m in range(-100, 101) if any((m - 4) * x == 12 for x in range(1, 200))]) == 6
B3 = kutu(3, 'Kaç Çözüm Var?', 'ax + b = cx + d denkleminde önce x’in katsayılarını, sonra sabitleri karşılaştır.',
    yanyana((dogrular(lambda x: .8 * x + .5, lambda x: -.6 * x + 3.3, nokta=(2, 2.1)), 'a ≠ c: tek çözüm'),
            (dogrular(lambda x: .6 * x + .5, lambda x: .6 * x + 1.8), 'a = c, b ≠ d: çözüm yok (∅)'),
            (dogrular(lambda x: .6 * x + 1, lambda x: .6 * x + 1, kesik=True), 'a = c, b = d: her x (ℝ)')),
    ornek(1, f"{kesir('x + 6', 2)} = {kesir('x', 2)} + 3 denkleminin gerçek sayılardaki çözüm kümesi nedir?",
          ['İki tarafı 2 ile çarp: x + 6 = x + 6', 'Her x için doğru.'], 'Ç = ℝ'),
    ornek(2, 'm tam sayı. x’e bağlı (m − 4)x = 12 denkleminin kökü pozitif tam sayı ise m kaç farklı değer alır?',
          ['x = 12 : (m − 4), m ≠ 4', 'm − 4 = 1, 2, 3, 4, 6, 12'], '6'),
    hata('Sadeleşince 5 = 7 kaldı.', 'x = 0', 'Çözüm yok (∅)'))

# ================= 4. Sistem =================
g = Graf(-.8, 7.2, -.8, 6.2, 30, 26)
g.egri(lambda x: x + 1, 0, 4.8)
g.egri(lambda x: 5 - x, 0, 5, TURUNCU)
g.kilavuz(2, 3); g.cizgi_px(g.X(0), g.Y(3), g.X(2), g.Y(3), GRI, 1, True)
g.isaret_x(2); g.isaret_y(3); g.nokta(2, 3, KIRMIZI)
g.yazi(4.8, 5.8, 'y = x + 1', MAVI, 12, 'start', dx=6, dy=5)
g.yazi(4.3, .7, 'x + y = 5', TURUNCU, 12, 'start', dx=6, dy=-4)
g.yazi(2, 3, '(2, 3)', KIRMIZI, 12, 'start', dx=13, dy=4)
assert 3 == 2 + 1 and 2 + 3 == 5
P = range(-30, 31)
assert [(x, y) for x in P for y in P if abs(y - 2 * x + 1) + abs(3 * x + 2 * y - 19) == 0] == [(3, 5)]
Q = [F(1, n) for n in range(-30, 31) if n]
assert [(a, b) for a in Q for b in Q if 1 / a + 1 / b == 7 and 1 / a - 1 / b == 1] == [(F(1, 4), F(1, 3))]
B4 = kutu(4, 'Denklem Sistemleri', 'Çözüm, iki denklemi birlikte sağlayan (x, y) ikilisidir: doğruların kesişimi.',
    yandan(('Yerine koyma: birini yalnız bırak', 'Yok etme: katsayıları zıt yap, topla'), g.svg()),
    ornek(1, 'x, y gerçek sayı: |y − 2x + 1| + |3x + 2y − 19| = 0 ise (x, y) nedir?',
          ['İkisi de 0: y = 2x − 1', '3x + 2(2x − 1) = 19, x = 3'], '(3, 5)'),
    ornek(2, f"a, b ≠ 0, <span>{kesir(1, 'a')} + {kesir(1, 'b')} = 7</span> ve <span>{kesir(1, 'a')} − {kesir(1, 'b')} = 1</span> ise (a, b) nedir?",
          [f"Topla: <span>{kesir(2, 'a')} = 8</span>, a = {kesir(1, 4)}", f"<span>4 + {kesir(1, 'b')} = 7</span>"], f"<span>({kesir(1, 4)}, {kesir(1, 3)})</span>"),
    hata('x − y = 4’ten x’i çek.', 'x = y − 4', 'x = y + 4'))

# ================= 5. Taraf tarafa =================
def sutun(x0, ust, alt, isaret, sonuc, baslik):
    s = R(x0, 2, 290, 128, '#f4f6ff', '#b9c4f2', 9) + T(x0 + 145, 22, baslik, TURUNCU)
    s += T(x0 + 145, 52, ust, LACIVERT, 16) + T(x0 + 145, 78, alt, LACIVERT, 16)
    s += T(x0 + 38, 78, isaret, TURUNCU, 20) + L(x0 + 28, 90, x0 + 262, 90, LACIVERT, 2)
    return s + T(x0 + 145, 116, sonuc, MAVI, 16)


G5 = svg(640, 132, sutun(2, '3x + y = 14', 'x − y = 2', '+', '4x = 16', 'Topla: y yok olur')
         + sutun(348, '5x + 2y = 19', '3x + 2y = 13', '−', '2x = 6', 'Çıkar: 2y yok olur'))
assert (3 + 1, 14 + 2, 5 - 3, 19 - 13) == (4, 16, 2, 6)
assert {a + b + c for a in P for b in P for c in P if a + b == 9 and b + c == 14 and a + c == 11} == {17}
assert {F(n, 5) + F(k, 5) for n in range(-100, 101) for k in range(-100, 101)
        if 3 * F(n, 5) - 2 * F(k, 5) == 17 and F(n, 5) - 4 * F(k, 5) == 3} == {7}
B5 = kutu(5, 'Taraf Tarafa Toplama', 'İstenen bir ifadeyse bilinmeyenleri tek tek bulmadan denklemleri topla veya çıkar.',
    G5 + formul('A = B ve C = D &nbsp;⇒&nbsp; A ± C = B ± D'),
    ornek(1, 'a + b = 9, b + c = 14 ve a + c = 11 ise a + b + c kaçtır?',
          ['Üçünü topla: 2(a + b + c) = 34', 'İki tarafı 2’ye böl.'], '17'),
    ornek(2, '3x − 2y = 17 ve x − 4y = 3 ise x + y kaçtır?',
          ['Çıkar: 2x + 2y = 14', 'İki tarafı 2’ye böl.'], '7'),
    hata('(5x + y) − (2x − y)', '3x', '3x + 2y'))

# ================= 6. Denkleme çevirme =================
tablo6 = ('<table class="tb"><tr><th>Söz</th><td>3 katının 5 eksiği</td><td>5 eksiğinin 3 katı</td><td>yarısının 4 fazlası</td><td>ardışık çift sayılar</td></tr>'
          f"<tr><th>Cebir</th><td><b>3x − 5</b></td><td><b>3(x − 5)</b></td><td><b><span>{kesir('x', 2)} + 4</span></b></td><td><b>n, n + 2 (n çift)</b></td></tr></table>")
G6 = svg(560, 100,
         T(62, 26, 'küçük', LACIVERT, 13, 'end') + R(74, 10, 200, 24, '#cfd8ff', MAVI) + T(174, 27, 'x')
         + T(62, 68, 'büyük', LACIVERT, 13, 'end') + R(74, 52, 200, 24, '#cfd8ff', MAVI) + T(174, 69, 'x')
         + R(274, 52, 90, 24, '#ffe0bd', TURUNCU) + T(319, 69, 'fark d', '#8a4300')
         + f'<path d="M382 10h10v66h-10" fill="none" stroke="{LACIVERT}" stroke-width="1.6"/>'
         + T(402, 48, 'toplam T', LACIVERT, 14, 'start') + T(280, 96, '2x + d = T', MAVI, 14))
assert [x for x in range(1, 30) if x + 2 * x + (2 * x + 5) == 30] == [5] and max(5, 10, 15) == 15
assert [(a, a + 7) for a in range(1, 200) if F(a + 5, a + 7 + 1) == F(3, 4)] == [(4, 11)]
B6 = kutu(6, 'Problemi Denkleme Çevir', 'Bir bilinmeyene x de, her cümleyi cebire çevir, sorulanı yanıtla.',
    tablo6 + G6,
    ornek(1, '30 m ip üçe kesiliyor. İkinci parça birincinin 2 katı, üçüncü ikinciden 5 m uzun. En uzun parça kaç m?',
          ['x + 2x + (2x + 5) = 30', 'x = 5, en uzun 2x + 5'], '15 m'),
    ornek(2, 'Bir kesrin paydası payından 7 fazla. Paya 5, paydaya 1 eklenince kesrin değeri 3/4 oluyor. İlk kesir nedir?',
          [f"<span>{kesir('x + 5', 'x + 8')} = {kesir(3, 4)}</span>", '4x + 20 = 3x + 24, x = 4'], f"<span>{kesir(4, 11)}</span>"),
    hata('“x’in 3 eksiğinin 5 katı”', '5x − 3', '5(x − 3)'))

# ================= 7. Adet - değer =================
tablo7 = ('<table class="tb"><tr><th></th><th>1. çeşit</th><th>2. çeşit</th><th>Toplam</th></tr>'
          '<tr><th>Adet</th><td>x</td><td>y</td><td><b>x + y = n</b></td></tr>'
          '<tr><th>Tanesi (TL)</th><td>a</td><td>b</td><td>—</td></tr>'
          '<tr><th>Tutar (TL)</th><td>ax</td><td>by</td><td><b>ax + by = T</b></td></tr></table>')
assert [(k, k + 4) for k in range(60) if 10 * k + 25 * (k + 4) == 450] == [(10, 14)]
assert [(p, t) for p in range(21) for t in range(21) if 3 * p + t == 20 and 15 * p + 6 * t == 108] == [(4, 8)]
assert [(x, 9 - x) for x in range(10) if 5 * x + 8 * (9 - x) == 57] == [(5, 4)]
B7 = kutu(7, 'Adet ve Tutar', 'Adet ile tutar için ayrı denklem kur; x ve y doğal sayıdır.',
    tablo7 + formul('y = n − x &nbsp;⇒&nbsp; ax + b(n − x) = T'),
    ornek(1, '10 TL ve 25 TL’lik biletlerden 450 TL’lik satılıyor. 25’lik bilet, 10’luktan 4 fazla. Kaç tane 25’lik satıldı?',
          ['10x + 25(x + 4) = 450', '35x = 350, x = 10'], '14'),
    ornek(2, 'Tek kalem 6 TL, 3’lü paket 15 TL. 20 kalem için 108 TL ödeyen kaç paket almıştır?',
          ['p paket: 15p + 6(20 − 3p) = 108', '120 − 3p = 108'], '4'),
    hata('5 ve 8 TL’lik 9 ürün, tutar 57 TL', '5x + 8y = 9', '5x + 8y = 57'))

# ================= 8. Yaş =================
def yas():
    s = L(90, 40, 600, 40, LACIVERT, 2) + f'<path d="M610 40l-11-5v10z" fill="{LACIVERT}"/>'
    for x, ad, a, b in ((170, 't yıl önce', 'A − t', 'B − t'), (340, 'bugün', 'A', 'B'), (510, 't yıl sonra', 'A + t', 'B + t')):
        s += L(x, 33, x, 47, LACIVERT, 2) + T(x, 20, ad)
        s += R(x - 45, 54, 90, 26, '#cfd8ff', MAVI) + T(x, 72, a, LACIVERT, 14)
        s += R(x - 45, 86, 90, 26, '#ffe0bd', TURUNCU) + T(x, 104, b, '#8a4300', 14)
    return svg(620, 114, s + T(8, 72, 'Ada', MAVI, 13, 'start') + T(8, 104, 'Bora', TURUNCU, 13, 'start'))


assert [t for t in range(100) if 68 + 3 * t == 89] == [7]
assert [a for a in range(100) if a + (a + 26) == 52] == [13]
B8 = kutu(8, 'Yaş Problemleri', 'Yaş farkı değişmez; t yılda herkes t yaş büyür.',
    yas() + formul('n kişinin yaş toplamı t yılda n · t artar'),
    ornek(1, 'Üç kişinin yaşları toplamı 68’dir. Kaç yıl sonra toplam 89 olur?', ['68 + 3t = 89', '3t = 21'], '7 yıl'),
    ornek(2, 'Ece doğduğunda annesi 26 yaşındaydı. Bugün yaşları toplamı 52 ise Ece kaç yaşındadır?',
          ['Ece x, annesi x + 26', '2x + 26 = 52'], '13'),
    hata('3 kişi, 5 yıl sonra (bugünkü toplam S)', 'S + 5', 'S + 15'))

# ================= 9. Hareket ve iş =================
def yol(y, v1, v2, ters, alt):
    s = L(40, y, 600, y, LACIVERT, 3)
    for x in (40, 600):
        s += f'<circle cx="{x}" cy="{y}" r="5" fill="{LACIVERT}"/>'
    for x, yon, ad, renk in ((40, 1, v1, MAVI), (600 if ters else 300, -1 if ters else 1, v2, TURUNCU)):
        if x == 300:
            s += f'<circle cx="300" cy="{y}" r="5" fill="{TURUNCU}"/>'
        a, b = x + yon * 8, x + yon * 90
        s += L(a, y - 14, b, y - 14, renk, 3) + f'<path d="M{b+yon*11} {y-14}l{-yon*12}-6v12z" fill="{renk}"/>'
        s += T((a + b) / 2, y - 25, ad, renk, 13)
    return s + T(320, y + 21, alt, LACIVERT, 13)


G9 = svg(640, 130, yol(40, 'v₁', 'v₂', True, 'Karşılıklı, aynı anda; ara d: d = (v₁ + v₂) · t')
         + yol(104, 'v₁', 'v₂', False, 'Aynı yön, aynı anda; ara d, v₁ &gt; v₂: d = (v₁ − v₂) · t'))
assert F(430 - 80, 80 + 60) == F(5, 2)
assert 80 * (1 + F(5, 2)) + 60 * F(5, 2) == 430
assert (1 - F(4, 10)) / F(1, 15) == 9
assert 1 / (F(1, 4) + F(1, 12)) == 3
B9 = kutu(9, 'Hareket ve İş', 'Yol = hız · zaman; bir günde yapılan iş = 1 / (işin süresi).',
    G9 + formul(f"Birlikte: <span>{kesir(1, 't')} = {kesir(1, 'a')} + {kesir(1, 'b')}</span>", 'a, b: tek başına süreler'),
    ornek(1, 'A–B arası 430 km. A’dan 80 km/sa hızla bir araç çıkıyor; 1 saat sonra B’den hızı 60 km/sa olan bir araç ona doğru yola çıkıyor. Kaç saat daha sonra karşılaşırlar?',
          ['Kalan yol: 430 − 80 = 350 km', '350 = (80 + 60) · t'], '2,5 saat'),
    ornek(2, 'Bir işi usta 10, çırak 15 günde bitiriyor. Usta 4 gün tek çalışıp ayrılıyor. Çırak kalanı kaç günde bitirir?',
          [f"Kalan: 1 − {kesir(4, 10)} = {kesir(3, 5)}", f"{kesir(3, 5)} · 15"], '9 gün'),
    hata('Biri 4, diğeri 12 günde; birlikte?', '(4 + 12) : 2 = 8 gün', '3 gün'))

# ================= 10. Grafik ve formül =================
g = Graf(-.8, 6, -1, 8, 34, 13.5)
g.egri(lambda x: x + 2, 0, 5)
g.parca((2, 4), (4, 4), TURUNCU, 2, True); g.parca((4, 4), (4, 6), TURUNCU, 2, True)
g.nokta(0, 2)
g.isaret_y(2, 'b')
g.yazi(3, 4, 'eğim m', TURUNCU, 12, dy=18)
Ga = g.svg()
g = Graf(-.8, 6, -1, 8, 34, 13.5)
g.egri(lambda x: 7 - x, 0, 5.4)
g.egri(lambda x: 1 + .5 * x, 0, 5.4, TURUNCU)
g.kilavuz(4, 3); g.isaret_x(4, 't'); g.nokta(4, 3, KIRMIZI)
Gb = g.svg()
assert 7 - 4 == 1 + .5 * 4 == 3
assert F(30) / F(30 - 18, 4) == 10
assert coz(lambda t: (20 + 7 * t) - 3 * (80 - 5 * t)) == [10] and 80 - 5 * 10 > 0
assert F(60 - 20, 5) == 8
B10 = kutu(10, 'Grafik ve Formül', 'Sabit hızla değişen niceliklerin grafiği doğrudur; eşit oldukları an kesişimdir.',
    formul('y = mx + b &nbsp;(b: başlangıç, m: birim değişim)')
    + yanyana((Ga, 'Artan: m &gt; 0'), (Gb, 't anında iki değer eşit')),
    ornek(1, '30 cm’lik mum sabit hızla yanıyor ve 4 saat sonra 18 cm kalıyor. Mum toplam kaç saatte biter?',
          ['Saatte (30 − 18) : 4 = 3 cm', '30 : 3'], '10 saat'),
    ornek(2, '1. depoda 80 L su var, dakikada 5 L boşalıyor. 2. depoda 20 L var, dakikada 7 L doluyor. Kaç dakika sonra 2. depodaki su, 1. depodakinin 3 katı olur?',
          ['20 + 7t = 3(80 − 5t)', '22t = 220'], '10 dk'),
    hata('(0, 20) ve (5, 60) için m', '60 : 5 = 12', '(60 − 20) : 5 = 8'))

yaz(D, PID, 'Denklem Çözme', 'Denklem Çözme – Konu Özeti',
    ['Birinci dereceden denklemler', 'Çözüm sayısı', 'Denklem sistemleri', 'Problemi denkleme çevirme',
     'Yaş, hareket, iş', 'Grafik ve formül'],
    '', 'DENKLEM ÇÖZME', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
