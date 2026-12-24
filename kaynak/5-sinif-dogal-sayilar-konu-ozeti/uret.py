"""5. Sınıf Doğal Sayılar ve İşlemler konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '5-sinif-dogal-sayilar-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'


def N(n):
    """büyük sayı: üçlü bölükler, kırılmayan boşluk."""
    return f'{n:,}'.replace(',', '\u00a0')


def oku(n):
    """sayının Türkçe okunuşu (denetim ve cevaplar için)."""
    bir = ['', 'bir', 'iki', 'üç', 'dört', 'beş', 'altı', 'yedi', 'sekiz', 'dokuz']
    on = ['', 'on', 'yirmi', 'otuz', 'kırk', 'elli', 'altmış', 'yetmiş', 'seksen', 'doksan']
    c = []
    for us, ad in ((9, 'milyar'), (6, 'milyon'), (3, 'bin'), (0, '')):
        g = n // 10 ** us % 1000
        if not g:
            continue
        y, o, b = g // 100, g // 10 % 10, g % 10
        s = ([bir[y]] if y > 1 else []) + (['yüz'] if y else []) + [on[o], bir[b]]
        if us == 3 and g == 1:
            s = []
        c += [x for x in s if x] + ([ad] if ad else [])
    return ' '.join(c)


# ---------- kutu parçaları ----------
SAYAC = [0]


def hata(durum, yanlis, dogru, neden):
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


def dene(soru, cevap):
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K};white-space:nowrap">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK};max-width:280px">Cevap: {cevap}</span></div>'
            f'<div style="flex:1;min-height:52px;display:flex;flex-direction:column;margin:0 12px 9px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def acik(m):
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


def ayrac(x1, x2, y, renk=K, boy=8):
    """aşağı bakan köşeli ayraç (altındaki yazıya işaret eder)."""
    return f'<path d="M{x1:g} {y:g}v{boy}H{x2:g}v{-boy}" fill="none" stroke="{renk}" stroke-width="1.8"/>'


def ok(x1, y1, x2, y2, renk=K, kal=2.2):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2 - 9 * math.cos(a + t), y2 - 9 * math.sin(a + t)) for t in (.45, -.45)]
    return cz(x1, y1, x2 - 4 * math.cos(a), y2 - 4 * math.sin(a), renk, kal) + \
        f'<path d="M{x2:g} {y2:g}L{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}z" fill="{renk}"/>'


# ================= 1. Bölükler: bölük tablosu =================
def boluk_tablo(n):
    ad = ['Milyarlar bölüğü', 'Milyonlar bölüğü', 'Binler bölüğü', 'Birler bölüğü']
    g = []
    s = f'{n:>12}'
    for i in range(4):
        x = 4 + i * 163
        r, d = (K, KA) if i % 2 == 0 else (A, AA)
        g.append(dik(x, 4, 153, 30, d, r, 1.5, 7) + yazi(x + 76.5, 24, ad[i], KK, 12.5))
        for j, (h, bas) in enumerate(zip(s[i * 3:i * 3 + 3], 'YOB')):
            g.append(dik(x + j * 51, 40, 51, 24, '#fff', r, 1.2) + yazi(x + j * 51 + 25.5, 57, bas, SOLUK, 12))
            g.append(dik(x + j * 51, 64, 51, 52, '#fff', r, 1.5) + yazi(x + j * 51 + 25.5, 101, h.strip(), KK, 29))
        g.append(ayrac(x + 4, x + 149, 122, r))
        parca = oku(int(s[i * 3:i * 3 + 3]) * 1000 ** (3 - i)).split()
        if len(parca) > 2:
            yari = (len(parca) + 1) // 2
            g.append(yazi(x + 76.5, 152, ' '.join(parca[:yari]), r, 14) + yazi(x + 76.5, 172, ' '.join(parca[yari:]), r, 14))
        else:
            g.append(yazi(x + 76.5, 160, ' '.join(parca), r, 14))
    return ''.join(g)


S1 = svg(650, 180, boluk_tablo(5207048316))
assert oku(5207048316) == 'beş milyar iki yüz yedi milyon kırk sekiz bin üç yüz on altı'
assert oku(7030200) == 'yedi milyon otuz bin iki yüz'
assert oku(602005000400) == 'altı yüz iki milyar beş milyon dört yüz'
B1 = kutu(1, 'Bölükler ve Büyük Sayıları Okuma',
    'Sayıyı sağdan üçer basamaklık bölüklere ayır; soldan başlayıp her bölüğü oku.',
    S1 + acik(f'{N(5207048316)} &nbsp;•&nbsp; Y: yüzler, O: onlar, B: birler &nbsp;•&nbsp; “birler” adı söylenmez.'),
    ornek(1, f'{N(7030200)} nasıl okunur?', ['7 | 030 | 200'], oku(7030200)),
    ornek(2, f'{N(602005000400)} nasıl okunur?', ['602 | 005 | 000 | 400'], oku(602005000400)),
    dene(f'{N(45006)} sayısını oku.', oku(45006)) + dene(f'{N(9000070)} sayısını oku.', oku(9000070))
    + dene(f'{N(810500000)} sayısını oku.', oku(810500000))
    + hata(f'{N(3005000)} nasıl okunur?', 'üç milyon beş', oku(3005000), '005, binler bölüğünde durur; “bin” demeyi unutma.'))


# ================= 2. Büyük sayıları yazma: söz kartından kutulara =================
def kartlar(y, sozler, kutular):
    n = len(kutular)
    w, ara = 132, 24
    x0 = (650 - n * w - (n - 1) * ara) / 2
    g = []
    for i, (soz, rk) in enumerate(zip(sozler, kutular)):
        x = x0 + i * (w + ara)
        bos = soz is None
        g.append(dik(x, y, w, 34, '#fff' if bos else KA, SOLUK if bos else K, 1.4, 17)
                 + yazi(x + w / 2, y + 22, 'söylenmedi' if bos else soz, SOLUK if bos else KK, 12))
        g.append(ok(x + w / 2, y + 36, x + w / 2, y + 58, A if bos else K))
        for j, h in enumerate(rk):
            x1 = x + (w - 34 * len(rk) - 4 * (len(rk) - 1)) / 2 + j * 38
            sifir = h == '0'
            g.append(dik(x1, y + 61, 34, 44, AA if sifir else '#fff', A if sifir else KK, 1.8, 6)
                     + yazi(x1 + 17, y + 93, h, A if sifir else KK, 25))
    return ''.join(g)


assert oku(12005040) == 'on iki milyon beş bin kırk' and oku(3000000011) == 'üç milyar on bir'
S2 = svg(650, 246,
         kartlar(4, ['on iki milyon', 'beş bin', 'kırk'], ['12', '005', '040']),
         cz(20, 122, 630, 122, '#a9d6de'),
         kartlar(134, ['üç milyar', None, None, 'on bir'], ['3', '000', '000', '011']))
assert oku(8060007) == 'sekiz milyon altmış bin yedi' and oku(20000300000) == 'yirmi milyar üç yüz bin'
assert oku(700009) == 'yedi yüz bin dokuz' and oku(15000040) == 'on beş milyon kırk' and oku(2012000000) == 'iki milyar on iki milyon'
B2 = kutu(2, 'Büyük Sayıları Yazma',
    'En soldaki bölükten sonra her bölüğe üç rakam yaz; boş kalan yerlere 0 koy.',
    S2 + acik(f'on iki milyon beş bin kırk = {N(12005040)} &nbsp;•&nbsp; üç milyar on bir = {N(3000000011)}'),
    ornek(1, '“Sekiz milyon altmış bin yedi” sayısını yaz.', ['8 | 060 | 007'], N(8060007)),
    ornek(2, '“Yirmi milyar üç yüz bin” sayısını yaz.', ['20 | 000 | 300 | 000'], N(20000300000)),
    dene('“Yedi yüz bin dokuz” sayısını yaz.', N(700009)) + dene('“On beş milyon kırk” sayısını yaz.', N(15000040))
    + dene('“İki milyar on iki milyon” sayısını yaz.', N(2012000000))
    + hata('“Beş milyon yirmi” nasıl yazılır?', N(520), N(5000020), 'Binler bölüğü söylenmese de yeri boş kalmaz: 000 yazılır.'))


# ================= 3. Basamak değeri: abaküs =================
def abakus(n):
    s = str(n)
    ad = ['yüz binler', 'on binler', 'binler', 'yüzler', 'onlar', 'birler']
    g = [dik(14, 196, 622, 16, KK, KK, 1, 6)]
    for i, h in enumerate(s):
        x = 70 + i * 102
        v = int(h) * 10 ** (len(s) - 1 - i)
        g.append(yazi(x, 14, ad[i], KK, 12.5) + dik(x - 3, 24, 6, 172, '#85b4bd', '#85b4bd', 0, 3))
        for j in range(int(h)):
            g.append(f'<ellipse cx="{x}" cy="{186 - j * 19}" rx="27" ry="9.5" fill="{A if i < 3 else K}" stroke="#fff" stroke-width="1.5"/>')
        g.append(dik(x - 30, 219, 60, 40, '#fff', A if i < 3 else K, 1.8, 6) + yazi(x, 248, h, KK, 26))
        g.append(yazi(x, 282, N(v), A if i < 3 else K, 15))
    return ''.join(g)


S3 = svg(650, 290, abakus(352406))
assert 300000 + 50000 + 2000 + 400 + 6 == 352406
assert 90000000 + 400000 + 6000 + 30 == 90406030 and 5000000 + 30000 + 9 == 5030009 and 6000 + 60 == 6060
B3 = kutu(3, 'Basamak Değeri ve Çözümleme',
    'Bir rakamın basamak değeri, bulunduğu basamağa göre aldığı değerdir.',
    S3 + acik(f'{N(352406)} = {N(300000)} + {N(50000)} + {N(2000)} + 400 + 6 &nbsp;(bu yazıma <u>çözümleme</u> denir)'),
    ornek(1, f'{N(4806219)} sayısında 8 rakamının basamak değeri kaçtır?', ['8, yüz binler basamağındadır.'], N(800000)),
    ornek(2, f'{N(90406030)} sayısını çözümle.', ['0 olan basamaklar yazılmaz.'], f'{N(90000000)} + {N(400000)} + {N(6000)} + 30'),
    dene(f'{N(726583)} sayısında 2’nin basamak değeri kaçtır?', N(20000))
    + dene(f'{N(5000000)} + {N(30000)} + 9 hangi sayıdır?', N(5030009))
    + dene(f'{N(6363)} sayısındaki iki 6’nın basamak değerleri toplamı kaçtır?', N(6060))
    + hata(f'{N(507208)} sayısında 7’nin basamak değeri', '7', N(7000), '7 rakamdır; binler basamağında durduğu için değeri 7 000’dir.'))


# ================= 4. Problem çözme: adımlar + şerit model =================
def adimlar():
    g = []
    for i, (a, b) in enumerate((('1. Anla', 'Ne soruluyor?'), ('2. Planla', 'Şeridi çiz.'), ('3. Çöz', 'İşlemi yap.'), ('4. Kontrol et', 'Mantıklı mı?'))):
        x = 4 + i * 166
        g.append(dik(x, 4, 144, 56, KA if i % 2 == 0 else AA, K if i % 2 == 0 else A, 1.8, 12))
        g.append(yazi(x + 72, 27, a, KK, 16) + yazi(x + 72, 49, b, KOYU, 12.5))
        if i < 3:
            g.append(ok(x + 146, 32, x + 164, 32))
    return ''.join(g)


def serit():
    b = 1.4  # 1 çıkartma = 1,4 birim
    a, f = 245 * b, 60 * b
    x = 96
    g = [yazi(10, 126, 'Defne', KK, 15, 'start'), dik(x, 104, a, 36, KA, K, 2, 4), yazi(x + a / 2, 128, '245', KK, 17)]
    g += [yazi(10, 176, 'Arda', KK, 15, 'start'), dik(x, 154, a, 36, KA, K, 2, 4), yazi(x + a / 2, 178, '245', KK, 17),
          dik(x + a, 154, f, 36, AA, A, 2, 4), yazi(x + a + f / 2, 178, '60', A, 17)]
    g.append(cz(x + a, 100, x + a, 154, SOLUK, 1.2, True))
    xb = x + a + f + 18
    g.append(f'<path d="M{xb} 104h10V190h-10" fill="none" stroke="{KK}" stroke-width="2"/>' + yazi(xb + 46, 156, '?', A, 30))
    return ''.join(g)


assert 245 + (245 + 60) == 550 and 128 - 35 == 93 and 96 // 3 == 32 and 75 * 3 == 225 and (48 - 10) // 2 == 19 and 80 - 25 == 55 and 40 - 15 == 25
S4 = svg(650, 196, adimlar(), serit())
B4 = kutu(4, 'Problem Çözme Adımları',
    'Problemi anla, şerit model çizerek planla, çöz ve sonucu kontrol et.',
    S4 + acik('Defne’nin 245 çıkartması var. Arda’nın çıkartmaları ondan 60 fazla. İkisinin toplam kaç çıkartması var?<br>'
              'Arda: 245 + 60 = 305 &nbsp;•&nbsp; Toplam: 245 + 305 = 550 &nbsp;•&nbsp; Kontrol: 550 − 305 = 245 ✓'),
    ornek(1, 'Mert 128 sayfa okudu. Selin ondan 35 sayfa az okudu. Selin kaç sayfa okudu?', ['“Az” → çıkar: 128 − 35'], '93 sayfa'),
    ornek(2, '96 boncuk 3 kutuya eşit paylaştırılıyor. Bir kutuda kaç boncuk olur?', ['3 eş parça: 96 ÷ 3'], '32 boncuk'),
    dene('Ali’nin 75 lirası var. Ece’nin parası Ali’ninkinin 3 katı. Ece’nin kaç lirası var?', '225')
    + dene('48 cm’lik ip iki parçaya kesiliyor. Biri diğerinden 10 cm uzun. Kısa parça kaç cm?', '19 cm')
    + dene('Bir sayının 25 fazlası 80 ise bu sayı kaçtır?', '55')
    + hata('Ayşe’nin 40 fındığı var. Bu, Can’ınkinden 15 fazla. Can’ın kaç fındığı var?', '55', '25', '“Fazla” görünce hemen toplama: fazla olan Ayşe’dir, Can’ın fındığı azdır.'))


# ================= 5. Toplama–çıkarma: parça–bütün şeridi ve alt alta işlem =================
def kitaplar(x, y, w, h, renk):
    g, i, cx = [], 0, x + 6
    while cx + 11 < x + w - 4:
        k = (0, 7, 3, 10)[i % 4]
        g.append(dik(cx, y + 6 + k, 9, h - 6 - k, renk[i % 2], '#fff', 1, 2))
        cx += 11
        i += 1
    return ''.join(g)


def altalta(x0, ust, alt, isaret, sonuc, baslik, renk):
    g = [yazi(x0 + 75, 172, baslik, renk, 13)]
    for y, s in ((200, ust), (228, alt), (266, sonuc)):
        for i, h in enumerate(reversed(str(s))):
            g.append(yazi(x0 + 140 - i * 24, y, h, renk if y == 266 else KK, 22))
    g.append(yazi(x0 + 2, 228, isaret, renk, 22) + cz(x0 - 8, 240, x0 + 154, 240, KK, 2))
    return ''.join(g)


hik, butun = 7850, 12500
bil = butun - hik
assert bil == 4650 and hik + bil == butun
w1 = 620 * hik / butun
g = [yazi(325, 18, 'Kütüphanedeki bütün kitaplar: ' + N(butun), KK, 15), ayrac(16, 634, 36, KK, -9),
     dik(15, 44, w1, 66, '#fff', K, 2), kitaplar(15, 44, w1, 66, (K, '#4fb3c4')),
     dik(15 + w1, 44, 620 - w1, 66, '#fff', A, 2), kitaplar(15 + w1, 44, 620 - w1, 66, (A, '#e0a63a')),
     yazi(15 + w1 / 2, 134, 'hikâye kitabı: ' + N(hik), K, 15), yazi(15 + w1 + (620 - w1) / 2, 134, 'bilim kitabı: ?', A, 15),
     cz(20, 148, 630, 148, '#a9d6de'),
     altalta(100, butun, hik, '−', bil, 'bütün − parça = parça', A),
     altalta(400, hik, bil, '+', butun, 'kontrol: parça + parça = bütün', K),
     cz(325, 160, 325, 272, '#a9d6de')]
S5 = svg(650, 276, *g)
assert 23480 + 9675 == 33155 and 40000 - 18365 == 21635 and 6048 + 2975 == 9023 and 15300 - 7842 == 7458 and 12000 - 4560 == 7440 and 5000 - 246 == 4754
B5 = kutu(5, 'Toplama ve Çıkarma Problemleri',
    'Bütün için parçaları topla; bir parça için bütünden öbür parçayı çıkar.',
    S5 + acik('Alt alta yazarken birler birlerin, onlar onların altına gelir.'),
    ornek(1, f'Bir müzeyi cumartesi {N(23480)}, pazar {N(9675)} kişi gezdi. Toplam kaç kişi gezdi?', [f'{N(23480)} + {N(9675)}'], N(33155) + ' kişi'),
    ornek(2, f'{N(40000)} fidanın {N(18365)} tanesi dikildi. Kaç fidan kaldı?', [f'{N(40000)} − {N(18365)}'], N(21635) + ' fidan'),
    dene(f'{N(6048)} + {N(2975)} kaçtır?', N(9023)) + dene(f'{N(15300)} − {N(7842)} kaçtır?', N(7458))
    + dene(f'▢ + {N(4560)} = {N(12000)} ise ▢ kaçtır?', N(7440))
    + hata(f'{N(5000)} − 246', N(5246), N(4754), 'Alttaki rakam büyükse ters çıkarma; soldaki basamaktan onluk boz.'))


# ================= 6. Çarpma: alan modeli =================
def alan_modeli():
    x, y, b = 70, 42, 14.2
    w1, w2, h1, h2 = 30 * b, 6 * b * 1.6, 20 * 7.2, 4 * 7.2 * 1.9
    g = []
    for ix, (bw, ew) in enumerate(((w1, 30), (w2, 6))):
        for iy, (bh, eh) in enumerate(((h1, 20), (h2, 4))):
            cx, cy = x + (w1 if ix else 0), y + (h1 if iy else 0)
            g.append(dik(cx, cy, bw, bh, (KA, '#ecf9fb', AA, '#fff4d6')[ix * 2 + iy], KK, 2))
            if iy == 0:
                g.append(yazi(cx + bw / 2, cy + bh / 2 - 6, f'{eh} × {ew}', KOYU, 15) + yazi(cx + bw / 2, cy + bh / 2 + 24, str(eh * ew), KK, 26))
            else:
                g.append(yazi(cx + bw / 2, cy + 22, f'{eh} × {ew}', KOYU, 14) + yazi(cx + bw / 2, cy + 46, str(eh * ew), KK, 20))
    g.append(yazi(x + w1 / 2, 30, '30', K, 19) + yazi(x + w1 + w2 / 2, 30, '6', A, 19))
    g.append(yazi(46, y + h1 / 2 + 7, '20', K, 19) + yazi(46, y + h1 + h2 / 2 + 7, '4', A, 19))
    g.append(yazi(x + (w1 + w2) / 2, y + h1 + h2 + 28, '600 + 120 + 120 + 24 = 864', KK, 19))
    return ''.join(g)


assert 20 * 30 + 20 * 6 + 4 * 30 + 4 * 6 == 24 * 36 == 864
S6 = svg(650, 274, alan_modeli())
assert 125 * 16 == 2000 and 308 * 45 == 13860 and 213 * 32 == 6816 and 150 * 40 == 6000 and 105 * 204 == 21420 and 34 * 12 == 408
B6 = kutu(6, 'Çarpma Problemleri',
    'Eşit sayılar tekrar tekrar toplanıyorsa çarp; büyük sayıyı parçalayabilirsin.',
    acik('Salonda 24 sıra, her sırada 36 koltuk var. Kaç koltuk var? &nbsp; 24 = 20 + 4 &nbsp;ve&nbsp; 36 = 30 + 6') + S6,
    ornek(1, 'Bir fırın günde 125 simit yapıyor. 16 günde kaç simit yapar?', ['125 × 16 = 1 250 + 750'.replace('1 250', N(1250))], N(2000) + ' simit'),
    ornek(2, 'Bir kitap 308 sayfa. Bu kitaptan 45 tane basılırsa kaç sayfa basılır?', [f'308 × 45 = {N(12320)} + {N(1540)}'], N(13860) + ' sayfa'),
    dene('213 × 32 kaçtır?', N(6816)) + dene('Bir kolide 150 ataç var. 40 kolide kaç ataç olur?', N(6000))
    + dene('105 × 204 kaçtır?', N(21420))
    + hata('34 × 12', '102', '408', 'İkinci satır onlar içindir: 34 × 10 = 340, yani bir basamak sola yazılır.'))


# ================= 7. Bölme: kalanı yorumlama (servis otobüsleri) =================
def otobus(x, y, kisi, etiket):
    dolu = kisi == 30
    r, d = (K, KA) if dolu else (A, AA)
    g = [dik(x, y, 118, 96, d, r, 2.2, 16)]
    for i in range(30):
        g.append(daire(x + 17 + (i % 6) * 17, y + 14 + (i // 6) * 15, 5.6, r if i < kisi else '#fff', r, 1.2))
    g.append(daire(x + 28, y + 98, 11, KOYU, '#fff', 3) + daire(x + 90, y + 98, 11, KOYU, '#fff', 3))
    g.append(yazi(x + 59, y + 132, etiket, r, 15))
    return ''.join(g)


assert 134 == 30 * 4 + 14 and 14 < 30
S7 = svg(650, 142, *[otobus(6 + i * 130, 2, 30, '30 kişi') for i in range(4)], otobus(526, 2, 14, '14 kişi'))
assert 750 // 25 == 30 and 750 % 25 == 0 and divmod(200, 12) == (16, 8) and 95 // 8 == 11 and -(-62 // 4) == 16 and 1234 % 15 == 4 and -(-47 // 5) == 10


def soruk(a, b, c):
    return (f'<div style="display:flex;gap:8px;align-self:stretch;justify-content:center">'
            + ''.join(f'<div class="formul" style="font-size:13px;flex:1;flex-direction:column;gap:0;white-space:normal;text-align:center">{x}<span style="color:{A}">{y}</span></div>' for x, y in (a, b, c)) + '</div>')


B7 = kutu(7, 'Bölme Problemleri ve Kalan',
    'Kalan bölenden küçüktür; kalanla ne yapacağını soru belirler.',
    acik('134 öğrenci, 30 kişilik otobüslerle geziye gidecek.<br>134 ÷ 30 → bölüm 4, kalan 14 &nbsp;•&nbsp; 30 × 4 + 14 = 134') + S7
    + soruk(('Kaç otobüs tam dolar?', '4 (bölüm)'), ('Son otobüste kaç kişi var?', '14 (kalan)'), ('En az kaç otobüs gerekir?', '5 (bölüm + 1)')),
    ornek(1, '750 kitap 25 rafa eşit dizilirse bir rafta kaç kitap olur?', ['750 ÷ 25 (kalan yok)'], '30 kitap'),
    ornek(2, '200 elma, 12’şerli kasalara konuyor. Kaç kasa dolar, kaç elma artar?', ['200 = 12 × 16 + 8'], '16 kasa, 8 elma'),
    dene('95 kalemle 8’li kaç tam paket yapılır?', '11') + dene('62 kişi 4 kişilik masalara oturacak. En az kaç masa gerekir?', '16')
    + dene(f'{N(1234)} ÷ 15 işleminde kalan kaçtır?', '4')
    + hata('47 topun hepsi 5’erli torbalara konacak. En az kaç torba gerekir?', '9', '10', '9 torbadan sonra 2 top açıkta kalır; onlara da bir torba gerekir.'))


# ================= 8. Çok adımlı problem, tahmin ve kontrol =================
def koli(x, y):
    g = [dik(x, y, 40, 32, '#e8c48a', '#8a5a1a', 1.5, 3), dik(x + 15, y, 10, 32, '#f4ddb0', '#8a5a1a', 1)]
    return ''.join(g)


def akis(y, ad, renk, dolgu, k1, k2, k3):
    g = [yazi(10, y + 34, ad, renk, 15, 'start')]
    for i, (a, b) in enumerate((k1, k2, k3)):
        x = 108 + i * 188
        g.append(dik(x, y, 158, 56, dolgu, renk, 2, 12) + yazi(x + 79, y + 23, a, KOYU, 12.5) + yazi(x + 79, y + 45, b, renk, 15.5))
        if i < 2:
            g.append(ok(x + 161, y + 28, x + 185, y + 28, renk))
    return ''.join(g)


assert 6 * 48 == 288 and 288 - 95 == 193 and 6 * 50 == 300 and 300 - 100 == 200
S8 = svg(660, 186, *[koli(108 + i * 58, 4) for i in range(6)], yazi(545, 26, '6 koli × 48 kalem', KK, 13),
         akis(48, 'Kesin', K, KA, ('1. adım', '6 × 48 = 288'), ('2. adım', '288 − 95 = 193'), ('Sonuç', '193 kalem')),
         akis(124, 'Tahmin', A, AA, ('48 yerine 50', '6 × 50 = 300'), ('95 yerine 100', '300 − 100 = 200'), ('Kontrol', '193 ≈ 200 ✓')))
assert 4 * 125 - 80 == 420 and 400 + 200 == 600 and 3 * 24 // 4 == 18 and 50 * 40 == 2000 and 500 - 3 * 85 == 245 and 298 * 40 == 11920 and 300 * 40 == 12000
B8 = kutu(8, 'Çok Adımlı Problem, Tahmin ve Kontrol',
    'Adımları sırayla çöz; sayıları yuvarlayıp sonucu kontrol et.',
    acik('6 kolinin her birinde 48 kalem var. 95 kalem dağıtılırsa kaç kalem kalır?') + S8
    + acik('≈ işareti “yaklaşık olarak” diye okunur.'),
    ornek(1, '4 kasanın her birinde 125 şişe su var. 80 şişe satıldı. Kaç şişe kaldı?', ['4 × 125 = 500', '500 − 80'], '420 şişe'),
    ornek(2, '396 + 207 işleminin sonucunu tahmin et.', ['396 ≈ 400, 207 ≈ 200', '400 + 200'], 'yaklaşık 600'),
    dene('3 kutuda 24’er boya var. Boyalar 4 öğrenciye eşit verilirse birine kaç boya düşer?', '18')
    + dene('51 × 39 işlemini onluklara yuvarlayarak tahmin et.', N(2000))
    + dene('500 lirayla 85 liralık 3 kitap alan kişiye kaç lira kalır?', '245')
    + hata(f'298 × 40 işleminde hangi sonuç doğrudur?', N(1192), N(11920), f'Tahmin: 300 × 40 = {N(12000)}. {N(1192)} bundan çok uzak; bir sıfır unutulmuş.'))

yaz(D, PID, 'Doğal Sayılar ve İşlemler', 'Doğal Sayılar ve İşlemler – Konu Özeti',
    ['Büyük sayıları okuma ve yazma', 'Basamak değeri', 'Problem çözme', 'Toplama ve çıkarma', 'Çarpma', 'Bölme', 'Tahmin'],
    '', 'DOĞAL SAYILAR VE İŞLEMLER', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='', ders='5. Sınıf Matematik', tema='lgs')
