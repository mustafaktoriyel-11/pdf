from mlib import *
AD='Konikler: Elips, Hiperbol, Parabol'; G='Geometri'; q=sp.sqrt; c,s=math.cos,math.sin
O=Ozet(AD,'Elips • Dışmerkezlik ve alan • Hiperbol ve asimptotları<br>Parabol • Denklemden tanıma')
p=Pl(240,170,(-5.6,5.6),(-3.9,3.9)); par(p,lambda t:5*c(t),lambda t:3*s(t),0,2*math.pi); u=(5*c(1.05),3*s(1.05)); p.b+=ln(p.X(-4),p.Y(0),p.X(u[0]),p.Y(u[1]),TR,2.4)+ln(p.X(4),p.Y(0),p.X(u[0]),p.Y(u[1]),A,2.4); p.n(-4,0,D).n(4,0,D).n(*u,D).l(-4,0,'F₁',0,20,D,14).l(4,0,'F₂',-2,20,D,14).l(*u,'P',9,-6,D,14)
O.sayfa('Elips','İki odağa uzaklıkları toplamı sabit olan noktalar',ekle(p.yaz(230,460),(316,60,'PF₁ + PF₂ = 2a',D,15.5),(316,88,'Şekilde a = 5, b = 3, c = 4',D,14),(316,112,'asal eksen: 2a = 10',TR,14),(316,134,'yedek eksen: 2b = 6',TR,14)),['{x²|a²} + {y²|b²} = 1','a² = b² + c²'],2,
('Oku','{x²|25} + {y²|9} = 1 elipsinin odakları nedir?',[('a = 5, b = 3','paydalardan'),('c = √(25 − 9) = 4','a² = b² + c²'),('(−4, 0) ve (4, 0)','odaklar')]),
('Yaz','Odakları (±6, 0) ve asal eksen uzunluğu 20 olan elipsin denklemi nedir?',[('a = 10, c = 6','verilenler'),('b² = 100 − 36 = 64','a² = b² + c²'),('{x²|100} + {y²|64} = 1','sonuç')]),
'İki çiviye bağlanan gergin ip içinde kalem gezdirilince elips çizilir. İpin boyu hiç değişmez.',
'Büyük payda y²’nin altındayken odakları x ekseninde aramak. Odaklar uzun eksen üzerindedir.',
ss(('{x²|169} + {y²|25} = 1 elipsinde odaklar arası uzaklık kaçtır?','24',24),('{x²|49} + {y²|16} = 1 elipsinde PF₁ = 5 ise PF₂ kaçtır?','9',9),('{x²|9} + {y²|25} = 1 elipsinin asal eksen uzunluğu kaçtır?','10',10)))
b=''
for i,(e_,l) in enumerate(((0,'e = 0: çember'),(.6,'e = 0,6'),(.9,'e = 0,9'))):
    X0=90+i*180; a=66; bb=a*math.sqrt(1-e_*e_); b+=f'<ellipse cx="{X0}" cy="82" rx="{a}" ry="{bb:.1f}" fill="#fcf1f3" stroke="{K}" stroke-width="2.6"/>'+ci(X0-a*e_,82,4,TR,TR)+ci(X0+a*e_,82,4,TR,TR)+tx(X0,172,l,14,D)
O.sayfa('Dışmerkezlik ve Alan','e büyüdükçe elips basıklaşır',svg((14,8,512,172),b,440),['e = {c|a}','Alan = π · a · b'],2,
('Dışmerkezlik','{x²|100} + {y²|64} = 1 elipsinde e kaçtır?',[('c = √(100 − 64) = 6','odak'),('e = {6|10} = '+chk('{3|5}',R(3,5)),'c ÷ a')]),
('Alan','4x² + 25y² = 100 elipsinin alanı kaçtır?',[('{x²|25} + {y²|4} = 1','100’e böl'),('π · 5 · 2 = '+chk('10π',10*sp.pi),'alan')]),
'Çemberi bir yönde {b|a} oranında bastırınca elips olur. Alan da aynı oranda küçülür: πa² · {b|a} = πab.',
'Denklemi 1’e eşitlemeden a ile b’yi okumak. Önce sağ taraf 1 yapılır.',
ss(('a = 13, b = 12 olan elipste e kaçtır?','{5|13}',R(5,13)),('9x² + 16y² = 144 elipsinin alanı kaçtır?','12π',12*sp.pi),('e = {1|2} ve a = 8 olan elipste b² kaçtır?','48',48)))
p=Pl(240,170,(-7.4,7.4),(-5.4,5.4)); 
for z in(1,-1): par(p,lambda t:z*3*math.cosh(t),lambda t:4*math.sinh(t),-1.08,1.08)
for z in(1,-1): p.b+=ln(p.X(-4),p.Y(-z*16/3),p.X(4),p.Y(z*16/3),TR,1.6,'6 4')
p.n(-5,0,D).n(5,0,D).l(-5,0,'F₁',-10,18,D,13.5).l(5,0,'F₂',12,18,D,13.5)
O.sayfa('Hiperbol','İki odağa uzaklıkları farkı sabit olan noktalar',ekle(p.yaz(230,460),(322,60,'|PF₁ − PF₂| = 2a',D,15.5),(322,88,'Şekilde a = 3, b = 4, c = 5',D,14),(322,114,'Asimptotlar: y = ±4x/3',TR,14)),['{x²|a²} − {y²|b²} = 1','c² = a² + b²','y = ±{b|a} x'],3,
('Oku','{x²|9} − {y²|16} = 1 hiperbolünün odakları nedir?',[('a = 3, b = 4','paydalardan'),('c = √(9 + 16) = 5','bu kez toplama'),('(−5, 0) ve (5, 0)','odaklar')]),
('Asimptot','{x²|36} − {y²|9} = 1 hiperbolünün asimptotları nedir?',[('a = 6, b = 3','paydalardan'),('y = ±{1|2} x','{b|a} = {3|6}')]),
'x çok büyürken 1 önemsizleşir: {x²|a²} ≈ {y²|b²}. Eğri y = ±{b|a} x doğrularına yaklaşır.',
'Elipsteki a² = b² + c² bağıntısını kullanmak. Hiperbolde en büyük olan c’dir.',
ss(('{x²|64} − {y²|36} = 1 hiperbolünde odaklar arası uzaklık kaçtır?','20',20),('{x²|25} − {y²|4} = 1’in pozitif eğimli asimptotunun eğimi kaçtır?','{2|5}',R(2,5)),('{x²|16} − {y²|9} = 1’de P’nin odaklara uzaklıkları farkı kaçtır?','8',8)))
p=Pl(210,178,(-2,6.5),(-5,5)); par(p,lambda t:t*t/4,lambda t:t,-4.7,4.7); p.b+=ln(p.X(-1),p.Y(-5),p.X(-1),p.Y(5),A,2.4); P_=(4,4); p.b+=ln(p.X(1),p.Y(0),p.X(4),p.Y(4),TR,2.4)+ln(p.X(-1),p.Y(4),p.X(4),p.Y(4),TR,2.4); p.n(1,0,D).n(4,4,D).l(1,0,'F(1, 0)',6,20,D,13,'start').l(4,4,'P(4, 4)',6,16,D,13,'start').l(-1,-3.6,'x = −1',-6,0,A,13,'end').l(1.6,4,'5',0,-6,TR,14).l(2.6,2,'5',10,12,TR,14)
O.sayfa('Parabol','Odağa ve doğrultmana uzaklıkları eşit olan noktalar',ekle(p.yaz(300,490,24),(300,62,'y² = 4x,  p = 1',D,15.5),(300,90,'odak: (p, 0)',D,14),(300,112,'doğrultman: x = −p',A,14),(300,138,'PF = P’nin doğrultmana uzaklığı',TR,13)),['y² = 4px','x² = 4py'],2,
('Oku','y² = 20x parabolünün odağı ve doğrultmanı nedir?',[('4p = 20 → p = 5','karşılaştır'),('F(5, 0) ve x = −5','sonuç')]),
('Odağa uzaklık','y² = 12x üzerinde apsisi 4 olan noktanın odağa uzaklığı kaçtır?',[('p = 3','4p = 12'),('4 + 3 = '+chk('7',7),'doğrultmana uzaklık')]),
'Okulda gördüğün y = x² de bu ailedendir: x² = 4 · {1|4} · y. Odağı (0, {1|4}) noktasıdır.',
'p ile 4p’yi karıştırmak. y² = 8x için p = 2’dir, 8 değil.',
ss(('y² = 16x parabolünün odağının apsisi kaçtır?','4',4),('x² = 8y parabolünün doğrultmanı y = k ise k kaçtır?','−2',-2),('y² = 4x üzerinde odağa uzaklığı 10 olan noktanın apsisi kaçtır?','9',9)))
b=tablo(20,12,[['Denklem','Kareli terimler','Eğri'],['x² + y² = 9','katsayılar eşit','çember'],['4x² + 9y² = 36','aynı işaretli','elips'],['4x² − 9y² = 36','zıt işaretli','hiperbol'],['y² = 6x','yalnız biri var','parabol']],168,28,sz=14)
O.sayfa('Denklemden Tanıma','Kareli terimlerin katsayılarına bak',svg((14,6,518,152),b,480),[],1,
('Merkezi bul','x² + 4y² − 6x + 8y − 3 = 0 hangi eğridir?',[('(x − 3)² + 4(y + 1)² = 16','kareye tamamla'),('{(x − 3)²|16} + {(y + 1)²|4} = 1','16’ya böl'),('Merkezi (3, −1) olan elips','a = 4, b = 2')]),
('Teğet','y = x + k doğrusu {x²|16} + {y²|9} = 1 elipsine teğetse k² kaçtır?',[('25x² + 32kx + 16k² − 144 = 0','yerine koy'),('Δ = 0','tek ortak nokta'),('k² = '+chk('25',25),'16 + 9')]),
'Bir koni düzlemle kesilince bu eğriler çıkar. Düzlemin eğimi arttıkça çember, elips, parabol, hiperbol sırası görülür.',
'Katsayıya bakıp hemen karar vermek. x² + 4y² = −4 elipse benzer ama hiçbir noktası yoktur.',
ss(('x² + y² − 4x + 6y − 12 = 0 çemberinin yarıçapı kaçtır?','5',5),('x² − 9y² = 9 denklemi hangi eğridir?','hiperbol',None),('x² + 2y² − 4x + 4y = 0 elipsinin merkezinin koordinatları çarpımı kaçtır?','−2',-2)))
X_,k_=sp.symbols('X k'); assert sp.expand(144*(X_**2/16+(X_+k_)**2/9-1)-(25*X_**2+32*k_*X_+16*k_**2-144))==0 and sp.expand((X_-3)**2+4*(y+1)**2-16-(X_**2+4*y**2-6*X_+8*y-3))==0
t=TestM(AD,'<span>Elips • Hiperbol • Parabol •</span><span>Dışmerkezlik • Denklemden tanıma</span>',167); k=t.q
k('{x²|25} + {y²|9} = 1 elipsinde odaklar arası uzaklık kaçtır?','8',8,['4','6','10','2√34','16'],'c² = 25 − 9 = 16, 2c = 8.')
k('{x²|169} + {y²|144} = 1 elipsinin dışmerkezliği kaçtır?','{5|13}',R(5,13),['{5|12}','{12|13}','{1|13}','{25|169}','{7|13}'],'c = 5, a = 13.')
p=Pl(200,130,(-6.6,6.6),(-4.4,4.4),ad=('','')); par(p,lambda t:6*c(t),lambda t:4*s(t),0,2*math.pi); f_=20**.5; z0=6*c(2.1),4*s(2.1); p.b+=ln(p.X(-f_),p.Y(0),p.X(z0[0]),p.Y(z0[1]),TR,2.2)+ln(p.X(f_),p.Y(0),p.X(z0[0]),p.Y(z0[1]),A,2.2); p.n(-f_,0,D).n(f_,0,D).n(*z0,D).l(-f_,0,'F₁',0,18,D,13).l(f_,0,'F₂',0,18,D,13).l(*z0,'P',-8,-6,D,13)
k('Şekilde {x²|36} + {y²|16} = 1 elipsi ve odakları verilmiştir.','8',8,['6','7','9','10','2'],'PF₁ + PF₂ = 2a = 12.',p.yaz(0,215),'PF₁ = 4 ise PF₂ kaçtır?')
k('4x² + 9y² = 36 elipsinin alanı kaçtır?','6π',6*sp.pi,['4π','9π','12π','13π','36π'],'{x²|9} + {y²|4} = 1: a = 3, b = 2.')
t.qs('Odakları (−3, 0) ve (3, 0), asal eksen uzunluğu 10 olan elipsin denklemi aşağıdakilerden hangisidir?','{x²|25} + {y²|16} = 1',['{x²|25} + {y²|9} = 1','{x²|16} + {y²|25} = 1','{x²|100} + {y²|91} = 1','{x²|25} − {y²|16} = 1'],'a = 5, c = 3, b² = 16.')
k('P noktası {x²|100} + {y²|64} = 1 elipsi üzerindedir ve odaklarla doğrusal değildir. PF₁F₂ üçgeninin çevresi kaçtır?','32',32,['20','26','28','36','40'],'2a + 2c = 20 + 12.')
k('{x²|9} − {y²|16} = 1 hiperbolünde odaklar arası uzaklık kaçtır?','10',10,['5','6','8','2√7','14'],'c² = 9 + 16 = 25.')
k('{x²|16} − {y²|9} = 1 hiperbolünün pozitif eğimli asimptotunun eğimi kaçtır?','{3|4}',R(3,4),['{9|16}','{4|3}','{5|4}','{3|5}','{16|9}'],'{b|a} = {3|4}.')
k('{x²|a²} − {y²|20} = 1 hiperbolünün bir odağı (6, 0) olduğuna göre a’nın pozitif değeri kaçtır?','4',4,['2','3','5','16','2√14'],'36 = a² + 20.')
k('Asimptotları y = ±2x ve köşeleri (±3, 0) olan hiperbolün odaklarından birinin apsisi 3√n olduğuna göre n kaçtır?','5',5,['2','3','4','6','9'],'a = 3, b = 6, c = √45 = 3√5.')
k('y² = 12x parabolünün odağının apsisi kaçtır?','3',3,['4','6','8','12','{3|4}'],'4p = 12 → p = 3.')
k('y² = 8x parabolü üzerinde apsisi 6 olan noktanın odağa uzaklığı kaçtır?','8',8,['4','6','4√3','10','14'],'p = 2: 6 + 2 = 8.')
k('Odağı (0, 2) ve doğrultmanı y = −2 olan parabol, A(8, n) noktasından geçiyor. n kaçtır?','8',8,['2','4','6','16','32'],'x² = 8y → 64 = 8n.')
k('9x² + 4y² − 36x + 8y + 4 = 0 elipsinin merkezinin koordinatları toplamı kaçtır?','1',1,['−3','−1','2','3','−2'],'9(x − 2)² + 4(y + 1)² = 36: merkez (2, −1).')
t.qs('Aşağıdakilerden hangisi bir hiperbolün denklemidir?','x² − 4y² = 4',['x² + 4y² = 4','x² + y² = 4','y² = 4x','4x² + y² = 4'],'Kareli terimlerin işaretleri zıttır.')
k('Aralarında 24 cm olan iki çiviye 26 cm’lik ipin uçları bağlanıyor. İp kalemle gerilerek elips çiziliyor. Elipsin yedek ekseninin uzunluğu kaç cm’dir?','10',10,['5','8','12','13','2'],'2a = 26, 2c = 24: b² = 169 − 144 = 25, 2b = 10.')
b=path('M20 110 A100 60 0 0 1 220 110Z','#fcf1f3',K,2.6)+ln(6,110,234,110,'#444',2)+ln(200,110,200,74,TR,2.6)+tx(120,128,'20 m',14,D)+ln(120,110,120,50,'#c9a5af',1.6,'5 4')+tx(134,86,'6 m',13,D,'start')+tx(206,64,'?',15,TR,'start')
k('Kesiti yarım elips olan bir tünelin tabanı 20 m, en yüksek noktası 6 m’dir.','{18|5}',R(18,5),['{12|5}','3','4','{24|5}','{6|5}'],'{64|100} + {h²|36} = 1 → h² = 36 · {36|100}, h = {18|5}.',svg((4,40,232,94),b,215),'Tabanın ortasından 8 m uzakta tünelin yüksekliği kaç metredir?')
k('Kesiti parabol olan bir çanak antenin çapı 120 cm, derinliği 20 cm’dir. Alıcı odağa konduğuna göre alıcının çanağın dibine uzaklığı kaç cm’dir?','45',45,['20','30','36','60','90'],'x² = 4py: 60² = 4p · 20 → p = 45.')
k('0 &lt; n &lt; 16 olmak üzere {x²|16} + {y²|n} = 1 elipsinin dışmerkezliği {1|2} olduğuna göre n kaçtır?','12',12,['4','8','10','14','9'],'c = 2, n = 16 − 4.')
k('y = x + k doğrusu {x²|9} + {y²|16} = 1 elipsine teğet olduğuna göre k’nin pozitif değeri kaçtır?','5',5,['3','4','7','25','√7'],'k² = 9 + 16 = 25.')
cikti(O,t,'konikler',AD,G)
