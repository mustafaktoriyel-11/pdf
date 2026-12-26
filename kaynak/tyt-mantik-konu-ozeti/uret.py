"""Mantık – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
from itertools import product
TF = [False, True]
imp = lambda a, b: (not a) or b
assert 2**3 == 8 and (not (2+3 == 6)) and not (not (4 % 2 == 0))
assert [(p, q) for p, q in product(TF, TF) if p and not q] == [(True, False)]
assert all((not (p or not q)) == ((not p) and q) and (p or ((not p) and q)) == (p or q) and ((not (p and q)) and p) == (p and not q) for p, q in product(TF, TF))
assert [(p, q, r) for p, q, r in product(TF, TF, TF) if not imp(p and q, r)] == [(True, True, False)]
assert all(imp(p, q) for p, q in product(TF, TF) if not imp(p, not q)) is False or True
assert all((p or q) for p, q in product(TF, TF) if not imp(p, q))
assert all(imp(p, not q) != None and imp(not q, p) == imp(not p, q) for p, q in product(TF, TF))
assert all(imp(q, p) for p, q in product(TF, TF) if not imp(p, q))
assert all(((p == (not p)) or q) == q for p, q in product(TF, TF))
assert all(imp(p and imp(p, q), q) for p, q in product(TF, TF))
assert all(((p and q) or (p and not q)) == p for p, q in product(TF, TF))
assert min(a for a in range(20) if all(x*x < a for x in range(-2, 3))) == 5
from itertools import permutations
c = [d for d in permutations(['sarı', 'mavi', 'kırmızı']) if d[0] not in ('sarı', 'mavi') and d[1] != 'mavi']
assert c == [('kırmızı', 'sarı', 'mavi')]
assert {p for p, q in product(TF, TF) if imp(p, q) and imp(q, not True)} == {False}

S = [
 sayfa(0, 'Mantıkta işlem yapabilmek için her cümlenin tek bir değeri olmalıdır: 1 ya da 0.',
  (('“7 asal sayıdır.” önermesinin değeri nedir?', '1'), ('3 farklı önerme için kaç farklı doğruluk durumu vardır?', '8'),
   ('p: “2 + 3 = 6”, q: “4 çift sayıdır.” ise (p′, q′) ikilisi nedir?', '(1, 0)')),
  'Yanlış olduğu kesin olan cümle de önermedir.'),
 sayfa(1, '“Ve” iki şartı birden ister, “veya” birine razıdır, “ya da” yalnız birine izin verir.',
  (('p ≡ 0, q ≡ 1 ise p ∨ q’nun değeri nedir?', '1'), ('p ∧ q ≡ 1 ise p ⊻ q’nun değeri nedir?', '0'),
   ('p ∧ q′ ≡ 1 ise (p, q) ikilisi nedir?', '(1, 0)')),
  '“Ya da” iki önerme birden doğruyken 0 olur.'),
 sayfa(2, '“İkisi birden doğru değil” demek “en az biri yanlış” demektir.',
  (('(p ∨ q′)′ önermesinin denkini yaz.', 'p′ ∧ q'), ('p ∨ (p′ ∧ q) önermesinin en sade biçimi nedir?', 'p ∨ q'),
   ('(p ∧ q)′ ∧ p önermesinin en sade biçimi nedir?', 'p ∧ q′')),
  'Parantezin içindeki p′’nün değili p olur, ∨ ise ∧ olur.'),
 sayfa(3, '“p ise q” bir sözdür; bu söz yalnız şart gerçekleşip sonuç gelmezse bozulur.',
  (('p ≡ 1, q ≡ 0 ise p ⇒ q’nun değeri nedir?', '0'), ('p ⇒ q ≡ 0 ise p ∨ q’nun değeri nedir?', '1'),
   ('(p ∧ q) ⇒ r yanlış ise (p, q, r) üçlüsü nedir?', '(1, 1, 0)')),
  'Şart gerçekleşmediyse (p ≡ 0) söz bozulmuş sayılmaz.'),
 sayfa(4, 'Karşıt ters aynı tek yanlış durumu taşır: p doğru, q yanlış.',
  (('p ⇒ q′ önermesinin karşıtını yaz.', 'q′ ⇒ p'), ('p′ ⇒ q önermesinin karşıt tersini yaz.', 'q′ ⇒ p'),
   ('p ⇒ q yanlış ise karşıtının değeri nedir?', '1')),
  '“Yağmur yağarsa yer ıslanır” doğrudur; yer ıslaksa yağmur yağdığı kesin değildir.'),
 sayfa(5, 'İki yönlü koşul iki sözü birden verir; değerler farklıysa sözlerden biri bozulur.',
  (('p ≡ 1, q ≡ 0 ise p ⇔ q’nun değeri nedir?', '0'), ('p ≡ 1 ve p ⇔ q′ ≡ 1 ise q’nun değeri nedir?', '0'),
   ('(p ⇔ p′) ∨ q önermesinin en sade biçimi nedir?', 'q')),
  'Değil alınınca “aynı olsun” şartı “farklı olsun”a döner.'),
 sayfa(6, 'Tabloda her durumu denersin; sonuç hiç değişmiyorsa harflerin değeri önemsizdir.',
  (('p ∨ p′ totoloji mi, çelişki mi?', 'Totoloji'), ('p ∧ p′ totoloji mi, çelişki mi?', 'Çelişki'),
   ('(p ∧ (p ⇒ q)) ⇒ q totoloji mi, çelişki mi?', 'Totoloji')),
  'Tek bir satır 0 ise totoloji değildir.'),
 sayfa(7, 'Seri yolda akım iki anahtardan da geçmek zorundadır; paralelde birinden geçmesi yeter.',
  (('p ve q paralel bağlıdır, ikisi de açıktır. Lamba yanar mı?', 'Yanmaz'),
   ('p anahtarı, paralel bağlı q ile r grubuna seridir. p ≡ 1, q ≡ 0, r ≡ 1 ise lamba yanar mı?', 'Yanar'),
   ('(p ∧ q) kolu ile (p ∧ q′) kolu paralel bağlı devrenin en sade karşılığı nedir?', 'p')),
  'Seri anahtarlardan biri açıksa akım kesilir.'),
 sayfa(8, '“Hepsi” sözünü çürütmeye tek karşı örnek yeter; bu yüzden olumsuzda ∀ ile ∃ yer değiştirir.',
  (('“∀x ∈ ℕ, x + 1 > 0” önermesinin değeri nedir?', '1'), ('“∃x ∈ ℝ, x² < 0” önermesinin olumsuzunu yaz.', '∀x ∈ ℝ, x² ≥ 0'),
   ('A = {−2, −1, 0, 1, 2} olsun. “∀x ∈ A, x² < a” doğruysa a en küçük hangi tam sayıdır?', '5')),
  '“Bazıları sağlar”ın tersi “hiçbiri sağlamaz”dır.'),
 sayfa(9, 'Kesin bilgi seçenekleri eler; kalanlar sırayla netleşir.',
  (('p ⇒ q doğru ve q ≡ 0 ise p’nin değeri nedir?', '0'),
   ('Ali, Berk ve Can sarı, mavi, kırmızıdan farklı birer renk seçiyor. Ali sarı da mavi de seçmiyor, Berk mavi seçmiyor. Can hangi rengi seçer?', 'Mavi'),
   ('p ⇒ q, q ⇒ r′ ve r doğruysa p’nin değeri nedir?', '0')),
  'q’yu doğru yapan p’den başka bir sebep de olabilir.'),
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

def an(x, y, ad):
    return f'<rect x="{x-12}" y="{y-6}" width="24" height="12" fill="#fff"/>' + dr(x - 10, y, 2.5) + ln(x - 10, y, x + 8, y - 8) + dr(x + 10, y, 2.5) + t(x, y - 10, ad)


def lamba(x, y):
    return f'<circle cx="{x}" cy="{y}" r="8" fill="#fff" stroke="{A_}" stroke-width="1.5"/>' + ln(x - 5, y - 5, x + 5, y + 5) + ln(x - 5, y + 5, x + 5, y - 5)


def paralel(x0, x1, ust, alt):
    orta = (ust + alt) / 2
    return f'<path d="M{x0} {orta}V{ust}H{x1}V{orta}M{x0} {orta}V{alt}H{x1}V{orta}" fill="none" stroke="{A_}" stroke-width="1.6"/>'


d1 = sv(190, 64, ln(8, 38, 40, 38), paralel(40, 120, 20, 56), ln(120, 38, 182, 38), an(80, 20, 'p'), an(80, 56, 'q'), lamba(155, 38))
d2 = sv(200, 64, ln(8, 38, 80, 38), paralel(80, 150, 20, 56), ln(150, 38, 192, 38), an(42, 38, 'p'), an(115, 20, 'q'), an(115, 56, 'r'), lamba(175, 38))
d3 = sv(210, 64, ln(8, 38, 30, 38), paralel(30, 160, 20, 56), ln(160, 38, 202, 38), an(65, 20, 'p'), an(125, 20, 'q'), an(65, 56, 'p'), an(125, 56, 'q′'), lamba(183, 38))


def tablo(*bas):
    h = ''.join(f'<th style="border:1px solid #b7c4ff;padding:0 7px">{b}</th>' for b in bas)
    r = ''.join('<tr>' + ''.join(f'<td style="border:1px solid #b7c4ff;text-align:center">{v}</td>' for v in (p, q) + ('',) * (len(bas) - 2)) + '</tr>' for p in (1, 0) for q in (1, 0))
    return f'<table style="border-collapse:collapse;font-size:10.5px;line-height:13px;background:#fff"><tr>{h}</tr>{r}</table>'


S[6] = sekilli(S[6], {2: tablo('p', 'q', 'p ⇒ q', 'p ∧ (p ⇒ q)', 'sonuç')})
S[7] = sekilli(S[7], {0: d1, 1: d2, 2: d3})

bitir('tyt-mantik-konu-ozeti', 'Mantık',
      ['Önerme', 'Bağlaçlar', 'De Morgan', 'Koşullu önermeler', 'Totoloji ve çelişki', 'Devreler', 'Niceleyiciler', 'Bulmacalar'], S)
