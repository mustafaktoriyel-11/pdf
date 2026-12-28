"""12. Sınıf 1. Dönem 2. Yazılı konu özeti (yeni düzen). Şekiller sekiller.py'den."""
import os,math
from fractions import Fraction as Fr
D0=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D0,'sekiller.py'),encoding='utf-8').read())
exec(open(os.path.join(D0,'../9-sinif-2-yazili-yeni/duzen.py'),encoding='utf-8').read())
OI=[]
def Sy(*a):OI.append(sayfa_(len(OI)+1,*a))
def kf(a,b):return f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
# 1
k=KD(-2.6,2.6,-.6,9.6,24,10.5)
g13=k.svg(k.taban(1,3)+k.ciz(lambda x:3**x,-2.4,2.05,YR)+k.nk(1,3,K,True,4.5)+k.yaz(1,3,'(1, 3)',K,28,4,11))
assert Fr(3)**-1==Fr(1,3) and math.log2(8)==3 and 3**2==9
Sy('Üstel ve Logaritma Grafiği','y = aˣ: (0, 1)’den geçer, görüntü (0, ∞). &nbsp;y = logₐx: (1, 0)’dan geçer, tanım (0, ∞). Birbirinin tersidir.',u1,
 tahta('y = aˣ, (3, 8) veriliyor; f(−2)?',('a³ = 8 → a = 2',''),('f(−2) = 2⁻² = 1/4',''),sek=o11),
 tahta('f(x) = 3ˣ, f⁻¹(81)?',('f⁻¹(x) = log₃x','tersi'),('3⁴ = 81',''),('f⁻¹(81) = 4','')),
 'Ters fonksiyon x ile y’nin yerini değiştirir; grafikler y = x’e göre simetrik olur.','y = (a − 2)ˣ üstel olsun diye a &gt; 2 yetmez: a ≠ 3 de olmalı.',
 sira(('y = aˣ grafiği (2, 9)’dan geçiyor. f(−1) = ?','1/3'),('y = log₂x grafiğinde x = 8 iken y = ?','3'),('Grafik y = aˣ ise f(2) = ?','9'),sekiller=('','',g13)))
# 2
assert math.log2(40/5)==3 and yakin(math.log(4,3)*math.log(81,4),4) and yakin(math.log10(20)+math.log10(5),2)
Sy('Logaritma Özellikleri','logₐb = c ⇔ aᶜ = b &nbsp;•&nbsp; a &gt; 0, a ≠ 1, b &gt; 0 &nbsp;•&nbsp; log: taban 10, ln: taban e',u2,
 tahta('log₂48 − log₂3',('= log₂(48 / 3)','bölüm → fark'),('= log₂16',''),('= 4','')),
 tahta('log₅4 · log₄125',('= log₅125','zincir'),('125 = 5³',''),('= 3','')),
 'Logaritma bir üs olduğu için çarpma toplamaya, bölme çıkarmaya döner.','log 4 + log 25 = log 29 değil, log 100 = 2’dir.',
 sira(('log₂40 − log₂5 = ?','3'),('log₃4 · log₄81 = ?','4'),('log 20 + log 5 = ?','2')))
# 3
assert 2**4==16 and Fr(1,3)**-3>9 and not Fr(1,3)**-2>9 and math.log(10-1,3)<=2+1e-9
Sy('Üstel ve Logaritmik Denklem, Eşitsizlik','Tabanları eşitle. a &gt; 1 ise yön aynı kalır, 0 &lt; a &lt; 1 ise yön değişir. Logaritmada önce tanım.',u3,
 tahta('4ˣ − 6·2ˣ + 8 = 0',('t = 2ˣ &gt; 0',''),('t² − 6t + 8 = 0',''),('t = 2, t = 4',''),('x = 1, x = 2',''),sek=o31),
 tahta('log₂(x − 3) ≤ 2',('x − 3 &gt; 0','tanım'),('x − 3 ≤ 4',''),('3 &lt; x ≤ 7',''),sek=o32),
 'a &gt; 1 iken üstel fonksiyon artan, 0 &lt; a &lt; 1 iken azalandır; yön bu yüzden değişir.','log x + log(x − 3) = 1 denkleminde −2 çözüm değildir; yalnız 5.',
 sira(('2ˣ⁺¹ = 16 ise x = ?','3'),('log₃(x − 1) ≤ 2 çözüm aralığı?','(1, 10]'),('(1/3)ˣ &gt; 9 çözümü?','x &lt; −2')))
# 4
assert 1000*1.2**2==1440 and 64*.5**3==8
Sy('Gerçek Hayat Modelleri','faiz: P(1 + r)ᵗ &nbsp;•&nbsp; bozunma: A₀·(½)ᵗᐟᵀ &nbsp;•&nbsp; pH = −log[H⁺]',u4,
 tahta('2000 TL, %10 faiz, 2 yıl',('2000 · 1,1²','her yıl ×1,1'),('= 2420 TL',''),sek=o41),
 tahta('[H⁺] = 2·10⁻⁶, pH?',('pH = −log(2·10⁻⁶)',''),('= −(0,3 − 6)','log 2 = 0,3'),('= 5,7',''),sek=o42),
 'Her adımda aynı oranla çarpılan büyüklük üstel olarak değişir.','Depremde M = 4’ten 6’ya genlik 2 kat değil, 10·10 = 100 kat artar.',
 sira(('1000 TL, yıllık %20 bileşik faizle 2 yıl sonra kaç TL?','1440'),('Yarı ömrü 5 gün olan 64 g maddeden 15 gün sonra kaç g kalır?','8'),('[H⁺] = 10⁻³ ise pH = ?','3')))
# 5
assert 5*5+1==26 and 2+3*3==11 and 3*9-7==20
Sy('Dizi ve İndirgeme Bağıntısı','aₙ genel terim, n pozitif tam sayı. İndirgeme: a₁ verilir, aₙ₊₁ = f(aₙ).',u5,
 tahta('aₙ = 2n² − n = 15, n?',('2n² − n − 15 = 0',''),('(2n + 5)(n − 3) = 0',''),('n = 3','n = −5/2 olmaz'),sek=o51),
 tahta('a₁ = 3, aₙ₊₁ = 2aₙ − 1, a₄?',('a₂ = 5, a₃ = 9',''),('a₄ = 2·9 − 1',''),('= 17',''),sek=o52),
 'İndirgeme bağıntısında her terim bir öncekinden üretilir.','n sıra numarasıdır; negatif ya da kesirli olamaz.',
 sira(('aₙ = n² + 1 ise a₅ = ?','26'),('a₁ = 2, aₙ₊₁ = aₙ + 3 ise a₄ = ?','11'),('aₙ = 3n − 7 dizisinde 20 kaçıncı terimdir?','9')))
# 6
assert 5+9*3==32 and 10-2*3==4 and sum(range(2,21,2))==110
Sy('Aritmetik Dizi',f'aₙ = a₁ + (n − 1)d &nbsp;•&nbsp; Sₙ = {kf("n","2")}(a₁ + aₙ) &nbsp;•&nbsp; a, b, c ardışık: 2b = a + c',u6,
 tahta('a₂ = 11, a₆ = 27, a₂₀?',('4d = 16 → d = 4',''),('a₂₀ = 11 + 18·4',''),('= 83',''),sek=o61),
 tahta('4 + 7 + … + 40',('(40 − 4)/3 + 1 = 13','terim sayısı'),('13·44 / 2',''),('= 286',''),sek=o62),
 'Baştan ve sondan eşit uzaklıktaki iki terimin toplamı hep aynıdır.','a₅ = a₁ + 5d değil, a₁ + 4d’dir.',
 sira(('a₁ = 5, d = 3 ise a₁₀ = ?','32'),('a₃ = 10, a₇ = 22 ise a₁ = ?','4'),('2 + 4 + … + 20 = ?','110')))
# 7
assert 2*3**3==54 and 48/6==2**3 and sum(2**i for i in range(6))==63
Sy('Geometrik Dizi',f'aₙ = a₁·rⁿ⁻¹ &nbsp;•&nbsp; Sₙ = a₁·{kf("rⁿ − 1","r − 1")} &nbsp;•&nbsp; a, b, c ardışık: b² = ac',u7,
 tahta('a₃ = 12, a₆ = 96, a₈?',('r³ = 8 → r = 2',''),('a₈ = 96·2²',''),('= 384',''),sek=o71),
 tahta('4 + 12 + 36 + …, S₅?',('r = 3',''),('4·(3⁵ − 1)/2',''),('= 484',''),sek=o72),
 'Her terim bir öncekinin r katıdır; araya giren adım sayısı r’nin üssü olur.','4, x, 25 geometrikse x = 29/2 değil; x² = 100.',
 sira(('a₁ = 2, r = 3 ise a₄ = ?','54'),('a₂ = 6, a₅ = 48 ise r = ?','2'),('1 + 2 + 4 + 8 + 16 + 32 = ?','63')))
# 8
def dik34():
    s=24;A=(0,0);B=(4*s,0);C=(4*s,-3*s)
    return svg(-12,-86,132,108,cok([A,B,C],'#f7f8ff',K,2)+da(B,A,C,8)+yay(A,B,C,20,CV)+et(48,13,'4',K,13)+et(108,-36,'3',K,13)+et(30,-9,'x',CV,13))
assert yakin(math.cos(2*math.atan(3/4)),7/25) and yakin(math.sin(math.radians(75)),(6**.5+2**.5)/4) and yakin(math.tan(math.atan(.5)+math.atan(1/3)),1)
Sy('Toplam–Fark ve İki Kat Açı','sin(a ± b), cos(a ± b), tan(a ± b) formüllerinde b = a alırsan iki kat açı çıkar.',u8,
 tahta('cos(a + b)?',('cos a cos b − sin a sin b',''),('15/17·3/5 − 8/17·4/5',''),('= 13/85',''),sek=o81),
 tahta('sin x = 5/13; sin 2x, cos 2x?',('sin 2x = 2·5/13·12/13',''),('= 120/169',''),('cos 2x = 1 − 2·25/169',''),('= 119/169',''),sek=o82),
 'Açıların toplamının sinüsü, sinüslerin toplamı değildir; iki parçanın katkısı ayrı hesaplanır.','tan 15° = tan 45° − tan 30° değildir; tan 15° = 2 − √3.',
 sira(('cos 2x = ?','7/25'),('sin 75° = ?','(√6 + √2)/4'),('tan a = 1/2, tan b = 1/3 ise tan(a + b) = ?','1'),sekiller=(dik34(),'','')))
# 9
Sy('Trigonometrik Denklem','sin: x = α + 2kπ ya da π − α + 2kπ &nbsp;•&nbsp; cos: x = ±α + 2kπ &nbsp;•&nbsp; tan, cot: x = α + kπ',u9,
 tahta('2 sin x = √3, [0, 4π)',('sin x = √3/2','α = π/3'),('k = 0: π/3, 2π/3',''),('k = 1: 7π/3, 8π/3',''),sek=o91),
 tahta('2sin²x − 3sin x + 1 = 0',('t = sin x',''),('t = 1 ya da t = ½',''),('[0°, 360°): 30°, 90°, 150°',''),sek=o92),
 'Trigonometrik fonksiyonlar periyodik olduğu için çözümler 2kπ (ya da kπ) ile tekrar eder.','sin 2x = 1 için tek çözüm 45° değil: 45° ve 225°.',
 sira(('[0, 2π) aralığında sin x = ½ çözümleri?','π/6, 5π/6'),('[0, 2π) aralığında cos x = −1 çözümü?','π'),('[0, 2π) aralığında tan x = √3 çözümleri?','π/3, 4π/3')))
# 10
def nok(x,y):
    g=KD(-5,5,-4,4,15);return g.svg(g.taban(xad=True)+g.nk(x,y,CV,True,5)+g.yaz(x,y,f'P({sayiyaz(x)}, {sayiyaz(y)})',CV,8 if y<0 else -8,-13,12))
assert 2*(0-3)+1==-5
Sy('Öteleme, Simetri, Dönme','x ekseni: (x, −y) • y ekseni: (−x, y) • orijin: (−x, −y) • y = x: (y, x) • 90° saat tersi: (−y, x)',u10,
 tahta('P(−5, 2): önce y = x, sonra 90° ↺',('y = x: (2, −5)',''),('(−y, x) = (5, 2)',''),sek=o101),
 tahta('y = 3x + 2, (2, 1) kadar ötele',('(0, 2) → (2, 3)','bir nokta taşı'),('eğim 3 kalır',''),('y = 3x − 3',''),sek=o102),
 'Öteleme doğrunun eğimini değiştirmez; yalnız geçtiği noktayı taşır.','T₂∘T₁’de önce T₁ uygulanır; sıra değişirse sonuç değişebilir.',
 sira(('P’nin x eksenine göre simetriği?','(2, 3)'),('P, orijin etrafında 90° saat yönü tersine döndürülürse?','(−1, 4)'),('y = 2x + 1 doğrusu 3 birim sağa ötelenirse?','y = 2x − 5'),
  sekiller=(nok(2,-3),nok(4,1),'')))
for i in (0,2,3,7,9):OI[i]=OI[i].replace('class="sekil"','class="sekil buyuk"',1)
CSS+='.pg.ilk .sekil.buyuk svg{max-height:150px}'
yaz_(os.path.join(D0,'konu-ozeti.html'),12,'Matematik','12-sinif-matematik-1-donem-2-yazili','Üstel ve logaritma • Denklem ve eşitsizlik • Modeller • Diziler • Toplam–fark ve iki kat açı • Trigonometrik denklem • Dönüşümler',OI)
print('tamam')
