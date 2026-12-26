from lp import *
E=Lgs(1,'','#0E9FB5',3)
Ls=216; mk=lambda s:[m for m in range(0,Ls+1,s)]; X=lambda m:40+m*2.2
def ser(y,st,c,f): return rc(X(0),y,Ls*2.2,34,f,c,2,3)+''.join(ln(X(m),y+3,X(m),y+31,c,2.4) for m in mk(st))
f=ser(8,12,M,'rgba(30,63,216,.07)')+dim(X(0),52,X(12),52,'12 cm',44,5)+ser(74,18,T,'rgba(255,138,31,.10)')+dim(X(0),118,X(18),118,'18 cm',50,5)+tx(X(216)+8,30,'1. şerit',13,M,'start')+tx(X(216)+8,96,'2. şerit',13,G,'start')+dim(X(0),146,X(216),146,'216 cm',0,19)
n=len(set(mk(12))|set(mk(18)))
E.p('Çarpanlar ve Katlar','Uzunlukları 216 cm olan iki saydam şeridin birine 12 cm, diğerine 18 cm aralıklarla çizgiler çizilmiştir. Her iki şeridin başında ve sonunda da birer çizgi vardır. Şeritler, uçları çakışacak şekilde üst üste konuyor.','Üst üste duran şeritlere bakıldığında kaç farklı yerde çizgi görülür?',[13,19,25,32],n,'1. şeritte 216/12 + 1 = 19, 2. şeritte 216/18 + 1 = 13 çizgi. EKOK(12, 18) = 36 olduğundan 216/36 + 1 = 7 çizgi çakışır: 19 + 13 − 7 = 25.',S(600,172,f))
# 2 fotograf
def foto(x,y,w,h): return rc(x,y,w,h,'#cfe6ff',L,2)+pg([(x,y+h),(x+w*.32,y+h*.45),(x+w*.55,y+h*.75),(x+w*.75,y+h*.5),(x+w,y+h)],'#1FA463','#1FA463',0)+ci(x+w*.78,y+h*.24,h*.11,'#ffd84d','#e0a800',1)+rc(x,y,w,h,'none',L,2)
f=foto(20,14,216,162)+arrow(250,95,296,95)+foto(312,54,108,81)+arrow(434,95,476,95)+foto(490,74.5,54,40.5)+tx(128,200,'2¹² × 2¹⁰ piksel',14)+tx(366,158,'2¹¹ × 2⁹ piksel',14)+tx(517,138,'2¹⁰ × 2⁸',13)+tx(562,100,'…',22)
k=0; b=2**12*2**10*2**2
while b>2**14: b//=4; k+=1
assert b==2**14
E.p('Üslü İfadeler','Bir programda “küçült” tuşuna her basıldığında fotoğrafın enindeki ve boyundaki piksel sayıları yarıya iniyor. Fotoğrafın dosya boyutu, toplam piksel sayısının 2² katı kadar bayttır.','Eni 2¹², boyu 2¹⁰ piksel olan fotoğrafın dosya boyutunun 2¹⁴ bayta inmesi için tuşa kaç kez basılmalıdır?',[5,6,10,12],k,'Başlangıç boyutu 2¹² · 2¹⁰ · 2² = 2²⁴ bayt. Her basışta boyut 2² = 4’te birine iner: 2²⁴ ÷ 2¹⁰ = 2¹⁴ → 5 kez.',S(590,212,f))
# 3 masa
c=(170,108); a_,o_=66,88
f=rc(c[0]-o_,c[1]-o_,2*o_,2*o_,'#ffe9d2',T,2.4)+''.join(ln(c[0]-o_,c[1]-o_+i*22,c[0]+o_,c[1]-o_+i*22,'#ffd3a3',5) for i in range(1,8))+rc(c[0]-a_,c[1]-a_,2*a_,2*a_,'none',L,2.6)+f'<rect x="{c[0]-a_}" y="{c[1]-a_}" width="{2*a_}" height="{2*a_}" fill="none" stroke="{L}" stroke-width="2.6" stroke-dasharray="7 5"/>'+dim(c[0]+a_,c[1]+o_+14,c[0]+o_,c[1]+o_+14,'√2 dm',44,5)
f=f.replace(rc(c[0]-a_,c[1]-a_,2*a_,2*a_,'none',L,2.6),'')+ln(300,60,276,60,T,2)+tx(306,65,'örtü: 128 dm²',14,G,'start')+ln(300,108,c[0]+a_,108,L,1.4)+tx(306,113,'masanın kenarı',14,L,'start')
E.p('Kareköklü İfadeler','Kare biçimindeki bir masanın üzerine, alanı 128 dm² olan kare biçiminde bir örtü seriliyor. Üstten görünüşte, örtü masanın her kenarından √2 dm taşmaktadır.','Masanın üst yüzünün alanı kaç desimetrekaredir?',[32,50,64,72],round((math.sqrt(128)-2*math.sqrt(2))**2),'Örtünün kenarı √128 = 8√2 dm. Masanın kenarı 8√2 − 2√2 = 6√2 dm, alanı 36 · 2 = 72 dm².',S(440,226,f))
# 4 pencere
on={(0,1),(0,4),(1,0),(1,2),(2,3),(3,1),(3,2),(3,4)}; tot=20; x=[x for x in range(0,13) if F(len(on)+x,tot)==F(3,5)][0]
f=rc(150,6,300,212,'#00525F',L,2.4,4)+''.join(rc(166+j*56,18+i*49,44,36,'#ffd84d' if (i,j) in on else '#9cc3ca','#00363F',2,3) for i in range(4) for j in range(5))+ground(110,490,219)+rc(480,60,20,16,'#ffd84d',L,2,3)+tx(508,73,'ışık açık',13,'#222','start')+rc(480,92,20,16,'#9cc3ca',L,2,3)+tx(508,105,'ışık kapalı',13,'#222','start')
E.p('Olasılık','Şekilde bir apartmanın 20 dairesinin pencereleri gösterilmiştir. Bu dairelerden biri rastgele seçilecektir.','Seçilen dairenin ışığının açık olma olasılığının 3/5 olması için kapalı ışıklardan kaç tanesi daha açılmalıdır?',[2,4,6,12],x,f'Şu an {len(on)} dairenin ışığı açık. 20 · 3/5 = 12 olmalı: 12 − {len(on)} = {x}.',S(600,230,f))
# 5
ad=['çay','kahve','limonata','ayran']; v=[40,30,20,30]
a1=F(v[2],sum(v))*360; a2=F(v[2]+30,sum(v)+30)*360
E.k('Veri Analizi','Bir kafede cumartesi günü satılan içeceklerin sayısı grafikte verilmiştir. Pazar günü limonata satışı 30 artmış, diğer içeceklerin satışı değişmemiştir.','Her iki gün için birer daire grafiği çizilirse limonatayı gösteren dilimin merkez açısı pazar günü kaç derece artmış olur?',int(a2-a1),[30,45,90,120,20],f'Cumartesi 20/120 · 360° = 60°, pazar 50/150 · 360° = 120°. Artış 60°.',bars(ad,v,45,'satış (adet)',400,190,ticks=[10,20,30,40]))
# 6
a,b=20,15; assert a+b==35 and a*a-b*b==175
f=rc(70,20,200,150,'#e6eaff',M)+rc(70,20,150,150,'#daf0dd',Y)
f=rc(80,14,160,160,A,M,2.4)+rc(240,54,120,120,TA,T,2.4)+tx(160,100,'büyük parsel',14)+tx(300,120,'küçük parsel',14,G)+rc(50,176,340,20,'#d9dde0','#d9dde0',0)+ln(60,186,380,186,'#fff',2.5,'14 10')+dim(80,212,360,212,'35 m',0,19)
E.k('Cebirsel İfadeler ve Özdeşlikler','Kare biçimindeki iki parsel, bir yolun kenarında şekildeki gibi yan yanadır. Parsellerin yola bakan kenarlarının uzunlukları toplamı 35 m’dir. Büyük parselin alanı küçük parselin alanından 175 m² fazladır.','Büyük parselin bir kenarı kaç metredir?',a,[15,18,25,30,16],'a + b = 35 ve a² − b² = (a − b)(a + b) = 175 olduğundan a − b = 5. Buradan a = 20 m.',S(440,240,f))
# 7
t=110; o=math.lcm(8,12); w=o-t%o
def pano(x,ad,c,s): return rc(x,8,190,84,'#10343B','#10343B',2,8)+rc(x+10,18,170,24,c,c,0,4)+tx(x+95,35,ad,13.5,'#fff')+tx(x+95,72,s,14,'#ffd84d')
f=pano(20,'KIRMIZI HAT','#d93a3a','8 dakikada bir')+pano(230,'YEŞİL HAT','#1FA463','12 dakikada bir')+rc(450,18,110,64,'#fff',L,2.4,8)+tx(505,59,'08.50',26)
E.k('Çarpanlar ve Katlar','Bir aktarma istasyonuna iki hattın trenleri şekildeki panolarda yazan aralıklarla geliyor. İki hattın trenleri saat 07.00’de istasyona aynı anda gelmiştir. Deniz istasyona saat 08.50’de varıyor.','Deniz, iki trenin yeniden aynı anda gelmesi için kaç dakika beklemelidir?',w,[6,8,12,14,22],'EKOK(8, 12) = 24. 07.00’den sonra trenler 24 dakikada bir birlikte gelir: … 08.36, 09.00. Deniz 10 dakika bekler.',S(580,100,f))
# 8
n=F(36,1000)/F(2,10000); assert n==180
f=''.join(rc(150,150-i*9,180,9,'#ffe0bf' if i%2 else '#ffc27a',T,1) for i in range(12))+rc(110,159,260,10,'#cfd8da',L,2)+pg([(300,14),(330,14),(330,30),(319,46),(311,46),(300,30)],'#7a9da5')+dim(350,159,350,51,'3,6 cm',34,5)+tx(420,30,'yazıcı ucu',13,'#222','start')+ln(414,26,336,24,'#888',1.4)
E.k('Üslü İfadeler','Üç boyutlu bir yazıcı, cisimleri her biri 2 · 10⁻⁴ metre kalınlığında katmanları üst üste ekleyerek oluşturuyor. Bu yazıcıyla 3,6 cm yüksekliğinde bir parça basılacaktır.','Bu parça için gereken katman sayısının bilimsel gösterimi aşağıdakilerden hangisidir?','1,8·10²',['1,8·10¹','1,8·10³','7,2·10²','7,2·10¹','1,8·10⁴'],'3,6 cm = 3,6 · 10⁻² m. Katman sayısı (3,6 · 10⁻²) ÷ (2 · 10⁻⁴) = 1,8 · 10².',S(520,180,f))
# 9
raf=[('A',74),('B',78),('C',85),('D',95)]; kut={'6√2':72,'5√3':75,'4√5':80,'3√10':90}
ok=[p for p in permutations(kut) if all(kut[k]<r for k,(_,r) in zip(p,raf))]; assert len(ok)==1 and ok[0][2]=='4√5'
f=''
y=6
for n_,r in raf[::-1]:
    h=28+ (r-74)*.45; f+=rc(60,y,170,h,'#fff',W1,4)+tx(80,y+h/2+5,n_,15)+tx(160,y+h/2+5,f'√{r} dm',14,G); y+=h
for i,k_ in enumerate(['4√5','6√2','3√10','5√3']): 
    x=300+(i%2)*120; yy=16+(i//2)*70; f+=rc(x,yy,98,50,'#ffe9d2',T,2,3)+ln(x+49,yy,x+49,yy+12,T,2)+tx(x+49,yy+34,k_+' dm',14)
E.k('Kareköklü İfadeler','Bir dolabın A, B, C ve D raflarının iç yükseklikleri ile dört kutunun yükseklikleri şekilde verilmiştir. Her rafa bir kutu konacak ve her kutu, kendisinden daha yüksek bir rafa yerleştirilecektir.','Buna göre C rafına yüksekliği kaç desimetre olan kutu konmalıdır?','4√5',['5√3','6√2','3√10'],'Kutular √80, √72, √90, √75 dm. √90 yalnız D’ye sığar; √80 kalan raflardan yalnız C’ye sığar. C rafına 4√5 dm’lik kutu konur.',S(540,max(y+6,150),f),fix=False)
# 10
we={d for d in range(1,31) if (d-1)%7 in(0,1)}; pr=[d for d in range(2,31) if all(d%k for k in range(2,d))]; g=[d for d in pr if d not in we]
gun=['Pzt','Sal','Çar','Per','Cum','Cmt','Paz']; f=rc(100,6,364,30,L,L,2,6)+tx(282,27,'KASIM',15,'#fff')
for j,d in enumerate(gun): f+=tx(126+52*j,56,d,13,G if j>4 else L)
for d in range(1,10):
    p=d+4; f+=rc(104+52*(p%7),66+34*(p//7),44,28,TA if p%7>4 else A,'#c9d0ea',1,4)+tx(126+52*(p%7),85+34*(p//7),d,14)
for p in list(range(5))+list(range(14,21)): f+=rc(104+52*(p%7),66+34*(p//7),44,28,'#fff','#c9d0ea',1,4)+(tx(126+52*(p%7),85+34*(p//7),'…',14) if p>13 else '')
E.k('Olasılık','30 gün süren kasım ayının takviminden bir bölüm şekilde verilmiştir. Bu ayın günlerinden biri rastgele seçiliyor.','Seçilen günün hem tarihinin bir asal sayı olma hem de hafta içine denk gelme olasılığı kaçtır?',fr(F(len(g),30).numerator,F(len(g),30).denominator),[fr(1,3),fr(1,5),fr(3,10),fr(4,15),fr(1,6)],f'30’a kadar 10 asal sayı var: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29. Bunlardan 2, 23 ve 29 hafta sonuna gelir. Geriye {len(g)} gün kalır: {len(g)}/30.',S(560,170,f))
# 11
s=[(a,72//a) for a in range(6,73) if 72%a==0 and 72//a>5]
f=rc(150,8,280,24,'#ffe0bf',T,2,4)+tx(290,25,'SAHNE',13,G)+''.join(rc(150+j*15.8,46+i*22,11,14,A,M,1.4,2) for i in range(4) for j in range(18))
E.k('Çarpanlar ve Katlar','72 sandalye, her sırada eşit sayıda sandalye olacak şekilde dizilecektir. Şekildeki dizilişte 4 sıra vardır ve her sırada 18 sandalye bulunur. Salon görevlisi hem sıra sayısının hem de bir sıradaki sandalye sayısının 5’ten fazla olmasını istiyor.','Sandalyeler bu koşula uygun kaç farklı biçimde dizilebilir?',len(s),[2,3,5,6,8],'72’nin 5’ten büyük çarpanlarıyla: 6 × 12, 12 × 6, 8 × 9, 9 × 8. Toplam 4 diziliş.',S(580,140,f))
# 12
n=[n for n in range(1,11) if F(2)**(n-2)==F(2)**(10-n)][0]
def yig(x,w,k,y=80): return ''.join(rc(x,y-9*(i+1),w,9,'#ffe0bf' if i%2 else '#ffc27a',T,1.2) for i in range(k))
f=yig(10,256,1)+arrow(278,75,306,75)+yig(318,128,2)+arrow(456,75,484,75)+yig(496,64,4)+tx(138,104,'1. şerit: 2¹⁰ mm',13.5)+tx(382,104,'1 kesim',13.5)+tx(528,104,'2 kesim',13.5)
E.k('Üslü İfadeler','2¹⁰ mm uzunluğunda ve 2⁻² mm kalınlığında bir kâğıt şerit tam ortasından kesilip parçalar üst üste konuyor. Sonra bu deste yine ortasından kesilip parçalar üst üste konuyor ve işlem böyle sürüyor.','Kaçıncı kesimden sonra destenin yüksekliği ile uzunluğu eşit olur?',n,[4,5,7,8,3],'n kesim sonra yükseklik 2ⁿ · 2⁻², uzunluk 2¹⁰⁻ⁿ olur. n − 2 = 10 − n → n = 6.',S(590,114,f).replace('1. şerit: ',''))
# 13
f=rc(120,8,240,200,'#f3e6d2',W1,5)+rc(126,14,40,40,'#cfe6ff',L,1.8)+rc(166,14,40,40,'#cfe6ff',L,1.8)+rc(126,54,40,40,'#cfe6ff',L,1.8)+dim(120,226,360,226,'√72 dm',0,19)+dim(378,8,378,208,'√50 dm',38,5)+tx(236,40,'…',20)+tx(146,122,'⋮',20)
f=f.replace('240,200','240.0,200.0')
E.k('Kareköklü İfadeler','Kenar uzunlukları √72 dm ve √50 dm olan dikdörtgen biçimindeki bir pano, bir kenarı √2 dm olan kare fotoğraflarla boşluk kalmadan ve fotoğraflar üst üste gelmeden kaplanacaktır.','Bu iş için kaç fotoğraf gerekir?',6*5,[11,25,36,60,20],'√72 = 6√2 ve √50 = 5√2 olduğundan uzun kenara 6, kısa kenara 5 fotoğraf sığar: 6 · 5 = 30.',S(470,250,f))
# 14
import sympy as sp
x=sp.symbols('x'); assert sp.expand((2*x+7-4)**2)==4*x**2+12*x+9
f=rc(60,10,180,180,'#ffe9d2',T,2.2)+''.join(rc(a,b,34,34,'#fff',T,1.8) for a in(60,206) for b in(10,156))+''.join(kesik(94,44,112,112) for _ in range(1))+dim(60,208,240,208,'2x + 7',0,19)+dim(44,10,44,44,'2',-12,5)
f+=arrow(262,100,306,100)+pg([(330,150),(470,150),(500,110),(360,110)],'#fff3e3',T)+pg([(330,150),(470,150),(470,120),(330,120)],'#ffc27a',T)+pg([(470,150),(500,110),(500,80),(470,120)],'#ffb35c',T)+pg([(330,120),(360,80),(360,110),(341,136)],'#ffd3a3',T,1.4)+pg([(360,80),(500,80),(470,120),(330,120)],'none',T)
E.k('Cebirsel İfadeler ve Özdeşlikler','Bir kenarı (2x + 7) cm olan kare biçimindeki kartonun köşelerinden, bir kenarı 2 cm olan kareler kesiliyor. Kalan parça kesik çizgilerden katlanarak üstü açık bir kutu yapılıyor.','Kutunun tabanının alanını santimetrekare cinsinden veren cebirsel ifade aşağıdakilerden hangisidir?','4x² + 12x + 9',['4x² + 9','4x² + 20x + 25','4x² + 28x + 33'],'Taban bir kenarı 2x + 7 − 4 = 2x + 3 olan karedir: (2x + 3)² = 4x² + 12x + 9.',S(530,236,f))
# 15
g=math.gcd(60,84); u=60//g*4+84//g*6
def kol(x,s1,s2,c): return rc(x,34,150,80,'#e8cfa6',W1,2.4)+pg([(x,34),(x+22,14),(x+172,14),(x+150,34)],'#f3e0c0',W1)+pg([(x+150,34),(x+172,14),(x+172,94),(x+150,114)],'#d9b98c',W1)+tx(x+75,70,s1,15)+tx(x+75,94,s2,13,G)
f=kol(60,'60 silgi','tanesi 4 TL',T)+kol(310,'84 kalem','tanesi 6 TL',M)
E.k('Çarpanlar ve Katlar','Bir kırtasiyeci şekildeki silgi ve kalemlerin tamamını kullanarak birbirinin aynısı olan hediye paketleri hazırlayacaktır. Paket sayısının olabildiğince çok olmasını istiyor. Her paketin fiyatı, içindeki ürünlerin fiyatları toplamı kadardır.','Bir paketin fiyatı kaç TL olur?',u,[31,52,58,72,124],f'EBOB(60, 84) = 12 paket. Her pakette 5 silgi ve 7 kalem olur: 5 · 4 + 7 · 6 = {u} TL.',S(560,124,f))
# 16
k=[k for k in range(20) if F(2)**12/4**k<1][0]
f=ci(60,70,24,'#ffd84d','#e0a800',2)+''.join(ln(60+34*math.cos(t*math.pi/4),70+34*math.sin(t*math.pi/4),60+44*math.cos(t*math.pi/4),70+44*math.sin(t*math.pi/4),'#e0a800',3) for t in range(8))
f+=tx(178,60,'2¹² lüks',14)+arrow(122,72,232,72,'#e0a800',5)+rc(240,20,12,104,'rgba(30,63,216,.25)',M)+tx(246,146,'1. kat',13)+arrow(262,72,352,72,'#e0a800',3.6)+tx(306,60,'2¹⁰ lüks',14)+rc(360,20,12,104,'rgba(30,63,216,.25)',M)+tx(366,146,'2. kat',13)+arrow(382,72,462,72,'#e0a800',2.2)+tx(422,60,'2⁸ lüks',14)+tx(488,78,'…',22)
E.k('Üslü İfadeler','Bir pencere filminin her katı, üzerine gelen ışığın dörtte birini geçiriyor. Filmin katlarından geçen ışık miktarı şekilde gösterilmiştir.','Geçen ışığın 1 lüksten az olması için en az kaç kat film gerekir?',k,[5,6,8,12,13],'n kat filmden 2¹²⁻²ⁿ lüks ışık geçer. 6 katta 2⁰ = 1 lüks olur; 1 lüksten az olması için en az 7 kat gerekir.',S(520,156,f))
# 17
e_=[4,6,5,8,7]; c_=[6,6,2,7,8]; gn=['pzt','sal','çar','per','cum']
assert sum(e_)==30 and [i for i in range(5) if e_[i]==c_[i]]==[1] and max(range(5),key=lambda i:abs(e_[i]-c_[i]))==2 and max(range(1,5),key=lambda i:c_[i]-c_[i-1])==3
b0,X,Yy=graf(60,190,360,150,5,9,'gün','adım (bin)',(),range(1,9))
b0=b0.replace('>0<','><'); f=''.join(ln(60,Yy(i),410,Yy(i),'#d5dbf0',1) for i in range(1,9))+b0
for nm,v_,c,dsh in(('Ece',e_,M,''),('Can',c_,T,'7 4')):
    P=[(X(i+.5),Yy(t)) for i,t in enumerate(v_)]; f+=''.join(ln(*P[i],*P[i+1],c,3,dsh) for i in range(4))+''.join(ci(*p,4.5,c,c) for p in P)
f+=''.join(tx(X(i+.5),208,g_,13) for i,g_ in enumerate(gn))+ln(480,70,510,70,M,3)+tx(518,75,'Ece',14,L,'start')+ln(480,98,510,98,T,3,'7 4')+tx(518,103,'Can',14,L,'start')
E.p('Veri Analizi','Ece ile Can’ın beş gün boyunca attıkları adım sayıları çizgi grafiğinde gösterilmiştir.','Bu grafiğe göre aşağıdakilerden hangisi <u>yanlıştır</u>?',['Ece beş günde toplam 30 bin adım atmıştır.','İkisi yalnız salı günü eşit sayıda adım atmıştır.','Adım sayıları arasındaki fark en çok çarşamba günüdür.','Can’ın adım sayısının bir önceki güne göre en çok arttığı gün cumadır.'],'Can’ın adım sayısının bir önceki güne göre en çok arttığı gün cumadır.','Can’ın adım sayısı perşembe 7 − 2 = 5 bin, cuma ise 8 − 7 = 1 bin artmıştır. En çok artış perşembedir; D yanlıştır.',S(580,216,f))
# 18
dolu={2,3,7,9,12,14,16,20,23}; bos=[i for i in range(1,25) if i not in dolu]; uc=[i for i in bos if i%3==0]; q=F(len(uc),len(bos))
f=''.join(rc(60+j*58,8+i*52,54,48,'#9aa5d0' if i*8+j+1 in dolu else '#fff',L,2,3)+tx(60+j*58+27,8+i*52+30,i*8+j+1,15) for i in range(3) for j in range(8))+rc(200,170,20,14,'#9aa5d0',L,2,2)+tx(228,182,'dolu',13,'#222','start')+rc(300,170,20,14,'#fff',L,2,2)+tx(328,182,'boş',13,'#222','start')
E.k('Olasılık','Bir spor salonundaki 1’den 24’e kadar numaralanmış dolapların dolu ve boş olanları şekilde gösterilmiştir. Salona yeni gelen bir kişiye boş dolaplardan birinin anahtarı rastgele veriliyor.','Verilen dolabın numarasının 3’ün katı olma olasılığı kaçtır?',fr(q.numerator,q.denominator),[fr(5,24),fr(1,5),fr(3,8),fr(8,15),fr(2,5)],f'Boş dolap sayısı {len(bos)}. Bunlardan numarası 3’ün katı olanlar: {", ".join(map(str,uc))}. Olasılık {len(uc)}/{len(bos)} = 1/3.',S(580,190,f))
# 19
h=9*math.sqrt(5); t=math.ceil(h); assert 20<h<21
f=ln(120,10,420,10,L,4)+''.join(ln(x_,10,x_+8,2,'#aaa',1.2) for x_ in range(126,416,16))
y=212; 
for s_,l_ in((80,'80 dm²'),(60,'45 dm²'),(40,'20 dm²')): f+=rc(250-s_/2,y-s_,s_,s_,'#ffe0bf',T,2.4)+tx(250,y-s_/2+5,l_,12.5 if s_>40 else 9.5); y-=s_
f+=ground(120,420,213)+dim(380,213,380,11,'tavan',32,5,L)
E.k('Kareköklü İfadeler','Ön yüzleri kare biçiminde olan üç koli şekildeki gibi üst üste konuyor. Kolilerin ön yüzlerinin alanları 20 dm², 45 dm² ve 80 dm²’dir. Yerden tavana kadar olan yükseklik desimetre cinsinden bir tam sayıdır ve koliler tavana değmemektedir.','Tavan yüksekliği en az kaç desimetredir?',t,[19,20,22,23,24],'√20 + √45 + √80 = 2√5 + 3√5 + 4√5 = 9√5 = √405 dm. 20² = 400 < 405 < 441 = 21² olduğundan en az 21 dm.',S(540,228,f))
# 20
f=rc(40,20,150,150,A,M,2.4)+tx(115,192,'a m',14)+arrow(214,95,262,95)+rc(286,35,180,120,TA,T,2.4)+tx(376,178,'a + 3 m',14,G)+tx(476,100,'a − 3 m',14,G,'start')+tx(200,60,'',12)
E.k('Cebirsel İfadeler ve Özdeşlikler','Kare biçimindeki bir bahçenin sahibi, belediyenin yol çalışması nedeniyle bahçesini şekildeki dikdörtgen biçimli bahçeyle değiştiriyor. Yeni bahçenin bir kenarı eskisinden 3 m uzun, diğer kenarı 3 m kısadır.','Bahçenin alanı nasıl değişmiştir?','9 m² azalmıştır.',['Değişmemiştir.','9 m² artmıştır.','6 m² azalmıştır.'],'(a + 3)(a − 3) = a² − 9. Yeni alan eskisinden 9 m² azdır.',S(570,200,f))
if __name__=='__main__': E.build()
