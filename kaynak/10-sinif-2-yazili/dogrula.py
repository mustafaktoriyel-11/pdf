#!/usr/bin/env python3
"""10. Sınıf 1. Dönem 2. Yazılıya Hazırlık Testi - bağımsız doğrulama.
test.html içindeki şıkları ve cevap anahtarını okur; her sorunun doğru şıkkını Python ile hesaplar,
anahtarla karşılaştırır ve diğer dört şıkkın YANLIŞ olduğunu da denetler.
Kullanım: python3 dogrula.py   (sonuç: 30/30)
Soru numaraları: eski taslaktaki 2, 21, 25 çıkarıldı; yerlerine sinüs/kosinüs/sinüslü alan soruları (22-24) girdi.
Eski kontrol fonksiyonları eski numarayla yazılmıştır; YENI->ESKI eşlemesi aşağıdadır."""
import re, os, math, itertools
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(HERE, 'test.html'), encoding='utf-8').read()

# ---- test.html'den soruları ve anahtarı oku ----
bloklar = re.findall(r'<div class="soru"><span class="no">(\d+)</span>(.*?)\n <div class="siklar"[^>]*>(.*?)</div></div>(?=\s*(?:<div class="soru"|<div class="bolum|</div>))', html, re.S)
OPTS = {}
for no, _, sik in bloklar:
    OPTS[int(no)] = [re.sub(r'<[^>]+>', '', t).strip() for t in re.findall(r'<div class="sik"><b>[A-E]\)</b> (.*?)(?:</div>|$)', sik, re.S)]
assert sorted(OPTS) == list(range(1, 31)) and all(len(v) == 5 for v in OPTS.values()), 'şık ayrıştırma hatası'
anahtar_html = html[html.index('<table class="anahtar">'):html.index('<div class="cozumler">')]
rows = re.findall(r'<tr>(.*?)</tr>', anahtar_html, re.S)
KEY = {}
for h, v in zip(rows[0::2], rows[1::2]):
    ns = re.findall(r'<th>(\d+)</th>', h)
    ks = re.findall(r'<td>([A-E])</td>', v)
    KEY.update({int(n): k for n, k in zip(ns, ks)})
assert len(KEY) == 30

def num(s):
    s = s.replace('−', '-').replace('%', '').replace(',', '.').strip()
    return Fraction(s)

def ndiv(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)

def lcm(*a):
    r = 1
    for x in a:
        r = r * x // math.gcd(r, x)
    return r

CHECK = {}
def chk(n):
    def deco(f):
        CHECK[n] = f
        return f
    return deco

@chk(1)
def _(o): return [num(s) == ndiv(180) for s in o]                      # 180 = 2^2*3^2*5 -> 18

@chk(2)
def _(o): return [ndiv(8 * 3 ** int(s)) == 20 for s in o]

@chk(3)
def _(o):
    cift = sum(1 for d in range(1, 73) if 72 % d == 0 and d % 2 == 0)
    return [int(s) == cift for s in o]

@chk(4)
def _(o): return [math.gcd(24, int(s)) == 6 and lcm(24, int(s)) == 120 for s in o]

@chk(5)
def _(o): return [int(s) == lcm(18, 24, 30) for s in o]

@chk(6)
def _(o):
    top = sum(a for a in range(10) if int('34%d2' % a) % 3 == 0)
    return [int(s) == top for s in o]

@chk(7)
def _(o): return [int('6%s384' % s) % 11 == 0 for s in o]

@chk(8)
def _(o):
    mn = min(n for n in range(1, 1000) if n % 6 == 5 and n % 8 == 7)
    return [int(s) == mn for s in o]

@chk(9)
def _(o):
    k = sum(1 for g in range(2, 121) if 120 % g == 0 and 120 // g >= 2)
    return [int(s) == k for s in o]

@chk(10)
def _(o):
    g = math.gcd(180, 252)
    return [int(s) == (180 // g) * (252 // g) for s in o]

@chk(11)
def _(o):
    t = 7 * 60 + 30 + lcm(20, 30, 45)
    hh = '%02d:%02d' % (t // 60, t % 60)
    return [s == hh for s in o]

@chk(12)
def _(o):
    kodlar = [int('6%d3%d' % (a, b)) for a in range(10) for b in range(10) if int('6%d3%d' % (a, b)) % 5 == 0 and int('6%d3%d' % (a, b)) % 9 == 0]
    assert sorted(kodlar) == [6030, 6435, 6930]
    return [int(s) == max(kodlar) for s in o]

@chk(13)
def _(o):
    A = {'1', '2', '3'}
    r = []
    for s in o:
        pairs = re.findall(r'\((\d), ([abc])\)', s)
        # fonksiyon: A'nın her elemanı tam bir kez
        r.append(all(sum(1 for x, y in pairs if x == a) == 1 for a in A))
    return r

@chk(14)
def _(o):
    f = lambda x: x * x - 2 * x
    img = {f(x) for x in (-1, 0, 1, 2)}
    return [{int(v.replace('−', '-')) for v in re.findall(r'−?\d+', s)} == img for s in o]

def parse_f(s):
    e = s.split('=', 1)[1].strip().replace('−', '-').replace('|x|', 'abs(x)')
    for a, b in (('²', '**2'), ('³', '**3'), ('⁴', '**4')):
        e = e.replace(a, b)
    e = re.sub(r'(\d)x', r'\1*x', e)
    return lambda x: eval(e, {'abs': abs, 'x': x})

@chk(15)
def _(o):
    r = []
    for s in o:
        f = parse_f(s)
        xs = [Fraction(k, 2) for k in range(-20, 21)]
        r.append(len({f(x) for x in xs}) == len(xs))  # bire bir mi (örnek tarama; hepsi için sonuç belirgin)
    return r

@chk(16)
def _(o):
    r = []
    for s in o:
        f = parse_f(s)
        r.append(all(f(-x) == -f(x) for x in range(-6, 7)))
    return r

def pl(pts, x):
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        if x1 <= x <= x2:
            return Fraction(y1) + Fraction(y2 - y1, x2 - x1) * (x - x1)

P17 = [(-3, 1), (-1, -2), (2, 4), (5, 0)]       # gen_test.py'deki grafik noktalarıyla aynı
P18 = [(-2, 1), (0, -3), (3, 2), (6, 5)]
P19 = [(0, 0), (2, 30), (4, 30), (6, 50), (8, 0)]

@chk(17)
def _(o):
    ys = [y for _, y in P17]       # parçalı doğrusal: uç değerler köşelerde
    return [num(s) == max(ys) + min(ys) for s in o]

@chk(18)
def _(o):
    ys = [y for _, y in P18]
    lo, hi = min(ys), max(ys)       # sürekli -> görüntü kapalı aralık [lo, hi]
    r = []
    for s in o:
        m = re.match(r'([\[\(])(−?\d+), (−?\d+)([\]\)])', s)
        a, b = int(m.group(2).replace('−', '-')), int(m.group(3).replace('−', '-'))
        r.append(m.group(1) == '[' and m.group(4) == ']' and (a, b) == (lo, hi))
    return r

@chk(19)
def _(o):
    h = lambda t: pl(P19, t)
    ts = [Fraction(k, 60) for k in range(0, 8 * 60 + 1)]
    inj = len({h(t) for t in ts}) == len(ts)
    mx = max(h(t) for t in ts)
    sol30 = [t for t in ts if h(t) == 30]
    # h(t)=25: kesişim sayısı (düz olmayan parçalarda)
    cr = 0
    for (x1, y1), (x2, y2) in zip(P19, P19[1:]):
        if y1 != y2 and min(y1, y2) <= 25 <= max(y1, y2):
            cr += 1
    img = (min(h(t) for t in ts), mx)
    truth = [inj, mx == 30, len(sol30) == 1, cr == 2, img == (0, 8)]
    # şık metinleri beklenen sırada mı
    exp = ['bire bir', 'en büyük yükseklik 30', 'yalnızca bir', 'iki farklı', '[0, 8]']
    assert all(e in s for e, s in zip(exp, o))
    return truth

@chk(20)
def _(o):
    f = lambda x: 9 - x * x
    xs = [Fraction(k, 4) for k in range(-12, 13)]
    inj = len({f(x) for x in xs}) == len(xs)
    odd = all(f(-x) == -f(x) for x in xs)
    even = all(f(-x) == f(x) for x in xs)
    img = (min(f(x) for x in xs), max(f(x) for x in xs))
    exp = ['bire bir', 'tek fonksiyon', '[−3, 3]', 'en küçük değeri 9', 'çift fonksiyondur']
    assert all(e in s for e, s in zip(exp, o))
    return [inj, odd, img == (-3, 3), img[0] == 9, even and img[1] == 9]

@chk(21)
def _(o):
    ch = round((Fraction(3, 2) * Fraction(4, 5) - 1) * 100)
    def val(s):
        if 'Değişmez' in s: return 0
        v = int(re.search(r'%(\d+)', s).group(1))
        return v if 'artar' in s else -v
    return [val(s) == ch for s in o]

@chk(22)
def _(o): return [num(s) == Fraction(75 * 2, 5) for s in o]

@chk(23)
def _(o):
    (x1, y1), (x2, y2), (x3, y3) = (1, 1), (7, 3), (3, 5)     # gen_test.py'deki kareli zemin noktaları
    a = Fraction(abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)), 2)
    return [num(s) == a for s in o]

@chk(24)
def _(o): return [num(s) == 2 * Fraction(15 * 8, 2) for s in o]

@chk(25)
def _(o):
    alan = Fraction(12 * 9, 2)
    return [num(s) == alan * 2 / 18 for s in o]

@chk(26)
def _(o): return [num(s) == Fraction(18, 18 + 12) * 100 for s in o]

@chk(27)
def _(o):
    kiz, erk = Fraction(24, 40), Fraction(36, 60)
    exp = ['gözlenmez', 'erkek sayısı (36)', 'çoğu kızdır', 'eşit olmadığından', 'cinsiyetini belirler']
    assert all(e in s for e, s in zip(exp, o))
    return [kiz == erk,                      # A: oranlar eşit -> ilişki gözlenmez
            False,                           # B: sayı karşılaştırması; oranlar eşit olduğundan 'daha yatkın' denemez
            16 > 24,                         # C: dinlemeyen kız 16, erkek 24 -> çoğu kız değil
            kiz != erk,                      # D: ilişki yalnız oran farkından çıkar; oranlar eşit
            False]                           # E: mantıksız (nedensellik tersine çevrilmiş)

@chk(28)
def _(o):
    # Kavramsal: kentin tamamını temsil eden, yanlılığı en az örneklem = farklı mahallelerden RASTGELE seçim.
    # A: ilgili kişiler (mağaza önü), B: kulüp üyeleri, D: gönüllü katılım, E: tek meslek grubu -> hepsi seçim yanlılığı.
    exp = ['mağazalarının', 'kulübünün', 'rastgele', 'gönüllü', 'çalışanlarına']
    assert all(e in s for e, s in zip(exp, o))
    return [False, False, True, False, False]

@chk(29)
def _(o):
    kul, kulmaz = Fraction(70, 100), Fraction(50, 100)
    yuksek_toplam = 70 + 50
    exp = ['yükseltir', 'hepsi düşük', 'tamamı', 'kanıtlamaz', 'hiçbir ilişki']
    assert all(e in s for e, s in zip(exp, o))
    return [False,                           # A: nedensellik; gözlemsel tablo kanıtlamaz
            kulmaz == 0,                     # B: kullanmayanların %50'si yüksek not almış
            70 == yuksek_toplam,             # C: 120 yüksek notlunun yalnız 70'i kullanıyor
            kul > kulmaz,                    # D: oran farkı var (ilişki olabilir) ama neden-sonuç kanıtı yok
            kul == kulmaz]                   # E: oranlar farklı -> 'hiçbir ilişki yok' yanlış

@chk(30)
def _(o):
    # Kavramsal: neden-sonuç için rastgele atamalı kontrollü deney (E). A,C,D gözlemsel; B kontrol grubu yok.
    exp = ['daha fazla öğrenciye', '10 öğrencinin', 'kendilerinin seçmesine', 'Yalnızca uyku süresi uzun', 'rastgele iki gruba']
    assert all(e in s for e, s in zip(exp, o))
    return [False, False, False, False, True]

def kok(s):
    """'6√2', '3√6', '√89', '13' gibi metni sayıya çevirir."""
    s = s.strip()
    m = re.fullmatch(r'(\d*)√(\d+)', s)
    if m:
        return (int(m.group(1)) if m.group(1) else 1) * math.sqrt(int(m.group(2)))
    return float(s)

@chk('S22')
def _(o):
    # B=60, C=45, |AC|=6√3 (B karşısı) -> |AB| = |AC| sin45 / sin60 (sinüs teoremi)
    x = 6 * math.sqrt(3) * math.sin(math.radians(45)) / math.sin(math.radians(60))
    return [abs(kok(s) - x) < 1e-9 for s in o]

@chk('S23')
def _(o):
    # |AB|=5, |AC|=8, A=60 -> x^2 = 25 + 64 - 2*5*8*cos60 = 49
    x = math.sqrt(5**2 + 8**2 - 2 * 5 * 8 * math.cos(math.radians(60)))
    return [abs(kok(s) - x) < 1e-9 for s in o]

@chk('S24')
def _(o):
    # A = 1/2 * 10 * 8 * sin150 = 20
    a = 0.5 * 10 * 8 * math.sin(math.radians(150))
    return [abs(kok(s) - a) < 1e-9 for s in o]

# YENI numara -> kontrol anahtarı (eski numara ya da yeni sinüs/kosinüs soruları)
ESKI = [1] + list(range(3, 13)) + list(range(13, 21)) + [22, 23, 'S22', 'S23', 'S24', 24] + list(range(26, 31))
assert len(ESKI) == 30
MAP = {i + 1: k for i, k in enumerate(ESKI)}

ok = 0
for n in range(1, 31):
    truth = CHECK[MAP[n]](OPTS[n])
    assert len(truth) == 5, n
    assert sum(1 for t in truth if t) == 1, f'Soru {n}: tam bir doğru şık olmalı, hesap: {truth}'
    hesap = 'ABCDE'[truth.index(True)]
    assert hesap == KEY[n], f'Soru {n}: anahtar {KEY[n]}, hesap {hesap}'
    ok += 1
anahtar = ''.join(KEY[n] for n in range(1, 31))
assert all(4 <= anahtar.count(c) <= 8 for c in 'ABCDE'), 'dağılım'
assert not re.search(r'(.)\1\1', anahtar), 'ardışık 3 aynı harf'
print('Anahtar:', anahtar, {c: anahtar.count(c) for c in 'ABCDE'})
print(f'{ok}/30')
