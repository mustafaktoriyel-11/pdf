from mlib import *
AD='Tümevarım'; G='Sayılar ve Cebir'
O=Ozet(AD,'İlke: ilk adım ve geçiş • Toplam formülleri<br>Bölünebilme • Eşitsizlikler • Hanoi kuleleri')
b=ln(20,120,540,120,'#444',1.6)
for i in range(9):
    x0=40+i*46; a=[62,48,34,20,8,0,0,0,0][i]; h=74; dx=h*m.sin(m.radians(a)) if False else 0
    import math as m
    ca,sa=m.cos(m.radians(a)),m.sin(m.radians(a)); p=[(0,0),(10,0),(10,-h),(0,-h)]; b+=pg([(x0+10+(u-10)*ca-v*sa,120+(u-10)*sa+v*ca) for u,v in p],'#fcf1f3' if i else '#fff0c9',K if i else TR,2)
b+=ok(14,34,42,56,TR)+tx(30,24,'1',16,TR)+tx(250,24,'k. taş (k + 1). taşı devirirse',14,D)+tx(490,24,'hepsi devrilir',14,TR)
O.sayfa('İlke: Domino Taşları','İlk taş devrilir + her taş sonrakini devirir = hepsi devrilir',svg((4,6,560,124),b,490),['1. adım: n = 1 için doğru','2. adım: k için doğruysa k + 1 için de doğru'],2,
('Toplam','1 + 2 + … + n = {n(n + 1)|2} olduğunu göster.',[('n = 1: 1 = {1 · 2|2}','ilk taş'),('{k(k + 1)|2} + (k + 1)','k doğru, k + 1 ekle'),('= {(k + 1)(k + 2)|2}','k + 1 için de doğru')]),
('Ne kabul ediyoruz?','2. adımda neyi varsayar, neyi gösteririz?',[('Varsayılan: k için doğru','tek bir k'),('Gösterilen: k + 1 için doğru','bir sonraki')]),
'n = 1 doğru, geçişle n = 2 doğru, yine geçişle n = 3 doğru… Zincir bütün sayılara ulaşır.',
'İlk adımı atlamak. İlk taş devrilmezse geçiş doğru olsa bile hiçbir taş devrilmez.',
ss(('1 + 2 + 3 + … + 40 kaçtır?','820',820),('1 + 2 + … + n = 55 ise n kaçtır?','10',10),('İfade n ≥ 5 için gösterilecekse ilk adımda n kaç alınır?','5',5)))
b=''
R_=['#f7dfe5','#fff3dc','#f2c9d3','#fde6b8','#fcf1f3']; s=26
for i in range(5):
    for j in range(5): b+=rc(20+i*s,16+(4-j)*s,s,s,R_[max(i,j)],K,1.2)
for i in range(5): b+=tx(20+i*s+13,16+4*s-i*s+18,str(2*i+1),13,K)
b+=yz(190,44,'1 + 3 + 5 + 7 + 9 = 25 = 5²',K,16)+yz(190,74,'Her köşebent bir sonraki tek sayıdır.',D,14)+yz(190,104,'k² + (2k + 1) = (k + 1)²',TR,16)
O.sayfa('Toplam Formülleri','k. toplama sıradaki terimi ekle',svg((12,10,500,140),b,460),['1 + 3 + … + (2n − 1) = n²','1² + 2² + … + n² = {n(n + 1)(2n + 1)|6}'],2,
('Tek sayılar','1 + 3 + 5 + … + (2n − 1) = n² olduğunu göster.',[('n = 1: 1 = 1²','ilk adım'),('k² + (2k + 1)','sıradaki tek sayı'),('= (k + 1)²','geçiş tamam')]),
('Kuvvetler',f'1 + 2 + 4 + … + 2{us("n − 1")} = 2{us("n")} − 1 olduğunu göster.',[('n = 1: 1 = 2 − 1','ilk adım'),(f'(2{us("k")} − 1) + 2{us("k")}','sıradaki terim'),(f'= 2{us("k + 1")} − 1','geçiş tamam')]),
'Şekilde 4 × 4 kareye 9 birimlik köşebent eklenince 5 × 5 kare olur. Tümevarım bu büyütmenin yazılı hâlidir.',
'Eklenecek terimi yanlış yazmak. (k + 1). terim, formülde n yerine k + 1 yazılarak bulunur.',
ss(('1 + 3 + 5 + … + 39 kaçtır?','400',400),('1² + 2² + … + 10² kaçtır?','385',385),(f'1 + 2 + 4 + … + 2{us("9")} kaçtır?','1023',1023)))
b=tablo(24,14,[['n','1','2','3','4','5'],['4ⁿ − 1']+[str(4**i-1) for i in range(1,6)],['÷ 3']+[str((4**i-1)//3) for i in range(1,6)]],74,32,hl=((2,1),(2,2),(2,3),(2,4),(2,5)))
O.sayfa('Bölünebilme','k + 1’li ifadenin içinde k’lı ifadeyi ara',svg((16,8,460,108),b,430),[f'4{us("k + 1")} − 1 = 4 · (4{us("k")} − 1) + 3'],1,
('3 ile',f'4{us("n")} − 1, her n için 3’e bölünür mü?',[('n = 1: 3','ilk adım'),(f'4 · (4{us("k")} − 1) + 3','k + 1’i düzenle'),('3’ün katı + 3’ün katı','geçiş tamam')]),
('6 ile','n³ − n, her n için 6’ya bölünür mü?',[('n = 1: 0','ilk adım'),('(k³ − k) + 3k(k + 1)','k + 1’i aç'),('k(k + 1) çifttir','3 ile çarpımı 6’nın katı')]),
'İlk parça varsayım gereği bölünür, ikinci parça açıkça bölünür. Toplamları da bölünür.',
'Birkaç n deneyip “hep doğru” demek. n² + n + 41 ilk 39 sayıda asal verir ama n = 40’ta vermez.',
ss((f'7{us("n")} − 1 her n için hangi en büyük sayıya bölünür?','6',6),(f'9{us("n")} − 1 her n için hangi en büyük sayıya bölünür?','8',8),(f'5{us("n")} + 3 her n için hangi en büyük sayıya bölünür?','4',4)))
from math import gcd
from functools import reduce
ebob=lambda f,a=1:reduce(gcd,[f(n) for n in range(a,a+30)])
assert ebob(lambda n:7**n-1)==6 and ebob(lambda n:9**n-1)==8 and ebob(lambda n:5**n+3)==4 and all((n**3-n)%6==0 for n in range(50)) and all(sp.isprime(n*n+n+41) for n in range(40)) and not sp.isprime(1681)
p=Pl(330,150,(0,6.3),(0,40),ad=('n','')); p.f(lambda v:2**v,0,5.3).f(lambda v:v*v,0,6.3,TR)
for i in range(1,6): p.n(i,2**i,K).n(i,i*i,TR)
p.i(*[(i,str(i)) for i in range(1,7)]).l(5.3,39.4,ts('2','n'),12,8,K,15,'start').l(6.3,39.7,'n²',8,14,TR,15,'start')
O.sayfa('Eşitsizlikler','Eşitsizlik her zaman 1’den başlamaz',p.yaz(30,420),[],1,
('Hangi n’den sonra?',f'2{us("n")} &gt; n² eşitsizliği hangi doğal sayıdan başlayarak hep doğrudur?',[('n = 2, 3, 4: yanlış','4, 8, 16 ile 4, 9, 16'),('n = 5: 32 &gt; 25','ilk adım 5')]),
('Geçiş',f'n ≥ 5 için 2{us("n")} &gt; n² olduğunu göster.',[(f'2{us("k + 1")} = 2 · 2{us("k")} &gt; 2k²','iki katını al'),('2k² ≥ (k + 1)²','k ≥ 5 iken doğru'),(f'2{us("k + 1")} &gt; (k + 1)²','geçiş tamam')]),
'n bir artınca sol taraf 2 katına çıkar; n² ise (1 + {1|n})² katına çıkar. n ≥ 5 iken bu kat 2’den küçüktür.',
'İlk adımı yanlış yerden başlatmak. n = 1 için doğru olması n = 3 için doğru olduğunu göstermez.',
ss((f'2{us("n")} &gt; 10n eşitsizliği hangi doğal sayıdan başlayarak hep doğrudur?','6',6),(f'n! &gt; 2{us("n")} eşitsizliği hangi doğal sayıdan başlayarak hep doğrudur?','4',4),(f'3{us("n")} &gt; n³ eşitsizliği hangi doğal sayıdan başlayarak hep doğrudur?','4',4)))
import math as m
bas=lambda f:max([n for n in range(0,60) if not f(n)],default=-1)+1
assert bas(lambda n:2**n>n*n)==5 and bas(lambda n:2**n>10*n)==6 and bas(lambda n:m.factorial(n)>2**n)==4 and bas(lambda n:3**n>n**3)==4
b=ln(20,130,420,130,'#444',2)
for i in range(3): b+=ln(90+i*130,130,90+i*130,40,'#444',4)
for i,(w,c1) in enumerate(((104,'#7A1230'),(80,'#A61E45'),(56,'#F2B84B'))): b+=rc(90-w/2,112-i*18,w,17,c1,'#fff',1,6)
b+=yz(440,60,'3 disk: 7 hamle',K,15)+yz(440,86,'4 disk: 15 hamle',K,15)+yz(440,114,ts('n disk: 2','n',' − 1'),TR,16)+tx(90,150,'1',13,D)+tx(220,150,'2',13,D)+tx(350,150,'3',13,D)
O.sayfa('Hanoi Kuleleri','n disk için: üsttekileri taşı, en büyüğü taşı, diğerlerini üstüne taşı',svg((12,30,590,128),b,500),['hamle(n + 1) = 2 · hamle(n) + 1'],1,
('Neden?',f'n disk 2{us("n")} − 1 hamlede taşınır mı?',[('n = 1: 1 hamle','ilk adım'),(f'2 · (2{us("k")} − 1) + 1','iki kez k disk, bir kez büyük'),(f'= 2{us("k + 1")} − 1','geçiş tamam')]),
('Kaç hamle?','10 disk en az kaç hamlede taşınır?',[(f'2{us("10")} − 1','formül'),('1023','hamle')]),
'En büyük disk ancak üstündeki bütün diskler başka bir çubuğa alınınca oynayabilir.',
'Yinelemeli bağıntıdan formüle bakmadan geçmek. Önce küçük n değerleriyle tahmin et, sonra tümevarımla göster.',
ss(('6 disk en az kaç hamlede taşınır?','63',63),('a₁ = 1 ve aₙ₊₁ = 2aₙ + 1 ise a₅ kaçtır?','31',31),('n doğru, düzlemi en çok 1 + {n(n + 1)|2} parçaya ayırır. 6 doğru en çok kaç parçaya ayırır?','22',22)))
t=TestM(AD,'<span>İlke • Toplam formülleri • Bölünebilme •</span><span>Eşitsizlikler • Yinelemeli diziler</span>',149); k=t.q
k('1 + 2 + 3 + … + 60 toplamı kaçtır?','1830',1830,['1770','1800','1860','1890','3660'],'{60 · 61|2} = 1830.')
k('1 + 3 + 5 + … + 59 toplamı kaçtır?','900',900,['841','870','961','1770','1800'],'30 tek sayı var: 30² = 900.')
k('2 + 4 + 6 + … + 50 toplamı kaçtır?','650',650,['600','625','675','1275','700'],'2 · {25 · 26|2} = 650.')
k('11² + 12² + … + 20² toplamı kaçtır?','2485',sum(i*i for i in range(11,21)),['2385','2470','2585','2870','2500'],'{20 · 21 · 41|6} − 385 = 2870 − 385 = 2485.')
k('1³ + 2³ + … + 8³ toplamı kaçtır?','1296',1296,['1156','1225','1024','1369','2592'],'1³ + … + n³ = ({n(n + 1)|2})². 36² = 1296.')
k(f'P(n): “1 + 2 + … + n = {{n(n + 1)|2}}” önermesinde P(k) doğruyken P(k + 1)’e geçmek için iki tarafa hangi sayı eklenir? k = 14 için bu sayı kaçtır?','15',15,['13','14','16','105','120'],'k + 1 eklenir: 15.')
t.qs('Tümevarımda 2. adımda yapılan aşağıdakilerden hangisidir?','P(k) doğru sayılıp P(k + 1) gösterilir.',['P(1), P(2) ve P(3) denenir.','P(k + 1) doğru sayılıp P(k) gösterilir.','P(n) bütün n’ler için doğru sayılır.','P(k)’nin yanlış olduğu bir k aranır.'],'Geçiş adımı bir taşın sonrakini devirdiğini gösterir.')
k(f'Her n doğal sayısı (n ≥ 1) için 8{us("n")} − 1 sayısını tam bölen en büyük doğal sayı kaçtır?','7',ebob(lambda n:8**n-1),['3','9','14','21','63'],'n = 1 için 7. 8ᵏ⁺¹ − 1 = 8 · (8ᵏ − 1) + 7.')
k(f'Her n doğal sayısı (n ≥ 1) için 25{us("n")} − 1 sayısını tam bölen en büyük doğal sayı kaçtır?','24',ebob(lambda n:25**n-1),['4','8','12','48','6'],'n = 1 için 24; geçişte 24’ün katı eklenir.')
k('Her n doğal sayısı için n(n + 1)(n + 2) çarpımını tam bölen en büyük doğal sayı kaçtır?','6',ebob(lambda n:n*(n+1)*(n+2)),['2','3','12','24','4'],'Ardışık üç sayıdan biri 3’ün, en az biri 2’nin katıdır. n = 1 için çarpım 6.')
k(f'Her n doğal sayısı (n ≥ 1) için 6{us("n")} + 4 sayısını tam bölen en büyük doğal sayı kaçtır?','10',ebob(lambda n:6**n+4),['2','4','5','20','8'],'n = 1: 10, n = 2: 40. 6ᵏ⁺¹ + 4 = 6 · (6ᵏ + 4) − 20.')
k(f'2{us("n")} &gt; 5n + 10 eşitsizliği hangi doğal sayıdan başlayarak hep doğrudur?','6',bas(lambda n:2**n>5*n+10),['4','5','7','8','3'],'n = 5: 32 &gt; 35 yanlış. n = 6: 64 &gt; 40 doğru.')
k(f'n! &gt; 3{us("n")} eşitsizliği hangi doğal sayıdan başlayarak hep doğrudur?','7',bas(lambda n:m.factorial(n)>3**n),['4','5','6','8','9'],'6! = 720 &lt; 729, 7! = 5040 &gt; 2187.')
k('a₁ = 2 ve aₙ₊₁ = 3aₙ + 2 dizisinde a₅ kaçtır?','242',242,['80','161','240','241','728'],'2, 8, 26, 80, 242. Genel terim 3ⁿ − 1.')
k('a₁ = 1 ve aₙ₊₁ = aₙ + 2n + 1 dizisinde a₂₀ kaçtır?','400',400,['361','380','399','420','441'],'1, 4, 9, 16, …: aₙ = n².')
k('{1|1 · 2} + {1|2 · 3} + … + {1|n(n + 1)} toplamı {19|20} olduğuna göre n kaçtır?','19',19,['9','18','20','21','40'],'Toplam {n|n + 1}’dir; tümevarımla gösterilir.')
k('Hanoi kulelerinde 8 disk en az kaç hamlede taşınır?','255',255,['127','128','256','511','64'],'2⁸ − 1 = 255.')
b=''.join(ln(*z,K if i%2 else TR,2.2) for i,z in enumerate(((20,44,236,150),(20,128,236,30),(66,166,96,4),(150,4,216,166))))
k('Şekildeki dört doğru düzlemi en çok parçaya ayıracak biçimde çizilmiştir.','11',11,['8','9','10','12','16'],'Her yeni doğru öncekileri keser: 1 + (1 + 2 + 3 + 4) = 11.',svg((10,0,236,170),b,200),'Düzlem kaç parçaya ayrılmıştır?')
b=''
for q_,n_ in enumerate((1,2,3)):
    for i in range(n_):
        for j in range(i+1): b+=ci(40+q_*76+(j-i/2)*18,110-(n_-1-i)*17,7.5,'#fcf1f3' if (i+j)%2 else '#fff0c9',K,1.6)
    b+=tx(40+q_*76,138,f'{n_}. adım',12,D)
k('Şekilde her adımda alta bir sıra top ekleniyor.','210',210,['190','200','220','231','400'],'20. adımda 1 + 2 + … + 20 = 210 top vardır.',svg((8,60,220,86),b,215),'20. adımda kaç top vardır?')
k('Bir toplantıda herkes herkesle bir kez tokalaşıyor. n kişi için tokalaşma sayısı {n(n − 1)|2} olduğuna göre yeni bir kişi gelince sayı 24 artıyorsa başta kaç kişi vardı?','24',24,['12','23','25','48','22'],'Yeni gelen, var olan herkesle bir kez tokalaşır: artış başta bulunan kişi sayısıdır.')
cikti(O,t,'tumevarim',AD,G)
