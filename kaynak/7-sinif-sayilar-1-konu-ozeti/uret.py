"""7. Sınıf Tam Sayılar ve Rasyonel Sayılar konu özeti (10 kutu, 10 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '7-sinif-sayilar-1-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'


def kk(a, b):
    """kesir; eksi işareti kesrin önünde."""
    return ('−' if a < 0 else '') + kesir(abs(a), b)


def dv(on, rakam):
    """devirli ondalık gösterim: devreden rakamların üstü çizgili."""
    return f'<span style="white-space:nowrap">{on}<span style="text-decoration:overline">{rakam}</span></span>'


SAYAC = [0]


def hata(durum, yanlis, dogru, neden):
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


def dene(soru, cevap):
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K}">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            f'<div style="flex:1;min-height:52px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def not_(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=1.4, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def daire(x, y, r, dolgu, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def yay(x1, x2, y, yuk, renk):
    """x1'den x2'ye oklu yay."""
    s = 1 if x2 > x1 else -1
    return (f'<path d="M{x1:g} {y:g}Q{(x1+x2)/2:g} {y-2*yuk:g} {x2:g} {y:g}" fill="none" stroke="{renk}" stroke-width="2.4"/>'
            f'<path d="M{x2:g} {y:g}l{-12*s:g} -4l{6*s:g} -8z" fill="{renk}"/>')


def kesir_svg(x, y, a, b, renk=KK, boy=14):
    """y: kesir çizgisinin yüksekliği."""
    g = yazi(x, y - 5, abs(a), renk, boy) + cz(x - 10, y, x + 10, y, renk, 1.6) + yazi(x, y + boy + 2, b, renk, boy)
    return g + (yazi(x - 18, y + 5, '−', renk, boy + 1) if a < 0 else '')


def eksen(x1, x2, y):
    return (cz(x1, y, x2, y, KOYU, 1.7) + f'<path d="M{x2+8:g} {y}l-10 -5v10zM{x1-8:g} {y}l10 -5v10z" fill="{KOYU}"/>')


def imz(n):
    return str(n).replace('-', '−')


# ================= 1. Tam sayılar ve yaşam =================
g = []
# termometre
g.append(yazi(80, 16, 'Sıcaklık (°C)', KK, 14))
g.append(dik(70, 28, 20, 190, '#fff', KK, 1.8, 10))
ty = lambda v: 120 - v * 8
g.append(dik(74, ty(-6), 12, 218 - ty(-6), K, K, 0, 0) + daire(80, 226, 17, K, KK))
for v in (10, 5, 0, -5, -10):
    g.append(cz(90, ty(v), 98, ty(v), KK) + yazi(104, ty(v) + 5, ('+' if v > 0 else '') + imz(v), A if v == 0 else KK, 14, 'start'))
g.append(cz(30, ty(-6), 74, ty(-6), K, 1.6, True) + yazi(30, ty(-6) - 6, '−6', K, 16))
# deniz seviyesi
g.append(yazi(315, 16, 'Deniz seviyesi', KK, 14))
g.append('<rect x="200" y="112" width="230" height="134" fill="#c9ecf1"/>')
g.append(cz(200, 112, 430, 112, A, 3) + yazi(424, 106, '0 m', A, 14, 'end'))
g.append('<path d="M238 52q14 -16 28 0q14 -16 28 0" fill="none" stroke="#00525F" stroke-width="3.5" stroke-linecap="round"/>')
g.append(yazi(330, 56, 'martı +15 m', KK, 15, 'start'))
g.append(cz(266, 62, 266, 108, KK, 1.4, True))
g.append('<ellipse cx="262" cy="196" rx="24" ry="11" fill="#fff" stroke="#00525F" stroke-width="2"/><path d="M286 196l16 -11v22z" fill="#00525F"/>' + daire(250, 193, 2.5, KK))
g.append(yazi(316, 201, 'balık −8 m', KK, 15, 'start'))
g.append(cz(266, 116, 266, 182, KK, 1.4, True))
# bina
g.append(yazi(560, 16, 'Asansör (kat)', KK, 14))
for i, v in enumerate((3, 2, 1, 0, -1, -2)):
    y = 28 + i * 35
    g.append(dik(500, y, 120, 35, '#fff' if v > 0 else (AA if v == 0 else KA), KK, 1.4))
    g.append(yazi(486, y + 23, ('+' if v > 0 else '') + imz(v), A if v == 0 else KK, 15, 'end'))
g.append(dik(545, 28 + 5 * 35 + 3, 30, 32, '#fff', K, 2.4))
g.append(cz(560, 28, 560, 28 + 5 * 35 + 3, K, 1.4, True))
g.append(yazi(626, 156, 'zemin', A, 13, 'start'))
S1 = svg(680, 252, *g)
assert -2 + 5 == 3
B1 = kutu(1, 'Tam Sayılar ve Yaşam',
          'Başlangıç kabul ettiğin yer 0’dır; bir yöndeki değerler pozitif (+), karşı yöndekiler negatif (−) tam sayıyla yazılır.',
          S1 + not_('Tam sayılar: …, −3, −2, −1, 0, +1, +2, +3, …  (0 ne pozitif ne negatiftir.)'),
          ornek(1, 'Bir dalgıç deniz seviyesinin 12 m altında, bir uçurtma 30 m üstündedir. Tam sayıyla yaz.', ['altı: − , üstü: +'], '−12 ve +30'),
          ornek(2, 'Asansör −2. kattan 5 kat yukarı çıkarsa hangi kata gelir?', ['−2’den 5 adım yukarı: −1, 0, 1, 2, 3'], '+3. kat'),
          dene('40 TL borcu tam sayıyla yaz.', '−40') + dene('Sıfırın altında 7 °C hangi tam sayıdır?', '−7')
          + dene('Zemin kattan 3 kat aşağı inersen hangi kattasın?', '−3. kat')
          + hata('Deniz seviyesinin 20 m altı', '+20', '−20', 'Yönü işaret anlatır; aşağı yön eksiyle yazılır.'))

# ================= 2. Sayı doğrusu ve mutlak değer =================
X = lambda v: 340 + v * 50
g = [eksen(20, 660, 100)]
for v in range(-6, 7):
    g.append(cz(X(v), 93, X(v), 107) + yazi(X(v), 128, imz(v), A if v == 0 else KK, 16))
g.append(daire(X(-4), 100, 8, K) + daire(X(4), 100, 8, A, A) + daire(X(0), 100, 5, KOYU, KOYU))
g.append(yay(X(0), X(-4), 90, 38, K) + yay(X(0), X(4), 90, 38, A))
g.append(yazi(X(-2), 30, '4 birim', K, 17) + yazi(X(2), 30, '4 birim', A, 17))
g.append(yazi(X(-4), 160, '|−4| = 4', K, 18) + yazi(X(4), 160, '|4| = 4', A, 18))
g.append(yazi(X(0), 160, 'başlangıç', SOLUK, 13))
S2 = svg(680, 170, *g)
assert abs(-4) == abs(4) == 4 and abs(-9) == 9 and abs(-15) == 15 and abs(-8) > abs(5)
B2 = kutu(2, 'Sayı Doğrusu ve Mutlak Değer',
          'Bir sayının mutlak değeri, sayı doğrusunda 0’a olan uzaklığıdır; |a| ile gösterilir.',
          S2 + not_('Uzaklık negatif olamaz. −4 ile 4 zıt sayılardır: 0’ın iki yanında, 0’a eşit uzaklıktadırlar.'),
          ornek(1, '|−9| ve |9| kaçtır?', ['İkisi de 0’a 9 birim uzaktır.'], '9 ve 9'),
          ornek(2, 'Mutlak değeri 6 olan tam sayılar hangileridir?', ['0’dan 6 birim sola ve sağa git.'], '−6 ve 6'),
          dene('|−15| kaçtır?', '15') + dene('|0| kaçtır?', '0') + dene('−8 ve 5 sayılarından hangisi 0’a daha uzaktır?', '−8')
          + hata('|−7| kaçtır?', '−7', '7', 'Mutlak değer uzaklıktır; uzaklığın eksisi olmaz.'))

# ================= 3. Rasyonel sayı =================
g = [dik(10, 6, 660, 150, '#fff', KK, 2, 22), dik(24, 36, 410, 108, '#ecf9fb', K, 2, 18), dik(38, 66, 212, 66, KA, K, 2, 14)]
g.append(yazi(560, 28, 'Rasyonel sayılar', KK, 15) + yazi(344, 58, 'Tam sayılar', KK, 15) + yazi(144, 88, 'Doğal sayılar', KK, 14))
g.append(yazi(144, 117, '0,  1,  2,  3, …', KK, 17) + yazi(344, 104, '−1,  −2,', KK, 18) + yazi(344, 130, '−3, …', KK, 18))
g.append(kesir_svg(492, 76, 1, 2, K, 17) + kesir_svg(584, 76, -3, 4, K, 17) + yazi(486, 132, '2,5', K, 19) + yazi(584, 132, '−1,2', K, 19))
X = lambda v: 340 + float(v) * 150
g.append(eksen(20, 660, 214))
for i in range(-8, 9):
    v = Q(i, 4)
    g.append(cz(X(v), 214 - (9 if v.denominator == 1 else 5), X(v), 214 + (9 if v.denominator == 1 else 5)))
    if v.denominator == 1:
        g.append(yazi(X(v), 241, imz(v), KK, 16))
g.append(daire(X(Q(-5, 4)), 214, 7, K) + daire(X(Q(3, 4)), 214, 7, A, A))
g.append(kesir_svg(X(Q(-5, 4)), 183, -5, 4, K, 15) + kesir_svg(X(Q(3, 4)), 183, 3, 4, A, 15))
g.append(yazi(340, 268, 'Her 1 birim 4 eş parçaya ayrıldı.', SOLUK, 13))
S3 = svg(680, 276, *g)
assert Q('1.7') == Q(17, 10) and Q('0.25') == Q(1, 4) and -(2 + Q(1, 3)) == Q(-7, 3) and Q(12, 4) == 3
B3 = kutu(3, 'Rasyonel Sayılar',
          f'a ve b tam sayı, b ≠ 0 iken {kesir("a","b")} biçiminde yazılabilen sayılar rasyonel sayıdır.',
          S3 + not_('Her doğal sayı bir tam sayı, her tam sayı da bir rasyonel sayıdır.'),
          ornek(1, f'−6 sayısını {kesir("a","b")} biçiminde yaz.', ['Paydaya 1 yaz.'], kk(-6, 1)),
          ornek(2, f'1,7 sayısını {kesir("a","b")} biçiminde yaz.', ['Virgülden sonra 1 basamak: payda 10'], kk(17, 10)),
          dene('0,25 sayısını en sade kesir olarak yaz.', '1/4') + dene(f'−2 {kesir(1,3)} sayısını bileşik kesir olarak yaz.', '−7/3')
          + dene(f'{kesir(12,4)} bir doğal sayı mıdır?', 'Evet, 3')
          + hata(f'{kesir(5,0)} için ne söylenir?', '0’a eşit', 'tanımsız', f'Payda 0 olamaz. Pay 0 olabilir: {kesir(0,5)} = 0.'))


# ================= 4. Sonlu ve devirli =================
def bolme(x0, kesr, adimlar, sonuc, renk, alt):
    g = [dik(x0, 4, 320, 196, '#fff', renk, 1.6, 12), yazi(x0 + 160, 28, kesr, KK, 17)]
    for i, (bolunen, rakam, kalan) in enumerate(adimlar):
        y = 42 + i * 34
        g.append(dik(x0 + 14, y, 292, 28, KA if renk == K else AA, renk, 1, 6))
        g.append(yazi(x0 + 26, y + 19, f'{bolunen} içinde: {rakam} kez', KK, 14, 'start') + yazi(x0 + 296, y + 19, f'kalan {kalan}', renk, 14, 'end'))
    g.append(yazi(x0 + 160, 164, sonuc, renk, 20) + yazi(x0 + 160, 188, alt, SOLUK, 13))
    return ''.join(g)


def bol(a, b, n):
    out, r = [], a
    for _ in range(n):
        r *= 10
        out.append((r, r // b, r % b))
        r %= b
    return out


a1, a2 = bol(1, 4, 2), bol(1, 3, 3)
assert a1[-1][2] == 0 and [x[1] for x in a1] == [2, 5] and [x[2] for x in a2] == [1, 1, 1]
g = [bolme(10, '1 ÷ 4  (sonlu)', a1, '0,25', K, 'Kalan 0 oldu, bölme bitti.'),
     bolme(350, '1 ÷ 3  (devirli)', a2, '0,333… = 0,<tspan text-decoration="overline">3</tspan>', A, 'Kalan hep 1: rakam tekrar eder.')]
# 0,999…
X = lambda v: 60 + (v - 0.8) / 0.2 * 560
g.append(eksen(40, 640, 268))
for v, m in ((0.8, '0,8'), (0.9, '0,9'), (1.0, '1')):
    g.append(cz(X(v), 260, X(v), 276) + yazi(X(v), 296, m, KK, 15))
g.append(daire(X(0.9), 268, 5, K) + daire(X(0.99), 268, 4, A, A))
g.append(yazi(X(0.99) - 8, 250, '0,99', A, 14))
g.append(yazi(340, 226, '1’e uzaklık: 0,1 → 0,01 → 0,001 → …', KK, 15))
S4 = svg(680, 304, *g)
assert Q(7, 8) == Q('0.875') and Q(3, 5) == Q('0.6') and Q(-5, 4) == Q('-1.25')
assert [x[1] for x in bol(2, 11, 4)] == [1, 8, 1, 8] and [x[1] for x in bol(4, 9, 3)] == [4, 4, 4] and [x[1] for x in bol(1, 6, 3)] == [1, 6, 6]
B4 = kutu(4, 'Sonlu ve Devirli Ondalık Gösterim',
          'Payı paydaya böl: kalan 0 olursa ondalık gösterim sonludur, kalanlar tekrar ederse devirlidir.',
          S4 + not_('9’lar hiç bitmediği için 0,999… ile 1 arasında boşluk kalmaz: 0,999… = 1'),
          ornek(1, f'{kesir(7,8)} sayısının ondalık gösterimi nedir?', ['7 ÷ 8 bölmesinde kalan 0 olur.'], '0,875 (sonlu)'),
          ornek(2, f'{kesir(2,11)} sayısının ondalık gösterimi nedir?', ['2 ÷ 11 = 0,1818… ; “18” tekrar eder.'], dv('0,', '18')),
          dene(f'{kesir(3,5)} sayısını ondalık yaz.', '0,6') + dene(f'{kesir(4,9)} sayısını ondalık yaz.', dv('0,', '4'))
          + dene(f'{kk(-5,4)} sayısını ondalık yaz.', '−1,25')
          + hata('0,1666… nasıl yazılır?', dv('0,', '16'), dv('0,1', '6'), 'Çizgi yalnız tekrar eden rakamın üstüne konur.'))

# ================= 5. Karşılaştırma =================
g = []
X = lambda v: 80 + (float(v) + 1) * 520
g.append(eksen(50, 630, 70))
for i in range(5):
    v = Q(i, 4) - 1
    g.append(cz(X(v), 62, X(v), 78))
g.append(yazi(X(-1), 100, '−1', KK, 17) + yazi(X(0), 100, '0', KK, 17))
g.append(daire(X(Q(-3, 4)), 70, 7, K) + daire(X(Q(-1, 2)), 70, 7, K))
g.append(kesir_svg(X(Q(-3, 4)), 36, -3, 4, K, 15) + kesir_svg(X(Q(-1, 2)), 36, -1, 2, K, 15))
# büyüteç: -3/4 ile -1/2 arası
g.append(f'<path d="M{X(Q(-3,4))} 80L80 168M{X(Q(-1,2))} 80L600 168" stroke="#85b4bd" stroke-width="1.4" stroke-dasharray="5 4" fill="none"/>')
g.append(dik(50, 140, 580, 100, '#ecf9fb', K, 1.4, 14))
g.append(cz(80, 172, 600, 172, KOYU, 1.7))
for x, a, b, r in ((80, -6, 8, K), (340, -5, 8, A), (600, -4, 8, K)):
    g.append(daire(x, 172, 8, r, r) + kesir_svg(x, 205, a, b, r, 16))
g.append(yazi(210, 160, 'büyüteçle bak', SOLUK, 13))
g.append(yazi(90, 268, '← küçük', SOLUK, 15, 'start') + yazi(590, 268, 'büyük →', SOLUK, 15, 'end'))
S5 = svg(680, 276, *g)
assert Q(-3, 4) == Q(-6, 8) < Q(-5, 8) < Q(-4, 8) == Q(-1, 2) and Q(-2, 3) == Q(-10, 15) < Q(-9, 15) == Q(-3, 5)
assert Q('0.3') < Q('0.35') < Q('0.4') and Q(5, 6) > Q(7, 9) and Q(1, 5) < Q(3, 10) < Q(2, 5) and Q('-0.3') > Q('-0.8')
B5 = kutu(5, 'Karşılaştırma ve Sıralama',
          'Sayı doğrusunda sağdaki sayı daha büyüktür; iki rasyonel sayı arasında her zaman başka bir rasyonel sayı vardır.',
          S5 + not_(f'{kk(-3,4)} &lt; {kk(-5,8)} &lt; {kk(-1,2)}'),
          ornek(1, f'{kk(-2,3)} ile {kk(-3,5)} sayılarını karşılaştır.', [f'{kk(-10,15)} ve {kk(-9,15)}'], f'{kk(-2,3)} &lt; {kk(-3,5)}'),
          ornek(2, '0,3 ile 0,4 arasında bir rasyonel sayı yaz.', ['0,30 ile 0,40 diye düşün.'], 'Örneğin 0,35'),
          dene('−7 ve −2 sayılarından hangisi büyüktür?', '−2') + dene(f'{kesir(5,6)} mı büyük, {kesir(7,9)} mu?', '5/6')
          + dene(f'{kesir(1,5)} ile {kesir(2,5)} arasında bir rasyonel sayı yaz.', 'örneğin 3/10')
          + hata('−0,8 ile −0,3 karşılaştırılırsa', '−0,8 &gt; −0,3', '−0,3 &gt; −0,8', 'Negatif sayılarda 0’a yakın olan büyüktür.'))


# ================= 6. Toplama ve çıkarma: sayma pulu =================
def pul(x, y, art, silik=False):
    r, d = (K, KA) if art else (A, AA)
    return daire(x, y, 17, d, r, 2) + yazi(x, y + 7, '+' if art else '−', r, 22)


g = [yazi(20, 22, '(+3) + (−5) = −2', KK, 18, 'start')]
for i in range(5):
    x = 52 + i * 50
    if i < 3:
        g.append(pul(x, 56, True) + dik(x - 22, 34, 44, 94, 'none', SOLUK, 1.4, 20))
    g.append(pul(x, 104, False))
g.append(yazi(102, 152, '3 sıfır çifti (her biri 0)', SOLUK, 13))
g.append(yazi(227, 152, '2 eksi kaldı', A, 13))
g.append(cz(318, 10, 318, 250, '#a9d6de'))
g.append(yazi(340, 22, '(+2) − (−3) = +5', KK, 18, 'start'))
for i in range(2):
    g.append(pul(362 + i * 44, 80, True))
for i in range(3):
    x = 470 + i * 50
    g.append(dik(x - 22, 34, 44, 94, '#fff', SOLUK, 1.4, 20) + pul(x, 56, True) + pul(x, 104, False))
g.append(f'<path d="M446 134h148" stroke="{A}" stroke-width="2"/><path d="M520 138v28" stroke="{A}" stroke-width="2.4"/><path d="M520 172l-6 -11h12z" fill="{A}"/>')
g.append(yazi(532, 160, '3) 3 eksiyi al', A, 14, 'start'))
g.append(yazi(340, 152, '1) 2 artı koy', SOLUK, 12, 'start') + yazi(656, 22, '2) 3 sıfır çifti ekle', SOLUK, 12, 'end'))
for i in range(5):
    g.append(pul(410 + i * 42, 206, True))
g.append(yazi(494, 245, '5 artı kaldı', K, 14))
g.append(yazi(150, 205, 'Zıt işaretli bir çift', KK, 14) + yazi(150, 228, '(+1) + (−1) = 0', K, 17))
S6 = svg(660, 254, *g)
assert 3 + (-5) == -2 and 2 - (-3) == 5 and -8 + -6 == -14 and 4 - 11 == -7 and -9 + 15 == 6 and -3 - 8 == -11 and 7 - (-12) == 19 and -5 - (-9) == 4
B6 = kutu(6, 'Tam Sayılarda Toplama ve Çıkarma',
          'Bir tam sayıyı çıkarmak, o sayının toplamaya göre tersini (zıt işaretlisini) eklemektir.',
          S6 + not_('a − b = a + (−b). Toplamada işaretler aynıysa mutlak değerleri topla, ortak işareti yaz; farklıysa büyük mutlak değerden küçüğünü çıkar, büyüğün işaretini yaz.'),
          ornek(1, '(−8) + (−6) kaçtır?', ['İkisi de eksi: 8 + 6 = 14 tane eksi'], '−14'),
          ornek(2, '4 − 11 kaçtır?', ['4 + (−11)'], '−7'),
          dene('(−9) + 15 kaçtır?', '6') + dene('(−3) − 8 kaçtır?', '−11') + dene('7 − (−12) kaçtır?', '19')
          + hata('(−5) − (−9) kaçtır?', '−14', '4', '(−9) çıkarılırken +9 eklenir: (−5) + 9 = 4.'))

# ================= 7. Çarpma ve bölme: örüntü =================
g = []
for i, n in enumerate((3, 2, 1, 0, -1, -2, -3)):
    y = 6 + i * 36
    c = n * -4
    r, d = (A, AA) if c < 0 else ((SOLUK, '#fff') if c == 0 else (K, KA))
    a = str(n) if n >= 0 else f'({imz(n)})'
    g.append(dik(40, y, 250, 30, d, r, 1.3, 7) + yazi(68, y + 21, f'{a} × (−4)', KK, 16, 'start') + yazi(190, y + 21, '=', KK, 16)
             + yazi(266, y + 21, ('+' if c > 0 else '') + imz(c), r, 17, 'end'))
    if i < 6:
        g.append(f'<path d="M298 {y+17}q26 18 0 36" fill="none" stroke="{K}" stroke-width="2"/><path d="M294 {y+55}l11 -8v10z" fill="{K}"/>')
        g.append(yazi(318, y + 40, '+4', K, 14, 'start'))
g.append(yazi(505, 40, 'İşaret tablosu', KK, 17))
for i, (m, r, d) in enumerate((('(+) × (+) = (+)', K, KA), ('(−) × (−) = (+)', K, KA), ('(+) × (−) = (−)', A, AA), ('(−) × (+) = (−)', A, AA))):
    g.append(dik(400, 56 + i * 40, 210, 32, d, r, 1.3, 7) + yazi(505, 78 + i * 40, m, KK, 17))
g.append(yazi(505, 236, 'Bölmede de aynı tablo geçerli.', SOLUK, 13))
S7 = svg(660, 258, *g)
assert -7 * 8 == -56 and -45 / -9 == 5 and 6 * -11 == -66 and -12 * -5 == 60 and -84 / 7 == -12
B7 = kutu(7, 'Tam Sayılarda Çarpma ve Bölme',
          'İşaretler aynıysa çarpım ve bölüm pozitif, farklıysa negatiftir (sıfıra bölme yapılmaz).',
          S7 + not_('Birinci sayı 1 azaldıkça sonuç 4 artıyor; örüntü bozulmadan sürünce (−) × (−) = (+) çıkar.'),
          ornek(1, '(−7) × 8 kaçtır?', ['İşaretler farklı: eksi'], '−56'),
          ornek(2, '(−45) ÷ (−9) kaçtır?', ['İşaretler aynı: artı'], '5'),
          dene('6 × (−11) kaçtır?', '−66') + dene('(−12) × (−5) kaçtır?', '60') + dene('(−84) ÷ 7 kaçtır?', '−12')
          + hata('(−6) × (−3) kaçtır?', '−18', '18', 'İki eksi sayının çarpımı pozitiftir.'))

# ================= 8. Rasyonel toplama-çıkarma =================
X = lambda i: 340 + i * 80          # i: altıda bir sayısı
g = [eksen(70, 610, 130)]
for i in range(-3, 4):
    g.append(cz(X(i), 122, X(i), 138))
    g.append(yazi(X(i), 162, '0', KK, 17) if i == 0 else kesir_svg(X(i), 162, i, 6, KK, 14))
g.append(yay(X(0), X(3), 118, 36, K) + yay(X(3), X(-1), 112, 48, A))
g.append(yazi(X(1.5), 105, '+3/6', K, 16) + yazi(X(1), 48, '−4/6 (sola 4 adım)', A, 16))
g.append(daire(X(-1), 130, 9, '#fff', A, 3))
g.append(yazi(340, 208, 'Her adım 1/6. Sonuç: 0’ın 1 adım solu = −1/6', KK, 15))
S8 = svg(680, 216, *g)
assert Q(1, 2) - Q(2, 3) == Q(-1, 6) and Q(-3, 5) + Q(1, 10) == Q(-1, 2) and Q(1, 4) - Q(5, 6) == Q(-7, 12)
assert Q(2, 7) + Q(3, 7) == Q(5, 7) and Q(-1, 3) - Q(1, 6) == Q(-1, 2) and Q(3, 4) - Q(-1, 8) == Q(7, 8) and Q(1, 2) + Q(1, 3) == Q(5, 6)
B8 = kutu(8, 'Rasyonel Sayılarda Toplama ve Çıkarma',
          'Önce paydaları eşitle, sonra payları işaretleriyle topla ya da çıkar; ortak payda aynı kalır.',
          not_(f'{kesir(1,2)} − {kesir(2,3)} = {kesir(3,6)} − {kesir(4,6)} = {kk(-1,6)}') + S8,
          ornek(1, f'{kk(-3,5)} + {kesir(1,10)} kaçtır?', [f'{kk(-6,10)} + {kesir(1,10)} = {kk(-5,10)}'], kk(-1, 2)),
          ornek(2, f'{kesir(1,4)} − {kesir(5,6)} kaçtır?', [f'{kesir(3,12)} − {kesir(10,12)}'], kk(-7, 12)),
          dene(f'{kesir(2,7)} + {kesir(3,7)} kaçtır?', '5/7') + dene(f'{kk(-1,3)} − {kesir(1,6)} kaçtır?', '−1/2')
          + dene(f'{kesir(3,4)} − ({kk(-1,8)}) kaçtır?', '7/8')
          + hata(f'{kesir(1,2)} + {kesir(1,3)} kaçtır?', kesir(2, 5), kesir(5, 6), 'Paydalar toplanmaz; önce 6’da eşitlenir.'))

# ================= 9. Rasyonel çarpma-bölme =================
g = [yazi(165, 20, '2/3 × 4/5 = 8/15', KK, 18)]
for i in range(5):
    for j in range(3):
        dolu = i < 4 and j < 2
        g.append(dik(40 + i * 50, 34 + j * 50, 50, 50, K if dolu else (KA if i < 4 else '#fff'), KK, 1.3))
g.append(cz(40, 134, 290, 134, A, 4) + cz(240, 34, 240, 184, A, 4))
g.append(yazi(165, 206, '15 eş parçanın 8’i koyu', SOLUK, 13))
g.append(cz(325, 10, 325, 210, '#a9d6de'))
g.append(yazi(500, 20, '3/4 ÷ 1/8 = 6', KK, 18))
g.append(yazi(356, 68, '3/4', K, 15, 'start'))
for i in range(8):
    g.append(dik(356 + i * 36, 78, 36, 40, K if i < 6 else '#fff', KK, 1.4))
for i in range(6):
    g.append(yazi(374 + i * 36, 104, i + 1, '#fff', 16))
    g.append(yazi(374 + i * 36, 138, '1/8', KK, 12))
g.append(yazi(500, 176, '3/4’ün içinde 6 tane 1/8 var.', KK, 14))
g.append(yazi(500, 206, '3/4 × 8 = 6', A, 17))
S9 = svg(660, 214, *g)
assert Q(2, 3) * Q(4, 5) == Q(8, 15) and Q(3, 4) / Q(1, 8) == 6 and Q(-3, 4) * Q(2, 9) == Q(-1, 6) and Q(2, 5) / Q(-4, 15) == Q(-3, 2)
assert Q(5, 7) * Q(7, 10) == Q(1, 2) and Q(-5, 8) / Q(-1, 4) == Q(5, 2) and 6 / Q(2, 3) == 9 and 4 / Q(1, 2) == 8
B9 = kutu(9, 'Rasyonel Sayılarda Çarpma ve Bölme',
          'Çarparken payları ve paydaları kendi aralarında çarp; bölerken bölenin çarpmaya göre tersiyle çarp.',
          S9 + not_('İşaret kuralı tam sayılardaki gibidir. Bölen 0 olamaz.'),
          ornek(1, f'({kk(-3,4)}) × {kesir(2,9)} kaçtır?', [f'işaret eksi: {kk(-6,36)}'], kk(-1, 6)),
          ornek(2, f'{kesir(2,5)} ÷ ({kk(-4,15)}) kaçtır?', [f'{kesir(2,5)} × ({kk(-15,4)}) = {kk(-30,20)}'], kk(-3, 2)),
          dene(f'{kesir(5,7)} × {kesir(7,10)} kaçtır?', '1/2') + dene(f'({kk(-5,8)}) ÷ ({kk(-1,4)}) kaçtır?', '5/2')
          + dene(f'6 ÷ {kesir(2,3)} kaçtır?', '9')
          + hata(f'4 ÷ {kesir(1,2)} kaçtır?', '2', '8', '4’ün içinde 8 tane yarım vardır.'))

# ================= 10. İşlem özellikleri =================
g = [yazi(170, 18, 'Değişme: 3 × 5 = 5 × 3', KK, 16)]
for i in range(5):
    for j in range(3):
        g.append(daire(44 + i * 24, 46 + j * 24, 9, KA, K))
for i in range(3):
    for j in range(5):
        g.append(daire(240 + i * 24, 34 + j * 24, 9, AA, A))
g.append(yazi(190, 76, '=', KK, 22))
g.append(yazi(92, 122, '3 sıra, 5’er', SOLUK, 12) + yazi(264, 160, '5 sıra, 3’er', SOLUK, 12))
g.append(cz(340, 10, 340, 164, '#a9d6de'))
g.append(yazi(505, 18, 'Birleşme', KK, 16))
g.append(dik(362, 34, 290, 46, '#ecf9fb', K, 1.3, 9) + yazi(507, 63, '(9 + 6) + (−6) = 9', KK, 17))
g.append(dik(362, 108, 290, 46, KA, K, 1.3, 9) + yazi(507, 137, '9 + [6 + (−6)] = 9', KK, 17))
g.append(yazi(507, 100, 'gruplama değişti, sonuç aynı', SOLUK, 13))
for i, (bas, f1, f2, r, d) in enumerate((('Etkisiz eleman', 'a + 0 = a', 'a × 1 = a', K, KA), ('Ters eleman', 'a + (−a) = 0', 'a × (1/a) = 1  (a ≠ 0)', A, AA))):
    x = 20 + i * 330
    g.append(dik(x, 178, 310, 82, d, r, 1.6, 12) + yazi(x + 155, 199, bas, r, 15) + yazi(x + 155, 224, f1, KK, 17) + yazi(x + 155, 249, f2, KK, 17))
S10 = svg(660, 264, *g)
assert (9 + 6) + -6 == 9 + (6 + -6) == 9 and -17 + 29 + 17 == 29 and 4 * Q(3, 4) - Q(5, 2) == Q(1, 2) and 25 * -7 * 4 == -700
B10 = kutu(10, 'İşlem Özellikleri ve Problem Çözme',
           'Toplamada ve çarpmada sayıların sırası da gruplaması da sonucu değiştirmez.',
           S10 + not_('Problemde: verilenleri yaz → işlemi seç → hesapla → sonucun mantıklı olup olmadığını kontrol et.'),
           ornek(1, '(−17) + 29 + 17 kaçtır?', ['Önce zıt sayılar: (−17) + 17 = 0'], '29'),
           ornek(2, f'{kesir(3,4)} L’lik 4 şişe meyve suyundan {kesir(5,2)} L içildi. Kaç L kaldı?', [f'4 × {kesir(3,4)} = 3', f'3 − {kesir(5,2)}'], f'{kesir(1,2)} L'),
           dene('25 × (−7) × 4 işlemini kolay yoldan yap.', '25 × 4 = 100, sonuç −700') + dene(f'{kk(-5,9)} sayısının toplamaya göre tersi nedir?', '5/9')
           + dene(f'{kk(-3,8)} sayısının çarpmaya göre tersi nedir?', '−8/3')
           + hata('Çıkarmada sayıların yeri değişirse', '10 − 4 = 4 − 10', '6 ≠ −6', 'Değişme özelliği çıkarma ve bölmede yoktur.'))

yaz(D, PID, 'Tam Sayılar ve Rasyonel Sayılar', 'Tam ve Rasyonel Sayılar – Konu Özeti',
    ['Tam sayılar', 'Mutlak değer', 'Rasyonel sayılar', 'Ondalık gösterim', 'Sıralama', 'Dört işlem', 'İşlem özellikleri'],
    '', 'TAM VE RASYONEL SAYILAR', [[B] for B in (B1, B2, B3, B4, B5, B6, B7, B8, B9, B10)], ders='7. Sınıf Matematik', tema='lgs')
