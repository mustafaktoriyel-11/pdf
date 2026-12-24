"""TYT Mantık konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from itertools import product, permutations
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-mantik-konu-ozeti'
DOLU, ACIK = '#b9c6fb', '#eef1ff'
B = (0, 1)
def ise(a, b): return int((not a) or b)
def ve(a, b): return int(a and b)
def veya(a, b): return int(a or b)
def yada(a, b): return int(a != b)
def ancak(a, b): return int(a == b)
def d(a): return 1 - a
def denk(f, g, n=2): return all(f(*v) == g(*v) for v in product(B, repeat=n))


# ---------- SVG yardımcıları ----------
def svg(w, h, ic):
    return (f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            '<defs><marker id="ok" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" '
            f'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{LACIVERT}"/></marker></defs>'
            + ''.join(ic) + '</svg>')

def T(x, y, m, boy=13, renk=LACIVERT, hiza='middle', kalin=700):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="{kalin}" fill="{renk}">{m}</text>')

def R(x, y, w, h, dolgu=ACIK, cizgi=MAVI, k=1.5, r=7):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{dolgu}" stroke="{cizgi}" stroke-width="{k}"/>'

def L(x1, y1, x2, y2, renk=LACIVERT, k=1.8, ok=False, cift=False, kesik=False):
    ek = (' marker-end="url(#ok)"' if ok or cift else '') + (' marker-start="url(#ok)"' if cift else '')
    ek += ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{renk}" stroke-width="{k}"{ek}/>'

def kart(x, y, w, h, ust, alt, dolgu=ACIK, cizgi=MAVI, renk=LACIVERT):
    return (R(x, y, w, h, dolgu, cizgi) + T(x + w / 2, y + h / 2 - 4, ust, 13.5, renk)
            + T(x + w / 2, y + h / 2 + 15, alt, 11.5, '#333', kalin=400))


# ================= 1. Önerme =================
g = [R(255, 2, 170, 26), T(340, 20, 'Cümle', 14),
     L(285, 28, 190, 50, ok=True), L(395, 28, 490, 50, ok=True),
     T(215, 36, 'kesin hüküm var', 12, YESIL, 'end'), T(465, 36, 'kesin hüküm yok', 12, KIRMIZI, 'start'),
     kart(60, 52, 220, 40, 'Önerme', 'p, q, r … ile gösterilir', '#eefaf3', YESIL),
     kart(400, 52, 240, 40, 'Önerme değil', 'soru, emir, dilek, kişisel yargı', '#fff0f0', KIRMIZI),
     L(130, 92, 90, 106, ok=True), L(210, 92, 250, 106, ok=True),
     kart(15, 108, 145, 38, 'Doğru → 1', '3 &lt; 5'), kart(180, 108, 145, 38, 'Yanlış → 0', '2 + 2 = 5')]
g += [T(520, 114, '“Kaç yaşındasın?”', 13, '#333', kalin=400), T(520, 137, '“Mavi güzel renktir.”', 13, '#333', kalin=400)]
S1 = svg(680, 148, g)
f = formul('(p′)′ ≡ p', '<span>n önerme → 2<sup>n</sup> farklı durum</span>')
p, q, r = int(16 ** .5 == 4), int(-3 > -2), int(min(n for n in range(1, 20) if len([k for k in range(1, n + 1) if n % k == 0]) == 2) == 1)
assert (d(p), d(q), d(r)) == (0, 1, 1)
q2 = 1  # "Bir yılda 12 ay vardır."
assert [d(x) for x in B if x == d(q2)] == [1]
B1 = kutu(1, 'Önerme ve Değili', 'Doğru ya da yanlış olduğu kesin olan cümle önermedir; “değil” (p′) değeri tersine çevirir.',
    S1 + f,
    ornek(1, 'p: “√16 = 4”, q: “−3 &gt; −2”, r: “En küçük asal sayı 1’dir.” p′, q′, r′ değerleri sırayla nedir?',
          ['p ≡ 1, q ≡ 0, r ≡ 0'], '0, 1, 1'),
    ornek(2, 'q: “Bir yılda 12 ay vardır.” ve p ≡ q′ ise p′ önermesinin değeri nedir?',
          ['q ≡ 1 olduğundan p ≡ 0'], 'p′ ≡ 1'),
    hata('“9 çift sayıdır.”', 'Yanlış, o hâlde önerme değil', 'Değeri 0 olan önerme'))


# ================= 2. Ve, veya, ya da =================
def venn(tip, gen=190):
    """p, q kümeli Venn; tip: and, or, xor, nor, nand"""
    ic, dis, kes, cerc = '#fff', '#fff', '#fff', '#8b96c9'
    a = b = '#fff'
    if tip == 'and': kes = DOLU
    if tip == 'or': a = b = kes = DOLU
    if tip == 'xor': a = b = DOLU
    if tip == 'nor': dis = DOLU
    if tip == 'nand': dis = a = b = DOLU
    lens = 'M95 31.3A42 42 0 0 1 95 98.7A42 42 0 0 1 95 31.3Z'
    g = [R(2, 2, 186, 126, dis, cerc, 1.2, 6),
         f'<circle cx="70" cy="65" r="42" fill="{a}"/><circle cx="120" cy="65" r="42" fill="{b}"/>',
         f'<path d="{lens}" fill="{kes}"/>',
         f'<circle cx="70" cy="65" r="42" fill="none" stroke="{MAVI}" stroke-width="2"/>',
         f'<circle cx="120" cy="65" r="42" fill="none" stroke="{MAVI}" stroke-width="2"/>',
         T(52, 70, 'p', 15), T(138, 70, 'q', 15)]
    return svg(190, 130, g).replace('width="190" height="130"', f'width="{gen}" height="{gen * 130 / 190:g}"')

tablo = ('<table class="tb"><tr><th>p</th><th>q</th><th>p ∧ q</th><th>p ∨ q</th><th>p ⊻ q</th></tr>'
         + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{ve(a,b)}</td><td>{veya(a,b)}</td><td>{yada(a,b)}</td></tr>'
                   for a in (1, 0) for b in (1, 0)) + '</table>')
tablo = '<style>.mt .tb td{height:19px;padding:0 9px;font-size:13px}.mt .tb th{height:20px;padding:0 9px;font-size:13px}</style><div class="mt">' + tablo + '</div>'
assert veya(ve(1, 0), yada(0, 1)) == 1
assert [(a, b) for a in B for b in B if veya(a, d(b)) == 0] == [(0, 1)]
assert yada(1, 1) == 0
B2 = kutu(2, 'Ve, Veya, Ya da', '∧ için ikisi de 1, ∨ için en az biri 1, ⊻ için yalnız biri 1 olmalıdır.',
    '<div style="display:flex;align-items:center;gap:10px;align-self:stretch;justify-content:center">'
    + ''.join(f'<div style="text-align:center;font-weight:700;font-size:12.5px;color:{LACIVERT}">{venn(t, 140)}{a}</div>'
              for t, a in (('and', 'p ∧ q (ve)'), ('or', 'p ∨ q (veya)'), ('xor', 'p ⊻ q (ya da)')))
    + tablo + '</div>',
    ornek(1, 'p ≡ 1, q ≡ 0, r ≡ 1 ise (p ∧ q) ∨ (q ⊻ r) önermesinin değeri nedir?',
          ['p ∧ q ≡ 0, q ⊻ r ≡ 1', '0 ∨ 1 ≡ 1'], '1'),
    ornek(2, 'p ∨ q′ ≡ 0 ise (p, q) ikilisi nedir?',
          ['“Veya” 0 ise ikisi de 0: p ≡ 0, q′ ≡ 0'], '(p, q) = (0, 1)'),
    hata('p ≡ 1, q ≡ 1 için p ⊻ q', '1', '0'))

# ================= 3. De Morgan =================
assert denk(lambda p, q: d(ve(p, q)), lambda p, q: veya(d(p), d(q)))
assert denk(lambda p, q: d(veya(p, q)), lambda p, q: ve(d(p), d(q)))
assert denk(lambda p, q, r: ve(p, veya(q, r)), lambda p, q, r: veya(ve(p, q), ve(p, r)), 3)
assert denk(lambda p, q, r: veya(p, ve(q, r)), lambda p, q, r: ve(veya(p, q), veya(p, r)), 3)
assert denk(lambda p, q: d(veya(d(p), q)), lambda p, q: ve(p, d(q)))
tek5, asal8 = int(5 % 2 == 1), int(all(8 % k for k in range(2, 8)))
assert veya(d(tek5), d(asal8)) == d(ve(tek5, asal8)) == 1
assert not denk(lambda p, q: d(veya(d(p), q)), lambda p, q: veya(p, d(q)))
assert denk(lambda p, q: veya(ve(p, q), ve(p, d(q))), lambda p, q: p)
B3 = kutu(3, 'De Morgan ve Sadeleştirme', '“Değil” paranteze girerken her önermenin değili alınır, ∧ ile ∨ yer değiştirir.',
    yanyana((venn('nand'), '(p ∧ q)′ ≡ p′ ∨ q′'), (venn('nor'), '(p ∨ q)′ ≡ p′ ∧ q′'))
    + formul('p ∧ p′ ≡ 0', 'p ∨ p′ ≡ 1', 'p ∧ 1 ≡ p', 'p ∨ 0 ≡ p')
    + formul('p ∧ (q ∨ r) ≡ (p ∧ q) ∨ (p ∧ r)', 'p ∨ (q ∧ r) ≡ (p ∨ q) ∧ (p ∨ r)'),
    ornek(1, '“5 tek sayıdır ve 8 asal sayıdır.” önermesinin olumsuzunu yaz. Olumsuzunun değeri nedir?',
          ['5 tek değildir veya 8 asal değildir.', '0 ∨ 1 ≡ 1'], '1'),
    ornek(2, '(p ∧ q) ∨ (p ∧ q′) önermesinin en sade biçimi nedir?', ['p ∧ (q ∨ q′) ≡ p ∧ 1'], 'p'),
    hata('(p′ ∨ q)′ açılımı', 'p ∨ q′', 'p ∧ q′'))

# ================= 4. Koşullu =================
g = [T(170, 20, 'q ≡ 1', 13), T(270, 20, 'q ≡ 0', 13), T(70, 58, 'p ≡ 1', 13), T(70, 102, 'p ≡ 0', 13)]
for i, a in enumerate((1, 0)):
    for j, b in enumerate((1, 0)):
        v = ise(a, b)
        g += [R(122 + j * 100, 32 + i * 44, 96, 40, '#eefaf3' if v else '#ffe3e3', YESIL if v else KIRMIZI),
              T(170 + j * 100, 58 + i * 44, str(v), 18, YESIL if v else KIRMIZI)]
g += [T(380, 58, '← yalnız burada yanlış', 13, KIRMIZI, 'start'),
      T(380, 102, 'p yanlışsa sonuç hep 1', 13, YESIL, 'start')]
S4 = svg(580, 118, g)
assert denk(ise, lambda p, q: veya(d(p), q))
assert denk(lambda p, q: d(ise(p, q)), lambda p, q: ve(p, d(q)))
assert ise(ise(0, 0), 0) == 0
assert [q for q in B if ise(ise(1, q), d(1)) == 1] == [0]
assert ise(0, 1) == 1
B4 = kutu(4, 'Koşullu Önerme (p ⇒ q)', '“p ise q” yalnız p doğru, q yanlış iken yanlıştır.',
    S4 + formul('p ⇒ q ≡ p′ ∨ q', '(p ⇒ q)′ ≡ p ∧ q′'),
    ornek(1, 'p ≡ 0, q ≡ 0, r ≡ 0 ise (p ⇒ q) ⇒ r önermesinin değeri nedir?',
          ['p ⇒ q ≡ 0 ⇒ 0 ≡ 1', '1 ⇒ 0 ≡ 0'], '0'),
    ornek(2, 'p ≡ 1 ve (p ⇒ q) ⇒ p′ önermesi doğru ise q’nun değeri nedir?',
          ['p′ ≡ 0 olduğundan p ⇒ q ≡ 0', '1 ⇒ q ≡ 0'], 'q ≡ 0'),
    hata('0 ⇒ 1 önermesinin değeri', '0', '1'))

# ================= 5. Karşıt, ters, karşıt ters =================
g = [kart(60, 8, 170, 46, 'p ⇒ q', 'önerme'), kart(450, 8, 170, 46, 'q ⇒ p', 'karşıtı'),
     kart(60, 128, 170, 46, 'p′ ⇒ q′', 'tersi'), kart(450, 128, 170, 46, 'q′ ⇒ p′', 'karşıt tersi'),
     L(234, 31, 446, 31, cift=True), T(340, 22, 'yer değiştir', 12),
     L(145, 58, 145, 124, cift=True), T(136, 95, 'değilini al', 12, hiza='end'),
     L(535, 58, 535, 124, cift=True), T(544, 95, 'değilini al', 12, hiza='start'),
     L(234, 151, 446, 151, cift=True), T(340, 169, 'yer değiştir', 12),
     L(234, 52, 446, 130, TURUNCU, 3), L(234, 130, 446, 52, TURUNCU, 2, kesik=True),
     T(340, 140, 'çaprazlar denk', 13, TURUNCU)]
S5 = svg(680, 182, g)
assert denk(ise, lambda p, q: ise(d(q), d(p)))
assert denk(lambda p, q: ise(q, p), lambda p, q: ise(d(p), d(q)))
assert not denk(ise, lambda p, q: ise(q, p))
assert {ise(p, q) for p in B for q in B if ise(d(p), d(q)) == 0} == {1}
assert denk(lambda p, q: ve(ise(q, p), ise(d(q), d(p))), lambda p, q: int(p == q))
B5 = kutu(5, 'Karşıt, Ters, Karşıt Ters', 'Bir koşullu önermeye yalnız karşıt tersi her zaman denktir.',
    S5 + formul('p ⇒ q ≡ q′ ⇒ p′'),
    ornek(1, 'p ⇒ q önermesinin tersi yanlış ise p ⇒ q önermesinin değeri nedir?',
          ['p′ ⇒ q′ ≡ 0 ise p ≡ 0, q ≡ 1', '0 ⇒ 1 ≡ 1'], '1'),
    ornek(2, 'p ⇒ q önermesinin karşıtı ile karşıt tersi “ve” ile bağlanıyor. En sade biçimi nedir?',
          ['(q ⇒ p) ∧ (q′ ⇒ p′)', '≡ (q ⇒ p) ∧ (p ⇒ q)'], 'p ⇔ q'),
    hata('p ⇒ q doğru ise', 'q ⇒ p de kesin doğru', 'q′ ⇒ p′ kesin doğru'))

# ================= 6. İki yönlü koşullu =================
g = [R(20, 40, 110, 46), T(75, 69, 'p', 17), R(270, 40, 110, 46), T(325, 69, 'q', 17),
     L(134, 52, 266, 52, ok=True), T(200, 44, 'p ⇒ q', 13),
     L(266, 74, 134, 74, ok=True), T(200, 92, 'q ⇒ p', 13),
     T(200, 20, 'iki yön birlikte: p ⇔ q', 13, TURUNCU)]
for i, (a, b) in enumerate(((1, 1), (0, 0), (1, 0), (0, 1))):
    v = ancak(a, b); x, y = 420 + (i % 2) * 130, 12 + (i // 2) * 56
    g += [R(x, y, 120, 48, '#eefaf3' if v else '#ffe3e3', YESIL if v else KIRMIZI),
          T(x + 60, y + 29, f'{a} ⇔ {b} ≡ {v}', 14, YESIL if v else KIRMIZI)]
S6 = svg(680, 124, g)
assert denk(ancak, lambda p, q: ve(ise(p, q), ise(q, p)))
assert denk(lambda p, q: d(ancak(p, q)), yada)
assert ancak(ancak(0, 0), 1) == 1
assert not denk(lambda p, q: d(ancak(p, q)), lambda p, q: ancak(d(p), d(q)))
assert denk(lambda p, q: ancak(ancak(p, 1), 0), lambda p, q: d(p))
B6 = kutu(6, 'İki Yönlü Koşullu (p ⇔ q)', '“p ancak ve ancak q”, değerler aynıysa 1, farklıysa 0 olur.',
    S6 + formul('p ⇔ q ≡ (p ⇒ q) ∧ (q ⇒ p)', '(p ⇔ q)′ ≡ p ⊻ q'),
    ornek(1, 'p ≡ 0, q ≡ 1, r ≡ 0 ise (p ⇔ r) ⇔ q önermesinin değeri nedir?',
          ['p ⇔ r ≡ 0 ⇔ 0 ≡ 1', '1 ⇔ 1 ≡ 1'], '1'),
    ornek(2, '(p ⇔ 1) ⇔ 0 önermesinin en sade biçimi nedir?',
          ['p ⇔ 1 ≡ p', 'p ⇔ 0 ≡ p′'], 'p′'),
    hata('(p ⇔ q)′ açılımı', 'p′ ⇔ q′', 'p ⊻ q'))

# ================= 7. Totoloji ve çelişki =================
satir = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{ve(a,b)}</td><td class="t1">{ise(ve(a,b),a)}</td>'
                f'<td class="c0">{ve(ve(a,b),d(a))}</td></tr>' for a in (1, 0) for b in (1, 0))
tablo7 = ('<style>.tt .tb td{height:30px;padding:0 24px}.tt .tb th{height:32px;padding:0 18px}'
          '.tt .t1{background:#e4f6ec;color:#12894f;font-weight:700}.tt .c0{background:#ffe9e9;color:#d02a2a;font-weight:700}</style>'
          '<div class="tt"><table class="tb"><tr><th>p</th><th>q</th><th>p ∧ q</th><th>(p ∧ q) ⇒ p<br>totoloji</th>'
          f'<th>(p ∧ q) ∧ p′<br>çelişki</th></tr>{satir}</table></div>')
assert all(ise(ve(a, b), a) == 1 and ve(ve(a, b), d(a)) == 0 for a in B for b in B)
assert all(veya(ise(a, b), ise(b, a)) == 1 for a in B for b in B)
assert all(ve(veya(a, b), ve(d(a), d(b))) == 0 for a in B for b in B)
B7 = kutu(7, 'Totoloji ve Çelişki', 'Her durumda 1 olan bileşik önerme totoloji, her durumda 0 olan çelişkidir.',
    tablo7 + formul('Totoloji ≡ 1', 'Çelişki ≡ 0', '<span>n önerme → 2<sup>n</sup> satır</span>'),
    ornek(1, '(p ⇒ q) ∨ (q ⇒ p) totoloji mi, çelişki mi?',
          ['p′ ∨ q ∨ q′ ∨ p', 'q ∨ q′ ≡ 1'], 'Totoloji'),
    ornek(2, '(p ∨ q) ∧ (p′ ∧ q′) totoloji mi, çelişki mi?',
          ['(p ∨ q) ∧ (p ∨ q)′ ≡ 0'], 'Çelişki'),
    hata('Totoloji için', 'Bir satırın 1 olması yeter', 'Bütün satırlar 1 olmalı'))


# ================= 8. Devreler =================
def anahtar(x, y, ad):
    """x..x+44 arasında şematik anahtar."""
    return (f'<circle cx="{x+6}" cy="{y}" r="3.5" fill="{LACIVERT}"/><circle cx="{x+38}" cy="{y}" r="3.5" fill="{LACIVERT}"/>'
            + L(x + 6, y, x + 34, y - 15, MAVI, 2.6) + T(x + 22, y - 20, ad, 15))

def lamba(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="13" fill="#fff3d6" stroke="{TURUNCU}" stroke-width="2"/>'
            + L(x - 9, y - 9, x + 9, y + 9, TURUNCU, 1.5) + L(x - 9, y + 9, x + 9, y - 9, TURUNCU, 1.5))

g = [L(15, 70, 40, 70), anahtar(40, 70, 'p'), L(78, 70, 130, 70), anahtar(124, 70, 'q'), L(162, 70, 222, 70), lamba(235, 70),
     L(248, 70, 270, 70), L(270, 70, 270, 128), L(270, 128, 15, 128), L(15, 128, 15, 70)]
Sa = svg(285, 140, g)
g = [L(15, 72, 70, 72), L(70, 42, 70, 102), L(70, 42, 108, 42), anahtar(102, 42, 'p'), L(140, 42, 180, 42),
     L(70, 102, 108, 102), anahtar(102, 102, 'q'), L(140, 102, 180, 102), L(180, 42, 180, 102), L(180, 72, 222, 72),
     lamba(235, 72), L(248, 72, 270, 72), L(270, 72, 270, 134), L(270, 134, 15, 134), L(15, 134, 15, 72)]
Sb = svg(285, 140, g)
assert denk(lambda p, q: veya(ve(p, q), d(p)), lambda p, q: veya(d(p), q))
assert denk(lambda p, q: ve(veya(p, d(p)), q), lambda p, q: q)
B8 = kutu(8, 'Mantık Devreleri', 'Seri bağlı anahtarlar “ve”, paralel bağlı anahtarlar “veya” demektir.',
    yanyana((Sa, 'Seri: p ∧ q'), (Sb, 'Paralel: p ∨ q'))
    + formul('kapalı anahtar (akım geçer) → 1', 'açık anahtar → 0'),
    ornek(1, 'p ile q seri bağlıdır; p′ anahtarı bu kola paralel bağlanmıştır. Devrenin en sade karşılığı nedir?',
          ['(p ∧ q) ∨ p′', '(p ∨ p′) ∧ (q ∨ p′)'], 'p′ ∨ q'),
    ornek(2, 'p ile p′ paralel bağlıdır; bu gruba q seri eklenmiştir. Lamba hangi önermeye bağlıdır?',
          ['(p ∨ p′) ∧ q ≡ 1 ∧ q'], 'Yalnız q’ya'),
    hata('Seri bağlı iki anahtar', 'p ∨ q', 'p ∧ q'))


# ================= 9. Niceleyiciler =================
def noktalar(x0, secili, baslik, alt):
    g = [R(x0, 2, 320, 100, '#fff', '#8b96c9', 1.2), T(x0 + 160, 24, baslik, 14)]
    for i in range(6):
        g.append(f'<circle cx="{x0+45+i*46}" cy="52" r="13" fill="{MAVI if i in secili else "#fff"}" stroke="{MAVI}" stroke-width="2"/>')
    g.append(T(x0 + 160, 90, alt, 12, '#333', kalin=400))
    return g
S9 = svg(680, 104, noktalar(8, range(6), '∀x : her x için', 'elemanların tümü sağlar')
         + noktalar(352, (3,), '∃x : bazı x için', 'en az biri sağlar'))
olum = ('<style>.ol .tb td,.ol .tb th{height:24px;padding:0 20px}</style><div class="ol"><table class="tb">'
        '<tr><th>İfade</th><td>∀</td><td>∃</td><td>=</td><td>&gt;</td><td>&lt;</td><td>∧</td></tr>'
        '<tr><th>Olumsuzu</th><td><b>∃</b></td><td><b>∀</b></td><td><b>≠</b></td><td><b>≤</b></td><td><b>≥</b></td><td><b>∨</b></td></tr></table></div>')
assert len([a for a in range(100) if not any(x + 5 == a for x in range(100))]) == 5
assert all((not ise(x > 1, x * x > 1)) == (x > 1 and x * x <= 1) for x in (-2, 0, 1, 1.5, 3))
B9 = kutu(9, 'Niceleyiciler', 'Değişkene değer verilince önerme olan ifade açık önermedir; olumsuzda ∀ ile ∃ yer değiştirir, ifadenin değili alınır.',
    S9 + olum,
    ornek(1, 'a doğal sayı. “∃x ∈ ℕ, x + 5 = a” önermesi yanlış ise a kaç farklı değer alır?',
          ['x = a − 5 doğal sayı olmamalı: a &lt; 5', 'a ∈ {0, 1, 2, 3, 4}'], '5'),
    ornek(2, '“∀x ∈ ℝ, (x &gt; 1 ⇒ x² &gt; 1)” önermesinin olumsuzu nedir?',
          ['∀ → ∃ ve (p ⇒ q)′ ≡ p ∧ q′'], '∃x ∈ ℝ, (x &gt; 1 ∧ x² ≤ 1)'),
    hata('“∃x, p(x)” olumsuzu', '∃x, p′(x)', '∀x, p′(x)'))

# ================= 10. Bulmacalar =================
g = [T(14, 33, 'Verilen', 13, hiza='start'), T(14, 103, 'Karşıt ters', 13, TURUNCU, 'start')]
for y, ad, renk, cz in ((8, ('p', 'q', 'r'), ACIK, MAVI), (78, ('r′', 'q′', 'p′'), '#fff6ea', TURUNCU)):
    for i, a in enumerate(ad):
        x = 150 + i * 200
        g += [R(x, y, 100, 40, renk, cz), T(x + 50, y + 26, a, 16)]
        if i < 2:
            g += [L(x + 106, y + 20, x + 194, y + 20, ok=True), T(x + 150, y + 12, 'ise', 12)]
S10 = svg(680, 124, g)
assert all(ise(p, r) for p, q, r in product(B, repeat=3) if ise(p, q) and ise(q, r))
ic = [s for s in permutations(['çay', 'süt', 'ayran']) if s[1] != 'ayran' and s[2] not in ('çay', 'ayran')]
assert ic == [('ayran', 'çay', 'süt')]
m = [(a, b, c) for a, b, c in product(B, repeat=3) if veya(a, b) and ise(a, c) and ise(b, c)]
assert all(c for a, b, c in m) and {a for a, b, c in m} == {0, 1} and {b for a, b, c in m} == {0, 1}
assert {p for p in B if ise(p, 1)} == {0, 1}
B10 = kutu(10, 'Mantık Bulmacaları', 'Kesin bilgiden başla; gerekirse karşıt tersle geriye git ya da durumları tek tek dene.',
    S10 + formul('(p ⇒ q ve q ⇒ r) doğruysa p ⇒ r doğrudur'),
    ornek(1, 'Ada, Bora, Cem; çay, süt, ayrandan farklı birer içecek alır. Bora ayran almaz; Cem çay da ayran da almaz. Ada ne alır?',
          ['Cem süt alır.', 'Bora’ya çay kalır.'], 'Ayran'),
    ornek(2, 'Toplantıya Arda veya Buse katılacaktır. Arda katılırsa Ceren katılır; Buse katılırsa da Ceren katılır. Kim kesin katılır?',
          ['Arda gelse de Buse gelse de sonuç aynı.'], 'Ceren'),
    hata('p ⇒ q doğru ve q ≡ 1', 'p kesin 1’dir', 'p 1 de 0 da olabilir'))

yaz(D, PID, 'Mantık', 'Mantık – Konu Özeti',
    ['Önerme', 'Bağlaçlar', 'De Morgan', 'Koşullu önermeler', 'Totoloji ve çelişki', 'Mantık devreleri', 'Niceleyiciler',
     'Bulmacalar'],
    '', 'MANTIK', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
