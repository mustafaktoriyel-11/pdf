"""8. Sınıf (LGS) Üçgenler konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import cos, sin, radians, sqrt
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, D)
sys.dont_write_bytecode = True
from ayt_ozet import kutu, ornek, formul, yaz, YOK, VAR
from cizim import *

PID = 'lgs-ucgenler-konu-ozeti'
SAYAC = [0]


def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])


def kosul(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def hata(durum, yanlis, dogru, neden):
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


def dene(soru, cevap):
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K}">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            + f'<div style="flex:1;min-height:50px;display:flex;flex-direction:column;margin:0 12px 10px;border:1px dashed #9fc9d1;border-radius:10px;'
              f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


# ============ 1. Kenarortay, açıortay, yükseklik: aynı üçgende üç ayrı çizim ============
def yardimci(x, tur):
    gA, gB, gC = (2.2, 6), (0, 0), (9, 0)
    D_ = {'kenarortay': orta(gB, gC), 'açıortay': aciortay_ayagi(gA, gB, gC), 'yükseklik': izdusum(gA, gB, gC)}[tur]
    a, b, c, d = sigdir([gA, gB, gC, D_], x + 16, 46, 178, 122)
    m = agirlik([a, b, c])
    g = cok([a, b, c]) + cz(a, d, A, 2.8) + nokta(d, A)
    if tur == 'kenarortay':
        g += cizgicik(b, d, 2) + cizgicik(d, c, 2)
        alt = '|BD| = |DC|'
    elif tur == 'açıortay':
        g += yay(a, b, d, 23) + yay(a, d, c, 28)
        alt = 'A açısı iki eş açı olur'
    else:
        g += dik_isaret(d, a, c)
        alt = '[AD] ⊥ [BC]'
    g += kose(a, m, 'A') + kose(b, m, 'B', 11) + kose(c, m, 'C', 11) + yazi(d[0], d[1] + 19, 'D', 15, KOYU)
    return g + yazi(x + 105, 18, tur, 17, K) + yazi(x + 105, 210, alt, 13.5, KK)


S1 = svg(650, 218, yardimci(0, 'kenarortay'), yardimci(220, 'açıortay'), yardimci(440, 'yükseklik'))

assert 16 / 2 == 8 and 2 * 27 == 54 and 90 - 0 == 90
B1 = kutu(1, 'Kenarortay, Açıortay, Yükseklik',
          'Üçünün de bir ucu köşededir. Kenarortay karşı kenarı ortalar, açıortay köşedeki açıyı ortalar, yükseklik karşı kenara (ya da uzantısına) dik iner.',
          S1,
          ornek(1, '[AD] kenarortay ve |BC| = 16 cm ise |BD| kaç cm’dir?', ['D, [BC]’nin orta noktasıdır: 16 : 2'], '8 cm'),
          ornek(2, '[AE] açıortay ve m(BAE) = 27° ise m(BAC) kaç derecedir?', ['İki eş parça: 27° + 27°'], '54°'),
          dene('[BK] kenarortay ve |AK| = 6 cm ise |AC| kaç cm’dir?', '12 cm')
          + dene('m(BCA) = 76° ve [CL] açıortay ise m(ACL) kaçtır?', '38°')
          + dene('[CH] yükseklik ise [CH] ile [AB] arasındaki açı kaç derecedir?', '90°')
          + hata('Kenarortay çizilince', 'Açı iki eş parça olur.', 'Kenar iki eş parça olur.', 'Açıyı ortalayan açıortaydır; adı neyi böldüğünü söyler.'))


# ============ 2. Özel üçgenler ============
def ikizkenar():
    a, b, c, h = sigdir([(3, 5.2), (0, 0), (6, 0), (3, 0)], 30, 42, 170, 140)
    m = agirlik([a, b, c])
    g = cok([a, b, h], ACIK) + cok([a, h, c], DOLGU) + cz(a, h, A, 3)
    g += cizgicik(a, b) + cizgicik(a, c) + cizgicik(b, h, 2) + cizgicik(h, c, 2) + dik_isaret(h, a, c)
    g += yay(a, b, h, 30) + yay(a, h, c, 36) + kose(a, m, 'A') + kose(b, m, 'B') + kose(c, m, 'C') + yazi(h[0], h[1] + 19, 'H', 15, KOYU)
    return g + yazi(115, 14, 'İkizkenar (|AB| = |AC|)', 14, K) + yazi(115, 224, '[AH]: üçü birden', 13.5, A)


def diktaban():
    a, b, c = sigdir([(0, 0), (4.6, 0), (0, 3.6)], 255, 45, 140, 125)
    h = izdusum(a, b, c)
    m = agirlik([a, b, c])
    g = cok([a, b, c]) + cz(a, h, A, 2.8) + dik_isaret(h, a, b, 9) + dik_isaret(a, b, c)
    g += kose(a, m, 'A') + kose(b, m, 'B') + kose(c, m, 'C') + yazi(h[0] + 12, h[1] - 7, 'H', 15, KOYU)
    return g + yazi(325, 14, 'Dik üçgen', 14, K) + yazi(325, 204, 'İki yükseklik dik kenardır;', 13, KK) + yazi(325, 222, 'üçüncüsü [AH].', 13, KK)


def genis():
    gA, gB, gC = (2, 3.8), (3.6, 0), (7.4, 0)
    gH = (gA[0], 0)
    a, b, c, h = sigdir([gA, gB, gC, gH], 462, 45, 165, 125)
    m = agirlik([a, b, c])
    g = cok([a, b, c]) + cz(h, b, SOLUK, 1.8, True) + cz(a, h, A, 2.8) + dik_isaret(h, a, c)
    g += kose(a, m, 'A') + yazi(b[0], b[1] + 19, 'B', 15, KOYU) + kose(c, m, 'C') + yazi(h[0] - 4, h[1] + 19, 'H', 15, KOYU)
    return g + yazi(545, 14, 'Geniş açılı üçgen', 14, K) + yazi(545, 204, 'Yükseklik üçgenin', 13, KK) + yazi(545, 222, 'dışına düşebilir.', 13, KK)


S2 = svg(650, 228, ikizkenar(), diktaban(), genis())
assert 14 / 2 == 7 and 44 / 2 == 22 and 90 - 35 == 55
B2 = kutu(2, 'Özel Üçgenlerde Yardımcı Elemanlar',
          'İkizkenar üçgende tepe köşesinden tabana çizilen yükseklik, aynı zamanda kenarortay ve açıortaydır.<br>Eşkenar üçgende bu, her köşe için geçerlidir.',
          S2,
          ornek(1, '|AB| = |AC|, [AH] yükseklik, |BC| = 14 cm ise |HC| kaçtır?', ['Yükseklik tabanı ortalar.'], '7 cm'),
          ornek(2, '|AB| = |AC|, [AH] yükseklik, m(BAC) = 44° ise m(BAH) kaçtır?', ['Yükseklik açıortaydır: 44° : 2'], '22°'),
          dene('|KL| = |KM| olan üçgende [KN] açıortay ise m(KNL) kaç derecedir?', '90°')
          + dene('|AB| = |AC|, [AH] kenarortay, m(ABC) = 55° ise m(BAH) kaçtır?', '35°')
          + dene('Dik üçgende dik kenarlar 9 cm ve 4 cm. 9 cm’lik kenara ait yükseklik kaçtır?', '4 cm')
          + hata('İkizkenar üçgende taban köşesinden çizilen açıortay', 'Kesin kenarortaydır.', 'Olmak zorunda değil.', 'Üçünün çakışması tepe köşesi içindir.'))


# ============ 3. Üçgen eşitsizliği: menteşeli iki çubuk ============
def mentese(x, derece, ad, alt):
    s = 24
    o = (x + 80, 140)
    b = (o[0] + 5 * s, o[1])
    c = (o[0] + 3 * s * cos(radians(derece)), o[1] - 3 * s * sin(radians(derece)))
    g = cz(o, b, K, 7)
    if derece in (0, 180):
        c2 = (c[0], o[1] - 12)
        g += cz((o[0], o[1] - 12), c2, A, 7) + yazi((o[0] + c[0]) / 2, o[1] - 23, '3', 16, A)
        # x: çubukların serbest uçları arasındaki yatay uzaklık
        y = o[1] - 52
        g += cz((c[0], y), (b[0], y), KOYU, 2, True) + cz((c[0], y - 6), (c[0], y + 6), KOYU, 1.6) + cz((b[0], y - 6), (b[0], y + 6), KOYU, 1.6)
        g += yazi((c[0] + b[0]) / 2, y - 9, 'x', 17, KOYU)
    else:
        g += cz(o, c, A, 7) + cz(c, b, KOYU, 2, True) + kenar(o, c, b, '3', renk=A, boy=16) + kenar(c, b, o, 'x', boy=17, renk=KOYU)
    g += nokta(o, KOYU, 5) + yazi((o[0] + b[0]) / 2, o[1] + 24, '5', 16, K)
    return g + yazi(x + 140, 20, ad, 14, KK) + yazi(x + 140, 196, alt, 15, K if 0 < derece < 180 else A)


S3 = svg(660, 208, mentese(-30, 0, 'Çubuklar üst üste', 'x = 5 − 3 = 2'), mentese(180, 75, 'Üçgen oluşur', '2 &lt; x &lt; 8'),
         mentese(410, 180, 'Çubuklar uç uca', 'x = 5 + 3 = 8'))


def olur(a, b, c):
    return a + b > c and a + c > b and b + c > a


assert not olur(5, 3, 2) and not olur(5, 3, 8) and olur(5, 3, 2.1) and olur(5, 3, 7.9)
assert len([x for x in range(1, 40) if olur(4, 9, x)]) == 7 and not olur(3, 4, 8) and olur(5, 7, 9)
assert [x for x in range(1, 40) if olur(6, 10, x)][-1] == 15 and [x for x in range(1, 40) if olur(12, 5, x)][0] == 8 and not olur(2, 2, 4)
B3 = kutu(3, 'Üçgen Eşitsizliği',
          'Her kenar, diğer iki kenarın toplamından küçük, farkından büyüktür.',
          S3 + ff('|b − c| &lt; a &lt; b + c') + kosul('a, b, c üçgenin kenar uzunlukları'),
          ornek(1, '3 cm, 4 cm ve 8 cm ile üçgen çizilebilir mi?', ['3 + 4 = 7 ve 7 &lt; 8'], 'Çizilemez'),
          ornek(2, 'İki kenarı 4 ve 9 olan üçgende üçüncü kenar kaç farklı tam sayı olabilir?', ['5 &lt; x &lt; 13 → 6, 7, …, 12'], '7'),
          dene('Kenarları 6 ve 10 olan üçgende üçüncü kenar en çok hangi tam sayıdır?', '15')
          + dene('Kenarları 12 ve 5 olan üçgende üçüncü kenar en az hangi tam sayıdır?', '8')
          + dene('2 cm, 2 cm, 4 cm ile üçgen çizilir mi?', 'Çizilmez')
          + hata('İki kenar 5 ve 3, üçüncü kenar x', 'x = 8 olabilir.', 'x &lt; 8 olmalı.', 'Toplama eşit olursa çubuklar düz çizgi olur, üçgen oluşmaz.'))

# ============ 4. Kenar – karşı açı ============
gA, gB, gC = acilardan(10, 72, 41)
assert round(180 - 72 - 41) == 67


def buyukluk():
    a, b, c = sigdir([gA, gB, gC], 120, 30, 420, 190)
    m = agirlik([a, b, c])
    R = ['#c0392b', '#007A91', '#a86400']  # büyük, orta, küçük
    g = cok([a, b, c], ACIK)
    g += cz(b, c, R[0], 6) + cz(a, b, R[1], 6) + cz(a, c, R[2], 6)
    g += yay(a, b, c, 30, '72°', R[0], 15, 17) + yay(c, a, b, 30, '67°', R[1], 15, 17) + yay(b, a, c, 46, '41°', R[2], 15, 19)
    g += kose(a, m, 'A') + kose(b, m, 'B') + kose(c, m, 'C')
    g += kenar(b, c, a, 'a: en uzun', 16, 15, R[0]) + kenar(a, c, b, 'b: en kısa', 16, 15, R[2]) + yazi((a[0] + b[0]) / 2, a[1] + 26, 'c: ortanca', 15, R[1])
    return g


S4 = svg(660, 260, buyukluk())
assert uzak(gB, gC) > uzak(gA, gB) > uzak(gA, gC)
assert 180 - 80 - 40 == 60 and 180 - 35 - 65 == 80
B4 = kutu(4, 'Kenar ve Karşısındaki Açı',
          'Büyük açının karşısında uzun kenar, küçük açının karşısında kısa kenar bulunur. Eş açıların karşısında eş kenarlar vardır.',
          S4 + ff('m(A) &gt; m(C) &gt; m(B) ise a &gt; c &gt; b'),
          ornek(1, 'm(A) = 80°, m(B) = 40° olan ABC üçgeninde kenarları sırala.', ['m(C) = 60°'], 'a &gt; c &gt; b'),
          ornek(2, 'm(D) = 35°, m(E) = 65° olan DEF üçgeninde en uzun kenar hangisidir?', ['m(F) = 80°, karşısı [DE]'], '[DE]'),
          dene('m(K) = 100° olan KLM üçgeninde en uzun kenar hangisidir?', '[LM]')
          + dene('|AB| = 9, |BC| = 7, |AC| = 8 ise en küçük açı hangi köşededir?', 'A köşesinde')
          + dene('Dik üçgende en uzun kenar hangi açının karşısındadır?', '90°’lik açının')
          + hata('En büyük açı A köşesinde ise en uzun kenar', '[AB]', '[BC]', 'Karşıdaki kenar, o köşeye değmeyen kenardır.'))


# ============ 5. Üçgen çizme ============
def kkk():
    s = 26
    a, b = (38, 178), (38 + 6 * s, 178)
    gA_, gB_, gC_ = kenarlardan(6, 4, 5)
    c = (a[0] + gC_[0] * s, a[1] - gC_[1] * s)
    g = cz(a, b, KK, 3) + cz(a, c, K, 2) + cz(b, c, K, 2)
    for o, r, renk in ((a, 5 * s, A), (b, 4 * s, A)):
        t = atan2(-(c[1] - o[1]), c[0] - o[0])
        p = (o[0] + r * cos(t - .28), o[1] - r * sin(t - .28))
        q = (o[0] + r * cos(t + .28), o[1] - r * sin(t + .28))
        g += f'<path d="M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 0 0 {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="{renk}" stroke-width="1.8"/>'
    g += nokta(c, A, 4) + yazi(38 + 3 * s, 198, '6 cm', 14) + kenar(a, c, b, '5 cm') + kenar(b, c, a, '4 cm')
    return g + yazi(115, 16, 'Üç kenar', 15, K) + yazi(115, 34, '(KKK)', 13, SOLUK) + yazi(115, 224, 'pergelle iki yay', 13)


def kak():
    a, b = (255, 178), (255 + 150, 178)
    c = (a[0] + 112 * cos(radians(55)), a[1] - 112 * sin(radians(55)))
    g = cok([a, b, c], ACIK, K) + cz(a, b, KK, 3) + cz(a, c, KK, 3) + yay(a, b, c, 24, '55°')
    g += yazi(330, 198, '6 cm', 14) + kenar(a, c, b, '4,48 cm'.replace('4,48', '4,5'))
    return g + yazi(330, 16, 'İki kenar, aradaki açı', 15, K) + yazi(330, 34, '(KAK)', 13, SOLUK) + yazi(330, 224, 'önce açı, sonra kollar', 13)


def aka():
    a, b = (470, 178), (470 + 156, 178)
    gA_, gB_, gC_ = acilardan(6, 65, 45)
    s = 26
    c = (a[0] + gC_[0] * s, a[1] - gC_[1] * s)
    g = cok([a, b, c], ACIK, K) + cz(a, b, KK, 3) + yay(a, b, c, 24, '65°') + yay(b, a, c, 30, '45°', uzakta=16)
    g += yazi(548, 198, '6 cm', 14)
    return g + yazi(548, 16, 'Bir kenar, iki açı', 15, K) + yazi(548, 34, '(AKA)', 13, SOLUK) + yazi(548, 224, 'iki ışın kesişir', 13)


from math import atan2
S5 = svg(660, 230, kkk(), kak(), aka())
# KAK şeklindeki kol: 112 px / 25 px = 4,48 ≈ 4,5 cm (6 cm = 150 px)
assert abs(112 / 25 - 4.5) < .03 and 180 - 65 - 45 == 70 and 180 - 50 - 60 == 70
B5 = kutu(5, 'Üçgen Çizmek İçin Hangi Bilgiler Yeter?',
          'Üç kenar; iki kenar ile aralarındaki açı; bir kenar ile iki ucundaki açı verilirse üçgenin biçimi ve büyüklüğü belirlenir.',
          S5 + kosul('Üç kenarda üçgen eşitsizliği, iki açıda toplamın 180°’den küçük olması gerekir.<br>Yalnız üç açı yetmez: biçim aynı kalsa da büyüklük değişir.'),
          ornek(1, '|DE| = 7 cm, |EF| = 5 cm, m(E) = 40° hangi türden bilgidir?', ['40°, verilen iki kenarın arasında.'], 'İki kenar, aradaki açı (KAK)'),
          ornek(2, '|KL| = 5 cm, |LM| = 5 cm, |KM| = 8 cm ile üçgen çizilir mi?', ['Üç kenar (KKK) ve 5 + 5 &gt; 8'], 'Çizilir'),
          dene('|KL| = 8 cm, m(K) = 30°, m(L) = 80° hangi türden bilgidir?', 'AKA')
          + dene('|AB| = 4 cm, |BC| = 6 cm, |AC| = 11 cm ile üçgen çizilir mi?', 'Çizilmez')
          + dene('KAK için |AB| ve |AC| verildiyse hangi açı gerekir?', 'A açısı')
          + hata('İki kenar ve bir açı verildiğinde', 'Açı fark etmez.', 'Aradaki açı gerekir.', 'Başka bir açıda aynı bilgilerle farklı üçgenler çıkabilir.'))


# ============ 6. Pisagor: aynı büyük kare, iki dizilim ============
def dizilim():
    a, b, s = 7, 3, 20
    n = a + b
    T = n * s

    def P(x0, x, y):
        return (x0 + x * s, 30 + T - y * s)

    g = ''
    for x0, sol in ((70, True), (390, False)):
        g += cok([P(x0, 0, 0), P(x0, n, 0), P(x0, n, n), P(x0, 0, n)], '#fff', KK, 2.5)
        if sol:
            # iki dikdörtgen, köşegenleriyle dört eş dik üçgen; kalan a² ve b²
            for tri in ([(a, 0), (n, 0), (n, a)], [(a, 0), (n, a), (a, a)], [(0, a), (a, a), (a, n)], [(0, a), (a, n), (0, n)]):
                g += cok([P(x0, *p) for p in tri], AA, A, 1.8)
            g += cok([P(x0, 0, 0), P(x0, a, 0), P(x0, a, a), P(x0, 0, a)], DOLGU)
            g += cok([P(x0, a, a), P(x0, n, a), P(x0, n, n), P(x0, a, n)], DOLGU)
            g += yazi(*P(x0, a / 2, a / 2 - .3), 'a²', 22) + yazi(*P(x0, a + b / 2, a + b / 2 - .3), 'b²', 18)
            g += yazi(*P(x0, a / 2, -1.1), 'a', 16, KOYU) + yazi(*P(x0, a + b / 2, -1.1), 'b', 16, KOYU)
        else:
            q = [(a, 0), (n, a), (b, n), (0, b)]
            for tri in ([(0, 0), q[0], q[3]], [q[0], (n, 0), q[1]], [q[1], (n, n), q[2]], [q[2], (0, n), q[3]]):
                g += cok([P(x0, *p) for p in tri], AA, A, 1.8)
            g += cok([P(x0, *p) for p in q], DOLGU) + yazi(*P(x0, n / 2, n / 2 - .3), 'c²', 24)
            g += yazi(*P(x0, a / 2, -1.1), 'a', 16, KOYU) + yazi(*P(x0, a + b / 2, -1.1), 'b', 16, KOYU)
            g += yazi(*P(x0, a * .52, b * .72), 'c', 16, A)
    g += yazi(330, 128, '=', 30, K)
    g += yazi(170, 18, 'kare − 4 üçgen = a² + b²', 14) + yazi(490, 18, 'kare − 4 üçgen = c²', 14)
    return g


S6 = svg(660, 260, dizilim())
assert 7**2 + 3**2 == (7 + 3)**2 - 4 * 7 * 3 / 2 and 10**2 + 24**2 == 26**2 and 41**2 - 9**2 == 40**2
assert 20**2 + 21**2 == 29**2 and 20**2 - 16**2 == 12**2 and 1 + 4 == 5
B6 = kutu(6, 'Pisagor Bağıntısı',
          'Dik üçgende dik kenarların karelerinin toplamı, hipotenüsün (90°’nin karşısındaki kenarın) karesine eşittir.',
          S6 + ff('a² + b² = c²') + kosul('a, b: dik kenarlar; c: hipotenüs. İki karedeki dört üçgen eştir.'),
          ornek(1, 'Dik kenarları 10 cm ve 24 cm olan dik üçgende hipotenüs kaçtır?', ['100 + 576 = 676'], '26 cm'),
          ornek(2, 'Hipotenüsü 41 cm, bir dik kenarı 9 cm olan üçgende diğer dik kenar?', ['1681 − 81 = 1600'], '40 cm'),
          dene('Kenarları 20 cm ve 21 cm olan dikdörtgenin köşegeni kaç cm’dir?', '29 cm')
          + dene('Hipotenüsü 20, bir dik kenarı 16 olan üçgende diğer dik kenar?', '12')
          + dene('Dik kenarları 1 cm ve 2 cm olan dik üçgende hipotenüs kaçtır?', '√5 cm')
          + hata('Dik kenarlar 3 ve 4 ise hipotenüs', '3 + 4 = 7', '√(9 + 16) = 5', 'Kareler toplanır, sonra karekök alınır.'))


# ============ 7. Üçgen dik mi? 6 ve 8 sabit, üçüncü kenar değişiyor ============
def dikmi(x, c, ad, iliski, renk):
    s = 14.5
    t = acos((36 + 64 - c * c) / 96)
    v = (x + 80, 150)
    p = (v[0] + 8 * s, v[1])
    q = (v[0] + 6 * s * cos(t), v[1] - 6 * s * sin(t))
    g = cok([v, p, q], ACIK) + cz(p, q, renk, 4)
    g += dik_isaret(v, p, q) if c == 10 else yay(v, p, q, 17, renk=renk)
    g += kenar(v, q, p, '6') + kenar(v, p, q, '8') + kenar(p, q, v, str(c), renk=renk, boy=17)
    return g + yazi(x + 105, 22, ad, 14.5, renk) + yazi(x + 105, 200, iliski, 14)


from math import acos
S7 = svg(660, 210, dikmi(-10, 9, 'Açı 90°’den küçük', '9² &lt; 6² + 8²', A), dikmi(215, 10, 'Dik açı', '10² = 6² + 8²', K),
         dikmi(440, 11, 'Açı 90°’den büyük', '11² &gt; 6² + 8²', '#c0392b'))
assert 9**2 < 100 == 10**2 < 11**2 and 7**2 + 24**2 == 25**2 and 4**2 + 5**2 != 6**2
assert 12**2 + 16**2 == 20**2 and 5**2 + 7**2 != 9**2 and 1 + 3 == 2**2
B7 = kutu(7, 'Bu Üçgen Dik mi?',
          'En uzun kenarın karesi, diğer iki kenarın kareleri toplamına eşitse üçgen dik üçgendir.',
          S7 + kosul('Dik açı, en uzun kenarın karşısındadır. Eşit değilse üçgen dik değildir.'),
          ornek(1, 'Kenarları 7, 24, 25 olan üçgen dik midir?', ['49 + 576 = 625 = 25²'], 'Evet, dik'),
          ornek(2, 'Kenarları 4, 5, 6 olan üçgen dik midir?', ['16 + 25 = 41, 6² = 36'], 'Hayır'),
          dene('Kenarları 12, 16, 20 olan üçgen dik midir?', 'Evet')
          + dene('Kenarları 5, 7, 9 olan üçgen dik midir?', 'Hayır')
          + dene('Kenarları 1, √3, 2 olan üçgen dik midir?', 'Evet')
          + hata('Kenarları 13, 5, 12 olan üçgende kontrol', '13² + 5² = 12²', '5² + 12² = 13²', 'Yalnız en uzun kenar eşitliğin tek başına kalan tarafında olur.'))


# ============ 8. Koordinat düzleminde uzaklık ============
def duzlem():
    s = 26
    ox, oy = 215, 246

    def P(x, y):
        return (ox + x * s, oy - y * s)

    g = ''
    for x in range(-1, 10):
        g += cz(P(x, -0.5), P(x, 8.5), '#cfe6ea', 1)
    for y in range(0, 9):
        g += cz(P(-1.5, y), P(9.5, y), '#cfe6ea', 1)
    g += cz(P(-1.7, 0), P(10, 0), KOYU, 1.5) + cz(P(0, -.7), P(0, 9), KOYU, 1.5)
    g += yazi(P(10.2, 0)[0], P(0, 0)[1] + 5, 'x', 14, KOYU) + yazi(P(0, 9.2)[0] + 11, P(0, 9)[1] + 6, 'y', 14, KOYU)
    for v in (1, 7):
        g += yazi(P(v, 0)[0], P(v, 0)[1] + 17, str(v), 13, KOYU)
    for v in (2, 7):
        g += yazi(P(0, v)[0] - 10, P(0, v)[1] + 5, str(v), 13, KOYU)
    a, b, c = P(1, 2), P(7, 7), P(7, 2)
    g += cz(a, c, A, 3) + cz(c, b, A, 3) + cz(a, b, K, 3.5) + dik_isaret(c, a, b)
    g += nokta(a, K, 5) + nokta(b, K, 5) + nokta(c, A, 4)
    g += yazi(a[0] - 8, a[1] - 9, 'A(1, 2)', 14, K, 'end') + yazi(b[0] + 10, b[1] - 6, 'B(7, 7)', 14, K, 'start')
    g += yazi((a[0] + c[0]) / 2, a[1] + 18, '7 − 1 = 6', 14, A) + yazi(c[0] + 10, (b[1] + c[1]) / 2 + 5, '7 − 2 = 5', 14, A, 'start')
    g += yazi((a[0] + b[0]) / 2 - 18, (a[1] + b[1]) / 2 - 8, '|AB| = ?', 15, K, 'end')
    g += yazi(570, 90, '|AB|² = 6² + 5²', 15, KK) + yazi(570, 118, '|AB| = √61', 16, K)
    return g


S8 = svg(660, 270, duzlem())
from math import dist
assert abs(dist((1, 2), (7, 7)) - sqrt(61)) < 1e-9 and dist((2, 1), (5, 5)) == 5 and dist((-3, 0), (0, 4)) == 5
assert dist((0, 0), (8, 15)) == 17 and dist((4, -1), (4, 6)) == 7 and dist((-2, 3), (4, -5)) == 10
B8 = kutu(8, 'Koordinat Düzleminde Uzaklık',
          'İki noktadan eksenlere paralel çizgiler çizip bir dik üçgen kur; sonra Pisagor bağıntısını kullan.',
          S8,
          ornek(1, 'A(2, 1) ile B(5, 5) arası kaç birimdir?', ['Dik kenarlar 3 ve 4'], '5 birim'),
          ornek(2, 'K(−2, 3) ile L(4, −5) arası kaç birimdir?', ['Dik kenarlar 6 ve 8'], '10 birim'),
          dene('(0, 0) ile (8, 15) arası kaç birimdir?', '17')
          + dene('(4, −1) ile (4, 6) arası kaç birimdir?', '7')
          + dene('(−3, 0) ile (0, 4) arası kaç birimdir?', '5')
          + hata('x = −2 ile x = 4 arasındaki yatay uzaklık', '4 − 2 = 2', '4 − (−2) = 6', 'Eksenin iki yanındaki uzaklıklar toplanır.'))

yaz(D, PID, 'Üçgenler', 'Üçgenler – Konu Özeti',
    ['Kenarortay, açıortay, yükseklik', 'Üçgen eşitsizliği', 'Kenar–açı ilişkisi', 'Üçgen çizimi', 'Pisagor bağıntısı', 'Koordinatta uzaklık'],
    '', 'ÜÇGENLER', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
