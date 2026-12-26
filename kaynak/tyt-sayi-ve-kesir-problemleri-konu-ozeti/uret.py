"""Sayı ve Kesir Problemleri – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
def coz(f, ara=range(0, 1001)):
    s = [x for x in ara if f(F(x))]
    assert len(s) == 1, s
    return s[0]
assert coz(lambda x: 2*x+9 == 31) == 11 and coz(lambda x: x/2+6 == x-4) == 20 and coz(lambda b: b/2 == (60-b)+6) == 44
assert 120-120*F(3, 4) == 30 and 120*F(2, 3)*F(1, 2) == 40 and 200*F(3, 4)*F(3, 5) == 90
assert coz(lambda x: x+x+1 == 41) == 20 and coz(lambda x: 3*x == 78)+2 == 28 and coz(lambda x: 4*x+30 == 150)+15 == 45
assert 3*8+5 == 29 and 5*coz(lambda x: 5*x+4 == 7*x-10)+4 == 39 and 2*coz(lambda x: 2*x+8 == 3*(x-5))+8 == 54
assert coz(lambda x: 5*x+(10-x) == 26) == 4 and coz(lambda x: 3*x+2*(15-x) == 37) == 7 and coz(lambda d: 4*d-(25-d) == 70) == 19
assert coz(lambda x: 30-x == 18+x) == 6 and coz(lambda t: 50+20*t == 130+10*t) == 8 and coz(lambda v: 3*v-40 == v+40)*3 == 120
assert 60-F(60, 5) == 48 and 80*F(1, 4)+30 == 80*F(5, 8)
bos, su = 5, 12
assert bos+su*F(1, 2) == 11 and bos+su*F(5, 6) == 15
assert 42-12 == 30 and 36*F(3, 4) == 27 and coz(lambda a: a+(a+8) == 40) == 16

ipucu = '<div class="kural" style="font-size:13px;font-weight:400">Önce neyin sorulduğunu bul, ona göre x seç. Bulduğun sonucu soru cümlesinde dene.</div>'
S = [
 sayfa(0, 'Türkçede önce söylenen işlem önce yapılır: “5 fazlasının 3 katı” derken önce eklersin, sonra 3 ile çarparsın.',
  (('Bir sayının 2 katının 9 fazlası 31 ise sayı kaçtır?', '11'), ('Bir sayının yarısının 6 fazlası, sayının 4 eksiğine eşittir. Sayı kaçtır?', '20'),
   ('Toplamları 60 olan iki sayıdan büyüğünün yarısı küçüğünden 6 fazladır. Büyük sayı kaçtır?', '44')),
  'Önce 4 eklenir, sonra toplamın tamamı 2 ile çarpılır.', on=ipucu),
 sayfa(1, '“Kalanın” dendiğinde bütün artık elde kalan parçadır; kesir onun üzerinden alınır.',
  ((f"Parasının {k(3, 4)}’ünü harcayan Ali’nin 30 TL’si kalıyor. Başta kaç TL’si vardı?", '120'),
   (f"Bir depodaki suyun önce {k(1, 3)}’ü, sonra kalanın yarısı kullanılınca 40 L kalıyor. Başta kaç L su vardı?", '120'),
   (f"Bir yolun önce {k(1, 4)}’ü, sonra kalanın {k(2, 5)}’i gidilince 90 km kalıyor. Yol kaç km’dir?", '200')),
  'İkinci yarı, bütünün değil kalan 2/3’ün yarısıdır.'),
 sayfa(2, 'Sayılar eşit aralıklıdır; ortadakini seçersen eksiler ve artılar birbirini götürür.',
  (('Ardışık iki tam sayının toplamı 41 ise küçük olan kaçtır?', '20'), ('Ardışık üç çift sayının toplamı 78 ise en büyüğü kaçtır?', '28'),
   ('5’in katı olan ardışık dört sayının toplamı 150 ise en büyüğü kaçtır?', '45')),
  'Tek sayılar 2’şer artar.'),
 sayfa(3, 'Dağıtma biçimi değişse de eldeki kalem (ya da kişi) sayısı değişmez.',
  (('8 öğrenciye 3’er kalem verilince 5 kalem artıyor. Kaç kalem vardır?', '29'),
   ('Cevizler çocuklara 5’er dağıtılırsa 4 ceviz artıyor, 7’şer dağıtmak için 10 ceviz eksik kalıyor. Kaç ceviz vardır?', '39'),
   ('Bir otelde odalara 2’şer kişi yerleşince 8 kişi açıkta kalıyor, 3’er kişi yerleşince 5 oda boş kalıyor. Kaç kişi vardır?', '54')),
  'Boş sıra önce sıra sayısından düşülür, sonra 3 ile çarpılır.'),
 sayfa(4, 'Toplam adet iki türe bölünür: birine x dersen öteki kendiliğinden kalandır.',
  (('1 TL ve 5 TL’lik 10 para toplam 26 TL’dir. Kaç tane 5 TL’lik vardır?', '4'),
   ('2 ve 3 tekerlekli 15 aracın toplam 37 tekerleği vardır. 3 tekerlekli kaç araç vardır?', '7'),
   ('25 soruluk sınavda doğruya 4 puan veriliyor, yanlıştan 1 puan siliniyor. Hepsini cevaplayıp 70 puan alanın kaç doğrusu vardır?', '19')),
  'Toplamdan x çıkarılır; x − 30 eksi bir sayı olurdu.'),
 sayfa(5, 'Aktarılan miktar birinden eksilip ötekine eklenir; bu yüzden aradaki fark iki katı hızla kapanır.',
  (('Ece’nin 30, Can’ın 18 bilyesi var. Ece Can’a kaç bilye verirse eşit olur?', '6'),
   ('50 TL’si olan Ayşe haftada 20 TL, 130 TL’si olan Bora haftada 10 TL biriktiriyor. Kaç hafta sonra paraları eşit olur?', '8'),
   ('Ali’nin parası Veli’ninkinin 3 katıdır. Ali Veli’ye 40 TL verince paraları eşitleniyor. Ali’nin başta kaç TL’si vardı?', '120')),
  '24 verilirse fark kapanmaz, bu kez öteki 24 fazla olur.'),
 sayfa(6, 'Her parçayı aynı bütünün kesri olarak yazarsan parçaları doğrudan toplayıp çıkarabilirsin.',
  ((f"60 cm’lik ipin {k(1, 5)}’i kesilince kaç cm ip kalır?", '48'),
   (f"{k(1, 4)}’ü dolu depoya 30 L su eklenince deponun {k(5, 8)}’i doluyor. Depo kaç L su alır?", '80'),
   (f"Bir kap yarısına kadar su doluyken 11 kg, {k(5, 6)}’sı doluyken 15 kg geliyor. Boş kap kaç kg’dır?", '5')),
  'Boş kabın 2 kg’ı bir kez sayılır; yalnız su iki katına çıkar.'),
 sayfa(7, 'Tuzakların çoğu cümleyi yanlış sırayla çevirmekten doğar; sonucu cümlede deneyince hata ortaya çıkar.',
  (('Bir sayının 12 eksiği 30 ise sayı kaçtır?', '42'), (f"Bir sayının {k(3, 4)}’ü 27 ise sayı kaçtır?", '36'),
   ('a sayısı b’den 8 azdır ve a + b = 40’tır. a kaçtır?', '16')),
  'Küçük olan a’dır; eşitlemek için 8, a’ya eklenir.', hata_=['a sayısı b’den 8 azdır.', 'a − 8 = b', 'a + 8 = b']),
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

S[0] = sekilli(S[0], {2: satirlar(('küçük', ['?']), ('büyük', ['?', '?']))})
S[1] = sekilli(S[1], {0: cubuk(4, 3, 'harcanan', 'kalan 30 TL'), 1: cubuk(3, 1, 'önce 1/3’ü', 'sonra kalanın yarısı'), 2: cubuk(4, 1, 'önce 1/4’ü', 'kalanın 2/5’i gidilecek')})
S[2] = sekilli(S[2], {0: zincir(['x', '?'], ['+1']), 1: zincir(['x', '?', '?'], ['+2', '+2'])})
S[5] = sekilli(S[5], {0: zincir(['Ece 30', 'Can 18'], ['?'])})
S[6] = sekilli(S[6], {0: cubuk(5, 1, '60 cm', 'kesilen 1/5'), 1: depo((.25, '1/4', 'önce'), (.625, '5/8', '+30 L sonra')), 2: depo((.5, '11 kg', 'yarı dolu'), (.83, '15 kg', '5/6 dolu'))})

bitir('tyt-sayi-ve-kesir-problemleri-konu-ozeti', 'Sayı ve Kesir Problemleri',
      ['Denklem kurma', 'Kesir problemleri', 'Ardışık sayılar', 'Paylaştırma', 'Adet ve değer', 'Alıp verme', 'Sık tuzaklar'], S)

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
