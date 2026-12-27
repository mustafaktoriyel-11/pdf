from tlib import *
AD='Trigonometrik İntegraller ve Dönüşümler'; G='İntegral'; L,s,c,tn,aT,aS,q=sp.log,sp.sin,sp.cos,sp.tan,sp.atan,sp.asin,sp.sqrt; pi=sp.pi; R=sp.Rational; S_,C_=math.sin,math.cos; P=math.pi
def alt(p,g,a,b_,c_='#f7dfe5'): X,Y=p.X,p.Y; p.b=path(f'M{X(a):.1f} {Y(0):.1f} L'+' L'.join(f'{X(a+(b_-a)*i/80):.1f} {Y(g(a+(b_-a)*i/80)):.1f}' for i in range(81))+f' L{X(b_):.1f} {Y(0):.1f}Z',c_,'none',0)+p.b; return p
def ucgen(a,b,ka,kb,hip,x0=40,y0=136): return pg([(x0,y0),(x0+a,y0),(x0+a,y0-b)],'#fcf1f3',K,2.4)+ln(x0+a-10,y0-10,x0+a,y0-10,K,1.4)+ln(x0+a-10,y0-10,x0+a-10,y0,K,1.4)+yay(x0,y0,34,0,math.degrees(math.atan2(b,a)),TR,1.8)+tx(x0+50,y0-9,'θ',15,TR)+tx(x0+a/2,y0+19,ka,14,D)+tx(x0+a+12,y0-b/2+5,kb,14,D,'start')+tx(x0+a/2-12,y0-b/2-10,hip,14,D,'end')
O=Ozet(AD,'Çift ve tek kuvvetler • tan x içeren integraller<br>x = a sin θ ve x = a tan θ dönüşümleri • Elipsin alanı')
p=Pl(360,110,(0,2*P),(0,1.15)); g=lambda v:S_(v)**2; alt(p,g,0,P); p.f(g,0,2*P).ks(0,.5,2*P,.5,TR).l(0,.5,'1/2',-15,5,TR,12.5).i((P,'π'),(2*P,'2π')).l(2*P,.5,'ortalama 1/2',8,-8,TR,13,'start').l(P/2,.22,'π/2',0,0,K,14).l(1.5*P,1,'y = sin² x',0,-6,K,14)
O.sayfa('Çift Kuvvetler: Yarım Açı','Kareyi düşür, sonra integral al',p.yaz(110,480),['sin² x = {1 − cos 2x|2}','cos² x = {1 + cos 2x|2}'],2,
('Sinüs kare','∫ sin² x dx nedir?',[('∫ {1 − cos 2x|2} dx','yarım açı'),(chi('{x|2} − {sin 2x|4} + C',s(x)**2),'terim terim')]),
('Belirli',It(0,'π')+' cos² x dx kaçtır?',[('[{x|2} + {sin 2x|4}], 0’dan π’ye','integral'),(chk('{π|2}',bi(c(x)**2,0,pi)),'sin 2π = 0')]),
'sin² x, {1|2} çevresinde salınır. Bir periyot boyunca ortalaması {1|2} olduğundan [0, π]’deki alan {π|2}’dir.',
'∫ sin² x dx = {sin³ x|3} yazmak. İçerideki sin x’in türevi olan cos x çarpanı yoktur.',
ss(('∫ cos² x dx nedir?','{x|2} + {sin 2x|4} + C',c(x)**2),(It(0,'π/2')+' sin² x dx kaçtır?','{π|4}',bi(s(x)**2,0,pi/2)),('∫ sin² x · cos² x dx nedir?','{x|8} − {sin 4x|32} + C',s(x)**2*c(x)**2)))
b=''
for i,(h,a,u) in enumerate((('sin’in kuvveti tek','bir sin x ayır','u = cos x'),('cos’un kuvveti tek','bir cos x ayır','u = sin x'),('ikisi de çift','yarım açı kullan','2x’li yaz'))): b+=rc(10+i*184,8,172,92,'#fcf1f3',K,1.8,10)+tx(96+i*184,34,h,14,K)+tx(96+i*184,58,a,13.5,D)+tx(96+i*184,84,u,15,TR)
O.sayfa('Tek Kuvvetler','Bir çarpan ayır, kalanı sin² x + cos² x = 1 ile çevir',svg((4,0,560,108),b,510),[],1,
('Sinüs küp','∫ sin³ x dx nedir?',[('∫ (1 − cos² x) · sin x dx','bir sin x ayır'),('−∫ (1 − u²) du','u = cos x'),(chi('−cos x + {cos³ x|3} + C',s(x)**3),'geri yaz')]),
('Karışık','∫ sin² x · cos³ x dx nedir?',[('∫ sin² x (1 − sin² x) cos x dx','bir cos x ayır'),('∫ (u² − u⁴) du','u = sin x'),(chi('{sin³ x|3} − {sin⁵ x|5} + C',s(x)**2*c(x)**3),'geri yaz')]),
'Ayrılan çarpan du’yu oluşturur. Geriye çift kuvvet kaldığı için hepsi u cinsinden yazılabilir.',
'u = cos x iken du = −sin x dx’teki eksiyi unutmak.',
ss(('∫ cos³ x dx nedir?','sin x − {sin³ x|3} + C',c(x)**3),('∫ sin x · cos⁴ x dx nedir?','−{cos⁵ x|5} + C',s(x)*c(x)**4),(It(0,'π/2')+' sin³ x dx kaçtır?','{2|3}',bi(s(x)**3,0,pi/2))))
p=Pl(300,140,(0,1.6),(0,3.4)); alt(p,math.tan,0,P/3); p.f(math.tan,0,1.285).ks(P/2,0,P/2,3.4,'#999').ks(P/3,0,P/3,math.tan(P/3)).i((P/3,'π/3'),(P/2,'π/2')).l(.76,.32,'ln 2',0,0,K,14).l(.95,2.2,'y = tan x',-6,0,K,14,'end')
O.sayfa('tan x İçeren İntegraller','(tan x)′ = 1 + tan² x eşitliğini ara',p.yaz(20,370),['∫ tan x dx = −ln|cos x| + C','∫ {1|cos² x} dx = tan x + C'],2,
('tan kare','∫ tan² x dx nedir?',[('∫ (1 + tan² x − 1) dx','1 ekle, 1 çıkar'),(chi('tan x − x + C',tn(x)**2),'integral')]),
('Alan',It(0,'π/3')+' tan x dx kaçtır?',[('[−ln(cos x)], 0’dan {π|3}’e','integral'),('−ln {1|2} + ln 1','sınırlar'),(chk('ln 2',bi(tn(x),0,pi/3)),'sonuç')]),
'tan x = {sin x|cos x}. Pay, paydanın türevinin eksi işaretlisidir; bu yüzden −ln|cos x| çıkar.',
'∫ tan x dx = {1|cos² x} yazmak. Bu, tan x’in integrali değil türevidir.',
ss(('∫ cot x dx nedir?','ln|sin x| + C',sp.cot(x)),(It(0,'π/4')+' tan² x dx kaçtır?','1 − {π|4}',bi(tn(x)**2,0,pi/4)),('∫ {tan x|cos² x} dx nedir?','{tan² x|2} + C',tn(x)/c(x)**2)))
O.sayfa('x = a sin θ Dönüşümü','√(a² − x²) görünce dik üçgen çiz',svg((10,10,500,154),ucgen(180,100,'√(a² − x²)','x','a')+yz(300,46,'x = a · sin θ',K,16)+yz(300,74,'dx = a · cos θ dθ',K,16)+yz(300,104,'√(a² − x²) = a · cos θ',TR,16),440),['∫ {1|√(a² − x²)} dx = arcsin {x|a} + C'],1,
('Kök paydada','∫ {1|√(4 − x²)} dx nedir?',[('x = 2 · sin θ','a = 2'),('∫ {2 · cos θ|2 · cos θ} dθ = θ + C','sadeleşir'),(chi('arcsin {x|2} + C',1/q(4-x**2)),'geri yaz')]),
('Çeyrek daire',It(0,2)+' √(4 − x²) dx kaçtır?',[(It(0,'π/2')+' 4 · cos² θ dθ','x = 2 · sin θ'),('4 · {π|4}','1. bölümden'),(chk('π',bi(q(4-x**2),0,2)),'yarıçap 2, çeyrek daire')]),
'1 − sin² θ = cos² θ olduğundan kök tam kare olur ve kaybolur.',
'Sınırları değiştirmemek. x = 0 → θ = 0, x = 2 → θ = {π|2} olur.',
ss(('∫ {1|√(9 − x²)} dx nedir?','arcsin {x|3} + C',1/q(9-x**2)),(It(0,3)+' √(9 − x²) dx kaçtır?','{9π|4}',bi(q(9-x**2),0,3)),(It(0,1)+' {1|√(4 − x²)} dx kaçtır?','{π|6}',bi(1/q(4-x**2),0,1))))
E1=pg([(0,0)],'none','none',0)
b=ucgen(130,92,'a','x','√(a² + x²)',46,136)+path('M300 82A90 54 0 1 1 480 82A90 54 0 1 1 300 82Z','#fcf1f3',K,2.4)+ln(286,82,500,82,'#444',1.2)+ln(390,146,390,18,'#444',1.2)+ln(390,82,480,82,TR,3)+ln(390,82,390,28,TR,3)+tx(436,100,'a',15,TR)+tx(378,58,'b',15,TR)+tx(390,168,'elipsin alanı: π · a · b',14.5,K)
assert esit(bi(1/(1+x**2)**2,0,1),pi/8+R(1,4))
O.sayfa('x = a tan θ Dönüşümü ve Elipsin Alanı','√(a² + x²) ya da a² + x² için x = a · tan θ',svg((-40,8,570,170),b,480),[],1,
('Kare paydada',It(0,1)+' {1|(1 + x²)²} dx kaçtır?',[('x = tan θ, dx = {1|cos² θ} dθ','dönüştür'),(It(0,'π/4')+' cos² θ dθ','1 + tan² θ = {1|cos² θ}'),('{π|8} + {1|4}','yarım açı')]),
('Elips','{x²|a²} + {y²|b²} = 1 elipsinin alanı nedir?',[('4 · {b|a} · '+It(0,'a')+' √(a² − x²) dx','dört eş parça'),('4 · {b|a} · {πa²|4}','çeyrek daire'),('π · a · b','sonuç')]),
'Elips, dairenin bir yönde {b|a} oranında bastırılmış hâlidir. Alan da aynı oranda küçülür.',
'x = a · tan θ yazıp dx’i değiştirmeyi unutmak: dx = {a|cos² θ} dθ’dır.',
ss(('Yarı eksenleri 5 ve 3 olan elipsin alanı kaçtır?','15π',15*pi),('{x²|16} + {y²|4} = 1 elipsinin alanı kaçtır?','8π',8*pi),(It(0,'√3')+' {1|(1 + x²)√(1 + x²)} dx kaçtır?','{√3|2}',bi(1/(1+x**2)**R(3,2),0,q(3)))))
# ---- test
t=Test2(AD,'<span>Kuvvetler • tan x •</span><span>x = a sin θ ve x = a tan θ • Alan ve ortalama</span>',83)
bz=lambda m,f,ans,pool,coz: t.q(f'∫ {m} dx aşağıdakilerden hangisine eşittir?',ans+' + C',f,[z+' + C' for z in pool],coz)
bl=lambda a,b,m,f,ans,pool,coz: t.q(f'{It(a,b)} {m} dx integralinin değeri kaçtır?',ans,bi(f,oku(str(a)),oku(str(b))),pool,coz)
bz('cos² 3x',c(3*x)**2,'{x|2} + {sin 6x|12}',['{x|2} − {sin 6x|12}','{x|2} + {sin 6x|6}','{x|2} + {sin 3x|6}','{cos³ 3x|9}'],'{1 + cos 6x|2}’nin integrali {x|2} + {sin 6x|12}.')
bl(0,'π','sin² x',s(x)**2,'{π|2}',['0','{1|2}','{π|4}','π','2'],'[{x|2} − {sin 2x|4}], 0’dan π’ye: {π|2}.')
bl(0,'π/4','sin² x',s(x)**2,'{π|8} − {1|4}',['{π|8}','{π|8} + {1|4}','{π|4} − {1|2}','{1|4}','{π|16}'],'[{x|2} − {sin 2x|4}], 0’dan {π|4}’e: {π|8} − {1|4}.')
bz('cos³ x',c(x)**3,'sin x − {sin³ x|3}',['sin x + {sin³ x|3}','{cos⁴ x|4}','−sin x + {sin³ x|3}','{sin³ x|3}'],'cos² x = 1 − sin² x, u = sin x: ∫ (1 − u²) du.')
bl(0,'π/2','sin x · cos² x',s(x)*c(x)**2,'{1|3}',['0','{1|6}','{1|2}','{2|3}','1'],'u = cos x: [−{cos³ x|3}], 0’dan {π|2}’ye: {1|3}.')
bl(0,'π/2','cos³ x',c(x)**3,'{2|3}',['{1|3}','{1|2}','{3|4}','1','{4|3}'],'[sin x − {sin³ x|3}], 0’dan {π|2}’ye: 1 − {1|3}.')
bl(0,'π/2','sin² x · cos³ x',s(x)**2*c(x)**3,'{2|15}',['{1|15}','{1|5}','{1|3}','{8|15}','{4|15}'],'[{sin³ x|3} − {sin⁵ x|5}]: {1|3} − {1|5} = {2|15}.')
bl(0,'π/4','tan x',tn(x),'{ln 2|2}',['{1|2}','ln 2','2 ln 2','1','{ln 2|4}'],'−ln {√2|2} = {ln 2|2}.')
bz('tan² 2x',tn(2*x)**2,'{tan 2x|2} − x',['tan 2x − x','{tan 2x|2} + x','{tan³ 2x|6}','2 · tan 2x − x'],'tan² 2x = (1 + tan² 2x) − 1.')
bl(0,'π/4','{tan² x|cos² x}',tn(x)**2/c(x)**2,'{1|3}',['{1|4}','{1|2}','1','{2|3}','{π|12}'],'u = tan x, du = {1|cos² x} dx: {u³|3}, 0’dan 1’e.')
bz('{1|√(25 − x²)}',1/q(25-x**2),'arcsin {x|5}',['{1|5} · arcsin {x|5}','{1|5} · arctan {x|5}','arcsin 5x','√(25 − x²)'],'x = 5 · sin θ dönüşümü: θ + C.')
bl(0,'1/2','{1|√(1 − x²)}',1/q(1-x**2),'{π|6}',['{π|12}','{π|4}','{π|3}','{1|2}','{√3|2}'],'[arcsin x], 0’dan {1|2}’ye.')
bl(0,1,'√(1 − x²)',q(1-x**2),'{π|4}',['{1|2}','{2|3}','{π|8}','1','{π|2}'],'Yarıçapı 1 olan çeyrek dairenin alanı.')
bl(0,2,'x² · √(4 − x²)',x**2*q(4-x**2),'π',['{π|2}','{π|4}','2π','{8|3}','4'],f'x = 2 · sin θ: 16 · {It(0,"π/2")} sin² θ · cos² θ dθ = 16 · {{π|16}} = π.')
bl(0,1,'{1|(1 + x²)²}',1/(1+x**2)**2,'{π|8} + {1|4}',['{π|4}','{π|8}','{π|8} − {1|4}','{π|4} + {1|2}','{1|2}'],f'x = tan θ: {It(0,"π/4")} cos² θ dθ = {{π|8}} + {{1|4}}.')
bl(0,1,'{1|(1 + x²)√(1 + x²)}',1/(1+x**2)**R(3,2),'{√2|2}',['{1|2}','√2','{√2|4}','1','{π|4}'],f'x = tan θ: {It(0,"π/4")} cos θ dθ = {{√2|2}}.')
b=path('M40 80A100 60 0 1 1 240 80A100 60 0 1 1 40 80Z','#fcf1f3',K,2.4)+ln(24,80,258,80,'#444',1.2)+ln(140,150,140,8,'#444',1.2)+tx(266,85,'x',13,'#444')+tx(128,14,'y',13,'#444')+tx(249,97,'5',13.5,TR)+tx(152,15,'3',13.5,TR)+ci(240,80,3.6,TR,TR)+ci(140,20,3.6,TR,TR)
t.q('Şekildeki elipsin denklemi {x²|25} + {y²|9} = 1’dir.','{15π|2}',15*pi/2,['{15π|4}','15π','8π','30π','{25π|2}'],'Elipsin alanı π · 5 · 3 = 15π. Üst yarısı {15π|2}.',svg((14,0,264,156),b,220),'Elipsin x ekseninin üstünde kalan parçasının alanı kaç birimkaredir?')
p=Pl(210,110,(0,P),(0,1.15)); alt(p,lambda v:S_(v)**3,0,P); p.f(lambda v:S_(v)**3,0,P).i((P,'π')).l(0,0,'O',-11,16,'#444').l(2.05,.9,'y = sin³ x',14,-6,K,13.5,'start')
t.q('Şekilde y = sin³ x eğrisinin [0, π] aralığındaki parçası verilmiştir.','{4|3}',bi(s(x)**3,0,pi),['{2|3}','1','{3|2}','{π|2}','2'],'[−cos x + {cos³ x|3}], 0’dan π’ye: (1 − {1|3}) − (−1 + {1|3}) = {4|3}.',p.yaz(20,235),'Boyalı bölgenin alanı kaç birimkaredir?')
t.q('Prizdeki gerilim U(t) = 325 · sin(100πt) volttur. U²’nin bir periyottaki ortalaması 325² sayısının kaç katıdır?','{1|2}',R(1,2),['{1|4}','{1|π}','{2|π}','{√2|2}','1'],'sin²’nin bir periyottaki ortalaması {1|2}’dir. Bu yüzden etkin gerilim {325|√2} ≈ 230 volttur.')
t.q('y = sin x eğrisinin [0, π] aralığındaki parçası x ekseni etrafında döndürülüyor. Oluşan cismin hacmi kaç birimküptür?','{π²|2}',pi**2/2,['{π|2}','π','2π','π²','{π²|4}'],f'V = π · {It(0,"π")} sin² x dx = π · {{π|2}}.')
cikti(O,t,'trigonometrik-integraller',AD,G)
