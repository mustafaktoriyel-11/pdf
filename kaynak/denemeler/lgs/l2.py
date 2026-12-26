from lp import *
E=Lgs(2,'','#E0682A',5)
R2=math.sqrt(2)
# 1
f=rc(40,30,280,26,A,M,2.2,4)+rc(240,44,200,26,'rgba(255,193,122,.75)',T,2.2,4)+dim(40,18,320,18,'√98 cm',0,-6)+dim(240,86,440,86,'√50 cm',42,19)+dim(240,120,320,120,'√8 cm',0,19)+ln(240,30,240,120,'#888',1.2,'4 4')+ln(320,30,320,120,'#888',1.2,'4 4')
E.k('Kareköklü İfadeler','Uzunlukları √98 cm ve √50 cm olan iki tahta çıta, √8 cm’lik bölümleri üst üste gelecek şekilde yapıştırılıyor.','Elde edilen çıtanın uzunluğu kaç santimetredir?','10√2',['8√2','12√2','14√2','7√2'],'√98 + √50 − √8 = 7√2 + 5√2 − 2√2 = 10√2 cm.',S(480,146,f).replace('viewBox="0 0 480 146" width="480" height="146"','viewBox="0 -8 480 154" width="480" height="154"'))
# 2
n=[n for n in range(120,141) if n%6==4 and n%9==4]; assert n==[130]
def kur(x,y,r=9): return ci(x,y,r,'#e8b878','#9c6a2c',1.6)+ci(x-3,y-2,1.6,'#5b3a16','#5b3a16',0)+ci(x+3,y+2,1.6,'#5b3a16','#5b3a16',0)
def kpak(x,c,r_): return rc(x,14,24*c+12,24*r_+12,'#fff',L,2,6)+''.join(kur(x+18+24*i,32+24*j) for i in range(c) for j in range(r_))
f=kpak(40,3,2)+tx(82,104,'6’lı paket',14)+kpak(190,3,3)+tx(232,120,'9’lu paket',14)+tx(400,34,'artan',14)+''.join(kur(364+24*i,58) for i in range(4))
E.k('Çarpanlar ve Katlar','Bir pastanede hazırlanan kurabiyeler 6’lı paketlere de 9’lu paketlere de konsa şekildeki gibi 4 kurabiye artıyor. Kurabiye sayısı 120’den çok, 140’tan azdır.','Aynı kurabiyeler 8’li paketlere konsaydı kaç kurabiye artardı?',130%8,[0,1,3,4,5,6],'Kurabiye sayısı EKOK(6, 9) = 18’in katından 4 fazladır: 18 · 7 + 4 = 130. 130 = 8 · 16 + 2 olduğundan 2 kurabiye artar.',S(480,130,f))
# 3
f=''.join(rc(30+j*84,140-24*j-24,84,24*(j+1),['#daf3f6','#c4e9ee','#a9dde5','#8bcfda'][j],M,1.8)+tx(72+j*84,140-24*j-32,f'{j+1}. seviye',12.5)+tx(72+j*84,140-6,f'3{"²³⁴⁵"[j]}',16) for j in range(4))+tx(395,110,'…',24)
f+=rc(430,40,120,72,TA,T,2.2,8)+tx(490,68,'kalkan kartı',13.5,G)+tx(490,94,'puan ÷ 9',15,G)
E.k('Üslü İfadeler','Bir oyunda her seviyeden kazanılan puan, bir önceki seviyenin puanının 3 katıdır. Bir seviyede kalkan kartı kullanan oyuncunun o seviyeden kazandığı puan 9’a bölünür. Oyuncu 8. seviyede kalkan kartı kullanıyor, diğer seviyelerde kullanmıyor.','Oyuncunun 8. seviyeden kazandığı puan, 3. seviyeden kazandığı puanın kaç katıdır?',3**9//9//3**4,[9,81,243,3],'8. seviyenin puanı 3⁹, kartla 3⁹ ÷ 3² = 3⁷ olur. 3. seviyenin puanı 3⁴. 3⁷ ÷ 3⁴ = 3³ = 27.',S(570,150,f))
# 4
x=[x for x in range(1,200) if F(40+x,240+x)==F(1,3)][0]
f=pie(140,105,96,[120,90,60,90],PC,['elma|120°','armut|90°','kiraz|60°','ceviz|90°'])
E.k('Veri Analizi','Bir bahçedeki 240 meyve ağacının türlerine göre dağılımı daire grafiğinde verilmiştir. Bahçeye yalnız kiraz fidanı dikilecek ve grafik yeniden çizilecektir.','Yeni grafikte kiraz diliminin merkez açısının 120° olması için kaç kiraz fidanı dikilmelidir?',x,[30,40,50,80,90],'Başta 240 · 60/360 = 40 kiraz ağacı var. (40 + x)/(240 + x) = 120/360 = 1/3 → 120 + 3x = 240 + x → x = 60.',S(280,210,f))
# 5
k=[k for k in range(6) if 2+k>3+5-k][0]
cl=['#d93a3a','#fff','#1e90c8','#fff','#d93a3a','#fff','#1e90c8','#fff','#d93a3a','#fff']; assert cl.count('#fff')==5
f=''.join(wedge(120,112,96,90-36*(i+1),90-36*i,c,L) for i,c in enumerate(cl))+ci(120,112,9,L)+pg([(120,24),(110,4),(130,4)],'#222','#222',1)+''.join(rc(270,60+30*i,24,18,c,L,1.8,2)+tx(304,74+30*i,t,14,'#222','start') for i,(c,t) in enumerate((('#d93a3a','kırmızı: 3 bölme'),('#1e90c8','mavi: 2 bölme'),('#fff','boş: 5 bölme'))))
E.k('Olasılık','10 eş bölmeye ayrılmış bir çarkın bazı bölmeleri boyanmıştır. Boş bölmelerin her biri kırmızıya ya da maviye boyanacaktır.','Çark çevrildiğinde okun mavi bölmede durma olasılığının, kırmızıda durma olasılığından fazla olması için boş bölmelerin en az kaçı maviye boyanmalıdır?',k,[1,2,3,5],'Mavi bölme sayısı 5’ten fazla, yani en az 6 olmalı: 6 − 2 = 4 boş bölme maviye boyanır.',S(450,216,f))
# 6
assert 14*14-2*45==106
f=rc(150,100,150,80,'#cfe6ff',M,2.4)+tx(225,145,'havuz: 45 m²',14)+rc(150,-0+20-0,0,0)+''
f=rc(170,160,108,60,'#cfe6ff',M,2.4)+tx(224,187,'havuz',13)+tx(224,205,'45 m²',13)+rc(170,52,108,108,TA,T,2.2)+tx(224,110,'1. teras',14,G)+rc(278,160,60,60,TA,T,2.2)+tx(308,194,'2. teras',11.5,G)
f=f.replace('cy="0"','')
E.k('Cebirsel İfadeler ve Özdeşlikler','Alanı 45 m², çevresi 28 m olan dikdörtgen biçimindeki bir havuzun iki kenarına şekildeki gibi birer kare teras yapılıyor.','İki terasın alanları toplamı kaç metrekaredir?',106,[90,98,151,196],'Kenarlar x ve y olsun: x + y = 14, xy = 45. x² + y² = (x + y)² − 2xy = 196 − 90 = 106 m².',S(440,226,f).replace('viewBox="0 0 440 226"','viewBox="40 44 380 182"').replace('width="440" height="226"','width="380" height="182"'))
# 7
o=math.lcm(12,15); h=max(m for m in range(o,251,o)); n=h//12+h//15
f=ln(90,10,430,10,L,4)+ground(90,430,206)+''.join(rc(150,206-18*(i+1),76,18,A,M,1.6) for i in range(5))+''.join(rc(270,206-22.5*(i+1),76,22.5,TA,T,1.6) for i in range(4))+tx(188,100,'⋮',20)+tx(308,100,'⋮',20)+dim(138,206,138,188,'12 cm',-34,5)+dim(358,206,358,183.5,'15 cm',34,5)+dim(425,206,425,11,'250 cm',36,5)
E.k('Çarpanlar ve Katlar','Bir depo görevlisi yükseklikleri 12 cm ve 15 cm olan kutulardan, her birinde tek tür kutu bulunan iki kule yapacaktır. Kulelerin yükseklikleri eşit olacak ve 250 cm’yi geçmeyecektir.','Bu iki kulede toplam en çok kaç kutu kullanılabilir?',n,[9,27,32,37,40],f'EKOK(12, 15) = 60. 250’yi geçmeyen en büyük kat 240 cm: 240 ÷ 12 + 240 ÷ 15 = 20 + 16 = {n}.',S(500,222,f))
# 8
def kovan(x): return ''.join(rc(x,60+i*30,92,29,['#ffd98a','#ffe9b8'][i%2],'#b98700',2,2) for i in range(3))+rc(x-6,48,104,12,'#c79a4a','#8a6a3c',1.6,2)+rc(x+30,136,32,7,'#5b3a16','#5b3a16',1)+rc(x+8,149,10,14,'#8a6a3c','#8a6a3c',1)+rc(x+74,149,10,14,'#8a6a3c','#8a6a3c',1)
def ari(x,y): return f'<ellipse cx="{x-3}" cy="{y-9}" rx="7" ry="5" fill="#daf3f6" stroke="#7a9da5" stroke-width="1.4"/><ellipse cx="{x+7}" cy="{y-9}" rx="7" ry="5" fill="#daf3f6" stroke="#7a9da5" stroke-width="1.4"/><ellipse cx="{x}" cy="{y}" rx="13" ry="8" fill="#ffc53d" stroke="#5b3a16" stroke-width="1.6"/>'+ln(x-4,y-7,x-4,y+7,'#5b3a16',3)+ln(x+3,y-7,x+3,y+7,'#5b3a16',3)
F8=ground(16,250,164)+kovan(30)+kovan(144)+ari(260,40)+ari(136,26)+ari(286,92)+rc(310,30,200,118,'#fffbe6','#c79a10',1.8,4)+tx(410,58,'arı sayısı',13.5,'#476970')+tx(410,80,'4 · 10⁴',17)+tx(410,108,'bir arı, bir günde',13.5,'#476970')+tx(410,131,'2,5 · 10⁻² gram',17)
assert 4*10**4*25*20==2*10**7
E.k('Üslü İfadeler','Bir arıcı, kovanlarındaki bal arısı sayısını ve bir arının bir günde kovana ortalama kaç gram nektar taşıdığını hesaplayıp şekildeki gibi not almıştır.','Bu arıların 20 günde kovana taşıdığı nektarın gram cinsinden bilimsel gösterimi aşağıdakilerden hangisidir?','2·10⁴',['2·10²','2·10³','2·10⁵','5·10⁴','1·10³'],'4 · 10⁴ · 2,5 · 10⁻² = 10³ gram (bir günde). 20 günde 20 · 10³ = 2 · 10⁴ gram.',S(520,176,F8))
# 9
P={'3√5':45,'5√2':50,'2√13':52,'√58':58}; best=min(P,key=lambda k:abs(math.sqrt(P[k])-7)); assert best=='5√2'
f=rc(20,70,560,34,'#5d6d72','#5d6d72',0,4)+ln(26,87,574,87,'#fff',2.5,'16 12')
X=lambda v:40+v*58
f+=''.join(ln(X(i),104,X(i),112,L,2)+tx(X(i),128,i,13) for i in range(10))+tx(X(9)+26,128,'km',13)+rc(X(7)-13,30,26,34,'#d93a3a','#d93a3a',1,3)+rc(X(7)-8,35,16,10,'#fff','#fff',0)+path(f'M{X(7)+13} 40q12 0 10 14v6',s='#d93a3a',k=3)+tx(X(7),20,'benzin istasyonu',13)
E.k('Kareköklü İfadeler','Düz bir yolun 7. kilometresinde bir benzin istasyonu vardır. Yol üzerindeki dört otobüs durağının başlangıç noktasına uzaklıkları 3√5 km, 5√2 km, 2√13 km ve √58 km’dir.','Benzin istasyonuna en yakın durağın başlangıç noktasına uzaklığı kaç kilometredir?',best,['3√5','2√13','√58'],'Uzaklıklar √45, √50, √52, √58 km; istasyon √49 km’de. √49’a en yakın olan √50 = 5√2’dir.',S(600,138,f))
# 10
kart=[4,9,13,17,22,25,28,31,36,40]; cek=[9,17,28,36,2,11,20,33]
kal=[k for k in kart if k not in cek]; q=F(len(kal),40-8); assert q==F(3,16)
f=rc(20,10,300,118,'#fff',L,2.4,8)+tx(170,30,'Ela’nın kartı',13.5)
for i,k_ in enumerate(kart):
    x_,y_=32+(i%5)*56,40+(i//5)*42; f+=rc(x_,y_,52,38,TA if k_ in cek else '#fff','#7a9da5',1.6,3)+tx(x_+26,y_+25,k_,16)
    if k_ in cek: f+=ln(x_+7,y_+6,x_+45,y_+32,'#d93a3a',2.6)+ln(x_+45,y_+6,x_+7,y_+32,'#d93a3a',2.6)
f+=tx(455,30,'Çekilen toplar',13.5)+''.join(ci(386+(i%4)*46,60+(i//4)*46,18,'#ffe49a','#c79a10',2)+tx(386+(i%4)*46,65+(i//4)*46,c,14) for i,c in enumerate(cek))
E.k('Olasılık','Bir tombala oyununda torbada 1’den 40’a kadar numaralı 40 top vardır. Çekilen top torbaya geri atılmıyor. Şu ana kadar 8 top çekilmiş ve Ela kartında çıkan sayıları işaretlemiştir.','Bundan sonra çekilecek ilk topun numarasının Ela’nın kartında olma olasılığı kaçtır?',fr(3,16),[fr(3,20),fr(1,4),fr(5,16),fr(1,8)],'Kartta çıkmamış 6 sayı, torbada 40 − 8 = 32 top var: 6/32 = 3/16.',S(560,136,f))
# 11
import sympy as sp
x=sp.symbols('x'); assert sp.expand((x+5)*(x+2))==x**2+7*x+10
f=rc(60,10,170,170,'#e6eaff',M,2.4)+rc(185,10,45,170,'#ffe0bf',T,2,0)+ln(185,4,185,186,'#d93a3a',2.4,'7 5')+dim(185,196,230,196,'3 cm',0,19)+tx(122,90,'kalan',14)+tx(122,110,'parça',14)
E.k('Cebirsel İfadeler ve Özdeşlikler','Alanı (x² + 10x + 25) cm² olan kare biçimindeki bir kâğıdın bir kenarından, şekildeki gibi 3 cm genişliğinde bir şerit kesiliyor.','Kalan parçanın alanını santimetrekare cinsinden veren cebirsel ifade aşağıdakilerden hangisidir?','x² + 7x + 10',['x² + 7x + 22','x² + 4x + 4','x² + 10x + 22'],'x² + 10x + 25 = (x + 5)². Kalan parçanın kenarları x + 5 ve x + 2: (x + 5)(x + 2) = x² + 7x + 10.',S(300,222,f))
# 12
c=[(a,420//a) for a in range(10,100) if 420%a==0 and 10<=420//a<100 and a<420//a and math.gcd(a,420//a)==1]; t=min(a+b for a,b in c); assert t==41
f=path('M225 60V40a45 36 0 0 1 90 0V60',s='#7a9da5',k=12)+rc(180,58,180,110,'#ffd98a','#b98700',3,14)
for i,x_ in enumerate((200,232,284,316)): f+=rc(x_,84,28,44,'#fff',L,2,4)+tx(x_+14,113,'?',18)
f+=tx(270,113,'–',18)+tx(270,154,'çarpımları 420',13.5)
E.k('Çarpanlar ve Katlar','Bir kilidin şifresi, şekildeki gibi iki basamaklı iki doğal sayıdan oluşuyor. Bu iki sayı aralarında asaldır ve çarpımları 420’dir.','Şifredeki iki sayının toplamı en az kaçtır?',t,[43,44,47,52],'420 = 2² · 3 · 5 · 7. İki basamaklı ve aralarında asal çiftler: 12 ile 35, 15 ile 28, 20 ile 21. En küçük toplam 20 + 21 = 41.',S(540,176,f))
# 13
n=4**8//2**12; assert n==16
f=''.join(rc(40+i*13,70+(j)*17,12,16,TA,T,1.2,2) for i in range(4) for j in range(2))+tx(66,130,'2³ kutu',14)+tx(66,150,'= 1 koli',14)+arrow(116,88,150,88)
f+=''.join(rc(170+i*27,54+j*24,26,23,'#e8cfa6',W1,1.4) for i in range(4) for j in range(3))+rc(160,128,128,7,W1,W1,1)
f=''.join(rc(40+i*18,62+j*22,17,21,TA,T,1.3,2) for i in range(4) for j in range(2))+tx(76,136,'2³ kutu',14)+tx(76,156,'= 1 koli',14)+arrow(128,84,166,84)+''.join(rc(184+i*26,22+j*21,26,21,'#e8cfa6',W1,1.4) for i in range(4) for j in range(4))+rc(176,107,120,8,W1,W1,1)+tx(236,136,'2⁹ koli',14)+tx(236,156,'= 1 palet',14)+arrow(310,84,348,84)+rc(366,44,120,62,A,M,2.2,3)+pg([(486,62),(512,62),(526,84),(526,106),(486,106)],'#9cc3ca',M)+ci(396,110,12,'#444','#222')+ci(504,110,12,'#444','#222')+tx(426,80,'4⁸ kutu',15)
f=f.replace('2⁹ koli','2⁹ koli')
E.k('Üslü İfadeler','Bir fabrikada üretilen süt kutularının koli ve paletlere nasıl yerleştirildiği şekilde verilmiştir. Bir kamyon, tamamı dolu paletlerle toplam 4⁸ kutu süt taşımaktadır.','Kamyonda kaç palet vardır?',n,[4,8,32,64,2],'Bir palette 2³ · 2⁹ = 2¹² kutu var. 4⁸ = 2¹⁶ olduğundan 2¹⁶ ÷ 2¹² = 2⁴ = 16 palet.',S(560,166,f))
# 14
f=rc(60,16,156,104,'#ffd3a3',T,2.2)+''.join(ln(60+i*19.5,16,60+i*19.5,120,'#ffb35c',2) for i in range(1,8))+dim(60,134,216,134,'√27 m',0,19)+dim(46,16,46,120,'√12 m',-30,5)+rc(330,8,127,127,A,M,2.2)+''.join(ln(330+i*16,8,330+i*16,135,'#a9dde5',2) for i in range(1,8))+dim(330,148,457,148,'?',0,19)+tx(138,176,'1. perde',14)+tx(394,186,'2. perde',14)
E.k('Kareköklü İfadeler','Dikdörtgen biçimindeki 1. perde ile kare biçimindeki 2. perde için eşit alanda kumaş kullanılmıştır.','Kare perdenin bir kenarı kaç metredir?','3√2',['2√3','2√5','3√3','√15'],'√27 · √12 = 3√3 · 2√3 = 18 m². Karenin kenarı √18 = 3√2 m.',S(500,194,f).replace('viewBox="0 0 500 194" width="500"','viewBox="-30 0 530 194" width="530"'))
# 15
K=['√4','√8','√9','√12','2⁻¹','3⁰','√25','−7']; tam=['√4','√9','3⁰','√25','−7']
E.k('Olasılık','Üzerlerinde aşağıdaki sayılar yazan sekiz eş kart ters çevrilip karıştırılıyor ve kartlardan biri rastgele seçiliyor.','Seçilen kartta bir tam sayı yazıyor olma olasılığı kaçtır?',fr(5,8),[fr(3,8),fr(1,2),fr(3,4),fr(7,8)],'√4 = 2, √9 = 3, 3⁰ = 1, √25 = 5 ve −7 tam sayıdır. √8 ve √12 irrasyonel, 2⁻¹ = 1/2. Olasılık 5/8.',S(420,190,''.join(rc(20+(i%4)*98,8+(i//4)*92,84,80,'#fff',L,2.2,9)+tx(62+(i%4)*98,57+(i//4)*92,k,23) for i,k in enumerate(K))))
# 16
g=math.gcd(168,120); a,b=168//g,120//g; dis=a*b-(a-2)*(b-2); assert (g,a,b,dis)==(24,7,5,20)
f=rc(90,10,266,190,'#f3e6d2',W1,4)+rc(94,14,37,36,A,M,1.6)+rc(131,14,37,36,'#fff',M,1.6)+rc(94,50,37,36,'#fff',M,1.6)+tx(190,38,'…',20)+tx(112,112,'⋮',20)+dim(90,216,356,216,'168 cm',0,19)+dim(372,10,372,200,'120 cm',36,5)
E.k('Çarpanlar ve Katlar','168 cm’ye 120 cm boyutlarındaki dikdörtgen biçimli bir pano, eş kare kartlarla boşluk kalmadan ve kartlar üst üste gelmeden kaplanacaktır. Olabildiğince az kart kullanılacak, panonun kenarına değen kartlar turkuaz, diğerleri beyaz olacaktır.','Kaç tane turkuaz kart gerekir?',dis,[15,24,35,12],'EBOB(168, 120) = 24 cm. 7 · 5 = 35 kart kullanılır. İçte 5 · 3 = 15 beyaz kart kalır: 35 − 15 = 20 turkuaz.',S(460,240,f))
# 17
v=[45,30,75,30]; assert [360*F(x,180) for x in v]==[90,60,150,60]
bg=bars(['basketbol','voleybol','yüzme','tenis'],v,80,'öğrenci sayısı',360,150,ticks=[15,30,45,60,75],colors=PC[:4])
def kp(x,no,ac): return pie(x,62,52,ac,PC[:4],[f'{t}°' for t in ac],.62,11)+tx(x,132,no,15)
f=kp(70,'I',[90,90,120,60])+kp(210,'II',[120,60,150,30])+kp(350,'III',[90,60,150,60])+kp(490,'IV',[60,90,150,60])
E.p('Veri Analizi','Bir spor kursuna katılan 180 öğrencinin seçtiği dallar sütun grafiğinde verilmiştir. Aynı renkler aynı dalı göstermektedir.','Bu verileri gösteren daire grafiği aşağıdakilerden hangisidir?',['I','II','III','IV'],'III','Her öğrenciye 360° ÷ 180 = 2° düşer: basketbol 90°, voleybol 60°, yüzme 150°, tenis 60°.',bg+S(560,142,f))
# 18
s={(p+q)//2 for p,q in((1,45),(3,15),(5,9))}; assert s=={23,9,7}
def tep(x,y,w,t,u): 
    b=rc(x,y,w,w,'#e9eef0','#7a9da5',2.4,8)
    return b+''.join(rc(x+8+i*22,y+8+j*22,19,19,'#f2c879','#b98a3a',1.2,3) for i in range(3) for j in range(3))+tx(x+w-24,y+30,'…',18)+tx(x+18,y+w-14,'⋮',18)+tx(x+w/2,y+w+20,t,14)+tx(x+w/2,y+w+39,u,13,G)
f=tep(80,8,140,'büyük tepsi','a sıra, her sırada a dilim')+tep(340,38,110,'küçük tepsi','b sıra, her sırada b dilim')
E.k('Cebirsel İfadeler ve Özdeşlikler','Kare biçimindeki iki tepside börek dilimleri şekildeki gibi dizilmiştir. Büyük tepside küçük tepsidekinden 45 dilim fazla vardır.','Buna göre a aşağıdakilerden hangisi <u>olamaz</u>?',14,[7,9,23],'a² − b² = (a − b)(a + b) = 45. 1 · 45 → a = 23; 3 · 15 → a = 9; 5 · 9 → a = 7. a = 14 olamaz.',S(540,198,f))
# 19
F19=rc(20,10,14,60,'#9aa9ad','#476970',2,2)+rc(34,28,130,22,'#c3ced1','#476970',2)+rc(86,10,12,18,'#c3ced1','#476970',2)+rc(66,2,52,10,'#d93a3a','#8f1f1f',1.6,4)+path('M150 28h22a22 22 0 0 1 22 22v16h-24v-10a6 6 0 0 0-6-6h-14z','#c3ced1','#476970')
dm=lambda x,y,k:path(f'M{x} {y}c{4*k} {8*k} {8*k} {12*k} {8*k} {18*k}a{8*k} {8*k} 0 0 1 {-16*k} 0c0 {-6*k} {4*k} {-10*k} {8*k} {-18*k}z','#7cc7ea','#1e78a8',1.6)
F19+=dm(182,76,.7)+dm(182,112,.7)+path('M120 152h124l-10 24h-104z','#daf3f6','#007A91',2.2)+ln(204,124,280,96,'#888',1.4,'4 4')+dm(316,70,1.5)+tx(396,88,'1 damla',14)+tx(396,110,'5 · 10⁻² mL',15,G)
E.k('Üslü İfadeler','Bozuk bir musluktan her 4 saniyede bir damla su damlıyor. Bir damla suyun hacmi şekilde verilmiştir. Musluk 24 saat boyunca damlamaya devam ediyor.','Bu sürede damlayan suyun mililitre cinsinden bilimsel gösterimi aşağıdakilerden hangisidir?','1,08·10³',['1,08·10²','2,16·10³','4,32·10³','1,08·10⁴','4,5·10²'],'24 saat = 86 400 saniye, 86 400 ÷ 4 = 21 600 damla. 21 600 · 5 · 10⁻² = 1080 = 1,08 · 10³ mL.',S(460,180,F19))
assert 86400//4*5==108000
# 20
u=22; x_=40; f=ground(20,470,170)
for i in range(1,6): f+=rc(x_,170-u*i,u*i,u*i,[A,TA][i%2],[M,T][i%2],2.2)+(tx(x_+u*i/2,170-u*i/2+5,f'{2*i*i}',[0,12,14,14][i]) if i<4 else ''); x_+=u*i
f+=tx(150,24,'alanlar cm² cinsindendir',12.5,'#476970')
E.k('Kareköklü İfadeler','Alanı 2 cm² olan bir kareyle başlanıyor ve her yeni karenin kenarı bir öncekinden √2 cm uzun oluyor. Beş kare şekildeki gibi aralarında boşluk kalmadan yan yana diziliyor.','Oluşan şeklin çevresinin uzunluğu kaç santimetredir?','40√2',['30√2','35√2','60√2','25√2'],'Kenarlar √2, 2√2, 3√2, 4√2, 5√2. Alt kenarların toplamı 15√2, en büyük yükseklik 5√2. Çevre 2 · 15√2 + 2 · 5√2 = 40√2 cm.',S(490,184,f))
if __name__=='__main__': E.build()
