K = Konu(10, 'trigonometrik-oranlar', 'Dik Üçgende Trigonometri', ['sin, cos', 'tan, cot', '30° 45° 60°', 'Özdeşlikler', 'Tümler açı', 'Kenar bulma', 'Yükseklik ölçme'], 151, 1001,
         testalt=['sin ve cos', 'tan ve cot', 'Özel açılar', 'Özdeşlikler', 'Tümler açı', 'Uygulama'])
k = K.kutu
def du(a='', b='', c='', al='α', w=240):
    """dik açı sağ altta; a karşı, b komşu, c hipotenüs."""
    s = Sek(w, 140); A, B, C = (35, 112), (w - 55, 112), (w - 55, 20)
    s.cok([A, B, C]); s.dikaci(B, A, C); s.aci(A, B, C, al, 24, mr=40)
    if a: s.kenar(B, C, a, A)
    if b: s.kenar(A, B, b, C)
    if c: s.kenar(A, C, c, B)
    return s.svg()
k('Sinüs ve Kosinüs', 'sin α = karşı / hipotenüs &nbsp;•&nbsp; cos α = komşu / hipotenüs',
  du('karşı', 'komşu', 'hipotenüs'), 'Aynı açılı dik üçgenler benzerdir; bu yüzden oranlar üçgenin büyüklüğüne bağlı değildir.',
  ('Karşı 3, komşu 4, hipotenüs 5 ise sin α ve cos α?', ['sin α = 3/5', 'cos α = 4/5'], '3/5 ve 4/5'),
  ('sin α = 0,6 ve hipotenüs 20 ise karşı kenar?', ['20 · 0,6'], '12'),
  [('5-12-13 üçgeninde küçük açının sinüsü?', '5/13'), ('cos α = 1/2, hipotenüs 14: komşu?', '7'), ('sin α 1’den büyük olabilir mi?', 'Hayır')],
  ('Karşı kenar hep aynı mı?', 'Karşı ve komşu, seçilen açıya göre değişir.', 'Hep aynı', 'Açıya göre'))
k('Tanjant ve Kotanjant', 'tan α = karşı / komşu &nbsp;•&nbsp; cot α = komşu / karşı &nbsp;•&nbsp; tan α · cot α = 1',
  du('3', '4', '5'), 'Tanjant bir rampanın dikliğini ölçer: yatay 1 birimde ne kadar yükseldiğini söyler.',
  ('Şekilde tan α ve cot α kaçtır?', ['3/4 ve 4/3'], '3/4, 4/3'),
  ('tan α = 5/12 ise hipotenüs 26 olan üçgende karşı kenar?', ['kenarlar 5k, 12k, 13k', 'k = 2'], '10'),
  [('tan α = 2, komşu 6: karşı?', '12'), ('cot α = 3 ise tan α?', '1/3'), ('%10 eğimde tan α?', '0,1')],
  ('tan α = komşu/karşı mı?', 'O oran kotanjanttır.', 'komşu/karşı', 'karşı/komşu'))
def ozel():
    s = Sek(300, 150)
    A, B, C = (20, 120), (100, 120), (100, 40); s.cok([A, B, C]); s.dikaci(B, A, C); s.aci(A, B, C, '45°', 20, mr=36); s.kenar(A, B, '1', C); s.kenar(B, C, '1', A); s.kenar(A, C, '√2', B)
    D, E, F_ = (170, 120), (240, 120), (240, 120 - 70 * 3**.5 * .8); s.cok([D, E, F_]); s.dikaci(E, D, F_); s.aci(D, E, F_, '60°', 18, mr=32); s.kenar(D, E, '1', F_); s.kenar(E, F_, '√3', D); s.kenar(D, F_, '2', E); return s.svg()
k('30°, 45°, 60° Oranları', 'İkizkenar dik üçgen (1, 1, √2) ve yarım eşkenar üçgen (1, √3, 2) oranları verir.',
  ozel() + tab(['', '30°', '45°', '60°'], ['sin', '1/2', '√2/2', '√3/2'], ['cos', '√3/2', '√2/2', '1/2'], ['tan', '√3/3', '1', '√3']),
  'Eşkenar üçgen yükseklikle ikiye bölününce 30-60-90 üçgeni çıkar.',
  ('sin 30° + cos 60° kaçtır?', ['1/2 + 1/2'], '1'),
  ('tan² 60° − tan 45° kaçtır?', ['3 − 1'], '2'),
  [('2 · sin 30°?', '1'), ('sin² 45°?', '1/2'), ('tan 30° · tan 60°?', '1')],
  ('sin 60° = 2 · sin 30° mu?', 'Sinüs açıyla orantılı değildir.', '1', '√3/2'))
k('Temel Özdeşlikler', 'sin² α + cos² α = 1 &nbsp;•&nbsp; tan α = sin α / cos α',
  formul('(a/c)² + (b/c)² = (a² + b²)/c² = 1'),
  'Pisagor bağıntısının iki tarafını c²’ye bölünce ilk özdeşlik çıkar.',
  ('sin α = 3/5 ise cos α (α dar)?', ['cos² α = 1 − 9/25 = 16/25'], '4/5'),
  ('(sin α + cos α)² − 2 sin α cos α ifadesi?', ['sin² α + cos² α'], '1'),
  [('1 − cos² α?', 'sin² α'), ('cos α = 5/13 ise sin α?', '12/13'), ('tan α · cos α?', 'sin α')],
  ('sin α + cos α = 1 mi?', 'Özdeşlikte kareler toplanır.', 'sin α + cos α', 'sin² α + cos² α'))
k('Tümler Açılar', 'α + β = 90° ise sin α = cos β ve tan α = cot β.',
  du('a', 'b', 'c') + liste_('diğer dar açı: 90° − α'),
  'Bir açının karşı kenarı, tümler açısının komşu kenarıdır.',
  ('sin 20° = cos x ise x (dar) kaçtır?', ['90 − 20'], '70°'),
  ('tan 35° · tan 55° kaçtır?', ['tan 55° = cot 35°'], '1'),
  [('cos 80° = sin ?', '10°'), ('sin² 25° + sin² 65°?', '1'), ('cot 40° = tan ?', '50°')],
  ('sin(90° − α) = sin α mı?', 'Tümler açıda sinüs kosinüse döner.', 'sin α', 'cos α'))
k('Kenar ve Yükseklik Bulma', 'Bilinen kenarla istenen kenarı birleştiren oranı seç.',
  du('h', '20 m', '', '30°') + liste_('h = 20 · tan 30° = 20√3/3 m'),
  'Ulaşılamayan yükseklik, ölçülebilen uzaklık ve açıyla hesaplanır.',
  ('Yerle 30° yapan 10 m’lik rampa kaç m yükselir?', ['10 · sin 30°'], '5 m'),
  ('Kuleden 50 m uzakta tepeye bakış açısı 45° ise kule yüksekliği (göz hizasından)?', ['50 · tan 45°'], '50 m'),
  [('8 m merdiven yerle 60°: ayağın duvara uzaklığı?', '4 m'), ('Aynı merdivenin ulaştığı yükseklik?', '4√3 m'), ('12 m gölge, güneş 45°: boy?', '12 m')],
  ('Her soruda sinüs kullanmak', 'Hipotenüs işin içinde değilse tanjant seçilir.', 'sin', 'tan'))

T = K.T
def Q_(m, v, coz, yanlis, sek=''):
    T.m(m, v, yanlis, coz, sekil=sek)
Q_('Şekildeki dik üçgende sin α kaçtır?', kesir(8, 17), '8/17.', [kesir(15, 17), kesir(8, 15), kesir(15, 8), kesir(17, 8)], du('8', '15', '17'))
Q_('Aynı kenarlara (8, 15, 17) göre cos α kaçtır?', kesir(15, 17), 'komşu/hipotenüs.', [kesir(8, 17), kesir(15, 8), kesir(8, 15), kesir(17, 15)])
Q_('Dik kenarları 7 (karşı) ve 24 (komşu) olan üçgende sin α kaçtır?', kesir(7, 25), 'Hipotenüs 25.', [kesir(24, 25), kesir(7, 24), kesir(24, 7), kesir(25, 7)])
Q_('tan α = 3/4 olan dar α açısı için cos α kaçtır?', kesir(4, 5), '3-4-5 üçgeni.', [kesir(3, 5), kesir(4, 3), kesir(5, 4), kesir(3, 4)])
S(T, 'sin α = 5/13 ve hipotenüs 39 ise komşu kenar kaçtır?', 36, 'Kenarlar 15, 36, 39.', (15, 30, 34, 37))
Q_('sin 30° + tan 45° ifadesinin değeri kaçtır?', kesir(3, 2), '1/2 + 1.', ['1', '2', kesir(1, 2), '√3'])
Q_('cos 30° · tan 60° ifadesinin değeri kaçtır?', kesir(3, 2), '√3/2 · √3.', ['√3', kesir(1, 2), '3', kesir('√3', 2)])
Q_('sin² 60° + cos² 45° ifadesinin değeri kaçtır?', kesir(5, 4), '3/4 + 1/2.', ['1', kesir(3, 4), kesir(3, 2), kesir(7, 4)])
Q_('sin α = 2/3 olan dar açı için cos α kaçtır?', kesir('√5', 3), '1 − 4/9 = 5/9.', [kesir(1, 3), kesir('√13', 3), kesir(5, 9), kesir('√5', 2)])
Q_('(1 − sin² x) / cos x ifadesi (x dar) neye eşittir?', 'cos x', 'Pay cos² x.', ['sin x', 'tan x', '1', 'cot x'])
Q_('tan x · cos x + sin x ifadesi neye eşittir?', '2 sin x', 'tan x · cos x = sin x.', ['sin x', '2 cos x', 'sin² x', 'tan x'])
S(T, 'cos 42° = sin x ve x dar açı ise x kaç derecedir?', 48, '90 − 42.', (42, 58, 132, 38), yaz=lambda v: ond(v) + '°')
S(T, 'tan(2x) = cot 30° ve 2x dar açı ise x kaç derecedir?', 30, '2x = 60.', (15, 45, 60, 20), yaz=lambda v: ond(v) + '°')
Q_('sin² 17° + sin² 73° toplamı kaçtır?', '1', 'sin 73° = cos 17°.', ['0', '2', kesir(1, 2), 'sin 34°'])
S(T, 'Yerle 30° açı yapan bir uçurtma ipi 60 m’dir. Uçurtmanın yüksekliği kaç m’dir?', 30, '60 · sin 30°.', (20, 45, 52, 40))
Q_('Bir ağaçtan 15 m uzaktaki yerdeki noktadan tepeye bakış açısı 60°’dir. Ağacın boyu kaç m’dir?', '15√3', 'h = 15 · tan 60°.', ['5√3', '15', '30', kesir('15√3', 2)])
S(T, 'Ayağı duvardan 3 m uzakta olan merdiven yerle 60° açı yapıyor. Merdivenin boyu kaç m’dir?', 6, '3 / cos 60°.', (4, 5, 8, 9))
T.o(('α dar açı olmak üzere α büyüdükçe', 'sin α artar.', 'cos α azalır.', 'tan α azalır.'), {1, 2}, 'tan α da artar.')
S(T, 'ABC dik üçgeninde (m(B) = 90°) tan A = 1 ve |AB| = 7 ise |BC| kaçtır?', 7, 'İkizkenar dik üçgen.', (5, 6, 14, 10))
Q_('sin α = cos α olan dar α açısı için sin α · cos α kaçtır?', kesir(1, 2), 'α = 45°: (√2/2)².', ['1', kesir(1, 4), kesir('√2', 2), kesir('√3', 4)])
T.acik_uclu('α dar açısı için tan α = 5/12 veriliyor.', [('Uygun bir dik üçgen çizip hipotenüsü bul.', 3), ('sin α ve cos α değerlerini yaz.', 3), ('sin² α + cos² α = 1 olduğunu bu değerlerle doğrula.', 4)],
  'a) 13.<br>b) 5/13, 12/13.<br>c) 25/169 + 144/169 = 1.')
T.acik_uclu('Deniz kıyısındaki 40 m yüksekliğindeki fenerden bir tekneye, yatayla 30° açıyla aşağı bakılıyor.', [('Durumu bir dik üçgenle göster; teknedeki açıyı yaz.', 3), ('Teknenin fenerin dibine uzaklığını bul.', 4), ('Gözlemci ile tekne arasındaki doğrudan uzaklığı bul.', 3)],
  'a) Teknedeki açı 30° (iç ters açı).<br>b) 40 / tan 30° = 40√3 m.<br>c) 40 / sin 30° = 80 m.')
K.bitir('Dik üçgende sinüs, kosinüs, tanjant ve kotanjant, açıyla kenar oranlarını birbirine bağlar. Oranların tanımını, özel açıları, temel özdeşlikleri ve yükseklik ölçmeyi anlatıyorum.', 'Pisagor teoremi, benzer üçgenler, köklü sayılar.', 'sin²α + cos²α = 1', 'dik ucgende trigonometri')
