"""Oran Orantı – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
.tz .s{font-weight:700}.tz .n{font-size:12px;color:#5a628f}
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
    if u.startswith('<div class="ust-k">') or u.startswith('<div class="ust">'):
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
assert F(6, 8) == F(9, 12) and 4*(3+5+7) == 60 and 4*7 == 28
assert F(12, 16) == F(3, 4) and F(12+6, 16-4) == F(3, 2) and 12+16 == 28
assert F(60, 4)*7 == 105 and F(20, 8)*14 == 35 and F(450, 100)*6*40 == 1080
assert 6*10 == 15*4 and 4*15 == 5*12 and 40*15 - 40*3 == 32*15
assert 200*F(10, 5)*F(6, 4) == 600 and F(12*2, 8)*6/3 == 6 and F(8*6*12*2, 9*8) == 16
assert F(8, 20) == F(2, 5) and 2*8 == 2*4*2 and (8*2+12*2+15*2) == 70 and F(16, 24) == F(2, 3) and F(16, 24) and 15*2 == 30
assert 3*14 == 2*21 and 4*21 == 3*28 and 28-14 == 14
assert F(600, 6)*3 == 300 and [F(130, 13)*p for p in (6, 4, 3)][-1] == 30 and F(900, 9)*4 == 400
assert F(6*50000, 100000) == 3 and F(12*100000, 4) == 300000 and (3*200/100)*(2*200/100) == 24
assert F(300, 10) == 30 and F(200*20 + 100*50, 300) == 30 and F(20*18 + 10*24, 30) == 20
assert 20*15 == 30*10 and F(90*4, 120) == 3 and 48*10 == 16*30 and 10+30 == 40

# 1. Oran: onaylı pilottaki sayfa
pilot = open(os.path.join(D, '..', 'ozet-pilot-oran', 'uret.py'), encoding='utf-8').read()
ns = {'__file__': os.path.join(D, '..', 'ozet-pilot-oran', 'uret.py')}
exec(pilot.split('yaz_ozet(D')[0], ns)

S = [ns['B1'],
 sayfa(1, 'İki tarafı b · d ile çarparsan paydalar gider; geriye a · d = b · c kalır.',
  ((f"{k(6, 'x')} = {k(9, 12)} ise x kaçtır?", '8'),
   (f"{k('a', 3)} = {k('b', 5)} = {k('c', 7)} ve a + b + c = 60 ise c kaçtır?", '28'),
   (f"{k('a', 'b')} = {k(3, 4)} ve {k('a + 6', 'b − 4')} = {k(3, 2)} ise a + b kaçtır?", '28')),
  'm/n = 5/9 yalnız oranı verir; sayıların kendisi 10 ile 18 de olabilir.'),
 sayfa(2, 'Bölüm hep k kalıyorsa y = kx olur. x sıfıra giderken y de sıfıra gider; bu yüzden doğru orijinden çıkar.',
  (('4 kalem 60 TL ise 7 kalem kaç TL’dir?', '105'),
   ('x ile y doğru orantılıdır. x = 8 iken y = 20 ise x = 14 iken y kaçtır?', '35'),
   ('100 km’de 6 L yakan bir araçla 450 km gidiliyor. Yakıtın litresi 40 TL ise yol kaç TL tutar?', '1080')),
  'x = 1 iken y = 4, x = 2 iken y = 5 olur: x iki katına çıktı, y çıkmadı.'),
 sayfa(3, 'Toplam miktar (iş, yol, yem) değişmiyorsa biri büyüdükçe öteki aynı katta küçülmek zorundadır.',
  (('Bir işi 6 işçi 10 günde yapıyorsa 15 özdeş işçi kaç günde yapar?', '4'),
   ('x ile y ters orantılıdır. x = 4 iken y = 15 ise y = 12 iken x kaçtır?', '5'),
   ('40 kişilik kampta 15 günlük yiyecek vardır. 3 gün sonra 8 kişi ayrılırsa kalan yiyecek kaç gün yeter?', '15')),
  'Ters orantıda sabit kalan bölüm değil çarpımdır.'),
 sayfa(4, 'Ötekileri sabit tutup birini artır: sonuç artıyorsa o çokluk doğru, azalıyorsa ters orantılıdır.',
  (('5 işçi 4 günde 200 parça yapıyorsa 10 özdeş işçi 6 günde kaç parça yapar?', '600'),
   ('z, x ile doğru, y ile ters orantılıdır. x = 8, y = 2 iken z = 12 ise x = 6, y = 3 iken z kaçtır?', '6'),
   ('8 işçi günde 6 saat çalışıp bir duvarı 12 günde örüyor. 9 işçi günde 8 saatte bunun 2 katı duvarı kaç günde örer?', '16')),
  'İşçi 2 kat, saat yarım: günlük toplam işçi-saat aynı kalır.'),
 sayfa(5, 'b iki oranda da aynı çokluktur. Onu aynı sayıya getirirsen üçü de aynı k ile ölçülür.',
  (('a : b = 2 : 3 ve b : c = 3 : 5 ise c = 20 iken a kaçtır?', '8'),
   (f"{k('a', 2)} = {k('b', 3)}, {k('b', 4)} = {k('c', 5)} ve a + b + c = 70 ise c kaçtır?", '30'),
   ('3a = 2b, 4b = 3c ve c − a = 14 ise b kaçtır?', '21')),
  '5x = 2y eşitliğinde büyük katsayıyla çarpılan x küçüktür.'),
 sayfa(6, 'Ters paylaşımda büyük sayıya küçük pay düşmelidir; sayıların tersleri (1/a, 1/b) tam bunu yapar.',
  (('600 TL, 1, 2 ve 3 ile doğru orantılı paylaşılırsa en büyük pay kaç TL’dir?', '300'),
   ('130 ceviz 2, 3 ve 4 ile ters orantılı paylaşılırsa en küçük pay kaç cevizdir?', '30'),
   ('900 TL; 6, 8 ve 12 yaşındaki üç kardeşe yaşlarıyla ters orantılı veriliyor. En küçük kardeş kaç TL alır?', '400')),
  'Ters orantıda pay × sayı eşittir: 3 · 4k = 4 · 3k.'),
 sayfa(7, 'Ölçek bir orandır: çizimdeki her 1 cm gerçekte hep aynı uzunluğa karşılık gelir.',
  (('1 : 50 000 ölçekli haritada 6 cm olan yol gerçekte kaç km’dir?', '3'),
   ('12 km’lik yol haritada 4 cm ise ölçek nedir?', '1 : 300 000'),
   ('1 : 200 ölçekli planda 3 cm × 2 cm çizilen odanın gerçek alanı kaç m²’dir?', '24')),
  '1 km = 1000 m ve 1 m = 100 cm; ikisini çarp.'),
 sayfa(8, 'Karıştırınca hiçbir madde kaybolmaz: karışımdaki madde, parçalardaki maddelerin toplamıdır.',
  (('%10’u şeker olan 300 g şekerli suda kaç g şeker vardır?', '30'),
   ('%20’lik 200 g tuzlu su ile %50’lik 100 g tuzlu su karıştırılırsa tuz oranı yüzde kaç olur?', '30'),
   ('18 ayar 20 g altına kaç g 24 ayar altın eklenirse karışım 20 ayar olur?', '10')),
  '%20 tuzlu 100 g suda 20 g tuz, 80 g su vardır.'),
 sayfa(9, 'Dişler birbirine geçtiği için temas noktasından iki çarkta da aynı sayıda diş geçer.',
  (('20 dişli çark 15 tur attığında onu döndüren 30 dişli çark kaç tur atar?', '10'),
   ('90 km/sa hızla 4 saat süren yol, 120 km/sa hızla kaç saat sürer?', '3'),
   ('48 dişli A ile 16 dişli B birbirini döndürüyor. İkisinin tur sayıları toplamı 40 ise A kaç tur atmıştır?', '10')),
  'Aynı mildeki çarklar birlikte döner; diş sayısı farklı olsa da turları eşittir.'),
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


def cubuk(n, dolu=0, ad='', alt='', w=150, x0=0):
    b = w / n
    g = [f'<rect x="{2+i*b:.1f}" y="14" width="{b:.1f}" height="14" fill="{"#b7c4ff" if x0 <= i < x0+dolu else Z}" stroke="{C}"/>' for i in range(n)]
    return sv(w + 4, 42, *g, t(2 + w / 2, 10, ad), t(2 + w / 2, 39, alt))


def satirlar(*s):
    """(ad, [parça yazıları]) satırları: çubuk modeli."""
    g = []
    for j, (ad, par) in enumerate(s):
        y = 2 + j * 20
        g.append(t(46, y + 12, ad, A_, 'end'))
        x = 52
        for p in par:
            g.append(kt(x, y, 30, 16, p))
            x += 30
    return sv(56 + 30 * max(len(p) for _, p in s), 20 * len(s) + 2, *g)


def zincir(kutular, oklar):
    g, x = [], 2
    for i, m in enumerate(kutular):
        w = 9 * max(len(m), 2) + 8
        g.append(kt(x, 14, w, 22, m))
        x += w
        if i < len(oklar):
            g += [ok(x + 3, 25, x + 41, 25), t(x + 22, 12, oklar[i])]
            x += 44
    return sv(x + 2, 40, *g)


def tab(*satir):
    r = ''.join('<tr>' + ''.join(f'<td style="border:1px solid #b7c4ff;padding:0 9px;text-align:center">{v}</td>' for v in s) + '</tr>' for s in satir)
    return f'<table style="border-collapse:collapse;font-size:10.5px;line-height:14px;background:#fff">{r}</table>'


def yol(sol, sag, ust, yon2=-1, x2=206):
    return sv(220, 50, ln(8, 34, 212, 34), dr(14, 34), dr(x2, 34), ok(14, 24, 48, 24), ok(x2, 24, x2 + 34 * yon2, 24),
              t(31, 16, sol), t(x2 + 17 * yon2, 16, sag), t(110, 47, ust))


def cizgi(uclar, araliklar=()):
    """Zaman çizgisi: (x, alt yazı) noktaları, (x1, x2, üst yazı) okları."""
    g = [ln(8, 24, 212, 24)]
    for x, m in uclar:
        g += [dr(x, 24), t(x, 41, m)]
    for a, b, m in araliklar:
        g += [ok(a + 5, 14, b - 5, 14), t((a + b) / 2, 10, m)]
    return sv(220, 44, *g)


def depo(*d):
    g = []
    for i, (oran, ad, alt) in enumerate(d):
        x = 8 + i * 66
        h = 34 * oran
        g += [f'<rect x="{x}" y="{4+34-h:.1f}" width="42" height="{h:.1f}" fill="#b7c4ff"/>', f'<path d="M{x} 4v34h42V4" fill="none" stroke="{A_}" stroke-width="1.6"/>',
              t(x + 21, 17, ad), t(x + 21, 50, alt)]
    return sv(66 * len(d) + 4, 54, *g)


def cark(a, b, ra, rb):
    def bir(x, r, m):
        return (f'<circle cx="{x}" cy="32" r="{r}" fill="{Z}" stroke="{C}" stroke-width="5" stroke-dasharray="3 3"/>'
                f'<circle cx="{x}" cy="32" r="{r-3}" fill="{Z}" stroke="{C}"/>' + t(x, 36, m))
    return sv(16 + 2 * (ra + rb), 64, bir(6 + ra, ra, a), bir(10 + 2 * ra + rb, rb, b))

S[5] = sekilli(S[5], {0: satirlar(('a : b', ['2', '3']), ('b : c', ['3', '5']))})
S[6] = sekilli(S[6], {0: satirlar(('1. pay', ['k']), ('2. pay', ['k', 'k']), ('3. pay', ['k', 'k', 'k']))})
S[7] = sekilli(S[7], {0: sv(170, 40, ln(20, 22, 150, 22), dr(20, 22), dr(150, 22), t(85, 16, 'haritada 6 cm'), t(85, 37, '1 : 50 000')),
                      2: sv(150, 56, kt(30, 4, 66, 36), t(63, 52, '3 cm'), t(112, 26, '2 cm'))})
S[8] = sekilli(S[8], {1: depo((.6, '200 g', '%20 tuz'), (.35, '100 g', '%50 tuz'), (.9, '?', 'karışım')),
                      2: depo((.6, '20 g', '18 ayar'), (.35, '? g', '24 ayar'), (.9, '', '20 ayar'))})
S[9] = sekilli(S[9], {0: cark('30', '20', 28, 20), 2: cark('48', '16', 29, 14)})

bitir('tyt-oran-oranti-konu-ozeti', 'Oran Orantı',
      ['Oran', 'Orantı', 'Doğru ve ters orantı', 'Bileşik orantı', 'Üç çokluğun oranı', 'Paylaştırma', 'Ölçek', 'Karışım ve ayar', 'Dişli ve hız'], S)
