from tlib import *
AD='Üstel ve Logaritmik Fonksiyonların Türevi'; ex,L=sp.exp,sp.log; e_=math.exp; ln_=math.log; E_=math.e
O=Ozet(AD,'e üzeri x ve a üzeri x • Zincir kuralı • ln x ve log x<br>Logaritmik türev • Soğuma ve en büyük değer')
p=Pl(330,150,(-2,1.6),(0,4.4)).f(e_,-2,1.46).tg(0,1,1,.75).tg(1,e_(1),e_(1),.5).n(0,1).n(1,e_(1)).ks(1,0,1,e_(1)).i((1,'1'))
p.l(0,1,'1',-12,-6).l(1,e_(1),'e',-14,-4).l(1.46,4.3,ts('y = e','x'),12,8,K,14,'start')
O.sayfa(f'e{us("x")} ve a{us("x")} Fonksiyonlarının Türevi','Her noktada eğim, o noktanın yüksekliğine eşittir',p.yaz(250,520).replace('</svg>',yz(410,90,'x = 0: yükseklik 1, eğim 1',TR,13)+yz(410,112,'x = 1: yükseklik e, eğim e',TR,13)+'</svg>'),[f'(e{us("x")})′ = e{us("x")}',f'(a{us("x")})′ = a{us("x")} · ln a'],2,
('Çarpım',f'f(x) = x · e{us("x")} ise f′(1) kaçtır?',[(f'f′(x) = e{us("x")} + x · e{us("x")}','çarpım kuralı'),(chk('e + e',d(x*ex(x),1))+' = 2e','x = 1 yaz')]),
('Taban 2',f'f(x) = 2{us("x")} ise f′(3) kaçtır?',[(f'f′(x) = 2{us("x")} · ln 2','a = 2'),(chk('8 · ln 2',d(2**x,3)),'2³ = 8')]),
f'a{us("x")} = e{us("x · ln a")} yazılır; türev alınca ln a çarpan olarak öne gelir. Taban e iken ln e = 1’dir.',
f'e{us("x")}’in türevine x · e{us("x − 1")} demek. Kuvvet kuralı, taban değişken ve üs sabitken geçerlidir.',
ss((f'f(x) = 3e{us("x")} − x ise f′(0) kaçtır?','2',d(3*ex(x)-x,0)),(f'f(x) = {{e{us("x")}|x}} ise f′(1) kaçtır?','0',d(ex(x)/x,1)),(f'f(x) = x² · e{us("x")} ise f′(1) kaçtır?','3e',d(x**2*ex(x),1))))
p=Pl(330,160,(-1.6,1.6),(0,3.6)).f(lambda v:e_(v),-1.6,1.25,A).f(lambda v:e_(2*v),-1.6,.62,K).f(lambda v:e_(-v),-1.25,1.6,GR).n(0,1,D)
p.l(.62,3.5,ts('e','2x',': eğim 2'),0,-6,K,13.5).l(1.2,3.3,ts('e','x',': eğim 1'),14,8,A,13.5,'start').l(-1.25,3.3,ts('e','−x',': eğim −1'),-10,16,GR,13.5,'end').l(0,1,'(0, 1)',-24,5,D,12.5,'end')
O.sayfa('Zincir Kuralı','Üs aynen kalır, üssün türevi çarpan olur',p.yaz(70,440,60),[f'(e{us("u")})′ = u′ · e{us("u")}',f'(a{us("u")})′ = u′ · a{us("u")} · ln a'],2,
('Üs x²',f'f(x) = e{us("x²")} ise f′(1) kaçtır?',[(f'f′(x) = 2x · e{us("x²")}','u = x², u′ = 2x'),(chk('2e',d(ex(x**2),1)),'x = 1 yaz')]),
('Üs sin x',f'f(x) = e{us("sin x")} ise f′(0) kaçtır?',[(f'f′(x) = cos x · e{us("sin x")}','u = sin x'),('1 · e⁰ = '+chk('1',d(ex(sp.sin(x)),0)),'x = 0 yaz')]),
'Üç eğri de (0, 1) noktasından geçer. Oradaki eğimi üsteki x’in katsayısı belirler.',
f'Türev alırken üssü değiştirmek. (e{us("3x")})′ = 3 · e{us("3x")}’tir, üs 3x olarak kalır.',
ss((f'f(x) = e{us("3x")} ise f′(0) kaçtır?','3',d(ex(3*x),0)),(f'f(x) = e{us("−x²")} ise f′(x) nedir?',f'−2x · e{us("−x²")}',d(ex(-x**2))),(f'f(x) = 2{us("3x")} ise f′(0) kaçtır?','3 ln 2',d(2**(3*x),0))))
p=Pl(360,140,(0,5),(-1.5,1.8)).f(ln_,.225,5).tg(1,0,1,.7).tg(2,ln_(2),.5,1).n(1,0).n(2,ln_(2)).l(1,0,'eğim 1',16,22,TR,13,'start').l(2,ln_(2),'eğim 1/2',14,22,TR,13,'start').l(5,ln_(5),'y = ln x',8,0,K,14,'start')
O.sayfa('ln x ve log x’in Türevi','x büyüdükçe eğri yatıklaşır: eğim 1 ÷ x',p.yaz(50,440),['(ln x)′ = {1|x}','(ln u)′ = {u′|u}'],2,
('İçi fonksiyon','f(x) = ln(x² + 1) ise f′(1) kaçtır?',[('f′(x) = {2x|x² + 1}','u′ ÷ u'),('{2|2} = '+chk('1',d(L(x**2+1),1)),'x = 1 yaz')]),
('Taban 2','f(x) = log<sub>2</sub> x ise f′(4) kaçtır?',[('f(x) = {ln x|ln 2}','taban değiştir'),('f′(x) = {1|x · ln 2}','ln 2 sabit'),(chk('{1|4 ln 2}',d(L(x)/L(2),4)),'x = 4 yaz')]),
f'y = ln x ise e{us("y")} = x’tir. İki tarafın türevi y′ · e{us("y")} = 1 verir, buradan y′ = {{1|x}} çıkar.',
'(ln 5x)′ = {1|5x} demek. ln 5x = ln 5 + ln x olduğundan türev yine {1|x}’tir.',
ss(('f(x) = ln 5x ise f′(2) kaçtır?','{1|2}',d(L(5*x),2)),('f(x) = x · ln x ise f′(x) nedir?','ln x + 1',d(x*L(x))),('f(x) = ln(sin x) ise f′({π|4}) kaçtır?','1',d(L(sp.sin(x)),sp.pi/4))))
p=Pl(300,150,(0,2),(0,4)).f(lambda v:v**v,.002,2).n(1/E_,(1/E_)**(1/E_)).tg(1/E_,(1/E_)**(1/E_),0,.3).tg(1,1,1,.42).n(1,1).ks(1/E_,0,1/E_,(1/E_)**(1/E_)).i((1/E_,'1/e'),(1,'1')).l(2,4,ts('y = x','x'),10,8,K,14,'start').l(1,1,'eğim 1',14,14,TR,13,'start').l(1/E_,.69,'eğim 0',6,-26,TR,13)
f3=(x+1)**3*ex(2*x)*(x**2+1); assert d(f3,0)==5 and sp.simplify(d(x**x)-x**x*(L(x)+1))==0 and d(x**x,1/E)==0
O.sayfa('Logaritmik Türev','Hem taban hem üs değişkense önce ln al',p.yaz(60,400),[],1,
(f'x{us("x")}',f'y = x{us("x")} (x &gt; 0) ise y′ nedir?',[('ln y = x · ln x','ln al'),('{y′|y} = ln x + 1','türev al'),(f'y′ = x{us("x")} · (ln x + 1)','y ile çarp')]),
('Uzun çarpım',f'f(x) = (x + 1)³ · e{us("2x")} · (x² + 1) ise f′(0) kaçtır?',[('{f′|f} = {3|x + 1} + 2 + {2x|x² + 1}','ln al, türev al'),('f(0) = 1','x = 0'),('1 · (3 + 2 + 0) = 5','f ile çarp')]),
'ln, çarpımı toplama ve üssü çarpana çevirir. Zor türev, kolay türevlerin toplamı olur.',
f'x{us("x")}’in türevine x · x{us("x − 1")} demek. Kuvvet kuralı üs sabitken geçerlidir.',
ss((f'f(x) = x{us("x")} ise f′(1) kaçtır?','1',d(x**x,1)),(f'f(x) = x{us("2x")} ise f′(1) kaçtır?','2',d(x**(2*x),1)),(f'f(x) = x{us("sin x")} ise f′({{π|2}}) kaçtır?','1',d(x**sp.sin(x),sp.pi/2))))
Tf=20+60*ex(-x/10); g=lambda v:20+60*e_(-v/10)
p=Pl(380,160,(0,40),(0,85),ad=('t','T')).f(g,0,40).tg(0,80,-6,0,9).n(0,80).ks(0,20,40,20,'#999').l(0,80,'80',-14,5,TR).l(0,20,'20',-14,5,'#444').l(8,34,'eğim −6',-12,16,TR,13,'end').l(40,20,'oda sıcaklığı',-4,16,'#777',12.5,'end').i((10,'10'),(20,'20'),(30,'30'),(40,'40'))
O.sayfa('Soğuma ve En Büyük Değer','Fark büyükken değişim de hızlıdır',p.yaz(10,440),[],1,
('Soğuyan kahve',f'T(t) = 20 + 60 · e{us("−0,1t")} ise t = 0’da soğuma hızı kaçtır?',[(f'T′(t) = −6 · e{us("−0,1t")}','−0,1 · 60'),('T′(0) = '+chk('−6',d(Tf,0)),'dakikada 6 °C soğur')]),
('En büyük',f'f(x) = x · e{us("−x")} fonksiyonunun en büyük değeri kaçtır?',[(f'(1 − x) · e{us("−x")} = 0','f′(x) = 0'),('x = 1','tepe noktası'),('f(1) = '+chk('{1|e}',(x*ex(-x)).subs(x,1)),'en büyük değer')]),
'T′ = −0,1 · (T − 20). Kahve oda sıcaklığına yaklaştıkça soğuma yavaşlar.',
f'Sıcaklığın 0’a ineceğini sanmak. e{us("−0,1t")} sıfıra yaklaşır, T ise 20’ye yaklaşır.',
ss((f'Bakteri sayısı N(t) = 500 · e{us("0,2t")}, t saat. t = 0’da artış hızı saatte kaçtır?','100',d(500*ex(x/5),0)),(f'f(x) = x² · e{us("−x")} fonksiyonunun x &gt; 0 için en büyük değeri kaçtır?',f'{{4|e²}}',(x**2*ex(-x)).subs(x,2)),('f(x) = {ln x|x} fonksiyonunun en büyük değeri kaçtır?','{1|e}',(L(x)/x).subs(x,E))))
assert d(x**2*ex(-x),2)==0 and d(L(x)/x,E)==0
# ---- test
t=Test2(AD,'<span>Üstel ve logaritmik fonksiyonlar •</span><span>Zincir kuralı • Logaritmik türev • En büyük değer</span>',23)
t.q(f'f(x) = 5e{us("x")} − 2x olduğuna göre f′(0) kaçtır?','3',d(5*ex(x)-2*x,0),['0','2','4','5','7'],f'f′(x) = 5e{us("x")} − 2. f′(0) = 5 − 2 = 3.')
t.q(f'f(x) = (x + 1) · e{us("x")} olduğuna göre f′(0) kaçtır?','2',d((x+1)*ex(x),0),['0','1','3','e','2e'],f'f′(x) = e{us("x")} + (x + 1) · e{us("x")} = (x + 2) · e{us("x")}. f′(0) = 2.')
t.q(f'f(x) = e{us("2x")} olduğuna göre f′(ln 3) kaçtır?','18',d(ex(2*x),L(3)),['6','9','12','27','36'],f'f′(x) = 2 · e{us("2x")}. e{us("2 ln 3")} = 3² = 9 olduğundan f′(ln 3) = 18.')
t.q(f'f(x) = x · e{us("−x")} olduğuna göre f′(x) aşağıdakilerden hangisidir?',f'(1 − x) · e{us("−x")}',d(x*ex(-x)),[f'(1 + x) · e{us("−x")}',f'(x − 1) · e{us("−x")}',f'−e{us("−x")}',f'−x · e{us("−x")}'],f'Çarpım kuralı: e{us("−x")} − x · e{us("−x")} = (1 − x) · e{us("−x")}.')
t.q(f'f(x) = 3{us("x")} olduğuna göre f′(2) kaçtır?','9 ln 3',d(3**x,2),['6','3 ln 3','6 ln 3','9','27 ln 3'],f'f′(x) = 3{us("x")} · ln 3. f′(2) = 9 ln 3.')
t.q('f(x) = ln(3x + 1) olduğuna göre f′(1) kaçtır?','{3|4}',d(L(3*x+1),1),['{1|4}','{1|3}','1','{4|3}','3'],'f′(x) = {3|3x + 1}. f′(1) = {3|4}.')
t.q('Tanımlı olduğu değerler için f(x) = ln(cos x) olduğuna göre f′(x) aşağıdakilerden hangisidir?','−tan x',d(L(sp.cos(x))),['tan x','cot x','−cot x','{1|cos x}'],'u = cos x, u′ = −sin x. {u′|u} = −{sin x|cos x} = −tan x.')
t.q('f(x) = x² · ln x olduğuna göre f′(e) kaçtır?','3e',d(x**2*L(x),E),['e','2','2e','2e + 1','4e'],'f′(x) = 2x · ln x + x. f′(e) = 2e + e = 3e.')
t.q('f(x) = {ln x|x} olduğuna göre f′(1) kaçtır?','1',d(L(x)/x,1),['−1','0','{1|e}','2','e'],'f′(x) = {1 − ln x|x²}. f′(1) = 1.')
t.q(f'f(x) = e{us("√x")} olduğuna göre f′(4) kaçtır?','{e²|4}',d(ex(sp.sqrt(x)),4),['{e|4}','{e|2}','{e²|2}','e²','4e²'],f'f′(x) = {{1|2√x}} · e{us("√x")}. f′(4) = {{1|4}} · e².')
t.q('y = ln x eğrisinin x = 1 noktasındaki teğeti y eksenini hangi noktada keser? Ordinatı yaz.'.replace(' hangi noktada keser? Ordinatı yaz.',' kestiği noktanın ordinatı kaçtır?').replace('teğeti y eksenini','teğetinin y eksenini'),'−1',-1,['−e','−2','0','1','e'],'Eğim {1|1} = 1, nokta (1, 0). Teğet y = x − 1, x = 0 için y = −1.')
t.q('f(x) = ln {x + 1|x − 1} olduğuna göre f′(2) kaçtır?','−{2|3}',d(L((x+1)/(x-1)),2),['−{4|3}','−1','{1|3}','{2|3}','{4|3}'],'f(x) = ln(x + 1) − ln(x − 1). f′(2) = {1|3} − 1 = −{2|3}.')
t.q('f(x) = log<sub>3</sub> (x² + 2) olduğuna göre f′(1) kaçtır?','{2|3 ln 3}',d(L(x**2+2)/L(3),1),['{1|3 ln 3}','{2|3}','{2|ln 3}','{1|ln 3}','2 ln 3'],'f′(x) = {2x|(x² + 2) · ln 3}. f′(1) = {2|3 ln 3}.')
t.q(f'f(x) = e{us("2x")} fonksiyonunun 5. türevi g olduğuna göre g(0) kaçtır?','32',d(ex(2*x),0,5),['2','5','10','16','64'],f'Her türevde bir 2 çarpanı gelir: g(x) = 2⁵ · e{us("2x")}. g(0) = 32.')
t.q(f'x &gt; 0 için f(x) = x{us("x")} olduğuna göre f′(2) kaçtır?','4 ln 2 + 4',d(x**x,2),['4','4 ln 2','2 ln 2 + 2','2 ln 2 + 4','8 ln 2 + 4'],f'f′(x) = x{us("x")} · (ln x + 1). f′(2) = 4 · (ln 2 + 1).')
t.q(f'x &gt; 0 için f(x) = x{us("ln x")} olduğuna göre f′(e) kaçtır?','2',d(x**L(x),E),['0','1','e','2e','e²'],'ln f = (ln x)². {f′|f} = {2 ln x|x}. f(e) = e olduğundan f′(e) = e · {2|e} = 2.')
m=x**1
c1=e_(1); pl=Pl(215,130,(-1,1.6),(0,4.2)).f(e_,-1,1.42).tg(1,c1,c1,1.12,.5).n(1,c1,D).l(1,c1,'A',-14,-4,D,14).l(0,0,'O',-11,16,'#444').l(1.42,4.1,ts('y = e','x'),10,14,K,13.5,'start')
t.q(f'Orijinden geçen bir doğru, y = e{us("x")} eğrisine A noktasında teğettir.','e',ex(1),['1','√2','2','2e','e²'],f'Değme noktası (a, e{us("a")}) olsun. Teğetin eğimi e{us("a")}, orijinden geçtiği için {{e{us("a")}|a}}’ya da eşittir. a = 1 ve eğim e.',pl.yaz(40,250),'Bu doğrunun eğimi kaçtır?')
t.q(f'f(x) = e{us("x")} − 2x fonksiyonunun en küçük değeri kaçtır?','2 − 2 ln 2',(ex(x)-2*x).subs(x,L(2)),['0','{1|2}','1','2 ln 2','e − 1'],f'e{us("x")} − 2 = 0 → x = ln 2. f(ln 2) = 2 − 2 ln 2.')
assert d(ex(x)-2*x,L(2))==0
a0=1; pl=Pl(230,110,(0,3.4),(0,1.15)).f(lambda v:e_(-v),0,3.4); X,Y=pl.X,pl.Y; pl.b=pg([(X(0),Y(0)),(X(1),Y(0)),(X(1),Y(e_(-1))),(X(0),Y(e_(-1)))],'#f7dfe5',K,2)+pl.b; pl.n(1,e_(-1),D).l(1,e_(-1),'P',10,-8,D,14).l(0,0,'O',-11,16,'#444').l(2.1,e_(-2.1),ts('y = e','−x'),20,-20,K,13.5,'start').i((1,'x'))
t.q(f'P noktası y = e{us("−x")} eğrisi üzerindedir. Bir köşesi O, karşı köşesi P olan dikdörtgen çiziliyor.','{1|e}',(x*ex(-x)).subs(x,1),['{1|e²}','{1|4}','{1|2}','{2|e}','1'],f'Alan A(x) = x · e{us("−x")}. A′(x) = (1 − x) · e{us("−x")} = 0 → x = 1. A = {{1|e}}.',pl.yaz(0,250),'Dikdörtgenin alanı en çok kaç birimkaredir?')
t.q(f'Kandaki ilaç miktarı t saat sonra C(t) = 80 · 2{us("−t/3")} mg oluyor. t = 3 anında ilaç miktarı saatte kaç mg hızla azalmaktadır?','{40 ln 2|3}',-d(80*2**(-x/3),3),['{20 ln 2|3}','{40|3}','{80 ln 2|3}','40 ln 2','40'],f'C′(t) = −{{80 ln 2|3}} · 2{us("−t/3")}. t = 3 için 2⁻¹ = {{1|2}}: azalma hızı {{40 ln 2|3}}.')
cikti(O,t,'ustel-ve-logaritmik-fonksiyonlarin-turevi',AD)
