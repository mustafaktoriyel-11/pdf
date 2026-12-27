from tlib import *
AD='Kapalı Fonksiyonun Türevi'; R=sp.Rational; ex=sp.exp; q=sp.sqrt; pi=sp.pi
O=Ozet(AD,'y’yi yalnız bırakmadan türev alma • Teğet<br>Üstel ve trigonometrik denklemler • İlişkili hızlar')
def kapali(p,F,r,c=K,N=720,cx=0,cy=0):         # yıldızıl kapalı eğri: merkezden ışınla
    P=[]
    for i in range(N+1):
        a=2*math.pi*i/N; lo,hi=0,r
        for _ in range(50):
            m=(lo+hi)/2
            if F(cx+m*math.cos(a),cy+m*math.sin(a))<0: lo=m
            else: hi=m
        P.append((p.X(cx+lo*math.cos(a)),p.Y(cy+lo*math.sin(a))))
    p.b+=path('M'+'L'.join(f'{u:.1f} {v:.1f}' for u,v in P)+'Z',s=c,k=2.5); return p
C1=x**2+y**2-25; assert kap(C1,3,4)==-R(3,4)
p=Pl(176,176,(-5.8,5.8),(-5.8,5.8)); kapali(p,lambda u,v:u*u+v*v-25,8); p.tg(3,4,-.75,2.4,2.6).n(3,4).ks(0,0,3,4).l(3,4,'(3, 4)',10,-4,TR,13,'start')
O.sayfa('Kapalı Fonksiyon Nedir?','y’yi yalnız bırakma, iki tarafın türevini al',p.yaz(270,490).replace('</svg>',yz(262,60,'x² + y² = 25',K,16)+yz(262,88,'Yarıçapın eğimi 4/3',D,14)+yz(262,112,'Teğetin eğimi −3/4',TR,14)+yz(262,136,'Çarpımları −1: birbirine dik',D,14)+'</svg>'),['(y²)′ = 2y · y′','(x · y)′ = y + x · y′'],2,
('Çember','x² + y² = 25 eğrisinde (3, 4) noktasındaki eğim kaçtır?',[('2x + 2y · y′ = 0','türev al'),('y′ = −{x|y}','y′ yalnız'),(chk('−{3|4}',kap(C1,3,4)),'noktayı yaz')]),
('Çarpım','x · y = 6 eğrisinde (2, 3) noktasındaki eğim kaçtır?',[('y + x · y′ = 0','çarpım kuralı'),('y′ = −{y|x}','y′ yalnız'),(chk('−{3|2}',kap(x*y-6,2,3)),'noktayı yaz')]),
'y, x’e bağlı bir fonksiyondur. y² içinde y olan bir bileşkedir; zincir kuralı y′ çarpanını getirir.',
'y²’nin türevini 2y yazıp y′ çarpanını unutmak.',
ss(('x² + y² = 13 eğrisinde (2, 3) noktasındaki eğim kaçtır?','−{2|3}',kap(x**2+y**2-13,2,3)),('x · y = 8 eğrisinde (4, 2) noktasındaki eğim kaçtır?','−{1|2}',kap(x*y-8,4,2)),('y² = 6x eğrisinde (6, 6) noktasındaki eğim kaçtır?','{1|2}',kap(y**2-6*x,6,6))))
F2=x**2+x*y+y**2-7; assert kap(F2,1,2)==-R(4,5)
p=Pl(196,176,(-3.6,3.6),(-3.3,3.3)); kapali(p,lambda u,v:u*u+u*v+v*v-7,6); p.tg(1,2,-.8,.85,1.5).n(1,2).l(1,2,'(1, 2)',8,-8,TR,13,'start').l(-3.05,3.05,'',0,0)
O.sayfa('Adım Adım Çözüm','y′ olanları bir yana topla, y′ parantezine al',p.yaz(210,460).replace('</svg>',yz(270,78,'x² + xy + y² = 7',K,16)+yz(270,108,'(1, 2)’de eğim −4/5',TR,14)+'</svg>'),[],1,
('Eğik elips','x² + xy + y² = 7 eğrisinde (1, 2) noktasındaki eğim kaçtır?',[('2x + y + x · y′ + 2y · y′ = 0','türev al'),('y′ · (x + 2y) = −(2x + y)','y′ parantezi'),('y′ = −{2x + y|x + 2y} = −{4|5}','noktayı yaz')]),
('y yalnız kalmıyor','y³ + y = x eğrisinde (2, 1) noktasındaki eğim kaçtır?',[('3y² · y′ + y′ = 1','türev al'),('y′ = {1|3y² + 1}','y′ parantezi'),(chk('{1|4}',kap(y**3+y-x,2,1)),'y = 1 yaz')]),
'y³ + y = x’ten y’yi çekmek çok zordur. Kapalı türevde y’nin formülü gerekmez, noktanın kendisi yeter.',
'Noktanın eğri üzerinde olduğunu denetlememek. Önce koordinatları denklemde yerine yaz.',
ss(('x³ + y³ = 9 eğrisinde (2, 1) noktasındaki eğim kaçtır?','−4',kap(x**3+y**3-9,2,1)),('x² + 3xy + y² = 5 eğrisinde (1, 1) noktasındaki eğim kaçtır?','−1',kap(x**2+3*x*y+y**2-5,1,1)),('√x + √y = 5 eğrisinde (9, 4) noktasındaki eğim kaçtır?','−{2|3}',kap(q(x)+q(y)-5,9,4))))
F3=x**2-x*y+y**2-3; assert kap(F3,1,2)==0 and kap(F3,-1,-2)==0 and kap(x**2+4*y**2-8,2,1)==-R(1,2)
p=Pl(196,176,(-2.7,2.7),(-2.5,2.5)); kapali(p,lambda u,v:u*u-u*v+v*v-3,5); p.tg(1,2,0,1).tg(-1,-2,0,1).n(1,2).n(-1,-2).l(1,2,'(1, 2)',0,-9,TR,13).l(-1,-2,'(−1, −2)',0,19,TR,13); X,Y=p.X,p.Y
p.b+=ln(X(2),Y(.2),X(2),Y(1.8),GR,2.5)+ln(X(-2),Y(-.2),X(-2),Y(-1.8),GR,2.5)+ci(X(2),Y(1),4.2,GR,GR)+ci(X(-2),Y(-1),4.2,GR,GR)
O.sayfa('Teğet Denklemi, Yatay ve Dikey Teğet','Yatay: y′nün payı 0 &nbsp;•&nbsp; Dikey: paydası 0',p.yaz(210,460).replace('</svg>',yz(270,70,'x² − xy + y² = 3',K,16)+yz(270,100,'yatay teğetler: y = 2x',TR,14)+yz(270,124,'dikey teğetler: x = 2y',GR,14)+'</svg>'),[],1,
('Teğet','x² + 4y² = 8 eğrisinin (2, 1) noktasındaki teğeti nedir?',[('2x + 8y · y′ = 0','türev al'),('y′ = −{x|4y} = −{1|2}','eğim'),('x + 2y = 4','teğet denklemi')]),
('Yatay teğet','x² − xy + y² = 3 eğrisinin teğeti hangi noktalarda yataydır?',[('y′ = {y − 2x|2y − x}','türev al'),('y = 2x','pay 0'),('3x² = 3 → (1, 2), (−1, −2)','eğride yerine yaz')]),
'Eğim 0 ise teğet yatay olur. Payda 0 olduğunda (pay 0 değilken) teğet dikeydir.',
'Pay ve paydayı 0 yapan koşulu bulup eğrinin denklemine geri yazmamak. Nokta eğri üzerinde olmalıdır.',
ss(('x² + y² = 10 eğrisinin (3, 1) noktasındaki teğetinin eğimi kaçtır?','−3',kap(x**2+y**2-10,3,1)),('x² + 4y² = 8 eğrisinin (−2, 1) noktasındaki teğetinin eğimi kaçtır?','{1|2}',kap(x**2+4*y**2-8,-2,1)),('x² + xy + y² = 12 eğrisinde teğetin yatay olduğu noktaların ordinatları çarpımı kaçtır?','−16',-16)))
assert kap(x**2+x*y+y**2-12,2,-4)==0
F4=ex(y)+x*y-sp.E; assert kap(F4,0,1)==-1/sp.E and kap(sp.sin(y)-x,R(1,2),pi/6)==2*q(3)/3
yy=sp.Function('y')(x); assert sp.simplify(-(1*4-3*(-R(3,4)))/R(16)-(-R(25,64)))==0
p=Pl(300,140,(-1.5,1.5),(-.2,2)); 
import math as M
def coz(xv):
    lo,hi=-1,4
    for _ in range(60):
        m=(lo+hi)/2
        if M.exp(m)+xv*m-M.e<0: lo=m
        else: hi=m
    return lo
p.f(coz,-1.5,1.5).tg(0,1,-1/M.e,1).n(0,1).l(0,1,'(0, 1)',10,-10,TR,13,'start').l(1.5,coz(1.5),ts('e','y',' + xy = e'),-6,-24,K,14,'end')
O.sayfa('Üstel, Trigonometrik Denklemler ve İkinci Türev','Zincir kuralı her yerde y′ getirir',p.yaz(0,400),[f'(e{us("y")})′ = e{us("y")} · y′','(sin y)′ = cos y · y′','(ln y)′ = {y′|y}'],3,
('Üstel',f'e{us("y")} + xy = e eğrisinde (0, 1) noktasındaki eğim kaçtır?',[(f'e{us("y")} · y′ + y + x · y′ = 0','türev al'),('e · y′ + 1 = 0','(0, 1) yaz'),('y′ = '+chk('−{1|e}',kap(F4,0,1)),'sonuç')]),
('İkinci türev','x² + y² = 25 eğrisinde (3, 4) noktasında y″ kaçtır?',[('y′ = −{x|y} = −{3|4}','birinci türev'),('y″ = −{y − x · y′|y²}','bölüm kuralı'),('−{4 + 9/4|16} = −{25|64}','yerine yaz')]),
f'e{us("y")}’de üs y’dir. Zincir kuralında üssün türevi y′ çarpan olarak gelir.',
'İkinci türevde y′ yerine bulduğun değeri yazmayı unutmak.',
ss((f'x · e{us("y")} + y = 1 eğrisinde (1, 0) noktasındaki eğim kaçtır?','−{1|2}',kap(x*ex(y)+y-1,1,0)),('sin y = x eğrisinde ({1|2}, {π|6}) noktasındaki eğim kaçtır?','{2√3|3}',kap(sp.sin(y)-x,R(1,2),pi/6)),('ln y = x² − 1 eğrisinde (1, 1) noktasındaki eğim kaçtır?','2',kap(sp.log(y)-x**2+1,1,1))))
b=ln(40,164,250,164,'#444',1.6)+ln(60,164,60,10,'#444',1.6)+ln(60,164-4*34,60+3*34,164,K,5)+ok(60+3*34+8,150,60+3*34+52,150,TR)+ok(44,164-4*34,44,164-4*34+44,TR)+tx(60+51,182,'x = 3',14,D)+tx(54,130,'y = 4',14,D,'end')+tx(130,86,'5 m',14,K,'start')+tx(218,142,'1 m/sn',13,TR,'start')+tx(36,56,'?',15,TR,'end')
O.sayfa('İlişkili Hızlar: Kayan Merdiven','Önce bağıntıyı kur, sonra zamana göre türev al',svg((0,0,310,190),b,340),[],1,
('Merdiven','5 m’lik merdivenin ayağı duvardan 1 m/sn hızla uzaklaşıyor. x = 3 iken üst uç hangi hızla iner?',[('x² + y² = 25','bağıntı'),('2x · x′ + 2y · y′ = 0','zamana göre türev'),('3 · 1 + 4 · y′ = 0','x = 3, y = 4'),('y′ = −{3|4} m/sn','iniyor')]),
('Balon','Küresel balona saniyede 36π cm³ hava giriyor. r = 3 cm iken yarıçap hangi hızla artar?',[('V = {4|3} π r³','bağıntı'),('V′ = 4π r² · r′','zamana göre türev'),('36π = 36π · r′','r = 3'),('r′ = 1 cm/sn','artıyor')]),
'x ve y zamanla değişir. Bu yüzden ikisi de zamana göre türev alınırken kendi hızını çarpan olarak verir.',
'Sayıları türevden önce yerine yazmak. Değişen uzunluklar türevden sonra yazılır.',
ss(('Aynı merdivende x = 4 iken üst uç saniyede kaç metre iner?','{4|3}',R(4,3)),('Karenin kenarı saniyede 2 cm artıyor. Kenar 5 cm iken alan saniyede kaç cm² artar?','20',20),('Dairenin yarıçapı saniyede 3 cm artıyor. r = 4 cm iken alan saniyede kaç cm² artar?','24π',24*pi)))
# ---- test
t=Test2(AD,'<span>Kapalı türev • Teğet ve normal •</span><span>İkinci türev • İlişkili hızlar</span>',41)
def e_(d1,F,a,b,ans,pool,coz): t.q(f'{d1} eğrisinin ({a}, {b}) noktasındaki teğetinin eğimi kaçtır?',ans,kap(F,oku(str(a)),oku(str(b))),pool,coz)
e_('x² + y² = 10',x**2+y**2-10,1,3,'−{1|3}',['−3','−1','{1|3}','1','3'],'2x + 2y · y′ = 0 → y′ = −{x|y} = −{1|3}.')
e_('x · y = 12',x*y-12,3,4,'−{4|3}',['−{3|4}','−{1|4}','{3|4}','{4|3}','−4'],'y + x · y′ = 0 → y′ = −{y|x} = −{4|3}.')
e_('x³ + y³ = 9',x**3+y**3-9,1,2,'−{1|4}',['−4','−{1|2}','−{1|8}','{1|4}','{1|2}'],'3x² + 3y² · y′ = 0 → y′ = −{x²|y²} = −{1|4}.')
t.q('x² − y² = 5 bağıntısında y′ aşağıdakilerden hangisidir? (y ≠ 0)','{x|y}',kap(x**2-y**2-5),['−{x|y}','{y|x}','−{y|x}','{2x|y}'],'2x − 2y · y′ = 0 → y′ = {x|y}.')
e_('y² = 4x',y**2-4*x,4,4,'{1|2}',['{1|4}','1','2','4','{1|8}'],'2y · y′ = 4 → y′ = {2|y} = {1|2}.')
e_('x² + 3xy + y² = 11',x**2+3*x*y+y**2-11,1,2,'−{8|7}',['−{7|8}','−{2|7}','{7|8}','{8|7}','−2'],'2x + 3y + 3x · y′ + 2y · y′ = 0. 8 + 7y′ = 0 → y′ = −{8|7}.')
e_('√x + √y = 5',q(x)+q(y)-5,4,9,'−{3|2}',['−{9|4}','−{2|3}','{2|3}','{3|2}','−1'],'{1|2√x} + {y′|2√y} = 0 → y′ = −{√y|√x} = −{3|2}.')
e_('y³ + 2y = x³ − x + 3',y**3+2*y-x**3+x-3,1,1,'{2|5}',['{1|5}','{3|5}','1','{5|2}','{2|3}'],'(3y² + 2) · y′ = 3x² − 1 → 5y′ = 2, y′ = {2|5}.')
t.q('x = tan y bağıntısında y = {π|3} iken y′ kaçtır?','{1|4}',sp.simplify(sp.cos(pi/3)**2),['{1|2}','{3|4}','1','{√3|2}','4'],'1 = (1 + tan² y) · y′ → y′ = {1|1 + 3} = {1|4}.')
t.q(f'y · e{us("x")} + y² = 6 eğrisinin (0, 2) noktasındaki teğetinin eğimi kaçtır?','−{2|5}',kap(y*ex(x)+y**2-6,0,2),['−{2|3}','−{1|5}','−2','{1|5}','{2|5}'],f'y′ · e{us("x")} + y · e{us("x")} + 2y · y′ = 0. y′ + 2 + 4y′ = 0 → y′ = −{{2|5}}.')
t.q('ln(xy) = x − 1 eğrisinin (1, 1) noktasındaki teğetinin eğimi kaçtır?','0',kap(sp.log(x*y)-x+1,1,1),['−1','−{1|2}','{1|2}','1','2'],'{1|x} + {y′|y} = 1 → 1 + y′ = 1, y′ = 0.')
pl=Pl(150,150,(-6,6),(-9.6,6)); pl=Pl(144,187,(-6,6),(-9.3,6.3)); kapali(pl,lambda u,v:u*u+v*v-25,8,c=K); pl.tg(4,-3,4/3,4.6,1.6).n(4,-3,D).l(4,-3,'(4, −3)',9,14,D,12.5,'start').n(0,-25/3,TR).l(0,-25/3,'A',-13,5,TR,14)
t.q('x² + y² = 25 çemberine (4, −3) noktasında çizilen teğet, y eksenini A noktasında kesiyor.','−{25|3}',-R(25,3),['−{25|4}','−9','−7','−{16|3}','−{34|3}'],'y′ = −{x|y} = {4|3}. y + 3 = {4|3} (x − 4). x = 0 için y = −{25|3}.',pl.yaz(20,190),'A noktasının ordinatı kaçtır?')
t.q('x² + xy + y² = 3 eğrisinin (1, 1) noktasındaki normalinin (teğete dik doğrunun) eğimi kaçtır?','1',-1/kap(x**2+x*y+y**2-3,1,1),['−3','−1','−{1|3}','{1|3}','3'],'y′ = −{2x + y|x + 2y} = −1. Normalin eğimi 1.')
t.q('x² − xy + y² = 12 eğrisi üzerinde teğetin yatay olduğu iki noktadan ordinatı büyük olanının ordinatı kaçtır?','4',4,['2','2√3','3','6','12'],'y′ = {y − 2x|2y − x} = 0 → y = 2x. 3x² = 12, x = ±2. Büyük ordinat 4.')
assert kap(x**2-x*y+y**2-12,2,4)==0
t.q('x² + y² = 2 eğrisinin (1, 1) noktasında y″ kaçtır?','−2',-2,['−4','−1','0','1','2'],'y′ = −{x|y} = −1. y″ = −{y − x · y′|y²} = −{1 + 1|1} = −2.')
e_('y² = x³',y**2-x**3,4,8,'3',['{3|2}','2','6','{1|3}','12'],'2y · y′ = 3x² → y′ = {3 · 16|16} = 3.')
b=ln(30,150,230,150,'#444',1.6)+ln(46,150,46,14,'#444',1.6)+ln(46,150-8*14.5,46+6*14.5,150,K,5)+ok(46+6*14.5+6,136,46+6*14.5+46,136,TR)+tx(46+43,168,'6 m',13.5,D)+tx(106,88,'10 m',13.5,K,'start')+tx(188,132,'2 m/sn',13,TR,'start')
t.q('10 metrelik merdivenin ayağı duvardan saniyede 2 metre hızla uzaklaşıyor.','{3|2}',R(3,2),['{3|4}','{4|3}','2','{8|3}','3'],'x² + y² = 100 → x · x′ + y · y′ = 0. x = 6, y = 8: 12 + 8y′ = 0, y′ = −{3|2}.',svg((20,4,220,172),b,205),'Ayağı duvardan 6 metre uzaktayken üst ucu saniyede kaç metre hızla iner?')
t.q('Küre biçimindeki balona saniyede 100 cm³ hava üfleniyor. Yarıçap 5 cm iken yarıçap saniyede kaç cm artar?','{1|π}',1/pi,['{1|4π}','{1|2π}','{2|π}','{4|π}','1'],'V = {4|3} π r³ → V′ = 4π r² · r′. 100 = 100π · r′ → r′ = {1|π}.')
t.q('Bir dikdörtgenin uzun kenarı saniyede 2 cm artıyor, kısa kenarı saniyede 1 cm azalıyor. Uzun kenar 10 cm, kısa kenar 6 cm iken alan saniyede kaç cm² artar?','2',2,['−2','1','12','22','8'],'A = a · b → A′ = a′ · b + a · b′ = 2 · 6 + 10 · (−1) = 2.')
b=pg([(40,20),(180,20),(110,160)],'#fff',K,2.4)+pg([(75,90),(145,90),(110,160)],'#f7dfe5',K,1.6)+path('M40 20A70 12 0 0 1 180 20A70 12 0 0 1 40 20Z','#fff',K,2)+path('M75 90A35 6 0 0 1 145 90A35 6 0 0 1 75 90Z','#efc6d0',K,1.4)+ln(110,20,180,20,TR,2)+tx(145,14,'',1)+tx(196,24,'yarıçap 3 m',13,TR,'start')+ln(192,90,192,160,TR,1.6)+tx(200,130,'h',14,TR,'start')+ln(24,20,24,160,D,1.6)+tx(18,95,'6 m',13,D,'end')
t.q('Koni biçimindeki depoya dakikada 2 m³ su doluyor.','{2|π}',2/pi,['{1|2π}','{1|π}','{4|π}','{8|π}','1'],'Benzerlikten r = {h|2}, V = {π h³|12}. V′ = {π h²|4} · h′. h = 2 için 2 = π · h′, h′ = {2|π}.',svg((-20,2,310,166),b,235),'Su yüksekliği h = 2 m iken dakikada kaç metre yükselir?')
cikti(O,t,'kapali-fonksiyonun-turevi',AD)
