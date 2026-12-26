from lp import *
E=Lgs(3,'','#1F9D6B',7)
GO='#fff1e3'
# 1 dogrusal: scooter
f0,X,Yy=graf(70,190,300,150,6,42,'süre (dk)','ücret (TL)',(5,),(10,35))
f=f0+ln(X(0),Yy(35),X(5),Yy(35),'#7a9da5',1.3,'5 4')+ln(X(5),Yy(0),X(5),Yy(35),'#7a9da5',1.3,'5 4')+ln(X(0),Yy(10),X(5.7),Yy(38.5),M,3.2)+ci(X(0),Yy(10),4.5,M,M)+ci(X(5),Yy(35),4.5,M,M)
E.k('Doğrusal Denklemler','Elektrikli scooter kiralayan bir uygulamada ödenecek ücretin kullanım süresine göre değişimi doğrusal grafikte gösterilmiştir.','Scooter’ı 12 dakika kullanan bir kişi kaç TL öder?',10+5*12,[60,65,75,84,55,80],'5 dakikada ücret 35 − 10 = 25 TL artıyor, yani dakikası 5 TL. y = 5x + 10 → x = 12 için 70 TL.',S(470,216,f))
# 2 carpan: disli
def disli(cx,cy,r,n,c,s,a0=0):
    P=[]
    for i in range(n):
        for d,rr in((-.30,r-5),(-.16,r+6),(.16,r+6),(.30,r-5)): t=a0+(i+d)*2*math.pi/n; P.append((cx+rr*math.cos(t),cy+rr*math.sin(t)))
    return pg(P,c,s,1.6)+ci(cx,cy,8,'#fff',s,2)
r1,r2=57,95; f=disli(110,108,r1,18,A,M)+disli(110+r1+r2+2,108,r2,30,TA,T,math.pi/30)
f+=pg([(110+r1-8,108),(110+r1-24,101),(110+r1-24,115)],R,R,1)+pg([(110+r1+12,108),(110+r1+28,101),(110+r1+28,115)],R,R,1)+tx(110,80,'18 diş',14)+tx(272,70,'30 diş',14,G)
o=math.lcm(18,30)
E.k('Çarpanlar ve Katlar','Birbirini döndüren iki dişli çarktan küçüğünün 18, büyüğünün 30 dişi vardır. Çarkların üzerindeki kırmızı oklar başlangıçta şekildeki gibi karşı karşıyadır.','Okların ilk kez yeniden aynı yerde karşı karşıya gelmesi için küçük çark kaç tur dönmelidir?',o//18,[2,3,4,6,15],'EKOK(18, 30) = 90 diş geçmelidir. Küçük çark 90 ÷ 18 = 5 tur döner.',S(400,216,f))
# 3 ucgen: kenar acisi
import itertools as it
ang_={'ABD':(65,60,55),'BCD':(58,60,62)}
BD=1; AB=math.sin(math.radians(55))/math.sin(math.radians(65)); AD=math.sin(math.radians(60))/math.sin(math.radians(65)); BC=math.sin(math.radians(62))/math.sin(math.radians(60)); CD=math.sin(math.radians(58))/math.sin(math.radians(60))
W_={'AB':AB,'AD':AD,'BD':BD,'BC':BC,'CD':CD}; assert max(W_,key=W_.get)=='BC'
k=215; B=(60,200); D=(60+k*math.cos(math.radians(52)),200-k*math.sin(math.radians(52)))
def pt(o,a,d): return (o[0]+d*k*math.cos(math.radians(a)),o[1]-d*k*math.sin(math.radians(a)))
Cc=pt(B,52-58,BC); Aa=pt(B,52+60,AB)
f=pg([Aa,B,D],'#e3f3df',Y,0)+pg([B,Cc,D],'#eef7e8',Y,0)+''.join(ln(*p,*q,'#b98a5a',6)+ln(*p,*q,'#fff2dc',2,'6 5') for p,q in((Aa,B),(B,D),(D,Aa),(B,Cc),(Cc,D)))
f+=ang(B,52,112,26,'60°',45)+ang(B,-6,52,34,'58°',54)+ang(Aa,-68,-3,22,'65°',42)+ang(Cc,114,174,24,'60°',44)
for n_,p,dx,dy in(('A',Aa,-14,-6),('B',B,-18,8),('C',Cc,16,10),('D',D,12,-8)): f+=ci(*p,5,L,L)+tx(p[0]+dx,p[1]+dy+5,n_,15)
E.k('Üçgenler','Bir parkta A, B, C ve D noktalarını birleştiren beş yürüyüş yolu ve bu yollar arasındaki bazı açılar şekilde gösterilmiştir.','Bu yolların en uzunu hangisidir?','BC yolu',['AD yolu','BD yolu','CD yolu'],'ABD üçgeninde D açısı 55°; en uzun kenar 65°’nin karşısındaki BD’dir. BCD üçgeninde D açısı 62°; en uzun kenar bunun karşısındaki BC’dir. BC > BD olduğundan en uzun yol BC’dir.',S(400,240,f).replace('viewBox="0 0 400 240" width="400"','viewBox="-50 0 420 240" width="420"'),True)
# 4 cebir
f=rc(60,14,150,150,A,M,2.4)+tx(135,86,'eski pano',14)+tx(135,186,'97 cm',14)+arrow(230,90,276,90)+rc(296,8,162,162,TA,T,2.4)+tx(377,92,'yeni pano',14,G)+tx(377,192,'103 cm',14,G)
E.k('Cebirsel İfadeler ve Özdeşlikler','Bir okulun kare biçimindeki duyuru panosu, kenarı daha uzun olan kare biçimindeki yeni bir panoyla değiştiriliyor.','Panonun alanı kaç santimetrekare artmıştır?',103**2-97**2,[600,900,1236,1800,36],'103² − 97² = (103 − 97)(103 + 97) = 6 · 200 = 1200 cm².',S(510,202,f))
# 5 olasilik
r_=[['Renk / Numara','37','38','39'],['Siyah',4,6,5],['Beyaz',7,5,3]]
E.k('Olasılık','Bir mağazanın deposundaki 30 ayakkabı kutusunun renk ve numaralara göre dağılımı tabloda verilmiştir. Önce 37 numaralı ayakkabıların tamamı satılıyor. Sonra depodan rastgele bir kutu alınıyor.','Alınan kutudaki ayakkabının siyah olma olasılığı kaçtır?',fr(11,19),[fr(1,2),fr(11,30),fr(8,19),fr(15,19),fr(12,19)],'37 numaralar satılınca 30 − 11 = 19 kutu kalır. Siyahlar 6 + 5 = 11 kutudur: 11/19.',table(r_).replace('class="vt"','class="vt by"'))
# 6 silindir
def sil(cx,y,rx,h,f1,s): ry=rx*.28; return path(f'M{cx-rx} {y}v{h}a{rx} {ry} 0 0 0 {2*rx} 0v{-h}z',f1,s,2.2)+f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" stroke="{s}" stroke-width="2.2"/>'
f=f'<ellipse cx="140" cy="140" rx="112" ry="24" fill="#eef3f4" stroke="#7a9da5" stroke-width="2"/>'+sil(140,60,84,76,'#ffe9d2',T)+''.join(ci(140+58*math.cos(a*math.pi/4),60+14*math.sin(a*math.pi/4),5,R,'#8f1f1f',1.2) for a in range(8))+ln(140,60,224,60,G,1.8,'5 4')+ci(140,60,2.5,G,G)+ln(196,58,232,22,'#888',1.2)+tx(262,22,'10 cm',13.5,G)+dim(40,60,40,136,'8 cm',-28,5)
f+=arrow(268,96,304,96)+rc(322,66,220,64,'#8a5a3a','#5b3a16',2.2)+rc(526,66,16,64,'#b98a5a','#5b3a16',1.6)+dim(526,54,542,54,'2 cm',0,-7)+dim(558,66,558,130,'8 cm',30,5)+tx(424,103,'çikolata şerit',14,'#fff')
E.k('Geometrik Cisimler','Dik dairesel silindir biçimindeki bir pastanın yan yüzü, dikdörtgen biçimindeki çikolata bir şeritle tamamen kaplanıyor. Şeridin iki ucu 2 cm üst üste gelmektedir.','Şeridin bir yüzünün alanı kaç santimetrekaredir? (π yerine 3 alınız.)',(60+2)*8,[256,464,480,512,816,2416],'Taban çevresi 2 · 3 · 10 = 60 cm. Şeridin uzunluğu 60 + 2 = 62 cm, alanı 62 · 8 = 496 cm².',S(610,172,f).replace('viewBox="0 0 610 172" width="610"','viewBox="-10 0 620 172" width="620"'),True)
# 7 uslu
f=ci(60,95,13,M,M)
ys=[30,95,160]
for y in ys:
    f+=ln(73,95,207,y,'#7a9da5',1.8)+ci(220,y,11,T,T)
    for d in(-19,0,19): f+=ln(231,y,369,y+d,'#b9c9cc',1.4)+ci(378,y+d,7,'#1FA463','#1FA463')
f+=tx(60,208,'başlangıç',13)+tx(220,208,'1. tur: 3 kişi',13)+tx(378,208,'2. tur: 9 kişi',13)+tx(440,100,'…',24)
E.k('Üslü İfadeler','Bir yardım kampanyasını duyurmak için bir kişi 3 arkadaşını arıyor. Her turda, bir önceki turda aranan kişilerin her biri daha önce aranmamış 3 kişiyi arıyor.','Kaçıncı turda 9⁴ kişi aranır?',8,[4,6,9,12,16],'n. turda 3ⁿ kişi aranır. 9⁴ = (3²)⁴ = 3⁸ olduğundan 8. tur.',S(480,216,f))
# 8 esitsizlik
n=[n for n in range(1,50) if 60*n>340+15*n][0]
def bil(x,a,b,c,s): return rc(x,10,220,110,c,s,2.2,10)+ln(x+156,18,x+156,112,s,1.6,'4 5')+tx(x+78,48,a,14.5,L)+''.join(tx(x+78,74+i*21,t,13.5,G) for i,t in enumerate(b))+tx(x+188,72,'BİLET' if len(b)==1 else 'KART',13,s)
f=bil(20,'Tek giriş',['60 TL'],'#fff',M)+bil(290,'Müze kartı',['kart 340 TL','her giriş 15 TL'],TA,T)
E.k('Eşitsizlikler','Bir müzeye tek girişlik biletle ya da bir yıl geçerli müze kartıyla girilebiliyor. Ücretler şekilde verilmiştir.','Bir yılda en az kaç kez müzeye giden bir kişi için müze kartı almak daha ucuz olur?',n,[6,7,9,10,23],'60x > 340 + 15x → 45x > 340 → x > 7,5…  En az 8 giriş.',S(530,130,f))
# 9 benzerlik
f=rc(16,108,34,16,'#444','#222',2,3)+pg([(50,104),(62,96),(62,136),(50,128)],'#777','#222')+pg([(62,116),(450,16),(450,216)],'#fff3c4','#fff3c4',0)
y1=lambda x:116-(x-62)*100/388; y2=lambda x:116+(x-62)*100/388; xo=62+388/5
f+=rc(450,6,14,220,'#c9c2b4','#8a8272',2)+ln(xo,y1(xo),xo,y2(xo),'#333',7)+ln(450,16,450,216,'#333',7)+ln(62,116,450,16,'#c79a10',1.4,'5 4')+ln(62,116,450,216,'#c79a10',1.4,'5 4')
f+=tx(xo+36,112,'cetvel',13)+tx(xo+36,130,'12 cm',13.5,G)+tx(420,122,'gölge',13)+dim(62,246,xo,246,'40 cm',0,19)+dim(62,280,450,280,'200 cm',0,-7)
E.k('Eşlik ve Benzerlik','Karanlık bir odada, el fenerinin 40 cm önünde yere dik duran 12 cm’lik bir cetvel, fenerden 200 cm uzaktaki duvarda şekildeki gibi gölge oluşturuyor. Cetvel ve duvar birbirine paraleldir.','Duvardaki gölgenin uzunluğu kaç santimetredir?',60,[36,48,72,80,52],'Işınların oluşturduğu üçgenler benzerdir: 12/x = 40/200 → x = 60 cm.',S(500,290,f),True)
# 10 veri
a_=[50,40,30]; b_=[35,45,40]; assert sum(a_)==sum(b_)==120 and F(40,120)*360==120 and a_[1]+b_[1]==85 and F(50,120)*360==150
g0,X,Yy=graf(60,180,330,140,3,60,'','kütle (kg)',(),(10,20,30,40,50))
f=''.join(ln(60,Yy(t),385,Yy(t),'#d5dbf0',1) for t in(10,20,30,40,50))+g0
for i,(p,q,n_) in enumerate(zip(a_,b_,['kâğıt','plastik','cam'])):
    x=80+i*108; f+=rc(x,Yy(p),32,180-Yy(p),M,L,1.4)+rc(x+34,Yy(q),32,180-Yy(q),T,L,1.4)+tx(x+16,Yy(p)-5,p,12)+tx(x+50,Yy(q)-5,q,12)+tx(x+33,198,n_,13)
f+=rc(440,60,18,14,M,L,1.4)+tx(466,72,'8-A',13,L,'start')+rc(440,86,18,14,T,L,1.4)+tx(466,98,'8-B',13,L,'start')
E.p('Veri Analizi','İki sınıfın geri dönüşüm için topladığı atıkların kütleleri grafikte verilmiştir.','Buna göre aşağıdakilerden hangisi <u>yanlıştır</u>?',['İki sınıfın topladığı atıkların toplam kütleleri eşittir.','8-A için çizilen daire grafiğinde kâğıdı gösteren dilim 180°’dir.','8-B için çizilen daire grafiğinde camı gösteren dilim 120°’dir.','İki sınıf toplam 85 kg plastik toplamıştır.'],'8-A için çizilen daire grafiğinde kâğıdı gösteren dilim 180°’dir.','8-A’da kâğıt 50/120 · 360° = 150° olur; B yanlıştır. 8-B’de cam 40/120 · 360° = 120°, toplamlar 120 kg, plastik 40 + 45 = 85 kg.',S(520,206,f))
# 11 maden
f=rc(20,40,470,190,'#d9b98c','#b98a5a',0)+rc(20,30,470,12,'#8cc474','#5a9a45',0)+rc(120,24,54,206,'#3c2a1a','#3c2a1a',0)+pg([(110,30),(147,-2+4),(184,30)],'#9aa9ad',L,2)+ln(147,8,147,168,'#c3ced1',2)+rc(132,168,30,26,'#ffd84d',L,1.8,3)
for y,d_,s_ in((72,'200 m','21 °C'),(120,'500 m','30 °C'),(210,'1200 m','?')): f+=ln(174,y,220,y,'#3c2a1a',1.6,'5 4')+tx(262,y+5,d_,14.5,'#3c2a1a')+rc(320,y-15,84,30,'#fff',T,2,6)+tx(362,y+6,s_,15,G)
f+=tx(262,24,'derinlik',13)+tx(362,24,'sıcaklık',13)
assert (30-21)*100//300==3 and 21+10*3==51
E.k('Doğrusal Denklemler','Bir maden kuyusunda sıcaklık, yer yüzeyinden derine inildikçe doğrusal olarak artmaktadır. Kuyunun iki derinliğinde ölçülen sıcaklıklar şekilde verilmiştir.','1200 metre derinlikte sıcaklık kaç °C olur?',51,[42,45,48,57,60,72],'300 metrede 9 °C, yani her 100 metrede 3 °C artıyor. 500 metreden 700 metre daha inilince 7 · 3 = 21 °C artar: 30 + 21 = 51 °C.',S(500,232,f))
# 12 donusum
f,X,Yy=ekn(22,140,130,5)
P=[(-4,1),(-2,1),(-1,2),(-5,2)]; f+=pg([(X(a),Yy(b)) for a,b in P],'#ffc27a',T,2)+ln(X(-3),Yy(2),X(-3),Yy(4),L,2.4)+pg([(X(-3),Yy(4)),(X(-3),Yy(3)),(X(-2),Yy(3))],'#fff',T,2)+ci(X(-3),Yy(4),4.5,R,R)+tx(X(-3)-12,Yy(4)-2,'K',15,R)
E.k('Dönüşüm Geometrisi','Bir çizim programında yapılan yelkenlinin direğinin ucu K noktasıdır. Yelkenlinin önce y eksenine göre yansıması alınıyor, sonra oluşan görüntü 6 birim aşağı ötelenmiştir.'.replace('alınıyor, sonra oluşan görüntü 6 birim aşağı ötelenmiştir','alınıyor, sonra görüntü 6 birim aşağı öteleniyor'),'Son durumda K noktasının koordinatları ne olur?','(3, −2)',['(−3, −2)','(3, −10)','(−3, 2)'],'K(−3, 4) → y eksenine göre yansıma (3, 4) → 6 birim aşağı (3, −2).',S(290,264,f),True)
# 13 kok
u=30; f=rc(60,20,162,162,A,M,2.4)+rc(222,74,108,108,A,M,2.4)+rc(222,20,108,54,'#d7efc9',Y,2.4)+tx(141,106,'45 m²',15)+tx(276,134,'20 m²',15)+tx(276,52,'çiçeklik',14,'#12703f')
E.k('Kareköklü İfadeler','Bir teras, alanları 45 m² ve 20 m² olan kare biçiminde iki bölümden oluşuyor. Terası dikdörtgene tamamlayan boş köşe çiçeklik yapılacaktır.','Çiçekliğin alanı kaç metrekaredir?',10,[5,15,25,12.5 and 20],'Karelerin kenarları 3√5 m ve 2√5 m. Çiçekliğin kenarları 2√5 ve 3√5 − 2√5 = √5 m: 2√5 · √5 = 10 m².',S(390,196,f))
# 14 pisagor
def bina(x,w,h,c): return rc(x,210-h,w,h,c,L,2)+''.join(rc(x+10+i*22,210-h+12+j*26,12,14,'#fff','#7a9da5',1.2) for i in range((w-8)//22) for j in range(int((h-20)//26)))
u=6; f=ground(30,430,210)+bina(60,76,20*u,'#ffe0bf')+bina(136+15*u*1.4,76,28*u,'#ffe0bf')
x1,x2=136,136+15*u*1.4; f+=ln(x1,210-20*u,x2,210-28*u,'#222',3)+dim(x1,222+10,x2,222+10,'15 m',0,19)+dim(44,210,44,210-20*u,'20 m',-26,5)+dim(x2+92,210,x2+92,210-28*u,'28 m',30,5)
E.k('Üçgenler','Yükseklikleri 20 m ve 28 m olan, yere dik iki bina arasındaki uzaklık 15 m’dir. Binaların çatılarının birbirine bakan köşeleri arasına, şekildeki gibi gergin bir kablo çekiliyor.','Kablonun uzunluğu kaç metredir?',17,[8,15,16,20,23],'Dik üçgenin dik kenarları 15 m ve 28 − 20 = 8 m. 15² + 8² = 289 = 17² → 17 m.',S(440,256,f).replace('viewBox="0 0 440 256" width="440"','viewBox="-20 0 480 256" width="480"'),True)
# 15 piramit
f=pg([(60,170),(200,200),(300,150),(180,30)],'#ffe9d2',T,0)+pg([(60,170),(200,200),(180,30)],'#ffd3a3',T)+pg([(200,200),(300,150),(180,30)],'#ffbf80',T)+ln(60,170,160,120,T,1.8,'6 5')+ln(160,120,300,150,T,1.8,'6 5')+ln(160,120,180,30,T,1.8,'6 5')+ln(180,160,180,30,L,1.8,'5 4')+ci(180,160,3,L,L)+tx(164,104,'4 m',13.5)+tx(124,206,'6 m',14,G)+tx(262,192,'6 m',14,G)
tot=36+4*F(6*5,2)
E.k('Geometrik Cisimler','Kare dik piramit biçimindeki bir çadırın taban kenarı 6 m, yüksekliği 4 m’dir. Çadırın yan yüzleri ve tabanı kumaştan yapılacaktır.','Bu çadır için kaç metrekare kumaş gerekir?',int(tot),[60,72,84,132,144],'Yan yüz yüksekliği: 3² + 4² = 5² → 5 m. Yan yüzler 4 · (6 · 5)/2 = 60 m², taban 36 m². Toplam 96 m².',S(360,222,f),True)
# 16 cebir
f=pg([(50,20),(190,20),(190,102),(132,102),(132,160),(50,160)],A,M,2.4)+kesik(132,102,58,58)+ln(132,102,132,20,R,2,'6 4')+tx(161,136,'b²',15)+tx(38,95,'a',15)+tx(161,178,'b',15)+tx(90,95,'I',16)+tx(161,65,'II',16)+arrow(216,90,262,90)+rc(290,49,198,82,A,M,2.4)
f=f.replace(rc(290,49,198,82,A,M,2.4),rc(284,56,140,82,A,M,2.4)+rc(424,56,58,82,A,M,2.4))+tx(354,102,'I',16)+tx(453,102,'II',16)+dim(284,154,482,154,'24 cm',0,19)+dim(496,56,496,138,'10 cm',32,5)
E.k('Cebirsel İfadeler ve Özdeşlikler','Kenarı a cm olan kare biçimindeki bir kartonun köşesinden, kenarı b cm olan bir kare kesilip atılıyor. Kalan karton kırmızı çizgiden kesiliyor ve I ile II numaralı parçalar birleştirilerek şekildeki dikdörtgen elde ediliyor.','Atılan karenin alanı kaç santimetrekaredir?',49,[25,36,100,289,64],'Dikdörtgenin kenarları a + b = 24 ve a − b = 10. a = 17, b = 7; atılan karenin alanı 7² = 49 cm².',S(560,186,f))
# 17 esitsizlik
E.k('Eşitsizlikler','Üç ürünün bozulmadan saklanabileceği sıcaklıklar tabloda verilmiştir. Bu üç ürün aynı dolaba konulacaktır.','Dolabın sıcaklığı (t) hangi aralıkta olmalıdır?','3 ≤ t < 5',['2 ≤ t ≤ 6','3 ≤ t ≤ 5','2 ≤ t < 8'],'Süt 2 ≤ t ≤ 6, peynir 3 ≤ t < 8, et t < 5 ister. Üçünü birden sağlayan aralık 3 ≤ t < 5.',table([['Ürün','Saklama sıcaklığı (°C)'],['Süt','en az 2, en çok 6'],['Peynir','en az 3, 8’den düşük'],['Et','5’ten düşük']]).replace('class="vt"','class="vt by"'))
# 18 dogrusal: masalar
def ms(x,n):
    b=''
    for i in range(n): b+=rc(x+i*62,56,62,42,'#ffe0bf',W1,2)+''.join(ci(x+i*62+d,y,8,A,M,2) for d in(17,45) for y in(42,112))
    return b+ci(x-14,77,8,A,M,2)+ci(x+n*62+14,77,8,A,M,2)
n=(74-2)//4
f=ms(30,1)+ms(150,2)+ms(334,3)+tx(61,146,'1 masa',13.5)+tx(212,146,'2 masa',13.5)+tx(427,146,'3 masa',13.5)
f=f
E.k('Doğrusal Denklemler','Bir düğün salonunda masalar şekildeki gibi uç uca eklenip çevrelerine sandalyeler konuyor.','Bu düzenle 74 kişinin oturması için kaç masa uç uca eklenmelidir?',n,[13,16,17,19,24],'n masada 4n + 2 kişi oturur. 4n + 2 = 74 → n = 18.',S(560,156,f).replace('viewBox="0 0 560 156"','viewBox="0 24 560 132"').replace('height="156"','height="132"'))
# 19 bilimsel
t=2*45*10**7/(3*10**5)/60; assert t==50
f=rc(0,0,560,130,'#0d2f36','#0d2f36',1,8)+ci(70,66,34,'#3d9bd6','#cfe9f7',2)+path('M50 50q14 -12 28 -4q4 12 -10 14q-14 6 -18 -10zM72 78q14 -8 20 4q-8 14 -18 8z','#5fbf6a','#5fbf6a',1)+rc(452,54,26,24,'#d9dde0','#fff',1.6,3)+rc(414,58,34,16,'#4aa3c7','#fff',1.4)+rc(482,58,34,16,'#4aa3c7','#fff',1.4)+ln(120,52,396,52,'#ffd84d',2.4)+pg([(404,52),(394,47),(394,57)],'#ffd84d','#ffd84d')+ln(128,82,404,82,'#8fe3d3',2.4)+pg([(120,82),(130,77),(130,87)],'#8fe3d3','#8fe3d3')+tx(260,40,'4,5 · 10⁸ km',15,'#fff')
f+=''.join(ci(a,b,1.4,'#fff','#fff',0) for a,b in((150,20),(220,112),(330,18),(380,108),(540,24),(20,14),(300,100)))
E.k('Üslü İfadeler','Dünya’dan 4,5 · 10⁸ km uzaktaki bir uzay aracına radyo sinyali gönderiliyor. Sinyal araca ulaştığı anda araç aynı hızla bir yanıt sinyali gönderiyor. Sinyallerin hızı saniyede 3 · 10⁵ km’dir.','Sinyalin gönderilmesinden kaç dakika sonra yanıt Dünya’ya ulaşır?',50,[15,25,30,75,150],'(4,5 · 10⁸) ÷ (3 · 10⁵) = 1,5 · 10³ = 1500 saniye. Gidiş-dönüş 3000 saniye = 50 dakika.',S(560,130,f))
# 20 dönüsüm yerine: eşlik/karekök? -> koni acinimi
E20=(216*2*20)//360//2; assert E20==12
f=wedge(120,112,100,-18,198,'#ffd3a3',T).replace('stroke="#fff"','')+tx(120,92,'216°',15,G)+tx(196,128,'20 cm',13.5)+arrow(250,100,296,100)+pg([(330,180),(400,20),(470,180)],'#ffd3a3',T,2.2)+f'<ellipse cx="400" cy="180" rx="70" ry="18" fill="#ffe9d2" stroke="{T}" stroke-width="2.2"/>'+ln(400,180,470,180,L,2)+tx(436,174,'?',15)+tx(456,92,'20 cm',13.5)
E.k('Geometrik Cisimler','Yarıçapı 20 cm, merkez açısı 216° olan daire dilimi biçimindeki bir karton, kenarları üst üste gelmeden birleştirilerek koni biçiminde bir parti şapkası yapılıyor.','Şapkanın taban yarıçapı kaç santimetredir?',12,[8,10,15,16,18],'Dilimin yayı koninin taban çevresine eşittir: 216/360 · 2π · 20 = 2πr → r = 12 cm.',S(520,206,f),True)
if __name__=='__main__': E.build()
