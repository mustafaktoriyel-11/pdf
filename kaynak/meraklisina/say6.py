from mlib import *
AD='Karmaşık Sayıların Kutupsal Biçimi'; G='Sayılar ve Cebir'; I=sp.I; q=sp.sqrt; P=math.pi; cis=lambda d:sp.cos(sp.pi*sp.Rational(d)/180)+I*sp.sin(sp.pi*sp.Rational(d)/180); C_=lambda r,a:f'{r} (cos {a}° + i · sin {a}°)' if r!='' else f'cos {a}° + i · sin {a}°'
tm=lambda z:sp.simplify(sp.expand(sp.expand_complex(z)))
O=Ozet(AD,'Modül ve argüment • Çarpma ve bölme • De Moivre<br>Kökler • Döndürme')
def duz(W=190,H=150,xr=(-.4,2.4),yr=(-.4,2.2)): return Pl(W,H,xr,yr,ad=('gerçek','sanal'))
p=Pl(190,160,(-.5,1.7),(-.35,2.05),ad=('','')); p.b+=ok(p.X(0),p.Y(0),p.X(1),p.Y(3**.5),K,3.2)+yay(p.X(0),p.Y(0),34,0,math.degrees(math.atan2(3**.5*160/2.4,190/2.2)),TR,2); p.l(0,2.05,'sanal',-26,2,'#444',12.5); p.ks(1,0,1,3**.5).ks(0,3**.5,1,3**.5).l(1,0,'1',0,18,'#444').l(0,3**.5,'√3',-16,5,'#444').l(1,3**.5,'z = 1 + √3 i',8,-6,K,14.5,'start').l(.42,1.02,'2',0,-4,K,15).l(.4,.2,'60°',14,0,TR,14)
O.sayfa('Modül ve Argüment','Noktayı x ve y yerine uzaklık ve açıyla söyle',p.yaz(290,480).replace('</svg>',yz(300,70,'uzaklık: |z| = √(1 + 3) = 2',D,14.5)+yz(300,96,'açı: tan θ = √3, θ = 60°',D,14.5)+yz(300,128,'z = 2 (cos 60° + i sin 60°)',TR,15.5)+'</svg>'),['|a + bi| = √(a² + b²)','z = r (cos θ + i · sin θ)'],2,
('Kutupsala çevir','z = −1 + i sayısını kutupsal biçimde yaz.',[('|z| = √2','modül'),('2. bölge, θ = 135°','argüment'),('√2 (cos 135° + i · sin 135°)','sonuç')]),
('Geri dön','4 (cos 150° + i · sin 150°) sayısını a + bi biçiminde yaz.',[('4 · (−{√3|2} + {1|2} i)','değerleri yaz'),(chk('−2√3 + 2i',4*cis(150)),'sonuç')]),
'Dik üçgende a = r · cos θ ve b = r · sin θ’dır. a + bi’de r ortak paranteze alınır.',
'Argümenti yalnız tan θ’dan bulmak. Önce sayının hangi bölgede olduğuna bak.',
ss(('|3 − 4i| kaçtır?','5',5),('−5i sayısının [0°, 360°) aralığındaki argümenti kaç derecedir?','270',270),('6 (cos 60° + i · sin 60°) sayısının gerçek kısmı kaçtır?','3',3)))
p=Pl(190,150,(-1.6,1.9),(-.3,2.4),ad=('','')); c1=lambda r,a:(r*c_(a),r*s_(a))
kx=190/3.5; ky=150/2.7
p=Pl(210,162,(-1.6,1.9),(-.3,2.4),ad=('',''))
for r_,a,c0,l,dx,dy in((1.5,30,K,'z₁: 30°',8,2),(1.4,45,A,'z₂: 45°',8,-4),(2.1,75,TR,'z₁ · z₂: 75°',8,0)): p.b+=ok(p.X(0),p.Y(0),p.X(r_*c_(a)),p.Y(r_*s_(a)),c0,3); p.l(r_*c_(a),r_*s_(a),l,dx,dy,c0,14,'start')
O.sayfa('Çarpma ve Bölme','Modüller çarpılır, açılar toplanır',p.yaz(340,500).replace('</svg>',yz(330,72,'çarp: modüller çarpılır, açılar toplanır',D,12)+yz(330,96,'böl: modüller bölünür, açılar çıkarılır',D,12)+'</svg>'),['z₁ · z₂ = r₁r₂ (cos (α + β) + i · sin (α + β))'],1,
('Çarp','2 (cos 20° + i · sin 20°) · 3 (cos 40° + i · sin 40°) kaçtır?',[('6 (cos 60° + i · sin 60°)','2 · 3 ve 20° + 40°'),(chk('3 + 3√3 i',6*cis(60)),'aç')]),
('Böl','{8 (cos 100° + i · sin 100°)|2 (cos 10° + i · sin 10°)} kaçtır?',[('4 (cos 90° + i · sin 90°)','8 ÷ 2 ve 100° − 10°'),(chk('4i',4*cis(90)),'aç')]),
'Çarpımı açınca cos α cos β − sin α sin β = cos(α + β) ve sin α cos β + cos α sin β = sin(α + β) çıkar.',
'Açıları çarpmak. Çarpmada açılar toplanır, yalnız modüller çarpılır.',
ss(('|z₁| = 3, |z₂| = 5 ise |z₁ · z₂| kaçtır?','15',15),('(cos 25° + i · sin 25°)(cos 65° + i · sin 65°) kaçtır?','i',I),('Argümentleri 200° ve 50° olan iki sayının bölümünün (birinci ÷ ikinci) argümenti kaç derecedir?','150',150)))
p=Pl(230,176,(-2.3,2.3),(-1.9,1.9),ad=('',''))
kk=230/4.6; oy=176/3.8
for i in range(1,7): r_=1.12**i; p.b+=ok(p.X(0),p.Y(0),p.X(r_*c_(40*i)),p.Y(r_*s_(40*i)),TR if i==1 else K,2.6 if i==1 else 2); p.l(r_*c_(40*i),r_*s_(40*i),'z' if i==1 else ts('z',str(i)),15*c_(40*i),5-15*s_(40*i),TR if i==1 else K,13)
O.sayfa('Kuvvetler: De Moivre Formülü','n. kuvvette açı n katına çıkar',p.yaz(290,480).replace('</svg>',yz(300,80,'Her adımda aynı açı kadar döner,',D,14)+yz(300,102,'modül aynı kat büyür.',D,14)+yz(300,128,'Uçlar bir sarmal çizer.',TR,14)+'</svg>'),[f'z{us("n")} = r{us("n")} (cos nθ + i · sin nθ)'],1,
('Büyük kuvvet',f'(1 + i){us("8")} kaçtır?',[('√2 (cos 45° + i · sin 45°)','kutupsal biçim'),(f'(√2){us("8")} (cos 360° + i · sin 360°)','8 · 45°'),(chk('16',tm((1+I)**8)),'sonuç')]),
('Birim çemberde',f'(cos 10° + i · sin 10°){us("9")} kaçtır?',[('cos 90° + i · sin 90°','9 · 10°'),(chk('i',I),'modül 1')]),
'Kuvvet, aynı sayıyla art arda çarpmaktır. Her çarpmada açıya θ eklenir.',
'Modülün kuvvetini almayı unutmak. 2 (cos θ + i · sin θ) sayısının 5. kuvvetinde modül 32 olur.',
ss((f'(1 − i){us("4")} kaçtır?','−4',tm((1-I)**4)),(f'(√3 + i){us("6")} kaçtır?','−64',tm((q(3)+I)**6)),(f'(cos 15° + i · sin 15°){us("12")} kaçtır?','−1',-1)))
def kokler(cx,cy,r,n_,a0,renk=K):
    P_=[(cx+r*c_(a0+360*i/n_),cy-r*s_(a0+360*i/n_)) for i in range(n_)]; return ci(cx,cy,r,'none','#c9a5af',1.8)+ln(cx-r-16,cy,cx+r+16,cy,'#444',1.1)+ln(cx,cy-r-14,cx,cy+r+14,'#444',1.1)+pg(P_,'rgba(247,223,229,.6)',renk,2.2)+''.join(ci(*z,4.6,TR,TR) for z in P_)
b=kokler(90,92,64,3,0)+tx(90,184,'z³ = 1',15,K)+kokler(270,92,64,4,45)+tx(270,184,'z⁴ = −1',15,K)+kokler(450,92,64,6,0)+tx(450,184,'z⁶ = 1',15,K)
O.sayfa('Kökler','n. dereceden kökler, çember üzerinde düzgün n-gen oluşturur',svg((4,10,540,182),b,460),[f'zₖ = {us("n")}√r · (cos {{θ + k · 360°|n}} + i · sin {{θ + k · 360°|n}})'],1,
('Kare kök','z² = 4 (cos 60° + i · sin 60°) ise z nedir?',[('modül 2, açı 30° ya da 210°','{60° + 360°|2} = 210°'),('√3 + i ve −√3 − i','iki kök')]),
('Küp kök','z³ = 8 denkleminin gerçek olmayan kökleri nelerdir?',[('2 (cos 120° + i · sin 120°)','açılar 0°, 120°, 240°'),('−1 + √3 i ve −1 − √3 i','iki kök')]),
'Açıya 360° eklemek sayıyı değiştirmez, ama n’ye bölününce yeni bir açı verir. n farklı kök böyle çıkar.',
'Tek kök yazıp bırakmak. n. dereceden kökün n değeri vardır.',
ss(('z³ = 1 denkleminin köklerinin toplamı kaçtır?','0',0),('z⁴ = 16 denkleminin kaç kökü gerçektir?','2',2),('z⁶ = 1 köklerinin oluşturduğu altıgenin bir kenarı kaç birimdir?','1',1)))
assert tm((q(3)+I)**2)==tm(4*cis(60)) and tm((-1+q(3)*I)**3)==8
p=Pl(210,160,(-2.4,3.6),(-.5,3.9),ad=('',''))
for (u,v),l,c0,dx,dy,an in(((3,2),'z = 3 + 2i',K,4,-8,'middle'),((-2,3),'i · z = −2 + 3i',TR,0,-8,'middle')): p.b+=ok(p.X(0),p.Y(0),p.X(u),p.Y(v),c0,3); p.l(u,v,l,dx,dy,c0,13.5,an)
O.sayfa('Döndürme ve Geometri','i ile çarpmak 90° döndürmektir',p.yaz(310,480).replace('</svg>',yz(300,74,'cos θ + i sin θ ile çarp:',D,14)+yz(300,96,'θ kadar döner, boyu değişmez',D,14)+yz(300,126,'|z − w|: iki nokta arası uzaklık',TR,14)+'</svg>'),['|z − w| = r: merkezi w, yarıçapı r olan çember'],1,
('Döndür','4 + 2i noktası orijin etrafında 90° dönünce hangi noktaya gelir?',[('i · (4 + 2i)','90° için i ile çarp'),(chk('−2 + 4i',sp.expand(I*(4+2*I))),'i² = −1')]),
('En büyük uzaklık','|z − 3 − 4i| = 2 ise |z| en çok kaçtır?',[('merkez 3 + 4i, yarıçap 2','çember'),('|3 + 4i| = 5','merkezin orijine uzaklığı'),(chk('7',7),'5 + 2')]),
'i’nin modülü 1, argümenti 90°’dir. Çarpınca boy değişmez, açıya 90° eklenir.',
'|z − 3 − 4i| ifadesinde merkezi −3 − 4i sanmak. Merkez, çıkarılan sayıdır: 3 + 4i.',
ss(('5 + i noktası orijin etrafında 180° dönünce hangi sayı olur?','−5 − i',-5-I),('|z − 6i| = 2 ise |z| en az kaçtır?','4',4),('1 + 2i ile 4 + 6i arasındaki uzaklık kaçtır?','5',5)))
t=TestM(AD,'<span>Modül, argüment • Çarpma, bölme •</span><span>De Moivre • Kökler • Geometri</span>',157); k=t.q; z=t.qc
k('z = −5 + 12i olduğuna göre |z| kaçtır?','13',13,['7','12','15','17','√119'],'√(25 + 144) = 13.')
k('z = √3 − i sayısının [0°, 360°) aralığındaki argümenti kaç derecedir?','330',330,['30','60','150','210','300'],'4. bölgede tan θ = −{1|√3}: 360° − 30° = 330°.')
t.qs('z = −2 − 2i sayısının kutupsal biçimi aşağıdakilerden hangisidir?',C_('2√2',225),[C_('2√2',45),C_('2√2',135),C_('4',225),C_('2',225)],'|z| = √8 = 2√2; 3. bölgede argüment 225°.')
z('z = 6 (cos 120° + i · sin 120°) sayısı aşağıdakilerden hangisine eşittir?','−3 + 3√3 i',6*cis(120),['3 + 3√3 i','−3 − 3√3 i','−3√3 + 3i','3√3 − 3i'],'6 · (−{1|2} + {√3|2} i).')
k('|z| = 4 olduğuna göre |(3 + 4i) · z²| kaçtır?','80',80,['20','40','60','100','400'],'|3 + 4i| · |z|² = 5 · 16.')
z('2 (cos 50° + i · sin 50°) · 4 (cos 40° + i · sin 40°) çarpımı kaçtır?','8i',8*I,['8','−8','−8i','4 + 4i'],'8 (cos 90° + i · sin 90°).')
z('{12 (cos 170° + i · sin 170°)|3 (cos 35° + i · sin 35°)} bölümü kaçtır?','−2√2 + 2√2 i',4*cis(135),['2√2 + 2√2 i','−2 + 2i','−4 + 4i','2√2 − 2√2 i'],'4 (cos 135° + i · sin 135°).')
z(f'(1 + i){us("10")} sayısı aşağıdakilerden hangisine eşittir?','32i',tm((1+I)**10),['32','−32','−32i','16 + 16i'],'(√2)¹⁰ = 32, 10 · 45° = 450° → 90°.')
z(f'(1 + √3 i){us("6")} sayısı aşağıdakilerden hangisine eşittir?','64',tm((1+q(3)*I)**6),['−64','64i','−64i','32'],'2⁶ = 64, 6 · 60° = 360°.')
z(f'(cos 12° + i · sin 12°){us("20")} sayısı aşağıdakilerden hangisine eşittir?','−{1|2} − {√3|2} i',cis(240),['−{1|2} + {√3|2} i','{1|2} − {√3|2} i','−{√3|2} − {1|2} i','−1'],'20 · 12° = 240°.')
k(f'(cos 9° + i · sin 9°){us("n")} sayısı gerçek olduğuna göre n’nin en küçük pozitif tam sayı değeri kaçtır?','20',20,['5','10','15','36','40'],'9n, 180’in katı olmalı: n = 20.')
k('{(1 + i)⁶|(1 − i)⁴} sayısının modülü kaçtır?','2',2,['1','√2','2√2','4','8'],'{(√2)⁶|(√2)⁴} = (√2)² = 2.')
z('z² = −4i denkleminin köklerinden biri aşağıdakilerden hangisidir?','−√2 + √2 i',-q(2)+q(2)*I,['√2 + √2 i','2 − 2i','−√2 − √2 i','2i'],'−4i = 4 (cos 270° + i · sin 270°). Kökler 135° ve 315°, modül 2.'); assert tm((-q(2)+q(2)*I)**2)==-4*I and tm((q(2)+q(2)*I)**2)==4*I
z('z³ = −27 denkleminin köklerinden biri aşağıdakilerden hangisidir?','{3|2} + {3√3|2} i',3*cis(60),['3','−{3|2} + {3√3|2} i','3i','{3√3|2} + {3|2} i'],'Açılar 60°, 180°, 300°; modül 3.')
k('z⁸ = 1 denkleminin köklerinden kaç tanesinin gerçek kısmı pozitiftir?','3',3,['2','4','5','6','1'],'Açılar 0°, 45°, 315°.')
b=kokler(100,92,66,3,90)+tx(112,20,'2i',14,TR)+tx(184,97,'',1)
k('Köşeleri z³ = −8i denkleminin kökleri olan üçgen şekilde verilmiştir.','3√3',3*q(3),['4','2√3','4√3','6','6√3'],'Yarıçapı 2 olan çembere çizilen eşkenar üçgen: kenar 2√3, alan 3√3.',svg((14,6,174,166),b,150),'Üçgenin alanı kaç birimkaredir?')
assert tm((2*I)**3)==-8*I
z('2 − 5i noktası orijin etrafında saat yönünün tersine 90° döndürülünce elde edilen sayı aşağıdakilerden hangisidir?','5 + 2i',sp.expand(I*(2-5*I)),['−5 + 2i','−5 − 2i','5 − 2i','−2 + 5i'],'i · (2 − 5i) = 2i − 5i² = 5 + 2i.')
k('|z + 5 − 12i| = 4 koşulunu sağlayan z sayıları için |z| en az kaçtır?','9',9,['4','7','8','13','17'],'Merkez −5 + 12i, orijine uzaklığı 13. En az 13 − 4 = 9.')
t.qs('|z − 2| = |z − 2i| koşulunu sağlayan z noktalarının kümesi aşağıdakilerden hangisidir?','y = x doğrusu',['y = −x doğrusu','x = 1 doğrusu','merkezi orijin olan çember','y = x + 2 doğrusu'],'2 ile 2i noktalarına eşit uzaklıktaki noktalar, orta dikmedir.')
k('cos 3θ = 4cos³ θ − 3cos θ eşitliği (cos θ + i · sin θ)³ açılımının gerçek kısmından bulunur. Aynı yolla sin 3θ’nın açılımında sin θ’nın katsayısı kaçtır?','3',3,['−4','−3','1','2','4'],'Sanal kısım: 3cos² θ sin θ − sin³ θ = 3 sin θ − 4 sin³ θ.')
cikti(O,t,'karmasik-sayilarin-kutupsal-bicimi',AD,G)
