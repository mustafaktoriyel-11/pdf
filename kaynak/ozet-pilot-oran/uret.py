"""ONAYLI PİLOT: TYT konu özetinin yeni düzeni (1 sayfa: Oran). Devir notu: kaynak/DEVIR-OZET-YENILEME.md"""
import os, sys
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ozet_yeni import *

M, L, T, TA, SOLUK = '#1e3fd8', '#0b1a7a', '#d96a05', '#ffe6cc', '#5a628f'
k = kesir

def yazi(x, y, m, renk=L, boy=15, hiza='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" font-weight="700" fill="{renk}">{m}</text>'

def serit_(y, ad, n, dolgu, renk):
    g = yazi(96, y + 20, ad, renk, 18, 'end')
    for i in range(n):
        g += f'<rect x="{112 + 58*i}" y="{y}" width="58" height="30" fill="{dolgu}" stroke="{renk}" stroke-width="1.5"/>' + yazi(141 + 58*i, y + 20, 'k', L, 13)
    return g + yazi(124 + 58*n, y + 20, f'{n}k', renk, 15, 'start')

S = (f'<svg class="graf" viewBox="0 0 600 92" width="600" height="92">{serit_(8, "a", 2, "#dfe5ff", M)}{serit_(52, "b", 5, TA, T)}'
     + yazi(330, 29, 'a + b = 7k   •   b − a = 3k', SOLUK, 14, 'start') + '</svg>')

def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])

# cevap denetimi
assert 7*8 - 4*8 == 24 and F(2*6+6, 3*6+6) == F(3, 4)
assert F(15, 40-15) == F(3, 5) and F(15, 20) == F(3, 4) and F(3*4+4, 5*4+4) == F(2, 3)

B1 = kutu(1, 'Oran',
    'Oran, aynı cins iki çokluğun aynı birimle yazılmış bölümüdür. Oranı verilen iki çokluk, ortak bir k katsayısıyla yazılır.',
    S + ff(f"{k('a', 'b')} = {k(2, 5)}  →  a = 2k, b = 5k", 'b ≠ 0, k ≠ 0')
    + neden('Oran 2/5 ise a’nın 2, b’nin 5 eş parçadan oluştuğunu bilirsin. Parçanın büyüklüğü bilinmediği için ona k dersin.'),
    ornek(1, f"Uzunlukları oranı {k(4, 7)} olan iki ipten biri diğerinden 24 cm uzundur. Kısa ip kaç cm’dir?",
          ['7k − 4k = 24, k = 8', 'Kısa ip = 4 · 8'], '32 cm'),
    ornek(2, f"Oranı {k(2, 3)} olan iki pozitif sayının her birine 6 eklenince oran {k(3, 4)} oluyor. Küçük sayı kaçtır?",
          [k('2k + 6', '3k + 6') + ' = ' + k(3, 4), '8k + 24 = 9k + 18, k = 6'], '12'),
    denemeler((f"{k('a', 'b')} = {k(3, 5)} ve a + b = 40 ise a kaçtır?", '15'),
        (f"35 kişilik bir sınıfta kızların sayısının erkeklerin sayısına oranı {k(3, 4)}’tür. Sınıfta kaç erkek vardır?", '20'),
        (f"Yaşları oranı {k(3, 5)} olan iki kardeşin 4 yıl sonraki yaşları oranı {k(2, 3)} olacaktır. Büyük kardeş şimdi kaç yaşındadır?", '20'))
    + sik_hata('750 g’ın 3 kg’a oranı kaçtır?', 'Önce iki çokluk aynı birime çevrilir: 3 kg = 3000 g.', k(750, 3), k(1, 4)))

yaz_ozet(D, 'tyt-oran-oranti-konu-ozeti', 'Oran Orantı',
    ['Oran', 'Orantı', 'Doğru ve ters orantı', 'Bileşik orantı', 'Paylaştırma', 'Ölçek', 'Karışım', 'Dişli ve hız'], [B1])
