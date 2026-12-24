"""5. Sınıf İstatistiksel Araştırma Süreci konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import math, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '5-sinif-veri-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
KIRM, YES, MOR, SARI, YSL = '#d9534f', '#2f9e5b', '#7b5fb5', '#f2b92c', '#7cbf5a'

SAYAC = [0]


def hata_(durum, yanlis, dogru, neden):
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


def dene(soru, cevap):
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K}">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            f'<div style="flex:1;min-height:46px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=1.4):
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def daire(x, y, r, dolgu, renk=KK, kal=1.4):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def yol(d, dolgu='none', renk=KK, kal=1.6):
    return f'<path d="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}" stroke-linejoin="round" stroke-linecap="round"/>'


def elma(x, y):
    return (daire(x - 5, y + 2, 9, KIRM, KIRM) + daire(x + 5, y + 2, 9, KIRM, KIRM)
            + yol(f'M{x} {y-5}q1 -7 5 -9', 'none', '#6b4a2b', 2) + yol(f'M{x+3} {y-11}q8 -5 11 0q-6 5 -11 0z', YES, YES, 1))


def muz(x, y):
    return yol(f'M{x-13} {y-8}Q{x-6} {y+12} {x+13} {y+4}Q{x+16} {y+8} {x+12} {y+10}Q{x-10} {y+22} {x-17} {y-7}z', SARI, '#9a7400', 1.4)


def cilek(x, y):
    g = yol(f'M{x-11} {y-5}Q{x} {y-11} {x+11} {y-5}Q{x+10} {y+7} {x} {y+14}Q{x-10} {y+7} {x-11} {y-5}z', '#e0446a', '#a5284a', 1.2)
    g += yol(f'M{x-8} {y-7}l8 2l8 -2l-5 -4l-3 3l-3 -3z', YES, YES, 1)
    for dx, dy in ((-4, 0), (4, 0), (0, 5)):
        g += daire(x + dx, y + dy, 1.1, '#fff', '#fff', 0)
    return g


def etiket(x, y, w, m, renk=K, boy=14):
    return dik(x, y, w, 28, '#fff', renk, 1.6, 8) + yazi(x + w / 2, y + 19, m, boy, KK)


# ================= 1. Kategorik veri: cevapları sepetlere ayır =================
cevaplar = 'E M Ç E E M Ç E M Ç E Ç'.split()
ciz = {'E': elma, 'M': muz, 'Ç': cilek}
sayi1 = {m: cevaplar.count(m) for m in 'EMÇ'}
assert sum(sayi1.values()) == 12
g = [dik(120, 4, 410, 34, AA, A, 1.6, 17), yazi(325, 27, 'Sınıfımız en çok hangi meyveyi seviyor?', 15)]
g.append(yazi(10, 68, '12 cevap:', 14, KK, 'start'))
for i, c in enumerate(cevaplar):
    x = 112 + i * 44
    g.append(dik(x - 20, 46, 40, 40, '#fff', '#9fc9d1', 1.2, 9) + ciz[c](x, 64))
for i, (m, ad) in enumerate((('E', 'elma'), ('M', 'muz'), ('Ç', 'çilek'))):
    cx = 120 + i * 205
    g.append(yol(f'M{cx} 90v20', 'none', A, 2.5) + yol(f'M{cx-6} 104l6 9l6 -9z', A, A, 1))
    g.append(yol(f'M{cx-92} 150H{cx+92}L{cx+74} 204H{cx-74}z', '#f3dfb6', '#a8793a', 2))
    n = sayi1[m]
    for j in range(n):
        g.append(ciz[m](cx - (n - 1) * 16 + j * 32, 137 + (j % 2) * -6))
    g.append(yazi(cx, 184, f'{ad}: {n} kişi', 17))
S1 = svg(650, 208, *g)
B1 = kutu(1, 'Kategorik Veri ve Araştırma Sorusu',
    'Araştırma sorusunda cevap kişiden kişiye değişir. Cevaplar grup adıysa (renk, meyve, spor) veri <u>kategoriktir</u>.',
    '<style>.baslik-kutusu h1{font-size:19px}</style>' + S1 + '<div class="kural" style="font-size:13px">Veri: topladığın cevaplar. Kategorik veri: gruplara ayrılan cevaplar.</div>',
    ornek(1, '“Arkadaşlarımın en sevdiği renk hangisi?” sorusunun verisi ne tür veridir?', ['Cevaplar renk adlarıdır: mavi, mor…'], 'Kategorik veri'),
    ornek(2, '“Ben bu sabah kaçta kalktım?” bir araştırma sorusu mudur?', ['Tek kişinin tek cevabı var.'], 'Hayır'),
    dene('Kedi, kuş, kedi, balık, kuş: Bu cevaplar kaç gruba ayrılır?', '3')
    + dene('“Ayakkabım ne renk?” sorusunu sınıfın için araştırma sorusu yap.', 'örnek: En çok hangi renk giyiliyor?')
    + dene('“En sevdiğin mevsim hangisi?” sorusunun cevapları en çok kaç gruba ayrılır?', '4')
    + hata_('Cevaplar “kırmızı, mavi, mavi”. Bunlar veri midir?', 'Hayır', 'Evet', 'Veri yalnız sayı değildir; renk adı da veridir.'))


# ================= 2. Anket sorusu: kötü ve iyi form =================
def pano(x, baslik, renk, satirlar, secenek):
    g = [dik(x, 16, 300, 190, '#fff', renk, 2.2, 12), dik(x + 105, 6, 90, 22, '#d5dee0', '#6d858b', 1.4, 6)]
    g.append(yazi(x + 150, 50, baslik, 15, renk))
    for i, s in enumerate(satirlar):
        g.append(yazi(x + 150, 74 + i * 19, s, 13.5, KOYU))
    for i, s in enumerate(secenek):
        yy = 112 + i * 23
        g.append(dik(x + 80, yy, 15, 15, '#fff', KK, 1.6, 3) + yazi(x + 106, yy + 13, s, 13.5, KK, 'start'))
    return ''.join(g)


S2 = svg(650, 262,
         pano(10, '✗ Yönlendiren soru', '#c0392b', ['Kitap okumak en güzel iş,', 'değil mi?'], ['Evet', 'Tabii ki']),
         pano(340, '✓ Açık ve tarafsız soru', '#12894f', ['Hafta sonu en çok', 'ne yaparsın?'], ['Oyun', 'Kitap okuma', 'Spor', 'Diğer']),
         dik(10, 218, 300, 40, KA, K, 1.4, 10), yazi(160, 243, 'ANKET: sorar, cevabı yazarsın', 13.5),
         dik(340, 218, 300, 40, AA, A, 1.4, 10), yazi(490, 243, 'GÖZLEM: bakar, sayarsın', 13.5))
B2 = kutu(2, 'Veri Toplama ve Anket Sorusu',
    'İyi anket sorusu açık ve tarafsızdır; herkes kendine uyan seçeneği bulabilir.', S2,
    ornek(1, 'Bahçedeki kedilerin en çok hangi renk olduğunu nasıl öğrenirsin?', ['Kedilere soru soramazsın.'], 'Gözlem yaparım.'),
    ornek(2, '“En sevdiğin renk?” sorusunda yalnız Mavi ve Kırmızı var. Ne eklemelisin?', ['Yeşil seven işaretleyemez.'], '“Diğer” seçeneği'),
    dene('Arkadaşlarının en sevdiği dersi öğrenmek için anket mi, gözlem mi yaparsın?', 'anket')
    + dene('“Sence de en iyi ders resim, değil mi?” tarafsız bir soru mudur?', 'hayır')
    + dene('28 kişilik sınıfta herkese bir soruyu bir kez sorarsan kaç cevap toplarsın?', '28')
    + hata_('Bir öğrenci ankete iki kez cevap verdi.', 'İkisi de sayılır', 'Biri sayılır', 'Her kişi bir kez sayılmalı; yoksa sonuç değişir.'))


# ================= 3. Çetele ve sıklık tablosu =================
def cetele(x, y, n, renk=KK, ara=9, boy=26):
    g, bx = [], x
    while n > 0:
        m = min(n, 5)
        for i in range(min(m, 4)):
            g.append(cz(bx + i * ara, y, bx + i * ara, y + boy, renk, 2.6))
        if m == 5:
            g.append(cz(bx - 5, y + boy - 4, bx + 3 * ara + 5, y + 4, A, 2.8))
        bx += 3 * ara + 20
        n -= 5
    return ''.join(g)


def surat(x, y, t):
    """kedi (Kd), köpek (Kp), balık (B), kuş (Ks)."""
    if t == 'Kd':
        return (yol(f'M{x-11} {y-2}L{x-10} {y-15}L{x-2} {y-9}M{x+11} {y-2}L{x+10} {y-15}L{x+2} {y-9}', '#f2a65a', '#a8601a')
                + daire(x, y, 11, '#f2a65a', '#a8601a') + daire(x - 4, y - 2, 1.6, KOYU, KOYU, 0) + daire(x + 4, y - 2, 1.6, KOYU, KOYU, 0)
                + yol(f'M{x-3} {y+4}q3 3 6 0', 'none', KOYU, 1.2))
    if t == 'Kp':
        return (daire(x, y, 11, '#d8b08c', '#7a5230') + yol(f'M{x-8} {y-9}q-10 0 -7 15q6 0 7 -9z', '#7a5230', '#7a5230', 1)
                + yol(f'M{x+8} {y-9}q10 0 7 15q-6 0 -7 -9z', '#7a5230', '#7a5230', 1)
                + daire(x - 4, y - 2, 1.6, KOYU, KOYU, 0) + daire(x + 4, y - 2, 1.6, KOYU, KOYU, 0) + daire(x, y + 4, 2.6, KOYU, KOYU, 0))
    if t == 'B':
        return (yol(f'M{x+5} {y}l10 -8v16z', '#4fb3d4', '#1d6f8c') + f'<ellipse cx="{x-3}" cy="{y}" rx="11" ry="8" fill="#4fb3d4" stroke="#1d6f8c" stroke-width="1.4"/>'
                + daire(x - 8, y - 2, 1.8, KOYU, KOYU, 0))
    return (daire(x, y + 1, 10, '#8ccf6b', '#3d7d27') + yol(f'M{x+9} {y-3}l8 3l-8 4z', SARI, '#9a7400', 1)
            + daire(x + 3, y - 3, 1.7, KOYU, KOYU, 0) + yol(f'M{x-7} {y+1}q6 8 11 1', 'none', '#3d7d27', 1.4))


ham = 'Kd Kp B Kd Ks Kd Kp Kd B Kp Ks Kd Kp Kd Ks Kp Kd Ks'.split()
hs = {t: ham.count(t) for t in ('Kd', 'Kp', 'B', 'Ks')}
assert hs == {'Kd': 7, 'Kp': 5, 'B': 2, 'Ks': 4}
g = [yazi(325, 16, '“Hangi evcil hayvanı seversin?” (18 cevap)', 14)]
for i, t in enumerate(ham):
    g.append(surat(45 + (i % 9) * 70, 44 + (i // 9) * 34, t))
top = 106
g.append(dik(40, top, 570, 30, K, K) + yazi(130, top + 21, 'Hayvan', 14, '#fff') + yazi(370, top + 21, 'Çetele', 14, '#fff') + yazi(550, top + 21, 'Sıklık değeri', 14, '#fff'))
for i, (t, ad) in enumerate((('Kd', 'Kedi'), ('Kp', 'Köpek'), ('B', 'Balık'), ('Ks', 'Kuş'))):
    y = top + 30 + i * 38
    g.append(dik(40, y, 570, 38, '#fff' if i % 2 else '#f2fbfc', '#85b4bd', 1) + surat(75, y + 20, t) + yazi(140, y + 25, ad, 15)
             + cetele(270, y + 6, hs[t]) + yazi(550, y + 26, str(hs[t]), 19, K))
g.append(cz(220, top, 220, top + 182, KK, 1.2) + cz(490, top, 490, top + 182, KK, 1.2))
S3 = svg(650, 292, *g)
B3 = kutu(3, 'Çetele ve Sıklık Tablosu',
    'Her cevap için bir çizgi çek; beşinci çizgi dördünü keser. Bir grubun toplam sayısı onun <u>sıklık değeridir</u>.', S3,
    ornek(1, f'Bu çetele kaçtır? {svg(100, 22, cetele(8, 2, 12, KK, 6, 18))}', ['İki beşlik ve 2 çizgi: 5 + 5 + 2'], '12'),
    ornek(2, '9 sayısı çeteleyle nasıl yazılır?', ['9 = 5 + 4'], '1 beşlik ve 4 çizgi'),
    dene('2 beşlik ve 3 tek çizgi kaç eder?', '13')
    + dene('Sıklık değerleri 8, 6 ve 4 ise kaç cevap toplanmıştır?', '18')
    + dene('Yukarıdaki tabloda kedi, balıktan kaç fazladır?', '5')
    + hata_('Dört çizgiyi kesen bir beşlik kaç eder?', '4', '5', 'Kesen çapraz çizgi de bir cevaptır.'))


# ================= 4. Nokta grafiği =================
mev = [('İlkbahar', 5, YSL), ('Yaz', 8, SARI), ('Sonbahar', 2, '#e08a3c'), ('Kış', 4, '#5aa7d6')]
g = [yazi(325, 16, 'En sevilen mevsim', 16)]
for i, (ad, n, r) in enumerate(mev):
    x = 125 + i * 140
    for j in range(n):
        g.append(daire(x, 238 - j * 27, 11.5, r, KK, 1.4))
    g.append(yazi(x, 280, ad, 15))
g.append(cz(60, 256, 600, 256, KOYU, 2))
g.append(yol('M300 52H282', 'none', A, 2) + yol('M284 46l-10 6l10 6z', A, A, 1) + yazi(308, 57, '1 nokta = 1 öğrenci', 14, A, 'start'))
S4 = svg(650, 288, *g)
ms = {a: n for a, n, _ in mev}
assert sum(ms.values()) == 19 and ms['İlkbahar'] - ms['Sonbahar'] == 3 and ms['Kış'] + 3 == 7 and min(ms, key=ms.get) == 'Sonbahar'
B4 = kutu(4, 'Nokta Grafiği',
    'Nokta grafiğinde her cevap, kendi grubunun üstüne konan bir noktadır. Noktalar eşit aralıkla dizilir.', S4,
    ornek(1, 'Yaz mevsimini kaç öğrenci seçti?', ['Yazın üstündeki noktaları say.'], str(ms['Yaz'])),
    ornek(2, 'Bu grafik için kaç öğrenciye soru soruldu?', ['5 + 8 + 2 + 4'], '19'),
    dene('İlkbaharı seçenler, sonbaharı seçenlerden kaç fazladır?', '3')
    + dene('En az seçilen mevsim hangisidir?', 'sonbahar')
    + dene('Sıklık değeri sonbaharınkinin 4 katı olan mevsim hangisidir?', 'yaz')
    + hata_('Grafikteki bir nokta neyi gösterir?', 'Bir mevsimi', 'Bir öğrenciyi', 'Mevsim alttaki addır; her nokta bir kişinin cevabıdır.'))


# ================= 5. Sütun grafiği =================
spor = [('Yüzme', 12, '#3f8fd2'), ('Futbol', 14, YES), ('Voleybol', 8, SARI), ('Basketbol', 6, '#e0773c')]
Y = lambda v: 250 - v * 13.5
g = [yazi(330, 18, 'En sevilen spor dalı', 16)]
for v in range(0, 17, 2):
    g.append(cz(120, Y(v), 540, Y(v), '#bcdde3', 1) + yazi(110, Y(v) + 5, str(v), 13, KOYU, 'end'))
for i, (ad, n, r) in enumerate(spor):
    x = 150 + i * 98
    g.append(dik(x, Y(n), 58, 250 - Y(n), r, KK, 1.4) + yazi(x + 29, 270, ad, 13.5))
g.append(cz(120, 250, 545, 250, KOYU, 2) + cz(120, 250, 120, 28, KOYU, 2))
g.append(yazi(12, 40, 'Öğrenci', 13.5, A, 'start') + yazi(12, 58, 'sayısı', 13.5, A, 'start'))
g.append(yazi(560, 96, 'Aralıklar', 13.5, A, 'start') + yazi(560, 114, 'eşit: 2’şer', 13.5, A, 'start'))
g.append(yazi(560, 240, 'Sayma', 13.5, A, 'start') + yazi(560, 258, '0’dan başlar', 13.5, A, 'start'))
g.append(yazi(330, 292, 'Spor dalı', 13.5, A))
S5 = svg(660, 298, *g)
ss = {a: n for a, n, _ in spor}
assert ss['Yüzme'] - ss['Basketbol'] == 6 and sum(ss.values()) == 40 and ss['Voleybol'] + ss['Basketbol'] == 14 and ss['Futbol'] - ss['Voleybol'] == 6
B5 = kutu(5, 'Sütun Grafiği',
    'Her grubun bir sütunu vardır. Sütunun boyu, o grubun sıklık değerini gösterir.', S5,
    ornek(1, 'Yüzmeyi seçenler basketbolu seçenlerden kaç fazladır?', ['12 − 6'], '6'),
    ornek(2, 'Ankete toplam kaç öğrenci katıldı?', ['12 + 14 + 8 + 6'], '40'),
    dene('En çok seçilen spor dalı hangisidir?', 'futbol')
    + dene('Voleybol ve basketbolu seçenler toplam kaç kişidir?', '14')
    + dene('Sütunu 10 çizgisini geçen spor dalları hangileridir?', 'yüzme ve futbol')
    + hata_('Basketbol sütunu 0’ın üstündeki 3. çizgide bitiyor.', '3 kişi', '6 kişi', 'Her aralık 2 kişidir: 2, 4, 6 diye say.'))


# ================= 6. Daire grafiği: sıradaki 24 kişi daireye sarılır =================
def dilim(cx, cy, r, a0, a1, renk):
    """a0, a1: bütünün kesri olarak başlangıç ve bitiş (12 yönünden saat yönünde)."""
    p = lambda a: (cx + r * math.sin(2 * math.pi * a), cy - r * math.cos(2 * math.pi * a))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return yol(f'M{cx} {cy}L{x0:.2f} {y0:.2f}A{r} {r} 0 {int(a1 - a0 > .5)} 1 {x1:.2f} {y1:.2f}z', renk, KK, 1.6)


ul = [('Yürüyen', 12, '#5cbf9a'), ('Servis', 6, SARI), ('Otobüs', 3, '#e58a8a'), ('Bisiklet', 3, '#8fa8e0')]
assert sum(n for _, n, _ in ul) == 24
g = [yazi(325, 15, 'Okula ulaşım: 24 öğrenci yan yana', 14)]
i = 0
for ad, n, r in ul:
    for _ in range(n):
        x = 37 + i * 25
        g.append(daire(x, 34, 6, r, KK, 1.1) + yol(f'M{x-9} 56q0 -14 9 -14q9 0 9 14z', r, KK, 1.1))
        i += 1
g.append(yol('M325 62v16', 'none', A, 2.5) + yol('M319 74l6 9l6 -9z', A, A, 1))
a = 0
cx, cy, r = 225, 196, 105
for ad, n, renk in ul:
    b = a + n / 24
    g.append(dilim(cx, cy, r, a, b, renk))
    m = 2 * math.pi * (a + b) / 2
    g.append(yazi(cx + r * .62 * math.sin(m), cy - r * .62 * math.cos(m) + 6, str(n), 17))
    a = b
for j, (ad, n, renk) in enumerate(ul):
    y = 108 + j * 48
    pay = {12: 'bütünün yarısı', 6: 'bütünün çeyreği', 3: 'çeyreğin yarısı'}[n]
    g.append(dik(380, y, 24, 24, renk, KK, 1.4, 5) + yazi(414, y + 12, f'{ad}: {n} kişi', 15, KK, 'start') + yazi(414, y + 31, pay, 13, SOLUK, 'start'))
S6 = svg(650, 306, *g)
B6 = kutu(6, 'Daire Grafiği',
    'Dairenin tamamı grubun tamamıdır. Her dilim bir parçadır; dilim büyüdükçe sıklık değeri artar.', S6,
    ornek(1, 'Servisle gelenler bütünün ne kadarıdır?', ['24’ün 6’sı: dört eş parçadan biri'], 'Çeyreği (' + 'dörtte biri)'),
    ornek(2, 'Başka bir grafikte 32 kişinin yarısı yürüyor. Yürüyen kaç kişidir?', ['32 ÷ 2'], '16'),
    dene('Yukarıda yürüyenler, servisle gelenlerin kaç katıdır?', '2')
    + dene('Otobüs ve bisiklet birlikte bütünün ne kadarıdır?', 'çeyreği')
    + dene('Üç dilimli bir grafikte bir dilim yarım, biri çeyrek daire. Üçüncü dilim ne kadardır?', 'çeyrek')
    + hata_('Çeyrek dilim her zaman kaç kişidir?', '6 kişi', 'Grubun dörtte biri', 'Kişi sayısı grubun tamamına göre değişir.'))


# ================= 7. Aynı veri, üç grafik =================
don = [('Çikolata', 'Çik.', 6, '#a0714f'), ('Vanilya', 'Van.', 3, '#f3d27a'), ('Limon', 'Lim.', 3, '#b9d955')]
g = []
for k_, (bas, alt) in enumerate((('Nokta grafiği', 'tek tek saymak'), ('Sütun grafiği', 'grupları karşılaştırmak'), ('Daire grafiği', 'bütünün parçaları'))):
    x0 = 6 + k_ * 218
    g.append(dik(x0, 4, 202, 256, '#fff', '#9fc9d1', 1.4, 12) + yazi(x0 + 101, 26, bas, 15) + yazi(x0 + 101, 250, alt, 13, A))
for i, (ad, kisa, n, r) in enumerate(don):
    x = 47 + i * 60
    for j in range(n):
        g.append(daire(x, 195 - j * 24, 10, r))
    g.append(yazi(x, 227, kisa, 13))
    x = 244 + i * 62
    g.append(dik(x, 208 - n * 24, 38, n * 24, r) + yazi(x + 19, 208 - n * 24 - 6, str(n), 14) + yazi(x + 19, 227, kisa, 13))
g.append(cz(20, 210, 194, 210) + cz(236, 208, 424, 208))
a = 0
for ad, kisa, n, r in don:
    b = a + n / 12
    g.append(dilim(543, 125, 75, a, b, r))
    m = math.pi * (a + b)
    g.append(yazi(543 + 45 * math.sin(m), 125 - 45 * math.cos(m) + 5, kisa, 13))
    a = b
g.append(yazi(543, 224, '12 kişi', 13))
S7 = svg(650, 264, *g)
assert [n for *_, n, _ in don] == [6, 3, 3] and 6 * 2 == 12
B7 = kutu(7, 'Yorumlama ve Grafik Seçme',
    'Dağılımda en çok, en az ve eşit olan gruplara bak. Grafiği göstermek istediğin şeye göre seç.',
    '<div class="kural" style="font-size:13px">Aynı veri (en sevilen dondurma), üç ayrı grafik:</div>' + S7,
    ornek(1, 'Harçlığının hangi parçasını nereye ayırdığını göstereceksin. Hangi grafik?', ['Bir bütün parçalara ayrılıyor.'], 'Daire grafiği'),
    ornek(2, 'Dondurma verisini bir cümleyle yorumla.', ['Çikolata 6, vanilya 3, limon 3'], 'Yarısı çikolata seçti.'),
    dene('4 kulübün üye sayılarını boylarına bakarak karşılaştırmak için hangi grafik?', 'sütun grafiği')
    + dene('Dondurma verisinin daire grafiğinde vanilya dilimi bütünün ne kadarıdır?', 'çeyreği')
    + dene('Dondurma verisinde sıklık değeri eşit olan iki grup hangisidir?', 'vanilya ve limon')
    + hata_('En çok çikolata seçildi. Ne söyleyebilirsin?', 'Herkes çikolatacı', 'En çok çikolata', '12 kişiden 6’sı başka dondurma seçti.'))


# ================= 8. Yanıltan eksen =================
def grafik(x0, bas, alt_, adim, ust, renk, baslik):
    Y = lambda v: 214 - (v - alt_) * 160 / (ust - alt_)
    g = [dik(x0, 4, 310, 258, '#fff', renk, 2, 12), yazi(x0 + 155, 28, baslik, 15, renk)]
    for v in range(alt_, ust + 1, adim):
        g.append(cz(x0 + 52, Y(v), x0 + 290, Y(v), '#bcdde3', 1) + yazi(x0 + 44, Y(v) + 5, str(v), 13, A if v == alt_ else KOYU, 'end'))
    for i, (ad, n, r) in enumerate((('Ayran', 42, '#cfe9f5'), ('Limonata', 46, SARI))):
        x = x0 + 88 + i * 110
        g.append(dik(x, Y(n), 62, 214 - Y(n), r, KK, 1.5) + yazi(x + 31, 234, ad, 14))
    g.append(cz(x0 + 52, 214, x0 + 292, 214, KOYU, 2) + yazi(x0 + 155, 254, bas, 13, SOLUK))
    return ''.join(g)


S8 = svg(650, 266, grafik(6, 'Limonata 3 kat uzun görünüyor!', 40, 2, 48, '#c0392b', '✗ Eksen 40’tan başlıyor'),
         grafik(334, 'Satışlar birbirine yakın.', 0, 10, 50, '#12894f', '✓ Eksen 0’dan başlıyor'))
assert 46 - 42 == 4 and (46 - 40) == 3 * (42 - 40) and 46 < 3 * 42
B8 = kutu(8, 'Yanıltan Grafik ve Yorumlar',
    'Yorumlamadan önce üç şeye bak: Eksen 0’dan mı başlıyor? Soru tarafsız mı? Kimlere, kaç kişiye sorulmuş?', '<div class="kural" style="font-size:13px">Aynı kantin verisi: satılan bardak sayısı</div>' + S8,
    ornek(1, 'Yalnız basketbol takımına “En güzel spor hangisi?” diye sorulup okul için karar veriliyor. Doğru mu?', ['Takım, basketbolu seven kişilerden oluşur.'], 'Hayır, grup taraflı.'),
    ornek(2, '600 kişilik okulda 2 kişiye sorup “Okul bunu istiyor” denebilir mi?', ['2 kişi çok azdır.'], 'Hayır, grup küçük.'),
    dene('Sağdaki grafikte iki yatay çizgi arası kaç bardaktır?', '10')
    + dene('Soldaki grafikte ayran sütunu kaç bardağı gösteriyor?', '42')
    + dene('5 kişiye soruldu, 3’ü “evet” dedi. “Herkes evet diyor” doğru bir yorum mu?', 'hayır')
    + hata_('Soldaki grafikte limonata sütunu 3 kat uzun.', '3 kat satılmış', '4 bardak fazla', 'Eksen 0’dan başlamayınca boylar yanıltır.'))

yaz(D, PID, 'İstatistiksel Araştırma', 'İstatistiksel Araştırma – Konu Özeti',
    ['Anket', 'Sıklık tablosu', 'Grafikler', 'Yorumlama'],
    '', 'İSTATİSTİKSEL ARAŞTIRMA SÜRECİ', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], ders='5. Sınıf Matematik', tema='lgs')
