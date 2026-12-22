import os as _os;_K=_os.environ.get('MF_KOK') or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'../../..'))+'/'
exec(open(_K+'kaynak/geo-akis/ornek-benzerlik/3-test-ilk4.py',encoding='utf-8').read())
P1=[Q.split('<div style="break-after:column"></div>')]
S=[];TU,AH,YS='#d2752f','#a86a30','#1FA463'
def cok(ps,f='none',k=Y,w=2.2,dash=''):return f'<polygon points="{" ".join("%.1f %.1f"%p for p in ps)}" fill="{f}" stroke="{k}" stroke-width="{w}" stroke-linejoin="round"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def yer(a,b,y=0):return ln((a,y),(b,y),'#8a8178',2)
def nk(*ps):return ''.join(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="3" fill="{Y}"/>' for p in ps)
def of(p,q,d):
    L=math.dist(p,q);nx,ny=(q[1]-p[1])/L*d,-(q[0]-p[0])/L*d;return (p[0]+nx,p[1]+ny),(q[0]+nx,q[1]+ny)
def dm(p,q,s,o,d):a,b=of(p,q,o);return dim(a,b,s,d)
def s(*a):S.append(a)
# 5 flama
def fl(x,b,k,u=1.45):
    L=math.sqrt(k*k-b*b/4)*u;b*=u;return (x,-b/2),(x,b/2),(x+L,0)
a,b=fl(62,40,60),fl(206,60,90)
s('Benzer iki flamadan küçüğünün kenarları 40, 60 ve 60 cm\'dir. Büyük flamanın en kısa kenarı 60 cm\'dir.',svg(0,-62,345,124,''.join(cok(t,f,k,2)+ln((t[0][0],t[0][1]-8),(t[1][0],t[1][1]+8),AH,5) for t,f,k in((a,'#fde0c2',TU),(b,'#cfe6f7','#3b7fb5')))+tx(33,0,'40 cm')+tx(178,0,'60 cm')+lb(a[0],a[2],'60 cm',KOY,15)+lb(a[1],a[2],'60 cm',KOY,-15)),'Buna göre büyük flamanın çevresi kaç santimetredir?',['180','200','220','240','260'],'D','k = 60/40 = 3/2. Küçük çevre 160 → 160 · 3/2 = 240.')
# 6 harita
A,B,C=tri(3,4,6,37,52,-14)
s('Haritada üç şehrin arası 3 cm, 4 cm ve 6 cm\'dir. A ile B arası gerçekte 45 km\'dir.',svg(0,-106,325,132,f'<rect x="8" y="-103" width="309" height="126" rx="8" fill="none" stroke="#b9ab97" stroke-width="1.6"/>'+ln(B,A,TU,3)+ln(A,C,TU,3)+ln(B,C,'#3b7fb5',3)+''.join(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="5" fill="#d02a2a" stroke="#fff" stroke-width="1.5"/>' for p in(A,B,C))+ko(B,'A',-15,0)+ko(A,'B',0,-13)+ko(C,'C',15,0)+lb(B,A,'3 cm',KOY,13)+lb(A,C,'4 cm',KOY,13)+lb(B,C,'6 cm',KOY,-13)),'Buna göre A\'dan C\'ye B\'den geçerek gitmek, doğrudan gitmekten kaç kilometre daha uzundur?',['15','20','25','30','45'],'A','1 cm = 45/3 = 15 km. Fark 3 + 4 − 6 = 1 cm → 15 km.')
# 7 makas
def mak(x,b,u=8.6,r=TU):
    t=math.asin(3/8);p=(x,0);o=''
    for g in(1,-1):
        uc=(x+g*b*u*math.sin(t),-b*u*math.cos(t));kl=(x-g*b*u*.3*math.sin(t+.25),b*u*.3*math.cos(t+.25));mr=(x-g*b*u*.45*math.sin(t+.25),b*u*.45*math.cos(t+.25))
        n=(math.cos(t)*b*.45,g*math.sin(t)*b*.45)
        o+=cok([uc,(x+n[0],n[1]),(x-n[0],-n[1])],'#c9ced4','#5c6670',1.3)+ln(p,kl,r,b*.6)+f'<circle cx="{mr[0]:.1f}" cy="{mr[1]:.1f}" r="{b*u*.13:.1f}" fill="none" stroke="{r}" stroke-width="{b*.45:.1f}"/>'
    U=[(x+g*b*u*math.sin(t),-b*u*math.cos(t)) for g in(-1,1)]
    return o+f'<circle cx="{x}" cy="0" r="3.2" fill="#333"/>',U
o1_,U1=mak(80,8);o2_,U2=mak(228,12,8.6,'#3b7fb5')
s('Benzer iki makas eşit açıyla açılmıştır. Vidadan uca uzunluklar 8 cm ve 12 cm\'dir.',svg(0,-126,330,186,o1_+o2_+dm(U1[0],U1[1],'6 cm',9,12)+dm(U2[0],U2[1],'x',9,11)+dm(U1[1],(80,0),'8 cm',12,20)+dm(U2[1],(228,0),'12 cm',13,23)),'Buna göre büyük makasın uçları arası x kaç santimetredir?',['8','9','10','11','12'],'B','K.A.K.: 8/12 = 6/x → x = 9.')
# 8 A-ev
u=13.5;A,B,C=(150,-9*u),(150-6*u,0),(150+6*u,0);D,E_=ara(A,B,6/9),ara(A,C,6/9);assert abs((E_[0]-D[0])/u-8)<1e-9
s('Üçgen biçimli dağ evinin tabanı 12 m, yüksekliği 9 m\'dir. Üst katın döşemesi yerden 3 m yüksektedir ve yere paraleldir.',svg(0,-132,310,164,yer(30,280)+ln(D,E_,'#3b7fb5',4)+ln(A,B,AH,7)+ln(A,C,AH,7)+rc(140,-27,20,27,'#c98a4b','#8a5a33')+f'<circle cx="150" cy="-82" r="9" fill="#9cc3e6" stroke="#5a7fa3" stroke-width="1.5"/>'+tx(150,D[1]-11,'x')+dim((B[0],13),(C[0],13),'12 m',-11)+dim((262,0),(262,-9*u),'9 m',-18)+dim((52,0),(52,-3*u),'3 m',18)),'Buna göre üst katın döşemesinin genişliği x kaç metredir?',['6','7','8','9','10'],'C','Üstteki üçgenin yüksekliği 9 − 3 = 6 m. 6/9 = x/12 → x = 8.')
# 9 sokaklar
g=[(-150),(-90),0];X1=96;f=lambda y:150+(y+150)*132.288/150
sk=''.join(ln((62,y),(312,y),'#d5cfc6',13) for y in g)
p=[(X1,y) for y in g];q=[(f(y),y) for y in g];assert abs(math.dist(q[0],q[2])-200)<.01
s('Kroki üzerinde üç sokak birbirine paraleldir. İki cadde bu sokakları kesmektedir.',svg(0,-186,345,196,sk+ln(p[0],p[2],TU,5)+ln(q[0],q[2],'#3b7fb5',5)+nk(*p,*q)+dim((52,-90),(52,-150),'120 m',24)+dim((52,0),(52,-90),'180 m',24)+dm(q[0],q[2],'400 m',30,26)+lb(q[1],q[2],'x',KOY,-15)),'Buna göre mavi caddenin alttaki parçası x kaç metredir?',['160','180','200','220','240'],'E','Parçalar 120 : 180 = 2 : 3. 400\'ün 3/5\'i 240.')
# 10 igne delikli kutu
u=4.1;hx=62+40*u;bx=hx+20*u
s('Aleviyle birlikte 12 cm olan mumun ters görüntüsü, iğne delikli kutunun arka yüzüne düşüyor. Mum ile arka yüz paraleldir.',svg(-8,-52,345,116,yer(40,84,25)+f'<path d="M62 {-6*u} q7 9 0 13 q-7 -4 0 -13 Z" fill="#ff9d2e"/>'+rc(57,-10,10,35,'#f3d9bd','#8a5a33')+rc(hx,-40,20*u,80,'none','#555')+ln((62,-6*u),(bx,3*u),'#e0a100',1.7,'5 4')+ln((62,6*u),(bx,-3*u),'#e0a100',1.7,'5 4')+ln((bx,-3*u),(bx,3*u),TU,5)+dim((38,6*u),(38,-6*u),'12 cm',22)+dim((62,45),(hx,45),'40 cm',-10)+dim((hx,49),(bx,49),'20 cm',-10)*0+dim((hx,45),(bx,45),'20 cm',-10)+dim((bx+11,3*u),(bx+11,-3*u),'x',-10)),'Buna göre görüntünün boyu x kaç santimetredir?',['4','6','8','9','10'],'B','Kelebek: 12/x = 40/20 → x = 6.')
# 11 karo
e=lambda x,k:tri(1,1,1,k,x,0)
a,b=e(46,42),e(150,126)
s('Eşkenar üçgen biçimli iki karodan büyüğünün kenarı, küçüğünün kenarının 3 katıdır.',svg(0,-114,320,144,cok(a,'#fde0c2',TU)+cok(b,'#d9efe0','#127a45')+dim((46,11),(88,11),'a',-10)+dim((150,11),(276,11),'3a',-10)),'Küçük karonun alanı 20 cm² ise büyük karonun alanı kaç santimetrekaredir?',['60','90','120','160','180'],'E','Alan oranı 3² = 9 → 20 · 9 = 180.')
# 12 park
T=tri(60,80,70,1.95,78,0);A,B,C=T;D,E_=ara(A,B,40/60),ara(A,C,30/80);assert abs(math.dist(D,E_)/1.95-35)<1e-6
s('ABC üçgeni biçimli parkta DE yürüyüş yolu yapılmıştır. İşaretli açılar eşittir.',svg(20,-138,250,156,cok(T,'#eaf5e2','#127a45',2.4)+arc(B,A,C,17,CB)+arc(E_,A,D,15,CB)+ln(D,E_,AH,4)+ko(A,'A',0,-12)+ko(B,'B',-11,4)+ko(C,'C',11,4)+ko(D,'D',-12,2)+ko(E_,'E',12,-3)+lb(A,D,'40 m',KOY,-15)+lb(D,B,'x',KOY,-12)+lb(A,E_,'30 m',KOY,15)+lb(E_,C,'50 m',KOY,15)),'Buna göre |DB| = x kaç metredir?',['15','20','25','30','35'],'B','AED ~ ABC: 30/|AB| = 40/80 → |AB| = 60, x = 60 − 40 = 20.')
# 13 rampa
u=.62;O=(30,0);W=(30+400*u,0);p=30+240*u
s('Yandan görünen rampanın yüksekliği 100 cm\'dir. Rampanın altına, yere dik bir destek konmuştur.',svg(0,-78,345,108,yer(10,318)+rc(W[0],-100*u,30,100*u,'#d9d4cc','#8a8178')+ln(O,(W[0],-100*u),TU,5)+ln((p,-2),(p,-60*u+3),'#3b7fb5',5)+tx(p-12,-13,'x')+dim((30,12),(p,12),'240 cm',-11)+dim((p,12),(W[0],12),'160 cm',-11)+dim((W[0]+38,0),(W[0]+38,-100*u),'',0)+tx(W[0]+15,-100*u-11,'100 cm')),'Buna göre desteğin boyu x kaç santimetredir?',['40','50','60','64','75'],'C','240/400 = x/100 → x = 60.')
# 14 ip
u=20;a=(66,0);b=(258,0);K=(66+64,-40)
s('Yere dik iki direğin tepeleri, karşı direğin dibine iplerle bağlanmıştır.',svg(0,-128,330,140,yer(30,295)+ln(a,(66,-60),'#555',5)+ln(b,(258,-120),'#555',5)+ln(a,(258,-120),TU,2.2)+ln(b,(66,-60),TU,2.2)+ln(K,(K[0],0),'#3b7fb5',2,'4 4')+nk(K)+tx(K[0]+11,-14,'x')+dim((50,0),(50,-60),'3 m',17)+dim((274,0),(274,-120),'6 m',-18)),'İplerin kesiştiği noktanın yerden yüksekliği x kaç metredir?',['2','2,5','3','3,5','4,5'],'A','Kelebek oranı 3/6 = 1/2. Kesişim, uzun direğin 1/3\'ü yüksekliktedir: 6/3 = 2.')
# 15 katlama
u=13.5;X=lambda a,b:(80+a*u,-b*u);A,B,C,D,E_,F=X(0,8),X(0,0),X(10,0),X(10,8),X(10,3),X(6,0)
assert abs(math.dist(A,F)-10*u)<1e-6 and abs(math.dist(E_,F)-math.dist(E_,D))<1e-6
s('Dikdörtgen kâğıt AE boyunca katlanınca D köşesi, BC kenarındaki F noktasına geliyor.',svg(0,-144,250,164,cok([A,B,F],'#fff')+cok([F,C,E_],'#fff')+ln(A,D,GR,1.6,'5 4')+ln(D,E_,GR,1.6,'5 4')+cok([A,F,E_],'#fde0c2',TU)+ko(A,'A',-12,-3)+ko(B,'B',-11,6)+ko(C,'C',11,6)+ko(D,'D',11,-3)+ko(E_,'E',12,0)+ko(F,'F',0,12)+dim((52,0),(52,-8*u),'8 cm',21)+dm(A,D,'10 cm',9,11)),'Buna göre |CE| kaç santimetredir?',['1,5','2','2,5','3','4'],'D','|AF| = 10, |BF| = 6, |FC| = 4. ABF ~ FCE: 8/4 = 6/|CE| → 3.')
# 16 havuz
u=12.5;A,B,C=(75+6*u,-10*u),(75,0),(75+15*u,0);l,r_=ara(A,B,.4),ara(A,C,.4);assert abs((r_[0]-l[0])/u-6)<1e-9
s('Tabanı 15 m, yüksekliği 10 m olan üçgen bahçeye, bir kenarı tabanda olan kare havuz yapılmıştır.',svg(30,-134,300,166,cok([A,B,C],'#eaf5e2','#127a45')+rc(l[0],-6*u,6*u,6*u,'#9cc9ea','#3b7fb5')+dim((75,12),(C[0],12),'15 m',-11)+dim((C[0]+16,0),(C[0]+16,-10*u),'10 m',-22)),'Buna göre havuzun bir kenarı kaç metredir?',['4','5','6','8','9'],'C','Üstteki küçük üçgen: a/15 = (10 − a)/10 → 25a = 150 → a = 6.')
# 17 tarla
u=13;hh=25/3;x0=math.sqrt(100-hh*hh);A,B,C=(70+x0*u,-hh*u),(70,0),(70+12*u,0);D,E_=ara(A,B,.6),ara(A,C,.6)
s('Üçgen tarla, BC\'ye paralel DE çitiyle ikiye ayrılmıştır. Üstteki parçanın alanı 18 m²\'dir.',svg(20,-124,240,140,cok([D,B,C,E_],'#d9efe0','#127a45')+cok([A,D,E_],'#fff','#127a45')+ln(D,E_,AH,4)+ko(A,'A',0,-12)+ko(B,'B',-11,4)+ko(C,'C',11,4)+ko(D,'D',-11,-6)+ko(E_,'E',11,-6)+tx(cen((A,D,E_))[0],cen((A,D,E_))[1]+7,'18 m²')+lb(A,D,'6 m',KOY,-14)+lb(D,B,'4 m',KOY,-15)),'Buna göre yeşil parçanın alanı kaç metrekaredir?',['20','24','30','32','50'],'D','Oran 6/10 = 3/5, alan oranı 9/25. Tamamı 50, yeşil 50 − 18 = 32.')
# 18 cubuk
A,B,C=tri(6,9,12,11.5,90,-40)
s('6, 9 ve 12 cm\'lik çubuklarla bir üçgen yapılıyor. Buna benzer ikinci üçgenin kenarlarından biri 18 cm\'lik çubuktur.',svg(20,-108,300,124,ln(A,B,TU,6)+ln(A,C,'#127a45',6)+ln(B,C,'#3b7fb5',6)+lb(A,B,'6 cm',KOY,-17)+lb(A,C,'9 cm',KOY,16)+lb(B,C,'12 cm',KOY,-13)+ln((56,0),(56+207,0),'#8a5a33',6)+tx(290,0,'18 cm')),'Buna göre ikinci üçgenin çevresi en az kaç santimetredir?',['36','40,5','45','54','81'],'B','En küçük çevre için 18, en uzun kenar 12\'ye karşılık gelir: 27 · 18/12 = 40,5.')
# 19 merdiven kutu
u=.98;w=100
s('Duvara dayanan merdiven, bir ayrıtı 60 cm olan küp kutunun köşesine değmektedir.',svg(30,-160,250,190,yer(92,250)+rc(88,-156,12,156,'#d9d4cc','#8a8178')+rc(100,-60*u,60*u,60*u,'#e9c79d','#8a5a33')+ln((100+100*u,0),(100,-150*u),TU,5)+dim((78,0),(78,-150*u),'x',12)+dim((100,12),(100+60*u,12),'60 cm',-11)+dim((100+60*u,12),(100+100*u,12),'40 cm',-11)),'Buna göre merdivenin duvara değdiği yer yerden kaç santimetre yüksektir?',['90','120','135','150','160'],'D','40/100 = 60/x → x = 150.')
# 20 daralan merdiven
u=1.7;o='';yy=[-124+i*31 for i in range(5)];ge=[40,45,50,55,60];cx=140
o+=''.join(ln((cx+g*30.0*u*(136/124*.0+1) if 0 else cx+g*(ge[0]/2-1.6)*u,yy[0]-10),(cx+g*(ge[4]/2+1.6)*u,yy[4]+10),AH,6) for g in(-1,1))
o+=''.join(ln((cx-ge[i]/2*u+2,yy[i]),(cx+ge[i]/2*u-2,yy[i]),TU if i!=1 else '#3b7fb5',5) for i in range(5))
s('Merdivenin 5 basamağı birbirine paralel ve eşit aralıklıdır. En üst basamak 40 cm, en alt basamak 60 cm\'dir.',svg(40,-140,210,156,o+tx(cx+66,yy[0],'40 cm')+tx(cx+56,yy[1],'x')+tx(cx+82,yy[4],'60 cm')),'Buna göre üstten ikinci basamağın uzunluğu x kaç santimetredir?',['42','44','45','46','50'],'C','40\'tan 60\'a 4 eşit artış var: 20/4 = 5 → x = 45.')
# 21 vitray
u=12.6;A,B=(110,-10*u),(110+4*u,-10*u);D,C=(96,0),(96+6*u,0);K=ara(A,C,.4);assert math.dist(K,ara(B,D,.4))<1e-6
s('Vitray pencerede AB ∥ DC\'dir. |AB| = 4 m, |DC| = 6 m ve AOB üçgeninin alanı 8 m²\'dir.',svg(40,-156,190,184,cok([A,B,K],'#fff')+cok([B,C,K],'#cfe6f7')+cok([C,D,K],'#fde0c2')+cok([D,A,K],'#d9efe0')+ko(A,'A',-11,-4)+ko(B,'B',11,-4)+ko(C,'C',11,4)+ko(D,'D',-11,4)+ko(K,'O',14,0)+tx((A[0]+B[0])/2-1,A[1]+14,'8 m²',KOY,10)+dm(A,B,'4 m',8,11)+dim((D[0],11),(C[0],11),'6 m',-10)),'Buna göre pencerenin tamamı kaç metrekaredir?',['26','36','44','48','50'],'E','DOC = 8 · 9/4 = 18. |AO| : |OC| = 2 : 3 → yan üçgenler 12\'şer. Toplam 8 + 18 + 12 + 12 = 50.')
# 22 duvarda golge
u=22;tx0=150;dv=tx0+6*u
def agc(x,h):return rc(x-3,-h*.3,6,h*.3,'#8a5a33')+''.join(cok([(x,-h*(1-p)),(x-w,-h*(1-q)),(x+w,-h*(1-q))],YS,'#127a45',.8) for p,q,w in((0,.42,11),(.2,.62,15),(.42,.8,19)))
s('Aynı anda 1 m\'lik çubuğun gölgesi 1,5 m\'dir. Ağacın gölgesinin 6 m\'si yerde, 1 m\'si duvardadır.',svg(0,-122,342,150,yer(30,310)+rc(dv,-56,12,56,'#e6d3bd','#8a5a33')+agc(tx0,5*u)+ln((tx0,0),(dv,0),'#444',5)+ln((dv,0),(dv,-u),'#444',5)+ln((tx0,-5*u),(dv,-u),'#e0a100',1.8,'5 4')+ln((52,0),(52,-u),TU,4)+ln((52,0),(52+1.5*u,0),'#444',5)+ln((52,-u),(52+1.5*u,0),'#e0a100',1.6,'4 3')+tx(35,-u/2-1,'1 m')+tx(52+.75*u,13,'1,5 m')+dim((tx0,12),(dv,12),'6 m',-11)+dim((dv+20,0),(dv+20,-u),'1 m',-17)),'Buna göre ağacın boyu kaç metredir?',['4','4,5','5','5,5','6'],'C','Duvarın 1 m\'sini ayır: kalan h/6 = 1/1,5 → h = 4. Ağaç 4 + 1 = 5 m.')
# 23 drone
def dr(x,y):return ln((x-13,y),(x+13,y),'#333',3)+''.join(ln((x+g*13-7,y-5),(x+g*13+7,y-5),'#3b7fb5',2.4)+ln((x+g*13,y),(x+g*13,y-5),'#333',2) for g in(-1,1))+rc(x-5,y-3,10,7,'#555',rx=2)
u=.88
def ko_(x,h,g):return cok([(x,-h*u+4),(x-g/2*u,0),(x+g/2*u,0)],'#fff6d6','#e0a100',1.4)+dr(x,-h*u)
s('Drone kamerasının görüş açısı sabittir. 60 m yükseklikteyken yerde 40 m genişliğinde bir alan görüyor.',svg(10,-144,310,174,yer(40,300)+ko_(110,60,40)+ko_(222,150,100)+dim((222-44,12),(222+44,12),'100 m',-11)+dim((110-17.6,12),(110+17.6,12),'40 m',-11)+dim((80,0),(80,-60*u),'60 m',22)),'Drone kaç metre daha yükselirse 100 m genişliğinde bir alan görür?',['90','100','120','140','150'],'A','60/h = 40/100 → h = 150. Yükselme 150 − 60 = 90.')
# 24 kareli
u=22;X=lambda a,b:(80+a*u,-b*u)
A,B,C,D=X(2,5),X(4,5),X(1,0),X(4,0);K=X(2.8,3);assert math.dist(K,ara(A,D,.4))<1e-6 and math.dist(K,ara(B,C,.4))<1e-6
s('Kareli zeminde her karenin kenarı 1 birimdir. [AD] ile [BC], K noktasında kesişiyor.',svg(50,-130,200,150,''.join(ln(X(i,0),X(i,5),'#d8d2ca',1) for i in range(6))+''.join(ln(X(0,i),X(5,i),'#d8d2ca',1) for i in range(6))+ln(A,B,'#3b7fb5',3)+ln(C,D,'#3b7fb5',3)+ln(A,D,TU,2.6)+ln(B,C,TU,2.6)+nk(A,B,C,D,K)+ko(A,'A',0,-12)+ko(B,'B',0,-12)+ko(C,'C',0,12)+ko(D,'D',0,12)+f'<rect x="{K[0]+7:.1f}" y="{K[1]-7:.1f}" width="13" height="14" fill="#fff"/>'+ko(K,'K',13.5,0)),'Buna göre K noktasının CD kenarına uzaklığı kaç birimdir?',['1','1,5','2','2,5','3'],'E','|AB| : |CD| = 2 : 3 ve toplam yükseklik 5 → uzaklık 5 · 3/5 = 3.')
# 25 olcek
def trl(x,u):return [(x+.6*u,-3*u),(x,0),(x+2*u,0)]
a,b=trl(52,24),trl(180,42)
s('Haritada bir kenarı 2 cm ve alanı 3 cm² olan üçgen tarlanın bu kenarı gerçekte 100 m\'dir.',svg(20,-134,280,178,cok(a,'#fde0c2',TU)+cok(b,'#d9efe0','#127a45')+dim((52,11),(100,11),'2 cm',-10)+dim((180,11),(264,11),'100 m',-10)+tx(76,33+0,'Harita',GR,10)*1+tx(222,33,'Gerçek',GR,10)),'Buna göre tarlanın gerçek alanı kaç metrekaredir?',['150','750','1500','7500','15 000'],'D','1 cm = 50 m → 1 cm² = 2500 m². 3 · 2500 = 7500.')
# 26 cerceve
C,A,B=tri(6,9,9,17.5,62,0);D=ara(A,B,4/9);assert abs(math.dist(C,D)/17.5-6)<1e-9
s('Metal çerçevede |AC| = |CD| = 6, |AD| = 4 ve |DB| = 5 birimdir.',svg(20,-118,240,164,ln(A,C,Y,4)+ln(C,B,'#3b7fb5',4)+ln(A,B,Y,4)+ln(C,D,TU,4)+ko(C,'C',0,-12)+ko(A,'A',-12,3)+ko(B,'B',12,3)+ko(D,'D',0,13)+lb(A,C,'6',KOY,12)+lb(C,D,'6',KOY,11)+dim((A[0],27),(D[0],27),'4',-11)+dim((D[0],27),(B[0],27),'5',-11)+lb(C,B,'x',KOY,12)),'Buna göre |BC| = x kaç birimdir?',['8','9','10','12','13,5'],'B','A ortak, 4/6 = 6/9 → ACD ~ ABC (K.A.K.). 6/x = 2/3 → x = 9.')
# 27 yuruyen
u=13;L=(52,-8*u);p=[52+6*u,52+12*u]
s('8 m yüksekliğindeki sokak lambasından uzaklaşan 2 m boyundaki kişi, 6 m daha yürüyor.',svg(0,-122,300,152,yer(20,290)+ln((52,0),L,'#555',4)+f'<circle cx="52" cy="{L[1]}" r="7" fill="#ffd34d" stroke="#b88700" stroke-width="1.4"/>'+''.join(ln(L,(x+(x-52)/3,0),'#e0a100',1.5,'5 4')+ln((x,0),(x+(x-52)/3,0),'#444',5)+insan(x,2*u,c_) for x,c_ in zip(p,(TU,'#127a7a')))+dim((36,0),(36,L[1]),'8 m',18)+dim((p[0],13),(p[1],13),'6 m',-11)+tx(p[0]-17,-13,'2 m')),'Buna göre kişinin gölgesi kaç metre uzar?',['2','2,5','3','4','6'],'A','Gölge g, uzaklık d: g/(d + g) = 2/8 → g = d/3. d 6 artarsa g 2 artar.')
# 28 bilardo
u=1.45;A,B=(62,-40*u),(62+150*u,-60*u);P=(62+60*u,0);cc,dd=(62,0),(B[0],0)
s('A\'daki bilardo topu bandın P noktasına çarpıp B\'ye gidiyor. İşaretli açılar eşittir.',svg(0,-104,340,156,rc(50,0,245,8,AH)+arc(P,A,cc,17,CC)+arc(P,B,dd,17,CC)+ln(A,P,TU,2.2)+ln(P,B,TU,2.2)+ln(A,cc,GR,1.6,'4 4')+ln(B,dd,GR,1.6,'4 4')+f'<circle cx="{A[0]}" cy="{A[1]}" r="6" fill="#d02a2a"/><circle cx="{B[0]}" cy="{B[1]}" r="6" fill="#3b7fb5"/>'+nk(P)+ko(A,'A',0,-14)+ko(B,'B',0,-14)+ko(cc,'C',0,18)+ko(dd,'D',0,18)+da(cc,A,P)+da(dd,B,P)+ko(P,'P',0,-24)+dim((50,-3),(50,-40*u),'40 cm',23)*0+tx(38,-20*u-4,'40 cm')+tx(B[0]+24,-30*u,'60 cm')+dim((62,33),(B[0],33),'150 cm',-11)),'Buna göre |CP| kaç santimetredir?',['50','60','70','75','90'],'B','|CP| : |PD| = 40 : 60 = 2 : 3 → 150 · 2/5 = 60.')
# 29 ucgen katlama
u=9.3;A,B,C=(150-1*u,-12*u),(150-6*u,0),(150+6*u,0);D,E_=ara(A,B,2/3),ara(A,C,2/3);A2=(A[0],D[1]+8*u);assert abs(A2[1]-4*u)<1e-6
p,q=ara(D,A2,.5),ara(E_,A2,.5);assert abs((q[0]-p[0])/u-4)<1e-6
s('ABC üçgeni, BC\'ye paralel DE boyunca katlandığında A köşesi A′ noktasına geliyor. |AD| = 2 · |DB| ve ABC\'nin alanı 72 cm²\'dir.',svg(60,-128,180,184,cok([D,B,C,E_],'#fff')+ln(A,D,GR,1.5,'5 4')+ln(A,E_,GR,1.5,'5 4')+cok([D,E_,q,p],'#fdeedd',TU,2)+cok([p,q,A2],'#f29a4a',TU,2)+ln(B,C,Y,2.2)+ko(A,'A',0,-12)+ko(B,'B',-11,4)+ko(C,'C',11,4)+ko(D,'D',-12,-3)+ko(E_,'E',12,-3)+ko(A2,'A′',0,12)),'Buna göre BC\'nin altında kalan turuncu üçgenin alanı kaç santimetrekaredir?',['8','9','12','16','18'],'A','Yükseklik 3h olsun: katlanan 2h, BC altında kalan 2h − h = h. Oran 1/3 → 72/9 = 8.')
# 30 bahce
u=13.4;X=lambda a,b:(70+a*u,-b*u);A,B,C,D,E_=X(0,0),X(15,0),X(15,8),X(0,8),X(15,4);K=ara(B,D,1/3);assert math.dist(K,ara(A,E_,2/3))<1e-6
s('Dikdörtgen bahçede E, BC kenarının orta noktasıdır. AE ve BD yolları K\'de kesişiyor. Bahçenin alanı 120 m²\'dir.',svg(40,-126,265,142,cok([A,B,C,D],'#eaf5e2','#127a45')+cok([B,E_,K],'#f29a4a',TU,1.6)+ln(A,E_,AH,3)+ln(B,D,AH,3)+ko(A,'A',-11,4)+ko(B,'B',11,4)+ko(C,'C',11,-4)+ko(D,'D',-11,-4)+ko(E_,'E',13,0)+f'<rect x="{K[0]-7:.1f}" y="{K[1]-23:.1f}" width="14" height="14" rx="3" fill="#fff"/>'+ko(K,'K',0,-16)+''.join(ln((B[0]-4,-t*u),(B[0]+4,-t*u),Y,1.8) for t in(2,6))),'Buna göre turuncu bölgenin alanı kaç metrekaredir?',['10','12','15','20','30'],'A','BEK ~ DAK, oran 1/2 → |EK| : |KA| = 1 : 2. ABE = 30, BEK = 30/3 = 10.')
ilk=[('C','Tüm taban x + 2: 1,5/6 = 2/(x + 2) → x = 6.'),('D','1,6/x = 2/10 → x = 8.'),('B','|AB| = 150: 60/150 = x/100 → x = 40.'),('E','ABC ~ EDC: x/8 = 30/10 → x = 24.')]
ANA=ilk+[(z[4],z[5]) for z in S];assert len(ANA)==30
sor='<div style="break-after:column"></div>'.join(P1[0])+''.join(('<div style="break-after:column"></div>' if i+5 in(20,22,25,27,29) else '')+soru(i+5,*z[:4]) for i,z in enumerate(S))
tb='<table class="anahtar">'+''.join('<tr>'+''.join(f'<th>{i+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{ANA[i+j][0]}</td>' for j in range(10))+'</tr>' for i in(0,10,20))+'</table>'
cz='<div class="cozumler">'+''.join(f'<div class="cozum"><b>{i+1}.</b> {t}</div>' for i,(k,t) in enumerate(ANA))+'</div>'
i=T_.index('<div class="sorular">')
T_=T_[:i]+f'<div class="sorular">{sor}</div><div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tb}<div class="bolum">KISA ÇÖZÜMLER</div>{cz}</body></html>'
T_=T_.replace('.sorular{height:690px}','.anahtar{width:calc(100% - 2px)!important}').replace('padding-bottom:16px','padding-bottom:14px').replace('margin:6px auto 8px','margin:4px auto 6px')
open(d+'/test.html','w',encoding='utf-8').write(T_)
from collections import Counter;print(Counter(k for k,_ in ANA))
