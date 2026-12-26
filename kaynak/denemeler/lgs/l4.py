from lp import *
E=Lgs(4,'','#6A56C2',9)
GO='#fff1e3'
def vb(s,x,y,w,h): return re.sub(r'viewBox="[^"]*" width="[^"]*" height="[^"]*"',f'viewBox="{x} {y} {w} {h}" width="{w}" height="{h}"',s,count=1)
# 1 uslu: turnuva
m=32+16+8
f=''
for i in range(8): f+=rc(20,8+i*24,84,18,A,M,1.4,3)
for i in range(4): f+=rc(150,20+i*48,84,18,A,M,1.4,3)+path(f'M104 {17+i*48}h22v24h-22M126 {29+i*48}h24',s='#7a9da5',k=1.6)
for i in range(2): f+=rc(280,44+i*96,84,18,A,M,1.4,3)+path(f'M234 {29+i*96}h22v48h-22M256 {53+i*96}h24',s='#7a9da5',k=1.6)
f+=tx(62,216,'2⁶ oyuncu',13.5)+tx(192,216,'2⁵ oyuncu',13.5)+tx(322,216,'2⁴ oyuncu',13.5)+tx(400,100,'…',24)+tx(62,204,'⋮',12)
E.k('Üslü İfadeler','2⁶ oyuncunun katıldığı bir masa tenisi turnuvasında her turda oyuncular ikişerli eşleşiyor, maçı kaybeden eleniyor. Turnuvanın bir bölümü şekilde gösterilmiştir.','Geriye 2³ oyuncu kalana kadar toplam kaç maç oynanır?',m,[24,32,48,60,63],'Her maçta bir oyuncu elenir. 2⁶ − 2³ = 64 − 8 = 56 oyuncu elendiği için 56 maç oynanır (32 + 16 + 8).',S(430,224,f))
# 2 carpan boncuk
g=math.gcd(math.gcd(24,36),60); n=24//g+36//g+60//g
def kase(x,c,s,t): return ''.join(ci(x+a,60-b,9,c,s,1.6) for a,b in((-34,0),(-14,2),(8,0),(28,1),(-24,17),(-3,18),(18,17),(-12,33),(8,33)))+path(f'M{x-56} 58h112a56 50 0 0 1 -112 0z','#eef3f4','#7a9da5',2.2)+tx(x,88,t,13.5)
f=kase(90,'#4aa3c7','#1e6a8a','24 mavi')+kase(250,'#fff','#7a9da5','36 beyaz')+kase(410,'#ff9f45','#c45e07','60 turuncu')
E.k('Çarpanlar ve Katlar','Bir tasarımcı kâselerdeki boncukların tamamını kullanarak birbirinin aynısı olan bileklikler yapacaktır. Olabildiğince çok bileklik yapmak istiyor.','Bir bileklikte toplam kaç boncuk bulunur?',n,[5,6,12,20,30],'EBOB(24, 36, 60) = 12 bileklik. Bir bileklikte 2 mavi, 3 beyaz, 5 turuncu, toplam 10 boncuk olur.',S(500,120,f))
# 3 dogrusal: balonlar
f0,X,Yy=graf(70,200,330,160,16,66,'süre (dk)','yükseklik (m)',(10,15),(12,32,60))
f=f0+ln(X(0),Yy(60),X(15),Yy(0),M,3.2)+ln(X(0),Yy(12),X(15.4),Yy(42.8),T,3.2)+ln(X(0),Yy(32),X(10),Yy(32),'#7a9da5',1.3,'5 4')+ln(X(10),Yy(0),X(10),Yy(32),'#7a9da5',1.3,'5 4')+ci(X(10),Yy(32),4.5,T,T)
bl=lambda x,y,c,s,n_:ci(x,y,15,c,s,1.8)+path(f'M{x-8} {y+13}l4 11h8l4 -11','none',s,1.4)+rc(x-5,y+24,10,7,'#c79a4a','#5b3a16',1.2)+tx(x,y+5,n_,13,'#fff')
f+=bl(X(5),Yy(60),M,L,'A')+bl(X(14),Yy(57),T,G,'B')
t=[t for t in range(16) if 60-4*t==12+2*t][0]; assert 60-4*t==28
E.k('Doğrusal Denklemler','Sabit hızla alçalan A balonu ile aynı anda sabit hızla yükselen B balonunun yerden yüksekliklerinin zamana göre değişimi doğrusal grafiklerde verilmiştir.','İki balon aynı yüksekliğe geldiğinde yerden kaç metre yüksektedir?',28,[20,24,26,30,32,36],'A: y = 60 − 4x, B: y = 12 + 2x. 60 − 4x = 12 + 2x → x = 8. Yükseklik 60 − 32 = 28 m.',S(520,226,f))
# 4 kok formul
f=ground(40,400,214)+rc(70,24,110,190,'#ffe0bf',L,2)+''.join(rc(84+i*32,40+j*30,18,16,'#fff','#7a9da5',1.2) for i in range(3) for j in range(6))+rc(180,30,30,6,L,L)+rc(180,143,30,6,L,L)+ci(204,22,8,R,'#8f1f1f',2)+ci(204,135,8,'#4aa3c7','#1e6a8a',2)+dim(240,214,240,30,'125 m',38,5)+dim(318,214,318,143,'45 m',34,5)+ln(212,30,240,30,'#888',1.2,'4 4')+ln(212,143,318,143,'#888',1.2,'4 4')
E.k('Kareköklü İfadeler','<p><b>Bilgi:</b> h metre yükseklikten bırakılan bir cisim, hava direnci önemsenmezse yaklaşık √<span style="border-top:1.4px solid">h ÷ 5</span> saniyede yere düşer.</p><p>Bir binanın iki balkonundan şekildeki toplar aynı anda bırakılıyor.</p>','Kırmızı top, mavi toptan kaç saniye sonra yere düşer?',int(math.sqrt(125/5)-math.sqrt(45/5)),[1,3,4,5,16],'√(125 ÷ 5) = √25 = 5 saniye, √(45 ÷ 5) = √9 = 3 saniye. Fark 2 saniye.',S(400,226,f))
# 5 ucgen katlama
AA,BB,CC=(170,20),(50,190),(400,190); D=((BB[0]+CC[0])/2,190)
c_=math.dist(AA,BB); b_=math.dist(AA,CC); N=(BB[0]+(CC[0]-BB[0])*c_/(b_+c_),190); H=(170,190); assert H[0]<N[0]<D[0]
f=pg([AA,BB,CC],'#fff6ec',T,2.4)+ln(*AA,*H,M,2.2,'7 5')+ln(*AA,*N,R,2.2,'7 5')+ln(*AA,*D,Y,2.2,'7 5')
for n_,p,dx,dy in(('A',AA,0,-9),('B',BB,-14,6),('C',CC,14,6),('H',H,0,20),('N',N,0,20),('D',D,0,20)): f+=tx(p[0]+dx,p[1]+dy,n_,15)
E.k('Üçgenler','<p>Bir ABC üçgeni biçimindeki kâğıt üç kez katlanıp açılıyor:</p><p>• AB kenarı AC’nin üzerine gelecek şekilde katlanıyor; kat izi [AN].<br>• B köşesi C’nin üzerine getirilip BC’deki D noktası bulunuyor; A ile D birleştiriliyor.<br>• BC kendi üzerine, kat izi A’dan geçecek şekilde katlanıyor; kat izi [AH].</p>','[AN], [AD] ve [AH] sırasıyla üçgenin hangi elemanlarıdır?','açıortay, kenarortay, yükseklik',['kenarortay, açıortay, yükseklik','açıortay, yükseklik, kenarortay','yükseklik, kenarortay, açıortay'],'[AN] A açısını iki eş açıya böler: açıortay. D, BC’nin orta noktasıdır: kenarortay. BC kendi üzerine katlanınca kat izi BC’ye dik olur: yükseklik.',vb(S(440,214,f),0,-6,440,222),True)
# 6 olasilik
p=[x for x in range(1,40) if F(x,9+x)==F(2,5)][0]; ek=[e for e in range(20) if 5+e>p][0]; assert (p,ek)==(6,2)
me=lambda x,y,c,s:ci(x,y,11,c,s,1.8)+ln(x,y-11,x+3,y-17,'#5b3a16',2)
f=path('M92 62a93 58 0 0 1 186 0','none',W1,7)+path('M60 62h250l-26 92h-198z','#e8cfa6',W1,2.4)+''.join(ln(80+i*26,64,92+i*22,152,'#c9a468',1.6) for i in range(9))+''.join(ln(62+i*5,80+i*18,308-i*5,80+i*18,'#c9a468',1.6) for i in range(4))+rc(56,54,258,14,'#d9b98c',W1,2,5)+''.join(me(360,30+i*44,c,s)+tx(382,35+i*44,t_,15,L,'start') for i,(c,s,t_) in enumerate((('#d93a3a','#8f1f1f','5 elma'),('#b7d34a','#6f8a1c','4 armut'),('#ff9f45','#c45e07','? portakal'))))
E.k('Olasılık','Bir sepette 5 elma, 4 armut ve bir miktar portakal vardır. Sepetten rastgele alınan bir meyvenin portakal olma olasılığı '+fr(2,5)+'’tir.','Sepete en az kaç elma eklenirse, rastgele alınan meyvenin elma olma olasılığı portakal olma olasılığından fazla olur?',ek,[1,3,4,6,7],'Portakal sayısı x: x/(9 + x) = 2/5 → x = 6. Elma sayısı 6’dan çok, en az 7 olmalı: 7 − 5 = 2 elma.',S(490,162,f))
# 7 cebir karolari
f=rc(40,10,96,96,'#9ed9e3',M,2)+tx(88,64,'x²',17)
for i in range(6): f+=rc(166+i*34,10,24,96,'#ffc27a',T,2)+tx(178+i*34,63,'x',15)
for i in range(5): f+=rc(394+(i%3)*32,30+(i//3)*32,24,24,'#c9ecd6',Y,2)+tx(406+(i%3)*32,47+(i//3)*32,'1',13)
f+=ln(40,120,64,120,L,0)
E.k('Cebirsel İfadeler ve Özdeşlikler','Şekildeki cebir karolarının üzerinde alanları yazmaktadır. Bu karoların tamamı ile birkaç tane daha 1 birimkarelik karo kullanılarak, boşluk kalmayacak ve karolar üst üste gelmeyecek şekilde bir kare oluşturulacaktır.','Bunun için en az kaç tane daha 1 birimkarelik karo gerekir?',9-5,[1,3,5,9,31],'x² + 6x + 9 = (x + 3)². Toplam 9 tane 1 birimkarelik karo gerekir; 5 tane var, 4 tane daha gerekir.',S(510,116,f))
# 8 silindir
def sil(cx,y,rx,h,f1,s,fy=None):
    ry=rx*.28; b=''
    if fy is not None: b+=path(f'M{cx-rx} {fy}V{y+h}a{rx} {ry} 0 0 0 {2*rx} 0V{fy}z','#eaf6fb','#7cc7ea',0)+f'<ellipse cx="{cx}" cy="{fy}" rx="{rx}" ry="{ry}" fill="#d3ecf7" stroke="#7cc7ea" stroke-width="1.6"/>'
    return (path(f'M{cx-rx} {y}v{h}a{rx} {ry} 0 0 0 {2*rx} 0v{-h}',f1,s,2.2) if fy is None else '')+b+(path(f'M{cx-rx} {y}v{h}a{rx} {ry} 0 0 0 {2*rx} 0v{-h}','none',s,2.2) if fy is not None else '')+f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{ry}" fill="{"none" if fy is not None else "#fff"}" stroke="{s}" stroke-width="2.2"/>'
f=rc(80,40,70,140,'#eaf6fb',M,2.2)+pg([(80,40),(104,18),(174,18),(150,40)],'#fff',M,2.2)+pg([(150,40),(174,18),(174,158),(150,180)],'#d3ecf7',M,2.2)+tx(115,116,'SÜT',18,M)+tx(115,200,'10 cm',13.5,G)+tx(184,178,'6 cm',13.5,G,'start')+dim(62,40,62,180,'20 cm',-32,5)+arrow(226,110,276,110)+sil(370,30,54,140,'#fff',L,78)+ln(370,170,424,170,G,1.8,'4 3')+ci(370,170,2.5,G,G)+tx(398,163,'5 cm',13,G)+dim(446,170,446,78,'?',14,5)
E.k('Geometrik Cisimler','Dikdörtgenler prizması biçimindeki tam dolu bir süt kutusunun tamamı, taban yarıçapı 5 cm olan dik dairesel silindir biçimindeki boş bir sürahiye boşaltılıyor.','Sürahideki sütün yüksekliği kaç santimetre olur? (π yerine 3 alınız.)',10*6*20//75,[8,12,15,20,18],'Kutunun hacmi 10 · 6 · 20 = 1200 cm³. 3 · 5² · h = 1200 → 75h = 1200 → h = 16 cm.',vb(S(480,210,f),-14,8,494,200),True)
# 9 esitsizlik
n=(1200-80-9*35)//35; assert (1200-80-9*35)%35==0
f=ground(30,540,150)+rc(60,60,230,60,'#d9dde0',L,2.2,3)+pg([(290,60),(340,60),(366,90),(366,120),(290,120)],'#9cc3ca',L,2.2)+pg([(300,68),(334,68),(350,90),(300,90)],'#fff',L,1.6)+''.join(ci(x,126,18,'#444','#222',2)+ci(x,126,7,'#ddd','#222',1.5) for x in(110,238,328))+''.join(rc(72+i*40,36-0,34,24,'#e8cfa6',W1,1.6,8) for i in range(5))+''.join(rc(92+i*40,12,34,24,'#e8cfa6',W1,1.6,8) for i in range(4))+rc(400,34,140,76,'#fffbe6','#c79a10',1.8,4)+tx(470,60,'en çok yük',13.5,'#476970')+tx(470,90,'1200 kg',18)
E.k('Eşitsizlikler','Bir kamyonetin taşıyabileceği en çok yük şekilde verilmiştir. Kamyonete 80 kg’lık sürücü binmiş ve her biri 35 kg olan 9 çuval yüklenmiştir.','Bu kamyonete aynı çuvallardan en çok kaç tane daha yüklenebilir?',n,[22,24,25,32,34],'80 + 35 · (9 + x) ≤ 1200 → 35x ≤ 805 → x ≤ 23.',S(570,162,f))
# 10 dogrusal koordinat
f,X,Yy=ekn(21,150,140,6)
f+=ln(X(-6),Yy(-1),X(6),Yy(5),'#7a9da5',7)+ln(X(-6),Yy(-1),X(6),Yy(5),'#fff',1.8,'8 6')+ci(X(-2),Yy(1),5.5,R,'#8f1f1f')+ci(X(4),Yy(4),5.5,M,L)+tx(X(-2)-34,Yy(1)-10,'hastane',13,R)+tx(X(4)-22,Yy(4)-10,'okul',13,M)
E.k('Doğrusal Denklemler','Bir şehir planında hastane ve okul, şekildeki doğrusal yolun üzerindedir. Aynı yolun üzerinde, x koordinatı 12 olan noktaya bir itfaiye binası yapılacaktır.','İtfaiye binasının y koordinatı kaç olur?',8,[5,6,7,9,10],'Hastane (−2, 1), okul (4, 4). Eğim 3/6 = 1/2; x okuldan sonra 8 birim artınca y 4 birim artar: 4 + 4 = 8.',vb(S(300,284,f),0,-10,300,294))
# 11 veri
assert F(200,600)*360==120
f=pie(140,105,96,[160,100,60,40],PC,['roman|160°','hikâye|100°','şiir|60°','diğer|40°'],.64)
E.k('Veri Analizi','Bir kitap kampanyasında toplanan 720 kitabın türlerine göre dağılımı daire grafiğinde verilmiştir. Romanlardan 120 tanesi bir köy okuluna gönderiliyor ve kalan kitaplar için yeni bir daire grafiği çiziliyor.','Yeni grafikte hikâye kitaplarını gösteren dilimin merkez açısı kaç derecedir?',120,[100,110,140,150,90],'720 · 100/360 = 200 hikâye kitabı var. Geriye 600 kitap kalır: 200/600 · 360° = 120°.',S(280,210,f))
# 12 benzerlik nehir
Ax,Cx=(70,30),(330,110)
A1=(80,34); B1=(80,130); 
k=6; O=(300,140); a=(60,140-0); 
f=rc(20,60,470,92,'#cfe9f7','#7cc7ea',0)+''.join(path(f'M{x} {y}q8 -6 16 0t16 0',s='#7cc7ea',k=1.6) for x,y in((150,90),(330,84),(400,120),(230,132),(60,120)))
P1=(120,60);P2=(120,152);P3=(120+20*9,152);P4=(P3[0]+8*9,152);P5=(P4[0],152+92*8/20)
f+=ln(*P1,*P5,R,2,'7 5')+ln(*P1,*P2,L,2.2)+ln(*P2,*P4,L,2.6)+ln(*P4,*P5,L,2.6)+rt(P2,P1,P3)+rt(P4,P3,P5)+ci(120,46,13,'#3f9d5a','#1f6b38',2)+rc(117,56,6,6,'#8a6a3c','#8a6a3c',0)
f+=tx(210,172,'20 m',14,G)+tx(P3[0]+34,146,'8 m',14,G)+tx(P5[0]+26,176,'6 m',14,G)+tx(104,110,'?',18)+''.join(ci(*p,4,L,L) for p in(P2,P3,P4,P5))+tx(108,170,'B',14)+tx(P3[0]-4,170,'C',14)+tx(P4[0]+12,150,'D',14)+tx(P5[0]+4,206,'E',14)+tx(98,40,'A',14)+tx(450,100,'nehir',14,'#1e78a8')
E.k('Eşlik ve Benzerlik','Bir nehrin genişliğini ölçmek isteyen öğrenciler, karşı kıyıdaki A ağacını kullanarak şekildeki noktaları işaretlemiştir. A, C, E noktaları ile B, C, D noktaları doğrusaldır; [AB] ve [DE], [BD]’ye diktir.','Nehrin genişliği (|AB|) kaç metredir?',15,[12,14,16,18,24],'ABC ve EDC üçgenleri benzerdir: |AB|/6 = 20/8 → |AB| = 15 m.',S(510,214,f),True)
# 13 uslu tablo
E.k('Üslü İfadeler','Bazı tohumların bir tanesinin yaklaşık kütlesi tabloda verilmiştir. Bir çiftçi 90 gramlık bir paket kekik tohumu alıyor.','Pakette yaklaşık kaç tane kekik tohumu vardır?','3·10⁵',['3·10³','3·10⁴','3·10⁶','2,7·10⁵','1,5·10⁵'],'90 ÷ (3 · 10⁻⁴) = 30 · 10⁴ = 3 · 10⁵ tane.',table([['Tohum','Bir tanesinin kütlesi (g)'],['Kekik','3 · 10⁻⁴'],['Çilek','6 · 10⁻⁴'],['Susam','3,6 · 10⁻³']]).replace('class="vt"','class="vt by"'))
# 14 pisagor pencere
f=rc(60,12,120,225*0+190,'#eef3f4','#7a9da5',10)+rc(70,22,100,187.5,'#cfe6ff',L,2.4)+ln(70,209.5,170,22,R,2.2,'7 5')
f=rc(50,20,144,192,'#cfe6ff',W1,8)+dim(50,232,194,232,'9 dm',0,19)+dim(32,20,32,212,'12 dm',-32,5)+f'<ellipse cx="340" cy="110" rx="100" ry="100" fill="#e8cfa6" stroke="{W1}" stroke-width="5"/>'+f'<circle cx="340" cy="110" r="84" fill="none" stroke="#c9a468" stroke-width="2"/>'+dim(240,232,440,232,'çap = ?',0,19)+tx(122,120,'pencere',14)+tx(340,115,'masa tablası',14)
E.k('Üçgenler','Kalınlığı önemsenmeyen daire biçimindeki bir masa tablası, boyutları 9 dm ve 12 dm olan dikdörtgen biçimindeki bir pencereden içeri alınacaktır. Tabla düz ya da eğik tutulabilir.','Tablanın çapı en çok kaç desimetre olabilir?',15,[12,13,14,16,18,21],'En geniş açıklık dikdörtgenin köşegenidir: 9² + 12² = 225 = 15² → 15 dm.',vb(S(480,258,f),-42,0,512,270),True)
# 15 kok siralama
sk={'Ela':('2√5',20),'Nur':('√19',19),'Can':('3√2',18),'Ege':('√21',21)}; srt=sorted(sk,key=lambda n:-sk[n][1]); assert srt[1]=='Ela'
f=rc(20,120,90,16,'#d9a35f',W1,1.6)+rc(110,120,460,40,'#f6e3b4','#d9b98c',1.6)+rc(20,136,90,24,'#e8cfa6',W1,1.6)+rc(104,118,8,20,'#fff',R,1.8)
for i,(n_,c) in enumerate(zip(sk,(M,T,'#8a4fbf',Y))): pass
f+=person(60,120,62,M)+path('M112 112q170 -96 330 6',s='#7a9da5',k=2.2).replace('/>',' stroke-dasharray="7 6"/>')+pg([(446,122),(436,110),(432,122)],'#7a9da5','#7a9da5')
E.k('Kareköklü İfadeler','Okuldaki uzun atlama yarışmasında dört öğrencinin en iyi dereceleri tabloda verilmiştir.','Yarışmayı ikinci bitiren öğrenci kimdir?','Ela',['Nur','Can','Ege'],'2√5 = √20, 3√2 = √18. Sıralama √21 > √20 > √19 > √18: Ege, Ela, Nur, Can.',table([['Öğrenci']+list(sk),['Derece (m)']+[v[0] for v in sk.values()]]).replace('class="vt"','class="vt by"')+S(590,164,f).replace('viewBox="0 0 590 164"','viewBox="0 44 590 120"').replace('height="164"','height="120"'))
# 16 piramit
f=pg([(60,150),(200,186),(300,136),(180,14)],'none',L,0)
A4=[(50,160),(200,192),(310,146),(160,114)]; TP=(180,14)
f=''.join(ln(*p,*TP,T,4) for p in A4[:3])+ln(*A4[3],*TP,T,2.4,'7 5')+ln(*A4[0],*A4[1],T,4)+ln(*A4[1],*A4[2],T,4)+ln(*A4[2],*A4[3],T,2.4,'7 5')+ln(*A4[3],*A4[0],T,2.4,'7 5')
mid=(125,176); f+=ln(*mid,*TP,M,2,'5 4')+rt(mid,A4[1],TP)+tx(90,100,'12 cm',13.5,M,'end')+ln(94,95,150,100,'#888',1.2)+ci(180,152,9,'#ffd84d','#e0a800',2)+''.join(ci(*p,4,L,L) for p in A4+[TP])+tx(108,204,'10 cm',14,G)+tx(272,186,'10 cm',14,G)
w=4*10+4*int(math.sqrt(12**2+5**2)); assert w==92
E.k('Geometrik Cisimler','Kare dik piramit biçimindeki bir masa lambasının bütün ayrıtları telden yapılmıştır. Taban kenarı 10 cm, bir yan yüzünün yüksekliği 12 cm’dir.','Bu iskelet için kaç santimetre tel kullanılmıştır?',w,[72,80,88,96,104,120],'Yan ayrıt: 5² + 12² = 13² → 13 cm. 4 taban ayrıtı 40 cm, 4 yan ayrıt 52 cm: toplam 92 cm.',vb(S(360,212,f),20,4,320,208),True)
# 17 donusum simetri
sol={(0,1),(1,1),(1,2),(2,3),(3,0),(3,4),(2,1)}; sag={(4,0),(5,1),(4,3),(6,2)}   # (sutun,satir) 8x5
al=sol|sag; eks={(7-x,y) for x,y in al}-al; n=len(eks)
u=34; f=''.join(rc(40+x*u,14+y*u,u,u,'#ffc27a' if (x,y) in al else '#fff','#b9a58c',1.4) for x in range(8) for y in range(5))+ln(40+4*u,4,40+4*u,14+5*u+10,R,3,'9 6')+tx(40+4*u+12,14+5*u+18,'d',16,R)
E.k('Dönüşüm Geometrisi','Kareli bir duvar süslemesinde bazı kareler turuncuya boyanmıştır. Süslemenin d doğrusuna göre simetrik olması isteniyor. Boyanmış kareler silinemiyor.','En az kaç kare daha boyanmalıdır?',n,[2,3,4,6,8,9,11],f'd’ye göre simetriği boyalı olmayan boyalı kareler sayılır: {n} tane. Her biri için simetriğindeki kare boyanır.',S(360,214,f),True)
# 18 cebir
f=rc(70,16,250,96,'#f3e6d2',W1,3)+tx(195,60,'alan',13.5,'#476970')+tx(195,82,'(4x² − 25) m²',16)+dim(336,16,336,112,'(2x − 5) m',50,5)+tx(195,136,'?',17)
E.k('Cebirsel İfadeler ve Özdeşlikler','Dikdörtgen biçimindeki bir sahnenin alanı ve bir kenarının uzunluğu şekilde verilmiştir. Sahnenin çevresine ışıklı şerit döşenecektir.','Gereken şeridin uzunluğunu metre cinsinden veren cebirsel ifade aşağıdakilerden hangisidir?','8x',['4x','8x + 20','4x + 10'],'4x² − 25 = (2x − 5)(2x + 5). Diğer kenar 2x + 5; çevre 2 · (2x − 5 + 2x + 5) = 8x.',S(440,146,f))
# 19 carpan nobet
o=math.lcm(6,8); gn=['Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi','Pazar']; g=gn[o%7]
f=''
for x,ad,s_,c,st in((40,'Dr. Ayşe','6 günde bir',GO,T),(300,'Dr. Burak','8 günde bir',A,M)): f+=rc(x,14,220,84,c,st,2.2,8)+ci(x+42,46,14,'#f0c9a4',W1,1.8)+path(f'M{x+18} 88a24 24 0 0 1 48 0z','#fff',st,2)+tx(x+140,48,ad,15)+tx(x+140,74,s_,14,G)
E.k('Çarpanlar ve Katlar','Bir hastanede iki doktorun nöbet tutma sıklığı şekilde verilmiştir. İki doktor birlikte ilk nöbetlerini pazartesi günü tutmuştur.','İki doktor bir sonraki ortak nöbetlerini hangi gün tutar?',g,['Salı','Çarşamba','Cuma'],'EKOK(6, 8) = 24 gün sonra. 24 = 3 · 7 + 3 olduğundan pazartesiden 3 gün sonrası: perşembe.',S(560,108,f))
# 20 esitsizlik fidan
n=[x for x in range(30) if 35+4*x>59+x][0]
def fid(x,h,c): return ln(x,190,x,190-h,'#8a6a3c',5)+''.join(ci(x+a,190-h+b,r_,c,'#1f6b38',1.4) for a,b,r_ in((-13,4,14),(13,4,14),(0,-10,16)))
f=ground(40,440,190)+fid(140,70,'#6fbf5a')+fid(330,118,'#3f9d5a')+dim(100,190,100,120,'35 cm',-32,5)+dim(374,190,374,72,'59 cm',34,5)+tx(140,216,'haftada 4 cm uzar',13.5)+tx(330,216,'haftada 1 cm uzar',13.5)+tx(180,120,'A',16)+tx(296,90,'B',16)
E.k('Eşitsizlikler','Bir serada yan yana duran A ve B fidanlarının bugünkü boyları ile haftalık uzama miktarları şekilde verilmiştir.','A fidanı en erken kaçıncı haftanın sonunda B fidanından uzun olur?',n,[6,7,8,10,12],'35 + 4x > 59 + x → 3x > 24 → x > 8. En erken 9. haftanın sonunda.',S(460,224,f))
if __name__=='__main__': E.build()
