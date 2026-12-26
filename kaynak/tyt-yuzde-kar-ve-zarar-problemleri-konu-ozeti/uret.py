"""Yüzde, Kâr ve Zarar Problemleri – yeni düzen (sayfa başına bir konu). eski.json: önceki sürümden korunan kural, şekil, örnek ve sık hata."""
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
p = lambda x: F(100+x, 100)
assert 240*F(15, 100) == 36 and 125*F(40, 100) == 50 and 40*F(60, 100)*F(25, 100) == 6
assert 500*p(-10) == 450 and F(100-80, 80)*100 == 25 and 400*p(35) == 540
assert 200*p(10)*p(-10) == 198 and 1-p(-20)*p(-25) == F(40, 100) and p(25)*p(-20) == 1
assert 200*p(25) == 250 and 300*p(20) == 360 and F(450)/p(-10)*p(20) == 600
assert 400*p(-15) == 340 and p(40)*p(-10) == p(26) and p(50)*p(-20) == p(20)
assert F(100*p(10)+300*p(30), 400) == p(25) and (p(40)+p(-10))/2 == p(15) and 100*p(-20)+300*p(20) == 400*p(10)
assert 500*p(20) == 600 and 800*p(-5) == 760 and F(200*9)*p(35)/180 == F(27, 2)
assert p(-20)*p(25) == 1 and p(-20)*p(25) == 1 and F(100, 80) == p(25)

S = [
 sayfa(0, '%b demek, bütünü 100 eş parçaya ayırıp b tanesini almak demektir.',
  (('240’ın %15’i kaçtır?', '36'), ('%40’ı 50 olan sayı kaçtır?', '125'),
   ('Bir sınıfın %60’ı kızdır. Kızların %25’i gözlüklüdür ve gözlüklü kız sayısı 6’dır. Sınıf kaç kişidir?', '40')),
  '“64’ün” dediği için bütün 64’tür: 16, 64’ün dörtte biridir.',
  on='<div class="kural" style="font-size:13px;font-weight:400">Önce yüzdenin neyin üzerinden alındığını bul. Tutar verilmemişse 100x seç.</div>'),
 sayfa(1, 'Eski değer %100’dür; %20 eklersen %120 olur, yani 1,20 ile çarparsın.',
  (('500 TL’lik ürüne %10 indirim yapılırsa yeni fiyat kaç TL olur?', '450'), ('Fiyatı 80 TL’den 100 TL’ye çıkan ürüne yüzde kaç zam yapılmıştır?', '25'),
   ('%35 zamdan sonra 540 TL olan ürünün zamdan önceki fiyatı kaç TL’dir?', '400')),
  'Değişim yüzdesinde payda her zaman ilk değerdir.'),
 sayfa(2, 'İkinci yüzde yeni fiyattan hesaplanır; yüzdeler aynı olsa bile tutarları farklıdır.',
  (('200 TL’ye önce %10 zam, sonra %10 indirim yapılırsa fiyat kaç TL olur?', '198'), ('Art arda %20 ve %25 indirim, tek seferde yüzde kaç indirimdir?', '40'),
   ('%25 zam yapılan ürüne yüzde kaç indirim yapılırsa eski fiyata dönülür?', '20')),
  'İkinci %10, kalan %70’in onda biridir: 0,70 · 0,90 = 0,63.'),
 sayfa(3, 'Satıcı parayı alışta ödediği için kazancını ödediği paraya göre ölçer.',
  (('Alışı 200 TL olan ürün %25 kârla kaç TL’ye satılır?', '250'), ('360 TL’ye satılınca %20 kâr edilen ürünün alışı kaç TL’dir?', '300'),
   ('%10 zararla 450 TL’ye satılan ürün %20 kârla kaç TL’ye satılmalıdır?', '600')),
  '320 TL, alışın %80’idir; alışı bulmak için 0,80’e bölersin.'),
 sayfa(4, 'İndirim müşterinin gördüğü etiketten düşer; kâr ise satıcının ödediği paraya göre hesaplanır.',
  (('Etiketi 400 TL olan ürün %15 indirimle kaç TL olur?', '340'), ('Alışın %40 fazlasıyla etiketlenen ürün %10 indirimle satılırsa kâr yüzde kaç olur?', '26'),
   ('%20 indirimle satıldığında %20 kâr kalması için etiket, alışın yüzde kaç fazlası olmalıdır?', '50')),
  '100x → 140x → 84x: satış alışın altında kalır.'),
 sayfa(5, 'Malların alış tutarları farklı olabilir; yüzdeleri değil paraları toplarsın.',
  (('100 TL’lik mal %10, 300 TL’lik mal %30 kârla satılırsa toplam kâr yüzde kaç olur?', '25'),
   ('Alışları eşit iki maldan biri %40 kârla, öteki %10 zararla satılırsa toplam kâr yüzde kaç olur?', '15'),
   (f"Bir malın {k(1, 4)}’ü %20 zararla satılıyor. Toplamda %10 kâr için kalanı yüzde kaç kârla satılmalıdır?", '20')),
  'Zarar, alışı daha pahalı olan maldan geldiği için kârdan büyüktür.'),
 sayfa(6, 'Yüzdenin hangi tutardan alındığı sonucu belirler: çürüyen malın parasını da ödedin, KDV ise KDV’siz fiyata eklenir.',
  (('KDV’siz fiyatı 500 TL olan ürün %20 KDV ile kaç TL olur?', '600'), ('%5 komisyon alınan 800 TL’lik satışta satıcıya kaç TL kalır?', '760'),
   ('Kilosu 9 TL’den alınan 200 kg meyvenin %10’u çürüyor. %35 kâr için kalanın kilosu kaç TL’ye satılmalıdır?', '13,50')),
  '220 TL, KDV’siz fiyatın 1,10 katıdır.'),
 sayfa(7, 'Yüzde hep bir bütünün yüzdesidir; bütün değişince aynı yüzde başka miktar eder.',
  (('%20 azalan bir değer eski hâline dönmek için yüzde kaç artmalıdır?', '25'), ('A, B’den %20 azsa B, A’dan yüzde kaç fazladır?', '25'),
   ('Satış fiyatı üzerinden %20 kâr, alış fiyatı üzerinden yüzde kaç kârdır?', '25')),
  'İndirim zamlı fiyattan alınır: 100 → 150 → 75.', hata_=['%50 zam, ardından %50 indirim', 'eski fiyat', '%25 azalış']),
]
bitir('tyt-yuzde-kar-ve-zarar-problemleri-konu-ozeti', 'Yüzde, Kâr ve Zarar Problemleri',
      ['Yüzde hesabı', 'Kâr ve zarar', 'İndirim', 'Fire ve KDV', 'Sık tuzaklar'], S)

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
