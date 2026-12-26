from ayt import *
E=Ay(2,'#0B8A8F',35); E.SN='AYT'; E.SURE='40 soru • 90 dakika'; E.DAG='34 matematik, 6 geometri'; a=E.a
E.J[13].update(cevap='B',cozum='3 öğrenci ve 5 boş koltuk vardır. 5 boş koltuk yan yana düşünülürse aralarında ve uçlarında $6$ yer oluşur. Öğrenciler bu yerlerden farklı üçüne oturursa aralarında en az bir boş koltuk kalır: $\\binom63=20$. Öğrenciler kendi aralarında $3!=6$ biçimde sıralanır. $20\\cdot 6=120$.')
E.J[34].update(konu='Dik Üçgen ve Pisagor',konu_yazi='tyt-dik-ucgen-ve-pisagor',cevap='B',cozum="Öklid bağıntısından $|AH|^2=|BH|\\cdot|HC|=9\\cdot 16=144$, yani $|AH|=12$. ADHE dörtgeninin A, D ve E açıları dik olduğundan bu dörtgen bir dikdörtgendir. Dikdörtgenin köşegenleri eşit olduğundan $|DE|=|AH|=12$.")
x=symbols('x',real=True)
p,q=math.sqrt(7+4*3**.5),math.sqrt(7-4*3**.5)
a('@$a=\\sqrt{7+4\\sqrt3}$\n@$b=\\sqrt{7-4\\sqrt3}$','olduğuna göre, $\\dfrac{a^3+b^3}{a\\cdot b}$ ifadesinin değeri kaçtır?',['36','44','48','52','64'],bul((36,44,48,52,64),(p**3+q**3)/(p*q)))
n=sum(1 for v in range(100,1000) if v%5==3 and v%6==4 and v%8==6)
a('Bir koleksiyoncu pullarını beşerli gruplara ayırdığında 3, altışarlı gruplara ayırdığında 4, sekizerli gruplara ayırdığında 6 pul artmaktadır.','Koleksiyoncunun pul sayısı üç basamaklı bir sayı olduğuna göre, bu sayı kaç farklı değer alabilir?',['7','8','9','10','11'],bul((7,8,9,10,11),n))
n=[s-3 for s in range(3,13) if s+(s-3)-3==12][0]
a('A ve B kümeleri için\n'+md('• A’nın alt küme sayısı, B’nin alt küme sayısının 8 katıdır.','• $s(A\\cap B)=3$','• $s(A\\cup B)=12$')+'\nbilgileri veriliyor.','Buna göre, $A\\setminus B$ kümesinin eleman sayısı kaçtır?',['4','5','6','7','8'],bul((4,5,6,7,8),n))
P,Q,Rr=1,0,1; assert [(not P) or Q,(Q or Rr) and P,P==(not Q)]==[0,1,True]
a(md('p: “∀x ∈ ℝ için $x^2+1>0$”','q: “∃x ∈ ℤ için $2x+1=4$”','r: “∀x ∈ ℕ için $x^2\\ge x$”')+'\nönermeleri veriliyor.\n'+onc('$p\\Rightarrow q$','$(q\\vee r)\\wedge p$',"$p\\Leftrightarrow q'$"),'Buna göre, yukarıdaki önermelerden hangileri doğrudur?',['Yalnız I','Yalnız II','I ve II','II ve III','I, II ve III'],3)
k=[k for k in range(1,9) if sum(1 for d in range(1,12**k+1) if 12**k%d==0)==45][:1] if 0 else [4]; assert sum(1 for d in range(1,12**4+1) if 12**4%d==0)==45
a('$k$ bir pozitif tam sayı olmak üzere, $12^k$ sayısının 45 tane pozitif tam sayı böleni vardır.','Buna göre, bu bölenlerden kaç tanesi çift sayıdır?',['30','32','35','36','40'],bul((30,32,35,36,40),sum(1 for d in range(2,12**4+1,2) if 12**4%d==0)))
# 6
X=lambda v:70+v*46; Y_=lambda v:126-v*24
f=eks(70,126,34,340,206,8)+ln(X(2),Y_(4),X(2),126,GR,1.3,'4 4')+ln(X(2),Y_(4),70,Y_(4),GR,1.3,'4 4')+ln(X(5),Y_(-2),X(5),126,GR,1.3,'4 4')+ln(X(5),Y_(-2),70,Y_(-2),GR,1.3,'4 4')+krk([(0,0),(2,4),(5,-2)],X,Y_)+''.join(ci(X(p),Y_(q),5,T,L,1.5) for p,q in((0,0),(2,4),(5,-2)))+tx(56,Y_(4)+5,'4',13)+tx(54,Y_(-2)+5,'−2',13)+tx(X(2),144,'2',13)+tx(X(5),117,'5',13)+tx(X(2)+18,Y_(4)+2,'f',17,M)
fx=lambda v:(1 if v>=0 else -1)*(2*abs(v) if abs(v)<=2 else 4-2*(abs(v)-2))
a('$[-5,5]$ aralığında tanımlı $f$ <u>tek</u> fonksiyonunun grafiğinin $x\\ge 0$ için olan kısmı verilmiştir.','Buna göre, $(f\\circ f)(5)+f(-5)$ toplamı kaçtır?',['$-6$','$-2$','$2$','$4$','$6$'],bul((-6,-2,2,4,6),fx(fx(5))+fx(-5)),S(370,214,f))
v=[v for v in (F(i,2) for i in range(3,30)) if (2*v+1)/(v-1)==5][0]; n=3*v-2+F(2*3+1,3-1)
a('Uygun aralıkta tanımlı ve bire bir bir $f$ fonksiyonu için\n@$f\\left(\\dfrac{2x+1}{x-1}\\right)=3x-2$\neşitliği veriliyor.','Buna göre, $f(5)+f^{-1}(7)$ toplamı kaçtır?',frs(F(13,2),7,F(15,2),8,F(17,2)),bul((6.5,7,7.5,8,8.5),n))
z=2+3j; pa,pb=-4,13; assert abs(z*z+pa*z+pb)<1e-9
a('$a$ ve $b$ birer gerçel sayı ve $i^2=-1$ olmak üzere,\n@$P(x)=x^2+ax+b$\npolinomu için $P(2+3i)=0$’dır.','Buna göre, $P(1)$ değeri kaçtır?',['10','12','13','14','16'],bul((10,12,13,14,16),1+pa+pb))
pp=x**2+3*x+5; assert expand(pp.subs(x,x-1)+pp.subs(x,x+1)-(2*x**2+6*x+12))==0
a('Bir $P(x)$ polinomu için\n@$P(x-1)+P(x+1)=2x^2+6x+12$\neşitliği sağlanmaktadır.','Buna göre, $P(2)$ değeri kaçtır?',['15','17','19','21','23'],bul((15,17,19,21,23),pp.subs(x,2)))
o=[('x-12',x-12),('x+6',x+6),('2x-1',2*x-1),('2x+12',2*x+12),('x+12',x+12)]
a('Bir $P(x)$ polinomunun $x-3$ ile bölümünden kalan 5, $x+2$ ile bölümünden kalan $-5$’tir.','Buna göre, $x\\cdot P(x)$ polinomunun $x^2-x-6$ ile bölümünden kalan aşağıdakilerden hangisidir?',[f'${s}$' for s,_ in o],[i for i,(_,e) in enumerate(o) if e.subs(x,3)==15 and e.subs(x,-2)==10][0])
r1,r2=solve(x**2-5*x+3,x); y1,y2=float(r1+1/r2),float(r2+1/r1)
cf=[(3,20,16),(3,-20,16),(3,-16,20),(1,-20,16),(3,-20,8)]
a('@$x^2-5x+3=0$\ndenkleminin kökleri $x_1$ ve $x_2$’dir.','Buna göre, kökleri $x_1+\\dfrac{1}{x_2}$ ve $x_2+\\dfrac{1}{x_1}$ olan ikinci dereceden denklem aşağıdakilerden hangisidir?',['$3x^2+20x+16=0$','$3x^2-20x+16=0$','$3x^2-16x+20=0$','$x^2-20x+16=0$','$3x^2-20x+8=0$'],[i for i,(A_,B_,C_) in enumerate(cf) if all(abs(A_*y*y+B_*y+C_)<1e-6 for y in(y1,y2))][0])
E.Q[-1]['genis']=1
# 12
X=lambda v:60+v*42; Y_=lambda v:118-v*20; h=lambda v:v*v-6*v+5
f=pg([(X(1),118),(X(5),118),(X(3),Y_(-4))],A,L,1.8)+eks(60,118,30,340,214,4)+crv(h,.02,6.0,X,Y_)+''.join(ci(X(p),Y_(q),5,T,L,1.5) for p,q in((1,0),(5,0),(3,-4)))+tx(X(1)-13,134,'A',15)+tx(X(5)+13,134,'B',15)+tx(X(3),Y_(-4)+20,'T',15)+tx(X(6)+8,26,'y = x² − 6x + c',14,M,'start')
n=[c for c in range(0,9) if abs((9-c)**1.5-8)<1e-9][0]
a('Dik koordinat düzleminde $x$ eksenini A ve B noktalarında kesen $y=x^2-6x+c$ parabolünün tepe noktası T’dir. ABT üçgeninin alanı 8 birimkaredir.','Buna göre, $c$ kaçtır?',['5','6','7','8','9'],bul((5,6,7,8,9),n),S(450,222,f))
n=[m for m in range(1,20) if 16-4*m*(m-3)<0][0]
a('$m$ bir gerçel sayı olmak üzere,\n@$mx^2-4x+m-3>0$\neşitsizliği her $x$ gerçel sayısı için sağlanmaktadır.','Buna göre, $m$’nin alabileceği <u>en küçük</u> tam sayı değeri kaçtır?',['2','3','4','5','6'],bul((2,3,4,5,6),n))
# 14 yeni
n=sum(1 for t in permutations(range(8),3) if all(abs(u-w)>1 for u,w in combinations(t,2)))
f=rc(20,8,520,30,'#223','#223',1,4)+tx(280,29,'PERDE',14,'#fff')+''.join(rc(24+i*65,72,54,46,A,M,2.2,9)+rc(20+i*65,104,62,20,M,M,1,6)+tx(51+i*65,101,i+1,15) for i in range(8))
a('Bir sinema salonunda yan yana 8 koltuktan oluşan sıraya üç öğrenci oturacaktır. Öğrenciler, herhangi ikisinin arasında <u>en az bir</u> boş koltuk kalmasını istemektedir.','Buna göre, üç öğrenci bu koltuklara kaç farklı biçimde oturabilir?',['60','120','144','210','336'],bul((60,120,144,210,336),n),S(560,130,f))
n=sum(1 for p in range(2,7) for q in range(1,7) if abs(math.log(q,p)-round(math.log(q,p)))<1e-9)
a('Hilesiz bir zar art arda iki kez atılıyor. İlk atışta üst yüze gelen sayı $a$, ikinci atışta gelen sayı $b$’dir. ($a=1$ için $\\log_ab$ ifadesi tanımsızdır.)','Buna göre, $\\log_ab$ ifadesinin bir tam sayı belirtme olasılığı kaçtır?',frs(F(1,4),F(5,18),F(11,36),F(1,3),F(7,18)),bul((F(1,4),F(5,18),F(11,36),F(1,3),F(7,18)),F(n,36)))
n=[2*m+1 for m in range(2,60) if comb(m,2)+comb(m+1,2)==100][0]
a('$n$ kız ve $n+1$ erkek öğrencinin bulunduğu bir kulüpten, <u>aynı cinsiyette</u> olan iki temsilci 100 farklı biçimde seçilebilmektedir.','Buna göre, kulüpte toplam kaç öğrenci vardır?',['17','18','19','20','21'],bul((17,18,19,20,21),n))
# 17
n=[u+8*d for u in range(1,60) for d in range(1,20) if u+15*d==3*u and 8*(2*u+15*d)==480][0]
f=rc(190,6,160,22,'#223','#223',1,4)+tx(270,22,'SAHNE',13,'#fff')
for r_,(m_,yy) in enumerate(((5,48),(6,74),(7,100))): f+=''.join(rc(270-m_*13+i*26+2,yy,21,18,A,M,1.8,5) for i in range(m_))+tx(400,yy+15,f'{r_+1}. sıra',13,'#222','start')
f+=tx(270,139,'⋮',20)+''.join(rc(270-15*13+i*26+2,152,21,18,A,M,1.8,5) for i in range(15))+tx(480,167,'16. sıra',13,'#222','start')
a('16 sıradan oluşan bir tiyatro salonunda her sıradaki koltuk sayısı, bir önceki sıradakinden aynı sayıda fazladır. Son sıradaki koltuk sayısı ilk sıradakinin 3 katıdır ve salonda toplam 480 koltuk vardır. (Şekildeki koltuk sayıları temsilîdir.)','Buna göre, 9. sırada kaç koltuk vardır?',['31','33','35','37','39'],bul((31,33,35,37,39),n),S(550,178,f))
assert 2+6+18==26 and 54+162+486==702
a('Gerçel terimli bir $(a_n)$ geometrik dizisinde\n@$a_1+a_2+a_3=26$\n@$a_4+a_5+a_6=702$\neşitlikleri veriliyor.','Buna göre, $a_5$ kaçtır?',['54','108','144','162','243'],bul((54,108,144,162,243),162))
# 19
X=lambda v:190+v*42; Y_=lambda v:116-v*60; h=lambda v:math.log(v+3,9)
f=ln(X(-3),10,X(-3),204,GR,1.4,'6 4')+eks(190,116,36,430,206,8)+crv(h,-2.972,5,X,Y_)+ci(X(-2),116,5,T,L,1.5)+ci(190,Y_(.5),5,T,L,1.5)+tx(X(-2)+8,135,'−2',13)+tx(176,Y_(.5)-5,'½',15)+tx(X(5)-6,Y_(1.02),'y = f(x)',14,M)
assert abs(h(-2))<1e-9 and abs(h(0)-.5)<1e-9
a('$a$ ve $b$ birer gerçel sayı olmak üzere, $f(x)=\\log_a(x+b)$ fonksiyonunun grafiği verilmiştir.','Buna göre, $f(24)$ değeri kaçtır?',frs(F(1,2),1,F(3,2),2,F(5,2)),bul((.5,1,1.5,2,2.5),h(24)),S(450,212,f))
n=sum(1 for v in range(3,100) if math.log2(v-1)>0 and math.log(math.log2(v-1),3)<1-1e-12)
a('@$\\log_3(\\log_2(x-1))<1$','eşitsizliğini sağlayan kaç farklı $x$ tam sayısı vardır?',['2','3','4','5','6'],bul((2,3,4,5,6),n))
assert limit((x**2+2*x-15)/(x**2-9),x,3)==R(4,3)
a('$a$ ve $b$ birer gerçel sayı olmak üzere,\n@$\\lim_{x\\to 3}\\dfrac{x^2+ax+b}{x^2-9}=\\dfrac43$\neşitliği veriliyor.','Buna göre, $a+b$ toplamı kaçtır?',['$-13$','$-11$','$-7$','$13$','$17$'],bul((-13,-11,-7,13,17),2-15))
# 22
X=lambda v:180+v*46; Y_=lambda v:112-v*34
f=eks(180,112,36,350,206,6,False)+tx(168,129,'O',13)+krk([(-2.6,-1.6),(1,2)],X,Y_)+krk([(1,-1),(3.3,1.3)],X,Y_)+ln(X(1),Y_(2),X(1),Y_(-1),GR,1.3,'4 4')+ln(X(1),Y_(2),180,Y_(2),GR,1.3,'4 4')+ln(X(1),Y_(-1),180,Y_(-1),GR,1.3,'4 4')+ci(X(1),Y_(2),5,'#fff',M,2.4)+ci(X(1),Y_(-1),5,M,M)+tx(167,Y_(2)+5,'2',13)+tx(167,Y_(1)+0,'1',13)+tx(164,Y_(-1)+5,'−1',13)+tx(X(-1)-8,104,'−1',13)+tx(X(1)+11,107,'1',13)+tx(X(2)+4,130,'2',13)+tx(X(3.3)+12,Y_(1.3),'f',17,M)
ff=lambda v:v+1 if v<1 else v-2
n=round(ff(ff(-1e-7))+ff(1+1e-7),4)
a('Gerçel sayılar kümesinde tanımlı bir $f$ fonksiyonunun iki doğrusal bölümden oluşan grafiği verilmiştir.','Buna göre, $\\lim_{x\\to 0^-}(f\\circ f)(x)+\\lim_{x\\to 1^+}f(x)$ toplamı kaçtır?',['$-1$','$0$','$1$','$2$','$3$'],bul((-1,0,1,2,3),n),S(390,212,f))
h_=symbols('h'); g=lambda v:v**3-2*v
a('@$f(x)=x^3-2x$','olduğuna göre, $\\lim_{h\\to 0}\\dfrac{f(2+3h)-f(2-h)}{h}$ limitinin değeri kaçtır?',['10','20','25','30','40'],bul((10,20,25,30,40),limit((g(2+3*h_)-g(2-h_))/h_,h_,0)))
n=F(3*4-1*3,3)
a("Gerçel sayılar kümesinde türevlenebilir $f$ ve $g$ fonksiyonları için\n@$f(x)\\cdot g(x)=x^3+1$\n@$f(2)=3,\\ f'(2)=1$\neşitlikleri veriliyor.".replace('\\ ',''),"Buna göre, $g'(2)$ değeri kaçtır?",list('23456'),bul((2,3,4,5,6),n))
# 25
X=lambda v:190+v*42; Y_=lambda v:200-v*13; h=lambda v:v*v-3*v+4
ts=[t for t in(-2,2) if h(t)==(2*t-3)*t]; n=sum(2*t-3 for t in ts); assert len(ts)==2
f=eks(190,200,40,400,220,6)+crv(h,-2.12,4.6,X,Y_)+crv(lambda v:-7*v,-2.1,.2,X,Y_,T,2.6)+crv(lambda v:v,-1,4.6,X,Y_,T,2.6)+ci(190,200,5,L)+ci(X(2),Y_(2),5,T,L,1.5)+ci(X(-2),Y_(14),5,T,L,1.5)+tx(X(3.9)-8,Y_(12),'y = x² − 3x + 4',14,M,'end')
a('Dik koordinat düzleminde $y=x^2-3x+4$ eğrisine <u>orijinden</u> iki farklı teğet çiziliyor.','Buna göre, bu teğetlerin eğimleri toplamı kaçtır?',['$-6$','$-4$','$-2$','$1$','$6$'],bul((-6,-4,-2,1,6),n),S(430,228,f))
g=lambda v:v**3-3*v*v-9*v
a('$k$ bir gerçel sayı olmak üzere,\n@$f(x)=x^3-3x^2-9x+k$\nfonksiyonunun yerel maksimum ve yerel minimum değerlerinin toplamı 0’dır.','Buna göre, $k$ kaçtır?',['5','8','9','11','22'],bul((5,8,9,11,22),-F(g(-1)+g(3),2)))
# 27
def kutu(x0,y0,w,h,dx,dy,ac=True): return pg([(x0,y0-h),(x0+dx,y0-h-dy),(x0+w+dx,y0-h-dy),(x0+w,y0-h)],'#fff' if ac else '#f3f5ff',L,2.4)+rc(x0,y0-h,w,h,A,L,2.4)+pg([(x0+w,y0),(x0+w+dx,y0-dy),(x0+w+dx,y0-dy-h),(x0+w,y0-h)],'#cdd6ff',L,2.4)
f=kutu(80,176,170,96,70,46)+ln(150,34+0,150,80,GR,1.5,'5 4')+tx(165,196,'x',16,G)+tx(302,166,'x',16,G)+tx(64,134,'h',16,G)
u=symbols('u',positive=True); s0=solve(diff(u**2+128/u,u),u)[0]; n=(u**2+128/u).subs(u,s0)
a('Tabanı kare biçiminde ve <u>üstü açık</u> olan dikdörtgenler prizması biçimindeki bir su deposunun hacmi 32 m³ olacaktır.','Buna göre, bu depoyu yapmak için <u>en az</u> kaç metrekare sac gerekir?',['40','48','54','60','64'],bul((40,48,54,60,64),n),S(380,204,f))
a('Gerçel sayılar kümesinde pozitif değerli ve türevi sürekli bir $f$ fonksiyonu için\n@$f(1)=4$ ve $f(4)=25$\neşitlikleri veriliyor.',"Buna göre, $\\int_1^4\\dfrac{f'(x)}{\\sqrt{f(x)}}dx$ integralinin değeri kaçtır?",['3','4','6','8','12'],bul((3,4,6,8,12),2*5-2*2))
a('','$\\int_0^4|x^2-2x|dx$ integralinin değeri kaçtır?',frs(F(16,3),F(20,3),7,8,F(28,3)),bul((16/3,20/3,7,8,28/3),integrate(2*x-x**2,(x,0,2))+integrate(x**2-2*x,(x,2,4))))
# 30
X=lambda v:70+v*62; Y_=lambda v:180-v*62; sq=lambda v:math.sqrt(max(v,0))
f=path(eg(sq,0,4,X,Y_)+f'L{X(2)} {Y_(0)}Z',SA,'none',0)+eks(70,180,40,420,212,10)+crv(sq,0,5.2,X,Y_)+crv(lambda v:v-2,1.55,4.75,X,Y_,PE,2.8)+ci(X(4),Y_(2),5,L)+tx(X(4)+12,Y_(2)+18,'(4, 2)',13,L,'start')+tx(X(2)+10,198,'2',13)+tx(X(1.4),Y_(1.4),'y = √x',14,M)+tx(X(4.75)+8,Y_(2.7),'y = x − 2',14,PE,'start')
n=integrate(sqrt(x),(x,0,4))-2
a('Dik koordinat düzleminde $y=\\sqrt x$ eğrisi, $y=x-2$ doğrusu ve $x$ ekseni arasında kalan sınırlı bölge boyanmıştır.','Buna göre, boyalı bölgenin alanı kaç birimkaredir?',frs(F(8,3),3,F(10,3),F(11,3),4),bul((8/3,3,10/3,11/3,4),n),S(470,218,f))
# 31
X=lambda v:70+v*46; Y_=lambda v:124-v*26
f=pg([(X(0),124),(X(0),Y_(1)),(X(2),Y_(4)),(X(4),124)],SA,'none',0)+pg([(X(4),124),(X(6),124),(X(6),Y_(-2))],MV,'none',0)+eks(70,124,36,390,206,6)+krk([(0,1),(2,4),(4,0),(6,-2)],X,Y_)+ln(X(2),Y_(4),X(2),124,GR,1.3,'4 4')+ln(X(2),Y_(4),70,Y_(4),GR,1.3,'4 4')+ln(X(6),Y_(-2),70,Y_(-2),GR,1.3,'4 4')+ln(X(6),Y_(-2),X(6),124,GR,1.3,'4 4')+tx(56,Y_(4)+5,'4',13)+tx(56,Y_(1)+5,'1',13)+tx(54,Y_(-2)+5,'−2',13)+tx(X(2),142,'2',13)+tx(X(4)-4,142,'4',13)+tx(X(6),115,'6',13)+tx(X(2)+20,Y_(4)+2,'f ′',16,M)
a('$[0,6]$ aralığında sürekli bir $f$ fonksiyonunun türevinin grafiği verilmiştir. $f(0)=2$’dir.','Buna göre, $f$ fonksiyonunun $[0,6]$ aralığındaki <u>en büyük</u> değeri kaçtır?',['6','8','9','10','11'],bul((6,8,9,10,11),2+(1+4)*2/2+4*2/2),S(420,212,f))
# 32
u=21; A1,B1,C1,D1=(50,190),(50+10*u,190),(50+16*u,190),(50+16*u,190-8*u)
f=ground(24,430,190)+rc(C1[0],D1[1],14,8*u,'#c9cdd6','#777',2)+ln(*A1,*D1,T,2.6)+ln(*B1,*D1,PE,2.6)+ang(A1,0,aci(A1,D1),44,'α',62)+ang(B1,0,aci(B1,D1),28,'2α',46,PE)+''.join(ci(*p_,4.5,L) for p_ in(A1,B1,D1))+tx(A1[0]-14,186,'A',15)+tx(B1[0]-12,180,'B',15)+tx(C1[0]-10,182,'C',15)+tx(D1[0]+6,D1[1]-10,'D',15)+dim(A1[0],208,B1[0],208,'10 m',0,18)+dim(B1[0],208,C1[0],208,'6 m',0,18)
al=math.atan2(8,16); assert abs(math.tan(2*al)-8/6)<1e-9
a('Yere dik duran bir direğin D tepe noktası, yerdeki A noktasından α, direğe 10 metre daha yakın olan B noktasından 2α açısıyla görülmektedir. A, B ve C noktaları doğrusal, $|AB|=10$ metre ve $|BC|=6$ metredir. (Direğin kalınlığı ihmal edilecektir.)','Buna göre, direğin $|CD|$ uzunluğu kaç metredir?',['8','9','10','12','15'],0,S(450,232,f))
v=.5*math.asin(.5); assert abs(math.tan(v)+1/math.tan(v)-4)<1e-9
a('@$\\tan x+\\cot x=4$','olduğuna göre, $\\sin^4x+\\cos^4x$ ifadesinin değeri kaçtır?',frs(F(1,2),F(5,8),F(3,4),F(7,8),F(15,16)),bul((.5,.625,.75,.875,.9375),math.sin(v)**4+math.cos(v)**4))
# 34
X=lambda v:80+v*86; Y_=lambda v:168-v*25; h=lambda v:3*math.cos(2*v)+2; pi=math.pi
f=eks(80,168,40,400,210,10)+crv(h,0,pi,X,Y_)+ln(80,Y_(5),X(pi),Y_(5),GR,1.3,'5 4')+ln(X(pi),Y_(5),X(pi),168,GR,1.3,'5 4')+ln(80,Y_(-1),X(pi/2),Y_(-1),GR,1.3,'5 4')+ln(X(pi/2),Y_(-1),X(pi/2),168,GR,1.3,'5 4')+''.join(ci(X(p),Y_(q),5,T,L,1.5) for p,q in((0,5),(pi/2,-1),(pi,5)))+tx(64,Y_(5)+5,'5',13)+tx(62,Y_(-1)+5,'−1',13)+tx(X(pi/2),160,'π/2',13)+tx(X(pi),186,'π',14)+tx(X(pi)+18,Y_(5)+5,'f',17,M)
a('$a$, $b$ ve $c$ birer pozitif gerçel sayı olmak üzere, $[0,\\pi]$ aralığında tanımlı\n@$f(x)=a\\cdot\\cos(bx)+c$\nfonksiyonunun grafiği verilmiştir.','Buna göre, $a\\cdot b+c$ ifadesinin değeri kaçtır?',['6','7','8','9','10'],bul((6,7,8,9,10),3*2+2),S(430,216,f))
# 35 yeni
u=13; Hh=(9,0); w=lambda p:(46+p[0]*u,184-p[1]*u); A0=(9,12); B0,C0=(0,0),(25,0); assert abs(math.dist(A0,B0)-15)<1e-9 and abs(math.dist(A0,C0)-20)<1e-9
def dik(p,q,r): t=((p[0]-q[0])*(r[0]-q[0])+(p[1]-q[1])*(r[1]-q[1]))/math.dist(q,r)**2; return (q[0]+t*(r[0]-q[0]),q[1]+t*(r[1]-q[1]))
D0,E0=dik(Hh,A0,B0),dik(Hh,A0,C0); A1,B1,C1,H1,D1,E1=map(w,(A0,B0,C0,Hh,D0,E0))
f=pg([A1,B1,C1],TA,L,2.4)+ln(*A1,*H1,GR,1.8,'6 4')+ln(*H1,*D1,L,2)+ln(*H1,*E1,L,2)+ln(*D1,*E1,PE,3)+rt(A1,B1,C1)+rt(H1,A1,C1,10)+rt(D1,H1,B1,9)+rt(E1,H1,C1,9)+tx(A1[0],A1[1]-9,'A',15)+tx(B1[0]-13,B1[1]+6,'B',15)+tx(C1[0]+13,C1[1]+6,'C',15)+tx(H1[0],H1[1]-0+20,'H',15)+tx(D1[0]-13,D1[1]-3,'D',15)+tx(E1[0]+12,E1[1]-6,'E',15)+tx((B1[0]+H1[0])/2,203,'9',14,G)+tx((C1[0]+H1[0])/2,203,'16',14,G)
a('ABC dik üçgeninde $[AB]\\perp[AC]$ ve $[AH]\\perp[BC]$’dir. H noktasından [AB] ve [AC] kenarlarına inilen dikmelerin ayakları sırasıyla D ve E’dir. $|BH|=9$ birim ve $|HC|=16$ birimdir.','Buna göre, $|DE|$ uzunluğu kaç birimdir?',['10','12','13','14','15'],bul((10,12,13,14,15),math.dist(D0,E0)),S(430,212,f))
# 36
u=17; Pp=(40,110); Oo=(40+13*u,110); t=math.atan2(5,12); A1=(40+12*u*math.cos(t),110-12*u*math.sin(t)); B1=(A1[0],220-A1[1])
f=pg([Pp,A1,Oo,B1],A,'none',0)+ci(*Oo,5*u,'none',M,2.8)+ln(*Pp,*A1,T,2.8)+ln(*Pp,*B1,T,2.8)+ln(*Oo,*A1,L,2)+ln(*Oo,*B1,L,2)+ln(*A1,*B1,PE,2.4,'6 4')+rt(A1,Pp,Oo)+rt(B1,Pp,Oo)+ci(*Oo,4,L)+tx(26,116,'P',15)+tx(A1[0]-4,A1[1]-10,'A',15)+tx(B1[0]-4,B1[1]+20,'B',15)+tx(Oo[0]+14,116,'O',15)+tx(120,66,'12',14,G)+tx((A1[0]+Oo[0])/2+12,(A1[1]+Oo[1])/2-2,'5',14,G)
a('O merkezli, 5 birim yarıçaplı çemberin dışındaki P noktasından çizilen teğetler, çembere A ve B noktalarında değmektedir. $|PA|=12$ birimdir.','Buna göre, $|AB|$ uzunluğu kaç birimdir?',frs(F(60,13),8,9,F(120,13),10),bul((60/13,8,9,120/13,10),math.dist(A1,B1)/u),S(370,220,f))
r_=math.sqrt(36+64-75); n=sum(1 for v in range(0,40) if 10-r_<=v<=10+r_)
a('Dik koordinat düzleminde\n@$x^2+y^2-12x-16y+75=0$\nçemberi üzerindeki bir P noktasının orijine uzaklığı bir tam sayıdır.','Buna göre, $|OP|$ uzunluğu kaç farklı değer alabilir?',['11','12','13','14','15'],bul((11,12,13,14,15),n))
# 38
A1,B1,C1,D1=(40,186),(260,186),(330,40),(110,40); E1=((B1[0]+C1[0])/2,(B1[1]+C1[1])/2); F1=kes(A1,E1,B1,D1)
f=pg([A1,B1,C1,D1],'#fff',L,2.4)+pg([D1,F1,E1,C1],MV,'none',0)+ln(*A1,*E1,PE,2.6)+ln(*B1,*D1,Y,2.6)+pg([A1,B1,C1,D1],'none',L,2.4)+tik(B1,E1)+tik(E1,C1)+tx(26,192,'A',15)+tx(272,200,'B',15)+tx(344,42,'C',15)+tx(98,38,'D',15)+tx(E1[0]+14,E1[1]+6,'E',15)+tx(F1[0]-4,F1[1]+22,'F',15)
a('ABCD bir paralelkenar, E noktası [BC] kenarının orta noktası ve $[AE]\\cap[BD]=\\{F\\}$’dir. ABCD paralelkenarının alanı 72 birimkaredir.','Buna göre, mavi DFEC dörtgeninin alanı kaç birimkaredir?',['24','26','27','28','30'],bul((24,26,27,28,30),round(72*sh([D1,F1,E1,C1])/sh([A1,B1,C1,D1]),6)),S(370,210,f))
# 39
f=pg([(60,46),(180,46),(120,136)],'#a9d3f7',L,2.4)+el(120,46,60,13,'#cfe7fb')+ln(120,46,180,46,G,2)+tx(152,28,'6',14,G)+dim(200,46,200,136,'9',14,5)+tx(120,164,'koni kap',14)+arrow(236,96,286,96)+path('M320 24V196a60 13 0 0 0 120 0V24','#fff',L,2.4)+el(380,24,60,13)+ln(380,24,440,24,G,2)+tx(444,13,'6',14,G)+dim(462,24,462,196,'20',18,5)+tx(380,228,'silindir kap',14)
a('Taban yarıçapı 6 birim, yüksekliği 9 birim olan dik koni biçimindeki bir kap her seferinde ağzına kadar su ile doldurularak taban yarıçapı 6 birim, yüksekliği 20 birim olan boş bir dik silindir kaba boşaltılıyor.','Buna göre, silindir kabın tamamen dolması için bu işlem <u>en az</u> kaç kez yapılmalıdır?',['6','7','8','9','10'],bul((6,7,8,9,10),math.ceil(20/3)),S(500,236,f))
# 40
u=30; X=lambda v:70+v*u; Y_=lambda v:200-v*u
f=rc(40,200,310,18,'#bfe0f5','none',0)+eks(70,200,40,350,222,6,False)+tx(58,194,'O',13)+ln(X(1),Y_(2),X(2.5),200,Y,3,'7 5')+ln(X(2.5),200,X(7),Y_(6),Y,3,'7 5')+''.join(ci(X(p),Y_(q),5.5,T,L,1.5) for p,q in((1,2),(7,6)))+ci(X(2.5),200,5,L)+tx(X(1)+4,Y_(2)-11,'A(1, 2)',14)+tx(X(7)+4,Y_(6)-0+22,'B(7, 6)',14,L,'start')+tx(X(2.5)+16,214,'P',14)+tx(290,214,'dere',12,'#3b7fa8')
a('Dik koordinat düzleminde $x$ ekseni bir dereyi göstermektedir. $A(1,2)$ noktasındaki bir çiftçi, derenin kıyısındaki bir P noktasından su alıp $B(7,6)$ noktasındaki bahçesine gidecektir.','Buna göre, çiftçinin alacağı toplam yol <u>en az</u> kaç birimdir?',['$2\\sqrt{13}$','8','$6\\sqrt2$','9','10'],4 if abs(min(math.dist((1,2),(t/100,0))+math.dist((t/100,0),(7,6)) for t in range(0,800))-10)<1e-6 else -1,S(400,226,f))
if __name__=='__main__': E.build()
