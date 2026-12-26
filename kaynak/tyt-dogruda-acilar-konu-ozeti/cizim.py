"""Sohbet C (TYT Geometri) özetlerinin ortak yardımcısı: eski şekiller (sekil.json) + sayfa düzeni."""
import os, re, sys, json
from math import sqrt, isclose
D0 = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D0, '..', 'ortak')); sys.dont_write_bytecode = True
from ozet_yeni import *

k = kesir


def sekiller(klasor):
    veri = json.load(open(os.path.join(klasor, 'sekil.json'), encoding='utf-8'))

    def S(no, j=0, h=150, w=600):
        svg = veri[str(no)][j]
        bas = svg[:svg.index('>') + 1]
        vw, vh = map(float, re.search(r'viewBox="([^"]*)"', bas).group(1).split()[2:])
        o = min(h * .78 / vh, w / vw)
        yeni = re.sub(r'\s(width|height)="[^"]*"', '', bas)
        yeni = yeni.replace('<svg', f'<svg width="{vw * o:.0f}" height="{vh * o:.0f}"', 1)
        if 'class="graf"' not in yeni:
            yeni = re.sub(r'\sclass="[^"]*"', '', yeni).replace('<svg', '<svg class="graf"', 1)
        return yeni + svg[len(bas):]
    return S


def yan(*p):
    """(svg, altyazı) çiftleri yan yana."""
    return yanyana(*p)


def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])


def tablo(*satirlar):
    bas, *gov = satirlar
    return ('<table class="tablo" style="width:auto;min-width:75%;margin:0"><tr>' + ''.join(f'<th>{c}</th>' for c in bas) + '</tr>'
            + ''.join('<tr>' + ''.join(f'<td style="padding:1px 10px;height:22px">{c}</td>' for c in s) + '</tr>' for s in gov) + '</table>')


def sayfa(no, ad, kural, ust, nd, o1, o2, dene, hata_):
    return kutu(no, ad, kural, ust + neden(nd), ornek(1, *o1), ornek(2, *o2), denemeler(*dene) + sik_hata(*hata_))


def es(a, b):
    assert isclose(a, b, rel_tol=1e-9, abs_tol=1e-9), (a, b)
