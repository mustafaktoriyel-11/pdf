from mlib import *
AD='İntegralle Hacim Hesabı'; G='İntegral'; pi=sp.pi; q=sp.sqrt; V=lambda f,a,b:sp.simplify(pi*sp.integrate(f**2,(x,a,b))); H2=lambda f,g,a,b:sp.simplify(pi*sp.integrate(f**2-g**2,(x,a,b))); KB=lambda f,a,b:sp.simplify(2*pi*sp.integrate(x*f,(x,a,b)))
O=Ozet(AD,'Disk yöntemi • Halka yöntemi • Y ekseni etrafında<br>Kabuk yöntemi • Kesit alanından hacim')
def cis(p,g,a,b,adim=5,renk='#fcf1f3'):      # x ekseni etrafında dönen cisim
    X,Y=p.X,p.Y; ku=lambda z,i:' L'.join(f'{X(a+(b-a)*(j if i else 40-j)/40):.1f} {Y(z*g(a+(b-a)*(j if i else 40-j)/40)):.1f}' for j in range(41))
    s=path('M'+ku(1,True)+' L'+ku(-1,False)+'Z',renk,K,2.4); el=lambda v,c,k_,ds='',f='none':f'<ellipse cx="{X(v):.1f}" cy="{Y(0):.1f}" rx="{max(abs(Y(0)-Y(g(v)))*.24,.5):.1f}" ry="{abs(Y(0)-Y(g(v))):.1f}" fill="{f}" stroke="{c}" stroke-width="{k_}"{ds}/>'
    return s,el
p=Pl(230,150,(0,4.9),(-2.3,2.3)); s0,el=cis(p,lambda v:math.sqrt(v),0,4); p.b=s0+el(4,K,2,f='#f7dfe5')+el(2.2,TR,2.4,f='rgba(242,184,75,.45)')+p.b; p.l(4,2,'y = √x',-26,-8,K,14).ks(2.2,0,2.2,math.sqrt(2.2),TR).l(2.2,1.48,'r = √x',-4,-9,TR,13)
O.sayfa('Disk Yöntemi','Cismi ince disklere böl, hacimlerini topla',ekle(p.yaz(250,460),(306,68,'diskin alanı: π · y²',D,14.5),(306,92,'kalınlığı: dx',D,14.5),(306,120,'π · 4² ÷ 2 = 8π',TR,15.5)),['V = π '+It('a','b')+' (f(x))² dx'],1,
('Şekildeki cisim','y = √x, 0 ≤ x ≤ 4 bölgesi x ekseni etrafında döndürülürse hacim kaçtır?',[('π '+It(0,4)+' x dx','(√x)² = x'),('π · {16|2} = '+chk('8π',V(q(x),0,4)),'sonuç')]),
('Koni','y = 2x, 0 ≤ x ≤ 3 bölgesi x ekseni etrafında döndürülürse hacim kaçtır?',[('π '+It(0,3)+' 4x² dx','(2x)² = 4x²'),('π · 36 = '+chk('36π',V(2*x,0,3)),'yarıçapı 6, boyu 3 olan koni')]),
'Koninin hacmindeki {1|3} buradan gelir: ∫ x² dx = {x³|3}.',
'Kareyi unutup π ∫ f(x) dx yazmak ya da π’yi dışarıda bırakmak.',
ss(('y = x², 0 ≤ x ≤ 1 için x ekseni etrafında hacim kaçtır?','{π|5}',V(x**2,0,1)),('y = 3, 0 ≤ x ≤ 5 için x ekseni etrafında hacim kaçtır?','45π',45*pi),('y = √(9 − x²), −3 ≤ x ≤ 3 için hacim (küre) kaçtır?','36π',V(q(9-x**2),-3,3))))
p=Pl(200,150,(0,1.35),(0,1.25)); f1=lambda v:math.sqrt(v); XX,YY=p.X,p.Y
p.b=path('M'+' L'.join(f'{XX(i/60):.1f} {YY(math.sqrt(i/60)):.1f}' for i in range(61))+' L'+' L'.join(f'{XX(1-i/60):.1f} {YY((1-i/60)):.1f}' for i in range(61))+'Z','#f7dfe5','none',0)+p.b; p.f(f1,0,1.25).f(lambda v:v,0,1.15,A).n(1,1); p.l(.62,.86,'y = √x',-20,-10,K,13.5).l(.8,.62,'y = x',14,10,A,13.5)
b_=''.join(ci(330,90,r,f,c,2.4) for r,f,c in((50,'#f7dfe5',K),(28,'#fff',A)))+ln(330,90,330+50*c_(35),90-50*s_(35),K,2)+ln(330,90,330-28*c_(20),90-28*s_(20),A,2)+tx(386,58,'R',14,K)+tx(312,104,'r',14,A)
O.sayfa('Halka Yöntemi','Dıştaki karenin içinden içteki kareyi çıkar',ekle(p.yaz(350,490),(412,72,'kesit bir halka',D,14.5),(412,98,'alanı π(R² − r²)',TR,14.5)).replace('</svg>',b_+'</svg>'),['V = π '+It('a','b')+' (R² − r²) dx'],1,
('Şekildeki bölge','y = √x ile y = x arasındaki bölge x ekseni etrafında döndürülürse hacim kaçtır?',[('√x = x → x = 0, 1','sınırlar'),('π '+It(0,1)+' (x − x²) dx','R = √x, r = x'),(chk('{π|6}',H2(q(x),x,0,1)),'sonuç')]),
('Başka eksen','y = x², 0 ≤ x ≤ 1 ile y = 0 arası y = −1 etrafında döndürülürse?',[('R = x² + 1, r = 1','eksene uzaklık'),('π '+It(0,1)+' (x⁴ + 2x²) dx','(x² + 1)² − 1'),(chk('{13π|15}',H2(x**2+1,sp.Integer(1),0,1)),'sonuç')]),
'Büyük cisimden ortasındaki boşluk çıkarılır. İki disk hacminin farkı tek integralde yazılır.',
'(R − r)² yazmak. Alanların farkı R² − r²’dir; bu, farkın karesi değildir.',
ss(('y = x ile y = x² arası, x ekseni etrafında hacim kaçtır?','{2π|15}',H2(x,x**2,0,1)),('R = 5, r = 3 ve boyu 10 olan borunun hacmi kaçtır?','160π',160*pi),('y = 2 ile y = 1 arası, 0 ≤ x ≤ 4, x ekseni etrafında hacim kaçtır?','12π',12*pi)))
p=Pl(190,150,(-2.4,2.4),(0,4.6)); XX,YY=p.X,p.Y; p.b=path('M'+' L'.join(f'{XX(-2+i/15):.1f} {YY((-2+i/15)**2):.1f}' for i in range(61))+'Z','#fcf1f3',K,2.4)+f'<ellipse cx="{XX(0)}" cy="{YY(4)}" rx="{XX(2)-XX(0):.1f}" ry="12" fill="#f7dfe5" stroke="{K}" stroke-width="2.2"/><ellipse cx="{XX(0)}" cy="{YY(2)}" rx="{(XX(2)-XX(0))/2**.5:.1f}" ry="8" fill="rgba(242,184,75,.45)" stroke="{TR}" stroke-width="2.2"/>'+p.b; p.l(2,4,'y = x²',38,14,K,14).l(1.45,2,'r = √y',30,4,TR,13)
O.sayfa('Y Ekseni Etrafında','x’i y cinsinden yaz, y’ye göre integral al',ekle(p.yaz(320,490),(300,66,'yatay kesit: yarıçapı x olan disk',D,14),(300,92,'y = x² → x² = y',D,14.5),(300,120,'π · 4² ÷ 2 = 8π',TR,15.5)),['V = π '+It('c','d')+' x² dy'],1,
('Kâse','y = x² ile y = 4 arasındaki bölge y ekseni etrafında döndürülürse hacim kaçtır?',[('π '+It(0,4)+' y dy','x² = y'),(chk('8π',8*pi),'sonuç')]),
('Üstel','x = e'+us('y')+', 0 ≤ y ≤ 1 bölgesi y ekseni etrafında döndürülürse hacim kaçtır?',[('π '+It(0,1)+' e'+us('2y')+' dy','x² = e'+us('2y')),(chk('{π(e² − 1)|2}'.replace('π(e² − 1)','π · (e² − 1)'),V(sp.exp(x),0,1)),'sonuç')]),
'Dönme ekseni y ise diskler yatay durur ve kalınlıkları dy olur. Sınırlar da y değerleridir.',
'Sınırları x’ten almak. y = x² ve 0 ≤ x ≤ 3 ise y’nin sınırları 0 ile 9’dur.',
ss(('x = y, 0 ≤ y ≤ 3 için y ekseni etrafında hacim (koni) kaçtır?','9π',V(x,0,3)),('x = √(4 − y), 0 ≤ y ≤ 4 için hacim kaçtır?','8π',V(q(4-x),0,4)),('x = y², 0 ≤ y ≤ 1 için hacim kaçtır?','{π|5}',V(x**2,0,1))))
b=f'<ellipse cx="100" cy="36" rx="60" ry="14" fill="#fff3dc" stroke="{TR}" stroke-width="2.4"/>'+ln(40,36,40,130,TR,2.4)+ln(160,36,160,130,TR,2.4)+f'<path d="M40 130A60 14 0 0 0 160 130" fill="none" stroke="{TR}" stroke-width="2.4"/>'+ln(100,10,100,152,'#999',1.4,'5 4')+ln(100,36,160,36,K,2)+tx(130,18,'x',14,K)+tx(176,90,'f(x)',14,K,'start')+ok(212,84,252,84,TR)+rc(264,48,160,72,'#fff3dc',TR,2.4)+tx(344,140,'2π · x',14,K)+tx(434,90,'f(x)',14,K,'start')
O.sayfa('Kabuk Yöntemi','İnce silindiri kesip aç: dikdörtgen olur',svg((20,2,470,154),b,440),['V = 2π '+It('a','b')+' x · f(x) dx'],1,
('Tersini bulmadan','y = x³, 0 ≤ x ≤ 1 ile x ekseni arası y ekseni etrafında döndürülürse hacim kaçtır?',[('2π '+It(0,1)+' x · x³ dx','kabuk'),(chk('{2π|5}',KB(x**3,0,1)),'sonuç')]),
('x’i çekmek zorsa','y = x − x², 0 ≤ x ≤ 1 bölgesi y ekseni etrafında döndürülürse hacim kaçtır?',[('2π '+It(0,1)+' (x² − x³) dx','x ile çarp'),(chk('{π|6}',KB(x-x**2,0,1)),'sonuç')]),
'Kabuğun yarıçapı x, yüksekliği f(x), kalınlığı dx’tir. Çevre · yükseklik · kalınlık hacmi verir.',
'2πx çarpanındaki x’i unutmak. Merkezden uzak kabuk daha çok yer kaplar.',
ss(('y = x², 0 ≤ x ≤ 1 ile x ekseni arası, y ekseni etrafında hacim kaçtır?','{π|2}',KB(x**2,0,1)),('y = {1|x}, 1 ≤ x ≤ 4 ile x ekseni arası, y ekseni etrafında hacim kaçtır?','6π',KB(1/x,1,4)),('y = 4 − x², 0 ≤ x ≤ 2 bölgesi, y ekseni etrafında hacim kaçtır?','8π',KB(4-x**2,0,2))))
T_=(150,16); Bz=[(60,150),(190,166),(256,128),(126,112)]; m_=lambda z,k_:(T_[0]+(z[0]-T_[0])*k_,T_[1]+(z[1]-T_[1])*k_)
b=ln(*Bz[3],*Bz[0],'#c9a5af',1.6,'5 4')+ln(*Bz[3],*Bz[2],'#c9a5af',1.6,'5 4')+ln(*T_,*Bz[3],'#c9a5af',1.6,'5 4')+pg([m_(z,.55) for z in Bz],'rgba(242,184,75,.5)',TR,2.2)+ln(*Bz[0],*Bz[1],K,2.4)+ln(*Bz[1],*Bz[2],K,2.4)+''.join(ln(*T_,*z,K,2.4) for z in Bz[:3])+yz(290,66,'tepeden x uzaklıktaki kesit:',D,14)+yz(290,92,'kenarı (a ÷ h) · x olan kare',D,14)+yz(290,120,'V = a² · h ÷ 3',TR,16)
O.sayfa('Kesit Alanından Hacim','Cisim dönel olmasa da kesit alanını topla',svg((46,6,480,170),b,430),['V = '+It('a','b')+' A(x) dx'],1,
('Piramit','Tabanı 6 × 6, yüksekliği 6 olan kare piramidin hacmi kaçtır?',[('A(x) = x²','tepeden x uzaklıkta'),(It(0,6)+' x² dx = '+chk('72',72),'sonuç')]),
('Küre kapağı','Yarıçapı 5 olan küre biçimli kasede 2 cm derinlikte su var. Suyun hacmi kaçtır?',[('A(x) = π(25 − x²)','merkezden x uzaklıkta'),('π '+It(3,5)+' (25 − x²) dx','merkezden 3 ile 5 arası'),(chk('{52π|3}',V(q(25-x**2),3,5)),'cm³')]),
'Dilim ne kadar inceyse hacmi alan · kalınlık çarpımına o kadar yakındır. Buna Cavalieri ilkesi de dayanır.',
'Kesit alanı yerine kenarı integrallemek. İntegralin içine alan yazılır.',
ss(('A(x) = 3x², 0 ≤ x ≤ 2 ise hacim kaçtır?','8',8),('Tabanı yarıçapı 1 olan daire, çapa dik kesitleri kare olan cismin hacmi kaçtır?','{16|3}',sp.integrate(4*(1-x**2),(x,-1,1))),('A(x) = {1|4} x², 0 ≤ x ≤ 6 ise hacim kaçtır?','18',18)))
t=TestM(AD,'<span>Disk • Halka • Y ekseni •</span><span>Kabuk • Kesit alanı</span>',193); k=t.q; X1=' bölge x ekseni etrafında 360° döndürülüyor. Oluşan cismin hacmi kaçtır?'; Y1=X1.replace('x ekseni','y ekseni')
k('y = √x, x = 6 ve x ekseni ile sınırlı'+X1,'18π',V(q(x),0,6),['6π','12π','24π','36π','72π'],'π · {36|2} = 18π.')
k('y = x², x = 2 ve x ekseni ile sınırlı'+X1,'{32π|5}',V(x**2,0,2),['{8π|3}','4π','{16π|5}','8π','{64π|5}'],'π '+It(0,2)+' x⁴ dx = {32π|5}.')
k('y = {1|x}, x = 1, x = 3 ve x ekseni ile sınırlı'+X1,'{2π|3}',V(1/x,1,3),['{π|3}','{π|2}','π','{4π|3}','2π'],'π · (1 − {1|3}).')
k('y = sin x eğrisinin 0 ≤ x ≤ π parçası ile x ekseni arasındaki'+X1,'{π²|2}',V(sp.sin(x),0,pi),['{π|2}','π','2π','π²','2π²'],'sin² x = {1 − cos 2x|2}.')
k('y = e'+us('x')+', x = 0, x = 1 ve x ekseni ile sınırlı'+X1,'{π · (e² − 1)|2}',V(sp.exp(x),0,1),['{π · e²|2}','π · (e² − 1)','{π · (e − 1)|2}','π · (e − 1)','2π · (e² − 1)'],'π '+It(0,1)+' e'+us('2x')+' dx.')
k('y = 4 − x² eğrisi ile x ekseni arasındaki'+X1,'{512π|15}',V(4-x**2,-2,2),['{32π|3}','{256π|15}','32π','{448π|15}','{1024π|15}'],'2π '+It(0,2)+' (16 − 8x² + x⁴) dx.')
k('y = x ile y = x² eğrileri arasındaki'+X1,'{2π|15}',H2(x,x**2,0,1),['{π|30}','{π|6}','{π|15}','{π|5}','{π|3}'],'π · ({1|3} − {1|5}).')
k('y = 2x ile y = x² eğrileri arasındaki'+X1,'{64π|15}',H2(2*x,x**2,0,2),['{16π|15}','{32π|15}','{4π|3}','{32π|5}','{32π|3}'],'π '+It(0,2)+' (4x² − x⁴) dx = π({32|3} − {32|5}).')
k('y = √x, x = 1 ve x ekseni ile sınırlı bölge y = −1 doğrusu etrafında döndürülüyor. Hacim kaçtır?','{11π|6}',H2(q(x)+1,sp.Integer(1),0,1),['{π|2}','{4π|3}','{7π|6}','{17π|6}','2π'],'(√x + 1)² − 1 = x + 2√x: π({1|2} + {4|3}).')
k('y = x² ile y = 9 arasındaki'+Y1,'{81π|2}',81*pi/2,['9π','18π','27π','{27π|2}','81π'],'π '+It(0,9)+' y dy.')
k('y = ln x, y = 0, y = 1 ve y ekseni ile sınırlı'+Y1,'{π · (e² − 1)|2}',V(sp.exp(x),0,1),['{π · (e − 1)|2}','π · (e − 1)','{π · e²|2}','π · (e² − 1)','π · e²'],'x = e'+us('y')+': π '+It(0,1)+' e'+us('2y')+' dy.')
k('y = x³, x = 2 ve x ekseni ile sınırlı'+Y1,'{64π|5}',KB(x**3,0,2),['{32π|5}','8π','{128π|7}','{16π|5}','16π'],'Kabuk: 2π '+It(0,2)+' x⁴ dx.')
k('y = 3x − x² eğrisi ile x ekseni arasındaki'+Y1,'{27π|2}',KB(3*x-x**2,0,3),['{9π|2}','{27π|4}','{81π|10}','9π','27π'],'2π '+It(0,3)+' (3x² − x³) dx = 2π · {27|4}.')
k('Tepesinden x uzaklıktaki kesiti, kenarı {x|2} olan kare olan cismin yüksekliği 12’dir. Hacmi kaçtır?','144',sp.integrate(x**2/4,(x,0,12)),['36','72','96','192','288'],It(0,12)+' {x²|4} dx = 144.')
k('Tabanı yarıçapı 3 olan bir dairedir ve bir çapa dik bütün kesitleri karedir. Cismin hacmi kaçtır?','144',sp.integrate(4*(9-x**2),(x,-3,3)),['36','72','108','36π','216'],'Kenar 2√(9 − x²): '+It('−3',3)+' 4(9 − x²) dx.')
b=path('M34 40A84 84 0 0 0 202 40','none',K,2.8)+ln(34,40,202,40,'#c9a5af',1.6,'5 4'); hw=math.sqrt(84**2-50.4**2); b+=path(f'M{118-hw:.1f} 90.4A84 84 0 0 0 {118+hw:.1f} 90.4Z','#cfe3f7','#3f7fb8',2)+ln(118,40,202,40,TR,2)+tx(160,33,'5 cm',13.5,TR)+ln(118,90.4,118,124,D,1.8)+tx(124,112,'2 cm',13,D,'start')
k('Yarım küre biçimli kasede şekildeki kadar su vardır.','{52π|3}',V(q(25-x**2),3,5),['8π','{32π|3}','16π','20π','{250π|3}'],'π '+It(3,5)+' (25 − x²) dx = {52π|3}.',svg((24,16,190,116),b,175),'Suyun hacmi kaç cm³’tür?')
k('Yarıçapı 5 cm olan ahşap kürenin tam ortasından 3 cm yarıçaplı bir matkapla boydan boya delik açılıyor. Kalan parçanın hacmi kaç cm³’tür?','{256π|3}',H2(q(25-x**2),sp.Integer(3),-4,4),['{128π|3}','{284π|3}','{212π|3}','{392π|3}','72π'],'2π '+It(0,4)+' (16 − x²) dx = 2π · {128|3}.')
k('y = √x, x = a ve x ekseni ile sınırlı bölgenin x ekseni etrafında döndürülmesiyle oluşan hacim 32π olduğuna göre a kaçtır?','8',8,['4','6','16','32','64'],'{a²|2} = 32.')
p=Pl(190,120,(0,9.6),(-4.4,4.4),ad=('','')); s0,el=cis(p,lambda v:math.sqrt(2*v),0,8); p.b=s0+el(8,K,2,f='#f7dfe5')+p.b; p.l(4,3,'y = √(2x)',-20,-14,K,13).ks(8,-4,8,4)
k('y = √(2x), 0 ≤ x ≤ 8 eğrisi x ekseni etrafında döndürülerek bir çan modeli yapılıyor (birim: cm).','64π',V(q(2*x),0,8),['16π','32π','48π','96π','128π'],'π '+It(0,8)+' 2x dx = 64π.',p.yaz(0,195),'Modelin iç hacmi kaç cm³’tür?')
k('y = {1|x} eğrisinin x ≥ 1 parçası x ekseni etrafında döndürülüyor. Sonsuza uzanan bu borunun hacmi kaçtır?','π',V(1/x,1,sp.oo),['{π|2}','{3π|2}','2π','4π','{π|4}'],'1’den b’ye hacim π(1 − {1|b}); b sonsuza giderken π. Uzunluğu sonsuz, hacmi sonlu!')
cikti(O,t,'integralle-hacim-hesabi',AD,G)
