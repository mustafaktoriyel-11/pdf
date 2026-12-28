"""AYT ve TYT konu özeti ortak kısmı (mavi tema; TYT için yaz(..., sinav='TYT')): sayfa iskeleti, kutu, örnek, sık hata, grafik çizici.

Konu uret.py'si: kutu(no, ad, kural, ust, ornek(..), ornek(..), hata(..)) ile kutuları kurar,
yaz(klasor, ...) ile konu-ozeti.html'i üretir. Sayfalar verilen kutu gruplarıdır."""
from sinir import ust_alt, metin as sinir_metin
import os

MAVI, LACIVERT, TURUNCU, KIRMIZI, YESIL, GRI = '#1e3fd8', '#0b1a7a', '#d96a05', '#d02a2a', '#12894f', '#7a81a8'
YOK = f'<b style="color:{KIRMIZI}">✗</b>'
VAR = f'<b style="color:{YESIL}">✓</b>'


# ---------- matematik yazımı ----------
def kesir(a, b):
    return f'<span class="frac"><span>{a}</span><span>{b}</span></span>'


def kok(a, derece=''):
    d = f'<sup class="der">{derece}</sup>' if derece else ''
    return f'{d}<span class="rad"><span>{a}</span></span>'


def lim(alt):
    return f'<span class="lim"><span>lim</span><span>{alt}</span></span>'


def parcali(*satir):
    """parcali(('x²', 'x ≤ 1'), ('2x', 'x > 1'))"""
    return ('<span class="parca"><span class="ac">{</span><span class="ps">'
            + ''.join(f'<span><span>{f}</span><span>{k}</span></span>' for f, k in satir) + '</span></span>')


def turev(f, x, h=1e-6):
    """assert denetimleri için sayısal (merkezî) türev."""
    return (f(x + h) - f(x - h)) / (2 * h)


def yakin(a, b, tol=1e-4):
    return abs(a - b) < tol


# ---------- kutu parçaları ----------
def formul(*f):
    return '<div class="fs">' + ''.join(f'<div class="formul">{x}</div>' for x in f) + '</div>'


def ornek(no, soru, cozum, cevap):
    assert 1 <= len(cozum) + 1 <= 3, 'çözüm 1–3 satır'
    satir = ''.join(f'<div>{c}</div>' for c in cozum)
    return (f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p>'
            f'<div class="y">{satir}<div class="cv">{cevap}</div></div></div>')


def hata(durum, yanlis, dogru):
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}</div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


def kutu(no, ad, kural, ust, o1, o2, h):
    return (f'<div class="kutu"><div class="bas">{no}. {ad}</div><div class="ic">'
            f'<div class="ust-k"><div class="kural">{kural}</div>{ust}</div>'
            f'<div class="iki">{o1}{o2}</div>{h}</div></div>')


def yandan(formuller, svg):
    """Solda alt alta formüller, sağda grafik (yer dar olduğunda)."""
    return f'<div class="yandan">{formul(*formuller)}{svg}</div>'


# ---------- grafik çizici ----------
class Graf:
    """Ölçekli koordinat sistemi: x, y aralığı ve birim başına piksel (bx, by)."""

    def __init__(self, x0, x1, y0, y1, bx, by=None, pay=16):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.bx, self.by, self.pay = bx, by or bx, pay
        self.w = (x1 - x0) * self.bx + 2 * pay
        self.h = (y1 - y0) * self.by + 2 * pay
        self.g = []
        ox, oy = self.X(0), self.Y(0)
        sol, sag, ust, alt = self.X(x0), self.X(x1) + 8, self.Y(y1) - 8, self.Y(y0)
        self.cizgi_px(sol, oy, sag, oy, '#222', 1.2)
        self.cizgi_px(ox, alt, ox, ust, '#222', 1.2)
        self.g.append(f'<path d="M{sag+5} {oy}l-8-3.6v7.2zM{ox} {ust-5}l-3.6 8h7.2z" fill="#222"/>')
        self.yazi_px(sag + 2, oy + 15, 'x', '#222', 13, egik=True)
        self.yazi_px(ox + 11, ust + 3, 'y', '#222', 13, egik=True)

    def X(self, x):
        return round(self.pay + (x - self.x0) * self.bx, 2)

    def Y(self, y):
        return round(self.pay + (self.y1 - y) * self.by, 2)

    def cizgi_px(self, a, b, c, d, renk, k, kesik=False):
        ek = ' stroke-dasharray="4 3"' if kesik else ''
        self.g.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"{ek}/>')

    def yazi_px(self, x, y, m, renk=LACIVERT, boy=13, hiza='middle', egik=False):
        aile = 'DejaVu Serif' if egik else 'DejaVu Sans'
        ek = ' font-style="italic"' if egik else ''
        self.g.append(f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="{aile}" font-size="{boy}" '
                      f'font-weight="700" fill="{renk}"{ek}>{m}</text>')

    def yazi(self, x, y, m, renk=LACIVERT, boy=13, hiza='middle', dx=0, dy=0, egik=False):
        self.yazi_px(self.X(x) + dx, self.Y(y) + dy, m, renk, boy, hiza, egik)

    def parca(self, p, q, renk=MAVI, k=2.4, kesik=False):
        self.cizgi_px(self.X(p[0]), self.Y(p[1]), self.X(q[0]), self.Y(q[1]), renk, k, kesik)

    def egri(self, f, a, b, renk=MAVI, k=2.4, n=120):
        noktalar = [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
        assert all(self.y0 - .01 <= y <= self.y1 + .01 for _, y in noktalar), 'eğri çerçeveden taşıyor'
        d = 'L'.join(f'{self.X(x)} {self.Y(y)}' for x, y in noktalar)
        self.g.append(f'<path d="M{d}" fill="none" stroke="{renk}" stroke-width="{k}"/>')

    def nokta(self, x, y, renk=MAVI, bos=False):
        self.g.append(f'<circle cx="{self.X(x)}" cy="{self.Y(y)}" r="3.8" fill="{"#fff" if bos else renk}" '
                      f'stroke="{renk}" stroke-width="1.8"/>')

    def isaret_x(self, x, ad=None, ust=False):
        ox, oy = self.X(x), self.Y(0)
        self.cizgi_px(ox, oy - 3.5, ox, oy + 3.5, '#222', 1.2)
        self.yazi_px(ox, oy - 8 if ust else oy + 16, ad if ad is not None else str(x).replace('-', '−'), '#222', 12)

    def isaret_y(self, y, ad=None, sag=False):
        ox, oy = self.X(0), self.Y(y)
        self.cizgi_px(ox - 3.5, oy, ox + 3.5, oy, '#222', 1.2)
        self.yazi_px(ox + 8 if sag else ox - 8, oy + 4.5, ad if ad is not None else str(y).replace('-', '−'),
                     '#222', 12, 'start' if sag else 'end')

    def kilavuz(self, x, y):
        self.cizgi_px(self.X(x), self.Y(0), self.X(x), self.Y(y), GRI, 1, True)

    def svg(self):
        return (f'<svg class="graf" viewBox="0 0 {self.w:g} {self.h:g}" width="{self.w:g}" height="{self.h:g}">'
                + ''.join(self.g) + '</svg>')


def yanyana(*p):
    """(svg, altyazı) çiftlerini yan yana dizer."""
    return '<div class="yan">' + ''.join(f'<div>{s}<span>{a}</span></div>' for s, a in p) + '</div>'


CSS = '''
body>.serit,body>.sayfa>.serit,.baslik-kutusu,.bolum,.kutu{margin-right:2px}
.serit{font-size:12.5px;line-height:18px;margin-bottom:0}
.baslik-kutusu,.bolum{margin-bottom:0;flex:none}.serit{flex:none}
.sayfa{height:966px;display:flex;flex-direction:column;gap:10px}
.sayfa+.sayfa{break-before:page}
.kutu{flex:1 1 auto;display:flex;flex-direction:column}
.kutu>.bas{flex:none;font-size:15px;height:28px;line-height:28px;justify-content:flex-start}
.kutu>.ic{flex:1;display:flex;flex-direction:column;padding:0;font-size:13.5px;line-height:19px}
.ust-k{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;align-items:center;padding:4px 10px;gap:4px}
.kural{text-align:center;font-size:14.5px;line-height:20px;color:var(--lacivert);font-weight:700}
.fs{display:flex;gap:10px;justify-content:center;align-items:stretch;flex-wrap:wrap}
.formul{margin:0;font-size:17px;line-height:24px;padding:5px 16px;display:flex;align-items:center;justify-content:center;gap:6px;white-space:nowrap}
.iki{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--kenar)}
.h{padding:4px 12px 6px;display:flex;flex-direction:column}.h+.h{border-left:1px solid var(--kenar)}
.et{color:var(--mavi);font-size:12px}
.h p{margin:1px 0 5px;font-size:13.5px;line-height:19px}
.h .y{background:var(--mz1);border-radius:6px;text-align:center;font-weight:700;padding:3px 4px 4px;line-height:20px;margin-top:auto}
.cv{color:var(--mavi);font-size:14.5px}
.hata{display:flex;align-items:center;gap:14px;background:#fff5f5;border-top:1px solid var(--kenar);padding:3px 12px;min-height:38px;flex:none}
.hata .et{color:#d02a2a;flex:none}.hata .d{flex:1;font-size:13px;line-height:18px}.hata .s{flex:none;font-weight:700;white-space:nowrap;font-size:13px}
.frac{font-size:.88em;line-height:1.2}
.formul .frac{font-size:.9em}
.rad>span{padding:0 .15em}
.der{font-size:.62em;vertical-align:super;margin-right:-.35em}
.lim{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.1;margin:0 .15em}
.lim>span:last-child{font-size:.6em;font-weight:400}
.parca{display:inline-flex;align-items:center;vertical-align:middle;gap:3px;text-align:left}
.parca .ac{font-size:2.5em;font-weight:400;line-height:1}
.parca .ps{display:flex;flex-direction:column;line-height:1.35;font-size:.9em}
.ps>span{display:flex;gap:10px;justify-content:space-between}
svg.graf{display:block;flex:none}
.yandan{display:flex;align-items:center;justify-content:space-evenly;align-self:stretch}
.yandan .fs{flex-direction:column;flex:none}.yandan .formul{font-size:15px;line-height:21px;padding:4px 12px}
.yan{display:flex;justify-content:space-around;align-items:flex-end;align-self:stretch}
.yan>div{display:flex;flex-direction:column;align-items:center;font-size:12.5px;font-weight:700;color:var(--lacivert);line-height:17px}
.tb{border-collapse:collapse;font-size:14px;text-align:center}
.tb td,.tb th{border:1px solid #b9c4f2;padding:1px 15px;height:34px}
.tb th{background:var(--mz2);height:26px}
'''


# Renk temaları: yalnız yaz(..., tema=...) verilince eklenir; verilmezse çıktı değişmez. Üst yazı rengi bas.js'te.
TEMALAR = {
    # Ortaokul · LGS: turkuaz; "Sık hata" kutusu sarı-amber zemin. Logo aynı kalır.
    'lgs': '''
:root{--lacivert:#00525F;--mavi:#007A91;--zemin:#fbfeff;--kenar:#d3eef1;--mz1:#ecf9fb;--mz2:#daf3f6;--sol:#2f6b75}
.baslik-kutusu{background:linear-gradient(135deg,#fbfeff,#ecf9fb)}
.bolum .t{color:#ffd58a}
.formul{border-color:#b4dde4}
.tb td,.tb th{border-color:#a9d6de}
.hata{background:#fff3cf;border-top-color:#f0d488}
.hata .et{color:#8a5a00}
''',
}


def yaz(klasor, pid, konu, baslik_satiri, altlar, serit, bolum, sayfalar, sinav='AYT', ders=None, tema=None):
    """sayfalar: her biri kutu HTML'lerinden oluşan liste; ilk sayfanın üstüne başlık gelir.
    ders: başlıkta/bölümde/üst yazıda '{sinav} Matematik' yerine yazılacak ad; tema: TEMALAR anahtarı."""
    ders = ders or f'{sinav} Matematik'
    renk = TEMALAR[tema] if tema else ''
    meta_tema = f'<meta name="tema" content="{tema}">' if tema else ''
    bas = ('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel">'
           f'<div><h1>{ders}<br>{baslik_satiri}</h1><div class="alt">{"&nbsp;• ".join(altlar)}</div></div></div>'
           + (f'<div class="serit">{serit}</div>' if serit else '') + f'<div class="bolum">{bolum} <span class="t">({ders})</span></div>')
    govde = ''.join(f'<div class="sayfa">{bas if i == 0 else ""}{"".join(k)}</div>' for i, k in enumerate(sayfalar))
    h = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
         f'<meta name="ust-yazi" content="{ders} • {konu}">{meta_tema}'
         f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{pid}/">'
         f'<link rel="stylesheet" href="../sablon.css"><title>{konu} – Konu Özeti</title><style>{CSS}{renk}</style></head>'
         f'<body>{govde}</body></html>')
    with open(os.path.join(klasor, 'konu-ozeti.html'), 'w', encoding='utf-8') as f:
        f.write(sinir_metin(h))
