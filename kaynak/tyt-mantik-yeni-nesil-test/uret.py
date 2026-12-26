"""TYT Mantık testi (30 soru)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from tyt_yardim import *

T = TYT('tyt-mantik-yeni-nesil-test', 'Mantık',
        ['Önerme', 'Bağlaçlar', 'Koşullu ve iki yönlü koşullu', 'Denklikler', 'Niceleyiciler', 'Elektrik devreleri'], 13)
P = list(product([0, 1], repeat=2)); P3 = list(product([0, 1], repeat=3))
imp = lambda a, b: int((not a) or b)
def tt(f, n=2): return tuple(int(bool(f(*v))) for v in (P if n == 2 else P3))
def denk(metin, f, secenekler, dogru, cozum, sekil='', sor=''):
    """secenekler: (yazı, fonksiyon); yalnız dogru olan f'ye denk olmalı."""
    esit = [y for y, g in secenekler if tt(g) == tt(f)]
    assert esit == [dogru], (dogru, esit)
    T.m(metin, dogru, [y for y, _ in secenekler if y != dogru], cozum, sekil, sor)

def devre(*bloklar):
    """Seri bağlı bloklar; her blok paralel anahtar adları listesi. Sonunda lamba."""
    c = Cizim(304, 96)
    x = 14
    c.cizgi(14, 48, 14, 88, KOYU); c.cizgi(14, 88, 290, 88, KOYU); c.cizgi(290, 48, 290, 88, KOYU)
    for k in bloklar:
        ys = [48] if len(k) == 1 else [24, 72]
        c.cizgi(x, 48, x + 16, 48, KOYU)
        if len(k) > 1:
            c.cizgi(x + 16, 24, x + 16, 72, KOYU); c.cizgi(x + 80, 24, x + 80, 72, KOYU)
        for ad, y in zip(k, ys):
            c.cizgi(x + 16, y, x + 34, y, KOYU); c.cizgi(x + 34, y, x + 60, y - 13, MAVI, 2.4); c.cizgi(x + 62, y, x + 80, y, KOYU)
            c.daire(x + 34, y, 2.5, KOYU, KOYU); c.daire(x + 62, y, 2.5, KOYU, KOYU)
            c.yazi(x + 48, y - 14, ad)
        x += 80
    c.cizgi(x, 48, 254, 48, KOYU); c.daire(266, 48, 12, '#fff7c2'); c.cizgi(258, 40, 274, 56); c.cizgi(274, 40, 258, 56)
    c.cizgi(278, 48, 290, 48, KOYU)
    return c.svg()

T.m('Aşağıdakilerden hangisi bir önermedir?', '7 bir çift sayıdır.',
    ['Kapıyı kapatır mısın?', 'Lütfen sessiz olun.', 'Ne güzel bir gün!', 'Umarım sınav kolay olur.'], 'Doğru ya da yanlış olduğu kesin olan ifade önermedir (bu önerme yanlıştır).')
d = [tt(lambda p, q: (p and q))]
T.n('p: “5 asal sayıdır.”, q: “−3 > −2”, r: “Bir hafta 7 gündür.” önermeleri veriliyor.',
    2, 'p ≡ 1, q ≡ 0, r ≡ 1 → 2 tanesi doğrudur.', sor='Buna göre bu önermelerden kaç tanesi doğrudur?', alt_sinir=0)
T.n('p, q, r, s ve t farklı beş önermedir.', 2**5, 'Doğruluk tablosunda 2⁵ = 32 satır vardır.', sor='Bu önermelerin doğruluk tablosu kaç satırlıdır?', adim=8, aday=[10, 16, 25, 64])
v = [(p, q, r) for p, q, r in P3 if (p or q) == 0 and (q or r) == 1]
assert v == [(0, 0, 1)]
T.m('(p ∨ q) ≡ 0 ve (q ∨ r) ≡ 1 olduğuna göre p, q ve r’nin doğruluk değerleri sırasıyla hangisidir?', '0, 0, 1',
    ['0, 1, 0', '1, 0, 1', '0, 0, 0', '1, 1, 0'], 'p ≡ q ≡ 0 olmalı; o hâlde r ≡ 1.')
T.o(('p ≡ 1 ve q ≡ 0 olduğuna göre', 'p ∧ q ≡ 1', 'p ∨ q ≡ 1', 'p ⊻ q ≡ 1'), {i for i, x in enumerate([1 and 0, 1 or 0, 1 ^ 0], 1) if x}, 'p ∧ q ≡ 0; diğer ikisi 1’dir.', sor='eşitliklerinden hangileri doğrudur?')
T.s('Aşağıdaki tabloda p ve q’ya bağlı bir bileşik önermenin değerleri verilmiştir.',
    ['p ∧ q', 'p ∨ q', 'p ⊻ q', 'p ⇒ q', 'p ⇔ q'], 'p ⊻ q', 'Değerler farklıyken 1: “ya da” bağlacı.',
    tablo(['p', 1, 1, 0, 0], ['q', 1, 0, 1, 0], ['?', 0, 1, 1, 0]), '“?” yerine yazılabilecek önerme hangisidir?')
T.m('Aşağıdaki elektrik devresinde anahtar kapalıyken ilgili önerme 1’dir. Lambanın yanmasını ifade eden bileşik önerme hangisidir?',
    'p ∧ (q ∨ r)', ['p ∨ (q ∧ r)', '(p ∧ q) ∨ r', 'p ∧ q ∧ r', '(p ∨ q) ∧ r'], 'p seri, q ile r paraleldir.', devre(['p'], ['q', 'r']))
n = sum(1 for p, q, r in P3 if (p or q) and r)
T.n('Aşağıdaki devrede her anahtar açık veya kapalı olabilmektedir.', n, f'(p ∨ q) ∧ r: 3 · 1 = {n} durum.', devre(['p', 'q'], ['r']),
    'Buna göre anahtarların kaç farklı durumunda lamba yanar?')
denk('Aşağıdaki devrede lambanın yanmasını ifade eden önermenin en sade hâli hangisidir?', lambda p, q: p and (p or q),
     [('p', lambda p, q: p), ('q', lambda p, q: q), ('p ∧ q', lambda p, q: p and q), ('p ∨ q', lambda p, q: p or q), ('1', lambda p, q: 1)],
     'p', 'p ∧ (p ∨ q) ≡ p (yutma).', devre(['p'], ['p', 'q']))
denk('(p ⊻ p) ∨ q önermesinin dengi hangisidir?', lambda p, q: (p != p) or q,
     [('q', lambda p, q: q), ('p', lambda p, q: p), ('p ∨ q', lambda p, q: p or q), ('1', lambda p, q: 1), ('0', lambda p, q: 0)], 'q', 'p ⊻ p ≡ 0 → 0 ∨ q ≡ q.')
assert imp(imp(0, 1), 0) == 0 and (0 == 1) == 0
T.m('p ≡ 0 ve q ≡ 1 olduğuna göre aşağıdaki önermelerden hangisinin doğruluk değeri 1’dir?', 'p ⇒ q',
    ['q ⇒ p', 'p ⇔ q', 'p ∧ q', '(p ⇒ q) ⇒ p'], '0 ⇒ 1 ≡ 1.')
# koşullu
denk('p ⇒ q önermesinin dengi aşağıdakilerden hangisidir?', imp,
     [('p′ ∨ q', lambda p, q: (not p) or q), ('p ∨ q′', lambda p, q: p or not q), ('p′ ∧ q', lambda p, q: (not p) and q),
      ('p ∧ q′', lambda p, q: p and not q), ('p′ ∨ q′', lambda p, q: not (p and q))], 'p′ ∨ q', 'p ⇒ q ≡ p′ ∨ q.')
assert [(p, q) for p, q in P if not imp(p, q)] == [(1, 0)]
T.m('“Ödevini yaparsan teneffüse erken çıkarsın.” diyen öğretmen hangi durumda sözünü tutmamış olur?', 'Ödev yapıldı, erken çıkılmadı.',
    ['Ödev yapıldı, erken çıkıldı.', 'Ödev yapılmadı, erken çıkıldı.', 'Ödev yapılmadı, erken çıkılmadı.', 'Hiçbir durumda'], 'Koşullu yalnız 1 ⇒ 0 iken yanlıştır.')
denk('(p ⇒ q)′ önermesinin dengi hangisidir?', lambda p, q: not imp(p, q),
     [('p ∧ q′', lambda p, q: p and not q), ('p′ ∧ q', lambda p, q: q and not p), ('p′ ∨ q', imp), ('p′ ⇒ q′', lambda p, q: imp(not p, not q)), ('p ∨ q′', lambda p, q: p or not q)],
     'p ∧ q′', '(p′ ∨ q)′ ≡ p ∧ q′.')
denk('“Biletin yoksa içeri giremezsin.” önermesine denk olan hangisidir?', lambda b, g: imp(not b, not g),
     [('İçeri girebiliyorsan biletin vardır.', lambda b, g: imp(g, b)), ('Biletin varsa içeri girersin.', imp),
      ('İçeri giremiyorsan biletin yoktur.', lambda b, g: imp(not g, not b)), ('Biletin varsa içeri giremezsin.', lambda b, g: imp(b, not g)),
      ('Biletin yoktur ve içeri girersin.', lambda b, g: (not b) and g)], 'İçeri girebiliyorsan biletin vardır.', 'Karşıt tersi alınır.')
T.s('p ⇒ q önermesinin karşıtı, tersi ve karşıt tersi için aşağıdaki şemada “?” yerine ne yazılmalıdır?',
    ['q ⇒ p', 'p′ ⇒ q′', 'q′ ⇒ p′', 'q′ ⇒ p', 'p ∧ q′'], 'q′ ⇒ p′', 'Karşıt ters: q′ ⇒ p′.',
    tablo(['Koşullu', 'p ⇒ q'], ['Karşıtı', 'q ⇒ p'], ['Tersi', 'p′ ⇒ q′'], ['Karşıt tersi', '?']))
assert [(p, q, r) for p, q, r in P3 if not imp(p and q, r)] == [(1, 1, 0)]
T.n('(p ∧ q) ⇒ r önermesi yanlıştır. p, q, r’nin doğruluk değerleri 1 veya 0’dır.', 2, 'p = 1, q = 1, r = 0 → toplam 2.', sor='Buna göre p + q + r toplamı kaçtır?', alt_sinir=0)
assert [(p, q) for p, q in P if (p or q) and not imp(q, p) == 0 or False] is not None
v = [(p, q, r) for p, q, r in P3 if imp(p, q or r) == 0]
assert v == [(1, 0, 0)]
T.o(('p ⇒ (q ∨ r) önermesi yanlıştır. Buna göre', 'p ≡ 1', 'q ≡ 1', 'r ≡ 0'), {1, 3}, 'p ≡ 1, q ≡ 0, r ≡ 0.', sor='ifadelerinden hangileri doğrudur?')
T.o(('p herhangi bir önerme olmak üzere', 'p ∧ p′ ≡ 0', 'p ∨ p′ ≡ 1', 'p ⇒ p ≡ 0'), {1, 2}, 'p ⇒ p her zaman 1’dir.', sor='denkliklerinden hangileri doğrudur?')
denk('p ⇔ q önermesinin dengi hangisidir?', lambda p, q: p == q,
     [('(p ⇒ q) ∧ (q ⇒ p)', lambda p, q: imp(p, q) and imp(q, p)), ('(p ⇒ q) ∨ (q ⇒ p)', lambda p, q: 1), ('p ⊻ q', lambda p, q: p != q),
      ('p ∧ q', lambda p, q: p and q), ('p′ ∨ q', imp)], '(p ⇒ q) ∧ (q ⇒ p)', 'Çift yönlü koşulun tanımı.')
denk('(p ∨ q)′ ∨ (p′ ∧ q) önermesinin en sade hâli hangisidir?', lambda p, q: (not (p or q)) or ((not p) and q),
     [('p′', lambda p, q: not p), ('q′', lambda p, q: not q), ('p', lambda p, q: p), ('q', lambda p, q: q), ('0', lambda p, q: 0)],
     'p′', '(p′ ∧ q′) ∨ (p′ ∧ q) ≡ p′ ∧ (q′ ∨ q) ≡ p′.')
denk('p ∨ (p′ ∧ q) önermesinin dengi hangisidir?', lambda p, q: p or ((not p) and q),
     [('p ∨ q', lambda p, q: p or q), ('p ∧ q', lambda p, q: p and q), ('p', lambda p, q: p), ('q', lambda p, q: q), ('1', lambda p, q: 1)],
     'p ∨ q', 'Dağılma: (p ∨ p′) ∧ (p ∨ q) ≡ p ∨ q.')
denk('“Hava yağmurlu değil veya şemsiyem yanımda.” önermesinin olumsuzu hangisidir? (p: Hava yağmurlu, q: Şemsiyem yanımda)',
     lambda p, q: not ((not p) or q),
     [('p ∧ q′', lambda p, q: p and not q), ('p′ ∧ q', lambda p, q: q and not p), ('p ∨ q′', lambda p, q: p or not q), ('p′ ∨ q′', lambda p, q: not (p and q)), ('p ∧ q', lambda p, q: p and q)],
     'p ∧ q′', 'De Morgan: (p′ ∨ q)′ ≡ p ∧ q′.')
# niceleyici
T.m('“Her öğrenci sınavı geçti.” önermesinin olumsuzu hangisidir?', 'Bazı öğrenciler sınavı geçemedi.',
    ['Hiçbir öğrenci sınavı geçemedi.', 'Her öğrenci sınavdan kaldı.', 'Bazı öğrenciler sınavı geçti.', 'Sınavı geçen öğrenci yoktur.'], '∀ yerine ∃ gelir, yargı olumsuzlanır.')
T.m('“∃x ∈ ℝ, x² + 1 ≤ 0” önermesinin olumsuzu hangisidir?', '∀x ∈ ℝ, x² + 1 > 0',
    ['∀x ∈ ℝ, x² + 1 ≤ 0', '∃x ∈ ℝ, x² + 1 > 0', '∀x ∈ ℝ, x² + 1 ≥ 0', '∃x ∈ ℝ, x² + 1 ≥ 0'], '∃ → ∀, ≤ → >.')
S = [-2, -1, 0, 1, 2]
d = {i for i, x in enumerate([all(a*a >= 0 for a in S), any(a + 2 == 0 for a in S), all(a*a > a for a in S)], 1) if x}
T.o(('A = {−2, −1, 0, 1, 2} kümesi veriliyor.', '∀x ∈ A, x² ≥ 0', '∃x ∈ A, x + 2 = 0', '∀x ∈ A, x² > x'), d, 'III, x = 0 için yanlıştır.', sor='önermelerinden hangileri doğrudur?')
boy = {'Ali': (15, 172), 'Can': (16, 168), 'Ece': (15, 160), 'Su': (17, 175), 'Efe': (16, 181)}
d = {i for i, x in enumerate([all(y >= 15 for y, b in boy.values()), any(b > 180 for y, b in boy.values()), all(b > 165 for y, b in boy.values())], 1) if x}
T.o(('Beş öğrencinin yaş ve boyları tabloda verilmiştir. x bu öğrencilerden biridir.'
     + tablo(['Öğrenci'] + list(boy), ['Yaş'] + [v[0] for v in boy.values()], ['Boy'] + [v[1] for v in boy.values()]),
     '∀x, x’in yaşı ≥ 15', '∃x, x’in boyu > 180', '∀x, x’in boyu > 165'), d, 'Ece’nin boyu 160 olduğundan III yanlıştır.', sor='önermelerinden hangileri doğrudur?')
# akıl yürütme
kisi = ['Ali', 'Can', 'Ece']
kim = [k for k in kisi if [k == 'Can', k != 'Can', k != 'Ece'].count(True) == 1]
assert kim == ['Ece']
T.s('Vazoyu üç kardeşten yalnız biri kırmıştır ve yalnız biri doğru söylemektedir. Ali: “Vazoyu Can kırdı.” Can: “Ben kırmadım.” Ece: “Ben kırmadım.”',
    ['Ali', 'Can', 'Ece', 'Ali ya da Can', 'Belirlenemez'], 'Ece', 'Ece kırdıysa yalnız Can doğru söyler.', sor='Buna göre vazoyu kim kırmıştır?')
kutu = [k for k in (1, 2, 3) if [k == 1, k != 2, k != 1].count(True) == 1]
assert kutu == [2]
c = Cizim(304, 64)
for i, m in enumerate(['Ödül burada.', 'Ödül burada değil.', 'Ödül 1’de değil.']):
    c.dik(4 + 101*i, 4, 95, 56, DOLGU, LACIVERT, 1.6, 6); c.yazi(51.5 + 101*i, 22, f'Kutu {i+1}', 12); c.yazi(51.5 + 101*i, 45, m, 8.5, KOYU)
T.s('Ödül üç kutudan birindedir. Kutuların üzerindeki yazılardan yalnız biri doğrudur.', ['Yalnız 1’de', 'Yalnız 2’de', 'Yalnız 3’te', '1 ya da 3’te', 'Belirlenemez'],
    'Yalnız 2’de', 'Ödül 2’deyse yalnız 3. yazı doğrudur.', c.svg(), 'Buna göre ödül hangi kutudadır?')
T.m('Bir müzede “öğrenci veya 65 yaş üstü” olanlar indirimli bilet alır. Aşağıdakilerden hangisi indirimli bilet alamaz?', '40 yaşında, öğrenci olmayan',
    ['20 yaşında öğrenci', '70 yaşında, öğrenci olmayan', '68 yaşında öğrenci', '30 yaşında öğrenci'], '“Veya” için en az bir koşul gerekir.')
T.yaz(D)
