"""TYT Kümeler testi (30 soru)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from tyt_yardim import *
from math import comb

T = TYT('tyt-kumeler-yeni-nesil-test', 'Kümeler',
        ['Küme kavramı', 'Alt küme sayısı', 'Kümelerde işlemler', 'Eleman sayısı problemleri', 'Venn şeması', 'Kartezyen çarpım'], 12)

def alt_kumeler(s):
    s = list(s)
    return [set(k) for r in range(len(s) + 1) for k in combinations(s, r)]

# küme kavramı
k = set('KARADENİZ')
T.n('“KARADENİZ” kelimesinin harflerinden oluşan küme K’dir.', len(k), f'Tekrarlar bir kez yazılır: {len(k)} eleman.', sor='Buna göre K kümesi kaç elemanlıdır?')
A = [x for x in range(-50, 50) if x*x < 20]
T.n('A = {x | x² < 20, x ∈ ℤ} kümesinin eleman sayısı kaçtır?', len(A), f'x = −4, …, 4 → {len(A)} eleman.')
T.m('Aşağıdakilerden hangisi boş kümedir?', '{x | 3 < x < 4, x ∈ ℤ}',
    ['{0}', '{∅}', '{x | x² = 4, x ∈ ℕ}', '{x | x + 2 = 2, x ∈ ℕ}'], '3 ile 4 arasında tam sayı yoktur.')
# alt küme
T.n('5 elemanlı bir kümenin alt küme sayısı kaçtır?' if False else 'A = {a, b, c, d, e} kümesinin öz alt küme sayısı kaçtır?',
    len(alt_kumeler('abcde')) - 1, '2⁵ − 1 = 31.')
c_ = [s for s in alt_kumeler(range(1, 7)) if 1 in s and 2 not in s]
T.n('A = {1, 2, 3, 4, 5, 6} kümesinin alt kümelerinin kaç tanesinde 1 bulunur, 2 bulunmaz?', len(c_), f'Kalan 4 eleman serbest: 2⁴ = {len(c_)}.', adim=4)
T.n('Bir pizzacıda sade pizzaya sucuk, mantar, mısır, biber ve kaşardan istenenler eklenebiliyor; hiç malzeme eklenmeden de sipariş verilebiliyor.',
    2**5, '2⁵ = 32.', sor='Buna göre malzeme seçimi farklı kaç pizza sipariş edilebilir?', adim=4)
c_ = [s for s in alt_kumeler(range(6)) if 0 in s and 1 not in s]
T.n('Cacık, humus, haydari, ezme, patlıcan ve fava arasından, cacığın mutlaka bulunduğu, humusun bulunmadığı bir meze tabağı hazırlanacaktır. Her mezeden en çok bir porsiyon konur.',
    len(c_), '2⁴ = 16.', sor='Buna göre kaç farklı tabak hazırlanabilir?', adim=4)
n = next(n for n in range(3, 20) if comb(n, 2) == comb(n, 3))
T.n('Bir kümenin 2 elemanlı alt küme sayısı, 3 elemanlı alt küme sayısına eşittir.', 2**n, f'n = 2 + 3 = {n} → 2⁵ = {2**n}.',
    sor='Buna göre bu kümenin alt küme sayısı kaçtır?', adim=8, aday=[16, 64])
# işlemler
E_ = set(range(1, 11)); A = {1, 2, 3, 4, 5, 6}; B = {4, 5, 6, 7, 8}
def liste(s): return '{' + ', '.join(map(str, sorted(s))) + '}'
T.m(f'A = {liste(A)} ve B = {liste(B)} olduğuna göre A \\ B kümesi aşağıdakilerden hangisidir?', liste(A - B),
    [liste(B - A), liste(A & B), liste(A | B), liste((A - B) | (B - A))], 'A’da olup B’de olmayanlar.')
T.n(f'E = {{1, 2, …, 10}} evrensel küme, A = {liste(A)}, B = {liste(B)} olduğuna göre (A ∪ B)′ kümesinin elemanları toplamı kaçtır?',
    sum(E_ - (A | B)), f'(A ∪ B)′ = {liste(E_ - (A | B))} → {sum(E_ - (A | B))}.')
T.m('Aşağıdaki Venn şemasında boyalı bölge hangi kümeyi gösterir?', '(A \\ B) ∪ (B \\ A)',
    ['A ∩ B', 'A ∪ B', '(A ∪ B)′', 'A \\ B'], 'Yalnız A ve yalnız B boyalıdır.', venn2(boyali={'a', 'b'}))
T.m('Aşağıdaki Venn şemasında boyalı bölge hangi kümeyi gösterir?', 'A′ ∩ B′',
    ['A′ ∪ B′', 'A ∩ B', 'B \\ A', '(A ∩ B)′'], 'Boyalı bölge (A ∪ B)′ = A′ ∩ B′.', venn2(boyali={'d'}))
U = [(x, y) for x in range(2) for y in range(2)]
e = lambda f, g: all(f(x, y) == g(x, y) for x, y in U)
d = {i for i, ok in enumerate([e(lambda a, b: not (a or b), lambda a, b: (not a) and (not b)),
                               e(lambda a, b: a and not b, lambda a, b: b and not a),
                               e(lambda a, b: a or (a and b), lambda a, b: a)], 1) if ok}
T.o(('A ve B, E evrensel kümesinde iki küme olmak üzere', '(A ∪ B)′ = A′ ∩ B′', 'A \\ B = B \\ A', 'A ∪ (A ∩ B) = A'),
    d, 'I De Morgan, III yutma kuralıdır; II her zaman doğru değildir.', sor='eşitliklerinden hangileri her zaman doğrudur?')
# eleman sayısı
s = 25 + 18 - 7
T.n('s(A) = 25, s(B) = 18 ve s(A ∩ B) = 7 olduğuna göre s(A ∪ B) kaçtır?', s, f'25 + 18 − 7 = {s}.')
a_, b_ = 3*4, 2*4  # s(A\B)=3k
T.n('s(A \\ B) = 2 · s(B \\ A) = 3 · s(A ∩ B) ve s(A ∪ B) = 44 olduğuna göre s(A) kaçtır?',
    32, 's(A∩B) = 2k, s(A\\B) = 6k, s(B\\A) = 3k → 11k = 44 → s(A) = 8k = 32.', adim=4)
assert 8*4 == 32 and 11*4 == 44
x = 18 + 15 - (32 - 4)
T.n('32 kişilik bir sınıfta futbol oynayan 18, basketbol oynayan 15 öğrenci vardır; 4 öğrenci ikisini de oynamamaktadır.',
    x, f'18 + 15 − x = 28 → x = {x}.', sor='Buna göre iki sporu da oynayan kaç öğrenci vardır?')
T.n('Bir ofistekilere çay ve kahve sevip sevmedikleri sorulmuş, kişi sayıları Venn şemasında gösterilmiştir.',
    9 + 3, 'Yalnız çay 9 + hiçbiri 3 = 12.', venn2('Çay', 'Kahve', ('9', '6', '7', '3')), 'Buna göre kahve sevmeyen kaç kişi vardır?')
x = next(x for x in range(1, 40) if (20 - x) + x + (14 - x) + 6 == 33)
T.n('33 kişilik bir grupta İngilizce bilen 20, Almanca bilen 14, iki dili de bilmeyen 6 kişidir. İki dili de bilenlerin sayısı x ile gösterilmiştir.',
    x, f'34 − x + 6 = 33 → x = {x}.', venn2('İng.', 'Alm.', ('20 − x', 'x', '14 − x', '6')), 'Buna göre x kaçtır?')
x = next(x for x in range(1, 100) if Q(70, 100)*x + Q(60, 100)*x - x == 12)
T.n('Herkesin voleybol veya tenisten en az birini oynadığı bir toplulukta %70’i voleybol, %60’ı tenis oynamaktadır. İkisini de oynayanlar 12 kişidir.',
    x, f'%30’u 12 kişi → {x}.', sor='Buna göre topluluk kaç kişidir?', adim=5)
# üçlü venn
v = (8, 6, 7, 4, 3, 2, 1)
ven = venn3(('Satranç', 'Müzik', 'Tiyatro'), v)
giris = 'Bir okulda satranç, müzik ve tiyatro kulüplerine üye öğrenci sayıları Venn şemasında verilmiştir.'
T.n(giris, v[3] + v[4] + v[5], '4 + 3 + 2 = 9.', ven, 'Buna göre tam iki kulübe üye kaç öğrenci vardır?')
T.n('Bir gruptakilerden gazete, dergi ve kitap okuyanların sayıları Venn şemasında verilmiştir.', 5 + 9 + 2 + 3 + 4 + 1,
    'Gazete veya dergi: 5 + 9 + 3 + 2 + 4 + 1 = 24.', venn3(('Gazete', 'Dergi', 'Kitap'), (5, 9, 8, 3, 2, 4, 1)),
    'Buna göre gazete veya dergi okuyan kaç kişi vardır?')
# apartman
n = [d for d in range(1, 21) if d % 2 and d % 3]
T.n('1’den 20’ye numaralı dairelerden numarası çift olanlara su, 3’ün katı olanlara doğal gaz bildirimi gönderilmiştir.',
    len(n), f'20 − (10 + 6 − 3) = {len(n)}.', sor='Buna göre hiç bildirim almayan kaç daire vardır?')
n = [d for d in range(1, 101) if d % 4 == 0 and d % 6]
T.n('1’den 100’e kadar olan doğal sayılardan kaç tanesi 4 ile bölünür, 6 ile bölünmez?', len(n), f'25 − 8 = {len(n)}.')
# kartezyen
T.n('Bir lokantanın menüsünde 3 çorba (Ç) ve 4 ana yemek (Y) vardır. Her (çorba, ana yemek) ikilisi bir menüdür.',
    12, 's(Ç × Y) = 3 · 4 = 12.', tablo(['Çorbalar', 'mercimek', 'ezogelin', 'domates'], ['Ana yemek', 'köfte', 'mantı', 'pilav']) if False else
    '<table class="vt"><tr><th>Çorbalar</th><th>Ana yemekler</th></tr><tr><td>mercimek<br>ezogelin<br>domates</td><td>tavuk sote, köfte<br>mantı, etli pilav</td></tr></table>',
    'Buna göre Ç × Y kümesi kaç elemanlıdır?')
P = [(x, y) for x in (1, 2, 4) for y in (1, 3)]
T.n('A × B kümesinin elemanları koordinat düzleminde aşağıdaki noktalarla gösterilmiştir.',
    len({1, 2, 4} | {1, 3}), 'A = {1, 2, 4}, B = {1, 3} → A ∪ B = {1, 2, 3, 4}.', izgara(P, 5, 4), 'Buna göre A ∪ B kümesi kaç elemanlıdır?')
T.n('s(A) = 4, s(B) = 5 ve s(A ∩ B) = 2 olduğuna göre s[(A × B) ∩ (B × A)] kaçtır?', 2*2, 's(A ∩ B)² = 4.')
x, y = next((a, b) for a in range(20) for b in range(20) if 2*a - 1 == 7 and b + 3 == a)
T.n('(2x − 1, x) ikilisi (7, y + 3) ikilisine eşittir.', x + y, f'x = {x}, y = {y} → {x+y}.', sor='Buna göre x + y kaçtır?')
# küme problemleri
n = sum(1 for s in alt_kumeler([1, 2, 3, 4, 5]) if len(s) == 3 and sum(s) % 2 == 0)
T.n('{1, 2, 3, 4, 5} kümesinin 3 elemanlı alt kümelerinin kaç tanesinde elemanlar toplamı çifttir?', n, f'İki tek bir çift veya üç çift: {n} küme.')
T.n('A ⊂ B, s(A) = 3 ve s(B) = 6’dır. A ⊂ K ⊂ B koşulunu sağlayan kaç farklı K kümesi vardır?', 2**3, '2^(6−3) = 8.', adim=2)
T.n('s(A) = 8 ve s(B) = 5 olduğuna göre s(A ∪ B) en az kaçtır?', 8, 'B ⊂ A iken s(A ∪ B) = 8.')
T.yaz(D)
