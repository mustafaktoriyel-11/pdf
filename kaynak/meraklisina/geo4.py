from mlib import *
AD='Seva, Menelaus ve Karnot Teoremleri'; G='Geometri'; q=sp.sqrt; mes=math.dist
O=Ozet(AD,'Seva • Menelaus • Karnot • Stewart<br>Batlamyus: kirişler dörtgeni')
S_=lambda w,h,b,k=230:svg((0,0,w,h),b,k)
def nk(p,l,dx,dy,c=D,z=14.5): return ci(*p,3.6,c,c)+tx(p[0]+dx,p[1]+dy,l,z,c)
def ucgen(A,B,C): return pg([A,B,C],'#fcf1f3',K,2.6)+tx(A[0],A[1]-8,'A',15,D)+tx(B[0]-11,B[1]+10,'B',15,D)+tx(C[0]+11,C[1]+10,'C',15,D)
A_,B_,C_=(110,24),(24,150),(236,150); ET=lambda a,b,t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
F_=ET(A_,B_,.4); E_=ET(A_,C_,1/3); Pn=kes(B_,E_,C_,F_); Dn=kes(A_,Pn,B_,C_)
assert abs(mes(B_,Dn)/mes(Dn,C_)*mes(C_,E_)/mes(E_,A_)*mes(A_,F_)/mes(F_,B_)-1)<1e-9
b=ucgen(A_,B_,C_)+ln(*A_,*Dn,TR,2.2)+ln(*B_,*E_,TR,2.2)+ln(*C_,*F_,TR,2.2)+nk(Dn,'D',0,19)+nk(E_,'E',11,-3)+nk(F_,'F',-12,0)+nk(Pn,'P',24,6,TR)+yz(280,70,'A’dan başla, üçgeni bir kez dolaş.',D,13.5)+yz(280,94,'Köşeden köşeye: AF, FB, BD, DC, CE, EA',D,13)+yz(280,120,'Üç doğru P’de kesişiyor.',TR,14)
O.sayfa('Seva Teoremi','Köşelerden çıkan üç doğru tek noktada kesişirse',svg((4,4,590,172),b,500),['{AF|FB} · {BD|DC} · {CE|EA} = 1'],1,
('Uzunluk','AF = 6, FB = 8, BD = 4, DC = 6 ve CE = 4 ise EA kaçtır?',[('{6|8} · {4|6} · {4|EA} = 1','formül'),('EA = '+chk('2',R(6,8)*R(4,6)*4),'sonuç')]),
('Kesişir mi?','AF = FB, BD = DC, CE = 2 · EA ise doğrular tek noktada kesişir mi?',[('1 · 1 · 2 = 2','çarpımı bul'),('Kesişmez','çarpım 1 değil')]),
'Oranlar alan oranlarıdır: {BD|DC} = S(APB) ÷ S(APC). Üç oran çarpılınca alanlar birbirini götürür.',
'Oranları ters sırada yazmak. Üçgenin çevresinde hep aynı yönde dolaş.',
ss(('AF : FB = 2 : 1, BD : DC = 3 : 4 ise CE : EA oranı kaçtır?','{2|3}',R(2,3)),('Kenarortaylar için üç oranın çarpımı kaçtır?','1',1),('BD : DC = 1, CE : EA = 1 : 2 ise AF : FB oranı kaçtır?','2',2)))
A2,B2,C2=(96,20),(20,140),(170,140); F2=ET(A2,B2,.5); D2=ET(B2,C2,1.6); E2=kes(F2,D2,A2,C2)
assert abs(mes(A2,F2)/mes(F2,B2)*mes(B2,D2)/mes(D2,C2)*mes(C2,E2)/mes(E2,A2)-1)<1e-9
b=ucgen(A2,B2,C2).replace('>C<','><')+tx(C2[0],C2[1]+19,'C',15,D)+ln(*C2,*D2,'#c9a5af',2,'5 4')+ln(*F2,*D2,TR,2.6)+nk(F2,'F',-12,0)+nk(E2,'E',12,-6)+nk(D2,'D',6,19)+yz(300,56,'D, E, F aynı doğru üzerinde',TR,14)+yz(300,82,'D noktası BC’nin uzantısında',D,14)
O.sayfa('Menelaus Teoremi','Bir doğru üçgenin iki kenarını ve üçüncünün uzantısını keserse',svg((2,0,540,166),b,470),['{AF|FB} · {BD|DC} · {CE|EA} = 1'],1,
('Uzunluk','AF = 3, FB = 2, BC = 5, CD = 4 ise CE : EA oranı kaçtır?',[('{3|2} · {9|4} · {CE|EA} = 1','BD = 5 + 4 = 9'),('CE : EA = '+chk('{8|27}',1/(R(3,2)*R(9,4))),'sonuç')]),
('Üçgen içinde','AD kenarortay, E ∈ AC ve AE : EC = 1 : 2. BE, AD’yi P’de kesiyorsa AP : PD kaçtır?',[('ADC üçgeni, B–P–E doğrusu','üçgeni seç'),('{AE|EC} · {CB|BD} · {DP|PA} = 1','formül'),('{1|2} · 2 · {DP|PA} = 1 → 1','AP = PD')]),
'C’den AB’ye paralel çizilince iki benzerlik çıkar. Bu benzerliklerin oranları çarpılınca teorem elde edilir.',
'BD yerine BC yazmak. D uzantıdadır; BD, B’den D’ye bütün uzunluktur.',
ss(('AF = FB ve BC = CD ise AE : EC oranı kaçtır?','2',2),('AF : FB = 1 : 3 ve CE : EA = 2 ise BD : DC oranı kaçtır?','{3|2}',R(3,2)),('Yukarıdaki kenarortay örneğinde AE : EC = 1 olsaydı AP : PD kaç olurdu?','2',2)))
A3,B3,C3=(92,20),(20,150),(236,150); P3=(112,104); foot=lambda p,a,b:ET(a,b,((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/mes(a,b)**2)
D3,E3,F3=foot(P3,B3,C3),foot(P3,C3,A3),foot(P3,A3,B3); assert abs(mes(B3,D3)**2+mes(C3,E3)**2+mes(A3,F3)**2-mes(D3,C3)**2-mes(E3,A3)**2-mes(F3,B3)**2)<1e-6
def dik(p,f,a,s=8):
    u=((p[0]-f[0])/mes(p,f)*s,(p[1]-f[1])/mes(p,f)*s); v=((a[0]-f[0])/mes(a,f)*s,(a[1]-f[1])/mes(a,f)*s); return path(f'M{f[0]+u[0]:.1f} {f[1]+u[1]:.1f}L{f[0]+u[0]+v[0]:.1f} {f[1]+u[1]+v[1]:.1f}L{f[0]+v[0]:.1f} {f[1]+v[1]:.1f}',s=TR,k=1.5)
b=ucgen(A3,B3,C3)+''.join(ln(*P3,*z,TR,2.4) for z in(D3,E3,F3))+dik(P3,D3,C3)+dik(P3,E3,A3)+dik(P3,F3,A3)+nk(P3,'P',0,-11,TR)+nk(D3,'D',0,19)+nk(E3,'E',12,-4)+nk(F3,'F',-13,0)+yz(282,64,'P’den kenarlara dikmeler',D,14)+yz(282,92,'Birer atlayarak kareleri topla:',D,14)+yz(282,120,'iki toplam eşit çıkar',TR,14)
O.sayfa('Karnot Teoremi','Bir noktadan üç kenara dikme inilirse',svg((2,0,540,174),b,470),['BD² + CE² + AF² = DC² + EA² + FB²'],1,
('Uzunluk','BD = 5, DC = 4, CE = 3, EA = 6 ve FB = 1 ise AF kaçtır?',[('25 + 9 + AF² = 16 + 36 + 1','formül'),('AF = '+chk('√19',q(19)),'sonuç')]),
('Dikdörtgen','P, ABCD dikdörtgeninin içinde. PA = 3, PB = 4, PC = 5 ise PD kaçtır?',[('PA² + PC² = PB² + PD²','aynı fikir'),('9 + 25 = 16 + PD²','yerine koy'),('PD = '+chk('3√2',3*q(2)),'sonuç')]),
'BD² − DC² = PB² − PC² olur, çünkü PD ortaktır. Üç kenar için yazıp toplayınca sağ taraf 0 çıkar.',
'Karelerini almadan toplamak. Teorem uzunlukların değil karelerinin toplamı içindir.',
ss(('BD = 6, DC = 2, CE = 4, EA = 5, FB = 7 ise AF² kaçtır?','26',4+25+49-36-16),('Dikdörtgende PA = 6, PB = 2, PC = 7 ise PD kaçtır?','9',9),('BD = DC ve CE = EA ise AF : FB kaçtır?','1',1)))
A4,B4,C4=(84,20),(20,136),(236,136); D4=ET(B4,C4,.38)
b=ucgen(A4,B4,C4)+ln(*A4,*D4,TR,2.6)+nk(D4,'D',0,19)+tx(40,76,'c',15,K)+tx(172,72,'b',15,K)+tx(D4[0]+6,84,'x',15,TR,'start')+tx((B4[0]+D4[0])/2,130,'m',14.5,D)+tx((D4[0]+C4[0])/2,130,'n',14.5,D)+yz(284,60,'kenarortayda m = n:',D,14)+yz(284,84,'2x² = b² + c² − a² ÷ 2',TR,14.5)+yz(284,112,'iç açıortayda: x² = b · c − m · n',TR,14.5)
O.sayfa('Stewart Teoremi','Köşeden karşı kenara çizilen her doğru parçası için',svg((2,0,560,160),b,480),['x² = {b² · m + c² · n|m + n} − m · n'],1,
('Uzunluk','AB = 7, AC = 5, BD = 3, DC = 5 ise AD kaçtır?',[('{25 · 3 + 49 · 5|8} − 15','b = 5, c = 7'),('40 − 15 = 25','hesapla'),('AD = '+chk('5',5),'sonuç')]),
('Açıortay','AB = 12, AC = 8, BC = 10 ise A’dan çizilen iç açıortay kaçtır?',[('BD = 6, DC = 4','12 : 8 = 3 : 2'),('12 · 8 − 6 · 4 = 72','x² = bc − mn'),(chk('6√2',6*q(2)),'sonuç')]),
'ABD ve ADC üçgenlerinde D’deki açılar bütünlerdir. İki kosinüs teoremi toplanınca kosinüsler gider.',
'b² ile m’yi yanlış eşlemek. b (AC), karşıdaki m (BD) parçasıyla çarpılır.',
ss(('AB = AC = 10, BD = 4, DC = 9 ise AD kaçtır?','8',8),('Kenarları 7, 8, 9 olan üçgende 8’lik kenara ait kenarortay kaçtır?','7',7),('AB = 6, AC = 3, BC = 6 ise A’dan çizilen iç açıortayın karesi kaçtır?','10',18-8)))
r=66; c0=(100,84); kp=lambda a:(c0[0]+r*c_(a),c0[1]-r*s_(a)); Q=[kp(a) for a in(120,205,325,40)]
b=ci(*c0,r,'#fff','#c9a5af',2.2)+pg(Q,'#fcf1f3',K,2.6)+ln(*Q[0],*Q[2],TR,2.4)+ln(*Q[1],*Q[3],TR,2.4)+''.join(tx(c0[0]+(r+13)*c_(a),c0[1]-(r+13)*s_(a)+5,l,15,D) for a,l in zip((120,205,325,40),'ABCD'))+yz(210,62,'Köşegenlerin çarpımı,',D,14)+yz(210,84,'karşılıklı kenar çarpımlarının',D,14)+yz(210,106,'toplamına eşittir.',D,14)
O.sayfa('Batlamyus Teoremi','Dört köşesi bir çember üzerinde olan dörtgende',svg((6,0,460,168),b,420),['AC · BD = AB · CD + BC · AD'],1,
('Eşkenar üçgen','ABC eşkenar, P çevrel çemberin BC yayında. PB = 3, PC = 5 ise PA kaçtır?',[('PA · a = 3a + 5a','Batlamyus'),('PA = '+chk('8',8),'a’yı sadeleştir')]),
('Köşegen','Kirişler dörtgeninde AB = 25, BC = 39, CD = 52, DA = 60 ve BD = 65 ise AC kaçtır?',[('65 · AC = 25 · 52 + 39 · 60','formül'),('AC = '+chk('56',R(25*52+39*60,65)),'sonuç')]),
'Dikdörtgende köşegenler eşittir ve formül Pisagor teoremine dönüşür: e² = a² + b².',
'Her dörtgende kullanmak. Köşeler aynı çember üzerinde değilse eşitlik bozulur.',
ss(('Kenarı 1 olan düzgün beşgenin köşegeni kaçtır?','{1 + √5|2}',(1+q(5))/2),('Kirişler dörtgeninde AB = CD = 5, BC = 4, AD = 10 ise köşegenlerin çarpımı kaçtır?','65',65),('PB = 7, PA = 12 olan eşkenar üçgen sorusunda PC kaçtır?','5',5)))
t=TestM(AD,'<span>Seva • Menelaus • Karnot •</span><span>Stewart • Batlamyus</span>',179); k=t.q; ort='ABC üçgeninde D ∈ [BC], E ∈ [AC], F ∈ [AB]; AD, BE ve CF bir P noktasında kesişiyor. '
k(ort+'BD = 2, DC = 3, CE = 4, EA = 2, AF = 6 olduğuna göre FB kaçtır?','8',R(2,3)*2*6,['4','6','9','10','12'],'{6|FB} · {2|3} · {4|2} = 1.')
k(ort+'{AF|FB} = 2 ve {AE|EC} = 3 olduğuna göre {BD|DC} kaçtır?','{3|2}',R(3,2),['{2|3}','1','2','{5|2}','6'],'2 · {BD|DC} · {1|3} = 1.')
fA,fB,fC=(0,12.),(0.,0.),(10.,0.); fF=ET(fA,fB,2/3); fE=ET(fA,fC,3/4); fP=kes(fB,fE,fC,fF); fD=kes(fA,fP,fB,fC); assert abs(mes(fA,fP)/mes(fP,fD)-5)<1e-9 and abs(mes(fB,fD)/mes(fD,fC)-1.5)<1e-9
k(ort+'Bu durumda {AP|PD} = {AF|FB} + {AE|EC} eşitliği vardır. '+'{AF|FB} = 2 ve {AE|EC} = 3 olduğuna göre AD = 24 için PD kaçtır?','4',4,['3','5','6','8','20'],'{AP|PD} = 5, AD = 6 · PD.')
k('ABC üçgeninde {AF|FB} = {1|2} ve {BD|DC} = {1|2} olacak biçimde F ∈ [AB], D ∈ [BC] alınıyor. AD, BE ve CF doğrularının tek noktada kesişmesi için {CE|EA} kaç olmalıdır?','4',4,['1','2','3','{1|4}','8'],'{1|2} · {1|2} · {CE|EA} = 1.')
k(ort+'BD = 3 · DC ve APB üçgeninin alanı 12 olduğuna göre APC üçgeninin alanı kaçtır?','4',4,['3','6','8','9','36'],'{S(APB)|S(APC)} = {BD|DC} = 3.')
b=ucgen(A2,B2,C2).replace('>C<','><')+tx(C2[0],C2[1]+19,'C',15,D)+ln(*C2,*D2,K,2.2)+ln(*F2,*D2,TR,2.6)+nk(F2,'F',-12,0)+nk(E2,'E',12,-6)+nk(D2,'D',4,19)
k('Şekilde D, E, F noktaları doğrusaldır. AF = FB ve BC = CD’dir.','8',8,['4','6','7','9','10'],'1 · 2 · {CE|EA} = 1 → EA = 2 · CE.',svg((2,0,274,166),b.replace(f'{D2[0]:.1f}',f'{D2[0]:.1f}'),205),'AC = 12 olduğuna göre AE kaçtır?')
k('ABC üçgeninde D noktası BC’nin C tarafındaki uzantısındadır; D’den geçen doğru AC’yi E’de, AB’yi F’de kesiyor. {AF|FB} = {1|2}, BD = 9 ve DC = 6 olduğuna göre {CE|EA} kaçtır?','{4|3}',R(4,3),['{1|3}','{3|4}','1','{3|2}','3'],'{1|2} · {9|6} · {CE|EA} = 1.')
k('ABC üçgeninde AD kenarortaydır. E ∈ [AC] ve {AE|EC} = {2|3} olmak üzere BE ile AD, P’de kesişiyor. {AP|PD} kaçtır?','{4|3}',R(4,3),['{2|3}','{3|4}','1','{3|2}','2'],'ADC üçgeninde Menelaus: {2|3} · 2 · {DP|PA} = 1.')
k('P noktasından ABC üçgeninin BC, CA, AB kenarlarına inilen dikmelerin ayakları D, E, F’dir. BD = 5, DC = 4, CE = 3, EA = 6 ve AB = 9 olduğuna göre AF kaçtır?','{11|2}',R(11,2),['{7|2}','4','{9|2}','5','6'],'AF² − FB² = 18 ve AF + FB = 9 → AF − FB = 2.')
k('Dikdörtgen bir tarlanın içindeki kuyunun ardışık A, B, C köşelerine uzaklıkları 60 m, 20 m ve 70 m’dir. Kuyunun D köşesine uzaklığı kaç metredir?','90',90,['50','70','80','100','110'],'60² + 70² = 20² + PD² → PD² = 8100.')
k('ABC üçgeninde AB = 7, AC = 5, D ∈ [BC], BD = 3 ve DC = 5 olduğuna göre AD kaçtır?','5',5,['4','√23','√29','6','2√7'],'x² = {25 · 3 + 49 · 5|8} − 15 = 25.')
k('Kenar uzunlukları 7, 8 ve 9 olan üçgende 9 birimlik kenara ait kenarortayın karesi kaçtır?','{145|4}',R(145,4),['32','{113|4}','49','{177|4}','56'],'2x² = 49 + 64 − {81|2} = {145|2}.')
k('ABC üçgeninde AB = 9, AC = 6 ve BC = 10’dur. A’dan çizilen iç açıortayın uzunluğu kaçtır?','√30',q(30),['5','3√6','6','4√2','√42'],'BD = 6, DC = 4: x² = 54 − 24.')
k('AB = AC olan ikizkenar üçgende D ∈ [BC], AB = 13, AD = 11 ve BD = 4 olduğuna göre DC kaçtır?','12',12,['8','9','10','14','16'],'İkizkenarda x² = b² − m · n: 121 = 169 − 4 · DC.') 
k('ABCD kirişler dörtgeninde AB = 3, BC = 4, CD = 5 ve DA = 6 olduğuna göre köşegenlerin çarpımı kaçtır?','39',39,['30','36','38','42','45'],'3 · 5 + 4 · 6 = 39.')
b=ci(100,96,72,'#fff','#c9a5af',2.2); T3=[(100+72*c_(a),96-72*s_(a)) for a in(90,210,330)]; pr=(100+72*c_(255),96-72*s_(255)); b+=pg(T3,'#fcf1f3',K,2.4)+''.join(ln(*pr,*z,TR,2.2) for z in T3)+tx(100,18,'A',14.5,D)+tx(24,142,'B',14.5,D)+tx(176,142,'C',14.5,D)+tx(pr[0]-2,pr[1]+18,'P',14.5,TR)
assert abs(mes(pr,T3[0])-mes(pr,T3[1])-mes(pr,T3[2]))<1e-9
k('Şekilde ABC eşkenar üçgendir ve P noktası çevrel çember üzerindedir.','8',8,['6','7','9','10','15'],'Batlamyus: PA · a = 3a + 5a.',svg((8,2,184,188),b,150),'PB = 3 ve PC = 5 olduğuna göre PA kaçtır?')
k('Çapı BD = 25 olan çember üzerinde A ve C, BD’nin farklı taraflarındadır. AB = 7 ve BC = 15 olduğuna göre AC kaçtır?','20',R(7*20+24*15,25),['15','18','22','24','25'],'AD = 24, CD = 20: 25 · AC = 7 · 20 + 15 · 24 = 500.')
k('Kenarı 2 olan düzgün beşgenin köşegen uzunluğu kaçtır?','1 + √5',1+q(5),['3','2√2','2√3','√5','2 + √5'],'e² = 2e + 4 → e = 1 + √5.')
t.qs('ABC üçgeninde Seva teoremini sağlayan üç doğru aşağıdakilerden hangisi olamaz?','Kenarların orta dikmeleri',['Kenarortaylar','İç açıortaylar','Dar açılı üçgende yükseklikler','Köşeleri, iç teğet çemberin karşı kenardaki değme noktasına birleştiren doğrular'.replace('Köşeleri, iç teğet çemberin karşı kenardaki değme noktasına birleştiren doğrular','İç çember değme noktalarından geçenler')],'Orta dikmeler de tek noktada kesişir ama genellikle köşelerden geçmez; Seva köşelerden çıkan doğrular içindir.')
k('Bir üçgen levhanın A, B ve C köşelerine 1, 2 ve 3 kg’lık ağırlıklar asılıyor. Denge noktasından geçen AD doğrusu, BC’yi B ile C’nin denge noktasında kesiyor. BC = 10 cm ise BD kaç cm’dir?','6',6,['3','4','5','7','8'],'2 · BD = 3 · DC ve BD + DC = 10.')
assert all(abs(c-d)<a<c+d for a,c,d in((8,7,5),(10,9,6),(10,12,8),(13,10,10),(16,13,13),(6,6,3)))
cikti(O,t,'seva-menelaus-karnot',AD,G)
