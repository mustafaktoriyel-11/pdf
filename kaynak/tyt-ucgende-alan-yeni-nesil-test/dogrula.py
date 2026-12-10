#!/usr/bin/env python3
"""Üçgende Alan testi: her soruyu bağımsız çözer, doğru değerin şıklarda TEK kez
bulunduğunu ve cevap anahtarıyla uyumunu denetler. Çıktı: 30/30."""
import re, html, os
from sympy import sqrt, Rational as R, Symbol, solve, simplify, sin, pi, Matrix

s3, s2 = sqrt(3), sqrt(2)
half = R(1, 2)
def sinus(a, b, derece):  # ½·a·b·sin(derece)
    return half * a * b * sin(derece * pi / 180)
def koord(p, q, r):
    return abs(Matrix([[p[0], p[1], 1], [q[0], q[1], 1], [r[0], r[1], 1]]).det()) / 2
x = Symbol('x', positive=True)

C = {}
C[1] = R(14 * 9, 2)
C[2] = R(14 * 12, 2) * 2 / 15
C[3] = 2 * solve(R(12, 2) * (2 * x + 4) - 60, x)[0] + 4   # yükseklik = 2x+4
C[4] = (R(20 * 12, 2)) * 2 / 15
C[5] = R(10 * 8, 2)
C[6] = half * 14 * sqrt(13**2 - 5**2)
C[7] = sinus(12, 20, 150)
C[8] = sinus(8, 10, 30)
C[9] = simplify(sinus(6, 10 * s2, 45))
C[10] = sinus(12, 14, 60)
C[11] = solve(sinus(8, x, 120) - 12 * s3, x)[0]
C[12] = R(20) * 9 / 4
C[13] = R(96) * 10 / 16
C[14] = R(120) * 8 / 20 / 2
C[15] = R(20) * 6 / 4
C[16] = R(28) * 6 / 4   # C,D uzaklıkları CE:ED = 4:6 ile orantılı
C[17] = R(40) * 3 / 8
C[18] = R(12) + 18 - 0  # BEC = AED = 12 ; ABC = AEB + BEC
C[19] = R(14 * 8, 2)
C[20] = (half * 12 * 9) / 3   # ABD = 54, AE:EC = 2:1 -> AED = ABD/3
C[21] = koord((2, 2), (10, 2), (10, 7))
C[22] = solve(R(6) * (Symbol('k') - 2) / 2 - 27, Symbol('k'))[0]
C[23] = koord((-3, 5), (-3, -1), (7, -1))
C[24] = R(90, 3)
C[25] = R(144, 2) * 2 / 3
C[26] = R(48) * 12 / 16 * 10 / 15
C[27] = R(120) * 6 / 20 / 2
C[28] = R(10 * 6, 2) + sinus(8, 9, 30)
C[29] = simplify(sinus(10 * s2, 12, 45))
C[30] = simplify(sinus(8, 12, 60) * 2 / 3)

here = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(here, 'test.html'), encoding='utf-8').read()
govde = t.split('<div class="sorular">')[1]
sorular = re.findall(r'<div class="soru">(.*?)</div></div>', govde, re.S)
assert len(sorular) == 30, len(sorular)
anahtar = {int(n): h for n, h in re.findall(r'<b>(\d+)\. \(([A-E])\)</b>', t)}
tablo = re.findall(r'<td>\s*([A-E])\s*</td>', t)

def deger(metin):
    m = html.unescape(re.sub(r'<[^>]+>', '', metin))
    m = m.replace('−', '-').replace(',', '.').replace('√', 'sqrt')
    m = re.sub(r'(\d)\s*(m²|cm²|m|cm)\b.*$', r'\1', m.strip())
    m = re.sub(r'\s*(m²|cm²|m|cm)\s*$', '', m)
    m = re.sub(r'(\d)sqrt\((\d+)\)', r'\1*sqrt(\2)', m)
    m = re.sub(r'(\d)sqrt(\d+)', r'\1*sqrt(\2)', m)
    return simplify(eval(m, {'sqrt': sqrt, 'R': R}))

ok = 0
sayac = {}
for i, q in enumerate(sorular, 1):
    siklar = re.findall(r'<b>([A-E])\)</b>\s*(.*?)(?:</div>|$)', q, re.S)
    assert [h for h, _ in siklar] == list('ABCDE'), (i, siklar)
    vals = {h: deger(v) for h, v in siklar}
    esl = [h for h, v in vals.items() if simplify(v - C[i]) == 0]
    assert len(esl) == 1, (i, 'doğru şık sayısı', esl, C[i], vals)
    assert anahtar[i] == esl[0], (i, 'anahtar', anahtar[i], 'hesap', esl[0])
    assert len(set(vals.values())) == 5, (i, 'şıklar tekrar ediyor')
    sayac[esl[0]] = sayac.get(esl[0], 0) + 1
    ok += 1
assert len(anahtar) == 30 and ''.join(anahtar[i] for i in range(1, 31)) == ''.join(tablo[:30]), 'tablo-çözüm uyumsuz'
print('Dağılım:', dict(sorted(sayac.items())))
assert all(4 <= v <= 8 for v in sayac.values()) and len(sayac) == 5, 'şık dağılımı dengesiz'
print(f'{ok}/30')
