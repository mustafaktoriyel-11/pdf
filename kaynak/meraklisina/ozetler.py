from mk import *
tst=lambda f,g:all(yak(f(x),g(x)) for x in (.31,.77,1.13,2.4))
S,C=math.sin,math.cos
# ---------- A
O=Ozet('Dönüşüm ve Ters Dönüşüm Formülleri','Toplamı çarpıma çevirme • Çarpımı toplama çevirme<br>Denklem ve integralde kullanma • Vuru')
def oklar(yon):
    ox,oy,r=60,200,150; a,b_=72,22; P=lambda t,k=1:(ox+k*r*c_(t),oy-k*r*s_(t)); pa,pb=P(a),P(b_); u=(pa[0]+pb[0]-ox,pa[1]+pb[1]-oy)
    b=ln(20,oy,400,oy,'#444',1.3)+ln(ox,oy+14,ox,-52,'#444',1.3)+tx(410,oy+5,'x',13,'#444')+tx(ox-10,-44,'y',13,'#444')
    b+=ln(*pa,*u,'#c9a5af',1.6,'5 4')+ln(*pb,*u,'#c9a5af',1.6,'5 4')+ok(ox,oy,*u,TR,3.4)+ok(ox,oy,*pa,K)+ok(ox,oy,*pb,K)
    b+=yay(ox,oy,84,0,b_,K,1.6)+yay(ox,oy,36,0,a,K,1.6)+tx(ox+98,oy-12,'b',13.5,K)+tx(ox+47,oy-28,'a',13.5,K)+tx(pa[0]-14,pa[1]-6,'1',14,K)+tx(pb[0]+12,pb[1]+14,'1',14,K)
    if yon=='y': b+=ln(ox,u[1],*u,'#e0b27a',1.3,'3 3')+tx(ox-8,u[1]+5,'sin a + sin b',13,TR,'end')
    else: b+=ln(u[0],oy,*u,'#e0b27a',1.3,'3 3')+tx(u[0],oy+18,'cos a + cos b',13,TR)
    b+=tx(330,40,'yön: a ile b’nin ortası',13.5,TR,'start')+tx(330,60,'uzunluk: 2 · cos (yarı fark)',13.5,TR,'start')
    return svg((-60,-56,600,282),b,470)
assert tst(lambda x:S(3*x)+S(x),lambda x:2*S(2*x)*C(x)) and tst(lambda x:S(5*x)-S(x),lambda x:2*C(3*x)*S(2*x)) and yak(s_(70)+s_(50),math.sqrt(3)*c_(10)) and yak(s_(40)+s_(20),c_(10)) and yak(s_(80)-s_(20),c_(50)) and tst(lambda x:S(6*x)+S(2*x),lambda x:2*S(4*x)*C(2*x))
O.sayfa('Sinüslerin Toplamı ve Farkı','Yarı toplam ve yarı fark: toplam çarpıma döner',oklar('y'),['sin a + sin b = 2 · sin {a + b|2} · cos {a − b|2}','sin a − sin b = 2 · cos {a + b|2} · sin {a − b|2}'],2,
('Sayıyla','sin 70° + sin 50° ifadesini sadeleştir.',[('2 · sin 60° · cos 10°','yarı toplam 60°, yarı fark 10°'),('√3 · cos 10°','sin 60° = {√3|2}')]),
('Harfle','sin 5x − sin x ifadesini çarpıma çevir.',[('yarı toplam 3x','{5x + x|2}'),('2 · cos 3x · sin 2x','farkta cos öne geçer')]),
'1 birimlik iki ok toplanınca, sonuç oku ikisinin tam ortasına bakar. Okun yüksekliği sin a + sin b’dir.',
'sin 70° + sin 50° = sin 120° demek. Açılar toplanmaz, yarı toplam alınır.',
[('sin 40° + sin 20° ifadesini tek bir cos ile yaz.','cos 10°'),('sin 80° − sin 20° ifadesini tek bir cos ile yaz.','cos 50°'),('sin 6x + sin 2x ifadesini çarpıma çevir.','2 sin 4x · cos 2x')])
assert yak(c_(50)+c_(10),math.sqrt(3)*c_(20)) and tst(lambda x:C(3*x)-C(7*x),lambda x:2*S(5*x)*S(2*x)) and yak(c_(80)+c_(40),c_(20)) and yak(c_(10)-c_(50),s_(20)) and tst(lambda x:(C(4*x)+C(2*x))/(S(4*x)+S(2*x)),lambda x:C(3*x)/S(3*x))
O.sayfa('Kosinüslerin Toplamı ve Farkı','cos + cos → cos · cos &nbsp;•&nbsp; cos − cos → −2 · sin · sin',oklar('x'),['cos a + cos b = 2 · cos {a + b|2} · cos {a − b|2}','cos a − cos b = −2 · sin {a + b|2} · sin {a − b|2}'],2,
('Sayıyla','cos 50° + cos 10° ifadesini sadeleştir.',[('2 · cos 30° · cos 20°','yarı toplam 30°, yarı fark 20°'),('√3 · cos 20°','cos 30° = {√3|2}')]),
('Harfle','cos 3x − cos 7x ifadesini çarpıma çevir.',[('−2 · sin 5x · sin(−2x)','yarı fark −2x'),('2 · sin 5x · sin 2x','sin(−2x) = −sin 2x')]),
'Aynı iki ok, bu kez yatay uzunluğa bakıyoruz. Sonuç okunun yatay izdüşümü cos a + cos b’dir.',
'cos a − cos b formülünün başındaki eksiyi unutmak. Dört formülde eksi yalnız burada var.',
[('cos 80° + cos 40° ifadesini tek bir cos ile yaz.','cos 20°'),('cos 10° − cos 50° ifadesini tek bir sin ile yaz.','sin 20°'),('{cos 4x + cos 2x|sin 4x + sin 2x} ifadesini sadeleştir (payda ≠ 0).','cot 3x')])
R3=math.sqrt(3)
assert yak(s_(45)*c_(15),(R3+1)/4) and yak(c_(45)*c_(15),(1+R3)/4) and yak(s_(45)*s_(15),(R3-1)/4) and tst(lambda x:2*C(5*x)*C(3*x),lambda x:C(8*x)+C(2*x)) and tst(lambda x:2*S(4*x)*C(x),lambda x:S(5*x)+S(3*x))
b=''
for i,(l,r1,r2,z) in enumerate((('sin(a + b)  =','sin a · cos b','+  cos a · sin b','#fcf1f3'),('sin(a − b)  =','sin a · cos b','−  cos a · sin b','#fcf1f3'))): b+=rc(10,8+i*44,560,38,z,'#efc6d0',1.2,8)+tx(130,33+i*44,l,16,D,'end')+tx(230,33+i*44,r1,16,K)+tx(400,33+i*44,r2,16,'#777')
b+=ln(322,46,482,18,'#c43',2)+ln(322,90,482,62,'#c43',2)+tx(582,53,'topla ↓',14,TR,'start')+rc(10,102,560,42,'#fff3dc','#e6c07a',1.4,8)+tx(290,129,'sin(a + b) + sin(a − b)  =  2 · sin a · cos b',17,TR)
O.sayfa('Ters Dönüşüm: Çarpımı Toplama Çevirme','Çarpımın 2 katı, açıların toplamı ve farkıyla yazılır',svg((-40,0,690,150),b,610),['2 sin a · cos b = sin(a + b) + sin(a − b)','2 cos a · cos b = cos(a + b) + cos(a − b)','2 sin a · sin b = cos(a − b) − cos(a + b)','2 cos a · sin b = sin(a + b) − sin(a − b)'],2,
('Sayıyla','sin 45° · cos 15° kaçtır?',[('{1|2} (sin 60° + sin 30°)','toplam 60°, fark 30°'),('{√3 + 1|4}','değerleri yaz')]),
('Harfle','2 · cos 5x · cos 3x ifadesini toplama çevir.',[('2 · {1|2} (cos 8x + cos 2x)','toplam 8x, fark 2x'),('cos 8x + cos 2x','sadeleştir')]),
'Şekildeki gibi iki açılım toplanınca bir terim gider, geriye çarpımın iki katı kalır.',
'Çarpımın önünde 2 yoksa sonucu 2’ye bölmeyi unutmak. sin · sin’de önce farkın kosinüsü yazılır.',
[('cos 45° · cos 15° kaçtır?','{1 + √3|4}'),('sin 45° · sin 15° kaçtır?','{√3 − 1|4}'),('2 · sin 4x · cos x ifadesini toplama çevir.','sin 5x + sin 3x')])
f=lambda x:S(4*x)+S(2*x)
def kok(g,a,b,n=20011):
    v=[g(a+(b-a)*i/n) for i in range(n+1)]; r=[a] if abs(g(a))<1e-9 else []
    r+=[a+(b-a)*(i+.5)/n for i in range(n) if v[i]*v[i+1]<0 and abs(v[i])>1e-9 and abs(v[i+1])>1e-9]
    if abs(g(b))<1e-9: r.append(b)
    return r
assert len(kok(f,0,math.pi))==5 and len(kok(lambda x:C(5*x)+C(x),0,math.pi/2))==3 and len(kok(lambda x:S(5*x)-S(x),0,math.pi))==4 and yak(S(5*math.pi/2)-S(math.pi/2),0)   # π/2 çift katlı kök: toplam 5 farklı kök
dt=lambda F,x:(F(x+1e-6)-F(x-1e-6))/2e-6
assert all(abs(dt(lambda x:-C(4*x)/4-C(2*x)/2,x)-2*S(3*x)*C(x))<1e-6 and abs(dt(lambda x:S(3*x)/3+S(x),x)-2*C(2*x)*C(x))<1e-6 for x in(.3,1.1))
X=lambda x:50+x*150; Y=lambda y:70-y*30
b=ln(36,70,540,70,'#444',1.3)+ln(50,134,50,4,'#444',1.3)+egri(f,0,math.pi,X,Y,K)+tx(548,75,'x',13,'#444')
for v,l in((0,'0'),(math.pi/3,'π/3'),(math.pi/2,'π/2'),(2*math.pi/3,'2π/3'),(math.pi,'π')): b+=ci(X(v),70,4.4,TR,TR)+tx(X(v)+(-10 if v==0 else 0),90 if v!=math.pi/2 else 58,l,12.5,TR)
b+=tx(330,22,'y = sin 4x + sin 2x',14.5,K)
O.sayfa('Denklemde ve İntegralde Kullanma','“= 0” görürsen çarpıma, “∫” görürsen toplama çevir',svg((20,0,550,138),b,500),[],1,
('Denklem','sin 4x + sin 2x = 0 denkleminin [0, π] aralığında kaç kökü vardır?',[('2 · sin 3x · cos x = 0','çarpıma çevir'),('sin 3x = 0 → 0, {π|3}, {2π|3}, π','ilk çarpan'),('cos x = 0 → {π|2}','ikinci çarpan, toplam 5 kök')]),
('İntegral','∫ 2 · sin 3x · cos x dx nedir?',[('∫ (sin 4x + sin 2x) dx','toplama çevir'),('−{cos 4x|4} − {cos 2x|2} + C','terim terim')]),
'Çarpım 0 ise çarpanlardan biri 0’dır, denklem parçalanır. İntegralde ise toplamın her terimi ayrı ayrı alınır.',
'sin 4x = −sin 2x yazıp bir kökle yetinmek. Çarpıma çevirince hiçbir kök kaçmaz.',
[('cos 5x + cos x = 0 denkleminin [0, {π|2}] aralığında kaç kökü vardır?','3'),('sin 5x − sin x = 0 denkleminin [0, π] aralığında kaç kökü vardır?','5'),('∫ 2 · cos 2x · cos x dx nedir?','{sin 3x|3} + sin x + C')])
X=lambda x:40+x*88; Y=lambda y:78-y*32; g=lambda x:S(11*2*x)+S(9*2*x)
b=ln(30,78,600,78,'#444',1.2)+egri(g,0,2*math.pi,X,Y,K,1.5,1500)+egri(lambda x:2*C(2*x),0,2*math.pi,X,Y,TR,2)+egri(lambda x:-2*C(2*x),0,2*math.pi,X,Y,TR,2)+tx(610,83,'t',13,'#444')+''.join(tx(X(v),160,'güçlü',12.5,TR) for v in(math.pi/2,math.pi,3*math.pi/2))+''.join(tx(X(v),160,'zayıf',12.5,'#777') for v in(math.pi/4,3*math.pi/4,5*math.pi/4,7*math.pi/4))
O.sayfa('Nerede Karşımıza Çıkar: Vuru','Vuru sayısı = frekansların farkı',svg((20,4,600,162),b,560),['sin(2π·442·t) + sin(2π·440·t) = 2 · sin(2π·441·t) · cos(2π·1·t)'],1,
('Akort','440 Hz ve 442 Hz’lik iki ses birlikte çalıyor.',[('duyulan ses: 441 Hz','yarı toplam'),('442 − 440 = 2 vuru','saniyede 2 kez güçlenir')]),
('Gitar teli','440 Hz’lik diyapazonla tel çalınınca saniyede 3 vuru duyuluyor. Tel daha tiz.',[('f − 440 = 3','fark = vuru'),('f = 443 Hz','teli biraz gevşet')]),
'Dönüşüm formülünde yavaş değişen cos çarpanı sesin gücünü ayarlar: ses güçlenir, zayıflar, yine güçlenir.',
'Vuru sayısını yarı fark sanmak. cos hem +1’de hem −1’de güçlüdür, bu yüzden vuru farkın kendisidir.',
[('330 Hz ve 334 Hz’lik iki ses birlikte çalınca saniyede kaç vuru duyulur?','4'),('200 Hz ve 206 Hz’lik iki ses birlikte çalınca duyulan sesin frekansı kaç Hz olur?','203'),('440 Hz’lik diyapazonla çalınan daha pes bir telde saniyede 5 vuru var. Tel kaç Hz’dir?','435')])
O.yaz('donusum-formulleri-konu-ozeti.html','https://pdf.mustafaktoriyel.com/k/meraklisina-donusum-formulleri-konu-ozeti/')
# ---------- B
O=Ozet('Yarım Açı ve Üç Kat Açı','Yarım açı formülleri • tan için pratik yol<br>Üç kat açı • Bir açıyı üçe bölmek')
q=math.sqrt
assert yak(q((1-1/9)/2),2/3) and yak(s_(15),q(2-q(3))/2) and yak(q((1+3/5)/2),2*q(5)/5) and yak(q((1-7/8)/2),1/4) and yak(c_(22.5),q(2+q(2))/2)
ap=(210,14);r=170;h=26
l=(ap[0]-r*s_(h),ap[1]+r*c_(h));rr=(ap[0]+r*s_(h),l[1]); m=(ap[0],l[1])
b=pg([ap,l,rr],'#fcf1f3',K,2.4)+ln(*ap,*m,TR,2,'6 4')+ln(m[0],m[1]-10,m[0]+10,m[1]-10,TR,1.5)+ln(m[0]+10,m[1]-10,m[0]+10,m[1],TR,1.5)+tx(ap[0]-15,ap[1]+56,'{}',1)+tx(158,86,'1',15,K)+tx(264,86,'1',15,K)+tx(172,184,'sin(x/2)',14,TR)+tx(249,184,'sin(x/2)',14,TR)+yay(*ap,40,270-h,270+h,K,1.6)+tx(196,ap[1]+62,'x/2',12,K)+tx(225,ap[1]+62,'x/2',12,K)
b=b.replace(tx(ap[0]-15,ap[1]+56,'{}',1),'')+tx(330,60,'Taban² = 1² + 1² − 2 · cos x',14.5,D,'start')+tx(330,86,'(2 · sin(x/2))² = 2 − 2 · cos x',14.5,D,'start')+tx(330,116,'sin²(x/2) = (1 − cos x) ÷ 2',15,TR,'start')
O.sayfa('Yarım Açı Formülleri','Önce kareyi bul, işareti x/2’nin bölgesinden al',svg((110,0,480,194),b,470),['sin² {x|2} = {1 − cos x|2}','cos² {x|2} = {1 + cos x|2}'],2,
('Sayıyla','x dar açı ve cos x = {1|9} ise sin {x|2} kaçtır?',[('sin² {x|2} = {1 − 1/9|2} = {4|9}','formül'),('sin {x|2} = {2|3}','dar açı, artı')]),
('Yeni açı','sin 15° kaçtır?',[('sin² 15° = {1 − cos 30°|2} = {2 − √3|4}','x = 30°'),('sin 15° = {√(2 − √3)|2}','artı')]),
'cos 2t = 1 − 2 sin² t = 2 cos² t − 1 eşitliğinde t yerine {x|2} yazılır.',
'İşarete bakmamak. x = 300° ise {x|2} = 150°’dir ve cos 150° eksidir.',
[('x dar açı ve cos x = {3|5} ise cos {x|2} kaçtır?','{2√5|5}'),('x dar açı ve cos x = {7|8} ise sin {x|2} kaçtır?','{1|4}'),('cos 22,5° kaçtır?','{√(2 + √2)|2}')])
assert yak(t_(15),2-q(3)) and yak(.6/1.8,1/3) and yak(t_(22.5),q(2)-1) and yak((8/17)/(1+15/17),1/4) and tst(lambda x:(1-C(4*x))/S(4*x),lambda x:math.tan(2*x))
ox,oy,r=230,140,120; th=56; p=(ox+r*c_(th),oy-r*s_(th)); a0=(ox-r,oy)
b=yay(ox,oy,r,0,180,'#c9a5af',2)+ln(a0[0]-12,oy,ox+r+14,oy,'#444',1.4)+pg([a0,p,(p[0],oy)],'#fcf1f3',K,2.4)+ln(ox,oy,*p,TR,2)+ln(p[0]-9,oy-9,p[0],oy-9,K,1.4)+ln(p[0]-9,oy-9,p[0]-9,oy,K,1.4)+yay(ox,oy,24,0,th,TR,1.8)+yay(*a0,42,0,th/2,K,1.8)
b+=tx(ox+36,oy-12,'x',15,TR)+tx(a0[0]+60,oy-9,'x/2',13,K)+tx(p[0]+24,oy-18,'sin x',13.5,K)+tx((a0[0]+ox)/2,oy+18,'1',14,D)+tx((ox+p[0])/2,oy+18,'cos x',14,D)+tx(ox+24,oy-62,'1',14,TR)+ci(ox,oy,3,D,D)+tx(385,60,'tan(x/2) = karşı ÷ komşu',14.5,D,'start')+tx(385,86,'= sin x ÷ (1 + cos x)',14.5,TR,'start')
O.sayfa('tan(x/2) için Pratik Yol','Karekökle uğraşma: sin x ve cos x yeter',svg((90,14,500,150),b,490),['tan {x|2} = {sin x|1 + cos x}','tan {x|2} = {1 − cos x|sin x}'],2,
('Yeni açı','tan 15° kaçtır?',[('{sin 30°|1 + cos 30°} = {1|2 + √3}','x = 30°'),('2 − √3','paydayı eşlenikle')]),
('Sayıyla','x dar açı ve sin x = {3|5} ise tan {x|2} kaçtır?',[('cos x = {4|5}','3-4-5 üçgeni'),('{3/5|1 + 4/5} = {1|3}','formül')]),
'Çember üzerindeki açı, aynı yayı gören merkez açının yarısıdır. Oran dik üçgenden okunur.',
'tan {x|2} = {tan x|2} demek. x = 60° dene: tan 30° ile {√3|2} eşit değildir.',
[('tan 22,5° kaçtır?','√2 − 1'),('x dar açı ve sin x = {8|17} ise tan {x|2} kaçtır?','{1|4}'),('{1 − cos 4x|sin 4x} ifadesini sadeleştir (payda ≠ 0).','tan 2x')])
u=lambda s:3*s-4*s**3; w=lambda c:4*c**3-3*c
assert yak(u(1/4),11/16) and yak(w(3/4),-9/16) and yak(u(2/3),22/27) and yak(w(c_(10)),q(3)/2) and yak(u(s_(10)),.5) and tst(lambda x:S(3*x),lambda x:u(S(x))) and tst(lambda x:C(3*x),lambda x:w(C(x)))
X=lambda x:50+x*150; Y=lambda y:72-y*50
b=ln(36,72,540,72,'#444',1.3)+ln(50,132,50,8,'#444',1.3)+egri(S,0,math.pi,X,Y,TR)+egri(lambda x:S(3*x),0,math.pi,X,Y,K)+tx(548,77,'x',13,'#444')+tx(40,27,'1',12,'#444')+tx(36,127,'−1',12,'#444')+tx(X(math.pi/2),16,'sin x',14,TR)+tx(X(math.pi/2)+62,124,'sin 3x',14,K)+''.join(ln(X(v),68,X(v),76,'#444',1.3)+tx(X(v)+{'π/3':-14,'2π/3':20,'π':9}[l],91,l,12.5,'#444') for v,l in((math.pi/3,'π/3'),(2*math.pi/3,'2π/3'),(math.pi,'π')))
O.sayfa('Üç Kat Açı Formülleri','sin → 3’le başlar &nbsp;•&nbsp; cos → 4’le başlar',svg((20,0,550,138),b,480),['sin 3x = 3 sin x − 4 sin³ x','cos 3x = 4 cos³ x − 3 cos x'],2,
('Sinüs','sin x = {1|4} ise sin 3x kaçtır?',[('3 · {1|4} − 4 · {1|64}','yerine koy'),('{12|16} − {1|16} = {11|16}','payda eşitle')]),
('Kosinüs','cos x = {3|4} ise cos 3x kaçtır?',[('4 · {27|64} − 3 · {3|4}','yerine koy'),('{27|16} − {36|16} = −{9|16}','payda eşitle')]),
'3x = 2x + x yazılıp toplam formülü açılır, sonra sin² x + cos² x = 1 kullanılır.',
'sin 3x = 3 sin x demek. Şekilde sin 3x’in 1’i hiç geçmediğini gör; 3 sin x ise 3’e kadar çıkar.',
[('sin x = {2|3} ise sin 3x kaçtır?','{22|27}'),('4 cos³ 10° − 3 cos 10° kaçtır?','{√3|2}'),('3 sin 10° − 4 sin³ 10° kaçtır?','{1|2}')])
t=c_(20); assert yak(8*t**3-6*t-1,0) and yak(s_(18),(q(5)-1)/4) and yak(4*s_(18)**2+2*s_(18)-1,0) and yak(8*c_(40)**3-6*c_(40),-1) and yak(6*s_(10)-8*s_(10)**3,1) and yak(c_(36),(q(5)+1)/4)
ox,oy,r=60,166,250
b=''.join(ln(ox,oy,ox+r*c_(v)*(.72 if v==60 else 1),oy-r*s_(v)*(.72 if v==60 else 1),c,k,d) for v,c,k,d in((0,K,2.6,''),(20,TR,2,'6 4'),(40,TR,2,'6 4'),(60,K,2.6,'')))
b=''.join(ln(ox,oy,ox+175*c_(v),oy-175*s_(v),c,k,d) for v,c,k,d in((0,K,2.6,''),(20,TR,2,'6 4'),(40,TR,2,'6 4'),(60,K,2.6,'')))+yay(ox,oy,70,0,60,K,1.8)+''.join(tx(ox+98*c_(v),oy-98*s_(v)+5,'20°',13.5,TR) for v in(10,30,50))+tx(290,50,'cos 60° = 4 cos³ 20° − 3 cos 20°',15,D,'start')+tx(290,82,'1/2 = 4t³ − 3t,  t = cos 20°',15,D,'start')+tx(290,116,'8t³ − 6t − 1 = 0',18,TR,'start')
O.sayfa('Bir Açıyı Üçe Bölmek','60°’yi üçe bölmek, 3. dereceden bir denklem çözmektir',svg((40,4,540,174),b,520),[],1,
('Denklem kur','cos 20° hangi denklemin köküdür?',[('4t³ − 3t = {1|2}','cos 3x, x = 20°'),('8t³ − 6t − 1 = 0','2 ile çarp')]),
('sin 18°’yi bul','sin 36° = cos 54° eşitliğinde s = sin 18°, c = cos 18° yaz.',[('2sc = 4c³ − 3c','iki kat = üç kat'),('4s² + 2s − 1 = 0','c’ye böl, c² = 1 − s²'),('s = {√5 − 1|4}','artı kök')]),
'Cetvel ve pergelle yalnız karekökler çizilebilir. 8t³ − 6t − 1 = 0’ın kökleri böyle yazılamaz; 60° bu yüzden üçe bölünemez.',
'“Hiçbir açı üçe bölünemez” sanmak. 90° bölünür, çünkü 30° çizilebilir.',
[('t = cos 40° ise 8t³ − 6t kaçtır?','−1'),('6 sin 10° − 8 sin³ 10° kaçtır?','1'),('sin 18° = {√5 − 1|4} ise cos 36° kaçtır?','{√5 + 1|4}')])
O.yaz('yarim-ve-uc-kat-aci-konu-ozeti.html','https://pdf.mustafaktoriyel.com/k/meraklisina-yarim-ve-uc-kat-aci-konu-ozeti/')
