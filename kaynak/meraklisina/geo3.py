from mlib import *
AD='Uzayda Doğru ve Düzlem'; G='Geometri'; q=sp.sqrt; V3=lambda *a:sp.Matrix(a)
O=Ozet(AD,'Uzayda nokta ve uzaklık • Vektörel çarpım • Doğru<br>Düzlem • Uzaklık, açı ve kesişim')
def U(x0,y0,k=22):         # eğik izdüşüm: x sola-aşağı, y sağa, z yukarı
    return lambda a,b,c:(x0-a*k*.55+b*k,y0+a*k*.45-c*k)
def eks(P,a,b,c): return ''.join(ok(*P(0,0,0),*P(*z),'#444',1.5)+tx(P(*w)[0],P(*w)[1]+5,l,14,'#444') for z,w,l in(((a,0,0),(a+.7,0,0),'x'),((0,b,0),(0,b+.5,0),'y'),((0,0,c),(0,0,c+.45),'z')))
def ky(P,a,b,c1='#d8b48a'): return ln(*P(*a),*P(*b),c1,1.5,'4 4')
P=U(80,132,26); A_=(3,4,3); b=eks(P,4.6,5.6,4.2)
for a_,b_ in(((3,0,0),(3,4,0)),((0,4,0),(3,4,0)),((3,4,0),(3,4,3)),((0,0,0),(3,4,0))): b+=ky(P,a_,b_)
b+=ok(*P(0,0,0),*P(*A_),K,3)+ci(*P(*A_),4.5,TR,TR)+tx(P(*A_)[0]+10,P(*A_)[1]-2,'A(3, 4, 3)',14,TR,'start')
b+=yz(270,60,'önce 3 birim x yönünde',D,14)+yz(270,82,'sonra 4 birim y yönünde',D,14)+yz(270,104,'sonra 3 birim yukarı',D,14)+yz(270,134,'|OA| = √(9 + 16 + 9) = √34',TR,14.5)
O.sayfa('Uzayda Nokta ve Uzaklık','Üçüncü sayı yüksekliktir',svg((-4,2,520,196),b,450),['|AB| = √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²)'],1,
('Uzaklık','A(1, 2, 3) ile B(3, 5, 9) arasındaki uzaklık kaçtır?',[('(2, 3, 6)','B − A'),('√(4 + 9 + 36) = '+chk('7',7),'sonuç')]),
('Küre','x² + y² + z² − 4x + 2z − 4 = 0 küresinin yarıçapı kaçtır?',[('(x − 2)² + y² + (z + 1)² = 9','kareye tamamla'),('r = '+chk('3',3),'merkez (2, 0, −1)')]),
'Önce tabandaki köşegen, sonra yükseklik: Pisagor iki kez uygulanınca üçüncü kare de köke girer.',
'z eksenindeki noktayı (0, 0, z) yerine (z, 0, 0) yazmak. Sıra hep x, y, z’dir.',
ss(('Orijin ile (2, −1, 2) arasındaki uzaklık kaçtır?','3',3),('A(1, 0, 4), B(5, 2, 0) doğru parçasının orta noktasının koordinatları toplamı kaçtır?','6',6),('Boyutları 2, 3, 6 olan kutunun cisim köşegeni kaçtır?','7',7)))
P=U(110,120,26); u_,v_=(2,.4,0),(0,3,0); b=pg([P(0,0,0),P(*u_),P(2,3.4,0),P(*v_)],'#fcf1f3','#c9a5af',1.6)+ok(*P(0,0,0),*P(*u_),A,3)+ok(*P(0,0,0),*P(*v_),K,3)+ok(*P(0,0,0),*P(0,0,3.4),TR,3.4)+tx(P(*u_)[0]-10,P(*u_)[1]+6,'u',16,A)+tx(P(*v_)[0]+12,P(*v_)[1]+5,'v',16,K)+tx(P(0,0,3.4)[0]+10,P(0,0,3.4)[1]+8,'u × v',15,TR,'start')
b+=yz(260,54,'u × v, u’ya da v’ye de diktir.',D,14)+yz(260,82,'Uzunluğu paralelkenarın alanıdır.',D,14)+yz(260,112,'u × v = −(v × u)',TR,15)
O.sayfa('Vektörel Çarpım','İki vektöre birden dik olan vektör',svg((56,20,480,136),b,440),['(a, b, c) × (d, e, f) = (bf − ce, cd − af, ae − bd)'],1,
('Hesapla','(1, 2, 0) × (3, 1, 2) nedir?',[('2 · 2 − 0 · 1 = 4','birinci'),('0 · 3 − 1 · 2 = −2','ikinci'),('1 · 1 − 2 · 3 = −5','üçüncü'),('(4, −2, −5)','sonuç')]),
('Üçgenin alanı','O, A(2, 0, 0), B(0, 3, 0) üçgeninin alanı kaçtır?',[('(0, 0, 6)','A × B'),('{6|2} = '+chk('3',3),'yarısı')]),
'Sonucu u ile iç çarparsan 0 çıkar: (4, −2, −5) · (1, 2, 0) = 4 − 4 = 0.',
'Sıranın önemsiz olduğunu sanmak. Sıra değişince sonuç ters yöne döner.',
ss(('(1, 0, 0) × (0, 1, 0) çarpımının üçüncü bileşeni kaçtır?','1',1),('(2, 1, 1) × (1, 1, 0) bileşenleri toplamı kaçtır?','1',sum(V3(2,1,1).cross(V3(1,1,0)))),('(3, 0, 0) ile (1, 4, 0) üzerine kurulan paralelkenarın alanı kaçtır?','12',12)))
assert V3(1,2,0).cross(V3(3,1,2))==V3(4,-2,-5)
P=U(80,140,24); A0=(1,1,2.6); d_=(0,2,.7); f=lambda z:tuple(A0[i]+z*d_[i] for i in range(3)); b=eks(P,3.6,6.4,4.6)+ln(*P(*f(-.6)),*P(*f(2.5)),'#c9a5af',2.4)+ok(*P(*A0),*P(*f(1)),TR,3.6)+ci(*P(*A0),5,D,D)+ci(*P(*f(2)),4.5,K,K)+tx(P(*A0)[0]-2,P(*A0)[1]+22,'A',14.5,D)+tx(P(*f(.6))[0],P(*f(.6))[1]-12,'v',15,TR)+tx(P(*f(2))[0]+4,P(*f(2))[1]+20,'A + 2v',13.5,K)
b+=yz(280,66,'A’dan başla, v yönünde git.',D,14)+yz(280,92,'t her gerçek sayı olabilir.',D,14)+yz(280,120,'(x, y, z) = A + t · v',TR,15)
O.sayfa('Uzayda Doğru','Bir nokta ve bir yön yeter',svg((20,10,500,194),b,440),['x = x₀ + at, y = y₀ + bt, z = z₀ + ct','{x − x₀|a} = {y − y₀|b} = {z − z₀|c}'],2,
('Denklemi yaz','A(1, 2, 0) ve B(3, 1, 4)’ten geçen doğru nedir?',[('v = (2, −1, 4)','B − A'),('x = 1 + 2t, y = 2 − t, z = 4t','A’dan başla')]),
('Üzerinde mi?','(7, −1, 12) bu doğrunun üzerinde midir?',[('1 + 2t = 7 → t = 3','x’ten t’yi bul'),('2 − 3 = −1, 4 · 3 = 12','y ve z’yi denetle'),('Üzerindedir','ikisi de tutuyor')]),
'Uzayda iki doğru kesişmeden ve paralel olmadan da durabilir. Bunlara aykırı doğrular denir.',
'Yalnız bir koordinatı denetlemek. Aynı t değeri üç koordinatı da sağlamalıdır.',
ss(('x = 2 + t, y = 1 − 3t, z = 5t doğrusunda z = 10 iken y kaçtır?','−5',-5),('{x − 1|2} = {y + 3|k} = {z|4} doğrusu (1, 5, 2) vektörüne paralelse k kaçtır?','10',10),('x = 3 − t, y = 2t, z = 1 + t doğrusunun xy düzlemini kestiği noktanın apsisi kaçtır?','4',4)))
P=U(80,140,24); b=eks(P,4.2,5.4,4.6)+pg([P(3,0,0),P(0,4,0),P(0,0,3)],'rgba(247,223,229,.7)',K,2.2)+tx(P(3,0,0)[0]-10,P(3,0,0)[1]-8,'2',14,D)+tx(P(0,4,0)[0],P(0,4,0)[1]+18,'3',14,D)+tx(P(0,0,3)[0]-12,P(0,0,3)[1]+4,'6',14,D); c0=P(.7,1.3,1.05); b+=ok(*c0,c0[0]+34,c0[1]-44,TR,3.4)+tx(c0[0]+46,c0[1]-44,'n = (3, 2, 1)',14,TR,'start')
b+=yz(290,96,'3x + 2y + z = 6',K,16)+yz(290,122,'eksenleri 2, 3 ve 6’da keser',D,14)+yz(290,148,'n: düzleme dik (normal)',TR,14)
O.sayfa('Düzlem','Bir nokta ve düzleme dik bir vektör yeter',svg((6,10,520,206),b,440),['ax + by + cz + d = 0 ise normal (a, b, c)','{x|p} + {y|q} + {z|r} = 1'],2,
('Normalden','A(1, −1, 2)’den geçen, normali (2, 3, 1) olan düzlem nedir?',[('2(x − 1) + 3(y + 1) + (z − 2) = 0','n · AP = 0'),('2x + 3y + z − 1 = 0','düzenle')]),
('Üç noktadan','(2, 0, 0), (0, 3, 0), (0, 0, 6) noktalarından geçen düzlem nedir?',[('{x|2} + {y|3} + {z|6} = 1','eksen kesenler'),('3x + 2y + z = 6','6 ile çarp')]),
'Düzlemdeki her P noktası için AP vektörü n’ye diktir. İç çarpımın 0 olması denklemi verir.',
'z yazmayınca doğru sanmak. Uzayda x + y = 3 bir düzlemdir ve z eksenine paraleldir.',
ss(('2x − y + 3z = k düzlemi (1, 4, 2)’den geçiyorsa k kaçtır?','4',4),('x + 2y + 4z = 8 düzlemi z eksenini hangi z değerinde keser?','2',2),('x + 2y + 4z = 8 düzleminin eksenlerle oluşturduğu dört yüzlünün hacmi kaçtır?','{32|3}',R(32,3))))
b=pg([(30,130),(210,130),(260,86),(80,86)],'#fcf1f3',K,2.2)+ln(160,20,160,108,TR,2.8)+ci(160,20,5,D,D)+pg([(160,98),(170,98),(170,108),(160,108)],'none',TR,1.6)+tx(172,24,'P(x₀, y₀, z₀)',14,D,'start')+tx(150,66,'d',16,TR,'end')
b+=yz(300,58,'iki düzlemin açısı = normallerin açısı',D,13.5)+yz(300,84,'doğru ile düzlem: t’yi yerine koy',D,13.5)+yz(300,110,'v · n = 0 ise doğru düzleme paralel',TR,13.5)
O.sayfa('Uzaklık, Açı ve Kesişim','Her soruda önce normal vektörü yaz',svg((20,6,560,132),b,500),['d = {|ax₀ + by₀ + cz₀ + d|&#8203;|√(a² + b² + c²)}'.replace('{|ax₀ + by₀ + cz₀ + d|&#8203;|√(a² + b² + c²)}','(ax₀ + by₀ + cz₀ + k’nin mutlak değeri) ÷ √(a² + b² + c²)').replace('d = ','uzaklık = ')],1,
('Uzaklık','(1, 2, 3)’ün x + 2y + 2z − 2 = 0 düzlemine uzaklığı kaçtır?',[('1 + 4 + 6 − 2 = 9','yerine koy'),('√(1 + 4 + 4) = 3','normalin boyu'),('9 ÷ 3 = '+chk('3',3),'uzaklık')]),
('Kesişim','x = t, y = 1 + t, z = 2t doğrusu x + y + z = 9 düzlemini nerede keser?',[('4t + 1 = 9 → t = 2','yerine koy'),('(2, 3, 4)','noktayı yaz')]),
'P’den düzleme inen dikme normale paraleldir. Uzaklık, AP vektörünün n üzerindeki gölgesidir.',
'Formülde sabit terimi karşıda bırakmak. Önce her şey sol tarafa alınır.',
ss(('Orijinin 2x − y + 2z = 12 düzlemine uzaklığı kaçtır?','4',4),('x + z = 1 ile y + z = 3 düzlemleri arasındaki dar açı kaç derecedir?','60',60),('x = 1 + 2t, y = kt, z = 3 − t doğrusu x + y + 4z = 5’e paralelse k kaçtır?','2',2)))
t=TestM(AD,'<span>Uzaklık • Vektörel çarpım • Doğru •</span><span>Düzlem • Açı ve kesişim</span>',173); k=t.q
k('A(1, −2, 3) ile B(3, 1, 9) noktaları arasındaki uzaklık kaçtır?','7',7,['5','6','8','√41','11'],'(2, 3, 6): √49.')
k('(2, −1, 3) ile (k, 4, 2) vektörleri dik olduğuna göre k kaçtır?','−1',-1,['−5','−2','1','2','5'],'2k − 4 + 6 = 0.')
k('(1, 0, 2) × (0, 3, 1) vektörel çarpımının bileşenleri toplamı kaçtır?','−4',sum(V3(1,0,2).cross(V3(0,3,1))),['−10','−2','2','4','10'],'(−6, −1, 3).')
k('Köşeleri A(1, 0, 0), B(0, 2, 0) ve C(0, 0, 3) olan üçgenin alanı kaç birimkaredir?','{7|2}',V3(-1,2,0).cross(V3(-1,0,3)).norm()/2,['3','{5|2}','{9|2}','6','7'],'AB × AC = (6, 3, 2), uzunluğu 7. Alan yarısıdır.')
k('(1, 2, −1) noktasından geçen, yönü (2, −1, 3) olan doğru üzerinde z = 8 olan noktanın apsisi kaçtır?','7',7,['3','5','6','8','9'],'−1 + 3t = 8 → t = 3, x = 7.')
k('{x − 1|2} = {y + 3|4} = {z|k} doğrusu (3, 6, −9) vektörüne paralel olduğuna göre k kaçtır?','−6',-6,['−9','−4','−3','4','6'],'(2, 4, k) ile (3, 6, −9) orantılı: oran {2|3}.')
t.qs('(1, 2, 3) noktasından geçen ve normali (2, −1, 4) olan düzlem aşağıdakilerden hangisidir?','2x − y + 4z = 12',['2x − y + 4z = 16','2x + y + 4z = 16','x + 2y + 3z = 12','2x − y + 4z = 0'],'2 · 1 − 2 + 4 · 3 = 12.')
k('(2, −1, 3) noktasının 2x − y + 2z + 1 = 0 düzlemine uzaklığı kaçtır?','4',4,['2','3','5','6','12'],'{4 + 1 + 6 + 1|3} = 4.')
k('x + 2y − 2z = 3 ile x + 2y − 2z = 12 düzlemleri arasındaki uzaklık kaçtır?','3',3,['1','2','4','5','9'],'{12 − 3|3} = 3.')
k('x + y = 1 ile y + z = 2 düzlemleri arasındaki dar açı kaç derecedir?','60',60,['30','45','75','90','15'],'Normaller (1, 1, 0) ve (0, 1, 1): cos θ = {1|2}.')
k('kx + 2y − z = 1 ile 3x − y + 4z = 0 düzlemleri dik olduğuna göre k kaçtır?','2',2,['−2','1','3','4','6'],'3k − 2 − 4 = 0.')
k('x = 1 + t, y = 2 − t, z = 3 + 2t doğrusunun x + y + z = 10 düzlemini kestiği noktada z kaçtır?','7',7,['3','4','5','6','9'],'6 + 2t = 10 → t = 2, z = 7.')
k('Yönü (2, k, 1) olan doğru 3x − 2y + 4z = 5 düzlemine paralel olduğuna göre k kaçtır?','5',5,['−5','1','2','3','10'],'6 − 2k + 4 = 0.')
k('Yönü (1, 2, −2) olan doğru ax + 4y + bz = 1 düzlemine dik olduğuna göre a · b kaçtır?','−8',-8,['−16','−4','−2','2','8'],'Normal (1, 2, −2)’ye paralel: a = 2, b = −4.')
k('x² + y² + z² − 2x + 4y − 4 = 0 küresinin yarıçapı kaçtır?','3',3,['1','2','4','5','9'],'(x − 1)² + (y + 2)² + z² = 9.')
k('Merkezi orijin ve yarıçapı 5 olan küre 2x + 2y + z = 9 düzlemiyle kesiliyor. Kesit çemberinin yarıçapı kaçtır?','4',4,['2','3','√7','2√3','√34'],'Düzleme uzaklık 3; 5² − 3² = 16.')
P=U(60,120,20); cs=[(3,0,0),(3,4,0),(0,4,0),(0,0,0)]; hh=4.6
b=''.join(ln(*P(*cs[i]),*P(*cs[(i+1)%4]),K if i<2 else '#c9a5af',2 if i<2 else 1.5,'' if i<2 else '4 4')+ln(*P(*cs[i][:2],hh),*P(*cs[(i+1)%4][:2],hh),K,2)+ln(*P(*cs[i]),*P(*cs[i][:2],hh),K if i<3 else '#c9a5af',2 if i<3 else 1.5,'' if i<3 else '4 4') for i in range(4))+ln(*P(3,0,0),*P(0,4,hh),TR,3)+tx(P(3,2,0)[0],P(3,2,0)[1]+18,'4',14,D)+tx(P(1.5,4,0)[0]+12,P(1.5,4,0)[1]+10,'3',14,D)+tx(P(0,4,2)[0]+16,P(0,4,2)[1],'12',14,D)
k('Şekilde boyutları 3, 4 ve 12 olan dikdörtgenler prizması verilmiştir.','13',13,['5','12','15','√153','19'],'√(9 + 16 + 144) = 13.',svg((14,14,160,154),b,150),'Turuncu cisim köşegeninin uzunluğu kaçtır?')
k('Bir dron (0, 0, 10) noktasından kalkıp saniyede (2, 1, 2) m’lik sabit hızla ilerliyor. 5 saniye sonra başladığı noktadan kaç metre uzaktadır?','15',15,['5','10','25','20','30'],'Hızın büyüklüğü √(4 + 1 + 4) = 3; 3 · 5 = 15.')
k('Köşeleri A(1, 2, 3), B(4, 0, −1) ve C(1, 4, 7) olan üçgenin ağırlık merkezinin koordinatları toplamı kaçtır?','7',7,['6','8','9','14','21'],'(2, 2, 3).')
k('3x + 2y + z = 6 düzleminin eksenleri kestiği noktalar ve orijin bir dört yüzlü oluşturuyor. Hacmi kaç birimküptür?','6',6,['3','12','18','36','9'],'{2 · 3 · 6|6} = 6.')
cikti(O,t,'uzayda-dogru-ve-duzlem',AD,G)
