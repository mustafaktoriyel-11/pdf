"""AYT ve TYT Matematik testleri ortak şablonu (TYT için Test(..., sinav='TYT')) (mavi tema, iki sütun, sayfada yaklaşık 6 soru).

Kullanım (kaynak/<ID>/uret.py):

    import os, sys
    D = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
    from ayt_test import *

    T = Test('ayt-turev-1-yeni-nesil-test', 'Türev 1', ['Türevin tanımı', 'Anlık değişim hızı', ...], sure=50)

    T.soru('s(t) = t³ − 2t² ... Buna göre ... kaçtır?',          # soru metni (HTML; paragraflar için <p>…</p>)
           [('5', 5), ('7', 7), ('9', 9), ('10', 10), ('13', 13)],  # 5 şık: (görünen yazı, değer)
           dogru=v(2),                                             # HESAPLANAN doğru değer: tek şık buna eşit olmalı
           cozum="s′(t) = 3t² − 4t + 5 → s′(2) = 9.",               # kısa çözüm (1–2 satır)
           sekil=g.svg(),                                          # isteğe bağlı: metinden sonra gelen şekil/tablo
           sor='Buna göre … kaçtır?')                              # isteğe bağlı: şekilden SONRA gelen soru cümlesi

    T.yaz(D)        # test.html yazar; denetimler burada. Sonra: python3 ../bas.py test.html cikti.pdf

Kavram sorularında değer yerine True/False ver ve dogru=True yaz; True/False kodda HESAPLANMALI
(ör. ('I ve II', {1, 2} == dogru_oncul_kumesi)). Kayan noktalı değerler yakınlıkla karşılaştırılır.
"""
import re
from sinir import ust_alt, metin as sinir_metin
import math, os, re
from collections import Counter

from ayt_ozet import (Graf, kesir, kok, lim, parcali, turev, yakin, yanyana,
                      MAVI, LACIVERT, TURUNCU, KIRMIZI, YESIL, GRI)

HARF = 'ABCDE'
KOYU = '#222'
DOLGU = '#dfe5ff'
ACIK = '#eef1ff'


def us(a, n):
    """aⁿ (HTML)."""
    return f'{a}<sup>{str(n).replace("-", "−")}</sup>'


def alt(a, n):
    return f'{a}<sub>{n}</sub>'


def integral(a='', b='', ic=''):
    """∫ₐᵇ ic (HTML). Sınırsız: integral(ic='x² dx')."""
    if str(a) != '' or str(b) != '': return (f'<span style="white-space:nowrap">{ust_alt("∫", a, b)} {ic}</span>' if ic and len(re.sub('<[^>]+>', '', ic)) < 26 else f'{ust_alt("∫", a, b)} {ic}')
    return f'<span class="int">∫</span> {ic}'


def toplam(alt_, ust_, ic=''):
    return f'<span class="sig"><span>{ust_}</span><span class="s">Σ</span><span>{alt_}</span></span> {ic}'


def onculler(*p):
    """onculler('…', '…', '…') -> I, II, III listesi."""
    return '<div class="onc">' + ''.join(f'<div><b>{r}.</b><span>{m}</span></div>'
                                         for r, m in zip(('I', 'II', 'III', 'IV'), p)) + '</div>'


def tablo(*satirlar):
    """tablo(['x', '1', '2'], ['f(x)', '3', '5']) — her satırın ilk hücresi başlıktır."""
    return ('<table class="vt">' + ''.join(
        '<tr><th>' + str(s[0]) + '</th>' + ''.join(f'<td>{h}</td>' for h in s[1:]) + '</tr>' for s in satirlar)
        + '</table>')


class Cizim:
    """Serbest ölçekli şekil (piksel koordinatı, y aşağı). En fazla 320 px genişlik."""

    def __init__(self, w, h):
        assert w <= 320, 'şekil sütuna sığmaz (en fazla 320 px)'
        self.w, self.h, self.g = w, h, []

    def cizgi(self, a, b, c, d, renk=LACIVERT, k=1.6, kesik=False):
        ek = ' stroke-dasharray="5 4"' if kesik else ''
        self.g.append(f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{k}"{ek}/>')

    def yazi(self, x, y, m, boy=13, renk=LACIVERT, hiza='middle'):
        self.g.append(f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
                      f'font-weight="700" fill="{renk}">{m}</text>')

    def cokgen(self, noktalar, dolgu=DOLGU, renk=LACIVERT, k=1.6):
        p = ' '.join(f'{x:g},{y:g}' for x, y in noktalar)
        self.g.append(f'<polygon points="{p}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}" stroke-linejoin="round"/>')

    def dik(self, x, y, w, h, dolgu=DOLGU, renk=LACIVERT, k=1.6, rx=0):
        self.g.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
                      f'stroke="{renk}" stroke-width="{k}"/>')

    def daire(self, x, y, r, dolgu='none', renk=LACIVERT, k=1.6):
        self.g.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>')

    def yol(self, d, dolgu='none', renk=LACIVERT, k=1.6):
        self.g.append(f'<path d="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>')

    def svg(self):
        return (f'<svg class="graf" viewBox="0 0 {self.w:g} {self.h:g}" width="{self.w:g}" height="{self.h:g}">'
                + ''.join(self.g) + '</svg>')


def _esit(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        return isinstance(a, bool) and isinstance(b, bool) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
    if isinstance(a, (tuple, list)) and isinstance(b, (tuple, list)):
        return len(a) == len(b) and all(_esit(x, y) for x, y in zip(a, b))
    try:
        if isinstance(a, float) or isinstance(b, float):
            return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-9)
        return bool(a == b)
    except TypeError:
        return False


class Test:
    def __init__(self, pid, konu, altlar, sure, bolum=None, sinav='AYT'):
        assert sinav in ('AYT', 'TYT')
        self.sinav = sinav
        self.pid, self.konu, self.altlar, self.sure = pid, konu, list(altlar), sure
        self.bolum = bolum or konu.replace('i', 'İ').replace('ı', 'I').upper()
        self.S = []

    def soru(self, metin, siklar, dogru, cozum, sekil='', sor=''):
        n = len(self.S) + 1
        assert len(siklar) == 5, (n, '5 şık olmalı')
        yazilar = [re.sub(r'\s+', ' ', str(s)).strip() for s, _ in siklar]
        assert len(set(yazilar)) == 5, (n, 'aynı şık iki kez')
        uyan = [i for i, (_, d) in enumerate(siklar) if _esit(d, dogru)]
        assert len(uyan) == 1, (n, 'tek doğru şık olmalı', [HARF[i] for i in uyan])
        deger = [d for _, d in siklar]
        if not any(isinstance(d, bool) for d in deger):
            for i in range(5):
                for j in range(i):
                    assert not _esit(deger[i], deger[j]), (n, 'iki şıkkın değeri aynı', HARF[j], HARF[i])
        self.S.append(dict(metin=metin, sekil=sekil, sor=sor, sik=yazilar, harf=HARF[uyan[0]], cozum=cozum))

    def anahtar(self):
        return ''.join(z['harf'] for z in self.S)

    def denetle(self):
        n, a = len(self.S), self.anahtar()
        assert n > 0 and n % 5 == 0
        say = Counter(a)
        assert all(n // 5 - 1 <= say[h] <= n // 5 + 1 for h in HARF), ('cevap harfleri dengesiz', dict(say), a)
        assert not any(a[i] == a[i + 1] == a[i + 2] for i in range(n - 2)), ('art arda üç aynı harf', a)

    def _alt_satirlar(self):
        """Her satır '•' içerir ve sonuncusu dışındakiler '•' ile biter (ekle.py bölümleri buradan okur)."""
        satir = [[]]
        for x in self.altlar:
            if satir[-1] and len(' • '.join(satir[-1] + [x])) > 54:
                satir.append([])
            satir[-1].append(x)
        if len(satir) > 1 and len(satir[-1]) == 1:
            if len(satir[-2]) > 1:
                satir[-1].insert(0, satir[-2].pop())
            else:                                   # iki uzun başlık: tek satırda kalır
                satir[-2] += satir.pop()
        assert len(satir) <= 4 and all(satir) and len(satir[-1]) >= 2, ('alt başlık sığmıyor', satir)
        return ''.join(f'<span>{" • ".join(s)}{" •" if i < len(satir) - 1 else ""}</span>'
                       for i, s in enumerate(satir))

    def html(self):
        self.denetle()
        n = len(self.S)
        sorular = ''
        for i, z in enumerate(self.S, 1):
            metin = z['metin'] if z['metin'].lstrip().startswith('<p') else f'<p>{z["metin"]}</p>'
            sek = f'<div class="sekil">{z["sekil"]}</div>' if z['sekil'] else ''
            sor = f'<p class="sor">{z["sor"]}</p>' if z['sor'] else ''
            sik = ''.join(f'<div class="sik"><b>{h})</b> <span>{o}</span></div>' for h, o in zip(HARF, z['sik']))
            sorular += (f'<div class="soru"><span class="no">{i}</span><div class="govde">{metin}{sek}{sor}'
                        f'<div class="siklar">{sik}</div></div></div>')
        tablolar = ''
        for i in range(0, n, 10):
            tablolar += ('<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
                         + ''.join(f'<td>{self.S[i + j]["harf"] if i + j < n else ""}</td>' for j in range(10)) + '</tr>')
        coz = ''.join(f'<div class="cozum"><b>{i}. ({z["harf"]})</b> {z["cozum"]}</div>' for i, z in enumerate(self.S, 1))
        ders = f'{self.sinav} Matematik'
        uzun = ' uzun' if len(self.konu) > 24 else ''
        return ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
                f'<meta name="ust-yazi" content="{ders} • {self.konu}">'
                f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{self.pid}/">'
                f'<link rel="stylesheet" href="../sablon.css"><title>{self.konu} – Test</title><style>{CSS}</style></head><body>'
                '<div id="bas">'
                f'<div class="baslik-kutusu{uzun}"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel">'
                f'<div><h1>{ders}<br>{self.konu} – Test</h1><div class="alt">{self._alt_satirlar()}</div></div></div>'
                '<div class="bilgi"><span>Adı Soyadı:</span><span>Sınıf:</span><span>No:</span>'
                f'<span>Süre: {self.sure} dk</span></div>'
                f'<div class="bolum">{self.bolum} <span class="t">(Sorular 1–{n})</span></div></div>'
                f'<div id="havuz">{sorular}</div><div id="sayfalar"></div>'
                '<div class="anahtar-sayfa">'
                f'<div class="baslik-kutusu kisa"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div>'
                f'<h1>Cevap Anahtarı ve Kısa Çözümler</h1><div class="alt">{ders} • {self.konu}</div></div></div>'
                f'<table class="anahtar">{tablolar}</table><div class="cozumler">{coz}</div></div>'
                f'<script>{JS}</script></body></html>')

    def yaz(self, klasor):
        with open(os.path.join(klasor, 'test.html'), 'w', encoding='utf-8') as f:
            f.write(sinir_metin(self.html()))
        print(self.pid, len(self.S), 'soru · anahtar', self.anahtar(), dict(sorted(Counter(self.anahtar()).items())))


CSS = '''
body{width:185.6mm}
.baslik-kutusu{margin:0 2px 0 0}
.baslik-kutusu:not(.kisa){height:auto;min-height:116px;padding-top:6px;padding-bottom:6px}
.baslik-kutusu .alt span{display:block;white-space:nowrap}
.baslik-kutusu.uzun{height:auto;min-height:116px;padding-top:6px;padding-bottom:6px}
.baslik-kutusu.uzun h1{font-size:17.5px;line-height:23px}
.baslik-kutusu.uzun .alt{font-size:11.5px;line-height:15px}
.baslik-kutusu.kisa{margin-bottom:10px}
.bilgi{margin:10px 0 10px}
.bolum{margin:0 2px 0 0}
#havuz{width:336px;visibility:hidden;position:absolute}
.sayfa{display:grid;grid-template-columns:1fr 1fr;column-gap:30px;break-inside:avoid;overflow:hidden}
.sayfa.yeni{break-before:page}
.kol{display:flex;flex-direction:column;min-width:0;height:100%;padding-top:10px}
.onc>div:has(.ustalt){align-items:center}
.kol.dar .soru svg:not([role=img]){zoom:.88}      /* dolu sütunda şekiller biraz küçülür, şıklar taşmaz */
.kol+.kol{border-left:1px solid #c9cfe6;padding-left:15px;margin-left:-15px}
.soru{display:flex;gap:8px;flex:1 0 auto;padding-bottom:12px;font-size:12.8px;line-height:1.45}
.no{flex:none;background:var(--mavi);color:#fff;font-weight:700;font-size:12px;width:23px;height:23px;line-height:23px;text-align:center;border-radius:6px}
.govde{flex:1;min-width:0;padding-top:2px}
.soru p{margin:0 0 6px}
.sekil{margin:5px 0 8px;display:flex;justify-content:center;flex-direction:column;align-items:center}
svg.graf{display:block;max-width:100%}
.siklar{display:flex;justify-content:space-between;gap:4px 6px;margin-top:8px;font-size:12.8px}
.siklar.b3{display:grid;grid-template-columns:repeat(3,auto);justify-content:space-between;row-gap:7px}
.siklar.b2{display:grid;grid-template-columns:1fr 1fr;row-gap:7px}
.siklar.b1{display:grid;grid-template-columns:1fr;row-gap:6px}
.sik{white-space:nowrap;display:flex;align-items:center;gap:4px}
.sik b{color:var(--lacivert)}
sup,sub{font-size:.72em}
.frac{font-size:.92em;line-height:1.2}
.rad>span{padding:0 .15em}
.der{font-size:.62em;vertical-align:super;margin-right:-.35em}
.lim{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.1;margin:0 .15em}
.lim>span:last-child{font-size:.66em}
.int{font-family:"DejaVu Serif",serif;font-size:1.75em;line-height:1;vertical-align:middle}
.sinir{display:inline-flex;flex-direction:column;vertical-align:middle;font-size:.68em;line-height:1.25;gap:5px;margin-right:.1em}
.sig{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1;font-size:.68em;margin:0 .1em}
.sig .s{font-size:2em;line-height:1}
.parca{display:inline-flex;align-items:center;vertical-align:middle;gap:3px;text-align:left}
.parca .ac{font-size:2.5em;font-weight:400;line-height:1}
.parca .ps{display:flex;flex-direction:column;line-height:1.4;font-size:.95em}
.ps>span{display:flex;gap:10px;justify-content:space-between}
.mb{text-align:center;font-weight:700;color:var(--lacivert);margin:6px 0 8px;font-size:13.5px}
.onc{margin:4px 0 7px}.onc>div{display:flex;gap:6px;margin-bottom:3px}.onc b{color:var(--lacivert);min-width:21px}
.vt{border-collapse:collapse;text-align:center;font-size:12.5px;margin:0 auto}
.vt th,.vt td{border:1px solid #b9c4f2;padding:3px 9px}
.vt th{background:var(--mz2);color:var(--lacivert)}
.anahtar-sayfa{break-before:page}
.anahtar{width:calc(100% - 2px);margin-bottom:14px}
.cozumler{font-size:11.6px;line-height:16.5px;column-gap:30px}
.cozum{margin-bottom:6px}
'''

# Şıkları sığdırır, soruları sütunlara (sütunda en çok 3) yerleştirir.
JS = '''
(function(){
var havuz=document.getElementById('havuz'),kok=document.getElementById('sayfalar'),bas=document.getElementById('bas');
var sorular=[].slice.call(havuz.children);
function tasar(el){if(el.scrollWidth>el.clientWidth+1)return true;
  return [].some.call(el.children,function(c){return c.scrollWidth>c.clientWidth+1})}
sorular.forEach(function(s){var k=s.querySelector('.siklar');
  ['b3','b2','b1'].some(function(c){if(!tasar(k))return true;k.className='siklar '+c;return false})});
var TAM=958,i=0,ilk=true;
while(i<sorular.length){
  var H=TAM-(ilk?bas.getBoundingClientRect().height:0);
  var sayfa=document.createElement('div');sayfa.className='sayfa'+(ilk?'':' yeni');sayfa.style.height=H+'px';kok.appendChild(sayfa);
  for(var c=0;c<2;c++){
    var kol=document.createElement('div');kol.className='kol';sayfa.appendChild(kol);
    var dolu=10,adet=0;
    while(i<sorular.length&&adet<3){
      kol.appendChild(sorular[i]);sorular[i].style.flex='0 0 auto';
      var h=sorular[i].getBoundingClientRect().height;
      if(dolu+h>H+8&&adet>0){havuz.appendChild(sorular[i]);break}
      sorular[i].style.flex='';dolu+=h;adet++;i++;
    }
    if(dolu>H-26)kol.classList.add('dar');
    [].forEach.call(kol.children,function(s){s.style.flex=adet<3&&i>=sorular.length?'0 0 auto':'1 0 auto';
      if(adet<3&&i>=sorular.length)s.style.paddingBottom='26px'});
  }
  ilk=false;
}
havuz.remove();
})();
'''
