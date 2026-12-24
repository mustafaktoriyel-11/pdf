"""8. Sınıf (LGS) Geometrik Cisimler konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import pi
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, D)
sys.dont_write_bytecode = True
from ayt_ozet import *
from sekil import *

PID = 'lgs-geometrik-cisimler-konu-ozeti'
SOLUK = '#5f7378'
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


def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])


def not_(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def ciz(*sahne):
    return '<div style="display:flex;justify-content:space-around;align-items:flex-end;align-self:stretch">' + ''.join(
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:3px">{s}<b style="font-size:13px;color:{KK}">{a}</b></div>'
        for s, a in sahne) + '</div>'


def eleman(n):
    """n köşeli tabanlı prizmanın (yüz, ayrıt, köşe) sayısı, köşe/yüz listesinden sayılır."""
    V, F = prizma_v(cokgen(n, 1, 0), 1)
    E = {tuple(sorted((f[i], f[(i + 1) % len(f)]))) for f in F for i in range(len(f))}
    return len(F), len(E), len(V)


def eleman_p(n):
    V, F = piramit_v(n, 1, 1)
    E = {tuple(sorted((f[i], f[(i + 1) % len(f)]))) for f in F for i in range(len(f))}
    return len(F), len(E), len(V)


# ===== 1 prizmanın elemanları =====
def prz(n, h, don):
    s = S()
    P = cokyuzlu(s, prizma_v(cokgen(n, 58, 0), h), 0, 0, 1, don, 24)
    return s, P


s, P = prz(3, 96, 14)
s.yazi(0, min(y for _, y in P) - 9, 'taban', 14, A)
s3 = s.svg()
s, P = prz(5, 96, 8)
s.yazi(0, min(y for _, y in P) - 9, 'taban', 14, A)
s5 = s.svg()
s, P = prz(4, 96, 25)
i = max(range(4), key=lambda j: P[j][0])
s.yazi(P[i][0] + 8, (P[i][1] + P[i + 4][1]) / 2, 'yanal ayrıt', 13, A, 'start')
j = min(range(4, 8), key=lambda j: P[j][0])
s.daire(P[j], 4.5, A, A)
s.yazi(P[j][0] - 7, P[j][1] - 6, 'köşe', 13, A, 'end')
s4 = s.svg()
assert eleman(6) == (8, 18, 12) and eleman(5)[1] == 15 and eleman(8)[2] == 16 and eleman(7)[0] == 9 and eleman(4)[1] == 12
B1 = kutu(1, 'Dik Prizmanın Elemanları', 'İki eş ve paralel tabanı, dikdörtgen yan yüzleri vardır. Prizma, adını tabanından alır.',
          ciz((s3, 'Üçgen prizma'), (s4, 'Dörtgen prizma'), (s5, 'Beşgen prizma'))
          + ff('Taban n kenarlıysa: yüz = n + 2', 'ayrıt = 3n', 'köşe = 2n'),
          ornek(1, 'Altıgen prizmanın kaç yüzü vardır?', ['6 yan yüz + 2 taban'], '8'),
          ornek(2, '15 ayrıtı olan dik prizmanın tabanı hangi çokgendir?', ['3n = 15, n = 5'], 'Beşgen'),
          dene('Sekizgen prizmanın kaç köşesi vardır?', '16') + dene('9 yüzü olan dik prizmanın tabanı kaç kenarlıdır?', '7')
          + dene('Dörtgen prizmanın kaç ayrıtı vardır?', '12')
          + hata('Üçgen prizmanın yüz sayısı', '3', '5', 'Yalnız yan yüzler sayılmaz; 2 taban da yüzdür.'))

# ===== 2 prizmanın açınımı =====
s = S()
cokyuzlu(s, kutu_v(5, 3, 4), 0, 0, 22, 24, 24)
g1 = s.svg()
s = S()
kutu_acinim(s, 0, 0, 100, 60, 80)
for x, m in ((50, '5 cm'), (130, '3 cm'), (210, '5 cm'), (290, '3 cm')):
    s.yazi(x, 46, m, 14)
s.yazi(50, -25, 'taban', 13, A)
s.yazi(50, 115, 'taban', 13, A)
s.olcu((332, 0), (332, 80))
s.yazi(340, 45, '4 cm', 14, KK, 'start')
s.olcu((0, 156), (320, 156))
s.yazi(212, 177, 'taban çevresi = 16 cm', 14, A)
g2 = s.svg()
assert 2 * (5 + 3) == 16 and 3 * 6 == 18 and 2 + 4 == 6
B2 = kutu(2, 'Dik Prizmanın Açınımı', 'Açınım, cismin yüzlerinin kesilip düzleme serilmiş hâlidir. Katlayınca aynı cisim oluşur.',
          ciz((g1, 'Cisim'), (g2, 'Açınımı'))
          + not_('Yan yüzler yan yana bir dikdörtgen oluşturur: bir kenarı <b>taban çevresi</b>, öbür kenarı <b>prizmanın yüksekliği</b>dir.'),
          ornek(1, 'Tabanı 5 cm × 3 cm olan prizmada yan yüzlerin oluşturduğu dikdörtgenin uzun kenarı kaç cm’dir?', ['5 + 3 + 5 + 3'], '16 cm'),
          ornek(2, 'Üçgen prizma inşa etmek için hangi bölgelerden kaçar tane kesersin?', ['Tabanlar: üçgen', 'Yan yüzler: dikdörtgen'], '2 üçgen, 3 dikdörtgen'),
          dene('Beşgen prizmanın açınımında kaç dikdörtgen vardır?', '5')
          + dene('Taban kenarları 6 cm olan düzgün üçgen prizmada yan yüzler şeridinin uzunluğu kaç cm’dir?', '18')
          + dene('Küpün açınımında kaç kare bulunur?', '6')
          + hata('Açınımda iki tabanın yeri', 'ikisi şeridin aynı tarafında', 'biri üstte, biri altta', 'Aynı tarafa konan tabanlar katlanınca üst üste gelir.'))

# ===== 3 silindirin elemanları ve açınımı =====
s = S()
silindir(s, 0, 0, 55, 110, .4)
s.cz((0, -110), (55, -110), A, 2)
s.daire((0, -110), 3, A, A)
s.yazi(28, -115, 'r', 15, A)
s.olcu((72, -110), (72, 0))
s.yazi(80, -50, 'h', 16, KK, 'start')
s.yazi(0, 36, 'taban (daire)', 13, A)
g1 = s.svg()
s = S()
w = silindir_acinim(s, 0, 0, 30, 84)
s.cz((w / 2, -30), (w / 2 + 30, -30), A, 2)
s.yazi(w / 2 + 15, -36, 'r', 15, A)
s.yazi(w / 2, 48, 'yanal yüz', 14)
s.olcu((w + 14, 0), (w + 14, 84))
s.yazi(w + 22, 47, 'h', 16, KK, 'start')
s.yazi(w / 2 - 36, -10, '2πr', 16, A, 'end')
s.cz((0, 0), (w, 0), A, 3)
g2 = s.svg()
assert 2 * 3 * 5 == 30 and 2 * 3 * 2 == 12 and 48 / 6 == 8 and 2 * 7 == 14
B3 = kutu(3, 'Dik Silindirin Açınımı', 'İki eş daire tabanı ve eğri yanal yüzü vardır. Yanal yüz açılınca dikdörtgen olur.',
          ciz((g1, 'Dik silindir'), (g2, 'Açınımı')) + ff('Dikdörtgenin kenarları: 2πr ve h'),
          ornek(1, 'r = 5 cm ise açınımdaki dikdörtgenin taban dairesine değen kenarı kaç cm’dir? (π = 3)', ['2 · 3 · 5'], '30 cm'),
          ornek(2, 'Dikdörtgenin bir kenarı 48 cm’dir ve dairelere sarılıyor. r kaç cm’dir? (π = 3)', ['2 · 3 · r = 48'], '8 cm'),
          dene('r = 2 cm olan silindirin taban çevresi kaç cm’dir? (π = 3)', '12') + dene('Taban çapı 14 cm ise r kaç cm’dir?', '7')
          + dene('Silindirin kaç tane daire biçiminde yüzü vardır?', '2')
          + hata('Dikdörtgenin daireye değen kenarı', 'çap (2r)', 'çevre (2πr)', 'O kenar dairenin etrafına sarılır; boyu çevre kadardır.'))

# ===== 4 silindirin yüzey alanı =====
s = S()
w = silindir_acinim(s, 0, 0, 28, 80)
s.yazi(w / 2, -23, 'πr²', 16, A)
s.yazi(w / 2, 133 - 17, 'πr²', 16, A)
s.yazi(w / 2, 46, '2πr · h', 18)
g1 = s.svg(kat=1.15)
tam = lambda r, h: 2 * 3 * r * r + 2 * 3 * r * h
assert tam(3, 5) == 144 and 2 * 3 * 2 * 10 == 120 and tam(1, 4) == 30 and tam(5, 2) == 210 and 2 * 3 * 4 * 5 == 120
B4 = kutu(4, 'Silindirin Yüzey Alanı', 'Yüzey alanı, açınımdaki üç bölgenin alanları toplamıdır.',
          g1 + ff('A = 2πr² + 2πr · h') + not_('2πr²: iki daire &nbsp;|&nbsp; 2πr · h: yanal yüz'),
          ornek(1, 'r = 3 cm, h = 5 cm olan silindirin yüzey alanı kaç cm²’dir? (π = 3)', ['2 · 3 · 3² + 2 · 3 · 3 · 5', '54 + 90'], '144 cm²'),
          ornek(2, 'r = 2 cm, h = 10 cm olan silindirin yanal alanı kaç cm²’dir? (π = 3)', ['2 · 3 · 2 · 10'], '120 cm²'),
          dene('r = 1 cm, h = 4 cm ise yüzey alanı kaç cm²’dir? (π = 3)', '30') + dene('r = 5 cm, h = 2 cm ise yüzey alanı kaç cm²’dir? (π = 3)', '210')
          + dene('r = 4 cm, h = 5 cm ise yanal alan kaç cm²’dir? (π = 3)', '120')
          + hata('Kapalı silindirin yüzey alanı', 'πr² + 2πr · h', '2πr² + 2πr · h', 'Silindirin altı ve üstü olmak üzere iki tabanı vardır.'))

# ===== 5 silindirin hacmi =====
def hac(n, ad):
    s = S()
    if n:
        cokyuzlu(s, prizma_v(cokgen(n, 52, 0), 96), 0, 0, 1, 10, 22)
    else:
        silindir(s, 0, 0, 52, 96 * .927, .375)
    return s.svg(), ad


assert 3 * 9 * 7 == 189 and 3 * 2 ** 2 * 9 == 108 and 20 * 6 == 120 and 3 * 25 * 4 == 300 and 3 * 4 ** 2 * 10 == 480
B5 = kutu(5, 'Silindirin Hacmi', 'Prizmada hacim = taban alanı × yükseklik. Silindirde de aynı kural geçerlidir.',
          ciz(hac(4, 'Kare prizma'), hac(6, 'Altıgen prizma'), hac(14, '14 kenarlı'), hac(0, 'Silindir'))
          + not_('Tabanın kenar sayısı arttıkça prizma silindire benzer; taban daireye yaklaşır.') + ff('V = πr² · h'),
          ornek(1, 'r = 3 cm, h = 7 cm olan silindirin hacmi kaç cm³’tür? (π = 3)', ['3 · 3² · 7'], '189 cm³'),
          ornek(2, 'Taban çapı 4 cm, yüksekliği 9 cm olan silindirin hacmi kaç cm³’tür? (π = 3)', ['r = 2 cm', '3 · 2² · 9'], '108 cm³'),
          dene('Taban alanı 20 cm², yüksekliği 6 cm olan silindirin hacmi kaç cm³’tür?', '120')
          + dene('r = 5 cm, h = 4 cm ise hacim kaç cm³’tür? (π = 3)', '300')
          + dene('r = 4 cm, h = 10 cm ise hacim kaç cm³’tür? (π = 3)', '480')
          + hata('Çapı 6 cm, yüksekliği 2 cm (π = 3)', '3 · 6² · 2', '3 · 3² · 2', 'Formülde çap değil, yarıçap kullanılır.'))


# ===== 6 piramidin elemanları =====
def pir(n, don):
    s = S()
    P = cokyuzlu(s, piramit_v(n, 68, 120), 0, 0, 1, don, 24)
    return s, P


s, P = pir(3, 12)
s.daire(P[3], 4.5, A, A)
s.yazi(P[3][0] + 9, P[3][1] + 2, 'tepe', 13, A, 'start')
g3 = s.svg()
s, P = pir(4, 24)
T = P[4]
s.cz(T, (0, 0), A, 2, True)
s.daire((0, 0), 3.5, A, A)
s.yazi(6, -32, 'h', 16, A, 'start')
g4 = s.svg()
s, P = pir(6, 8)
g6 = s.svg()
assert eleman_p(5)[0] == 6 and eleman_p(4)[2] == 5 and eleman_p(6)[1] == 12 and eleman_p(8)[2] == 9 and eleman_p(3)[0] == 4
B6 = kutu(6, 'Dik Piramidin Elemanları', 'Bir çokgen tabanı, tek noktada (tepe) birleşen üçgen yan yüzleri vardır.',
          ciz((g3, 'Üçgen piramit'), (g4, 'Kare piramit'), (g6, 'Altıgen piramit'))
          + ff('yüz = n + 1', 'ayrıt = 2n', 'köşe = n + 1')
          + not_('<b>h (cisim yüksekliği):</b> tepeden tabana inen dik uzaklık. Düzgün tabanlı dik piramitte ayağı tabanın merkezidir.'),
          ornek(1, 'Beşgen piramidin kaç yüzü vardır?', ['5 yan yüz + 1 taban'], '6'),
          ornek(2, '5 köşeli piramidin tabanı hangi çokgendir?', ['n + 1 = 5, n = 4'], 'Dörtgen'),
          dene('Altıgen piramidin kaç ayrıtı vardır?', '12') + dene('Sekizgen piramidin kaç köşesi vardır?', '9')
          + dene('Üçgen piramidin kaç yüzü vardır?', '4')
          + hata('Kare piramidin köşe sayısı', '8', '5', 'Üst taban yoktur; 4 taban köşesi ve 1 tepe vardır.'))

# ===== 7 piramidin açınımı =====
s = S()
cokyuzlu(s, piramit_v(4, 68, 100), 0, 0, 1, 24, 24)
g1 = s.svg()
s = S()
B, U = piramit_acinim(s, 0, 0, 4, 70, 72)
s.yazi(0, 5, 'taban', 14, A)
g2 = s.svg()
assert 4 * 4 + 4 * 6 == 40 and 6 * 7 == 42
B7 = kutu(7, 'Dik Piramidin Açınımı', 'Açınımda ortada taban, tabanın her kenarında bir üçgen vardır.',
          ciz((g1, 'Kare piramit'), (g2, 'Açınımı'))
          + not_('Düzgün tabanlı dik piramidin yan yüzleri <b>eş ikizkenar üçgenlerdir</b>. Katlayınca üçgenlerin uçları tepede buluşur.'),
          ornek(1, 'Üçgen piramit inşa etmek için kaç üçgensel bölge gerekir?', ['1 taban + 3 yan yüz'], '4'),
          ornek(2, 'Taban ayrıtı 4 cm, yanal ayrıtı 6 cm olan kare piramidin iskeleti için kaç cm tel gerekir?', ['4 · 4 + 4 · 6'], '40 cm'),
          dene('Altıgen piramidin açınımında kaç üçgen yan yüz vardır?', '6')
          + dene('Taban ayrıtı 7 cm olan düzgün altıgen piramidin taban çevresi kaç cm’dir?', '42')
          + dene('Kare piramidin açınımında toplam kaç bölge vardır?', '5')
          + hata('Kare tabanın kenarı 8 cm, yan üçgenlerin yüksekliği 4 cm ise', 'piramit oluşur', 'piramit oluşmaz', 'Üçgenlerin uçları tabanın ortasında düz olarak buluşur.'))

# ===== 8 koni =====
s = S()
T, P, Q = koni(s, 0, 0, 45, 120, .3)
s.cz((0, -120), (0, 0), A, 2, True)
s.cz((0, 0), (45, 0), A, 2, True)
s.yazi(-7, -45, 'h', 16, A, 'end')
s.yazi(22, -5, 'r', 16, A)
s.yazi(Q[0] - 6, -68, 'a', 16, KK, 'start')
s.yazi(8, -122, 'tepe', 13, A, 'start')
g1 = s.svg()
s = S()
P, Q = koni_acinim(s, 0, 0, 36, 108)
s.yazi(0, 92, 'yay', 14, A)
s.yazi(P[0] / 2 - 8, P[1] / 2, 'a', 16, KK, 'end')
s.cz((0, 144), (36, 144), A, 2)
s.yazi(18, 139, 'r', 15, A)
g2 = s.svg()
assert 2 * 3 * 2 == 12 and 30 / (2 * 3) == 5 and 2 * 3 * 7 == 42 and 48 / 3 == 16
B8 = kutu(8, 'Dik Koni ve Açınımı', 'Daire tabanı, tepesi ve eğri yanal yüzü vardır. a: ana doğru, tepeyi taban çemberine birleştirir.',
          ciz((g1, 'Dik koni'), (g2, 'Açınımı: daire dilimi + daire'))
          + not_('Dilimin yayı taban çemberine sarılır. Dilimin yarıçapı koninin ana doğrusudur (a).') + ff('yay uzunluğu = taban çevresi = 2πr'),
          ornek(1, 'r = 2 cm olan koninin açınımındaki yay kaç cm’dir? (π = 3)', ['2 · 3 · 2'], '12 cm'),
          ornek(2, 'Açınımdaki yay 30 cm ise taban yarıçapı kaç cm’dir? (π = 3)', ['2 · 3 · r = 30'], '5 cm'),
          dene('a = 9 cm olan koninin açınımındaki dilimin yarıçapı kaç cm’dir?', '9') + dene('r = 7 cm olan koninin açınımındaki yay kaç cm’dir? (π = 3)', '42')
          + dene('Açınımdaki yay 48 cm ise taban çapı kaç cm’dir? (π = 3)', '16')
          + hata('Açınımdaki dilimin yarıçapı', 'h (yükseklik)', 'a (ana doğru)', 'Yanal yüz açılınca tepeden çembere giden a uzunlukları görünür.'))

yaz(D, PID, 'Geometrik Cisimler', 'Geometrik Cisimler – Konu Özeti',
    ['Dik prizma', 'Dik silindir', 'Silindirin alanı ve hacmi', 'Dik piramit', 'Dik koni', 'Açınımlar'],
    '', 'GEOMETRİK CİSİMLER', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
