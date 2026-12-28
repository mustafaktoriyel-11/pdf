from mlib import *
import mpmath as mp; mp.mp.dps=40
AD='Yay Uzunluğu ve Dönel Yüzey Alanı'; G='İntegral'; ex,L,pi,R,q,m=sp.exp,sp.log,sp.pi,sp.Rational,sp.sqrt,math; e_=lambda z:'e'+us(z)
say_=lambda f,a,b: sp.Float(mp.quad(sp.lambdify(x,f,'mpmath'),[mp.mpf(sp.N(a,40)),mp.mpf(sp.N(b,40))]),36)
U=lambda f,a,b: say_(q(1+sp.diff(f,x)**2),a,b)                 # yay uzunluğu
S=lambda f,a,b: say_(2*pi*f*q(1+sp.diff(f,x)**2),a,b)          # x ekseni etrafında yüzey
SY=lambda f,a,b: say_(2*pi*x*q(1+sp.diff(f,x)**2),a,b)         # y ekseni etrafında yüzey
O=Ozet(AD,'Uzunluk formülü • Tam kareye dönen eğriler • Zincir eğrisi<br>Dönel yüzey alanı • Küre ve y ekseni')
p=Pl(230,150,(0,3.6),(0,4.6)); h=lambda v:2/3*v**1.5; p.f(h,0,3.45,K,3).n(0,0,D).n(3,h(3),D).i((3,'3')).ks(3,0,3,h(3)); a_,b_=1.35,2.15; p.b+=ln(p.X(a_),p.Y(h(a_)),p.X(b_),p.Y(h(a_)),A,2.2)+ln(p.X(b_),p.Y(h(a_)),p.X(b_),p.Y(h(b_)),A,2.2)+ln(p.X(a_),p.Y(h(a_)),p.X(b_),p.Y(h(b_)),TR,2.6); p.l(1.75,h(a_),'dx',0,17,A,13.5).l(b_,1.55,'dy',15,4,A,13.5)
O.sayfa('Uzunluk Formülü','Eğriyi küçük doğru parçalarına böl, Pisagor uygula',ekle(p.yaz(235,430),(306,62,'küçük parça: √(dx² + dy²)',TR,14),(306,88,'dx dışarı alınır,',D,14),(306,110,'geriye √(1 + f′(x)²) kalır.',D,14)),['L = '+It('a','b')+' √(1 + (f′(x))²) dx'],1,
('Şekildeki eğri','y = {2|3} x√x eğrisinin 0 ≤ x ≤ 3 parçası kaç birimdir?',[('f′(x) = √x','türev'),(It(0,3)+' √(1 + x) dx','formül'),('{2|3} · (8 − 1) = '+chk('{14|3}',U(R(2,3)*x*q(x),0,3)),'ilkel {2|3}(1 + x)'+us('3/2'))]),
('Doğruyla sına','y = 2x doğrusunun 0 ≤ x ≤ 3 parçası kaç birimdir?',[(It(0,3)+' √(1 + 4) dx','f′(x) = 2'),(chk('3√5',U(2*x,0,3)),'Pisagor: √(9 + 36)')]),
'Parça kısaldıkça kiriş ile eğri arasındaki fark kaybolur; kirişlerin toplamı eğrinin uzunluğuna yaklaşır.',
'Türevin karesini almayı unutmak. Kök içinde f(x) değil (f′(x))² vardır.',
ss(('y = {3|4}x, 0 ≤ x ≤ 8 parçasının uzunluğu kaçtır?','10',U(R(3,4)*x,0,8)),('y = {2|3} x√x, 0 ≤ x ≤ 8 parçasının uzunluğu kaçtır?','{52|3}',U(R(2,3)*x*q(x),0,8)),('y = x√x, 0 ≤ x ≤ {4|3} parçasının uzunluğu kaçtır?','{56|27}',U(x*q(x),0,R(4,3)))))
b=''
for i,(u1,u2,u3) in enumerate((('f′(x)','x − 1/(4x)',A),('1 + (f′(x))²','x² + 1/2 + 1/(16x²)',A),('kökü','x + 1/(4x)',TR))):
    x0=14+i*186; b+=rc(x0,20,166,66,'#fcf1f3' if i<2 else '#fff3dc',A if i<2 else '#e6b65a',2,10)+tx(x0+83,46,u1,13.5,D)+tx(x0+83,70,u2,14,u3)+(ok(x0+168,53,x0+183,53,TR,2.2) if i<2 else '')
O.sayfa('Tam Kareye Dönen Eğriler','Ortadaki eksi artıya döner, kök kalkar',svg((4,8,560,92),b,500),['f′ = u − {1|4u} ise √(1 + f′²) = u + {1|4u}'],1,
('Logaritmalı','y = {x²|2} − {ln x|4} eğrisinin 1 ≤ x ≤ 2 parçası kaç birimdir?',[('f′(x) = x − {1|4x}','türev'),(It(1,2)+' (x + {1|4x}) dx','kök kalktı'),(chk('{3|2} + {ln 2|4}',U(x**2/2-L(x)/4,1,2)),'integral')]),
('Kesirli','y = {x³|6} + {1|2x} eğrisinin 1 ≤ x ≤ 2 parçası kaç birimdir?',[('f′(x) = {x²|2} − {1|2x²}','türev'),(It(1,2)+' ({x²|2} + {1|2x²}) dx','aynı düzen'),(chk('{17|12}',U(x**3/6+1/(2*x),1,2)),'{7|6} + {1|4}')]),
'(a − b)² + 4ab = (a + b)². Bu eğrilerde 4ab = 1 olduğundan 1 eklemek ortadaki işareti değiştirir.',
'√(1 + f′²) yerine 1 + f′ yazmak. Kök, toplamın terimlerine dağılmaz.',
ss(('f′(x) = x² − {1|4x²} ise √(1 + f′²) neye eşittir? (x &gt; 0)','x² + {1|4x²}',x**2+1/(4*x**2)),('y = {x³|3} + {1|4x}, 1 ≤ x ≤ 2 parçasının uzunluğu kaçtır?','{59|24}',U(x**3/3+1/(4*x),1,2)),('y = {x²|2} − {ln x|4}, 1 ≤ x ≤ e parçasının uzunluğu kaçtır?','{e²|2} − {1|4}',U(x**2/2-L(x)/4,1,sp.E))))
p=Pl(260,130,(-1.75,1.75),(0,3.1)); p.f(m.cosh,-1.72,1.72,K,3.2).n(-1.72,m.cosh(1.72),TR).n(1.72,m.cosh(1.72),TR).n(0,1,D).l(0,1,'1',12,16,D,13)
O.sayfa('Zincir Eğrisi','İki ucundan asılan kablo bu eğriyi çizer',ekle(p.yaz(230,480),(350,66,'y = (eˣ + e⁻ˣ) ÷ 2',K,14.5),(350,92,'Parabole benzer',D,14),(350,114,'ama parabol değildir.',D,14)),[f'y = {{{e_("x")} + {e_("−x")}|2}} ise √(1 + y′²) = {{{e_("x")} + {e_("−x")}|2}}'],1,
('0’dan ln 2’ye','Zincir eğrisinin 0 ≤ x ≤ ln 2 parçası kaç birimdir?',[(f'[{{{e_("x")} − {e_("−x")}|2}}], 0’dan ln 2’ye','ilkel'),('{2 − 1/2|2} − 0','sınırlar'),(chk('{3|4}',U((ex(x)+ex(-x))/2,0,L(2))),'birim')]),
('Bütün tel','Aynı eğrinin −1 ≤ x ≤ 1 parçası kaç birimdir?',[(f'2 · [{{{e_("x")} − {e_("−x")}|2}}], 0’dan 1’e','simetri'),(chk('e − {1|e}',U((ex(x)+ex(-x))/2,-1,1)),'≈ 2,35')]),
f'y′ = {{{e_("x")} − {e_("−x")}|2}}. Karesine 1 eklenince −2 yerine +2 gelir ve yine y’nin karesi çıkar.',
'Sarkan kabloyu parabol sanmak. Az sarkan telde iki eğri çok yakındır ama aynı değildir.',
ss(('Zincir eğrisinin 0 ≤ x ≤ ln 3 parçası kaç birimdir?','{4|3}',U((ex(x)+ex(-x))/2,0,L(3))),('Zincir eğrisinin 0 ≤ x ≤ ln 4 parçası kaç birimdir?','{15|8}',U((ex(x)+ex(-x))/2,0,L(4))),('Zincir eğrisinin en alt noktası hangi yüksekliktedir?','1',1)))
p=Pl(220,150,(0,2.5),(-1.7,1.7)); X_,Y_=p.X,p.Y; g=m.sqrt; ku=lambda z,rr:' L'.join(f'{X_(v):.1f} {Y_(z*g(v)):.1f}' for v in rr); N=[2*(i/40)**2 for i in range(41)]
el=lambda v,c,k_,f='none':f'<ellipse cx="{X_(v):.1f}" cy="{Y_(0):.1f}" rx="{(Y_(0)-Y_(g(v)))*.24:.1f}" ry="{Y_(0)-Y_(g(v)):.1f}" fill="{f}" stroke="{c}" stroke-width="{k_}"/>'
s1=path('M'+ku(1,N)+' L'+ku(-1,N[::-1])+'Z','#fcf1f3',K,2.4)+el(2,K,2,'#f7dfe5')
B_=[1+.28*i/10 for i in range(11)]; s1+=path('M'+ku(1,B_)+f' A{(Y_(0)-Y_(g(1.28)))*.24:.1f} {Y_(0)-Y_(g(1.28)):.1f} 0 0 1 {X_(1.28):.1f} {Y_(-g(1.28)):.1f} L'+ku(-1,B_[::-1])+f' A{(Y_(0)-Y_(1))*.24:.1f} {Y_(0)-Y_(1):.1f} 0 0 0 {X_(1):.1f} {Y_(1):.1f}Z','rgba(242,184,75,.55)',TR,2)
p.b=s1+p.b
O.sayfa('Dönel Yüzey Alanı','Eğri dönünce her parça ince bir şerit çizer',ekle(p.yaz(250,480),(310,62,'şeridin boyu: 2π · f(x)',D,14),(310,86,'eni: eğrinin küçük parçası',TR,14),(310,110,'(dx değil, √(1 + f′²) dx)',TR,14)),['S = 2π '+It('a','b')+' f(x) · √(1 + (f′(x))²) dx'],1,
('Şekildeki yüzey','y = √x, 0 ≤ x ≤ 2 parçası x ekseni etrafında döndürülüyor. Yüzey alanı kaçtır?',[('√x · √(1 + 1/(4x)) = {√(4x + 1)|2}','sadeleştir'),('π '+It(0,2)+' √(4x + 1) dx','2’ler gider'),('{π|6} · (27 − 1) = '+chk('{13π|3}',S(q(x),0,2)),'birimkare')]),
('Koni','y = x, 0 ≤ x ≤ 3 parçası x ekseni etrafında döndürülüyor. Yanal alan kaçtır?',[('2π '+It(0,3)+' x · √2 dx','f′(x) = 1'),('{9 · 2√2 · π|2} = '+chk('9√2 · π',S(x,0,3)),'πra: r = 3, a = 3√2')]),
'Şeridin eni eğri boyunca ölçülür. dx alınırsa eğik yüzeyde alan olduğundan küçük çıkar.',
'Hacim formülüyle karıştırmak. Hacimde π · f², yüzeyde 2π · f · √(1 + f′²) vardır.',
ss(('y = 2x, 0 ≤ x ≤ 3, x ekseni etrafında yüzey alanı kaçtır?','18√5 · π',S(2*x,0,3)),('y = 4, 0 ≤ x ≤ 5, x ekseni etrafında yüzey alanı (silindir) kaçtır?','40π',40*pi),('y = √x, 0 ≤ x ≤ 6, x ekseni etrafında yüzey alanı kaçtır?','{62π|3}',S(q(x),0,6))))
r0=62; cx,cy=96,82; hx=lambda t:cx+r0*c_(t); vy=lambda t:cy-r0*s_(t)
b=ci(cx,cy,r0,'#fcf1f3',K,2.6)
t1,t2=12,46; b+=path(f'M{hx(t1):.1f} {vy(t1):.1f}A{r0} {r0} 0 0 0 {hx(t2):.1f} {vy(t2):.1f}A{r0*c_(t2):.1f} {r0*c_(t2)*.22:.1f} 0 0 1 {hx(180-t2):.1f} {vy(t2):.1f}A{r0} {r0} 0 0 0 {hx(180-t1):.1f} {vy(t1):.1f}A{r0*c_(t1):.1f} {r0*c_(t1)*.22:.1f} 0 0 0 {hx(t1):.1f} {vy(t1):.1f}Z','rgba(242,184,75,.55)',TR,2.2)
b+=ln(178,vy(t1),178,vy(t2),D,1.8)+ln(173,vy(t1),183,vy(t1),D,1.8)+ln(173,vy(t2),183,vy(t2),D,1.8)+tx(194,(vy(t1)+vy(t2))/2+5,'h',15,D)+tx(cx,cy+38,'yarıçap r',13,K)
b+=tx(238,58,'kuşağın alanı: 2πr · h',14.5,TR,'start')+tx(238,84,'Yeri değil, yalnız yüksekliği önemli.',13.5,D,'start')+tx(238,108,'h = 2r olunca bütün küre: 4πr²',13.5,D,'start')
O.sayfa('Küre ve Y Ekseni','Çemberde f · √(1 + f′²) hep r’ye eşittir',svg((20,8,510,148),b,480),['S = 2π '+It('a','b')+' x · √(1 + (f′(x))²) dx &nbsp; (y ekseni etrafında, 0 ≤ a)'],1,
('Küre','y = √(r² − x²) eğrisi x ekseni etrafında döndürülüyor. Kürenin alanı nedir?',[('√(1 + f′²) = {r|√(r² − x²)}','sadeleşir'),('2π '+It('−r','r')+' r dx','f ile çarp'),('4πr²','2π · r · 2r')]),
('Çanak anten','y = x², 0 ≤ x ≤ √6 parçası y ekseni etrafında döndürülüyor. Alan kaçtır?',[('2π '+It(0,'√6')+' x√(1 + 4x²) dx','y ekseni'),('{π|6} · (125 − 1)','u = 1 + 4x²'),(chk('{62π|3}',SY(x**2,0,q(6))),'birimkare')]),
'Kürede kutba yaklaştıkça şerit kısalır ama eğikliği artar. İkisi birbirini tam dengeler.',
'y ekseni etrafında dönerken çevreye 2π · f(x) yazmak. Eksene uzaklık artık x’tir.',
ss(('Yarıçapı 6 olan kürede yüksekliği 2 olan kuşağın alanı kaçtır?','24π',24*pi),('y = x², 0 ≤ x ≤ √2, y ekseni etrafında yüzey alanı kaçtır?','{13π|3}',SY(x**2,0,q(2))),('y = x, 0 ≤ x ≤ 1, y ekseni etrafında yüzey alanı kaçtır?','√2 · π',SY(x,0,1))))
t=TestM(AD,'<span>Yay uzunluğu • Tam kare •</span><span>Dönel yüzey • Küre</span>',227); k=t.q
uz=lambda fn,a,b,ans,v,pool,coz: k(f'{fn} eğrisinin {a} ≤ x ≤ {b} parçasının uzunluğu kaç birimdir?',ans,v,pool,coz)
k('y = {3|4}x doğrusunun 0 ≤ x ≤ 8 parçasının uzunluğu kaç birimdir?','10',U(R(3,4)*x,0,8),['6','8','9','12','14'],It(0,8)+' √(1 + 9/16) dx = 8 · {5|4}.')
uz('y = {2|3} x√x','0','8','{52|3}',U(R(2,3)*x*q(x),0,8),['18','{38|3}','{16|3}','{56|3}','{26|3}'],'f′ = √x: {2|3} · (27 − 1).')
uz('y = x√x','0','{4|3}','{56|27}',U(x*q(x),0,R(4,3)),['{64|27}','{8|3}','{7|4}','{28|27}','{4|3}'],'f′² = {9x|4}: {8|27} · (8 − 1).')
uz('y = {x²|2} − {ln x|4}','1','2','{3|2} + {ln 2|4}',U(x**2/2-L(x)/4,1,2),['{3|2} − {ln 2|4}','{3|2}','{3|2} + ln 2','3 + {ln 2|4}','{3|4} + {ln 2|4}'],It(1,2)+' (x + {1|4x}) dx.')
uz('y = {x³|6} + {1|2x}','1','3','{14|3}',U(x**3/6+1/(2*x),1,3),['{13|3}','4','5','{16|3}','{7|3}'],It(1,3)+' ({x²|2} + {1|2x²}) dx = {13|3} + {1|3}.')
uz('y = {x³|3} + {1|4x}','1','2','{59|24}',U(x**3/3+1/(4*x),1,2),['{7|3}','{55|24}','{61|24}','{8|3}','{9|4}'],It(1,2)+' (x² + {1|4x²}) dx = {7|3} + {1|8}.')
uz(f'y = {{{e_("x")} + {e_("−x")}|2}}','0','ln 3','{4|3}',U((ex(x)+ex(-x))/2,0,L(3)),['1','{5|3}','2','{3|4}','{8|3}'],f'[{{{e_("x")} − {e_("−x")}|2}}]: {{3 − 1/3|2}}.')
uz('y = ln(cos x)','0','{π|4}','ln(1 + √2)',U(L(sp.cos(x)),0,pi/4),['ln 2','1','ln(2 + √2)','{ln 2|2}','ln 3'],'1 + tan² x = {1|cos² x}; {1|cos x} integre edilir.')
uz('y = √(4 − x²)','0','1','{π|3}',U(q(4-x**2),0,1),['{π|6}','{π|4}','{π|2}','{2π|3}','π'],'Yarıçapı 2 olan çemberde 30°’lik yay: 2 · {π|6}.')
t.qs('y = x³ eğrisinin 0 ≤ x ≤ 1 parçasının uzunluğunu veren integral hangisidir?',f'{It(0,1)} √(1 + 9x⁴) dx',[f'{It(0,1)} √(1 + x⁶) dx',f'{It(0,1)} √(1 + 3x²) dx',f'{It(0,1)} (1 + 3x²) dx',f'{It(0,1)} √(1 + 9x²) dx'],'f′ = 3x², karesi 9x⁴.')
yz_=lambda fn,a,b,eks,ans,v,pool,coz: k(f'{fn} eğrisinin {a} ≤ x ≤ {b} parçası {eks} ekseni etrafında döndürülüyor. Oluşan yüzeyin alanı kaç birimkaredir?',ans,v,pool,coz)
k('y = 2x doğrusunun 0 ≤ x ≤ 3 parçası x ekseni etrafında döndürülüyor. Oluşan yüzeyin alanı kaç birimkaredir?','18√5 · π',S(2*x,0,3),['9√5 · π','18π','36π','36√5 · π','6√5 · π'],'2π '+It(0,3)+' 2x · √5 dx.')
yz_('y = √x','0','6','x','{62π|3}',S(q(x),0,6),['{31π|3}','18π','{125π|6}','{64π|3}','{124π|3}'],'π '+It(0,6)+' √(4x + 1) dx = {π|6} · (125 − 1).')
yz_('y = {x³|3}','0','1','x','{(2√2 − 1) · π|9}',S(x**3/3,0,1),['{π|9}','{(2√2 − 1) · π|3}','{2√2 · π|9}','{(√2 − 1) · π|9}','{π|3}'],'u = 1 + x⁴: {π|6} '+It(1,2)+' √u du.')
k('Yarıçapı 5 cm olan bir küre, aralarında 3 cm olan iki paralel düzlemle kesiliyor. İki düzlem arasındaki küre yüzeyinin alanı kaç cm²’dir?','30π',30*pi,['15π','25π','45π','60π','20π'],'Kuşak: 2πr · h = 2π · 5 · 3.')
yz_('y = √(9 − x²)','0','2','x','12π',S(q(9-x**2),0,2),['6π','9π','18π','24π','36π'],'f · √(1 + f′²) = 3: 2π · 3 · 2.')
yz_('y = x²','0','√2','y','{13π|3}',SY(x**2,0,q(2)),['{26π|3}','4π','{9π|2}','{8π|3}','{13π|6}'],'2π '+It(0,'√2')+' x√(1 + 4x²) dx = {π|6} · (27 − 1).')
k('y = {3|4}x doğrusunun 0 ≤ x ≤ 4 parçası y ekseni etrafında döndürülüyor. Oluşan yüzeyin alanı kaç birimkaredir?','20π',SY(R(3,4)*x,0,4),['12π','15π','16π','24π','40π'],'Koni: r = 4, ana doğru 5, πra.')
c_10=10*(ex(x/20)+ex(-x/20)); assert esit(U(c_10,-20,20),20*(sp.E-1/sp.E))
p=Pl(210,95,(-23,23),(0,33)); g_=lambda v:20*m.cosh(v/20); p.b+=ln(p.X(-20),p.Y(0),p.X(-20),p.Y(g_(20)),'#8a7f83',3)+ln(p.X(20),p.Y(0),p.X(20),p.Y(g_(20)),'#8a7f83',3); p.f(g_,-20,20,K,3).i((-20,'−20'),(20,'20'))
k(f'İki direk arasındaki kablo y = 10({e_("x/20")} + {e_("−x/20")}) eğrisiyle modelleniyor (birim: metre).','20 · (e − {1|e})',U(c_10,-20,20),['10 · (e − {1|e})','40','20e','20 · (e + {1|e})','40e'],f'Uzunluk 2 · [10({e_("x/20")} − {e_("−x/20")})], 0’dan 20’ye. Yaklaşık 47 m.',p.yaz(0,215),'Kablonun uzunluğu kaç metredir?')
k('m &gt; 0 olmak üzere y = mx doğrusunun 0 ≤ x ≤ 3 parçasının uzunluğu 5 birim olduğuna göre m kaçtır?','{4|3}',R(4,3),['{3|4}','1','{5|3}','2','{3|5}'],'3√(1 + m²) = 5 → m² = {16|9}.')
k('y = {3|4}x doğrusunun 4 ≤ x ≤ 8 parçası x ekseni etrafında döndürülüyor. Oluşan kesik koninin yanal alanı kaç birimkaredir?','45π',S(R(3,4)*x,4,8),['27π','36π','40π','54π','60π'],'2π '+It(4,8)+' {3x|4} · {5|4} dx = π(3 + 6) · 5.')
cikti(O,t,'yay-uzunlugu',AD,G)
