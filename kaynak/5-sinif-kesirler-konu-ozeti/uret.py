"""5. Sınıf Kesirler, Ondalık Gösterim ve Yüzde konu özeti (9 kutu, 9 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '5-sinif-kesirler-konu-ozeti'
k = kesir
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
CIK, KABUK, SOS = '#8a5a2b', '#c98a3c', '#ffd98a'


def tk(t, a, b):
    """tam sayılı kesir."""
    return f'<span class="tk">{t}{k(a, b)}</span>'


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
    return f'<div class="kural" style="font-size:13.5px">{m}</div>'


def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def sk(x, y, a, b, renk=KK, boy=17):
    """SVG kesri; y kesir çizgisinin yüksekliği."""
    w = max(len(str(a)), len(str(b))) * boy * .34 + 5
    return (yazi(x, y - boy * .28, a, renk, boy) + cz(x - w, y, x + w, y, renk, 2) + yazi(x, y + boy * .98, b, renk, boy))


def cz(a, b, c, d, renk=KOYU, kal=1.4, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def daire(x, y, r, dolgu, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def dilim(cx, cy, r, i, n, dolgu, renk=KK, kal=1.6):
    a, b = [2 * math.pi * t / n - math.pi / 2 for t in (i, i + 1)]
    return (f'<path d="M{cx} {cy}L{cx+r*math.cos(a):.2f} {cy+r*math.sin(a):.2f}A{r} {r} 0 0 1 '
            f'{cx+r*math.cos(b):.2f} {cy+r*math.sin(b):.2f}Z" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>')


def serit(x, y, w, h, n, dolu, renk='#7fd0dc', bos='#fff', cizgi=KK):
    return ''.join(dik(x + i * w / n, y, w / n, h, renk if i < dolu else bos, cizgi, 1.6) for i in range(n))


# ================= 1. Birim kesir: çikolata =================
def cikolata(y, dolu):
    g = []
    for i in range(5):
        x = 30 + i * 70
        if i < dolu:
            g.append(dik(x, y, 68, 40, CIK, '#5d3a17', 1.6, 5) + dik(x + 8, y + 7, 52, 26, '#a56f3b', '#5d3a17', 1, 4)
                     + yazi(x + 34, y + 25, '1/5', '#fff', 13))
        else:
            g.append(dik(x, y, 68, 40, '#f4ece2', '#b99a78', 1.3, 5))
    return ''.join(g)


g = []
for j, d in enumerate((1, 2, 3, 5)):
    y = 4 + j * 45
    g.append(cikolata(y, d))
    g.append(yazi(404, y + 26, f'{d} tane', K, 15, 'start') + sk(486, y + 19, 1, 5, K, 16) + yazi(515, y + 26, '=', KK, 17)
             + sk(548, y + 20, d, 5, KK, 16))
g.append(yazi(574, 165, '= 1', A, 17, 'start'))
S1 = svg(640, 182, *g)
g = [sk(70, 36, 3, 5, KK, 26),
     cz(100, 18, 150, 18, K, 1.5), yazi(156, 23, 'pay: kaç parça aldık', K, 15, 'start'),
     cz(100, 37, 150, 37, K, 1.5), yazi(156, 42, 'kesir çizgisi', K, 15, 'start'),
     cz(100, 56, 150, 56, K, 1.5), yazi(156, 61, 'payda: bütün kaç eş parça', K, 15, 'start')]
S1b = svg(400, 70, *g)
assert Q(1, 5) * 3 == Q(3, 5) and Q(7, 9) / Q(1, 9) == 7 and 1 / Q(1, 10) == 10
B1 = kutu(1, 'Birim Kesirden Kesre', 'Birim kesir eş parçalardan bir tanesidir; bu parçaları saydıkça yeni kesirler oluşur.',
    S1 + S1b,
    ornek(1, 'Bir karpuz 8 eş dilime ayrıldı, 3 dilimi yendi. Yenen kısmı hangi kesir gösterir?', ['8 eş parça → payda 8, yenen 3 → pay 3'], k(3, 8)),
    ornek(2, f'{k(7, 9)} kesrinde kaç tane {k(1, 9)} vardır?', ['Pay, birim kesirleri sayar.'], '7 tane'),
    dene('Bir pasta 6 eş parçaya ayrıldı. 5 parçayı hangi kesir gösterir?', '5/6')
    + dene(f'4 tane {k(1, 7)} hangi kesri oluşturur?', '4/7')
    + dene(f'1 bütünde kaç tane {k(1, 10)} vardır?', '10')
    + hata('Bir kek 4 parçaya ayrıldı ama parçalar eş değil. Bir parça kekin ' + k(1, 4) + '’i mi?', 'Evet', 'Söylenemez',
           'Kesir yazmak için parçalar eş olmalı.'))


# ================= 2. Bileşik ve tam sayılı: pizza =================
def pizza(cx, cy, dolu):
    r = 62
    g = [daire(cx, cy, r + 7, '#f4ece2', '#d9c4a4')]
    for i in range(4):
        if i < dolu:
            g.append(dilim(cx, cy, r, i, 4, SOS, KABUK, 3))
            a = 2 * math.pi * (i + .5) / 4 - math.pi / 2
            for dr, da in ((.6, -.28), (.42, .3), (.74, .18)):
                g.append(daire(cx + r * dr * math.cos(a + da), cy + r * dr * math.sin(a + da), 6.5, '#c8402f', '#8f2a1e', 1))
        else:
            g.append(dilim(cx, cy, r, i, 4, '#fff', '#d9c4a4', 1.4))
    return ''.join(g)


S2 = svg(620, 194, pizza(110, 74, 4), pizza(268, 74, 3),
         yazi(110, 170, '1 bütün = 4 çeyrek', K, 14), yazi(268, 170, '3 çeyrek', K, 14),
         yazi(378, 82, '=', KK, 26), sk(424, 74, 7, 4, KK, 26), yazi(470, 82, '=', KK, 26),
         yazi(512, 85, '1', A, 34), sk(542, 74, 3, 4, A, 24),
         yazi(424, 140, 'bileşik kesir', KK, 14), yazi(544, 162, 'tam sayılı kesir', A, 14), cz(528, 118, 540, 146, A, 1.4))
assert Q(7, 4) == 1 + Q(3, 4) and 4 + 3 == 7 and divmod(11, 3) == (3, 2) and 2 * 5 + 3 == 13 and divmod(9, 2) == (4, 1) and 3 * 6 + 1 == 19
B2 = kutu(2, 'Bileşik Kesir ve Tam Sayılı Kesir', 'Payı paydasına eşit ya da paydasından büyük olan kesre bileşik kesir denir; içindeki bütünler ayrı yazılabilir.',
    S2 + not_(f'Payı paydasından küçük olan kesir <b>basit kesirdir</b>: {k(3, 4)}. Bütün sayısı ile basit kesir yan yana yazılırsa <b>tam sayılı kesir</b> olur.'),
    ornek(1, f'{k(11, 3)} kesrini tam sayılı kesir olarak yaz.', ['11 ÷ 3 = 3, kalan 2', '3 bütün ve 2 tane ' + k(1, 3)], tk(3, 2, 3)),
    ornek(2, f'{tk(2, 3, 5)} sayısını bileşik kesir olarak yaz.', ['2 bütün = 2 × 5 = 10 tane ' + k(1, 5), '10 + 3 = 13 tane ' + k(1, 5)], k(13, 5)),
    dene(f'{k(9, 2)} kesrini tam sayılı kesre çevir.', '4 tam 1/2')
    + dene(f'{tk(3, 1, 6)} sayısını bileşik kesre çevir.', '19/6')
    + dene(f'{k(8, 8)} basit kesir mi, bileşik kesir mi?', 'bileşik (1 bütün)')
    + hata(f'{tk(2, 1, 4)} kaç çeyrektir?', k(3, 4), k(9, 4), '2 bütünde 8 çeyrek vardır, 1 çeyrek daha eklenir.'))


# ================= 3. Denk kesirler: aynı dikdörtgeni daha çok kesmek =================
def kesik(x, sat):
    y, w, h = 34, 150, 108
    g = [dik(x + i * 50, y + j * h / sat, 50, h / sat, '#7fd0dc' if i < 2 else '#fff', KK, 1.4) for i in range(3) for j in range(sat)]
    g.append(dik(x, y, w, h, 'none', KK, 2.6) + sk(x + w / 2, y + h + 30, 2 * sat, 3 * sat, KK, 19))
    return ''.join(g)


def ok(x1, x2, y, ust, renk):
    s = 1 if x2 > x1 else -1
    return (f'<path d="M{x1} {y}Q{(x1+x2)/2} {y-24} {x2} {y}" fill="none" stroke="{renk}" stroke-width="2.4"/>'
            f'<path d="M{x2} {y}l{-11*s} -2l{6*s} -9z" fill="{renk}"/>' + yazi((x1 + x2) / 2, y - 18, ust, renk, 14))


S3 = svg(640, 210, kesik(20, 1), kesik(245, 2), kesik(470, 4),
         ok(150, 265, 30, '2 ile genişlet', K), ok(375, 490, 30, 'yine 2 ile genişlet', K),
         yazi(207, 191, '=', KK, 26), yazi(432, 191, '=', KK, 26))
assert Q(2, 3) == Q(4, 6) == Q(8, 12) and Q(3 * 4, 5 * 4) == Q(12, 20) and Q(18, 24) == Q(3, 4) and math.gcd(3, 4) == 1
assert Q(15, 24) == Q(5, 8) and Q(20, 30) == Q(2, 3) and Q(20, 35) == Q(4, 7)
B3 = kutu(3, 'Denk Kesirler', 'Pay ve payda, 0’dan farklı aynı doğal sayıyla çarpılır ya da bölünürse kesrin değeri değişmez.',
    S3 + not_('Boyalı yer hep aynı: yalnız parça sayısı değişiyor. Aynı çokluğu gösteren kesirlere <b>denk kesirler</b> denir.')
    + ff(f'Genişletme: {k(2, 3)} = {k("2 × 2", "3 × 2")} = {k(4, 6)}', f'Sadeleştirme: {k(8, 12)} = {k("8 ÷ 4", "12 ÷ 4")} = {k(2, 3)}'),
    ornek(1, f'{k(3, 5)} kesrini 4 ile genişlet.', [k("3 × 4", "5 × 4")], k(12, 20)),
    ornek(2, f'{k(18, 24)} kesrini en sade hâle getir.', ['Pay ve paydayı 6’ya böl: ' + k("18 ÷ 6", "24 ÷ 6")], k(3, 4)),
    dene(f'{k(5, 8)} = {k("▢", 24)} ise ▢ kaçtır?', '15')
    + dene(f'{k(20, 30)} kesrini en sade hâle getir.', '2/3')
    + dene(f'{k(4, 7)} kesrini 5 ile genişlet.', '20/35')
    + hata(f'{k(2, 3)} kesrine denk kesir yazalım.', k("2 + 2", "3 + 2"), k("2 × 2", "3 × 2"), 'Aynı sayıyı eklemek kesrin değerini değiştirir.'))


# ================= 4. Ondalık gösterim: büyüteçli sayı şeridi =================
X = lambda i: 30 + i * 58
g = [yazi(320, 16, '1 bütün, 10 eş parça', KK, 14), serit(30, 24, 580, 30, 10, 7)]
for i in range(11):
    g.append(yazi(X(i), 74, '0' if i == 0 else '1' if i == 10 else f'0,{i}', A if i in (7, 8) else KK, 14))
g.append(f'<path d="M{X(7)} 80L40 126M{X(8)} 80L600 126" fill="none" stroke="{A}" stroke-width="1.6" stroke-dasharray="5 4"/>')
g.append(dik(262, 92, 280, 22, '#fbfeff', 'none', 0))
g.append(yazi(402, 108, 'büyüteç: bir parçayı 10’a böl', A, 14))
g.append(serit(40, 128, 560, 34, 10, 3, AA, '#fff', A))
for i in range(11):
    t = '0,7' if i == 0 else '0,8' if i == 10 else f'0,7{i}'
    g.append(yazi(40 + i * 56, 182, t, A if i == 3 else SOLUK, 15 if i == 3 else 13))
g.append(cz(208, 120, 208, 162, KOYU, 2.4) + daire(208, 120, 5, KOYU, KOYU))
S4 = svg(640, 190, *g)
assert Q('0.7') == Q(7, 10) and Q('0.73') == Q(73, 100) and Q('0.07') == Q(7, 100) and Q('2.5') == 2 + Q(5, 10)
assert Q('0.09') == Q(9, 100) and Q('3.4') == 3 + Q(4, 10) and Q('0.45') == Q(45, 100) and Q('5.02') == 5 + Q(2, 100)
B4 = kutu(4, 'Ondalık Gösterim', 'Paydası 10 ya da 100 olan kesirler virgülle de yazılır; virgülün solu bütünleri gösterir.',
    S4 + ff(f'{k(7, 10)} = 0,7', f'{k(73, 100)} = 0,73', f'{k(7, 100)} = 0,07', f'{tk(2, 5, 10)} = 2,5')
    + not_('0,7 “sıfır tam onda yedi”, 0,73 “sıfır tam yüzde yetmiş üç” diye okunur.'),
    ornek(1, f'{k(9, 100)} kesrini ondalık gösterimle yaz.', ['Payda 100: virgülden sonra iki rakam', '9 → 09'], '0,09'),
    ornek(2, f'{tk(3, 4, 10)} sayısını ondalık gösterimle yaz ve oku.', ['Bütün 3, onda 4'], '3,4 (üç tam onda dört)'),
    dene(f'{k(6, 10)} kesrini virgülle yaz.', '0,6')
    + dene(f'{k(45, 100)} kesrini virgülle yaz.', '0,45')
    + dene(f'{tk(5, 2, 100)} sayısını virgülle yaz.', '5,02')
    + hata(f'{k(5, 100)} nasıl yazılır?', '0,5', '0,05', f'0,5 sayısı {k(5, 10)} demektir.'))


# ================= 5. Yüzde: yüzlük kart =================
g = []
for i in range(10):
    for j in range(10):
        n = i * 10 + j
        g.append(dik(130 + i * 24, 6 + j * 24, 24, 24, '#7fd0dc' if n < 30 else (AA if n < 37 else '#fff'), '#5e9aa5', 1))
g.append(dik(130, 6, 240, 240, 'none', KK, 2.6))
g.append(yazi(114, 112, '3 mavi sütun', K, 14, 'end') + yazi(114, 132, '= 30 kare', K, 14, 'end'))
g.append(dik(388, 68, 18, 18, AA, '#5e9aa5', 1.2) + yazi(414, 82, '+ 7 sarı kare', A, 14, 'start'))
g.append(yazi(388, 146, 'Boyalı: 100 karede 37', KK, 15, 'start') + yazi(388, 192, '%37', KK, 34, 'start')
         + yazi(388, 222, '“yüzde otuz yedi”', SOLUK, 14, 'start'))
S5 = svg(640, 252, *g)
assert 30 + 7 == 37 and Q(8, 100) == Q('0.08') and 100 - 37 == 63
B5 = kutu(5, 'Yüzde', 'Yüzde, 100 eş parçaya ayrılan bir bütünün kaç parçasının alındığını söyler; % ile gösterilir.',
    S5 + ff(f'{k(37, 100)} = %37 = 0,37'),
    ornek(1, '100 eş karenin 8’i boyalı. Boyalı kısım yüzde kaçtır?', [k(8, 100) + ' → yüzde sekiz'], '%8'),
    ornek(2, '%100 ne demektir?', [k(100, 100) + ': parçaların hepsi'], '1 bütün'),
    dene(f'{k(64, 100)} kesrini yüzdeyle yaz.', '%64')
    + dene('%9’u paydası 100 olan kesirle yaz.', '9/100')
    + dene('Yukarıdaki yüzlük kartın boyasız kısmı yüzde kaçtır?', '%63')
    + hata('%7’nin ondalık gösterimi nedir?', '0,7', '0,07', '%7, yüzde yedidir: 7/100.'))


# ================= 6. Gösterimler arası geçiş: üç cetvel =================
g = [serit(120, 8, 500, 36, 5, 3)]
satirlar = [('kesir', 80), ('ondalık', 128), ('yüzde', 162)]
for ad, y in satirlar:
    g.append(yazi(20, y + 5, ad, K, 15, 'start') + cz(120, y - 22 if ad != 'kesir' else y - 28, 620, y - 22 if ad != 'kesir' else y - 28, '#a9d6de'))
g.append(dik(120 + 3 * 100 - 38, 50, 76, 126, 'none', A, 2.6, 10))
for i in range(6):
    x = 120 + i * 100
    g.append(cz(x, 44, x, 54, KK, 1.6))
    g.append(yazi(x, 85, '0', KK, 16) if i == 0 else yazi(x, 85, '1', KK, 16) if i == 5 else sk(x, 78, i, 5, KK, 15))
    g.append(yazi(x, 133, {0: '0', 5: '1'}.get(i, f'0,{2*i}'), KK, 16))
    g.append(yazi(x, 167, f'%{20*i}', KK, 16))
S6 = svg(650, 182, *g)
assert [Q(i, 5) for i in (1, 2, 3, 4)] == [Q(2 * i, 10) for i in (1, 2, 3, 4)] == [Q(20 * i, 100) for i in (1, 2, 3, 4)]
assert Q(7, 20) == Q(35, 100) and Q(40, 100) == Q(2, 5) and Q(3, 4) == Q(75, 100) and Q('0.8') == Q(4, 5) and Q(9, 50) == Q('0.18')
B6 = kutu(6, 'Kesir, Ondalık, Yüzde Arasında Geçiş', 'Paydayı genişletip ya da sadeleştirip 10 veya 100 yaparsan aynı sayıyı üç biçimde yazarsın.',
    S6 + ff(f'{k(3, 5)} = {k(6, 10)} = 0,6', f'{k(3, 5)} = {k(60, 100)} = %60'),
    ornek(1, f'{k(7, 20)} yüzde kaçtır?', ['Paydayı 100 yap: ' + k("7 × 5", "20 × 5") + ' = ' + k(35, 100)], '%35 = 0,35'),
    ornek(2, '%40’ı en sade kesirle yaz.', [k(40, 100) + ' → pay ve paydayı 20’ye böl'], k(2, 5)),
    dene(f'{k(3, 4)} yüzde kaçtır?', '%75')
    + dene('0,8’i en sade kesirle yaz.', '4/5')
    + dene(f'{k(9, 50)} kesrini ondalık gösterimle yaz.', '0,18')
    + hata(f'{k(1, 4)} yüzde kaçtır?', '%4', '%25', 'Önce payda 100 yapılır: ' + k(25, 100) + '.'))


# ================= 7. Eşit paydalı ve birim kesirler: eş şeritler =================
g = [yazi(20, 18, 'Paydalar eşit: parçalar aynı boyda', K, 15, 'start')]
for y, d in ((28, 3), (74, 5)):
    g.append(serit(20, y, 480, 30, 8, d) + sk(530, y + 14, d, 8, KK, 16))
g.append(yazi(590, 76, '5 &gt; 3', A, 17))
g.append(yazi(20, 136, 'Birim kesirler: bütünü çok bölersen parça küçülür', K, 15, 'start'))
for j, n in enumerate((3, 5, 8)):
    y = 146 + j * 40
    g.append(serit(20, y, 480, 30, n, 1, AA, '#fff', A) + sk(530, y + 14, 1, n, A, 16))
g.append(cz(580, 150, 580, 250, A, 2) + '<path d="M580 258l-6 -11h12z" fill="#a86400"/>' + yazi(592, 206, 'küçülür', A, 13, 'start'))
S7 = svg(650, 262, *g)
assert Q(5, 8) > Q(3, 8) and Q(1, 3) > Q(1, 5) > Q(1, 8) and Q(9, 11) > Q(4, 11) and Q(1, 4) > Q(1, 7)
assert sorted([Q(5, 9), Q(2, 9), Q(7, 9)]) == [Q(2, 9), Q(5, 9), Q(7, 9)] and Q(1, 10) > Q(1, 12) and Q(13, 6) > Q(11, 6)
B7 = kutu(7, 'Eşit Paydalı ve Birim Kesirleri Karşılaştırma', 'Paydalar eşitse payı büyük olan kesir büyüktür; birim kesirlerde ise paydası küçük olan büyüktür.',
    S7,
    ornek(1, f'{k(4, 11)} mi büyük, {k(9, 11)} mi?', ['Paydalar eşit, 9 &gt; 4'], f'{k(9, 11)} büyük'),
    ornek(2, f'{k(1, 7)} mi büyük, {k(1, 4)} mü?', ['4 eş parçanın biri, 7 eş parçanın birinden büyük'], f'{k(1, 4)} büyük'),
    dene(f'{k(5, 9)}, {k(2, 9)}, {k(7, 9)} kesirlerini küçükten büyüğe sırala.', '2/9, 5/9, 7/9')
    + dene(f'{k(1, 12)} mi büyük, {k(1, 10)} mu?', '1/10')
    + dene(f'{k(13, 6)} mı büyük, {k(11, 6)} mı?', '13/6')
    + hata(f'{k(1, 9)} ile {k(1, 5)} kesirlerinden büyüğü hangisi?', k(1, 9), k(1, 5), '9 parçaya bölünen bütünün parçaları daha küçüktür.'))


# ================= 8. 0, yarım, 1: bardaklar =================
def bardak(x, d, n, alt):
    y, w, h = 30, 72, 128
    su = h * d / n
    g = [f'<path d="M{x} {y}V{y+h}q0 8 8 8H{x+w-8}q8 0 8-8V{y}" fill="#fff" stroke="{KK}" stroke-width="2.6"/>',
         f'<rect x="{x+3}" y="{y+h+6-su:g}" width="{w-6}" height="{su:g}" fill="#7fd0dc"/>']
    g += [cz(x, y + h + 6 - h * i / n, x + 14, y + h + 6 - h * i / n, KK, 1.4) for i in range(1, n)]
    g.append(sk(x + w / 2, 193, d, n, KK, 18) + yazi(x + w / 2, 233, alt, A, 13))
    return ''.join(g)


yy = 30 + 128 + 6 - 64
S8 = svg(640, 240, bardak(46, 1, 8, '0’a yakın'), bardak(166, 3, 8, 'yarımdan az'), bardak(286, 4, 8, 'tam yarım'),
         bardak(406, 5, 8, 'yarımdan çok'), bardak(526, 7, 8, '1’e yakın'),
         cz(20, yy, 624, yy, A, 2.2, True), sk(12, yy, 1, 2, A, 14))
assert Q(4, 9) < Q(1, 2) < Q(5, 8) and 1 - Q(5, 6) == Q(1, 6) > Q(1, 8) == 1 - Q(7, 8) and Q(7, 12) > Q(1, 2) and Q(6, 5) > 1 > Q(9, 10)
assert min([Q(1, 10), Q(8, 9), Q(1, 2)]) == Q(1, 10) and Q(5, 11) < Q(1, 2) < Q(3, 5)
B8 = kutu(8, '0’a, Yarıma ve 1’e Göre Karşılaştırma', 'Payı paydasının yarısından küçük olan kesir yarımdan küçük, büyük olan ise yarımdan büyüktür.',
    S8 + ff(f'{k(1, 2)} = {k(4, 8)}', 'Pay = payda ise kesir 1’e eşittir.'),
    ornek(1, f'{k(4, 9)} ile {k(5, 8)} kesirlerini karşılaştır.', [f'{k(4, 9)} yarımdan küçük, {k(5, 8)} yarımdan büyük'], f'{k(4, 9)} &lt; {k(5, 8)}'),
    ornek(2, f'{k(5, 6)} ile {k(7, 8)} kesirlerini karşılaştır.', [f'1’e {k(1, 6)} ve {k(1, 8)} kalıyor; {k(1, 8)} daha az'], f'{k(5, 6)} &lt; {k(7, 8)}'),
    dene(f'{k(7, 12)} yarımdan büyük mü, küçük mü?', 'büyük')
    + dene(f'{k(6, 5)} mi büyük, {k(9, 10)} mu?', '6/5')
    + dene(f'{k(1, 10)}, {k(8, 9)}, {k(1, 2)} kesirlerinden 0’a en yakını hangisi?', '1/10')
    + hata(f'{k(5, 11)} mi büyük, {k(3, 5)} mi?', k(5, 11), k(3, 5), f'Yalnız paylara bakılmaz: {k(5, 11)} yarımdan küçük, {k(3, 5)} yarımdan büyük.'))


# ================= 9. Sayı doğrusunda sıralama =================
X = lambda v: 30 + float(v) * 580
g = [cz(16, 92, 626, 92, KOYU, 2), '<path d="M636 92l-11 -6v12z" fill="#222"/>']
for i in range(21):
    g.append(cz(X(Q(i, 20)), 92 - (9 if i % 2 == 0 else 5), X(Q(i, 20)), 92 + (9 if i % 2 == 0 else 5), KOYU, 1.3))
    if i % 2 == 0:
        g.append(yazi(X(Q(i, 20)), 122, '0' if i == 0 else '1' if i == 20 else f'0,{i//2}', SOLUK, 13))
for v, ust, alt, renk in ((Q(1, 4), None, '= %25', K), (Q(2, 5), '0,4', '= %40', A), (Q(7, 10), '%70', '= %70', K), (Q(9, 10), None, '= %90', A)):
    x = X(v)
    g.append(cz(x, 58, x, 92, renk, 2, True) + daire(x, 92, 6.5, renk, renk))
    if ust:
        g.append(yazi(x, 44, ust, renk, 19))
    else:
        g.append(sk(x, 36, v.numerator, v.denominator, renk, 17))
    g.append(yazi(x, 146, alt, renk, 14))
g.append(yazi(30, 176, '← küçük', SOLUK, 14, 'start') + yazi(610, 176, 'büyük →', SOLUK, 14, 'end'))
S9 = svg(650, 182, *g)
assert Q(2, 5) < Q(45, 100) < Q(5, 10) and 1 + Q(1, 4) < Q('1.3') and Q('0.8') > Q(3, 4) and Q('0.9') > Q(9, 100)
assert Q(65, 100) < Q(7, 10) < Q('0.72') and Q('0.5') > Q('0.45')
B9 = kutu(9, 'Farklı Gösterimleri Sıralama', 'Hepsini aynı biçime, örneğin yüzdeye çevir; sayı doğrusunda sağdaki sayı daha büyüktür.',
    S9 + ff(f'{k(1, 4)} &lt; 0,4 &lt; %70 &lt; {k(9, 10)}'),
    ornek(1, f'0,5; {k(2, 5)} ve %45’i sırala.', ['%50, %40, %45'], f'{k(2, 5)} &lt; %45 &lt; 0,5'),
    ornek(2, f'{tk(1, 1, 4)} mi büyük, 1,3 mü?', [f'{tk(1, 1, 4)} = 1,25 ve 1,3 = 1,30'], '1,3 büyük'),
    dene(f'0,8 mi büyük, {k(3, 4)} mü?', '0,8')
    + dene('%9 mu büyük, 0,9 mu?', '0,9')
    + dene(f'{k(7, 10)}, %65 ve 0,72’yi küçükten büyüğe sırala.', '%65, 7/10, 0,72')
    + hata('0,5 mi büyük, 0,45 mi?', '0,45', '0,5', '0,5 = 0,50; yüzde 50, yüzde 45’ten çoktur.'))

import ayt_ozet
ayt_ozet.CSS += '.tk{white-space:nowrap}.tk .frac{margin-left:.15em}.formul{font-size:16px}'
yaz(D, PID, 'Kesirler ve Yüzde', 'Kesirler ve Yüzde – Konu Özeti',
    ['Birim kesir', 'Denk kesirler', 'Ondalık gösterim', 'Yüzde', 'Karşılaştırma'],
    '', 'KESİRLER VE YÜZDE', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8], [B9]], ders='5. Sınıf Matematik', tema='lgs')
