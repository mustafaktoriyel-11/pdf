"""11. Sınıf 1. Dönem 2. Yazılı konu özeti (yeni düzen). Şekiller sekiller.py'den."""
import os,math
D0=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D0,'sekiller.py'),encoding='utf-8').read())
exec(open(os.path.join(D0,'../9-sinif-2-yazili-yeni/duzen.py'),encoding='utf-8').read())
exec(open(os.path.join(D0,'../yazili-akis/olcu.py'),encoding='utf-8').read())
CSS+='.pg.ilk .ss svg{max-height:100px}'
SY=[]
def Sy(*a):SY.append(sayfa_(len(SY)+1,*a))
def sk(pts,et_=(),ek=''):
    "çokgen + (nokta, yazı) etiketleri; sınırlar etiketlerden hesaplanır"
    o=cok(pts,'#f7f8ff',K,2)+ek+''.join(yazi(p,s,CV,13) for p,s in et_)
    a=list(pts)+[p for p,_ in et_]
    x0=min(p[0] for p in a)-16;y0=min(p[1] for p in a)-12;w=max(p[0] for p in a)+16-x0;h=max(p[1] for p in a)+12-y0
    return S(x0,y0,w,h,o)
def T(*r):return r
# 1
assert 8*5//2==20 and 540-(100+110+95+120)==115 and 1440//180+2==10
b5=duz(5,(60,60),50);m5=(60,60)
Sy('Çokgende Açı ve Köşegen','İç açılar toplamı (n − 2)·180° • Dış açılar toplamı 360° • <span style="white-space:nowrap">Köşegen sayısı n(n − 3)/2</span>',u1,
 tahta('yedigen',('(7 − 2)·180° = 900°','iç toplam'),('7·4 / 2 = 14','köşegen sayısı')),
 tahta('iç toplam 1980° ise n?',('1980 / 180 = 11','n − 2'),('n = 13',''),sek=o13),
 'Bir köşeden çizilen köşegenler çokgeni n − 2 üçgene ayırır.','n(n − 3) her köşegeni iki kez sayar; 2’ye bölmeyi unutma.',
 sira(('Kaç köşegeni vardır?','20'),('x kaç derece?','115°'),('İç açıları toplamı 1440° olan çokgen kaç kenarlıdır?','10'),
  sekiller=(sk(duz(8,(60,60),52)),sekil_(acgen((95,120,115,100,110),(78,62,66)),acilar=[(0,'95°'),(1,'120°'),(2,'x'),(3,'100°'),(4,'110°')]),'')))
# 2
assert 180-360/12==150 and 360/40==9
h6=duz(6,(60,60),44)
_h=acgen((120,)*6,(46,)*4);_d=(_h[1][0]+42,_h[1][1]);assert abs(derece(_h[1],_h[2],_d)-60)<1e-6
alt6=sekil_(_h,ek=ln(_h[1],_d,K,1.6,'4 3'),parca=[aci(_h[1],_h[2],_d,'x',CV,14)])
ex=(2*h6[1][0]-h6[0][0],2*h6[1][1]-h6[0][1])
Sy('Düzgün Çokgen','Dış açı = 360°/n &nbsp;•&nbsp; iç açı + dış açı = 180°',u2,
 tahta('iç açı 156° ise n?',('180° − 156° = 24°','dış açı'),('360 / 24 = 15','kenar sayısı'),sek=o61),
 tahta('altıgen döşeme yapar mı?',('3·120° = 360°','bir köşede'),('boşluk kalmaz','')),
 'Düzgün çokgende bütün dış açılar eşittir ve toplamları 360°’dir.','Beşgen döşeme yapmaz: 3·108° = 324°, 36° boşluk kalır.',
 sira(('Düzgün onikigenin bir iç açısı kaç derece?','150°'),('Bir dış açısı 40° olan düzgün çokgen kaç kenarlıdır?','9'),('Düzgün altıgende x kaç derece?','60°'),
  sekiller=('','',alt6)))
# 3
Sy('Dörtgen Ailesi','Kare ⊂ Dikdörtgen ⊂ Paralelkenar &nbsp;•&nbsp; Kare ⊂ Eşkenar dörtgen ⊂ Paralelkenar',u3,
 tahta('paralelkenarın bir açısı 90°',('karşı açı 90°','karşılar eşit'),('komşular 90°','toplam 180°'),('dikdörtgen olur','')),
 tahta('komşu kenarlar eşit',('karşı kenarlar eşit','paralelkenar'),('4 kenar eşit',''),('eşkenar dörtgen','')),
 'Ok yönünde yeni bir koşul eklenir; alttaki şekil üsttekinin bütün özelliklerini taşır.','Her dikdörtgen kare değildir; her kare dikdörtgendir.',
 sira(('Her kare bir eşkenar dörtgen midir?','Evet'),('Hem dikdörtgen hem eşkenar dörtgen olan şekil?','Kare'),('Köşegenleri dik olan her dörtgen eşkenar dörtgen midir?','Hayır')))
# 4
assert math.hypot(5,12)==13 and 3*60==180
pk=[(0,70),(140,70),(175,0),(35,0)];dk_=[(0,0),(120,0),(120,50),(0,50)]
O=(87.5,35);D4=[(0,52),(124.8,52),(124.8,0),(0,0)]
Sy('Paralelkenar Ailesinde Köşegen','Köşegenler birbirini ortalar. Dikdörtgende eşit, eşkenar dörtgende diktir. Komşu açılar toplamı 180°.',u4,
 tahta('komşu açı farkı 40°',('x + x + 40° = 180°',''),('x = 70°, diğeri 110°',''),sek=o41),
 tahta('[AE] açıortay, |EC| = ?',('|DE| = |AD| = 7','ikizkenar üçgen'),('|EC| = 12 − 7 = 5',''),sek=o42),
 'Karşılıklı kenarlar paralel olduğu için köşegenin oluşturduğu üçgenler eştir.','Paralelkenarda köşegenler eşit olmak zorunda değildir.',
 sira(('x kaç derece?','60°'),('Dikdörtgende köşegen uzunluğu x = ?','13'),('Paralelkenarda |AO| = 5 ise |AC| = ?','10'),
  sekiller=(sekil_(par_(120,76,60),'ABCD',acilar=[(0,'x'),(1,'2x')]),sekil_(D4,'ABCD',acilar=[(0,''),(1,''),(2,''),(3,'')],kenarlar=[(0,1,'12'),(1,2,'5')],parca=[(ln(D4[0],D4[2],XR,1.8)+et(60,14,'x',CV,14),None)]),
   sekil_(pk,'ABCD',parca=[(ln(O,pk[2],XR,1.8)+ln(pk[1],pk[3],YR,1.8)+ln(pk[0],O,CV,2.8)+nokta(O,K,True,2.6)+et(O[0]+1,O[1]-13,'O',K,13)+et(36,44,'5',CV,14),None)]))))
# 5
assert math.sqrt(25-9)==4 and (6+12)/2*4==36
ym=[(0,56),(168,56),(126,0),(42,0)]
h_=ln((42,0),(42,56),YR,1.6,'4 3')
ysk=lambda e: sk(ym,e,h_)
Sy('Yamuk ve Deltoit','İkizkenar yamukta köşegenler eşittir. Deltoitte köşegenler diktir; yalnız biri ortalanır.',u5,
 tahta('yamuk: h ve alan?',('(14 − 8)/2 = 3','taban çıkıntısı'),('h = √(25 − 9) = 4',''),('alan = 11·4 = 44',''),sek=o51),
 tahta('deltoit: |AB| = ?',('|AB| = √(3² + 6²)','dik üçgen'),('= √45 = 3√5',''),sek=o52),
 'İkizkenar yamukta dik inmeler iki eş dik üçgen ayırır; tabanların farkı ikiye bölünür.','Deltoitte iki köşegen de ortalanmaz; yalnız biri ortalanır.',
 sira(('h kaç?','4'),('Alan kaç?','36'),('İkizkenar yamukta x kaç derece?','110°'),
  sekiller=(sekil_(ym,'ABCD',kenarlar=[(2,3,'6'),(0,1,'12'),(0,3,'5'),(1,2,'5')],parca=[yuks(ym,'h',YR,14)]),
   sekil_(ym,'ABCD',kenarlar=[(2,3,'6'),(0,1,'12')],esitler=[(0,3,1),(1,2,1)],parca=[yuks(ym,'4',YR,14)]),sekil_(yam_(150,100,25*math.tan(math.radians(70))),'ABCD',acilar=[(0,'70°'),(3,'x')],esitler=[(0,3,1),(1,2,1)]))))
# 6
assert .5*6*8*.5==12 and 10*24/2==120 and (5+11)/2*4==32
es=[(0,40),(100,0),(200,40),(100,80)]
ym2=[(0,56),(132,56),(96,0),(36,0)]
kg=[(0,45),(62,0),(150,40),(70,90)]
E24=[(0,32.5),(78,65),(156,32.5),(78,0)]
_o=(60,45);_u=(math.cos(math.radians(30)),-math.sin(math.radians(30)));K4=[(0,45),(_o[0]-_u[0]*70,_o[1]-_u[1]*70),(132,45),(_o[0]+_u[0]*106,_o[1]+_u[1]*106)]
assert yakin(math.dist(K4[0],K4[2])/math.dist(K4[1],K4[3]),6/8) and abs(derece(_o,K4[2],K4[3])-30)<1e-6
kos30=sekil_(K4,parca=[(ln(K4[0],K4[2],XR,1.8)+ln(K4[1],K4[3],YR,1.8),None),aci(_o,K4[2],K4[3],'30°'),(et(K4[2][0]+28,45,'e = 6',XR,13),(K4[2][0]+28,45,46,12)),(et(K4[3][0]+28,K4[3][1]-2,'f = 8',YR,13),(K4[3][0]+28,K4[3][1]-2,46,12))])
Sy('Dörtgende Alan','A = ½·e·f·sin θ &nbsp;•&nbsp; köşegenler dikse A = e·f/2 &nbsp;•&nbsp; yamuk: (a + c)/2·h',u6,
 tahta('e = 8, f = 10, θ = 150°',('sin 150° = ½',''),('½·8·10·½ = 20','alan'),sek=o61b),
 tahta('eşkenar dörtgen: kenar 10, e = 16',('√(10² − 8²) = 6','f/2'),('16·12 / 2 = 96','alan'),sek=o62),
 'Köşegenler dörtgeni dört üçgene ayırır; alanları toplanınca ½·e·f·sin θ çıkar.','Kenarı 10 olan her eşkenar dörtgenin alanı 100 değildir.',
 sira(('e = 6, f = 8, θ = 30°. Alan kaç?','12'),('Köşegenleri 10 ve 24. Alan kaç?','120'),('Alan kaç?','32'),
  sekiller=(kos30,sekil_(E24,ek=ln(E24[0],E24[2],XR,1.6)+ln(E24[1],E24[3],YR,1.6)+da((78,32.5),E24[2],E24[3],7),parca=[olcu(E24[0],E24[2],'24',44,XR),olcu(E24[1],E24[3],'10',-90,YR)]),
   sekil_(yam_(143,65,52,30),'ABCD',kenarlar=[(2,3,'5'),(0,1,'11')],parca=[yuks(yam_(143,65,52,30),'4',YR,14)]))))
# 7
def serp(pts):
    o=okuc((0,70),(130,70),EKS,1.3,6)+okuc((0,70),(0,0),EKS,1.3,6)+''.join(nokta(p,XR,True,3.4) for p in pts)
    return S(-6,-4,142,80,o)
Sy('Serpilme ve Korelasyon','−1 ≤ r ≤ 1 &nbsp;•&nbsp; işaret yönü, |r| gücü gösterir.',u7,
 tahta('araç yaşı ve fiyatı',('yaş artar, fiyat düşer','yön negatif'),('noktalar doğruya yakın','güçlü'),('r, −1’e yakın',''),sek=o71),
 tahta('−0,6 mı 0,35 mi güçlü?',('|−0,6| = 0,6','işarete bakma'),('0,6 > 0,35',''),('−0,6 daha güçlü',''),sek=o72),
 '|r| 1’e yaklaştıkça noktalar bir doğrunun çevresinde toplanır.','Güçlü ilişki neden göstermez; r yüzde de değildir.',
 sira(('r = −0,8 ve r = 0,5’ten hangisi daha güçlü?','−0,8'),('r’nin işareti nedir?','negatif'),('Çalışma süresi arttıkça puan artıyorsa r’nin işareti?','pozitif'),
  sekiller=('',serp([(12,10),(30,18),(44,30),(62,34),(80,48),(98,50),(115,62)]),'')))
# 8
assert 750-2*360==30
def bc_(a,etk):
    O_=(60,60);Q=P(O_,44,a)
    o=okuc((6,60),(118,60),EKS,1.3,6)+okuc((60,116),(60,4),EKS,1.3,6)+cember(O_,44,K,1.6)+ln(O_,Q,CV,2)+nokta(Q,CV,True,4)
    o+=aci(O_,(110,60),Q,'θ',XR,14,17)[0]+et(118,72,'x',K,12)+et(70,8,'y',K,12)
    return S(-44,0,194,120,o+et(Q[0]-7,Q[1]-9,etk,CV,12,'end'))
assert yakin(math.cos(math.radians(120)),-.5) and yakin(math.sin(math.radians(120)),3**.5/2)
Sy('Birim Çember','180° = π rad &nbsp;•&nbsp; P(cos θ, sin θ) &nbsp;•&nbsp; sin²x + cos²x = 1 &nbsp;•&nbsp; tan x = sin x / cos x',u8,
 tahta('1110° esas ölçü',('1110° − 3·360° = 30°',''),('30°·π/180° = π/6','radyan'),sek=o81),
 tahta('cos x = −5/13, III. bölge',('sin²x = 144/169','1 − 25/169'),('sin x = −12/13','III. bölgede eksi'),('tan x = 12/5',''),sek=o82),
 'Yarıçap 1 olduğundan dik üçgenin kenarları doğrudan cos θ ve sin θ olur.','sin 210° = +½ değil, −½’dir (III. bölge).',
 sira(('750°’nin esas ölçüsü?','30°'),('sin x = 3/5 ve x II. bölgede ise cos x = ?','−4/5'),('θ açısı kaç derece?','120°'),
  sekiller=('','',bc_(120,'(−½, √3/2)'))))
# 9
def gr(f):
    X_=lambda t:16+t*32;Y_=lambda v:50-v*13
    o=okuc((16,Y_(0)),(232,Y_(0)),EKS,1.3,6)+okuc((16,100),(16,0),EKS,1.3,6)+egri(f,0,2*math.pi,X_,Y_,YR)
    for t,s_ in ((math.pi,'π'),(2*math.pi,'2π')):o+=ln((X_(t),Y_(0)-3),(X_(t),Y_(0)+3),EKS,1.3)+yazi((X_(t)+(-8 if s_=='π' else 10),Y_(0)+14),s_,K,11)
    for v,s_ in ((3,'3'),(-3,'−3')):o+=kes((16,Y_(v)),(216,Y_(v)),GRI,1,'2 4')+yazi((5,Y_(v)),s_,K,11)
    return S(-4,-4,242,112,o)
Sy('Trigonometrik Grafikler','g(x) = k·sin(mx + r) + s: en büyük s + |k|, en küçük s − |k|, T = 2π/|m|. tan ve cot’ta T = π/|m|.',u9,
 tahta('y = 5 + 3cos(πt/4)',('en büyük 8, en küçük 2','5 ± 3'),('T = 2π ÷ π/4 = 8',''),('y = 5 → t = 2, t = 6',''),sek=o91),
 tahta('y = 2cos(x − π/6) + 1',('π/6 sağa, 1 yukarı','öteleme'),('en büyük 3, en küçük −1',''),('sıfırlar 5π/6, 3π/2',''),sek=o92),
 'Sinüs ve kosinüs −1 ile 1 arasında kalır; k genliği, s merkez çizgisini belirler.','sin(2x + π/3) grafiği π/3 değil, π/6 sola kayar.',
 sira(('y = 2 + 4sin 2x’in en büyük değeri?','6'),('y = 2 + 4sin 2x’in periyodu?','π'),('Grafik y = k·sin x ise k kaç?','3'),
  sekiller=('','',gr(lambda t:3*math.sin(t)))))
# 10
Sy('Trigonometrik Denklem','sin x = sin α: x = α + 2kπ ya da π − α + 2kπ &nbsp;•&nbsp; cos: x = ±α + 2kπ &nbsp;•&nbsp; tan, cot: x = α + kπ',u10,
 tahta('sin 2x = ½, [0, π]',('2x = π/6 ya da 5π/6',''),('x = π/12 ya da 5π/12',''),sek=o101),
 tahta('2cos²x + cos x = 0, [0, 2π]',('cos x(2cos x + 1) = 0','çarpan'),('cos x = 0: π/2, 3π/2',''),('cos x = −½: 2π/3, 4π/3',''),sek=o102),
 'Birim çemberde aynı sinüs ya da kosinüs değerini veren iki ayrı nokta vardır.','Denklemi cos x’e bölme; çarpanlara ayır, yoksa kök kaybedersin.',
 sira(('[0, 2π] aralığında sin x = √3/2 çözümleri?','π/3, 2π/3'),('[0, 2π] aralığında cos x = 0 çözümleri?','π/2, 3π/2'),('[0, 2π] aralığında tan x = 1 çözümleri?','π/4, 5π/4')))
for i in (2,7,8):SY[i]=SY[i].replace('class="sekil"','class="sekil buyuk"',1)
yaz_(os.path.join(D0,'konu-ozeti.html'),11,'Matematik','11-sinif-matematik-1-donem-2-yazili','Çokgenler • Dörtgenler • Yamuk ve deltoit • Alan • Serpilme ve korelasyon • Birim çember • Trigonometrik grafikler • Denklemler',SY)
print('tamam')
