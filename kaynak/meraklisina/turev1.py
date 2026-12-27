from mk import *
import sympy as sp
x=sp.symbols('x',real=True); s,c,t,pi=sp.sin,sp.cos,sp.tan,sp.pi; q=sp.sqrt
def d(f,a,n=1): return float(sp.diff(f,x,n).subs(x,a))
def es(f,g): return all(abs(float((f-g).subs(x,v)))<1e-9 for v in(.31,.73,1.21,2.05))
ID='https://pdf.mustafaktoriyel.com/k/meraklisina-trigonometrik-fonksiyonlarin-turevi-'
def konu(y):
    h=open(y,encoding='utf-8').read()
    for a,b in(('Meraklısına Trigonometri<br>','Meraklısına Türev<br>'),('Meraklısına Trigonometri • ','Meraklısına Türev • '),('Meraklısına • Trigonometri"','Meraklısına • Türev"'),('Trigonometrik Fonksiyonların Türevi – Test</h1>','<span style="font-size:.9em;white-space:nowrap">Trigonometrik Fonksiyonların Türevi – Test</span></h1>')): h=h.replace(a,b)
    open(y,'w',encoding='utf-8').write(h)
P=math.pi; S,C=math.sin,math.cos
O=Ozet('Trigonometrik Fonksiyonların Türevi','sin x ve cos x • Zincir kuralı • tan x ve cot x<br>Teğet ve en büyük değer • Ardışık türevler')
def teget(f,m,a,X,Y,L,col=TR,k=2.6): return ln(X(a-L),Y(f(a)-m*L),X(a+L),Y(f(a)+m*L),col,k)
def isaret(X,y0,l): return ''.join(ln(X(v),y0-4,X(v),y0+4,'#444',1.3)+tx(X(v)+dx,y0+dy,z,12.5,'#444') for v,z,dx,dy in l)
# ---- 1
X=lambda v:50+v*72; Y1=lambda v:58-v*36; Y2=lambda v:172-v*36
b=ln(36,58,520,58,'#444',1.2)+ln(36,172,520,172,'#444',1.2)+ln(50,104,50,8,'#444',1.2)+ln(50,218,50,122,'#444',1.2)+tx(530,63,'x',13,'#444')+tx(530,177,'x',13,'#444')
b+=egri(S,0,2*P,X,Y1,K)+egri(C,0,2*P,X,Y2,A)
for a,m in((0,1),(P/2,0),(P,-1),(3*P/2,0),(2*P,1)):
    L=.42 if m else .55
    b+=ln(X(a),Y1(S(a)),X(a),Y2(m),'#d8b48a',1.2,'4 4')+teget(S,m,a,X,Y1,L)+ci(X(a),Y2(m),4.2,TR,TR)
for a,z,dx,dy in((P/2,'eğim 0',0,-9),(P,'eğim −1',34,-8),(3*P/2,'eğim 0',0,17)): b+=tx(X(a)+dx,Y1(S(a))+dy,z,12,TR)
b+=tx(X(0)+46,Y1(0)+20,'eğim 1',12,TR)+tx(X(2*P)+30,Y1(0)+26,'eğim 1',12,TR)+tx(560,63,'y = sin x',14.5,K,'start')+tx(560,177,'y = cos x',14.5,A,'start')
assert yak(d(3*s(x)-2*c(x),pi/2),2) and es(sp.diff(x**2*s(x),x),2*x*s(x)+x**2*c(x)) and yak(d(5*s(x)+c(x),0),5) and es(sp.diff(x*c(x),x),c(x)-x*s(x)) and yak(d(s(x)*c(x),pi/4),0)
O.sayfa('sin x ve cos x’in Türevi','Grafiğin eğimi, türevin değeridir',svg((26,0,620,224),b,500),['(sin x)′ = cos x','(cos x)′ = −sin x'],2,
('Sayıyla','f(x) = 3 sin x − 2 cos x ise f′({π|2}) kaçtır?',[('f′(x) = 3 cos x + 2 sin x','terim terim'),('3 · 0 + 2 · 1 = 2','{π|2} yaz')]),
('Çarpım','f(x) = x² · sin x ise f′(x) nedir?',[('(x²)′ · sin x + x² · (sin x)′','çarpım kuralı'),('2x · sin x + x² · cos x','türevleri yaz')]),
'sin(x + h) − sin x = 2 · cos(x + {h|2}) · sin {h|2}. h’ye bölünce, h → 0 iken cos x kalır.',
'cos x’in türevindeki eksiyi unutmak. Bu kurallar x radyan iken geçerlidir.',
[('f(x) = 5 sin x + cos x ise f′(0) kaçtır?','5'),('f(x) = x · cos x ise f′(x) nedir?','cos x − x · sin x'),('f(x) = sin x · cos x ise f′({π|4}) kaçtır?','0')])
# ---- 2
X=lambda v:60+v*140; Y=lambda v:74-v*46
b=ln(44,74,520,74,'#444',1.2)+ln(60,136,60,6,'#444',1.2)+tx(530,79,'x',13,'#444')+egri(S,0,P,X,Y,A)+egri(lambda v:S(2*v),0,P,X,Y,K)
b+=ln(X(0),Y(0),X(.62),Y(.62),TR,2.4,'6 4')+ln(X(0),Y(0),X(.55),Y(1.1),TR,2.4,'6 4')+tx(X(.55)+6,Y(1.1)-2,'eğim 2',12.5,TR,'start')+tx(X(.62)+12,Y(.62)+16,'eğim 1',12.5,TR,'start')
b+=tx(X(2.0)+18,Y(.9)-10,'y = sin x',14,A,'start')+tx(X(2.9)+16,Y(-.85),'y = sin 2x',14,K,'start')+isaret(X,74,[(P/2,'π/2',-14,18),(P,'π',4,-9)])
assert yak(d(s(3*x),pi/9),1.5) and es(sp.diff(c(x**2+1),x),-2*x*s(x**2+1)) and yak(d(c(4*x),pi/8),-4) and es(sp.diff(s(x)**2,x),s(2*x)) and yak(d(s(x)**4,pi/6),4*.125*math.sqrt(3)/2)
O.sayfa('Zincir Kuralı','Önce dıştakinin türevi, sonra içtekinin türeviyle çarp',svg((30,0,560,142),b,470),['(sin u)′ = u′ · cos u','(cos u)′ = −u′ · sin u'],2,
('Kat açı','f(x) = sin 3x ise f′({π|9}) kaçtır?',[('f′(x) = 3 · cos 3x','u = 3x, u′ = 3'),('3 · cos {π|3} = {3|2}','{π|9} yaz')]),
('İçi karışık','f(x) = cos(x² + 1) ise f′(x) nedir?',[('u = x² + 1, u′ = 2x','içteki'),('−2x · sin(x² + 1)','ikisini çarp')]),
'sin 2x, sin x’in iki kat hızlı ilerleyen hâlidir. Başlangıçtaki eğimi de iki kat olur.',
'sin² x ile sin x²’yi karıştırmak. İlkinin türevi 2 · sin x · cos x, ikincisinin türevi 2x · cos x²’dir.',
[('f(x) = cos 4x ise f′({π|8}) kaçtır?','−4'),('f(x) = sin² x ise f′(x) ifadesini tek bir sin ile yaz.','sin 2x'),('f(x) = sin⁴ x ise f′({π|6}) kaçtır?','{√3|4}')])
# ---- 3
X=lambda v:210+v*120; Y=lambda v:104-v*36
b=ln(24,104,400,104,'#444',1.2)+ln(210,206,210,4,'#444',1.2)+tx(410,109,'x',13,'#444')+tx(222,14,'y',13,'#444')
b+=egri(math.tan,-1.19,1.19,X,Y,K)+ln(X(P/2),4,X(P/2),204,'#999',1.3,'5 4')+ln(X(-P/2),4,X(-P/2),204,'#999',1.3,'5 4')
b+=teget(math.tan,1,0,X,Y,.6)+teget(math.tan,2,P/4,X,Y,.42)+ci(X(0),Y(0),4,D,D)+ci(X(P/4),Y(1),4,D,D)
b+=isaret(X,104,[(P/2,'π/2',18,18),(-P/2,'−π/2',-22,18),(P/4,'π/4',4,18)])+tx(450,40,'x = 0’da eğim 1',14,TR,'start')+tx(450,66,'x = π/4’te eğim 2',14,TR,'start')+tx(450,100,'Her aralıkta artar,',14,D,'start')+tx(450,122,'eğim 1’in altına inmez.',14,D,'start')
assert yak(d(t(x),pi/4),2) and yak(d(t(3*x),pi/12),6) and yak(d(t(x),pi/3),4) and yak(d(sp.cot(x),pi/4),-2) and es(sp.diff(t(x)+sp.cot(x),x),1/c(x)**2-1/s(x)**2) and es(sp.diff(t(x)**2,x),2*t(x)*(1+t(x)**2)) and yak(d(t(x)**2,pi/4),4)
O.sayfa('tan x ve cot x’in Türevi','Bölüm kuralından çıkar',svg((-14,0,650,210),b,520),['(tan x)′ = 1 + tan² x = {1|cos² x}','(cot x)′ = −(1 + cot² x) = −{1|sin² x}'],2,
('Kuralı bul','(tan x)′ = ({sin x|cos x})′',[('{cos x · cos x − sin x · (−sin x)|cos² x}','bölüm kuralı'),('{cos² x + sin² x|cos² x} = {1|cos² x}','pay 1 olur')]),
('Zincirle','f(x) = tan 3x ise f′({π|12}) kaçtır?',[('f′(x) = 3 · (1 + tan² 3x)','u′ = 3'),('3 · (1 + 1) = 6','tan {π|4} = 1')]),
'{1|cos² x} hiçbir zaman 1’den küçük olmaz, çünkü cos² x en çok 1’dir. Bu yüzden tan x tanımlı olduğu her aralıkta artar.',
'cot x’in türevindeki eksiyi unutmak. cot x tanımlı olduğu her aralıkta azalır, türevi hep eksidir.',
[('f(x) = tan x ise f′({π|3}) kaçtır?','4'),('f(x) = cot x ise f′({π|4}) kaçtır?','−2'),('f(x) = tan² x ise f′({π|4}) kaçtır?','4')])
# ---- 4
f=lambda v:v+2*C(v); X=lambda v:70+v*230; Y=lambda v:190-(v-1)*120
b=ln(50,190,470,190,'#444',1.2)+ln(70,204,70,10,'#444',1.2)+tx(480,195,'x',13,'#444')+tx(58,18,'y',13,'#444')
b+=egri(f,0,P/2,X,Y,K)+ln(X(P/6),Y(f(P/6)),X(P/6),190,'#d8b48a',1.3,'4 4')+teget(f,0,P/6,X,Y,.3)+''.join(ci(X(v),Y(f(v)),4.2,TR,TR) for v in(0,P/6,P/2))
b+=tx(X(0)-14,Y(2)+5,'2',13,TR)+tx(X(P/6),Y(f(P/6))-11,'π/6 + √3',13,TR)+tx(X(P/2)+14,Y(P/2)+5,'π/2',13,TR,'start')+isaret(X,190,[(P/6,'π/6',0,18),(P/2,'π/2',0,18)])+tx(330,58,'y = x + 2 cos x',14.5,K,'start')
g=x+2*c(x); assert yak(d(g,pi/6),0) and f(P/6)>2>f(P/2) and yak(d(s(x),pi/3),.5) and yak(d(c(x),pi/6),-.5) and yak(d(s(x)+c(x),0),1) and yak(d(q(3)*s(x)+c(x),pi/3),0) and yak(math.sqrt(3)*S(P/3)+C(P/3),2)
O.sayfa('Teğet ve En Büyük Değer','Teğetin eğimi f′(a) &nbsp;•&nbsp; Tepe ve çukurda f′(x) = 0',svg((30,0,490,214),b,420),[],1,
('Teğet','y = sin x eğrisinin x = {π|3} noktasındaki teğeti nedir?',[('m = cos {π|3} = {1|2}','eğim'),('nokta: ({π|3}, {√3|2})','sin {π|3}'),('y − {√3|2} = {1|2} (x − {π|3})','doğru denklemi')]),
('En büyük','f(x) = x + 2 cos x’in [0, {π|2}] aralığındaki en büyük değeri kaçtır?',[('1 − 2 sin x = 0 → x = {π|6}','f′(x) = 0'),('f(0) = 2, f({π|2}) = {π|2}','uçlar'),('f({π|6}) = {π|6} + √3','en büyük')]),
'Eğri tepeye çıkarken eğim artı, inerken eksidir. Tam tepede teğet yatay olur.',
'Uç noktalara bakmamak. Kapalı aralıkta en büyük değer uçta da olabilir.',
[('y = cos x eğrisinin x = {π|6} noktasındaki teğetinin eğimi kaçtır?','−{1|2}'),('y = sin x + cos x eğrisinin x = 0 noktasındaki teğeti nedir?','y = x + 1'),('f(x) = √3 · sin x + cos x’in en büyük değeri kaçtır?','2')])
# ---- 5
cx,cy=150,108; R=74; PT=[(0,-1,'sin x'),(1,0,'cos x'),(0,1,'−sin x'),(-1,0,'−cos x')]; b=''
for i in range(4):
    a0=90-90*i-(36 if i%2==0 else 19); a1=a0-35; p=lambda a:(cx+R*c_(a),cy-R*s_(a)); (x1,y1),(x2,y2)=p(a0),p(a1); th=math.atan2(y2-p(a1+6)[1],x2-p(a1+6)[0])
    b+=path(f'M{x1:.1f} {y1:.1f}A{R} {R} 0 0 1 {p(a1+5)[0]:.1f} {p(a1+5)[1]:.1f}',s=TR,k=2.6)+pg([(x2,y2),(x2-12*C(th-.42),y2-12*S(th-.42)),(x2-12*C(th+.42),y2-12*S(th+.42))],TR,TR,1)
for u,v,z in PT: b+=rc(cx+u*R-36,cy+v*R-15,72,30,'#fcf1f3',K,1.8,9)+tx(cx+u*R,cy+v*R+5,z,14.5,K)
b+=tx(cx,cy+5,'türev',13,TR)
X=lambda v:320+v*42; Y=lambda v:108-v*62
b+=ln(306,108,600,108,'#444',1.2)+ln(320,186,320,30,'#444',1.2)+egri(S,0,2*P,X,Y,K)+egri(C,0,2*P,X,Y,TR,2)+tx(610,113,'t',13,'#444')+tx(X(P/2)+16,Y(1)-8,'konum',12.5,K)+tx(X(P)+4,Y(-1)+17,'hız',12.5,TR)
assert es(sp.diff(s(x),x,27),-c(x)) and es(sp.diff(5*s(2*x),x),10*c(2*x)) and es(sp.diff(5*s(2*x),x,2),-20*s(2*x)) and es(sp.diff(c(x),x,10),-c(x)) and yak(d(s(2*x),pi/4,2),-4) and yak(d(3*s(4*x),0),12)
O.sayfa('Ardışık Türevler ve Salınım','Dört türevde bir başa dönülür',svg((20,8,610,194),b,520),[],1,
('Döngü','f(x) = sin x’in 27. türevi nedir?',[('27 = 4 · 6 + 3','4’e böl, kalan 3'),('sin → cos → −sin → −cos','3 adım ilerle'),('−cos x','sonuç')]),
('Yay','Yaya bağlı cismin konumu x(t) = 5 · sin 2t cm.',[('v(t) = 10 · cos 2t','hız: 1. türev'),('a(t) = −20 · sin 2t','ivme: 2. türev'),('a(t) = −4 · x(t)','konumla karşılaştır')]),
'Cisim en uçtayken konum en büyük, hız 0’dır. Ortadan geçerken hız en büyüktür.',
'sin 2x’in ikinci türevine −sin 2x demek. Her türevde bir 2 çarpanı daha gelir: −4 · sin 2x.',
[('f(x) = cos x’in 10. türevi nedir?','−cos x'),('f(x) = sin 2x ise f″({π|4}) kaçtır?','−4'),('Konumu x(t) = 3 · sin 4t cm olan cismin t = 0 anındaki hızı kaç cm/sn’dir?','12')])
oz='trigonometrik-fonksiyonlarin-turevi-konu-ozeti.html'; O.yaz(oz,ID+'konu-ozeti/'); konu(oz)
# ================= TEST
t_=Test('Trigonometrik Fonksiyonların Türevi','<span>sin, cos, tan, cot türevleri •</span><span>Zincir kuralı • Teğet • En büyük değer</span>',11); Q=t_.s
Q('f(x) = 4 sin x + 3 cos x olduğuna göre f′({π|2}) kaçtır?',d(4*s(x)+3*c(x),pi/2),'-3',['-4','-1','1','3','4'],'f′(x) = 4 cos x − 3 sin x. f′({π|2}) = 0 − 3 = −3.')
Q('f(x) = x · cos x olduğuna göre f′(π) kaçtır?',d(x*c(x),pi),'-1',['-π','-1-π','0','1','π'],'f′(x) = cos x − x · sin x. f′(π) = −1 − 0 = −1.')
Q('f(x) = sin 2x olduğuna göre f′({π|6}) kaçtır?',d(s(2*x),pi/6),'1',['-1','1/2','√3/2','√3','2'],'f′(x) = 2 · cos 2x. f′({π|6}) = 2 · {1|2} = 1.')
Q('f(x) = cos² x olduğuna göre f′(x) aşağıdakilerden hangisidir?',es(sp.diff(c(x)**2,x),-s(2*x)),'−sin 2x',['sin 2x','−2 sin x','−cos 2x','2 cos x'],'f′(x) = 2 · cos x · (−sin x) = −sin 2x.',ifade=True)
Q('f(x) = sin(x²) olduğuna göre f′(x) aşağıdakilerden hangisidir?',es(sp.diff(s(x**2),x),2*x*c(x**2)),'2x · cos(x²)',['cos(x²)','−2x · cos(x²)','2x · sin(x²)','2 · sin x · cos x'],'Dıştaki sinüsün türevi cos(x²), içtekinin türevi 2x. Çarpım: 2x · cos(x²).',ifade=True)
Q('f(x) = tan 2x olduğuna göre f′({π|8}) kaçtır?',d(sp.tan(2*x),pi/8),'4',['1','2','3','6','8'],'f′(x) = 2 · (1 + tan² 2x). f′({π|8}) = 2 · (1 + 1) = 4.')
Q('f(x) = tan x − x olduğuna göre f′(x) aşağıdakilerden hangisidir?',es(sp.diff(sp.tan(x)-x,x),sp.tan(x)**2),'tan² x',['cot² x','1 + tan² x','tan² x − 1','cos² x − 1'],'f′(x) = 1 + tan² x − 1 = tan² x.',ifade=True)
Q('f(x) = {sin x|1 + cos x} olduğuna göre f′({π|2}) kaçtır?',d(s(x)/(1+c(x)),pi/2),'1',['-1','0','1/2','√2','2'],'f′(x) = {cos x · (1 + cos x) + sin² x|(1 + cos x)²} = {1|1 + cos x}. f′({π|2}) = 1.')
Q('f(x) = sin³ x olduğuna göre f′({π|3}) kaçtır?',d(s(x)**3,pi/3),'9/8',['3/8','3/4','3√3/8','9/4','3'],'f′(x) = 3 · sin² x · cos x. f′({π|3}) = 3 · {3|4} · {1|2} = {9|8}.')
Q('lim<sub>h → 0</sub> {sin({π|3} + h) − sin {π|3}|h} limitinin değeri kaçtır?'.replace('{sin({π|3} + h) − sin {π|3}|h}','{sin(π/3 + h) − sin(π/3)|h}'),float(sp.limit((s(pi/3+x)-s(pi/3))/x,x,0)),'1/2',['-1/2','0','√3/3','√3/2','1'],'Bu limit, sin x’in x = {π|3} noktasındaki türevidir: cos {π|3} = {1|2}.')
Q('f(x) = cos 2x olduğuna göre f″({π|6}) kaçtır?',d(c(2*x),pi/6,2),'-2',['-4','-1','1','2','4'],'f′(x) = −2 · sin 2x, f″(x) = −4 · cos 2x. f″({π|6}) = −4 · {1|2} = −2.')
Q('f(x) = sin x olduğuna göre f’nin 50. türevi aşağıdakilerden hangisidir?',es(sp.diff(s(x),x,50),-s(x)),'−sin x',['sin x','cos x','−cos x','50 · sin x'],'Türevler dörtte bir tekrarlar. 50’nin 4 ile bölümünden kalan 2’dir; 2. türev −sin x.',ifade=True)
Q('f(x) = a · sin x + b · cos x fonksiyonunda f(0) = 3 ve f′(0) = 5 olduğuna göre a + b kaçtır?',8,'8',['2','5','6','10','15'],'f(0) = b = 3. f′(x) = a · cos x − b · sin x, f′(0) = a = 5. Toplam 8.')
Q('g türevlenebilir bir fonksiyon, g′({1|2}) = 4 ve f(x) = g(sin x) olduğuna göre f′({π|6}) kaçtır?',4*math.cos(P/6),'2√3',['2','2√2','4','3√3','4√3'],'f′(x) = g′(sin x) · cos x. f′({π|6}) = g′({1|2}) · {√3|2} = 4 · {√3|2} = 2√3.')
Q('y = tan x eğrisine x = {π|4} noktasında çizilen normalin (teğete dik doğrunun) eğimi kaçtır?',-1/d(sp.tan(x),pi/4),'-1/2',['-2','-1','1/2','1','2'],'Teğetin eğimi 1 + tan² {π|4} = 2’dir. Dik doğruların eğimleri çarpımı −1 olduğundan normalin eğimi −{1|2}.')
X=lambda v:40+v*72; Y=lambda v:150-v*72
fg=svg((8,14,290,158),ln(20,150,286,150,'#444',1.2)+ln(40,166,40,20,'#444',1.2)+egri(S,0,P,X,Y,K)+ln(X(-.12),Y(-.12),X(1.78),Y(1.78),TR,2)+ln(X(P+.12),Y(-.12),X(P-1.78),Y(1.78),TR,2)+ci(X(P/2),Y(P/2),4,D,D)+tx(X(P/2)+15,Y(P/2)+5,'A',14,D)+tx(X(P)+2,167,'π',13,'#444')+tx(29,165,'O',13,'#444')+tx(292,142,'x',13,'#444'),235)
sol=sp.solve(sp.Eq(x,-(x-pi)),x)[0]
Q('y = sin x eğrisine x = 0 ve x = π noktalarında çizilen teğetler A noktasında kesişiyor.',float(sol),'π/2',['1','√2','π/3','√3','2','π'],'Teğetler y = x ve y = −(x − π). Kesişimde x = π − x, x = {π|2} ve y = {π|2}.',fg,'A noktasının ordinatı kaçtır?')
r=[v for v in(P/4,5*P/4)]; assert all(yak(C(v)-S(v),0) for v in r)
Q('f(x) = sin x + cos x fonksiyonunun [0, 2π) aralığında türevini 0 yapan x değerlerinin toplamı kaçtır?',sum(r),'3π/2',['π/2','π','5π/4','2π','5π/2'],'cos x − sin x = 0 → tan x = 1 → x = {π|4}, {5π|4}. Toplam {3π|2}.')
mn=min((v*P/200000-2*S(v*P/200000)) for v in range(200001)); assert abs(mn-(P/3-math.sqrt(3)))<1e-8
Q('f(x) = x − 2 sin x fonksiyonunun [0, π] aralığındaki en küçük değeri kaçtır?',True,'{π|3} − √3',['0','{π|6} − 1','{π|2} − 2','{π|3} − 1'],'f′(x) = 1 − 2 cos x = 0 → x = {π|3}. f(0) = 0, f(π) = π, f({π|3}) = {π|3} − √3 &lt; 0. En küçüğü budur.',ifade=True)
h=12-10*c(pi*x/15)
Q('Bir dönme dolapta kabinin t. saniyedeki yerden yüksekliği h(t) = 12 − 10 · cos {πt|15} metredir. Kabin t = 5 anında saniyede kaç metre hızla yükselmektedir?',d(h,5),'√3π/3',['π/6','π/3','√3π/6','2π/3','√3π/2'],'h′(t) = 10 · {π|15} · sin {πt|15} = {2π|3} · sin {πt|15}. h′(5) = {2π|3} · sin {π|3} = {√3π|3}.')
th=36; ox,oy,rr=150,128,108; px,py=rr*c_(th),rr*s_(th)
fg=svg((26,10,248,142),yay(ox,oy,rr,0,180,'#c9a5af',2)+ln(ox-rr-8,oy,ox+rr+8,oy,'#444',1.4)+pg([(ox-px,oy),(ox+px,oy),(ox+px,oy-py),(ox-px,oy-py)],'#fcf1f3',K,2.4)+ln(ox,oy,ox+px,oy-py,TR,2)+yay(ox,oy,24,0,th,TR,1.8)+tx(ox+38,oy-9,'x',14,TR)+tx(ox+px/2-10,oy-py/2-8,'4',14,TR)+ci(ox,oy,3.5,D,D)+tx(ox,oy+17,'O',13,D),215)
al=2*4*c(x)*4*s(x); assert yak(d(al,pi/4),0)
Q('O merkezli, 4 birim yarıçaplı yarım çemberin içine şekildeki gibi bir dikdörtgen yerleştiriliyor.',float(al.subs(x,pi/4)),'16',['8','8√2','8√3','16√2','32'],'Kenarlar 8 cos x ve 4 sin x. A(x) = 32 · sin x · cos x = 16 · sin 2x. A′(x) = 32 · cos 2x = 0 → x = {π|4}, A = 16.',fg,'Dikdörtgenin alanı en çok kaç birimkaredir?')
assert len(t_.Q)==20; te='trigonometrik-fonksiyonlarin-turevi-test.html'; t_.yaz(te,ID+'test/',40); konu(te)
