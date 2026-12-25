"""7. Sınıf Oran ve Doğru Orantı konu özeti (9 kutu, 9 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '7-sinif-oran-oranti-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
k = kesir


def tl(x):
    """tam sayı ya da ondalık: virgüllü yazım."""
    x = Q(x)
    return str(x.numerator) if x.denominator == 1 else str(float(x)).replace('.', ',')


def kr(x):
    x = Q(x)
    return k(x.numerator, x.denominator)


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
            f'<div style="flex:1;min-height:50px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def not_(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])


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
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def sag_ok(x1, x2, y, renk):
    return cz(x1, y, x2 - 8, y, renk, 2.2) + f'<path d="M{x2:g} {y:g}l-10 -5v10z" fill="{renk}"/>'


def yay(x1, x2, y, yuk, renk, m):
    """x1'den x2'ye üstten (yuk>0) ya da alttan (yuk<0) ok yayı ve etiketi."""
    s = -1 if yuk > 0 else 1
    ym = y + s * abs(yuk)
    g = f'<path d="M{x1:g} {y:g}Q{(x1+x2)/2:g} {ym:g} {x2:g} {y:g}" fill="none" stroke="{renk}" stroke-width="2"/>'
    g += f'<path d="M{x2:g} {y:g}l-10 {s*3}l5 {s*8}z" fill="{renk}"/>'
    ty = y + s * (abs(yuk) / 2 + 5) + (0 if s < 0 else 12)
    return g + yazi((x1 + x2) / 2, ty, m, renk, 14)


# ===== 1. Toplamsal ve çarpımsal: iki fidan, birim parçalar =====
def serit_(y, bas, son, ad):
    w = 34
    g = [yazi(10, y + 19, ad, KK, 15, 'start')]
    for i in range(son):
        g.append(dik(110 + i * w, y, w, 28, KA if i < bas else AA, KK if i < bas else A))
    g.append(yazi(110 + son * w + 10, y + 19, f'{son} cm', KK, 15, 'start'))
    return ''.join(g)


F1, F2 = (2, 6), (8, 12)
assert F1[1] - F1[0] == F2[1] - F2[0] == 4 and Q(F1[1], F1[0]) == 3 and Q(F2[1], F2[0]) == Q(3, 2)
S1 = svg(590, 178,
         yazi(10, 16, 'Başlangıçtaki boy: mavi  •  Uzayan kısım: sarı', SOLUK, 13, 'start'),
         serit_(30, *F1, 'Nane'), yazi(110, 80, '2 + 4 = 6', K, 15, 'start'), yazi(260, 80, '2 × 3 = 6', K, 15, 'start'),
         serit_(104, *F2, 'Fesleğen'), yazi(110, 154, '8 + 4 = 12', A, 15, 'start'), yazi(260, 154, '8 × 1,5 = 12', A, 15, 'start'))
o1a, o1b = 24, 6
o1c, o1d = (20, 60), (50, 100)
assert Q(o1c[1], o1c[0]) == 3 and Q(o1d[1], o1d[0]) == 2
assert (o1a - o1b, o1a // o1b) == (18, 4) and 18 - 6 == 12 and 18 // 6 == 3 and Q(15, 5) == 3 and Q(40, 20) == 2 and Q(15 + 5, 5 + 5) == 2
B1 = kutu(1, 'Toplamsal ve Çarpımsal Karşılaştırma',
          '“Ne kadar fazla?” sorusu toplamsal (fark), “Kaç katı?” sorusu çarpımsal (bölüm) karşılaştırmadır.',
          S1 + not_('İki fidan da 4 cm uzadı: toplamsal olarak eşitler. Ama nane boyunun 3 katına, fesleğen 1,5 katına çıktı.'),
          ornek(1, f'Kutuda {o1a} kırmızı, {o1b} siyah kalem var. Kırmızılar kaç fazla, kaç katı?',
                [f'Fark: {o1a} − {o1b} = {o1a-o1b}', f'Kat: {o1a} ÷ {o1b} = {o1a//o1b}'], f'{o1a-o1b} fazla, {o1a//o1b} katı'),
          ornek(2, f'Ali’nin kumbarası {o1c[0]} TL’den {o1c[1]} TL’ye, Su’nunki {o1d[0]} TL’den {o1d[1]} TL’ye çıktı. Kimin parası daha çok katlandı?',
                ['Ali: 60 ÷ 20 = 3 kat', 'Su: 100 ÷ 50 = 2 kat'], 'Ali’nin'),
          dene('18, 6’dan kaç fazladır ve 6’nın kaç katıdır?', '12 fazla, 3 katı')
          + dene('5 → 15 artışı mı, 20 → 40 artışı mı daha çok kat artırır?', '5 → 15')
          + dene('Ayşe 15, kardeşi 5 yaşında. 5 yıl sonra Ayşe, kardeşinin kaç katı yaşta olur?', '2 katı')
          + hata('4 sayısı 12 olursa kaç katına çıkar?', '8 katına', '3 katına', '8 farktır. Kat bulmak için bölersin: 12 ÷ 4.'))


# ===== 2. Oran: bilyeler =====
g = []
for i in range(8):
    g.append(daire(150 + i * 46 + (26 if i >= 3 else 0), 40, 18, KA if i < 3 else AA, KK if i < 3 else A, 2))
g.append(yazi(196, 80, '3 mavi', K, 15) + yazi(414, 80, '5 sarı', A, 15))
g.append(yazi(10, 46, 'Torbada', KK, 15, 'start'))
S2 = svg(590, 90, *g)
assert Q(12, 16) == Q(3, 4) and Q(90, 6) == 15 and Q(8, 10) == Q(4, 5) and Q(240, 4) == 60 and Q(300, 2000) == Q(3, 20) and Q(200, 50) == 4
B2 = kutu(2, 'Oran: Birimli ve Birimsiz',
          'Oran, iki çokluğu bölerek karşılaştırmaktır. a’nın b’ye oranı a/b ya da a : b yazılır (b sıfır olamaz).',
          S2 + ff(f'mavi : sarı = {k(3,5)}', f'mavi : tüm bilyeler = {k(3,8)}')
          + not_('<b>Birimsiz oran:</b> Aynı birimler sadeleşir (3 bilye : 5 bilye = 3/5).<br><b>Birimli oran:</b> Birimler farklıdır, yanına yazılır: 150 km ÷ 2 saat = 75 km/saat.'),
          ornek(1, 'Sınıfta 12 kız, 16 erkek öğrenci var. Kızların erkeklere oranı kaçtır?', [f'{k(12,16)} (4 ile sadeleştir)'], k(3, 4) + ' (birimsiz)'),
          ornek(2, '6 kg elma 90 TL’dir. Paranın kütleye oranını bul.', ['90 TL ÷ 6 kg'], '15 TL/kg (birimli)'),
          dene('Barınakta 8 kedi, 10 köpek var. Kedilerin köpeklere oranı?', '4/5')
          + dene('240 sayfalık kitap 4 günde okundu. Sayfa : gün oranı?', '60 sayfa/gün')
          + dene('300 gramın 2 kilograma oranı kaçtır?', '3/20')
          + hata('2 m’nin 50 cm’ye oranı', k(2, 50), '4', 'Önce aynı birime çevir: 200 cm : 50 cm = 4.'))


# ===== 3. Denk oranlar: çubuk, çift sayı doğrusu, tablo =====
def cubuk(y, n, renk, dolgu, ad):
    g = [yazi(8, y + 18, ad, KK, 14, 'start')]
    for i in range(n):
        g.append(dik(70 + i * 40, y, 40, 26, dolgu, renk) + yazi(90 + i * 40, y + 18, '?' if False else '1', KK, 13))
    return ''.join(g)


X = lambda i: 70 + i * 118
g = [cubuk(4, 2, K, KA, 'Mavi'), cubuk(34, 3, A, AA, 'Beyaz'),
     yazi(260, 39, 'Her 2 kutu mavi boyaya 3 kutu beyaz', KK, 13.5, 'start'),
     cz(70, 112, 560, 112, K, 2.4), cz(70, 150, 560, 150, A, 2.4),
     yazi(8, 110, 'Mavi', K, 14, 'start'), yazi(8, 162, 'Beyaz', A, 14, 'start')]
for i in range(5):
    g.append(cz(X(i), 105, X(i), 157, '#8aa3a9', 1.2, True))
    g.append(daire(X(i), 112, 4.5, K, K) + daire(X(i), 150, 4.5, A, A))
    g.append(yazi(X(i), 100, str(2 * i), K, 15) + yazi(X(i), 172, str(3 * i), A, 15))
    if i:
        assert Q(2 * i, 3 * i) == Q(2, 3)
S3 = svg(590, 178, *g)
assert Q(16, 20) == Q(4, 5) and Q(18, 24) == Q(3, 4) and Q(12, 28) == Q(3, 7) and Q(40, 16) == Q(5, 2) and Q(14, 21) == Q(8, 12) == Q(2, 3)
B3 = kutu(3, 'Denk Oranlar',
          'Bir oranın iki sayısını da aynı sayıyla (sıfır olmayan) çarpar ya da bölersen oran değişmez.',
          S3 + ff(f'{k(2,3)} = {k(4,6)} = {k(6,9)} = {k(8,12)}')
          + not_('Boyayı 2 kat yaparsan mavi de beyaz da 2 kat olur; renk aynı kalır.'),
          ornek(1, f'{k(4,5)} = {k("▢",20)} ise ▢ kaçtır?', ['5 × 4 = 20 olduğundan 4 × 4'], '16'),
          ornek(2, '18 : 24 oranını en sade biçimde yaz.', ['İki sayıyı da 6’ya böl'], '3 : 4'),
          dene(f'{k(3,7)} = {k(12,"▢")} ise ▢ kaçtır?', '28')
          + dene('40 : 16 oranını en sade biçimde yaz.', '5 : 2')
          + dene('14 : 21 ile 8 : 12 denk oranlar mıdır?', 'Evet (ikisi de 2 : 3)')
          + hata('2 : 3 oranına denk oran bul.', '4 : 5', '4 : 6', 'İki sayıya aynı sayıyı eklemek oranı bozar; çarpmalısın.'))


# ===== 4. Birim oran: 60 TL dört eşit parçaya =====
g = [dik(60, 26, 480, 46, KA, K, 2)]
for i in range(4):
    g.append(dik(60 + i * 120, 26, 120, 46, KA, K, 2) + yazi(120 + i * 120, 55, '15 TL', KK, 17))
    x = 86 + i * 120
    g.append(dik(x, 96, 68, 70, '#fff', KK, 1.8, 6) + cz(x + 10, 96, x + 10, 166, A, 3)
             + yazi(x + 39, 126, '1', KK, 17) + yazi(x + 39, 148, 'defter', KK, 12.5) + cz(60 + i * 120 + 60, 72, 60 + i * 120 + 60, 96, SOLUK, 1.4, True))
g.append(yazi(300, 18, '4 eş defter toplam 60 TL', KK, 15))
S4 = svg(600, 170, *g)
assert Q(60, 4) == 15 and Q(210, 3) == 70 and Q(60, 5) == 12 and Q(39, 3) == 13 and Q(84, 6) == 14 and Q(400, 5) == 80 and Q(30, 2) == 15
B4 = kutu(4, 'Birim Oran',
          'Birim oran, ikinci çokluğun 1 birimine düşen miktardır. İkinci sayıya bölerek bulunur.',
          S4 + not_('Neden bölüyoruz? 60 TL, 4 eş deftere eşit paylaşılır: 1 deftere 60 ÷ 4 = 15 TL düşer.')
          + ff('60 TL ÷ 4 defter = 15 TL/defter'),
          ornek(1, 'Bir otomobil 3 saatte 210 km gidiyor. Saatte kaç kilometre gider?', ['210 ÷ 3 = 70'], '70 km/saat'),
          ornek(2, '5 kâse yoğurt 60 TL, başka markanın 3 kâsesi 39 TL. Eş kâseler için hangisi ucuz?', ['60 ÷ 5 = 12 TL', '39 ÷ 3 = 13 TL'], 'Birinci marka'),
          dene('6 kg portakal 84 TL ise 1 kg kaç TL’dir?', '14 TL')
          + dene('5 dakikada 400 m koşan biri dakikada kaç metre koşar?', '80 m')
          + dene('2 kg undan 30 poğaça çıkıyor. 1 kg undan kaç poğaça çıkar?', '15')
          + hata('4 defter 60 TL. 1 defterin fiyatı?', f'4 ÷ 60', f'60 ÷ 4', '“1 deftere kaç TL?” diyorsan TL’yi defter sayısına bölersin.'))


# ===== 5. Orantılı mı: iki tablo =====
def tablo(x0, y0, ust_ad, alt_ad, ust, alt, w0=96, w=52, oran=True):
    g = [dik(x0, y0, w0, 32, KA), dik(x0, y0 + 32, w0, 32, KA),
         yazi(x0 + w0 / 2, y0 + 21, ust_ad, KK, 13), yazi(x0 + w0 / 2, y0 + 53, alt_ad, KK, 13)]
    for i, (a, b) in enumerate(zip(ust, alt)):
        x = x0 + w0 + i * w
        g.append(dik(x, y0, w, 32) + dik(x, y0 + 32, w, 32) + yazi(x + w / 2, y0 + 22, str(a), KK, 16)
                 + yazi(x + w / 2, y0 + 54, str(b), KK, 16))
        if oran:
            g.append(yazi(x + w / 2, y0 + 86, tl(Q(b, a)), K if Q(b, a) == Q(alt[0], ust[0]) else A, 15))
    if oran:
        g.append(yazi(x0 + w0 / 2, y0 + 86, 'bölüm', SOLUK, 13))
    return ''.join(g)


muz = ([1, 2, 3], [40, 80, 120])
taksi = ([1, 2, 4], [70, 100, 160])
assert len({Q(b, a) for a, b in zip(*muz)}) == 1 and len({Q(b, a) for a, b in zip(*taksi)}) == 3
S5 = svg(600, 146, yazi(128, 16, 'Manav: muz', KK, 15), tablo(2, 26, 'kg', 'TL', *muz),
         yazi(472, 16, 'Taksi: açılış 40 TL', KK, 15), tablo(346, 26, 'km', 'TL', *taksi),
         cz(300, 6, 300, 140, '#a9d6de'),
         yazi(128, 138, 'Orantılı ✓', '#12894f', 16), yazi(472, 138, 'Orantılı değil ✗', '#d02a2a', 16))
assert (7 - 3 * 2) and Q(9, 3) == Q(15, 5) and Q(7, 2) != Q(11, 4) and Q(8 + 4, 2 + 4) != Q(8, 2)
B5 = kutu(5, 'Orantılı mı, Değil mi?',
          'İki çokluk birlikte değişirken birbirine oranı hep aynı kalıyorsa doğru orantılıdır.',
          S5 + not_('İki tabloda da sayılar artıyor. Yine de yalnız bölümler eşit kalan tablo orantılıdır.<br>Biri artarken öteki azalıyorsa (zıt yönde değişim) doğru orantı yoktur.'),
          ornek(1, 'Ece 2, ablası 8 yaşında. 4 yıl sonraki yaşlarıyla oran aynı kalır mı?', ['Şimdi 8 ÷ 2 = 4', 'Sonra 12 ÷ 6 = 2'], 'Hayır, orantılı değil'),
          ornek(2, 'Otoparkta 2 saat 80 TL, 5 saat 200 TL ise bu iki değer aynı oranda mı?', ['80 ÷ 2 = 40', '200 ÷ 5 = 40'], 'Evet, aynı oranda'),
          dene('3’e 9, 5’e 15 karşılık geliyor. Orantılı mı?', 'Evet')
          + dene('2’ye 7, 4’e 11 karşılık geliyor. Orantılı mı?', 'Hayır')
          + dene('Karenin bir kenar uzunluğu ile çevresi doğru orantılı mıdır?', 'Evet (hep 4 katı)')
          + hata('“İki çokluk da artıyor.” Orantılı mı?', 'Kesin evet', 'Bölümlere bak', 'Birlikte artmak yetmez; oran sabit kalmalı.'))


# ===== 6. Doğru orantı: tablo ve kat okları =====
gomlek, dugme = [1, 2, 4, 12], [7, 14, 28, 84]
assert {Q(b, a) for a, b in zip(gomlek, dugme)} == {7}
X = lambda i: 190 + i * 110
g = [dik(10, 62, 125, 38, KA), dik(10, 100, 125, 38, KA), yazi(72, 86, 'gömlek', KK, 15), yazi(72, 124, 'düğme', KK, 15)]
for i, (a, b) in enumerate(zip(gomlek, dugme)):
    g.append(dik(X(i) - 55, 62, 110, 38) + dik(X(i) - 55, 100, 110, 38) + yazi(X(i), 87, str(a), KK, 19) + yazi(X(i), 125, str(b), KK, 19))
for i, m in enumerate(('× 2', '× 2', '× 3')):
    g.append(yay(X(i) + 4, X(i + 1) - 4, 58, 56, K, m) + yay(X(i) + 4, X(i + 1) - 4, 142, -56, K, m))
S6 = svg(590, 200, *g)
assert Q(36, 3) == 12 and 12 * 8 == 96 and Q(24, 4) == 6 and 6 * 10 == 60 and Q(54, 6) == 9 and Q(45, 5) == 9 and 9 * 7 == 63 and Q(100, 20) == 5
B6 = kutu(6, 'Doğru Orantı: Tablo',
          'Doğru orantıda bir çokluk kaç katına çıkarsa öteki de o kadar katına çıkar.',
          S6 + ff('düğme ÷ gömlek: 7 = 7 = 7 = 7')
          + not_('Her gömleğe 7 düğme dikilir. Bu yüzden bölüm her sütunda aynıdır.'),
          ornek(1, '3 koli 36 şişe alıyor. 8 eş koli kaç şişe alır?', ['1 koli: 36 ÷ 3 = 12', '8 × 12 = 96'], '96 şişe'),
          ornek(2, 'Tabloda 4’e 24, 10’a A karşılık geliyor (doğru orantı). A kaçtır?', ['24 ÷ 4 = 6', '10 × 6 = 60'], 'A = 60'),
          dene('6 bisikletin 12 tekeri var. 15 bisikletin kaç tekeri olur?', '30')
          + dene('Doğru orantılı tabloda 5’e 45 karşılıksa 7’ye kaç karşılık gelir?', '63')
          + dene('Doğru orantılı tabloda 20’ye 4 karşılıksa hangi sayıya 20 karşılık gelir?', '100')
          + hata('2 gömleğe 14 düğme. 5 gömleğe?', '17', '35', '3 gömlek artınca 3 düğme değil, 3 × 7 = 21 düğme artar.'))


# ===== 7. Grafik =====
def grafik(x0, y0, nx, ny, bx, by, noktalar, ust_ad, alt_ad, xadim=1, yadim=2):
    X = lambda v: x0 + v * bx
    Y = lambda v: y0 - v * by
    g = []
    for i in range(0, nx + 1, xadim):
        g.append(cz(X(i), y0, X(i), Y(ny), '#d5e8ec', 1) + yazi(X(i), y0 + 17, str(i), KOYU, 12.5))
    for j in range(yadim, ny + 1, yadim):
        g.append(cz(x0, Y(j), X(nx), Y(j), '#d5e8ec', 1) + yazi(x0 - 7, Y(j) + 5, str(j), KOYU, 12.5, 'end'))
    g.append(sag_ok(x0, X(nx) + 16, y0, KOYU) + cz(x0, y0, x0, Y(ny) - 10, KOYU, 2.2)
             + f'<path d="M{x0} {Y(ny)-18}l-5 10h10z" fill="{KOYU}"/>')
    g.append(yazi(x0 - 4, Y(ny) - 26, ust_ad, KK, 13, 'start') + yazi(X(nx) + 16, y0 + 34, alt_ad, KK, 13, 'end'))
    return ''.join(g), X, Y


limon = [(i, 2 * i) for i in range(0, 7)]
assert all(Q(b, a) == 2 for a, b in limon[1:])
g, X, Y = grafik(50, 216, 6, 12, 56, 14.5, limon, 'su (bardak)', 'limon sayısı')
g += cz(X(0), Y(0), X(6), Y(12), K, 3)
for a, b in limon:
    g += daire(X(a), Y(b), 4.5, K, K)
g += cz(X(4), Y(8), X(4), Y(0), A, 1.6, True) + cz(X(4), Y(8), X(0), Y(8), A, 1.6, True) + yazi(X(4) + 8, Y(8) + 16, '4 limon, 8 bardak', A, 13, 'start')
h, X2, Y2 = grafik(472, 216, 3, 8, 36, 18, [], 'ücret', 'süre', yadim=2)
h += cz(X2(0), Y2(3), X2(3), Y2(7.5), '#d02a2a', 3) + daire(X2(0), Y2(3), 5, '#d02a2a', '#d02a2a')
h += yazi(508, 270, '0’dan başlamıyor: ✗', '#d02a2a', 13) + yazi(218, 270, '0’dan çıkan düz ışın: ✓', '#12894f', 14)
S7 = svg(600, 278, g, cz(416, 20, 416, 274, '#a9d6de'), h)
assert 5 * 2 == 10 and Q(10, 2) == 5 and 3 * 2 == 6 and Q(12, 2) == 6 and 10 * 2 == 20
B7 = kutu(7, 'Doğru Orantı: Grafik',
          'Doğru orantılı iki çokluğun grafiği, 0’dan (başlangıç noktasından) çıkan düz bir ışındır.',
          S7 + not_('0 limona 0 bardak su gerekir; her 1 limonda 2 bardak artar. Bu yüzden noktalar 0’dan çıkan ışında dizilir.'),
          ornek(1, 'Soldaki grafiğe göre 5 limonlu limonataya kaç bardak su konur?', ['1 limon: 2 bardak', '5 × 2 = 10'], '10 bardak'),
          ornek(2, 'Aynı grafiğe göre 10 bardak su kaç limon içindir?', ['10 ÷ 2 = 5'], '5 limon'),
          dene('Grafiğe göre 3 limona kaç bardak su konur?', '6')
          + dene('12 bardak su için kaç limon gerekir?', '6')
          + dene('Işın aynı biçimde uzatılırsa 10 limona kaç bardak karşılık gelir?', '20')
          + hata('Her düz çizgi grafiği doğru orantı gösterir mi?', 'Evet', 'Hayır', 'Doğru orantı için çizgi 0 noktasından çıkmalı.'))


# ===== 8. Problemler: iki yol ve kontrol =====
def kutucuk(x, y, a, b, w=100):
    return (dik(x, y, w, 56, '#fff', KK, 1.8, 8) + yazi(x + w / 2, y + 23, a, KK, 15)
            + cz(x + 10, y + 31, x + w - 10, y + 31, '#a9d6de') + yazi(x + w / 2, y + 49, b, K, 15))


def ok_(x1, x2, y, m):
    return sag_ok(x1, x2, y, A) + yazi((x1 + x2) / 2, y - 9, m, A, 14)


assert Q(300, 4) == 75 and 75 * 10 == 750 == 2 * 300 + Q(300, 2)
S8 = svg(600, 196,
         yazi(8, 16, '1. yol: birim orandan', KK, 14, 'start'),
         kutucuk(8, 24, '4 kişi', '300 g'), ok_(112, 250, 52, '÷ 4'), kutucuk(254, 24, '1 kişi', '75 g'),
         ok_(358, 488, 52, '× 10'), kutucuk(492, 24, '10 kişi', '750 g'),
         yazi(8, 112, '2. yol: denk oranları toplayarak', KK, 14, 'start'),
         kutucuk(8, 120, '4 kişi', '300 g'), ok_(112, 176, 148, '× 2'), kutucuk(180, 120, '8 kişi', '600 g'),
         yazi(297, 154, '+', KK, 24), kutucuk(314, 120, '2 kişi', '150 g'), yazi(431, 154, '=', KK, 24),
         kutucuk(448, 120, '10 kişi', '750 g', 144))
assert Q(200, 5) * 8 == 320 and Q(105, Q(45, 3)) == 7 and Q(210, 7) * 4 == 120 and Q(120, 8) * 3 == 45 and Q(180, Q(72, 6)) == 15
B8 = kutu(8, 'Doğru Orantı Problemleri',
          'Önce çoklukların doğru orantılı olduğunu kontrol et, sonra kolay gelen yolu seç ve sonucunu doğrula.',
          not_('4 kişilik pilava 300 g pirinç konuyor. 10 kişilik için kaç gram gerekir?') + S8
          + ff('Doğrulama: 750 ÷ 10 = 75 = 300 ÷ 4 ✓'),
          ornek(1, '5 m kumaş 200 TL ise aynı kumaşın 8 metresi kaç TL’dir?', ['200 ÷ 5 = 40', '40 × 8 = 320'], '320 TL'),
          ornek(2, 'Bir makine 3 dakikada 45 sayfa basıyor. 105 sayfayı kaç dakikada basar?', ['45 ÷ 3 = 15', '105 ÷ 15 = 7'], '7 dakika'),
          dene('7 sinema bileti 210 TL ise 4 bilet kaç TL’dir?', '120 TL')
          + dene('Bir robot 8 dakikada 120 cm gidiyor. 3 dakikada kaç cm gider?', '45 cm')
          + dene('6 kutuda 72 yumurta var. 180 yumurta için kaç kutu gerekir?', '15')
          + hata('4 kişiye 300 g. 6 kişiye kaç gram?', '302 g', '450 g', '2 kişi fazla diye 2 g eklenmez: kişi başı 75 g eklenir.'))


# ===== 9. Yüzde: yüzde çubuğu =====
X = lambda y: 70 + y * 4
g = []
for i in range(4):
    g.append(dik(X(25 * i), 66, 100, 40, KA if i < 3 else AA, KK, 1.6))
    g.append(yazi(X(25 * i) + 50, 92, '20 TL', KK, 15))
g.append(dik(X(100), 66, 100, 40, '#fff', A, 1.8) + yazi(X(100) + 50, 92, '20 TL', A, 15))
for y in (0, 25, 50, 75, 100, 125):
    g.append(cz(X(y), 106, X(y), 114) + yazi(X(y), 130, f'%{y}', KOYU, 14) + yazi(X(y), 58, f'{80*y//100} TL', KK, 14))
g.append(yazi(X(34), 26, '%25 indirim: 80 − 20 = 60 TL', K, 14) + yazi(590, 26, '%25 zam: 80 + 20 = 100 TL', A, 14, 'end'))
S9 = svg(600, 136, *g)
assert Q(25, 100) * 80 == 20
assert Q(40, 100) * 300 == 120 and 150 + 150 * Q(10, 100) == 165 and Q(30, 100) * 60 == 18 and 200 - 200 * Q(25, 100) == 150
assert 50 + 50 * Q(40, 100) == 70 and 100 * Q(11, 10) * Q(9, 10) == 99
B9 = kutu(9, 'Yüzde Problemleri',
          'Yüzde, paydası 100 olan orandır: %25 = 25/100. Bütün her zaman %100’dür.',
          S9 + not_('80 TL = %100. Dört eş parçanın her biri %25, yani 20 TL’dir.')
          + ff(f'80’in %25’i = 80 × {k(25,100)} = 20', 'Artır: ekle  •  Azalt: çıkar'),
          ornek(1, '300 öğrencinin %40’ı servisle geliyor. Servisle gelen kaç kişi?', [f'%10’u 30 öğrenci', '%40’ı 4 × 30'], '120 öğrenci'),
          ornek(2, '150 TL’lik oyuncağa %10 zam yapılıyor. Yeni fiyat kaç TL?', ['150’nin %10’u 15', '150 + 15'], '165 TL'),
          dene('60’ın %30’u kaçtır?', '18')
          + dene('200 TL’lik ayakkabı %25 indirimle kaç TL olur?', '150 TL')
          + dene('50 sayısı %40 artırılırsa kaç olur?', '70')
          + hata('100 TL önce %10 artıyor, sonra %10 azalıyor.', '100 TL', '99 TL', 'İkinci yüzde yeni fiyattan alınır: 110’un %10’u 11 TL’dir.'))

yaz(D, PID, 'Oran ve Doğru Orantı', 'Oran ve Doğru Orantı – Konu Özeti',
    ['Karşılaştırma', 'Oran', 'Denk oranlar', 'Birim oran', 'Doğru orantı', 'Grafik', 'Yüzde'],
    '', 'ORAN VE DOĞRU ORANTI', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8], [B9]],
    sinav='LGS', ders='7. Sınıf Matematik', tema='lgs')
