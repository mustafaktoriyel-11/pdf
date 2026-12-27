from mlib import *
AD='Sonsuz Seriler'; G='Seriler'; n=sp.symbols('n',integer=True,positive=True); oo=sp.oo; F_=sp.factorial; ex,L=sp.exp,sp.log
S1=lambda f,a=1:sp.simplify(sp.summation(f,(n,a,oo))); s1=Sg('n = 1'); s0=Sg('n = 0'); u=lambda z:us(z)
O=Ozet(AD,'Kısmi toplam ve geometrik seri • Teleskopik seriler<br>Harmonik seri ve p serisi • Oran testi • Kuvvet serileri')
b='';x0,y0,w,h=20,10,150,150; X0,Y0=x0,y0; W=w;H=h; R_=[]; cx,cy,cw,ch=x0,y0,w,h
for i in range(7):
    if i%2==0: R_.append((cx,cy,cw/2,ch)); cx+=cw/2; cw/=2
    else: R_.append((cx,cy,cw,ch/2)); cy+=ch/2; ch/=2
for i,(a,b_,c,d_) in enumerate(R_): b+=rc(a,b_,c,d_,['#f7dfe5','#fff3dc'][i%2],K,1.4)
for i,z in enumerate(('1/2','1/4','1/8','1/16')): a,b_,c,d_=R_[i]; b+=tx(a+c/2,b_+d_/2+5,z,[17,15,12,9.5][i],K)
b+=rc(x0,y0,w,h,'none',K,2.6)+yz(200,44,'1/2 + 1/4 + 1/8 + 1/16 + … = 1',K,15.5)+yz(200,74,'Her adımda kalanın yarısı boyanır.',D,13.5)+yz(200,98,'Kare dolmaya yaklaşır,',D,13.5)+yz(200,118,'toplam 1’e yaklaşır.',TR,14)
O.sayfa('Sonsuz Toplam ve Geometrik Seri','Kısmi toplamların limiti serinin toplamıdır',svg((10,4,500,162),b,460),['|r| &lt; 1 ise &nbsp; a + ar + ar² + … = {a|1 − r}'],1,
('Topla','2 + {2|3} + {2|9} + … kaçtır?',[('a = 2, r = {1|3}','ilk terim ve oran'),('{2|1 − 1/3} = '+chk('3',2/(1-R(1,3))),'formül')]),
('Devirli sayı','0,272727… sayısını kesir olarak yaz.',[('{27|100} + {27|100²} + …','a = {27|100}, r = {1|100}'),('{27/100|99/100} = '+chk('{3|11}',R(27,99)),'formül, sadeleştir')]),
'S = a + ar + ar² + … ise r · S = ar + ar² + … olur. Çıkarınca (1 − r) · S = a kalır.',
'|r| ≥ 1 iken formülü kullanmak: 1 + 2 + 4 + … toplamı −1 değildir, ıraksaktır.',
ss(('4 + 2 + 1 + … kaçtır?','8',8),(s1+f' ({{3|5}}){u("n")} kaçtır?','{3|2}',S1(R(3,5)**n)),('6 − 2 + {2|3} − … kaçtır?','{9|2}',6/(1+R(1,3)))))
p=Pl(360,140,(0,10.4),(0,1.12),ad=('n','S')); p.ks(0,1,10.4,1,TR)
for i in range(1,11): p.b+=ln(p.X(i),p.Y(0),p.X(i),p.Y(i/(i+1)),'#efc6d0',5); p.n(i,i/(i+1),K)
p.l(0,1,'1',-11,5,TR).i((1,'1'),(5,'5'),(10,'10')).l(6.6,.52,'',0,0)
assert S1(1/(n*(n+1)))==1 and S1(1/(n*(n+2)))==R(3,4)
O.sayfa('Teleskopik Seriler ve Genel Terim Testi','Ara terimler birbirini götürür',p.yaz(60,420).replace('</svg>',yz(430,60,'',K)+'</svg>'),['Terimler 0’a gitmiyorsa seri ıraksar.'],1,
('Teleskop',s1+' {1|n(n + 1)} kaçtır?',[('{1|n} − {1|n + 1}','basit kesirlere ayır'),('Sₙ = 1 − {1|n + 1}','ara terimler gider'),(chk('1',S1(1/(n*(n+1)))),'n → ∞')]),
('Hemen ele',s1+' {n|2n + 1} yakınsak mıdır?',[('{n|2n + 1} → {1|2}','terimlerin limiti'),('Iraksak','terimler 0’a gitmiyor')]),
'Toplamın sonlu kalması için eklenen sayılar giderek 0’a yaklaşmalıdır.',
'Tersini doğru sanmak: terimler 0’a gitse bile seri ıraksayabilir ({1|n} gibi).',
ss((s1+' ({1|n + 1} − {1|n + 2}) kaçtır?','{1|2}',S1(1/(n+1)-1/(n+2))),(s1+' {1|n(n + 2)} kaçtır?','{3|4}',R(3,4)),(s1+' {2|(2n − 1)(2n + 1)} kaçtır?','1',S1(2/((2*n-1)*(2*n+1))))))
p=Pl(360,150,(0,7.4),(0,1.2)); 
for i in range(1,7): p.b+=rc(p.X(i),p.Y(1/i),p.X(1)-p.X(0),p.Y(0)-p.Y(1/i),'#f7dfe5',K,1.4)+tx((p.X(i)+p.X(i+1))/2,p.Y(1/i)+({1:19,2:34,3:28}.get(i,-6)),'1' if i==1 else f'1/{i}',12.5,K)
p.f(lambda v:1/v,.86,7.4,TR,2.6).l(2.0,.9,'y = 1/x',30,0,TR,14,'start').i(*[(i,str(i)) for i in range(1,8)])
O.sayfa('Harmonik Seri ve p Serisi','Dikdörtgenlerin toplam alanı, eğrinin altından büyüktür',p.yaz(10,420),['p &gt; 1: '+s1+f' {{1|n{u("p")}}} yakınsak','p ≤ 1: ıraksak'],2,
('Harmonik seri','1 + {1|2} + {1|3} + {1|4} + … neden sonsuza gider?',[('{1|3} + {1|4} &gt; {1|2}','ikili grup'),('{1|5} + … + {1|8} &gt; {1|2}','dörtlü grup'),('hep {1|2}’den büyük','gruplar bitmez')]),
('Karşılaştır',s1+' {1|n² + n + 1} yakınsak mıdır?',[('{1|n² + n + 1} &lt; {1|n²}','büyüğüyle karşılaştır'),('p = 2 &gt; 1','büyük olan yakınsak'),('Yakınsak','küçük olan da')]),
'∫ {1|x} dx = ln x sınırsız büyür. Dikdörtgenler eğrinin üstünde kaldığı için toplam da sınırsız büyür.',
'Harmonik seriyi yakınsak sanmak. Çok yavaş büyür: ilk 1000 terimin toplamı ancak 7,5 kadardır.',
ss((s1+' {1|n√n} serisi yakınsak mı, ıraksak mı?','yakınsak',None),(s1+' {1|√n} serisi yakınsak mı, ıraksak mı?','ıraksak',None),(s1+f' {{1|n{u("k − 2")}}} serisi yakınsaksa k’nin en küçük tam sayı değeri kaçtır?','4',4)))
assert 7.4<sum(1/i for i in range(1,1001))<7.5
p=Pl(360,140,(0,10.4),(0,1.15),ad=('n','S')); s_=0
p.ks(0,math.log(2),10.4,math.log(2),TR); pts=[]
for i in range(1,11): s_+=(-1)**(i+1)/i; pts.append((i,s_))
for (a,c1),(b1,c2) in zip(pts,pts[1:]): p.b+=ln(p.X(a),p.Y(c1),p.X(b1),p.Y(c2),'#d9a3b1',1.6)
for a,c1 in pts: p.n(a,c1,K)
p.l(0,math.log(2),'ln 2',-20,5,TR).i((1,'1'),(5,'5'),(10,'10'))
O.sayfa('Oran Testi ve Alterne Seriler','İşaretler değişince toplam iki yandan yaklaşır',p.yaz(10,410,16),['L = lim |{aₙ₊₁|aₙ}|: &nbsp; L &lt; 1 yakınsak, &nbsp; L &gt; 1 ıraksak'],1,
('Oran testi',s1+f' {{n|2{u("n")}}} yakınsak mıdır?',[(f'{{n + 1|2{u("n + 1")}}} · {{2{u("n")}|n}} = {{n + 1|2n}}','ardışık oran'),('{1|2} &lt; 1','limit'),('Yakınsak','toplamı 2’dir')]),
('Alterne harmonik','1 − {1|2} + {1|3} − {1|4} + … yakınsak mıdır?',[('{1|n} azalıyor ve → 0','iki koşul'),('Yakınsak','Leibniz testi'),('ln 2 ≈ 0,693','toplamı')]),
'Oran L ise seri, uzak terimlerde oranı L olan geometrik seriye benzer.',
'L = 1 iken karar vermek. O zaman test sonuç vermez; {1|n} ve {1|n²} için de L = 1’dir.',
ss((s1+f' {{3{u("n")}|n!}} için L kaçtır?','0',sp.limit(3/(n+1),n,oo)),(s1+f' {{n²|5{u("n")}}} için L kaçtır?','{1|5}',R(1,5)),(s1+f' {{k{u("n")}|n · 4{u("n")}}} serisi k &gt; 0 için oran testine göre hangi k değerlerinde kesin yakınsar?','k &lt; 4',None)))
assert S1(n/2**n)==2 and S1((-1)**(n+1)/n)==L(2)
p=Pl(390,150,(-5,5),(-2,2)); p.f(math.sin,-5,5,K,3).f(lambda v:v,-2,2,'#999',1.8).f(lambda v:v-v**3/6,-3.05,3.05,GR,2).f(lambda v:v-v**3/6+v**5/120,-3.95,3.95,TR,2.2).l(2,2,'x',8,2,'#777',14,'start').l(3.05,-1.68,'x − x³/6',-12,14,GR,13,'end').l(3.95,1.7,'+ x⁵/120',8,4,TR,13,'start').l(-5,.96,'sin x',-4,-8,K,14)
O.sayfa('Kuvvet Serileri: Fonksiyonu Polinomla Yazmak','Terim ekledikçe polinom eğriye daha uzun süre yapışır',p.yaz(40,460,16),[f'e{u("x")} = 1 + x + {{x²|2!}} + {{x³|3!}} + …','sin x = x − {x³|3!} + {x⁵|5!} − …','{1|1 − x} = 1 + x + x² + … (|x| &lt; 1)'],2,
('e’nin değeri',s0+' {1|n!} kaçtır?',[(f'e{u("x")} serisinde x = 1','yerine yaz'),('1 + 1 + {1|2} + {1|6} + … = e','≈ 2,718')]),
('Türevle','1 + 2x + 3x² + … (|x| &lt; 1) neye eşittir?',[('{1|1 − x} = 1 + x + x² + x³ + …','bilinen seri'),('{1|(1 − x)²} = 1 + 2x + 3x² + …','iki tarafı türet')]),
'Katsayılar, polinomun x = 0’daki bütün türevleri fonksiyonunkilerle aynı olacak biçimde seçilir: {f⁽ⁿ⁾(0)|n!}.',
'Serinin yakınsadığı aralığı unutmak. {1|1 − x} serisi x = 2 için geçerli değildir.',
ss((s0+f' {{2{u("n")}|n!}} kaçtır?','e²',S1(2**n/F_(n),0)),('cos x serisinde x⁴’ün katsayısı kaçtır?','{1|24}',R(1,24)),(s1+f' {{n|3{u("n − 1")}}} kaçtır?','{9|4}',S1(n/3**(n-1)))))
# ---- test
t=TestM(AD,'<span>Geometrik ve teleskopik seriler • p serisi •</span><span>Oran testi • Kuvvet serileri</span>',127)
sq=lambda m,ans,dg,pool,coz: t.q(m+' toplamı kaçtır?',ans,dg,pool,coz)
sq('9 + 3 + 1 + {1|3} + …','{27|2}',R(27,2),['12','13','{40|3}','18','27'],'a = 9, r = {1|3}: {9|1 − 1/3} = {27|2}.')
sq(s1+f' {{4|5{u("n")}}}','1',S1(4/5**n),['{4|5}','{5|4}','4','5','{1|4}'],'a = {4|5}, r = {1|5}: {4/5|4/5} = 1.')
sq(s0+f' (−{{1|2}}){u("n")}','{2|3}',S1((-R(1,2))**n,0),['{1|3}','{1|2}','1','{3|2}','2'],'a = 1, r = −{1|2}: {1|1 + 1/2} = {2|3}.')
sq(s1+f' {{2{u("n")} + 3{u("n")}|6{u("n")}}}','{3|2}',S1((R(1,3))**n+(R(1,2))**n),['{1|2}','1','{5|6}','2','{5|2}'],'{1|3} + … = {1|2} ve {1|2} + … = 1. Toplam {3|2}.')
t.q('0,4 + 0,04 + 0,004 + … toplamı kaçtır?','{4|9}',R(4,9),['{2|5}','{11|25}','{9|20}','{1|2}','{4|11}'],'0,444… = {4|9}.')
t.q(f'|x| &lt; 1 için 1 + x + x² + … = 5 olduğuna göre x kaçtır?','{4|5}',R(4,5),['{1|5}','{1|4}','{1|2}','{3|4}','{5|6}'],'{1|1 − x} = 5 → 1 − x = {1|5}.')
sq(s1+' ({1|2n} − {1|2n + 2})','{1|2}',S1(1/(2*n)-1/(2*n+2)),['0','{1|4}','{3|4}','1','{1|3}'],'Ara terimler gider: {1|2} − lim {1|2n + 2} = {1|2}.')
sq(s1+' {1|(n + 1)(n + 2)}','{1|2}',S1(1/((n+1)*(n+2))),['{1|6}','{1|3}','{2|3}','1','{3|4}'],'{1|n + 1} − {1|n + 2}: Sₙ = {1|2} − {1|n + 2} → {1|2}.')
t.qs('Aşağıdaki serilerden hangisi <b>ıraksaktır</b>?',s1+' {n|n + 5}',[s1+' {1|n²}',s1+f' ({{2|3}}){u("n")}',s1+' {1|n(n + 1)}',s1+' {1|n!}'],'{n|n + 5} → 1. Terimler 0’a gitmediği için seri ıraksar.')
t.qs('Aşağıdaki serilerden hangisi yakınsaktır?',s1+' {1|n³}',[s1+' {1|n}',s1+' {1|√n}',s1+f' ({{5|4}}){u("n")}',s1+' {2n|n + 1}'],'p = 3 &gt; 1 olan p serisi yakınsaktır.')
t.q(s1+f' {{1|n{u("2k − 5")}}} serisi yakınsak olduğuna göre k’nin en küçük tam sayı değeri kaçtır?','4',4,['2','3','5','6','1'],'2k − 5 &gt; 1 → k &gt; 3. En küçük tam sayı 4.')
t.q(s1+f' {{7{u("n")}|n!}} serisine oran testi uygulanınca bulunan L limiti kaçtır?','0',0,['{1|7}','1','7','e','−1'],'{7|n + 1} → 0 &lt; 1. Seri yakınsaktır.')
t.q(s1+f' {{n · x{u("n")}|6{u("n")}}} (x &gt; 0) serisi oran testine göre x’in kaç tam sayı değeri için kesin yakınsar?','5',5,['3','4','6','7','1'],'{(n + 1) · x|6n} → {x|6} &lt; 1 → 0 &lt; x &lt; 6. Beş tam sayı.')
sq('1 + {3|1!} + {3²|2!} + {3³|3!} + …','e³',ex(3),['e','3e','e² + 1','9','e³ + 1'],f'e{u("x")} serisinde x = 3.')
sq(s1+f' {{1|n · 2{u("n")}}}','ln 2',S1(1/(n*2**n)),['{1|2}','1','2 ln 2','ln 3','{e|4}'],'{1|1 − x} serisinin integrali: x + {x²|2} + {x³|3} + … = −ln(1 − x). x = {1|2} için ln 2.')
sq(s1+f' {{n|4{u("n")}}}','{4|9}',S1(n/4**n),['{1|4}','{1|3}','{4|3}','{16|9}','{2|9}'],'x + 2x² + 3x³ + … = {x|(1 − x)²}. x = {1|4}: {1/4|9/16} = {4|9}.')
t.q('sin x’in x’in kuvvetlerine göre seri açılımında x³’ün katsayısı kaçtır?','−{1|6}',-R(1,6),['−{1|3}','−{1|2}','{1|6}','{1|3}','{1|120}'],'sin x = x − {x³|3!} + {x⁵|5!} − … ve 3! = 6.')
t.q('Seri açılımları kullanılarak lim<sub>x → 0</sub> {x − sin x|x³} kaç bulunur?','{1|6}',R(1,6),['0','{1|3}','{1|2}','1','{1|24}'],'x − sin x = {x³|6} − {x⁵|120} + … x³’e bölünce {1|6} kalır.')
b=''
hh=[100,60,36,21.6,13]; xx=30; b+=ln(14,130,262,130,'#444',1.6)
prev=None; X=30; b+=ci(30,30,6,TR,TR)
w0=[0,40,34,26,20]; y_=130; P=[]
import math as m_
def ark(x1,h1,x2,h2):    # iki sekme arası parabol
    return ''
xs=30; b+=ln(30,36,30,124,'#c9a5af',1.8,'5 4'); xp=30
for i,h1 in enumerate(hh[1:4]):
    w1=[62,48,38][i]; b+=path(f'M{xp} 130Q{xp+w1/2} {130-2*h1*.98:.1f} {xp+w1} 130',s=TR,k=2); xp+=w1
b+=tx(18,84,'10 m',13,D,'end')+tx(61,62,'6 m',13,D)
t.q('10 metreden bırakılan top her sekişte bir önceki yüksekliğinin {3|5}’i kadar yükseliyor.','40',10+2*6/(1-R(3,5)),['25','30','35','50','16'],'İniş 10 m. Sonra her sekiş çıkış ve iniş: 2 · (6 + 3,6 + …) = 2 · {6|1 − 3/5} = 30. Toplam 40.',svg((-24,20,280,120),b,225),'Top duruncaya kadar toplam kaç metre yol alır?')
T3=[(20,150),(180,150),(100,150-160*3**.5/2)]; md=lambda a,c:((a[0]+c[0])/2,(a[1]+c[1])/2); b=''
for i in range(5): b+=pg(T3,['#fcf1f3','#fff3dc'][i%2],K,1.8); T3=[md(T3[0],T3[1]),md(T3[1],T3[2]),md(T3[2],T3[0])]
t.q('Kenarı 8 cm olan eşkenar üçgenin kenar orta noktaları birleştirilerek yeni bir üçgen çiziliyor. Bu işlem sonsuza kadar sürdürülüyor.','48',48,['32','36','42','56','64'],'Çevreler 24, 12, 6, …: {24|1 − 1/2} = 48.',svg((12,4,176,152),b,160),'Bütün üçgenlerin çevreleri toplamı kaç santimetredir?')
cikti(O,t,'sonsuz-seriler',AD,G)
