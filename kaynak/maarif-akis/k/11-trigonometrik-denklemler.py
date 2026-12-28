K = Konu(11, 'trigonometrik-denklemler', 'Trigonometrik Denklemler', ['sin x = a', 'cos x = a', 'tan x = a', 'Aralıkta çözüm', 'Katlı açı', 'Cebirle çözme', 'Problemler'], 381, 1106,
         testalt=['sin x = a', 'cos x = a', 'tan x = a', 'Aralık', 'Katlı açı', 'Problemler'])
k = K.kutu
PI = math.pi
def kes_(a, t2=None, tip='sin'):
    s = Sek(190, 180); c = (92, 90); R = 66
    s.daire(c[0], c[1], R, 'none', '#8890b5', 1.4); s.ln((12, 90), (178, 90), '#222', 1.2); s.ln((92, 10), (92, 172), '#222', 1.2)
    P = [(c[0] + R * math.cos(math.radians(t)), c[1] - R * math.sin(math.radians(t))) for t in (a, t2)]
    if tip == 'sin': s.ln((16, P[0][1]), (170, P[0][1]), TURUNCU, 1.6, True); s.yz(165, P[0][1] - 6, 'y = a', TURUNCU, 12)
    else: s.ln((P[0][0], 14), (P[0][0], 166), TURUNCU, 1.6, True); s.yz(P[0][0] + 18, 20, 'x = a', TURUNCU, 12)
    for p in P: s.ln(c, p, MAVI, 1.8); s.nk(p)
    return s.svg()
k('sin x = a', '|a| ≤ 1 için: x = α + 2kπ ya da x = π − α + 2kπ (sin α = a).',
  kes_(30, 150), 'y = a doğrusu birim çemberi iki noktada keser; her tam turda aynı noktalara dönülür.',
  ('sin x = 1/2, [0, 2π)?', ['α = π/6'], 'π/6, 5π/6'),
  ('sin x = −1, [0, 2π)?', ['en alt nokta'], '3π/2'),
  [('sin x = 2?', 'Çözüm yok'), ('sin x = 0, [0, 2π)?', '0, π'), ('sin x = 1?', 'π/2 + 2kπ')],
  ('Yalnız α’yı yazmak', 'İkinci çözüm π − α’dır.', 'π/6', 'π/6, 5π/6'))
k('cos x = a', '|a| ≤ 1 için: x = α + 2kπ ya da x = −α + 2kπ.',
  kes_(60, 300, 'cos'), 'x = a doğrusunun kestiği noktalar x eksenine göre simetriktir.',
  ('cos x = 1/2, [0, 2π)?', ['α = π/3'], 'π/3, 5π/3'),
  ('cos x = −√2/2, [0, 2π)?', ['II ve III. bölge'], '3π/4, 5π/4'),
  [('cos x = 0?', 'π/2 + kπ'), ('cos x = −1?', 'π + 2kπ'), ('cos x = 1, [0, 2π)?', '0')],
  ('İkinci çözümü π − α almak', 'Kosinüste simetri −α’dır.', 'π − α', '2π − α'))
k('tan x = a', 'Her gerçek a için: x = α + kπ.',
  formul('tan x = 1 → x = π/4 + kπ'), 'Tanjantın periyodu π olduğundan çözümler yarım turda bir tekrarlar.',
  ('tan x = √3, [0, 2π)?', ['α = π/3'], 'π/3, 4π/3'),
  ('tan x = −1, [0, π)?', ['II. bölge'], '3π/4'),
  [('tan x = 0, [0, 2π)?', '0, π'), ('cot x = 1?', 'π/4 + kπ'), ('tan x = 100 çözümü var mı?', 'Var')],
  ('+2kπ yazıp çözüm kaybetmek', 'Periyot π’dir.', '+2kπ', '+kπ'))
k('Verilen Aralıkta Çözüm', 'Genel çözümde k’ye değer verilir; aralığa düşenler alınır.',
  tab(['k', '0', '1', '2'], ['π/6 + kπ', 'π/6', '7π/6', '13π/6']),
  'Aralık dışında kalan değerler atılır.',
  ('sin x = √3/2, [0, π] çözümleri?', ['π/3 ve 2π/3'], 'iki tane'),
  ('cos x = 1/2, [−π, π]?', ['±α'], '−π/3, π/3'),
  [('tan x = 1, [0, 3π) kaç çözüm?', '3'), ('sin x = 1/2, [0, 4π) kaç?', '4'), ('cos x = −1, [0, 2π)?', 'π')],
  ('Aralığın ucunu kontrol etmemek', 'Köşeli ayraç ucu alır, normal ayraç almaz.', '[0, 2π)’de 2π', '2π alınmaz'))
k('Katlı Açılar', 'sin(bx) = a: önce bx için tüm çözümler yazılır, sonra b’ye bölünür.',
  formul('sin 2x = 1 → 2x = π/2 + 2kπ', 'x = π/4 + kπ'), 'Bölme periyodu da böler; çözüm sayısı artar.',
  ('cos 2x = 1, [0, 2π)?', ['2x = 2kπ → x = kπ'], '0, π'),
  ('sin 3x = 0, [0, π)?', ['3x = kπ'], '0, π/3, 2π/3'),
  [('tan 2x = 0 genel?', 'x = kπ/2'), ('sin(x/2) = 1, ilk pozitif?', 'π'), ('cos 2x = −1, [0, π)?', 'π/2')],
  ('Önce bölüp sonra periyot eklemek', '2kπ de bölünür.', 'π/4 + 2kπ', 'π/4 + kπ'))
k('Cebirle Çözme', 'Denklem önce tek bir trigonometrik ifadeye çevrilir; çarpanlara ayrılır.',
  formul('2 sin x − 1 = 0 → sin x = 1/2', 'sin x (sin x − 1) = 0 → sin x = 0 ya da 1'), 'Çarpım sıfırsa çarpanlardan biri sıfırdır.',
  ('2 cos x + √3 = 0, [0, 2π)?', ['cos x = −√3/2'], '5π/6, 7π/6'),
  ('cos² x = 1, [0, 2π)?', ['cos x = ±1'], '0, π'),
  [('4 sin x = 4?', 'π/2 + 2kπ'), ('sin² x = 1/4, [0, 2π) kaç çözüm?', '4'), ('tan² x = 1, [0, π)?', 'π/4, 3π/4')],
  ('Her iki yanı sin x’e bölmek', 'sin x = 0 çözümü kaybolur.', 'böl', 'çarpanlara ayır'))
k('Problemlerde Denklem', 'Periyodik olaylarda “ne zaman?” sorusu trigonometrik denklemdir.',
  formul('h(t) = 3 + 2 sin(πt/6) = 4', 'sin(πt/6) = 1/2 → t = 1 ya da 5'), 'Model aynı değeri her periyotta yeniden alır.',
  ('Aynı modelde en büyük yükseklik kaçıncı saatte ilk kez olur?', ['sin = 1: πt/6 = π/2'], '3'),
  ('h(t) = 3 olan ilk pozitif t?', ['sin = 0: πt/6 = π'], '6'),
  [('Periyot?', '12 saat'), ('En küçük yükseklik?', '1'), ('t = 13’te h?', '4')],
  ('Yalnız ilk çözümü almak', 'Gün içinde birden çok an olabilir.', 't = 1', 't = 1, 5'))

T = K.T
def A_(metin, d, yan, coz): T.m(metin, d, yan, coz)
h = lambda a, b: kesir(a, b)
def kume(*v): return '{' + ', '.join(v) + '}'
p6, p4, p3, p2 = h('π', 6), h('π', 4), h('π', 3), h('π', 2)
A_('sin x = √2/2 denkleminin [0, 2π) aralığındaki çözüm kümesi hangisidir?', kume(p4, h('3π', 4)), [kume(p4, h('7π', 4)), kume(p4, h('5π', 4)), kume(p4), kume(h('3π', 4), h('5π', 4))], 'I ve II. bölge.')
A_('cos x = −1/2 denkleminin [0, 2π) aralığındaki çözüm kümesi hangisidir?', kume(h('2π', 3), h('4π', 3)), [kume(p3, h('5π', 3)), kume(h('2π', 3), h('5π', 3)), kume(h('5π', 6), h('7π', 6)), kume(p3, h('2π', 3))], 'II ve III. bölge.')
A_('tan x = 1 denkleminin genel çözümü hangisidir?', f'x = {p4} + kπ', [f'x = {p4} + 2kπ', f'x = {h("3π", 4)} + kπ', f'x = {p2} + kπ', f'x = {p4} + {h("kπ", 2)}'], 'Periyot π.')
A_('sin x = 0 denkleminin genel çözümü hangisidir?', 'x = kπ', ['x = 2kπ', f'x = {p2} + kπ', f'x = {h("kπ", 2)}', f'x = π + 2kπ'], 'Eksen noktaları.')
A_('2 sin x + 1 = 0 denkleminin [0, 2π) aralığındaki çözüm kümesi hangisidir?', kume(h('7π', 6), h('11π', 6)), [kume(p6, h('5π', 6)), kume(h('4π', 3), h('5π', 3)), kume(h('5π', 6), h('7π', 6)), kume(h('7π', 6))], 'sin x = −1/2.')
S(T, 'sin x = 1/3 denkleminin [0, 2π) aralığında kaç çözümü vardır?', 2, 'İki bölgede.', (0, 1, 3, 4))
S(T, 'cos x = 0,4 denkleminin [0, 4π) aralığında kaç çözümü vardır?', 4, 'Her turda 2.', (2, 3, 6, 8))
S(T, 'sin 2x = 0 denkleminin [0, 2π) aralığında kaç çözümü vardır?', 4, 'x = kπ/2.', (1, 2, 3, 5))
S(T, 'tan 3x = 1 denkleminin [0, π) aralığında kaç çözümü vardır?', 3, '3x = π/4 + kπ.', (1, 2, 4, 6))
A_('cos 2x = 0 denkleminin en küçük pozitif çözümü kaçtır?', p4, [p2, p3, h('π', 8), 'π'], '2x = π/2.')
A_('sin(x/2) = 1 denkleminin en küçük pozitif çözümü kaçtır?', 'π', [p2, '2π', p4, '4π'], 'x/2 = π/2.')
S(T, 'sin x = cos x denkleminin [0, 2π) aralığındaki çözümlerinin toplamı kaçtır?', F(3, 2), 'π/4 + 5π/4.', (F(1, 2), F(1, 4), F(5, 4), F(7, 4)), yaz=lambda v: ond(v) + 'π', adim=F(1, 4))
S(T, 'cos x (cos x − 1) = 0 denkleminin [0, 2π) aralığında kaç çözümü vardır?', 3, '0, π/2, 3π/2.', (1, 2, 4, 5))
S(T, '2 sin² x − sin x = 0 denkleminin [0, 2π) aralığında kaç çözümü vardır?', 4, 'sin x = 0 ya da 1/2.', (1, 2, 3, 5))
A_('sin x = m − 2 denkleminin çözümü olması için m hangi aralıkta olmalıdır?', '[1, 3]', ['[−1, 1]', '[0, 2]', '[2, 4]', '[−3, −1]'], '−1 ≤ m − 2 ≤ 1.')
A_('4 cos² x = 3 denkleminin [0, π] aralığındaki çözüm kümesi hangisidir?', kume(p6, h('5π', 6)), [kume(p6), kume(p3, h('2π', 3)), kume(p6, h('11π', 6)), kume(p4, h('3π', 4))], 'cos x = ±√3/2.')
S(T, 'h(t) = 5 + 3 sin(πt/12) modelinde h = 8 ilk kez t kaç iken olur?', 6, 'sin = 1.', (3, 4, 12, 24))
S(T, 'Aynı modelde h = 5 eşitliği (0, 24] aralığında kaç kez sağlanır?', 2, 't = 12, 24.', (1, 3, 4, 6))
T.o(('Trigonometrik denklemler için', 'sin x = a’nın çözümü olması için |a| ≤ 1 gerekir.', 'tan x = a her gerçek a için çözülür.', 'cos x = a’nın genel çözümü x = α + kπ’dir.'), {1, 2}, 'Kosinüste ±α + 2kπ.')
A_('tan x = −√3 denkleminin [0, π) aralığındaki çözümü hangisidir?', h('2π', 3), [p3, h('5π', 6), h('3π', 4), p6], 'II. bölge.')
T.acik_uclu('2 cos x − √2 = 0 denklemi veriliyor.', [('cos x’i yalnız bırak.', 2), ('Genel çözümü yaz.', 4), ('[0, 4π) aralığındaki çözümleri listele.', 4)],
  'a) cos x = √2/2.<br>b) x = ±π/4 + 2kπ.<br>c) π/4, 7π/4, 9π/4, 15π/4.')
T.acik_uclu('Bir limanda su derinliği d(t) = 8 + 4 cos(πt/6) metredir (t: gece yarısından itibaren saat, 0 ≤ t &lt; 24). Gemi en az 10 m derinlik istiyor.', [('d(t) = 10 denklemini yaz ve cos değerini bul.', 3), ('Çözümleri bul.', 4), ('İlk 12 saatte geminin girebileceği saat aralıklarını yaz.', 3)],
  'a) cos(πt/6) = 1/2.<br>b) t = 2, 10, 14, 22.<br>c) [0, 2] ve [10, 12].')
K.bitir('Trigonometrik denklemlerde birim çember yol gösterir. sin x = a, cos x = a, tan x = a, genel çözüm, aralıkta çözüm, katlı açı ve problem örnekleri.', 'Birim çember, trigonometrik fonksiyonlar, denklem.', 'x = α + 2kπ', 'trigonometrik denklem ozeti')
