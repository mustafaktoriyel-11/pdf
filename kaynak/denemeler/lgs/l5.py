from lp import *
E=Lgs(5,'','#D0496B',13)
GO='#fff1e3'
def vb(s,x,y,w,h): return re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"',f'viewBox="{x} {y} {w} {h}" width="{w}" height="{h}"',s,count=1)
# 1 denklem depo
x=[x for x in range(1,500) if F(x)-F(x,3)-40==F(x,2)][0]
def tank(cx,p,a,b): 
    h=130; return rc(cx,20,90,h,'#fff',L,2.4,4)+rc(cx+2,20+h*(1-p)+1,86,h*p-3,'#8fd0ea','#8fd0ea',0,2)+tx(cx+45,170,a,13.5)+tx(cx+45,188,b,13,G)
f=tank(30,.985,'sabah','dolu')+arrow(134,85,188,85)+tx(161,72,'üçte biri',13,G)+tank(204,2/3,'öğle','')+arrow(308,85,362,85)+tx(335,72,'40 litre',13,G)+tank(378,.5,'akşam','yarısı dolu')
E.k('Doğrusal Denklemler','Sabah tamamen dolu olan bir su deposundan öğleye kadar suyun üçte biri, öğleden akşama kadar da 40 litre su kullanılıyor. Akşam deponun yarısı dolu kalıyor.','Deponun tamamı kaç litre su alır?',x,[120,160,180,200,280,300],'x − x/3 − 40 = x/2 → 2x/3 − x/2 = 40 → x/6 = 40 → x = 240.',S(500,196,f))
# 2 kok hesap makinesi
v=2**16; n=0
while v!=2: v=math.isqrt(v); n+=1
f=rc(60,6,180,206,'#3f5a61','#22363b',2.4,14)+rc(76,22,148,44,'#dcefd6','#22363b',1.6,5)+tx(214,53,'65 536',20,'#1d3b1d','end')
for i,k_ in enumerate(['7','8','9','√','4','5','6','×','1','2','3','−','0',',','=','+']): f+=rc(76+(i%4)*38,78+(i//4)*32,34,26,'#ff8a1f' if k_=='√' else '#fff','#22363b',1.2,5)+tx(93+(i%4)*38,97+(i//4)*32,k_,15,'#fff' if k_=='√' else L)
f+=arrow(300,90,212,91,R)+tx(306,86,'her basışta ekrandaki',13.5,L,'start')+tx(306,106,'sayının karekökünü alır',13.5,L,'start')+tx(306,44,'65 536 = 2¹⁶',15,G,'start')
E.k('Kareköklü İfadeler','Bir hesap makinesinin ekranında 65 536 sayısı yazmaktadır. “√” tuşuna art arda basılıyor.','Ekranda 2 sayısını görmek için tuşa kaç kez basılmalıdır?',n,[2,3,5,8,15],'2¹⁶ → 2⁸ → 2⁴ → 2² → 2. Her basışta üs yarıya iner: 4 basış.',S(490,218,f))
# 3 carpan
s_=[d for d in range(11,73) if 72%d==0 and 108%d==0]; assert s_==[12,18,36]
f=''.join(rc(40+i*7,60-i*7,110,76,['#ffe49a','#ffd3a3'][i%2],T,1.6,4) for i in range(5))+tx(124,76,'75 çıkartma',14)+''.join(rc(280+i*13,30,9,90,['#4aa3c7','#ff9f45','#6fbf5a'][i%3],L,1.2)+pg([(280+i*13,30),(289+i*13,30),(284.5+i*13,14)],'#f0dcc0',L,1) for i in range(9))+tx(338,144,'110 kalem',14)
E.k('Çarpanlar ve Katlar','Bir öğretmen 75 çıkartma ve 110 kalemi sınıfındaki öğrencilere eşit sayıda dağıtıyor. Sonunda 3 çıkartma ve 2 kalem artıyor. Sınıfta 10’dan fazla öğrenci vardır.','Bu sınıftaki öğrenci sayısı kaç farklı değer alabilir?',3,[1,2,4,6,9],'Dağıtılan çıkartma 72, kalem 108. Öğrenci sayısı EBOB(72, 108) = 36’nın çarpanıdır; 10’dan büyükler 12, 18, 36.',vb(S(460,154,f),0,6,440,150))
# 4 pergel
f=f'<ellipse cx="230" cy="196" rx="0" ry="0"/>'+ln(90,190,370,190,'#777',2)+pg([(230,30),(238,34),(136,186),(130,190)],'#9aa9ad',L,1.6)+pg([(230,30),(222,34),(324,186),(330,190)],'#c3ced1',L,1.6)+ci(230,28,11,'#ff8a1f',L,2)+rc(225,4,10,16,'#7a9da5',L,1.6,3)+ln(230,40,230,190,G,1.8,'6 5')+rt((230,190),(330,190),(230,30))
f+=tx(164,104,'13 cm',14)+tx(302,104,'13 cm',14)+tx(242,140,'?',17,G,'start')+tx(124,208,'sivri uç',12.5)+tx(338,208,'kalem ucu',12.5)+dim(130,222,330,222,'10 cm',0,19)
E.k('Üçgenler','Kollarının uzunlukları 13 cm olan bir pergel, yarıçapı 10 cm olan bir çember çizmek için şekildeki gibi açılmıştır.','Bu durumda pergelin kollarının birleştiği noktanın kâğıda uzaklığı kaç santimetredir?',12,[8,10,11,'√69','√194'],'İkizkenar üçgende yükseklik tabanı 5 cm ve 5 cm olarak böler. h² = 13² − 5² = 144 → h = 12 cm.',vb(S(460,248,f),70,0,330,248),True)
# 5 sihirli kare
Mq=[[3,-2,5],[4,2,0],[-1,6,1]]; assert all(sum(r)==6 for r in Mq) and all(sum(c)==6 for c in zip(*Mq)) and Mq[0][0]+Mq[1][1]+Mq[2][2]==6==Mq[0][2]+Mq[1][1]+Mq[2][0]
gor={(0,0):'2³',(0,1):'2⁻²',(1,1):'2²'}; # toplam 6: merkez*3
f=''.join(rc(60+j*62,6+i*62,62,62,'#ffd98a' if (i,j)==(1,0) else '#fff',L,2.4)+(tx(91+j*62,46+i*62,gor[i,j],20) if (i,j) in gor else '')+(tx(91+j*62,46+i*62,'?',22,G) if (i,j)==(1,0) else '') for i in range(3) for j in range(3))
E.k('Üslü İfadeler','Şekildeki bulmacada her satırdaki, her sütundaki ve iki köşegendeki üç sayının çarpımı 2⁶’dır.','Sarı kutuya hangi sayı yazılmalıdır?','2⁴',['2⁻¹','2²','2⁵','2⁶','2³','2⁸'],'İlk satır: 2³ · 2⁻² · 2⁵ = 2⁶, sağ üst kutu 2⁵. Köşegen: 2⁵ · 2² · 2⁻¹ = 2⁶, sol alt kutu 2⁻¹. İlk sütun: 2³ · 2⁴ · 2⁻¹ = 2⁶ → 2⁴.',vb(S(306,198,f),40,0,230,198))
# 6 olasilik asansor
kat=list(range(-3,13)); u3=[k for k in kat if k%3==0]; q=F(len(u3),len(kat)); assert len(kat)==16 and q==F(3,8)
f=rc(120,6,220,208,'#dfe5e7','#7a9da5',2.4,10)
for i,k_ in enumerate(kat[::-1]): f+=ci(156+(i%4)*49,34+(i//4)*50,20,'#fff',L,2)+tx(156+(i%4)*49,39+(i//4)*50,str(k_).replace('-','−'),15)
E.k('Olasılık','Bir iş merkezinin asansöründeki düğmeler şekilde gösterilmiştir. Bu düğmelerden birine rastgele basılıyor.','Basılan düğmedeki sayının 3’ün katı olma olasılığı kaçtır?',fr(3,8),[fr(1,4),fr(5,16),fr(1,2),fr(1,3),fr(7,16)],'16 düğme var. 3’ün katları: −3, 0, 3, 6, 9, 12 (6 tane). 6/16 = 3/8.',vb(S(460,220,f),110,0,240,220))
# 7 yol silindiri
assert 300*4//6==200
f=ground(20,560,176)+rc(20,166,330,10,'#4a565a','#4a565a',0)+rc(350,166,210,10,'#c9b48c','#c9b48c',0)
f+=ci(360,126,40,'#9aa9ad',L,2.6)+ci(360,126,6,L,L)+ln(360,126,360,86,G,2)+tx(394,84,'0,5 m',14,G)+ci(236,136,30,'#333','#111',2)+ci(236,136,11,'#c3ced1','#111',1.6)+path('M200 100h90l14 26h46','none',T,9)+rc(196,66,92,40,T,G,2,5)+path('M212 66V28h58v38','#cfe6ff',L,2.2)+rc(204,20,76,8,G,G,1,2)
f+=rc(440,40,110,60,'#fffbe6','#c79a10',1.8,4)+tx(495,64,'tamburun eni',12.5,'#476970')+tx(495,86,'2 m',16)
E.k('Geometrik Cisimler','Asfalt sıkıştıran bir iş makinesinin önünde, yarıçapı 0,5 m ve eni 2 m olan dik dairesel silindir biçiminde bir tambur vardır. Bu makineyle eni 4 m, uzunluğu 300 m olan bir yolun her yerinden bir kez geçilecektir.','Tambur, yol bittiğinde toplam kaç tam tur dönmüş olur? (π yerine 3 alınız.)',200,[100,150,300,400,600],'Bir turda sıkıştırılan alan tamburun yan yüzü kadardır: 2 · 3 · 0,5 · 2 = 6 m². Yol 4 · 300 = 1200 m². 1200 ÷ 6 = 200 tur.',S(580,190,f),True)
# 8 veri cizgi
D_=[40,55,70,75,60,45]; ay=['oca','şub','mar','nis','may','haz']; assert (70-45)*8*10**6//100==2*10**6
g0,X,Yy=graf(70,190,380,150,6,80,'ay','doluluk (%)',(),range(10,81,10))
P=[(X(i+.5),Yy(v)) for i,v in enumerate(D_)]
f=''.join(ln(70,Yy(t),450,Yy(t),'#d5dbf0',1) for t in range(10,81,10))+g0.replace('>0<','><')+''.join(ln(*P[i],*P[i+1],M,3) for i in range(5))+''.join(ci(*p,5,M,M)+tx(p[0],p[1]-11,v,13) for p,v in zip(P,D_))+''.join(tx(X(i+.5),208,a,13) for i,a in enumerate(ay))
E.k('Veri Analizi','Tam dolu iken 8 · 10⁶ m³ su alan bir barajın doluluk oranları çizgi grafiğinde verilmiştir.','Barajdaki su miktarı marttan hazirana kaç metreküp azalmıştır?','2·10⁶',['2·10⁵','2,5·10⁶','3·10⁶','3,6·10⁶','1,2·10⁶'],'Doluluk %70’ten %45’e, yani %25 azalmıştır. 8 · 10⁶ · 25/100 = 2 · 10⁶ m³.',S(500,216,f))
# 9 cebir
f=''; xx=40
for w,a_,c,s in((120,'6x²','#cdeccf',Y),(110,'9x','#ffe49a','#c79a10'),(170,'15x','#ffd3a3',T)): f+=rc(xx,20,w,100,c,s,2.2)+tx(xx+w/2,76,a_+' m²',16); xx+=w
f+=dim(24,20,24,120,'3x m',-26,5)+dim(40,136,440,136,'?',0,20)
E.k('Cebirsel İfadeler ve Özdeşlikler','Bir seranın genişliği 3x metre olan dikdörtgen biçimindeki zemini üç bölüme ayrılmıştır. Bölümlerin alanları şekilde verilmiştir.','Seranın uzunluğunu metre cinsinden veren cebirsel ifade aşağıdakilerden hangisidir?','2x + 8',['2x + 24','6x + 8','2x² + 8'],'Toplam alan 6x² + 24x = 3x(2x + 8). Genişlik 3x olduğundan uzunluk 2x + 8 metredir.',vb(S(460,164,f),-30,8,490,156))
# 10 egim panel
f=''
for k_,(ry_,rx_) in enumerate(((3,4),(3,5),(2,5),(4,5))):
    x0=20+k_*146; u=22; f+=grid(x0,10,6,5,u)+ln(x0,10+5*u,x0+6*u,10+5*u,L,2)
    a=(x0+u*.5//1,10+5*u); a=(x0,10+5*u) if 0 else (x0+ (6-rx_)*u*0,10+5*u); b=(a[0]+rx_*u,a[1]-ry_*u)
    f+=ln(b[0],b[1],b[0],a[1],'#7a9da5',4)+ln(*a,*b,'#14507a',6)+tx(x0+66,146,['I','II','III','IV'][k_],16)
E.p('Doğrusal Denklemler','Bir enerji şirketi, kareli zeminde yandan görünüşleri verilen dört güneş panelini denemiş ve en çok elektriği eğimi %60 olan panelden elde etmiştir.','Bu panel aşağıdakilerden hangisidir?',['I','II','III','IV'],'II','Eğimler: I 3/4 = %75, II 3/5 = %60, III 2/5 = %40, IV 4/5 = %80.',S(600,154,f))
# 11 benzerlik ayna
f=ground(20,470,180)+person(60,180,64,M)+ln(66,121,126,178,'#c79a10',1.8,'6 4')
mx=126; f+=ln(mx,178,426,20*0+180-300*57/60*1.0*0-0,L,0)
kx=57/60; tx_=126+150*1.0; 
f=ground(20,440,190)+person(70,190,72,M)+rc(152,186,36,6,'#8fd0ea',L,1.6)+ln(76,124,170,187,'#c79a10',2,'6 4')+ln(170,187,170+94*2.6,187-63*2.6,'#c79a10',2,'6 4')
xt,yt=170+94*2.6,187-63*2.6
f+=rc(xt-5,yt+30,10,190-yt-30,'#8a6a3c','#5b3a16',1.4)+pg([(xt,yt),(xt-34,yt+66),(xt+34,yt+66)],'#6fbf5a','#1f6b38',2)+pg([(xt,yt+30),(xt-42,yt+112),(xt+42,yt+112)],'#6fbf5a','#1f6b38',2)
f+=dim(42,190,42,124,'160 cm',-34,5)+dim(70,206,170,206,'2 m',0,19)+dim(170,206,xt,206,'10 m',0,19)+dim(xt+62,190,xt+62,yt,'?',16,5)+tx(170,176,'ayna',12.5)
E.k('Eşlik ve Benzerlik','Yere konan küçük bir aynaya bakan Defne, ağacın tepesini aynada görmektedir. Defne’nin göz hizası yerden 160 cm yüksektedir. Işığın aynaya geliş ve yansıma açıları eşit olduğundan oluşan iki dik üçgen benzerdir.','Ağacın boyu kaç metredir?',8,[6,7,9,10,12],'1,6/h = 2/10 → h = 8 m.',vb(S(520,232,f),-30,6,540,226),True)
# 12 esitsizlik
n=300-64-78-81; assert n==77
E.k('Eşitsizlikler','Dört turdan oluşan bir bilgi yarışmasında finale kalmak için dört turun puan ortalamasının en az 75 olması gerekiyor. Mert’in ilk üç turdaki puanları tabloda verilmiştir.','Mert’in finale kalabilmesi için 4. turda en az kaç puan alması gerekir?',n,[74,75,76,78,80],'(64 + 78 + 81 + x)/4 ≥ 75 → 223 + x ≥ 300 → x ≥ 77.',table([['Tur','1','2','3','4'],['Puan','64','78','81','?']]).replace('class="vt"','class="vt by"'))
# 13 donusum
f,X,Yy=ekn(23,140,134,5)
f+=pg([(X(1)-9,Yy(-4)+8),(X(1)+9,Yy(-4)+8),(X(1),Yy(-4)-9)],T,L,1.6)+tx(X(1)+28,Yy(-4)+5,'son yer',12.5,G,'start')
E.k('Dönüşüm Geometrisi','Bir oyunda koordinat düzlemindeki taş önce 3 birim sağa ve 2 birim yukarı öteleniyor, sonra x eksenine göre yansıması alınıyor. Taşın son yeri olan (1, −4) noktası şekilde gösterilmiştir.','Taş başlangıçta hangi noktadaydı?','(−2, 2)',['(−2, −2)','(4, 6)','(−2, 6)'],'Geriye doğru: (1, −4)’ün x eksenine göre yansıması (1, 4). 3 birim sola, 2 birim aşağı → (−2, 2).',vb(S(310,264,f),0,-4,300,268),True)
# 14 kok fren
d=100**2//250; assert d==40
car=lambda x,y:path(f'M{x} {y}v-16l14 -4l14 -16h42l16 16l16 5v15z','#d93a3a','#7a1f1f',2)+rc(x+32,y-33,17,12,'#cfe6ff','#7a1f1f',1.2)+rc(x+52,y-33,17,12,'#cfe6ff','#7a1f1f',1.2)+ci(x+24,y,9,'#333','#111')+ci(x+80,y,9,'#333','#111')
f=rc(10,104,540,34,'#5d6d72','#5d6d72',0)+car(400,100)+ln(90,112,424,112,'#1b1b1b',5)+ln(90,124,424,124,'#1b1b1b',5)+dim(90,154,424,154,'fren izi (s)',0,19)
E.k('Kareköklü İfadeler','<p><b>Bilgi:</b> Kuru bir yolda s metre uzunluğunda fren izi bırakan otomobilin fren anındaki hızı yaklaşık √<span style="border-top:1.4px solid">250 · s</span> km/sa’tir.</p>','Hızı 100 km/sa olan bir otomobilin bırakacağı fren izi yaklaşık kaç metredir?',d,[20,25,30,50,63],'√(250 · s) = 100 → 250 · s = 10 000 → s = 40 m.',vb(S(560,180,f),0,56,560,124))
# 15 ucgen prizma
sa=2*F(6*8,2)+(6+8+10)*5; assert sa==168
A_,B_,C_=(60,170),(240,170),(60,40+0); dx,dy=78,-34
sh=lambda p:(p[0]+dx,p[1]+dy)
f=pg([A_,B_,sh(B_),sh(A_)],'#ffe49a','#c79a10',0)+pg([C_,B_,sh(B_),sh(C_)],'#ffd560','#c79a10',2.2)+pg([A_,B_,C_],'#ffe9a8','#c79a10',2.2)+rt(A_,B_,C_)+''.join(ci(a,b,r_,'#f0c23c','#c79a10',1.2) for a,b,r_ in((100,140,9),(140,150,6),(88,100,6),(228,120,7),(196,92,9)))+tx(150,190,'8 cm',14,G)+tx(36,110,'6 cm',14,G)+tx(134,98,'10 cm',13.5,G)+tx(300,166,'5 cm',14,G)
E.k('Geometrik Cisimler','Dik üçgen dik prizma biçimindeki bir peynir dilimi şekildeki gibidir. Dilimin bütün yüzleri, üst üste gelmeyecek şekilde ince bir kâğıtla kaplanacaktır.','Bunun için en az kaç santimetrekare kâğıt gerekir?',int(sa),[96,120,144,192,240],'İki taban: 2 · (6 · 8)/2 = 48 cm². Yan yüzler: (6 + 8 + 10) · 5 = 120 cm². Toplam 168 cm².',vb(S(360,200,f),0,-4,360,204),True)
# 16 bardak
b=lambda x,y:pg([(x,y),(x+70,y),(x+58,y+72),(x+12,y+72)],'#cfe9f2',M,2)+rc(x-3,y-5,76,8,'#e8f6fa',M,2,3)
def kol(x,n): return ''.join(b(x,190-72-i*18) for i in range(n))
f=ground(40,470,190)+kol(110,3)+kol(320,7).replace('cy="0"','')+dim(210,190,210,190-72-2*18-5,'18 cm',34,5)+dim(420,190,420,190-72-6*18-5,'30 cm',34,5)+tx(145,214,'3 bardak',14)+tx(355,214,'7 bardak',14)
assert (30-18)//4==3 and 18-6+27==39
E.k('Doğrusal Denklemler','Aynı bardaklar iç içe konulduğunda oluşan yüksekliklerden ikisi şekilde verilmiştir. Eklenen her bardak yüksekliği aynı miktarda artırmaktadır.','10 bardak iç içe konulursa yükseklik kaç santimetre olur?',39,[33,36,42,45,60],'4 bardak yüksekliği 30 − 18 = 12 cm artırıyor; bardak başına 3 cm. y = 3x + 9 → x = 10 için 39 cm.',vb(S(500,222,f),30,-4,450,226))
# 17 ucgen esitsizligi
n=len([a for a in range(5,31) if 7<a<25]); assert n==17
f=ln(60,60,240,60,W1,12)+ln(60,60,240,60,'#e8cfa6',7)+tx(150,42,'16 cm',14)+ln(60,110,162,110,W1,12)+ln(60,110,162,110,'#e8cfa6',7)+tx(111,92,'9 cm',14)+rc(300,54,120,14,'#c3ced1',L,2,3)+rc(420,57,80,8,'#e9eef0',L,2,2)+arrow(506,61,534,61,R)+tx(400,42,'uzayan çubuk',14)+tx(400,92,'en az 5 cm, en çok 30 cm',13.5,G)
E.k('Üçgenler','Bir tasarımcı 9 cm ve 16 cm uzunluğundaki iki çıta ile boyu ayarlanabilen bir metal çubuğu uç uca birleştirerek üçgen çerçeve yapacaktır. Çubuğun boyu santimetre cinsinden tam sayı olarak ayarlanabiliyor.','Çubuk kaç farklı uzunluğa ayarlanırsa üçgen oluşur?',n,[15,16,18,24,26],'16 − 9 < x < 16 + 9 → 7 < x < 25. x = 8, 9, …, 24: 17 farklı uzunluk. Hepsi 5 ile 30 arasındadır.',S(560,124,f),True)
# 18 uslu makine
f=''
for i in range(2): f+=rc(40,12+i*78,150,60,'#c3ced1',L,2.2,6)+ci(66,42+i*78,9,Y,L,1.6)+tx(128,38+i*78,f'{i+1}. makine',13)+tx(128,58+i*78,'saniyede 2⁵',13,G)+arrow(196,42+i*78,250,60+i*36)
f+=rc(256,58,130,50,'#fff',M,2.2,6)+''.join(ci(274+i*19,83,7,['#4aa3c7','#ff9f45'][i%2],L,1.2) for i in range(6))+tx(321,128,'kapaklar',13)+arrow(392,83,436,83)+rc(444,50,84,66,'#e8cfa6',W1,2.2)+pg([(444,50),(456,34),(540,34),(528,50)],'#f3e0c0',W1)+pg([(528,50),(540,34),(540,100),(528,116)],'#d9b98c',W1)+tx(486,88,'2⁶ kapak',13.5)
E.k('Üslü İfadeler','Saniyede 2⁵ şişe kapağı üreten iki makine aynı anda çalışmaya başlıyor. Üretilen kapaklar, her birinde 2⁶ kapak olacak şekilde kutulara konuyor.','İki makine 2⁷ saniye çalıştığında kaç kutu dolar?',2**(5+1+7-6),[32,64,256,512],'Toplam kapak 2 · 2⁵ · 2⁷ = 2¹³. Kutu sayısı 2¹³ ÷ 2⁶ = 2⁷ = 128.',S(560,150,f))
# 19 asal carpan
assert math.gcd(420,90)==30 and 420==2*2*3*5*7
f=ln(230,6,230,206,L,2.4)
for i,(a,b_) in enumerate((('A','2'),('B','2'),('C','3'),('35','5'),('7','7'),('1',''))): f+=tx(200,28+i*35,a,19,G if a in 'ABC' else L)+tx(258,28+i*35,b_,19)
E.k('Çarpanlar ve Katlar','A sayısı asal çarpanlarına şekildeki gibi ayrılmış, bazı bölümlerin yerine harf yazılmıştır.','A ile 90’ın en büyük ortak böleni kaçtır?',30,[10,15,45,60,90],'C = 35 · 3 = 105, B = 210, A = 420 = 2² · 3 · 5 · 7. 90 = 2 · 3² · 5 → EBOB = 2 · 3 · 5 = 30.',vb(S(460,214,f),130,0,200,214))
# 20 cebir fayans
n=[n for n in range(1,50) if n*n+12==(n+1)**2-9][0]; t=n*n+12; assert (n,t)==(10,112)
u=11
def kr(x,y,n_,ex,c,s): return ''.join(rc(x+i*u,y+j*u,u-1.5,u-1.5,c,s,.8) for i in range(n_) for j in range(n_))+''.join(rc(x+n_*u+10+(i%3)*u,y+(i//3)*u,u-1.5,u-1.5,'#ffc27a',T,.8) for i in range(ex))
f=rc(50,14,120,120,A,M,2.2)+''.join(ln(50+i*12,14,50+i*12,134,'#a9dde5',1.2)+ln(50,14+i*12,170,14+i*12,'#a9dde5',1.2) for i in range(1,10))+rc(50,14,120,120,'none',M,2.2)
f=rc(50,14,120,120,A,M,2.4)+tx(110,72,'n sıra',14)+tx(110,92,'n sütun',14)+''.join(rc(186+(i%3)*17,40+(i//3)*17,14,14,'#ffc27a',T,1.4) for i in range(12))+tx(210,128,'12 artar',13.5,G)
f+=rc(330,8,132,132,A,M,2.4)+tx(388,68,'(n + 1) sıra',13.5)+tx(388,88,'(n + 1) sütun',13.5)+''.join(rc(449-(i)*0,129-0,0,0,'none','none',0) for i in range(1))+''.join(kesik(447,127-i*13,13,13,'#fff') for i in range(9))+tx(482,80,'9 eksik',13.5,G,'start')+tx(130,160,'1. deneme',13.5)+tx(396,160,'2. deneme',13.5)
E.k('Cebirsel İfadeler ve Özdeşlikler','Bir usta elindeki eş kare fayansları kare biçiminde bir zemine diziyor. Her kenara n fayans koyduğunda 12 fayans artıyor. Her kenara bir fayans daha koymak isteyince 9 fayans eksik kalıyor.','Ustanın elinde kaç fayans vardır?',t,[100,109,121,130,93],'n² + 12 = (n + 1)² − 9 → 2n + 1 = 21 → n = 10. Fayans sayısı 10² + 12 = 112.',S(560,168,f))
if __name__=='__main__': E.build()
