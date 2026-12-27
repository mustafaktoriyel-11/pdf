from mlib import *
AD='Kuvvet Ekseni ve Homoteti'; G='Geometri'; q=sp.sqrt
O=Ozet(AD,'Noktanın çembere göre kuvveti • Kuvvet ekseni<br>Çember demeti • Homoteti • Homoteti merkezi')
nk=lambda p,l,dx,dy,c=D,z=14.5: ci(*p,3.6,c,c)+tx(p[0]+dx,p[1]+dy,l,z,c)
def cc(M_,r,p,a):          # p'den a doğrultusunda çemberle kesişim
    u=(c_(a),-s_(a)); w=(p[0]-M_[0],p[1]-M_[1]); b_=w[0]*u[0]+w[1]*u[1]; k=math.sqrt(b_*b_-(w[0]**2+w[1]**2-r*r)); return [(p[0]+t_*u[0],p[1]+t_*u[1]) for t_ in(-b_-k,-b_+k)]
P0=(28,140); M0=(172,84); r0=56; a_,b_=cc(M0,r0,P0,9); c2,d2=cc(M0,r0,P0,30); dd=math.dist(P0,M0); th=math.degrees(math.atan2(P0[1]-M0[1],M0[0]-P0[0])+math.asin(r0/dd)); L0=math.sqrt(dd*dd-r0*r0); T0=(P0[0]+L0*c_(th),P0[1]-L0*s_(th))
b=ci(*M0,r0,'#fcf1f3',K,2.6)+ln(*P0,*b_,A,2.2)+ln(*P0,*d2,A,2.2)+ln(*P0,*T0,TR,2.6)+nk(P0,'P',-12,5)+nk(a_,'A',-4,17)+nk(b_,'B',12,8)+nk(c2,'C',-8,-7)+nk(d2,'D',11,0)+nk(T0,'T',-6,-9,TR)
b+=yz(270,62,'PA · PB = PC · PD = PT²',D,15.5)+yz(270,90,'Hangi doğruyu çizersen çiz,',D,14)+yz(270,112,'çarpım değişmez.',D,14)
O.sayfa('Noktanın Çembere Göre Kuvveti','Kuvvet = merkeze uzaklığın karesi − yarıçapın karesi',svg((4,8,510,154),b,450),['kuvvet = d² − r²','dışta: +, üstte: 0, içte: −'],2,
('Denklemle','P(5, 1)’in x² + y² − 2x + 4y − 4 = 0 çemberine göre kuvveti kaçtır?',[('25 + 1 − 10 + 4 − 4','noktayı yerine koy'),(chk('16',16),'kuvvet')]),
('Teğet boyu','Aynı noktadan çizilen teğetin uzunluğu kaçtır?',[('PT² = 16','kuvvete eşit'),('PT = '+chk('4',4),'sonuç')]),
'PAC ve PDB üçgenleri benzerdir. Oranlar yazılınca PA · PB = PC · PD çıkar.',
'PA · AB yazmak. İkinci çarpan P’den uzak noktaya kadar olan bütün uzunluktur: PB.',
ss(('d = 13, r = 5 ise P’nin kuvveti kaçtır?','144',144),('PA = 4, AB = 5, PC = 3 ise PD kaçtır?','12',12),('Çemberin merkezinin, yarıçapı 6 olan bu çembere göre kuvveti kaçtır?','−36',-36)))
M1,M2=(86,90),(206,90); r1,r2=66,40; xe=M1[0]+(120**2+r1**2-r2**2)/(2*120); hh=lambda X0:0
b=ci(*M1,r1,'#fcf1f3',K,2.4)+ci(*M2,r2,'#fff3dc',A,2.4)+ln(*M1,*M2,'#c9a5af',1.6,'5 4')+ln(xe,10,xe,172,TR,3)+nk(M1,'O₁',0,18)+nk(M2,'O₂',4,18)
b+=yz(276,64,'Eksen üzerindeki noktalardan',D,14)+yz(276,86,'iki çembere çizilen teğetler eşittir.',D,14)+yz(276,114,'Eksen, merkezler doğrusuna diktir.',TR,14)
O.sayfa('Kuvvet Ekseni','İki çembere göre kuvveti eşit olan noktalar bir doğru oluşturur',svg((12,4,560,172),b,480),['Ç₁ = 0 ve Ç₂ = 0 ise kuvvet ekseni: Ç₁ − Ç₂ = 0'],1,
('Denklem','x² + y² − 9 = 0 ile x² + y² − 6x − 4y + 5 = 0 çemberlerinin kuvvet ekseni nedir?',[('6x + 4y − 14 = 0','taraf tarafa çıkar'),('3x + 2y = 7','sadeleştir')]),
('Merkezden uzaklık','r₁ = 7, r₂ = 1 ve O₁O₂ = 12 ise eksenin O₁’e uzaklığı kaçtır?',[('u² − 49 = (12 − u)² − 1','kuvvetler eşit'),('24u = 192','sadeleştir'),('u = '+chk('8',8),'sonuç')]),
'Çember denklemlerinde x² ve y² aynıdır. Çıkarınca kareler gider, geriye bir doğru kalır.',
'Kesişmeyen çemberlerin ekseni olmadığını sanmak. Eş merkezli olmayan her iki çemberin ekseni vardır.',
ss(('x² + y² = 4 ile x² + y² − 8x + 4 = 0 çemberlerinin ekseni x = k ise k kaçtır?','1',1),('Kesişen iki çemberin ekseni hangi iki noktadan geçer?','kesişim noktaları',None),('Yarıçapları eşit ve O₁O₂ = 10 ise eksenin O₁’e uzaklığı kaçtır?','5',5)))
A1,B1=(120,42),(120,138); b=''
for i,X0 in enumerate((40,84,120,168,226)): b+=ci(X0,90,round(math.hypot(120-X0,48),1),'none',[A,K,TR,K,A][i],2)
b+=ln(120,2,120,178,'#999',1.5,'5 4')+nk(A1,'A',22,-5)+nk(B1,'B',22,15)+yz(362,70,'A ve B’den geçen bütün çemberler',D,14)+yz(362,96,'tek bir denklemle yazılır.',D,14)+yz(362,124,'Hepsinin kuvvet ekseni AB’dir.',TR,14)
O.sayfa('Çember Demeti','İki noktadan sonsuz çember geçer',svg((-56,-28,690,236),b,500),['Ç₁ + k · Ç₂ = 0'],1,
('Orijinden geçen','x² + y² − 9 = 0 ile x² + y² − 6x − 2y + 3 = 0’ın kesişimlerinden ve O’dan geçen çember nedir?',[('−9 + 3k = 0 → k = 3','(0, 0)’ı yerine koy'),('4x² + 4y² − 18x − 6y = 0','Ç₁ + 3Ç₂'),('x² + y² − {9|2} x − {3|2} y = 0','4’e böl')]),
('Kirişin boyu','r₁ = 10, r₂ = 17, O₁O₂ = 21 ise ortak kiriş kaçtır?',[('100 − u² = 289 − (21 − u)²','yarı kirişin karesi'),('u = 6','çöz'),('2 · √(100 − 36) = '+chk('16',16),'sonuç')]),
'Kesişim noktası iki denklemi de 0 yapar. Öyleyse Ç₁ + k · Ç₂ toplamını da her k için 0 yapar.',
'k = −1 değerini çember saymak. O durumda kareler gider ve kuvvet ekseni çıkar.',
ss(('x² + y² − 5 = 0 ile x² + y² − 4x + 1 = 0 demetinden (0, 0)’dan geçen için k kaçtır?','5',5),('r₁ = 13, r₂ = 15, O₁O₂ = 14 ise ortak kiriş kaçtır?','24',24),('Demette k = −1 neyi verir?','kuvvet ekseni',None)))
O0=(24,160); t1=[(78,140),(120,150),(92,104)]; kk=2.1; t2=[(O0[0]+kk*(u-O0[0]),O0[1]+kk*(v-O0[1])) for u,v in t1]
b=''.join(ln(*O0,*z,'#d8b48a',1.5,'5 4') for z in t2)+pg(t1,'#fcf1f3',K,2.4)+pg(t2,'#fff3dc',TR,2.4)+nk(O0,'O',-10,16)+tx(t1[2][0]-10,t1[2][1]-4,'A',14.5,K)+tx(t2[2][0]-14,t2[2][1]+2,'A′',14.5,TR)
b+=yz(262,72,'Her nokta O’dan k kat uzağa gider.',D,14)+yz(262,98,'uzunluklar |k|, alanlar k² katı',D,14)+yz(262,124,'k eksi ise O’nun öbür yanına geçer',TR,14)
O.sayfa('Homoteti','Bir merkezden büyütme ya da küçültme',svg((4,26,540,156),b,480),['A′ = O + k · (A − O)'],1,
('Merkez orijin değil','M(1, 2) merkezli, k = 2 homotetisinde A(4, 6) nereye gider?',[('A − M = (3, 4)','merkezden çıkan ok'),('2 · (3, 4) = (6, 8)','k ile çarp'),('A′ = (7, 10)','M’ye ekle')]),
('Çemberin görüntüsü','(x − 2)² + (y − 1)² = 4 çemberi O merkezli, k = 3 ile neye dönüşür?',[('merkez (6, 3), yarıçap 6','ikisi de 3 katı'),('(x − 6)² + (y − 3)² = 36','sonuç')]),
'Perdedeki gölge, ışık kaynağı merkezli homotetidir. Açılar değişmez, şekil benzer kalır.',
'Merkez M iken koordinatları doğrudan k ile çarpmak. Bu yalnız merkez orijinken doğrudur.',
ss(('O merkezli, k = −{1|2} ile A(−4, 6)’nın görüntüsünün apsisi kaçtır?','2',2),('k = 3 ile alanı 5 olan üçgenin görüntüsünün alanı kaçtır?','45',45),('y = 2x + 3 doğrusunun O merkezli, k = 2 ile görüntüsü y = 2x + n ise n kaçtır?','6',6)))
S1,S2=(136,90),(250,90); q1,q2=24,48; Do=(136-114*q1/(q2-q1),90); Di=(136+114*q1/(q1+q2),90); al=math.asin(q1/(136-Do[0])); be=math.asin(q1/(Di[0]-136)); Lx=300
b=ci(*S1,q1,'#fcf1f3',K,2.4)+ci(*S2,q2,'#fff3dc',K,2.4)+ln(Do[0],90,310,90,'#c9a5af',1.5,'5 4')
for z in(1,-1): b+=ln(*Do,300,90-z*(300-Do[0])*math.tan(al),TR,2)+ln(Di[0]-78,90+z*78*math.tan(be),Di[0]+88,90-z*88*math.tan(be),A,2)
b+=nk(Do,'D',-2,20,TR)+nk(Di,'İ',2,22,A)+yz(330,68,'D: dış homoteti merkezi',TR,14)+yz(330,94,'İ: iç homoteti merkezi',A,14)+yz(330,120,'uzaklıklar yarıçaplarla orantılı',D,14)
O.sayfa('İki Çemberin Homoteti Merkezi','Ortak teğetler homoteti merkezinde buluşur',svg((Do[0]-20,8,600,164),b,500),['{DO₁|DO₂} = {İO₁|İO₂} = {r₁|r₂}'],1,
('Dış merkez','r₁ = 2, r₂ = 5, O₁O₂ = 12 ise D’nin O₁’e uzaklığı kaçtır?',[('{u|u + 12} = {2|5}','orantı'),('5u = 2u + 24','çapraz çarp'),('u = '+chk('8',8),'sonuç')]),
('İç merkez','r₁ = 3, r₂ = 5, O₁O₂ = 16 ise İ’nin O₁’e uzaklığı kaçtır?',[('3 : 5 oranında böl','8 parça'),('16 · {3|8} = '+chk('6',6),'sonuç')]),
'Küçük çemberi D merkezli büyütünce büyük çember elde edilir. Teğet, teğete dönüşür.',
'Yarıçaplar eşitken dış merkez aramak. O zaman dış teğetler paraleldir ve dış merkez yoktur.',
ss(('r₁ = 1, r₂ = 3, O₁O₂ = 10 ise D’nin O₁’e uzaklığı kaçtır?','5',5),('Aynı çemberlerde İ’nin O₁’e uzaklığı kaçtır?','{5|2}',R(5,2)),('Ağırlık merkezi etrafında k = −{1|2} homotetisi, alanı 36 olan üçgeni hangi alana götürür?','9',9)))
t=TestM(AD,'<span>Kuvvet • Kuvvet ekseni • Çember demeti •</span><span>Homoteti • Homoteti merkezi</span>',191); k=t.q
k('P(4, 3) noktasının x² + y² − 2x + 6y − 5 = 0 çemberine göre kuvveti kaçtır?','30',16+9-8+18-5,['20','25','28','35','40'],'16 + 9 − 8 + 18 − 5 = 30.')
k('A(7, 5) noktasından x² + y² = 25 çemberine çizilen teğetin uzunluğu kaçtır?','7',7,['5','6','8','√74','49'],'49 + 25 − 25 = 49.')
k('Merkeze uzaklığı 13 olan P noktasından yarıçapı 5 olan çembere bir kesen çiziliyor. Kesen çemberi A ve B’de kestiğine göre PA · PB kaçtır?','144',144,['65','119','120','169','194'],'13² − 5² = 144.')
k('Yarıçapı 7 olan çemberin içindeki bir noktanın merkeze uzaklığı 3’tür. Bu noktadan geçen bir kirişin parçalarından biri 5 ise diğeri kaçtır?','8',8,['4','6','7','9','10'],'49 − 9 = 40 = 5 · 8.')
b=ci(*M0,r0,'#fcf1f3',K,2.6)+ln(*P0,*b_,TR,2.2)+ln(*P0,*d2,TR,2.2)+nk(P0,'P',-12,5)+nk(a_,'A',-4,17)+nk(b_,'B',12,8)+nk(c2,'C',-8,-7)+nk(d2,'D',11,0)
k('Şekilde PAB ve PCD kesendir.','9',9,['6','7','8','10','12'],'PA · PB = 4 · 9 = 36 = 3 · PD → PD = 12, CD = 9.',svg((4,18,240,140),b,200),'PA = 4, AB = 5 ve PC = 3 olduğuna göre CD kaçtır?')
t.qs('x² + y² − 9 = 0 ile x² + y² − 6x − 4y + 5 = 0 çemberlerinin kuvvet ekseni aşağıdakilerden hangisidir?','3x + 2y = 7',['3x + 2y = −7','3x + 2y = 2','2x + 3y = 7','3x − 2y = 7'],'Çıkarınca 6x + 4y − 14 = 0.')
k('Yarıçapları 10 ve 17, merkezleri arasındaki uzaklık 21 olan iki çemberin ortak kirişinin uzunluğu kaçtır?','16',16,['8','12','15','18','20'],'100 − u² = 289 − (21 − u)² → u = 6; yarı kiriş 8.')
k('Yarıçapları 9 ve 3, merkezleri arasındaki uzaklık 18 olan iki çemberin kuvvet ekseninin büyük çemberin merkezine uzaklığı kaçtır?','11',R(324+81-9,36),['9','10','12','13','15'],'u² − 81 = (18 − u)² − 9 → 36u = 396.')
k('x² + y² − 4 = 0, x² + y² − 4x = 0 ve x² + y² − 6y + 2 = 0 çemberlerine göre kuvvetleri eşit olan noktanın koordinatları toplamı kaçtır?','2',2,['0','1','3','4','5'],'İlk ikisi x = 1, birinci ile üçüncü 6y = 6 verir: (1, 1).')
k('x² + y² − 9 = 0 ile x² + y² − 6x − 2y + 3 = 0 çemberlerinin kesişim noktalarından ve orijinden geçen çemberin merkezinin koordinatları toplamı kaçtır?','3',3,['{3|2}','2','4','6','12'],'k = 3: x² + y² − {9|2} x − {3|2} y = 0, merkez ({9|4}, {3|4}).')
k('O merkezli, k = −3 homotetisinde A(2, −1)’in görüntüsünün koordinatları toplamı kaçtır?','−3',-3,['−9','−6','1','3','9'],'(−6, 3).')
k('M(1, 2) merkezli, k = 2 homotetisinde A(4, 6)’nın görüntüsünün koordinatları toplamı kaçtır?','17',17,['14','15','20','23','10'],'(1, 2) + 2 · (3, 4) = (7, 10).')
k('Bir homotetide A(2, 3) noktası A′(8, 9)’a, B(4, 1) noktası B′(14, 3)’e gidiyor. Homoteti oranı kaçtır?','3',3,['2','4','{3|2}','6','{1|3}'],'A′B′ = (6, −6) = 3 · (2, −2).')
k('Homoteti oranı {3|2} olan bir dönüşümde alanı 16 olan dörtgenin görüntüsünün alanı kaçtır?','36',36,['24','32','40','54','20'],'16 · {9|4} = 36.')
t.qs('(x − 2)² + (y − 1)² = 4 çemberinin O merkezli, k = 3 homotetisindeki görüntüsü aşağıdakilerden hangisidir?','(x − 6)² + (y − 3)² = 36',['(x − 6)² + (y − 3)² = 12','(x − 2)² + (y − 1)² = 36','(x − 6)² + (y − 3)² = 4','(x + 6)² + (y + 3)² = 36'],'Merkez (6, 3), yarıçap 6.')
k('y = 3x − 4 doğrusunun O merkezli, k = −2 homotetisindeki görüntüsü y = 3x + n olduğuna göre n kaçtır?','8',8,['−8','−4','2','4','6'],'(0, −4) noktası (0, 8)’e gider; eğim değişmez.')
k('Yarıçapları 2 ve 5 olan iki çemberin merkezleri arasındaki uzaklık 12’dir. Dış homoteti merkezinin küçük çemberin merkezine uzaklığı kaçtır?','8',8,['4','5','6','10','20'],'{u|u + 12} = {2|5}.')
b=ci(20,90,6,'#F2B84B',TR,2)+ln(20,90,226,18,'#d8b48a',1.6,'5 4')+ln(20,90,226,162,'#d8b48a',1.6,'5 4')+ln(226,10,226,170,K,3)+ln(72,71.8,72,108.2,K,5)+tx(20,114,'lamba',12.5,D)+tx(72,62,'40 cm',13,D)+tx(238,95,'?',16,TR,'start')
k('Bir lambanın 1,5 m önüne 40 cm boyunda bir karton, 6 m önüne perde konuyor. Karton perdeye paraleldir.','160',160,['100','120','140','180','240'],'Oran {6|1,5} = 4: 40 · 4 = 160.',svg((0,4,262,172),b,200),'Kartonun perdedeki gölgesi kaç cm boyundadır?')
k('ABC üçgeninin ağırlık merkezi G(1, 2) ve A(5, 8)’dir. BC kenarının orta noktasının koordinatları toplamı kaçtır?','−2',-2,['−6','−1','0','2','3'],'G merkezli, k = −{1|2}: (1, 2) − (2, 3) = (−1, −1).')
k('Yarıçapları 3 ve 5 olan iki çemberin merkezleri arasındaki uzaklık 16’dır. İç ve dış homoteti merkezleri arasındaki uzaklık kaçtır?','30',30,['18','24','26','32','40'],'İç merkez küçük çemberin merkezinden 6, dış merkez ters yönde 24 birim uzakta.')
cikti(O,t,'kuvvet-ekseni-ve-homoteti',AD,G)
