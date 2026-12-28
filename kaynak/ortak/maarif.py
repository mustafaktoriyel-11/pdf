"""Sınıf (Maarif Modeli) konu özeti ve testi ortak parçaları. Dayanak: MEB Ortaöğretim Matematik Programı, 2026."""
import os
from ozet_yeni import *
from tyt_yardim import TYT
from ayt_test import Cizim, ACIK, DOLGU

IZ = '#dfe4f5'


class G(Graf):
    """Kareli koordinat sistemi; xs, ys: yazılacak eksen sayıları."""
    def __init__(s, x0, x1, y0, y1, b=20, by=None, xs=(), ys=(), xust=(), ysag=()):
        super().__init__(x0, x1, y0, y1, b, by)
        iz = [f'<line x1="{s.X(i)}" y1="{s.Y(y0)}" x2="{s.X(i)}" y2="{s.Y(y1)}" stroke="{IZ}"/>' for i in range(int(x0), int(x1) + 1)]
        iz += [f'<line x1="{s.X(x0)}" y1="{s.Y(j)}" x2="{s.X(x1)}" y2="{s.Y(j)}" stroke="{IZ}"/>' for j in range(int(y0), int(y1) + 1)]
        s.g = iz + s.g
        for i in xs: s.isaret_x(i, ust=i in xust)
        for j in ys: s.isaret_y(j, sag=j in ysag)

    def d(s, a, b, p=None, q=None, renk=MAVI, k=2.6, kesik=False):
        """y = ax + b doğrusu, çerçeveye kırpılır."""
        p = s.x0 if p is None else p; q = s.x1 if q is None else q
        if a:
            u, v = sorted(((s.y0 - b) / a, (s.y1 - b) / a)); p, q = max(p, u), min(q, v)
        s.parca((p, a * p + b), (q, a * q + b), renk, k, kesik); return s

    cizgi = Graf.cizgi_px

    def daire(s, x, y, r, renk=LACIVERT, dolgu=LACIVERT, k=1):
        s.g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>')

    def ex(s, v, yer):
        """x eksenindeki sayı; yer: 'su' sol üst, 'gu' sağ üst, 'sa' sol alt, 'ga' sağ alt."""
        x, y = s.X(v), s.Y(0); s.cizgi_px(x, y - 3.5, x, y + 3.5, '#222', 1.2)
        s.yazi_px(x + (-6 if yer[0] == 's' else 6), y + (-7 if yer[1] == 'u' else 16), str(v).replace('-', '−'), '#222', 12, 'end' if yer[0] == 's' else 'start'); return s

    def ey(s, v, yer):
        x, y = s.X(0), s.Y(v); s.cizgi_px(x - 3.5, y, x + 3.5, y, '#222', 1.2)
        s.yazi_px(x + (-7 if yer[0] == 's' else 7), y + (-5 if yer[1] == 'u' else 14), str(v).replace('-', '−'), '#222', 12, 'end' if yer[0] == 's' else 'start'); return s

    def ok(s, p, q, renk=TURUNCU):
        import math
        a, b, c, d = s.X(p[0]), s.Y(p[1]), s.X(q[0]), s.Y(q[1]); L = math.hypot(c - a, d - b); u, v = (c - a) / L, (d - b) / L
        s.cizgi_px(a, b, round(c - 6 * u, 1), round(d - 6 * v, 1), renk, 2.2)
        s.g.append(f'<path d="M{c:.1f} {d:.1f}L{c-8*u-4*v:.1f} {d-8*v+4*u:.1f}L{c-8*u+4*v:.1f} {d-8*v-4*u:.1f}Z" fill="{renk}"/>'); return s


def tab(*satir):
    return '<table class="tb">' + ''.join('<tr><th>' + str(r[0]) + '</th>' + ''.join(f'<td>{h}</td>' for h in r[1:]) + '</tr>' for r in satir) + '</table>'


def blok(no, ad, kural, ust, nd, o1, o2, dene, hata_):
    return kutu(no, ad, kural, ust + neden(nd), o1, o2, denemeler(*dene) + sik_hata(*hata_)).replace('<div class="ust-k">', '<div class="ust-k" style="flex:none">')


class SinifTest(TYT):
    def __init__(s, sinif, pid, konu, altlar, tohum, sure=40):
        super().__init__(pid, konu, altlar, tohum); s.sinav = f'{sinif}. Sınıf'; s.sure = sure; s.acik = []; s.kota = None

    def acik_uclu(s, giris, maddeler, cozum, sekil=''):
        """maddeler: [(soru, puan)]"""
        s.acik.append((giris, maddeler, cozum, sekil))

    def html(s):
        h = super().html(); n = len(s.S)
        ic = ''
        for i, (g, m, c, f) in enumerate(s.acik, n + 1):
            ic += (f'<div class="acik"><div class="as"><span class="no">{i}</span><div><p>{g}</p>{f}</div></div>'
                   + ''.join(f'<div class="am"><b>{k})</b> {q}<span class="pu">{p} puan</span></div><div class="alan"></div>' for k, (q, p) in zip('abcde', m)) + '</div>')
        coz = ''.join(f'<div class="cozum"><b>{i}.</b> {c}</div>' for i, (g, m, c, f) in enumerate(s.acik, n + 1))
        if s.kota: h = h.replace('while(i<sorular.length&&adet<3)', 'while(i<sorular.length&&adet<K[ks])').replace('var TAM=958', f'var K={s.kota},ks=0;var TAM=958').replace("if(dolu>H-26)kol", "ks++;if(dolu>H-26)kol")
        css = ('<style>.acik-sayfa{break-before:page;height:958px;display:flex;flex-direction:column;gap:12px}.acik{flex:1;display:flex;flex-direction:column;font-size:13.2px;line-height:1.5}'
               '.as{display:flex;gap:8px}.as>div{flex:1}.as p{margin:0 0 6px}.am{margin:5px 0 4px 31px}.am b{color:var(--lacivert)}.pu{float:right;color:#5a628f;font-size:11.5px}'
               '.acik .alan{flex:1;min-height:40px;margin-left:31px;border:1px dashed #b9c4f2;border-radius:8px;background:#fff radial-gradient(#c3c8dc 1px,transparent 1.2px) 0 0/18px 18px}</style>')
        h = h.replace('</head>', css + '</head>').replace(' uzun"><img', '"><img')
        h = h.replace('<div class="anahtar-sayfa">', f'<div class="acik-sayfa"><div class="bolum">AÇIK UÇLU SORULAR <span class="t">(Çözümünü adım adım yaz)</span></div>{ic}</div><div class="anahtar-sayfa">')
        j = h.rindex('</div></div><script>')
        return h[:j] + coz + h[j:]


# ---------- konu paketi: özet + test tek dosyadan ----------
import json, subprocess, shutil, sys
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class Konu:
    def __init__(s, sinif, k, ad, altlar, tohum, sira, testalt=None):
        s.g, s.k, s.ad, s.altlar, s.sira = sinif, k, ad, altlar, sira
        s.oid, s.tid = f'{sinif}-sinif-{k}-konu-ozeti', f'{sinif}-sinif-{k}-test'
        s.B = []
        s.T = SinifTest(sinif, s.tid, ad, testalt or altlar[:6], tohum); s.T.kota = [3, 3, 4, 3, 3, 4]

    def kutu(s, ad, kural, ust, nd, o1, o2, dene, hata_):
        s.B.append(blok(len(s.B) + 1, ad, kural, ust, nd, ornek(1, o1[0], o1[1], o1[2]), ornek(2, o2[0], o2[1], o2[2]), dene, hata_))

    def bitir(s, giris, onbil, formul, kisa):
        """giris: yazı girişi; onbil: ön bilgiler; formul: kapak formülü; kisa: yazı adresi için ASCII kısa ad"""
        od, td = os.path.join(KOK, 'kaynak', s.oid), os.path.join(KOK, 'kaynak', s.tid)
        os.makedirs(od, exist_ok=True); os.makedirs(td, exist_ok=True)
        yaz_ozet(od, s.oid, s.ad, s.altlar[:5], s.B, sinav=f'{s.g}. Sınıf')
        y = os.path.join(od, 'konu-ozeti.html'); h = open(y, encoding='utf-8').read()
        h = h.replace('</style></head>', '.yan>div>span{text-align:center}.tb{font-size:13px}.tb td,.tb th{height:24px;padding:0 11px}.h .tb{margin:3px auto 5px}.yandan .formul{align-self:stretch}</style></head>')
        open(y, 'w', encoding='utf-8').write(h)
        s.T.yaz(td)
        for f in (y, os.path.join(td, 'test.html')):
            h = open(f, encoding='utf-8').read()
            h = h.replace('</head>', '<style>.baslik-kutusu h1{font-size:' + ('15px' if len(s.ad) > 24 else '18px') + ';line-height:25px}.baslik-kutusu .alt{font-size:11.5px;line-height:16px}</style></head>', 1)
            if f != y: h = h.replace('</head>', '<style>.tb{border-collapse:collapse;margin:4px auto 6px;font-size:12px}.tb td,.tb th{border:1px solid #b9c4f2;padding:1px 7px;text-align:center}.tb th{background:#eef1fc;color:var(--lacivert)}</style></head>', 1)
            open(f, 'w', encoding='utf-8').write(h)
        meta = dict(g=s.g, k=s.k, ad=s.ad, sira=s.sira, giris=giris, onbil=onbil, formul=formul, kisa=kisa, kutu=len(s.B))
        json.dump(meta, open(os.path.join(KOK, 'kaynak', 'maarif-akis', 'k', f'{s.g}-{s.k}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        denetle(s.g, s.k, len(s.B))


def denetle(g, k, kutu):
    os.chdir(KOK); goruntu = []
    for pid, ad in ((f'{g}-sinif-{k}-konu-ozeti', 'konu-ozeti'), (f'{g}-sinif-{k}-test', 'test')):
        r = subprocess.run(['sh', 'kaynak/lgs-akis/arac/onizle.sh', pid, ad], capture_output=True, text=True)
        uy = [l for l in r.stdout.splitlines() if 'UYARI' in l or 'Pages' in l]
        print(ad, uy, r.stderr[-800:] if r.returncode else '')
        if ad == 'konu-ozeti' and f'{kutu}' not in uy[-1].split(':')[-1]: print('!!! SAYFA SAYISI KUTU SAYISINA EŞİT DEĞİL', kutu)
        o = f'/tmp/onizle/{pid}'; goruntu += sorted(os.path.join(o, f) for f in os.listdir(o) if f.startswith('s-'))
    os.makedirs('/tmp/mr', exist_ok=True)
    subprocess.run(['montage', *goruntu, '-resize', '330x', '-tile', '6x', '-geometry', '+4+4', f'/tmp/mr/{g}-{k}.png'])


# ---------- şekiller ----------
import math


class Sek(Cizim):
    """Serbest çizim; koordinat piksel, y aşağı. Genişlik sınırı: testte 320, özette 520."""
    def __init__(s, w, h):
        assert w <= 520
        s.w, s.h, s.g = w, h, []

    def yz(s, x, y, m, renk=LACIVERT, boy=13.5, hiza='middle'):
        s.yazi(x, y, m, boy, renk, hiza); return s

    def ln(s, a, b, renk=LACIVERT, k=1.8, kesik=False):
        s.cizgi(a[0], a[1], b[0], b[1], renk, k, kesik); return s

    def nk(s, p, ad='', dx=0, dy=-9, renk=LACIVERT):
        s.daire(p[0], p[1], 3.6, renk, renk, 1)
        if ad: s.yz(p[0] + dx, p[1] + dy, ad, renk)
        return s

    def cok(s, P, dolgu=DOLGU, renk=LACIVERT, k=1.8):
        s.cokgen(P, dolgu, renk, k); return s

    def kose(s, P, adlar, r=13, renk=LACIVERT):
        """Köşe adları ağırlık merkezinden dışarı doğru."""
        gx, gy = sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)
        for p, a in zip(P, adlar):
            d = math.hypot(p[0] - gx, p[1] - gy) or 1
            s.yz(p[0] + (p[0] - gx) / d * r, p[1] + (p[1] - gy) / d * r + 5, a, renk)
        return s

    def kenar(s, a, b, m, ic, renk=LACIVERT, r=14, boy=13):
        """ab kenarının ortasına, ic noktasının tersine etiket."""
        x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        nx, ny = -(b[1] - a[1]), b[0] - a[0]; d = math.hypot(nx, ny) or 1; nx, ny = nx / d, ny / d
        if (ic[0] - x) * nx + (ic[1] - y) * ny > 0: nx, ny = -nx, -ny
        hiza = 'start' if nx > .5 else 'end' if nx < -.5 else 'middle'
        s.yz(x + nx * (r if hiza == 'middle' else r * .6), y + ny * r + 4.5, m, renk, boy, hiza); return s

    def aci(s, v, p, q, m='', r=18, renk=TURUNCU, mr=None, boy=12.5):
        """v köşesinde p ve q yönleri arasındaki açı yayı ve etiketi."""
        a, b = math.atan2(p[1] - v[1], p[0] - v[0]), math.atan2(q[1] - v[1], q[0] - v[0])
        f = (b - a) % (2 * math.pi)
        if f > math.pi: a, f = b, 2 * math.pi - f
        x1, y1, x2, y2 = v[0] + r * math.cos(a), v[1] + r * math.sin(a), v[0] + r * math.cos(a + f), v[1] + r * math.sin(a + f)
        s.yol(f'M{x1:.1f} {y1:.1f}A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}', 'none', renk, 1.8)
        if m:
            R = mr or r + 15
            s.yz(v[0] + R * math.cos(a + f / 2), v[1] + R * math.sin(a + f / 2) + 4.5, m, renk, boy)
        return s

    def dikaci(s, v, p, q, k=9, renk=LACIVERT):
        u = [(t[0] - v[0], t[1] - v[1]) for t in (p, q)]
        (ax, ay), (bx, by) = [(x / math.hypot(x, y) * k, y / math.hypot(x, y) * k) for x, y in u]
        s.yol(f'M{v[0]+ax:.1f} {v[1]+ay:.1f}l{bx:.1f} {by:.1f}l{-ax:.1f} {-ay:.1f}', 'none', renk, 1.4); return s

    def es(s, a, b, n=1, renk=LACIVERT):
        """Eş uzunluk çentiği."""
        x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d
        for i in range(n):
            o = (i - (n - 1) / 2) * 5
            s.cizgi(x + ux * o - uy * 5, y + uy * o + ux * 5, x + ux * o + uy * 5, y + uy * o - ux * 5, renk, 1.6)
        return s

    def kutu_(s, x, y, w, h, m, dolgu=ACIK, renk=LACIVERT, boy=13, rx=7):
        s.dik(x, y, w, h, dolgu, renk, 1.5, rx)
        sat = m.split('|')
        for i, t in enumerate(sat): s.yz(x + w / 2, y + h / 2 + 4.5 + (i - (len(sat) - 1) / 2) * (boy + 3), t, LACIVERT, boy)
        return s

    def ok_(s, a, b, renk=LACIVERT, k=1.6):
        s.ln(a, b, renk, k); t = math.atan2(b[1] - a[1], b[0] - a[0])
        s.yol(f'M{b[0]:.1f} {b[1]:.1f}L{b[0]-8*math.cos(t-.4):.1f} {b[1]-8*math.sin(t-.4):.1f}L{b[0]-8*math.cos(t+.4):.1f} {b[1]-8*math.sin(t+.4):.1f}Z', renk, renk, 1); return s


def orta_(a, b, t=.5):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def ayak(p, a, b):
    """p'den ab doğrusuna inen dikmenin ayağı."""
    dx, dy = b[0] - a[0], b[1] - a[1]; t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + dx * t, a[1] + dy * t)


def sutun(etiket, deger, w=300, h=150, renk=MAVI, ymax=None, yaz_=True, bitisik=False, baslik=''):
    """Sütun grafiği / histogram (bitisik=True)."""
    c = Sek(w, h + 26 + (16 if baslik else 0)); u = 16 if baslik else 0
    if baslik: c.yz(w / 2, 13, baslik, LACIVERT, 12.5)
    m = ymax or max(deger); n = len(deger); g = (w - 20) / n
    c.ln((10, u + h), (w - 8, u + h), '#222', 1.3)
    for i, (e, d) in enumerate(zip(etiket, deger)):
        x = 10 + i * g + (0 if bitisik else g * .18); bw = g if bitisik else g * .64; y = u + h - d / m * (h - 22)
        c.dik(x, y, bw, u + h - y, DOLGU, renk, 1.6)
        if yaz_: c.yz(x + bw / 2, y - 5, str(d), LACIVERT, 12.5)
        c.yz(10 + i * g + g / 2, u + h + 17, str(e), '#222', 11.5)
    return c.svg()


def kutu_grafik(veriler, x0, x1, adim, w=320, adlar=None, deger=True):
    """veriler: (en küçük, Ç1, ortanca, Ç3, en büyük) listesi."""
    c = Sek(w, 46 * len(veriler) + 34); sol = 40 if adlar else 14
    X = lambda v: sol + (v - x0) / (x1 - x0) * (w - sol - 14)
    for i, (a, b, m, d, e) in enumerate(veriler):
        y = 8 + 46 * i
        if adlar: c.yz(14, y + 20, adlar[i])
        c.ln((X(a), y + 15), (X(b), y + 15)); c.ln((X(d), y + 15), (X(e), y + 15)); c.ln((X(a), y + 6), (X(a), y + 24)); c.ln((X(e), y + 6), (X(e), y + 24))
        c.dik(X(b), y + 2, X(d) - X(b), 26, DOLGU, LACIVERT, 1.6); c.ln((X(m), y + 2), (X(m), y + 28), TURUNCU, 3)
    y = 46 * len(veriler) + 10
    c.ln((sol - 6, y), (w - 6, y), '#222', 1.2); v = x0
    while v <= x1 + 1e-9:
        c.ln((X(v), y - 3), (X(v), y + 3), '#222', 1.2); c.yz(X(v), y + 17, f'{v:g}'.replace('.', ','), '#222', 11.5); v += adim
    return c.svg()


AKIS_RENK = {'uc': ('#d9f2dc', '#2e7d32'), 'giris': ('#dbeafe', '#1d4ed8'), 'islem': ('#ffe6cc', '#e65100'),
             'karar': ('#fff3a8', '#a67c00'), 'cikti': ('#eedcfb', '#7b1fa2')}


def akis_tur(m):
    if m in ('Başla', 'Bitir'): return 'uc'
    if m.endswith('?'): return 'karar'
    if m.endswith(' yaz'): return 'cikti'
    if m.endswith((' oku', ' al', ' gir')): return 'giris'
    return 'islem'


def akis_sekil(c, tur, x, y, w, m, boy=12.5):
    """x: orta, y: üst; yükseklik 30. Oval: başla/bitir, paralelkenar: giriş, dikdörtgen: işlem,
    eşkenar dörtgen: karar, altı dalgalı dikdörtgen: çıktı."""
    d, r = AKIS_RENK[tur]; a, b = x - w / 2, x + w / 2
    if tur == 'uc': c.dik(a, y, w, 30, d, r, 1.6, 15)
    elif tur == 'islem': c.dik(a, y, w, 30, d, r, 1.6, 0)
    elif tur == 'giris': c.cok([(a + 14, y), (b + 6, y), (b - 14, y + 30), (a - 6, y + 30)], d, r, 1.6)
    elif tur == 'karar': c.cok([(x, y - 3), (b, y + 15), (x, y + 33), (a, y + 15)], d, r, 1.6)
    else: c.yol(f'M{a} {y}H{b}V{y + 27}C{b - w / 4} {y + 19} {x + w / 8} {y + 27} {x} {y + 30}C{x - w / 4} {y + 37} {a + w / 8} {y + 25} {a} {y + 28}Z', d, r, 1.6)
    c.yz(x, y + (18 if tur == 'cikti' else 19.5), m, LACIVERT, boy)


def akis(adimlar, w=300, kosul=()):
    """Alt alta akış şeması. Adım: metin ya da karar için (soru, evet_adımı, hayır_adımı)."""
    H = sum(100 if isinstance(a, tuple) else 46 for a in adimlar) - 10
    c = Sek(w, H); x = w / 2; y = 3
    for i, a in enumerate(adimlar):
        son = i == len(adimlar) - 1
        if isinstance(a, tuple):
            soru, evet, hayir = a; sol, sag = x - 78, x + 78
            akis_sekil(c, 'karar', x, y, 140, soru, 12)
            for hx, uc, ad, m in ((sol, x - 70, 'Evet', evet), (sag, x + 70, 'Hayır', hayir)):
                c.ln((uc, y + 15), (hx, y + 15)); c.ok_((hx, y + 15), (hx, y + 45))
                c.yz(hx + (-22 if hx < x else 22), y + 33, ad, LACIVERT, 11.5)
                akis_sekil(c, akis_tur(m), hx, y + 46, 122, m, 11.5)
                c.ln((hx, y + 77), (hx, y + 88)); c.ln((hx, y + 88), (x, y + 88))
            if not son: c.ok_((x, y + 88), (x, y + 99))
            y += 100
        else:
            akis_sekil(c, 'karar' if i in kosul else akis_tur(a), x, y, 180, a)
            if not son: c.ok_((x, y + 31), (x, y + 45))
            y += 46
    return c.svg()


def akis_lejant(sema):
    """Solda şekillerin anlamı, sağda örnek şema."""
    c = Sek(190, 5 * 46 - 10)
    for i, (tur, ad) in enumerate((('uc', 'Başla / Bitir'), ('giris', 'Veri girişi'), ('islem', 'İşlem'), ('karar', 'Karar'), ('cikti', 'Çıktı'))):
        akis_sekil(c, tur, 95, 3 + 46 * i, 140, ad, 12)
    return '<div style="display:flex;justify-content:center;align-items:center;gap:26px">' + c.svg() + sema + '</div>'


def agac(seviyeler, w=320, h=None):
    """seviyeler: her aşamanın dal adları, ör. [['Y','T'],['Y','T']]."""
    n = 1
    for d in seviyeler: n *= len(d)
    H = h or max(22 * n, 60); c = Sek(w, H + 8); gx = (w - 40) / len(seviyeler)
    def dal(i, x, y0, y1):
        d = seviyeler[i]; g = (y1 - y0) / len(d)
        for j, a in enumerate(d):
            y = y0 + g * j + g / 2
            c.ln((x, (y0 + y1) / 2 + 4), (x + gx - 16, y + 4), MAVI, 1.4); c.yz(x + gx - 6, y + 8.5, a, LACIVERT, 12.5)
            if i + 1 < len(seviyeler): dal(i + 1, x + gx + 4, y0 + g * j, y0 + g * (j + 1))
    c.daire(14, H / 2 + 4, 3.5, LACIVERT, LACIVERT, 1); dal(0, 18, 0, H)
    return c.svg()


def grf(fs, x0=-5, x1=5, y0=-5, y1=5, b=17, noktalar=(), xi=None, yi=None):
    """fs: fonksiyonlar (ya da (f, renk) çiftleri); tanımsız ve çerçeve dışı yerler atlanır."""
    g = G(x0, x1, y0, y1, b=b)
    for i, f in enumerate(fs):
        f, renk = f if isinstance(f, tuple) else (f, (MAVI, TURUNCU, '#2e7d32')[i % 3])
        onceki = None
        for j in range(int((x1 - x0) * 20) + 1):
            x = x0 + j / 20
            try:
                y = f(x); y = None if isinstance(y, complex) else y
            except (ZeroDivisionError, ValueError):
                y = None
            p = (x, y) if y is not None and y0 - 1e-9 <= y <= y1 + 1e-9 else None
            if p and onceki: g.cizgi(g.X(onceki[0]), g.Y(onceki[1]), g.X(p[0]), g.Y(p[1]), renk, 2.4)
            onceki = p
    for p in noktalar: g.daire(g.X(p[0]), g.Y(p[1]), 3.6, LACIVERT, LACIVERT, 1)
    g.ex(x1 - 1 if xi is None else xi, 'ga'); g.ey(y1 - 1 if yi is None else yi, 'sa')
    return g.svg()
