"""Hız ve Hareket Problemleri – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
import os, sys, json, re
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ozet_yeni import *
k = kesir
ESKI = json.load(open(os.path.join(D, 'eski.json'), encoding='utf-8'))
EK = '''<style>
.kural{font-size:14.5px;line-height:21px;align-self:stretch}
.tb th{color:var(--lacivert)}
.tb td,.tb th{height:auto;padding:2px 13px}.tb td{height:25px}
.tb.sol td:first-child{font-weight:400;text-align:left}.tb.sol td:last-child{font-weight:700;color:var(--lacivert)}
.tb.yatay td:first-child,.tb td:first-child b{color:var(--lacivert)}
.tb .frac{font-size:.8em}
.cev{border-collapse:collapse;font-size:13.5px}
.cev td{padding:0 10px;height:22px;border-bottom:1px solid var(--kenar)}.cev tr:last-child td{border-bottom:0}
.cev .ok{color:var(--mavi);font-weight:700}.cev .m{font-weight:700;color:var(--lacivert);min-width:110px}
.alt-not{text-align:center;font-size:13px;color:#5a628f}
.ust-k .yan:has(table){display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}.ust-k .yan .tb td,.ust-k .yan .tb th{padding:2px 9px}
.soz{text-align:center;font-size:13px;line-height:18px;margin:2px 0 6px;min-height:36px;font-weight:400}
.fark{text-align:center;font-weight:700;font-size:14.5px;margin-top:5px}
.akis{display:flex;align-items:center;justify-content:center;gap:10px}
.dg{border:1.5px solid var(--mavi);background:var(--mz1);border-radius:8px;padding:3px 14px;text-align:center;font-size:12px;min-width:78px}
.dg b{display:block;font-size:16px;color:var(--lacivert)}
.ok_{display:flex;flex-direction:column;align-items:center;font-size:11.5px;line-height:14px;color:#5a628f}
.ok_ i{font-style:normal;font-size:18px;color:var(--mavi);line-height:18px}
.akis-not{text-align:center;font-size:14px}
.dort{display:grid;grid-template-columns:1fr 1fr;align-self:stretch}
.tz{padding:4px 10px;text-align:center;font-size:13px;line-height:19px}
.tz:nth-child(even){border-left:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}
.tz .et{display:block;text-align:left;font-size:12.5px}.tz p{margin:2px 0 4px;text-align:left}
.tz .s{font-weight:700}.tz .yanlis{background:#fff5f5;border-radius:6px}.tz .dogru{background:var(--mz1);border-radius:6px}
.fml{display:flex;justify-content:center;gap:16px}.fml>span{border:1.5px solid var(--kenar);background:var(--mz1);border-radius:8px;padding:3px 16px;font-weight:700;font-size:16px;color:var(--lacivert);display:flex;align-items:center;gap:5px}
.pist{display:flex;justify-content:center;gap:90px}.tz .n{font-size:12px;color:#5a628f}
.tz svg{display:block;margin:0 auto}.tz .sc{display:flex;gap:18px;justify-content:center;font-weight:700;background:#fff5f5;border-radius:6px;padding:2px}
</style>'''


def blok(s, i):
    d = 0
    for m in re.finditer(r'<div\b|</div>', s[i:]):
        d += 1 if m.group() != '</div>' else -1
        if d == 0:
            return s[i:i + m.end()]
    raise ValueError


def ust_parca(i):
    u = ESKI[i]['ust']
    if '<div class="tz">' in u:
        return '<div class="dort">' + ''.join(blok(u, m.start()) for m in re.finditer(r'<div class="tz">', u)) + '</div>'
    if u.startswith(('<div class="ust-k">', '<div class="ust">', '<div class="govde">')):
        u = u[u.index('>') + 1:-6]
    return u


def sayfa(i, nd, dene, hn, hata_=None, on='', ust=None, ornekler=None):
    o = ESKI[i]
    h = hata_ or o['hata']
    orn = ornekler or o['ornek']
    iki = f'<div class="iki">{"".join(orn)}</div>' if orn else ''
    return (f'<div class="kutu"><div class="bas">{i + 1}. {o["ad"]}</div><div class="ic"><div class="ust-k">{on}{ust or ust_parca(i)}{neden(nd)}</div>'
            f'{iki}{denemeler(*dene)}{sik_hata(h[0], hn, h[1], h[2])}</div></div>')


def bitir(pid, konu, altlar, sayfalar):
    assert len(sayfalar) == len(ESKI), 'konu düştü'
    yaz_ozet(D, pid, konu, altlar, sayfalar)
    y = os.path.join(D, 'konu-ozeti.html')
    h = open(y, encoding='utf-8').read().replace('</head>', EK + '</head>', 1)
    open(y, 'w', encoding='utf-8').write(h)


# ---- cevap denetimi ----
assert F(90)/F(18, 5) == 25 and 60*F(150, 60) == 150 and F(300)/(F(54)/F(18, 5)) == 20
assert F(300, 70+80) == 2 and (4+6)*3 == 30 and (50+75)*4 == 500 and 75-50 == 25
assert F(60, 80-60) == 3 and (90-75)*4 == 60 and F(6*2, 18-6) == 1
assert F(90*2, 60) == 3 and F(50*6, 75) == 4 and F(60, 60)-F(60, 90) == F(1, 3)
assert F(400, 5) == 80 and F(50+3*90, 4) == 80 and F(2)/(F(1, 30)+F(1, 70)) == 42
assert F(900, 9) == 100 and F(900, 3) == 300 and F(400, 6-4)*6/400 == 3
assert F(200, 20) == 10 and F(120+480, 30) == 20 and F(F(60, 3)-F(60, 5), 2) == 4
assert 72/F(18, 5)*30 == 600 and F(150)/F(5, 2) == 60 and F(200-40*2, 100) == F(6, 5) and F(2)/(F(1, 60)+F(1, 30)) == 40

ipucu = '<div class="kural" style="font-size:13px;font-weight:400">Önce birimleri eşitle, sonra yolu çiz. Kim ne zaman, hangi yöne çıkıyor?</div>'
S = [
 sayfa(0, 'Hız, bir birim zamanda alınan yoldur; süreyle çarpınca toplam yol çıkar.',
  (('90 km/sa hız kaç m/sn’dir?', '25'), ('60 km/sa hızla giden araç 150 dakikada kaç km yol alır?', '150'),
   ('54 km/sa hızla giden araç 300 m’yi kaç saniyede alır?', '20')),
  '30 dakika yarım saattir; saat ondalığı 100’e değil 60’a göredir.', on=ipucu),
 sayfa(1, 'İki araç da her saat aradaki mesafeyi kendi hızı kadar değiştirir; bu yüzden hızlar toplanır.',
  (('Aralarında 300 km olan iki araç 70 ve 80 km/sa hızla birbirine doğru çıkıyor. Kaç saatte karşılaşırlar?', '2'),
   ('Aynı noktadan zıt yönlere 4 ve 6 km/sa hızla yürüyen iki kişinin arası 3 saatte kaç km olur?', '30'),
   ('500 km arayla karşılıklı çıkan iki araç 4 saatte karşılaşıyor. Biri ötekinden 25 km/sa hızlıysa hızlı olanın hızı kaç km/sa’tir?', '75')),
  'Yaklaşırken iki araç da yol kapatır; hızlar toplanır.'),
 sayfa(2, 'Öndeki de ilerlediği için arkadaki her saat yalnız hız farkı kadar yaklaşır.',
  (('Aralarında 60 km olan, aynı yöne giden iki araçtan arkadaki 80, öndeki 60 km/sa hızlıdır. Kaç saatte yetişir?', '3'),
   ('Aynı yerden aynı anda aynı yöne 90 ve 75 km/sa hızla çıkan iki aracın arası 4 saatte kaç km olur?', '60'),
   ('Saatte 6 km yürüyen Ali yola çıktıktan 2 saat sonra Veli bisikletle 18 km/sa hızla peşinden çıkıyor. Kaç saatte yetişir?', '1')),
  'Önce çıkanın 2 saatte aldığı yol aradaki farktır.'),
 sayfa(3, 'Yol değişmiyorsa v · t sabittir: hız kaç katına çıkarsa süre o kata bölünür.',
  (('90 km/sa hızla 2 saatte alınan yol 60 km/sa hızla kaç saatte alınır?', '3'),
   ('50 km/sa hızla 6 saat süren yol 75 km/sa hızla kaç saat sürer?', '4'),
   ('Bir araç 60 km/sa hızla giderse 10 dk geç, 90 km/sa hızla giderse 10 dk erken varıyor. Yol kaç km’dir?', '60')),
  'Biri tam vaktin 5 dk önünde, öteki 5 dk gerisindedir.'),
 sayfa(4, 'Ortalama hız hızların ortalaması değildir: yavaş gittiğin bölümde daha çok zaman geçirirsin.',
  (('400 km’lik yolu 5 saatte alan aracın ortalama hızı kaç km/sa’tir?', '80'),
   ('1 saat 50 km/sa, sonra 3 saat 90 km/sa giden aracın ortalama hızı kaç km/sa’tir?', '80'),
   ('Yolun yarısını 30, öteki yarısını 70 km/sa hızla giden aracın ortalama hızı kaç km/sa’tir?', '42')),
  'Yollar eşitse yavaş bölüm daha uzun sürer.'),
 sayfa(5, 'Zıt yönde ikisi birlikte bir turu tamamlar; aynı yönde hızlı olanın bir tur fark atması gerekir.',
  (('900 m’lik pistte zıt yönlere 4 ve 5 m/sn hızla koşanlar kaç saniyede karşılaşır?', '100'),
   ('900 m’lik pistte aynı yöne 8 ve 5 m/sn hızla koşanlardan hızlı olan kaç saniyede yetişir?', '300'),
   ('400 m’lik pistte aynı noktadan aynı yöne 6 ve 4 m/sn hızla çıkılıyor. İlk yetişme anında hızlı koşan kaç tur atmıştır?', '3')),
  'Yetişmek için hızlı olan yavaştan tam bir tur fazla koşmalıdır.'),
 sayfa(6, 'Geçiş, trenin son vagonu da çıkınca biter.',
  (('200 m’lik tren 20 m/sn hızla bir direği kaç saniyede geçer?', '10'),
   ('120 m’lik tren 480 m’lik tüneli 30 m/sn hızla kaç saniyede tamamen geçer?', '20'),
   ('Bir tekne 60 km’yi akıntıyla 3 saatte, akıntıya karşı 5 saatte alıyor. Akıntı hızı kaç km/sa’tir?', '4')),
  'Trenin arkası köprüden çıkana kadar geçiş sürer.'),
 sayfa(7, 'Tuzakların çoğu birimi, bekleme süresini ya da çıkış anını atlamaktan doğar.',
  (('72 km/sa hızla 30 saniyede kaç metre gidilir?', '600'),
   ('150 km’lik yol 2 saat sürüş ve 30 dakika molayla bitiyor. Ortalama hız kaç km/sa’tir?', '60'),
   ('Ara 200 km. A 40 km/sa hızla çıktıktan 2 saat sonra B karşıdan 60 km/sa hızla çıkıyor. B çıktıktan kaç saat sonra karşılaşırlar?', '1,2')),
  '30 km/sa ile gidilen dönüş iki kat uzun sürer.', hata_=['Gidiş 60, dönüş 30 km/sa ise ortalama hız', '45', '40']),
]
# ---- "Sen dene" şekilleri (işlem alanının sağında) ----
def sekilli(s, sekiller):
    par = s.split('İşlem alanın</span>')
    assert len(par) == 4
    for i, g in sekiller.items():
        par[i + 1] = f'<div style="align-self:flex-end;margin:-18px 8px 2px 0;line-height:0">{g}</div>' + par[i + 1]
    return 'İşlem alanın</span>'.join(par)


C, A_, Z = '#1e3fd8', '#0b1a7a', '#f3f5ff'


def sv(w, h, *g):
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="DejaVu Sans" font-size="11">{"".join(g)}</svg>'


def t(x, y, m, r=A_, a='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{r}" font-weight="700">{m}</text>'


def ln(a, b, c, d, r=A_, k=1.6):
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{r}" stroke-width="{k}"/>'


def ok(a, b, c, d, r=C):
    import math
    u = math.atan2(d - b, c - a)
    uc = ' '.join(f'{c - 7 * math.cos(u + s):.1f},{d - 7 * math.sin(u + s):.1f}' for s in (.45, -.45))
    return ln(a, b, c, d, r) + f'<polygon points="{c},{d} {uc}" fill="{r}"/>'


def dr(x, y, rr=4, dolu=C):
    return f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{dolu}" stroke="{C}" stroke-width="1.5"/>'


def kt(x, y, w, h, m=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{Z}" stroke="{C}" stroke-width="1.4"/>' + (t(x + w / 2, y + h / 2 + 4, m) if m else '')


def sema(sol, sag, oklar, W=150):
    """Ok şeması: sol ve sağ elemanlar, oklar (i, j)."""
    n = max(len(sol), len(sag))
    H = 16 * n + 14
    g = [f'<ellipse cx="{x}" cy="{H/2}" rx="20" ry="{H/2-1}" fill="{Z}" stroke="{C}"/>' for x in (24, W - 24)]
    yy = lambda L, i: H / 2 + (i - (len(L) - 1) / 2) * 16
    g += [t(24, yy(sol, i) + 4, v) for i, v in enumerate(sol)] + [t(W - 24, yy(sag, i) + 4, v) for i, v in enumerate(sag)]
    g += [ok(34, yy(sol, i), W - 34, yy(sag, j)) for i, j in oklar]
    return sv(W, H, *g)

def yol(sol, sag, ust, yon1=1, yon2=-1, x1=14, x2=206):
    return sv(220, 50, ln(8, 34, 212, 34), dr(x1, 34), dr(x2, 34), ok(x1, 24, x1 + 34 * yon1, 24), ok(x2, 24, x2 + 34 * yon2, 24),
              t(x1 + 17 * yon1, 16, sol), t(x2 + 17 * yon2, 16, sag), t(110, 47, ust))


def pist(a, b, zit, uz):
    return sv(150, 64, f'<ellipse cx="75" cy="32" rx="44" ry="24" fill="none" stroke="{A_}" stroke-width="5" opacity=".25"/>',
              dr(75, 56), ok(75, 56, 108, 50), ok(75, 56, 42 if zit else 100, 50 if zit else 40), t(128, 58, a), t(18 if zit else 130, 58 if zit else 24, b), t(75, 36, uz))


def tren(uz, engel, engel_uz=''):
    g = [ln(4, 40, 216, 40), kt(10, 22, 62, 16, uz), ok(76, 30, 108, 30)]
    if engel == 'direk':
        g += [ln(170, 40, 170, 8, A_, 3), t(170, 51, 'direk')]
    else:
        g += [f'<path d="M122 40V14h88v26" fill="none" stroke="{A_}" stroke-width="3"/>', t(166, 30, 'tünel'), t(166, 52, engel_uz)]
    return sv(220, 54, *g)


S[0] = sekilli(S[0], {2: sv(200, 36, ln(8, 24, 192, 24), dr(14, 24), dr(186, 24), ok(14, 14, 52, 14), t(96, 12, '54 km/sa'), t(100, 35, '300 m'))})
S[1] = sekilli(S[1], {0: yol('70', '80', '300 km'), 1: sv(220, 40, ln(8, 24, 212, 24), dr(110, 24), ok(106, 14, 62, 14), ok(114, 14, 158, 14), t(32, 17, '4 km/sa'), t(190, 17, '6 km/sa'), t(110, 37, '3 saat sonra ara = ?'))})
S[2] = sekilli(S[2], {0: yol('80', '60', '60 km', 1, 1, 14, 160), 2: sv(220, 42, ln(8, 26, 212, 26), dr(14, 26), dr(110, 26), ok(14, 16, 48, 16), ok(110, 16, 144, 16), t(34, 10, 'Veli 18'), t(130, 10, 'Ali 6'), t(62, 39, 'Ali’nin 2 saatlik yolu'))})
S[4] = sekilli(S[4], {2: sv(220, 40, ln(8, 24, 212, 24), ln(8, 18, 8, 30), ln(110, 18, 110, 30), ln(212, 18, 212, 30), t(59, 15, '30 km/sa'), t(161, 15, '70 km/sa'), t(59, 37, 'yarı yol'), t(161, 37, 'yarı yol'))})
S[5] = sekilli(S[5], {0: pist('4', '5', True, '900 m'), 1: pist('8', '5', False, '900 m')})
S[6] = sekilli(S[6], {0: tren('200 m', 'direk'), 1: tren('120 m', 'tunel', '480 m')})
S[7] = sekilli(S[7], {2: yol('A: 40', 'B: 60', '200 km')})

bitir('tyt-hiz-ve-hareket-problemleri-konu-ozeti', 'Hız ve Hareket Problemleri',
      ['Karşılaşma', 'Yetişme', 'Ortalama hız', 'Pist', 'Tren'], S)

# Problem konuları yeşil temadır (ortak dosyalara dokunmadan, yalnız bu klasörde)
YESIL_TEMA = {'#1e3fd8': '#1b8a5a', '#0b1a7a': '#0f5c3a', '#f3f5ff': '#edf8f2', '#b7c4ff': '#8fd0ae', '#b9c4f2': '#9fd4ba', '#5a628f': '#2f6b4f'}
y = os.path.join(D, 'konu-ozeti.html')
h = open(y, encoding='utf-8').read()
for eski, yeni in YESIL_TEMA.items():
    h = h.replace(eski, yeni)
h = re.sub(r'<meta name="ust-yazi" content="([^"]*)">', r'''<meta name="ust-yazi" content="<span style='color:#0f5c3a'>\1</span>">''', h, count=1)
h = h.replace('</head>', """<style>
:root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--mavi-a:#1fa463;--turuncu:#1fa463;--turuncu-y:#12704a;--turuncu-z:#edf8f2;
--zemin:#fff;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}
.formul{border-color:#c3e4d3}
</style></head>""", 1)
open(y, 'w', encoding='utf-8').write(h)
