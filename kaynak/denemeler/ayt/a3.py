from ayt import *
E=Ay(3,'#C2337A',36); E.SN='AYT'; E.SURE='40 soru • 90 dakika'; E.DAG='35 matematik, 5 geometri'; a=E.a
x=symbols('x',real=True); pi=math.pi
n=[n for n in range(4,200) if abs(sum(1/(math.sqrt(k)+math.sqrt(k+1)) for k in range(4,n+1))-5)<1e-9][0]
a('$n$ bir pozitif tam sayı olmak üzere,\n@$\\dfrac{1}{\\sqrt4+\\sqrt5}+\\dfrac{1}{\\sqrt5+\\sqrt6}+\\ldots+\\dfrac{1}{\\sqrt n+\\sqrt{n+1}}=5$\neşitliği veriliyor.','Buna göre, $n$ kaçtır?',['24','35','48','49','63'],bul((24,35,48,49,63),n))
n=sum(1 for p in range(10,100) for q in range(p+1,100) if gcd(p,q)==6 and p*q==1080)
a('$a$ ve $b$ iki basamaklı doğal sayılar, $a<b$ olmak üzere,\n@$\\text{EBOB}(a,b)=6$\n@$a\\cdot b=1080$\neşitlikleri veriliyor.','Buna göre, kaç farklı $(a,b)$ ikilisi vardır?',list('12345'),bul((1,2,3,4,5),n))
n=sum(1 for p,q,r in permutations(range(10),3) if p and r and 99*(p-r)==396)
a('Rakamları farklı üç basamaklı $ABC$ ve $CBA$ doğal sayıları için\n@$ABC-CBA=396$\neşitliği sağlanmaktadır.','Buna göre, kaç farklı $ABC$ sayısı yazılabilir?',['40','45','48','50','56'],bul((40,45,48,50,56),n))
# 4
n=sum(1 for t in product(range(1,7),repeat=3) if t[0]<=t[1]<=t[2])
f=el(90,96,56,84,A)+el(330,96,56,84,TA,G)+''.join(ci(90,48+i*48,4,L)+tx(74,53+i*48,i+1,15) for i in range(3))+''.join(ci(330,34+i*25,4,G)+tx(348,39+i*25,i+1,14,G) for i in range(6))+arrow(160,96,260,96)+tx(210,86,'f',18,M)+tx(40,24,'A',17)+tx(388,24,'B',17,G)
a('$A=\\{1,2,3\\}$ ve $B=\\{1,2,3,4,5,6\\}$ olmak üzere, A’dan B’ye tanımlı $f$ fonksiyonları için\n@$f(1)\\le f(2)\\le f(3)$\nkoşulu sağlanmaktadır.','Buna göre, kaç farklı $f$ fonksiyonu yazılabilir?',['20','35','36','50','56'],bul((20,35,36,50,56),n),S(420,186,f))
al,be,ca=1,0,0; assert [bool(al),bool(be or ca),(not ca) or (not al)]==[True,False,True]
a('“Ali tiyatroya giderse Berk veya Can da tiyatroya gider.” önermesinin <u>yanlış</u> olduğu bilinmektedir.\n'+onc('Ali tiyatroya gitmiştir.','Berk ile Can’dan en az biri tiyatroya gitmiştir.','Can tiyatroya gittiyse Ali gitmemiştir.'),'Buna göre, yukarıdaki önermelerden hangileri doğrudur?',['Yalnız I','Yalnız II','I ve II','I ve III','I, II ve III'],3)
# 6
X=lambda v:140+v*36; Y_=lambda v:112-v*26; h=lambda v:abs(v-2)-3
f=eks(140,112,26,390,206,8,False)+tx(128,104,'O',13)+krk([(-3,2),(2,-3),(6,1)] if 0 else [(-2.8,1.8),(2,-3),(6.4,1.4)],X,Y_)+ln(X(2),Y_(-3),X(2),112,GR,1.3,'4 4')+ln(X(2),Y_(-3),140,Y_(-3),GR,1.3,'4 4')+''.join(ci(X(p),Y_(q),5,T,L,1.5) for p,q in((-1,0),(2,-3),(5,0)))+tx(X(-1)-8,130,'−1',13)+tx(X(5)+4,130,'5',13)+tx(X(2),103,'2',13)+tx(124,Y_(-3)+5,'−3',13)+tx(X(6.4)+12,Y_(1.4)+2,'f',17,M)
n=1
for v in range(-30,31):
    if abs(h(v))==3: n*=v
a('Gerçel sayılar kümesinde tanımlı ve iki ışından oluşan $f$ fonksiyonunun grafiği verilmiştir.','Buna göre, $|f(x)|=3$ denkleminin köklerinin çarpımı kaçtır?',['$-64$','$-32$','$-16$','$32$','$64$'],bul((-64,-32,-16,32,64),n),S(420,212,f))
t=lambda v:v**3+2*v*v-5*v+1; ev=lambda v:F(t(v)+t(-v),2); od=lambda v:F(t(v)-t(-v),2)
a('Gerçel sayılar kümesinde tanımlı $f$ <u>çift</u> fonksiyonu ile $g$ <u>tek</u> fonksiyonu için\n@$f(x)+g(x)=x^3+2x^2-5x+1$\neşitliği sağlanmaktadır.','Buna göre, $f(2)\\cdot g(-2)$ çarpımı kaçtır?',['$-18$','$-9$','$9$','$16$','$18$'],bul((-18,-9,9,16,18),ev(2)*od(-2)))
z=(1+2j)*(.5-1j); assert abs(z.imag)<1e-9
a('$a$ bir gerçel sayı ve $i^2=-1$ olmak üzere,\n@$(1+2i)\\cdot(a-i)$\nsayısı bir gerçel sayıdır.','Buna göre, bu çarpımın değeri kaçtır?',frs(2,F(5,2),3,F(7,2),4),bul((2,2.5,3,3.5,4),z.real))
aa=-2; assert 1+aa-5+6==0
a('$a$ bir gerçel sayı ve $P(x)$ bir polinom olmak üzere,\n@$(x-1)\\cdot P(x)=x^3+ax^2-5x+6$\neşitliği veriliyor.','Buna göre, $P(5)$ değeri kaçtır?',['12','14','16','18','20'],bul((12,14,16,18,20),F(125+25*aa-25+6,4)))
pc=Poly(expand((x**2-3*x+1)**4),x); n=sum(c for (d,),c in pc.terms() if d%2==0)
a('@$P(x)=(x^2-3x+1)^4$','polinomunun çift dereceli terimlerinin (sabit terim dâhil) katsayıları toplamı kaçtır?',['156','256','312','313','626'],bul((156,256,312,313,626),n))
n=sum(t**3 for t in range(-20,20) if t+t*t==6)
a('$a$ bir gerçel sayı olmak üzere,\n@$x^2-6x+a=0$\ndenkleminin köklerinden biri diğerinin karesine eşittir.','Buna göre, $a$’nın alabileceği değerler toplamı kaçtır?',['$-19$','$-8$','$8$','$19$','$27$'],bul((-19,-8,8,19,27),n))
ms=[m for m in range(-20,20) if 6-m*m==m]
a('$m$ bir gerçel sayı olmak üzere,\n@$y=x^2-2mx+6$\nparabolünün tepe noktası $y=x$ doğrusu üzerindedir. Bu koşulu sağlayan iki farklı parabol vardır.','Buna göre, bu parabollerin tepe noktaları arasındaki uzaklık kaç birimdir?',['$2\\sqrt2$','$3\\sqrt2$','$5$','$4\\sqrt2$','$5\\sqrt2$'],bul((8**.5,18**.5,5,32**.5,50**.5),math.dist((ms[0],ms[0]),(ms[1],ms[1]))))
n=sum(1 for q in range(-50,51) if q*q<36)
a('$a$ bir tam sayı olmak üzere,\n@$\\dfrac{x-5}{x^2-ax+9}<0$\neşitsizliğinin gerçel sayılardaki çözüm kümesi $(-\\infty,5)$ aralığıdır.','Buna göre, $a$’nın alabileceği kaç farklı değer vardır?',['9','10','11','12','13'],bul((9,10,11,12,13),n))
n=sum(1 for p in set(permutations('11223')) if '11' not in ''.join(p))
a('1, 1, 2, 2, 3 rakamlarının tümü kullanılarak beş basamaklı sayılar yazılacaktır.','Buna göre, 1 rakamlarının <u>yan yana olmadığı</u> kaç farklı sayı yazılabilir?',['12','18','24','30','36'],bul((12,18,24,30,36),n))
# 15
c=(210,176); r_=140; pt=lambda d:(c[0]+r_*math.cos(math.radians(d)),c[1]-r_*math.sin(math.radians(d)))
f=path(f'M{c[0]-r_} {c[1]}A{r_} {r_} 0 0 1 {c[0]+r_} {c[1]}Z','#f3f5fd',L,2.6)+''.join(ci(*pt(d),7,T,L,1.8) for d in(135,90,45))+''.join(ci(c[0]-r_+i*2*r_/3,c[1],7,M,L,1.8) for i in range(4))
a('Bir yarım çemberin çapı üzerinde 4, yayı üzerinde 3 nokta şekildeki gibi işaretlenmiştir.','Buna göre, köşeleri bu 7 noktadan üçü olan kaç farklı üçgen çizilebilir?',['28','29','30','31','35'],bul((28,29,30,31,35),comb(7,3)-comb(4,3)),S(420,194,f))
sel=list(combinations(range(8),3)); n=F(sum(1 for s in sel if len({i//2 for i in s})==3),len(sel))
a('Bir dolapta 4 farklı çift ayakkabı karışık olarak bulunmaktadır. Bu 8 ayakkabı tekinden rastgele üçü alınıyor.','Buna göre, alınan ayakkabılar arasında aynı çifte ait iki tekin <u>bulunmama</u> olasılığı kaçtır?',frs(F(2,7),F(3,7),F(1,2),F(4,7),F(5,7)),bul((F(2,7),F(3,7),F(1,2),F(4,7),F(5,7)),n))
n=Poly(expand((1+x)**5*(1-x)**4),x).coeff_monomial(x**5)
a('@$(1+x)^5\\cdot(1-x)^4$','ifadesinin açılımında $x^5$’li terimin katsayısı kaçtır?',['$-6$','$-4$','$1$','$4$','$6$'],bul((-6,-4,1,4,6),n))
b=[b for b in range(-20,20) if (16+4*b)-(9+3*b)==13][0]
a('$b$ bir gerçel sayı olmak üzere, bir $(a_n)$ aritmetik dizisinin ilk $n$ teriminin toplamı\n@$S_n=n^2+bn$\nbiçimindedir. $a_4=13$’tür.','Buna göre, $S_{10}$ kaçtır?',['150','160','170','180','190'],bul((150,160,170,180,190),100+10*b))
# 19
hs=[81,54,36,24]; n=81+2*sum(hs[1:]); G0=196; k=2.0
f=ground(30,470,G0)+ln(70,G0-81*k,70,G0,GR,1.4,'5 4'); X0=84; f+=ln(70,G0-81*k,X0,G0,T,2.6); xs=[X0]
for hh,w in zip(hs[1:],(110,88,70)): f+=path(f'M{X0} {G0}Q{X0+w/2} {G0-2*hh*k} {X0+w} {G0}',s=T,k=2.6); X0+=w; xs.append(X0)
f+=ci(70,G0-81*k,9,T,G)+tx(86,G0-81*k+5,'81 cm',14,G,'start')+''.join(tx(v,G0+24,f'{i+1}.',13) for i,v in enumerate(xs))
a('81 cm yükseklikten düşey olarak bırakılan bir top, yere her çarpışında bir önceki yüksekliğinin $\\dfrac23$’ü kadar yükselmektedir. (Şekil, sıçramaları göstermek için yatayda açılarak çizilmiştir.)','Buna göre, top yere 4. kez çarptığı ana kadar düşeyde toplam kaç cm yol almıştır?',['195','285','309','325','341'],bul((195,285,309,325,341),n),S(490,228,f))
a('$\\log 2\\approx 0{,}301$ ve $\\log 3\\approx 0{,}477$ olduğu biliniyor.','Buna göre, $6^{20}$ sayısı kaç basamaklıdır?',['15','16','17','18','20'],bul((15,16,17,18,20),len(str(6**20))))
a('$x>1$ için\n@$f(x)=2+\\log_3(x-1)$\nfonksiyonu veriliyor.','Buna göre, $f(28)+f^{-1}(4)$ toplamı kaçtır?',['11','12','14','15','18'],bul((11,12,14,15,18),2+math.log(27,3)+3**2+1))
xp=symbols('xp',positive=True)
a('$a$ pozitif bir gerçel sayı olmak üzere,\n@$\\lim_{x\\to a}\\dfrac{x^2-a^2}{\\sqrt x-\\sqrt a}=32$\neşitliği veriliyor.','Buna göre, $a$ kaçtır?',['4','6','8','9','16'],[i for i,v in enumerate((4,6,8,9,16)) if simplify(limit((xp**2-v*v)/(sqrt(xp)-sqrt(v)),xp,v)-32)==0][0])
n=[p+q for p in range(-9,10) for q in range(-9,10) if -p+q==2 and 2*q-p==5][0]
a('$a$ ve $b$ birer gerçel sayı olmak üzere,\n'+parca('$f(x)=$',('$ax+b$','$x<-1$'),('$x^2+1$','$-1\\le x\\le 2$'),('$bx-a$','$x>2$'))+'\nfonksiyonu gerçel sayılar kümesinde süreklidir.','Buna göre, $a+b$ toplamı kaçtır?',list('23456'),bul((2,3,4,5,6),n))
a('@$f(x)=(x^2-9)\\cdot\\sqrt{x+1}$',"olduğuna göre, $f'(3)$ değeri kaçtır?",['12','15','16','18','24'],bul((12,15,16,18,24),diff((x**2-9)*sqrt(x+1),x).subs(x,3)))
# 25
X=lambda v:130+v*62; Y_=lambda v:156-v*34; h=lambda v:1+.5*v*v if 0 else v*v/2+1; assert h(2)==3
f=eks(130,156,50,370,206,6,False)+tx(118,174,'O',13)+crv(h,-.6,2.42,X,Y_)+crv(lambda v:2*v-1,-.2,2.45,X,Y_,PE,2.8)+ln(X(2),Y_(3),X(2),156,GR,1.3,'4 4')+ln(X(2),Y_(3),130,Y_(3),GR,1.3,'4 4')+ci(X(2),Y_(3),5,L)+ci(X(0),Y_(-1),5,L)+tx(116,Y_(3)+5,'3',13)+tx(112,Y_(-1)+5,'−1',13)+tx(X(2),174,'2',13)+tx(X(2.45)+12,Y_(3.7),'d',17,PE)+tx(X(-.62)-6,Y_(1.3),'y = f(x)',14,M,'end')
n=F(2*2*3-4*2,9)
a('Dik koordinat düzleminde $d$ doğrusu, $f$ fonksiyonunun grafiğine $x=2$ apsisli noktada teğettir.\n@$g(x)=\\dfrac{x^2}{f(x)}$\nfonksiyonu tanımlanıyor.',"Buna göre, $g'(2)$ değeri kaçtır?",frs(F(1,3),F(4,9),F(1,2),F(2,3),F(4,3)),bul((1/3,4/9,.5,2/3,4/3),n),S(400,212,f))
a('$a$ bir tam sayı olmak üzere,\n@$f(x)=x^3+ax^2+12x-5$\nfonksiyonu gerçel sayılar kümesinde artandır.','Buna göre, $a$’nın alabileceği kaç farklı değer vardır?',['9','10','11','12','13'],bul((9,10,11,12,13),sum(1 for v in range(-50,51) if 4*v*v-144<=0)))
# 27
X=lambda v:150+v*40; Y_=lambda v:158-v*15
f=eks(150,158,40,350,214,6,False)+tx(138,152,'O',13)+crv(lambda v:v*v+3,-2.5,2.5,X,Y_)+crv(lambda v:2*v-3,-.05,4.4,X,Y_,PE,2.8)+tx(X(-2.5)-8,Y_(8.4),'y = x² + 3',14,M,'end')+tx(X(4.4)+8,Y_(5.4),'y = 2x − 3',14,PE,'start')+tx(161,Y_(3)+17,'3',13)+tx(130,Y_(-3)+5,'−3',13)
n=min(abs(2*v/1000-(v/1000)**2-3-3)/5**.5 for v in range(-5000,5000))
f='<g transform="translate(60,0)">'+f+'</g>'
a('Dik koordinat düzleminde $y=x^2+3$ eğrisi ile $y=2x-3$ doğrusu veriliyor.','Buna göre, eğri üzerindeki bir noktanın bu doğruya uzaklığı <u>en az</u> kaç birimdir?',['$\\sqrt5$','$\\sqrt6$','$2\\sqrt2$','$3$','$2\\sqrt5$'],bul((5**.5,6**.5,8**.5,3,20**.5),round(n,9) if abs(n-5**.5)>1e-9 else 5**.5),S(490,220,f))
n=max(range(40,91),key=lambda v:(v-10)*(200-4*(v-40)))
a('Tanesi 10 liraya mal olan bir ürün 40 liradan satıldığında günde 200 adet satılmaktadır. Satış fiyatındaki her 1 liralık artış, günlük satışı 4 adet azaltmaktadır.','Buna göre, günlük kârın <u>en fazla</u> olması için ürünün satış fiyatı kaç lira olmalıdır?',['42','45','48','50','55'],bul((42,45,48,50,55),n))
a('','$\\int_0^2x\\cdot\\sqrt{2x^2+1}dx$ integralinin değeri kaçtır?',frs(3,F(11,3),F(13,3),F(14,3),5),bul((3,11/3,13/3,14/3,5),integrate(x*sqrt(2*x**2+1),(x,0,2))))
a('Gerçel sayılar kümesinde sürekli bir $f$ <u>çift</u> fonksiyonu için\n@$\\int_{-3}^3f(x)dx=10$\n@$\\int_0^5f(x)dx=12$\neşitlikleri veriliyor.','Buna göre, $\\int_{-5}^{-3}(f(x)+x)dx$ integralinin değeri kaçtır?',['$-8$','$-1$','$1$','$7$','$15$'],bul((-8,-1,1,7,15),12-5+F(9-25,2)))
# 31
X=lambda v:200+v*62; Y_=lambda v:112-v*25; h=lambda v:v**3-4*v
f=fill(h,-2,0,X,Y_,SA)+fill(h,0,2,X,Y_,MV)+eks(200,112,36,370,212,8,False)+tx(188,130,'O',13)+crv(h,-2.38,2.4,X,Y_)+tx(X(-2)-12,104,'−2',13)+tx(X(2)+10,130,'2',13)+tx(X(2.4)+8,26,'y = x³ − 4x',14,M,'start')
a('$y=x^3-4x$ eğrisi ile $x$ ekseni arasında kalan sınırlı bölgeler boyanmıştır.','Buna göre, boyalı bölgelerin alanları toplamı kaç birimkaredir?',list('45678'),bul((4,5,6,7,8),integrate(x**3-4*x,(x,-2,0))-integrate(x**3-4*x,(x,0,2))),S(470,218,f))
# 32
u=30; X=lambda v:50+v*u; Y_=lambda v:204-v*u
f=rc(50,24,180,180,'#fff7df',L,2.6)+fill(lambda v:math.sqrt(6*max(v,0)),0,6,X,Y_,MV,lambda v:v*v/6)+crv(lambda v:v*v/6,0,6,X,Y_)+path('M'+'L'.join(f'{X((v/20)**2/6):.1f} {Y_(v/20):.1f}' for v in range(121)),s=PE,k=3)+tx(36,212,'O',15)+tx(244,212,'A',15)+tx(244,26,'B',15)+tx(36,26,'C',15)+tx(140,222,'6',14,G)
n=36-2*integrate(x**2/6,(x,0,6))
a('Dik koordinat düzlemine, O köşesi orijinde ve A köşesi $x$ ekseni üzerinde olacak biçimde yerleştirilen bir kenarı 6 birim uzunluğundaki OABC kare fayansının üzerine $y=\\dfrac{x^2}{6}$ eğrisi ile bu eğrinin $y=x$ doğrusuna göre simetriği çizilmiştir.','Buna göre, bu iki eğri arasında kalan mavi bölgenin alanı kaç birimkaredir?',['8','10','12','15','18'],bul((8,10,12,15,18),n),S(280,230,f))
# 33
c=(180,112); r_=84; p0=(c[0]-.6*r_,c[1]-.8*r_)
f=ci(*c,r_,'#f7f8ff',M,2.8)+eks(*c,60,310,212,8,False)+tx(192,130,'O',13)+ln(*c,*p0,PE,3)+ln(*p0,p0[0],c[1],GR,1.3,'4 4')+ln(*p0,c[0],p0[1],GR,1.3,'4 4')+ang(c,0,126.87,20,'α',34)+ci(*p0,5.5,PE,L,1.5)+tx(p0[0]-14,p0[1]-6,'P',15)+tx(p0[0],c[1]+18,'−3/5',12)+tx(c[0]+18,p0[1]-3,'4/5',12)
al=math.atan2(.8,-.6); n=math.sin(pi/2+al)+math.cos(3*pi/2-al)
a('Birim çember üzerinde $P(-\\dfrac35,\\dfrac45)$ noktası veriliyor. [OP] yarıçapı, $x$ ekseninin pozitif yönüyle α açısı yapmaktadır.','Buna göre, $\\sin(\\dfrac{\\pi}{2}+\\alpha)+\\cos(\\dfrac{3\\pi}{2}-\\alpha)$ toplamı kaçtır?',frs(F(-7,5),-1,F(-1,5),F(1,5),F(7,5)),bul((-1.4,-1,-.2,.2,1.4),n),S(340,218,f))
a('','$\\tan(\\arcsin\\dfrac35+\\arctan\\dfrac12)$ ifadesinin değeri kaçtır?',frs(F(1,2),1,F(3,2),2,F(5,2)),bul((.5,1,1.5,2,2.5),math.tan(math.asin(.6)+math.atan(.5))))
v=math.atan(1/3); assert abs((1+math.cos(2*v))/math.sin(2*v)-3)<1e-9
a('$0<x<\\dfrac{\\pi}{2}$ olmak üzere,\n@$\\dfrac{1+\\cos 2x}{\\sin 2x}=3$','olduğuna göre, $\\cos 2x$ değeri kaçtır?',frs(F(1,3),F(1,2),F(3,5),F(3,4),F(4,5)),bul((1/3,.5,.6,.75,.8),math.cos(2*v)))
# 36
u=15; A1,B1,C1=(170,26),(170-5*u,26+12*u),(170+5*u,26+12*u); r_=10/3
f=pg([A1,B1,C1],SA,L,2.6)+ci(170,26+12*u-r_*u,r_*u,'#fff',M,2.6)+ci(170,26+12*u-r_*u,3.5,M)+tx(170,17,'A',15)+tx(B1[0]-13,B1[1]+6,'B',15)+tx(C1[0]+13,C1[1]+6,'C',15)+tx(114,112,'13',14,G)+tx(228,112,'13',14,G)+tx(170,B1[1]+19,'10',14,G)
a('$|AB|=|AC|=13$ birim ve $|BC|=10$ birim olan ABC ikizkenar üçgeninin iç teğet çemberi çizilmiştir.','Buna göre, bu çemberin yarıçapı kaç birimdir?',frs(3,F(10,3),F(7,2),4,F(13,3)),bul((3,10/3,3.5,4,13/3),60/18),S(340,232,f))
# 37
u=15; w=lambda p:(70+p[0]*u,206-p[1]*u); t=(12*0+12*6)/(144+36)*1; F0=(12*t,6*t); assert abs((F0[0]-0)*12+(F0[1]-12)*6)<1e-9
A1,B1,C1,D1,E1,F1=map(w,((0,0),(12,0),(12,12),(0,12),(12,6),F0))
f=pg([A1,D1,F1],A,'none',0)+pg([A1,B1,C1,D1],'none',L,2.6)+ln(*A1,*E1,PE,2.8)+ln(*D1,*F1,M,2.8)+rt(F1,D1,E1)+tik(B1,E1)+tik(E1,C1)+tx(56,212,'A',15)+tx(264,212,'B',15)+tx(264,30,'C',15)+tx(56,30,'D',15)+tx(266,121,'E',15)+tx(F1[0]+4,F1[1]+20,'F',15)+tx(160,225,'12',14,G)
a('ABCD bir kenarı 12 birim olan bir kare, E noktası [BC] kenarının orta noktası, $F\\in[AE]$ ve $[DF]\\perp[AE]$’dir.','Buna göre, $|DF|$ uzunluğu kaç birimdir?',['$4\\sqrt5$','$9$','$10$','$\\dfrac{24\\sqrt5}{5}$','$12$'],bul((80**.5,9,10,24/5**.5,12),math.dist((0,12),F0)),S(330,232,f))
# 38
f=path('M50 160A110 110 0 0 1 270 160Z',SA,L,2.6)+ci(160,160,4.5,L)+tx(105,180,'12',14,G)+tx(215,180,'12',14,G)+tx(160,208,'Şekil 1',14)+arrow(292,110,352,110)+pg([(440,55),(385,150),(495,150)],SA,'none',0)+el(440,150,55,14,'#fff3cf')+ln(440,55,385,150,L,2.6)+ln(440,55,495,150,L,2.6)+tx(440,208,'Şekil 2',14)
r_=6; hh=math.sqrt(144-36); n=36*hh/3
a('Yarıçapı 12 birim olan yarım daire biçimindeki bir karton (Şekil 1), düz kenarını oluşturan 12 birimlik iki yarıçap çakışacak biçimde kıvrılarak tabansız bir dik koni elde ediliyor (Şekil 2).','Buna göre, bu koninin hacmi kaç birimküptür?',[f'${k}\\sqrt3\\pi$' for k in(36,54,72,84,96)],bul([k*3**.5 for k in(36,54,72,84,96)],n),S(530,216,f))
# 39
u=20; X=lambda v:150+v*u; Y_=lambda v:196-v*u
f=rc(X(-6),Y_(9.2),14*u,10.4*u,'#fffdf5','#c9b98f',2,4)+''.join(ln(X(i),Y_(9.2),X(i),Y_(-1.2),'#e8e2cd',1) for i in range(-5,8))+''.join(ln(X(-6),Y_(i),X(8),Y_(i),'#e8e2cd',1) for i in range(-1,10))+eks(X(0),Y_(0),X(-5.8),X(7.8),Y_(-1.1),Y_(9.0),False)+tx(X(0)-10,Y_(0)+16,'O',13)+''.join(ci(X(p),Y_(q),5.5,T,L,1.5) for p,q in((1,8),(5,0)))+tx(X(1)+10,Y_(8)+5,'A(1, 8)',14,L,'start')+tx(X(5)+2,Y_(0)-11,'B(5, 0)',14)
m_=F(1,2); c0=4-3*m_; n=F(1,2)*c0*(c0/m_)
a('Üzerine dik koordinat sistemi çizilmiş bir kâğıt, $A(1,8)$ noktası ile $B(5,0)$ noktası çakışacak biçimde bir doğru boyunca katlanıyor.','Buna göre, kat izi ile koordinat eksenleri arasında kalan üçgensel bölgenin alanı kaç birimkaredir?',frs(5,F(25,4),F(15,2),F(25,3),F(25,2)),bul((5,6.25,7.5,25/3,12.5),n),S(330,226,f))
# 40
u=17; c=(170,112); X=lambda v:c[0]+v*u; Y_=lambda v:c[1]-v*u
s_=[(5,0),(-1.4,4.8)]; assert all(abs(3*p+4*q-15)<1e-9 and abs(p*p+q*q-25)<1e-9 for p,q in s_)
f=pg([c,(X(5),Y_(0)),(X(-1.4),Y_(4.8))],MV,'none',0)+ci(*c,5*u,'none',M,2.8)+eks(*c,60,300,212,6,False)+tx(158,130,'O',13)+ln(X(-2.6),Y_(5.7),X(6.4),Y_(-1.05),PE,2.8)+ln(*c,X(-1.4),Y_(4.8),L,2)+''.join(ci(X(p),Y_(q),5,L) for p,q in s_)+tx(X(5)+14,Y_(0)-8,'A',15)+tx(X(-1.4)-10,Y_(4.8)-8 if 0 else Y_(4.8)+18,'B',15)+tx(X(3.0),Y_(3.9)-6,'3x + 4y = 15',14,PE,'start')
a('Dik koordinat düzleminde $3x+4y=15$ doğrusu, $x^2+y^2=25$ çemberini A ve B noktalarında kesmektedir.','Buna göre, OAB üçgeninin alanı kaç birimkaredir?',['6','8','9','10','12'],bul((6,8,9,10,12),sh([(0,0),*s_])),S(380,218,f))
if __name__=='__main__': E.build()
