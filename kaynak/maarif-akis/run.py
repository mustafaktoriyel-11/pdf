"""Konu paketi üretir: python3 kaynak/maarif-akis/run.py 9-mutlak-deger ..."""
import os, sys, math, itertools, random
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from maarif import *
from ayt_test import tablo as vtablo, us, kesir, kok, onculler


def S(T, metin, dogru, cozum, aday, sekil='', sor='', yaz=None, adim=1):
    lo = min([F(str(x)) if isinstance(x, float) else F(x) for x in (dogru, *aday)])   # pozitif cevapta sıfır/eksi şık üretme
    if adim == 1 and isinstance(dogru, int) and abs(dogru) >= 20: adim = round(abs(dogru) / 10)
    T.n(metin, dogru, cozum, sekil, sor, aday=aday, alt_sinir=None if lo <= 0 else 0 if dogru < 5 else min(1, lo), yaz=yaz, adim=adim)


def ond(v):
    """Ondalık yazım (virgüllü)."""
    v = float(v); t = f'{v:.4f}'.rstrip('0').rstrip('.')
    return t.replace('.', ',').replace('-', '−')


def kes(v):
    v = F(v)
    s = str(abs(v.numerator)) if v.denominator == 1 else kesir(abs(v.numerator), v.denominator)
    return ('−' if v < 0 else '') + s


def bas_(*f):
    return formul(*f)


def liste_(*satir, w=''):
    return '<div style="font-weight:700;font-size:14.5px;line-height:25px;color:var(--lacivert);text-align:center">' + '<br>'.join(satir) + '</div>'


def yanyana_(*p):
    return '<div class="yandan">' + ''.join(p) + '</div>'


for ad in sys.argv[1:]:
    exec(compile(open(os.path.join(D, 'k', ad + '.py'), encoding='utf-8').read(), ad, 'exec'), dict(globals()))
