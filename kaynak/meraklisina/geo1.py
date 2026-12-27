from mlib import *
AD='Vektörler'; G='Geometri'; V=lambda z:f'<span style="border-top:1.4px solid;padding:0 1px;line-height:1">{z}</span>'; q=sp.sqrt; u,v,w=V('u'),V('v'),V('w')
O=Ozet(AD,'Bileşenler ve uzunluk • Toplama • İç çarpım ve açı<br>İzdüşüm • Doğrunun vektörel denklemi')
def grid(W,H,xr,yr): 
    p=Pl(W,H,xr,yr); g=''
    for i in range(math.ceil(xr[0]),int(xr[1])+1): g+=ln(p.X(i),p.Y(yr[0]),p.X(i),p.Y(yr[1]),'#ead9de',1)
    for j in range(math.ceil(yr[0]),int(yr[1])+1): g+=ln(p.X(xr[0]),p.Y(j),p.X(xr[1]),p.Y(j),'#ead9de',1)
    p.b=g+p.b; return p
vk=lambda p,a,b_,c1,k=3.2: ok(p.X(a[0]),p.Y(a[1]),p.X(b_[0]),p.Y(b_[1]),c1,k)
p=grid(230,162,(0,7),(0,5)); p.b+=vk(p,(1,1),(5,4),K); p.ks(1,1,5,1).ks(5,1,5,4).l(1,1,'A(1, 1)',2,18,D,13).l(5,4,'B(5, 4)',4,-8,D,13).l(3,1,'4',0,17,TR,14).l(5,2.5,'3',12,5,TR,14).l(2.8,2.6,'5',-6,-6,K,15)
O.sayfa('Vektör Nedir?','Uzunluğu ve yönü olan ok: bitişten başlangıcı çıkar',p.yaz(230,460).replace('</svg>',yz(310,64,'AB = B − A = (4, 3)',K,15.5)+yz(310,94,'|AB| = √(16 + 9) = 5',TR,15.5)+'</svg>'),[f'{V("AB")} = (x₂ − x₁, y₂ − y₁)',f'|{u}| = √(a² + b²)'],2,
('Bileşen',f'A(2, −1), B(−1, 3) ise {V("AB")} ve uzunluğu nedir?',[('(−1 − 2, 3 + 1) = (−3, 4)','B − A'),(chk('5',5),'√(9 + 16)')]),
('Birim vektör',f'{u} = (6, 8) ile aynı yönlü birim vektör nedir?',[(f'|{u}| = 10','uzunluk'),('({3|5}, {4|5})','uzunluğa böl')]),
'Ok, düzlemde kaydırılınca değişmez. Yalnız kaç birim sağa ve kaç birim yukarı gittiği önemlidir.',
f'{V("AB")} için A − B yazmak. Bu, ters yöndeki {V("BA")} vektörüdür.',
ss((f'A(1, 2), B(4, 6) ise |{V("AB")}| kaçtır?','5',5),(f'{u} = (5, −12) ise |{u}| kaçtır?','13',13),(f'{V("AB")} = (2, 5) ve A(1, −3) ise B’nin ordinatı kaçtır?','2',2)))
p=grid(230,150,(0,8),(0,5)); p.b+=vk(p,(1,1),(5,2),K)+vk(p,(1,1),(2.5,4),A)+vk(p,(1,1),(6.5,5),TR,3.6); p.ks(5,2,6.5,5,'#c9a5af').ks(2.5,4,6.5,5,'#c9a5af').l(5,2,'u',8,14,K,16).l(2.5,4,'v',-14,2,A,16).l(6.5,5,'u + v',8,8,TR,15,'start')
O.sayfa('Toplama ve Sayıyla Çarpma','Uç uca ekle ya da paralelkenarı tamamla',p.yaz(270,460).replace('</svg>',yz(310,60,'bileşenler toplanır',D,14.5)+yz(310,86,'k · u: boyu |k| katı,',D,14.5)+yz(310,106,'k eksi ise yön ters',D,14.5)+'</svg>'),['(a, b) + (c, d) = (a + c, b + d)',f'paralel: {u} = k · {v}'],2,
('Hesapla',f'{u} = (3, −1), {v} = (−2, 4) ise 2{u} + {v} nedir?',[('(6, −2) + (−2, 4)','2 ile çarp'),('(4, 2)','bileşenleri topla')]),
('Paralel mi?',f'{u} = (k, 6) ile {v} = (2, 3) paralelse k kaçtır?',[('{k|2} = {6|3}','oranlar eşit'),(chk('4',4),'sonuç')]),
'Önce u kadar, sonra v kadar yürürsen u + v’nin ucuna varırsın. Sıra değişse de varış aynıdır.',
f'|{u} + {v}| = |{u}| + |{v}| yazmak. Bu yalnız iki vektör aynı yönlüyken doğrudur.',
ss((f'{u} = (1, 4), {v} = (3, −1) ise |{u} + {v}| kaçtır?','5',5),(f'(4, −6) ile (m, 9) paralelse m kaçtır?','−6',-6),(f'Birbirine dik ve uzunlukları 5 ve 12 olan iki vektörün toplamının uzunluğu kaçtır?','13',13)))
p=grid(210,150,(0,6),(0,4.3)); p.b+=vk(p,(0,0),(4,1),K)+vk(p,(0,0),(2,3.5),A); a1=math.degrees(math.atan2(p.Y(0)-p.Y(1),p.X(4)-p.X(0)));a2=math.degrees(math.atan2(p.Y(0)-p.Y(3.5),p.X(2)-p.X(0))); p.b+=yay(p.X(0),p.Y(0),40,a1,a2,TR,2.2)+tx(p.X(0)+56*c_((a1+a2)/2),p.Y(0)-56*s_((a1+a2)/2)+5,'θ',15,TR); p.l(4,1,'u',12,4,K,16).l(2,3.5,'v',-10,-2,A,16)
O.sayfa('İç Çarpım ve Açı','İç çarpım 0 ise vektörler diktir',p.yaz(240,440).replace('</svg>',yz(290,60,'sonuç bir sayıdır',D,14.5)+yz(290,86,'artı: dar açı',D,14.5)+yz(290,108,'eksi: geniş açı',D,14.5)+yz(290,132,'sıfır: dik açı',TR,14.5)+'</svg>'),[f'{u} · {v} = ac + bd',f'{u} · {v} = |{u}| |{v}| cos θ'],2,
('Açı',f'{u} = (1, 0), {v} = (1, √3) arasındaki açı kaç derecedir?',[(f'{u} · {v} = 1','1 · 1 + 0 · √3'),('cos θ = {1|1 · 2}','uzunluklar 1 ve 2'),('θ = 60°','sonuç')]),
('Diklik',f'(k, 3) ile (6, −4) dikse k kaçtır?',[('6k − 12 = 0','iç çarpım 0'),(chk('2',2),'sonuç')]),
'Kosinüs teoremi u, v ve v − u üçgenine uygulanınca iki yazım birbirine eşit çıkar.',
'İç çarpımın sonucunu vektör yazmak: (2, 3) · (4, 5) = 8 + 15 = 23, bir sayıdır.',
ss(('(3, −2) · (4, 5) kaçtır?','2',2),('(1, 1) ile (0, 5) arasındaki açı kaç derecedir?','45',45),(f'|{u}| = 4, |{v}| = 3 ve aralarındaki açı 60° ise |{u} + {v}| kaçtır?','√37',q(37))))
p=grid(230,140,(0,7),(0,4.3)); p.b+=vk(p,(0,0),(6.5,0),K)+vk(p,(0,0),(4,3.5),A)+vk(p,(0,0),(4,0),TR,5); p.ks(4,0,4,3.5).l(6.5,0,'u',4,18,K,16).l(4,3.5,'v',12,2,A,16).l(2,0,'v’nin gölgesi',0,20,TR,13.5)
O.sayfa('İzdüşüm ve İş','v’nin u üzerindeki gölgesi',p.yaz(220,430).replace('</svg>',yz(306,66,'gölge boyu = |v| cos θ',D,14.5)+yz(306,92,'iş = kuvvet · yol',D,14.5)+yz(306,116,'yalnız gölge iş yapar',TR,14.5)+'</svg>'),[f'izdüşüm boyu = {{|{u} · {v}| | |{u}|}}'.replace('{|','&#8203;{∣').replace('| | |','∣|∣').replace('|}','∣}') if False else 'izdüşüm boyu = (u · v’nin mutlak değeri) ÷ (u’nun uzunluğu)'],1,
('Gölge',f'{v} = (7, 1) vektörünün {u} = (3, 4) üzerine izdüşümünün boyu kaçtır?',[(f'{u} · {v} = 21 + 4 = 25','iç çarpım'),('25 ÷ 5 = '+chk('5',5),'u’nun boyu 5')]),
('İş','20 N’luk kuvvet, yatayla 60° açı yaparak cismi 6 m çekiyor. İş kaç joule’dür?',[('20 · 6 · cos 60°','iç çarpım'),(chk('60',60),'joule')]),
'Kuvvetin yola dik parçası cismi ilerletmez. İç çarpım bu parçayı kendiliğinden dışarıda bırakır.',
'İzdüşümü yanlış vektörün boyuna bölmek. Üzerine düşülen vektörün boyuna bölünür.',
ss(('(5, 5)’in (1, 0) üzerine izdüşümünün boyu kaçtır?','5',5),('(2, 11)’in (4, 3) üzerine izdüşümünün boyu kaçtır?','{41|5}',R(41,5)),('(3, 4) N’luk kuvvet cismi (5, 2) m ötelerse yapılan iş kaç joule’dür?','23',23)))
p=grid(230,150,(-1,7),(0,5)); p.f(lambda z:1+.5*(z-1),-1,7,'#c9a5af',2.4); p.b+=vk(p,(1,1),(3,2),TR,4)+vk(p,(1,1),(0,3),K); p.n(1,1,D).l(1,1,'A(1, 1)',8,16,D,13,'start').l(3,2,'v = (2, 1)',6,20,TR,14,'start').l(0,3,'n = (−1, 2)',4,-8,K,14,'start')
O.sayfa('Doğrunun Vektörel Denklemi','Bir nokta ve bir yön bütün doğruyu verir',p.yaz(270,460).replace('</svg>',yz(308,60,'t = 0: A noktası',D,14.5)+yz(308,84,'t = 1: (3, 2)',D,14.5)+yz(308,108,'t = 2: (5, 3)',D,14.5)+yz(308,134,'n: doğruya dik (normal)',K,14)+'</svg>'),['(x, y) = (x₀, y₀) + t · (a, b)','ax + by + c = 0 ise normal (a, b)'],2,
('Denklemi yaz','A(1, 1)’den geçen, yönü (2, 1) olan doğrunun denklemi nedir?',[('x = 1 + 2t, y = 1 + t','parametrik'),('x − 2y + 1 = 0','t’yi yok et')]),
('İki doğrunun açısı','2x + y = 3 ile x − 2y = 5 doğruları nasıl kesişir?',[('(2, 1) · (1, −2) = 0','normallerin iç çarpımı'),('Dik kesişirler','iç çarpım 0')]),
't zamandır diyebilirsin: t = 0’da A’dan çıkan nokta her saniyede v kadar ilerler.',
'Doğrultman ile normali karıştırmak. 3x + 4y = 5 için (3, 4) normaldir; doğrultman (4, −3)’tür.',
ss(('x = 2 + 3t, y = 1 − t doğrusunun x eksenini kestiği noktanın apsisi kaçtır?','5',5),('Yönü (4, 3) olan doğrunun eğimi kaçtır?','{3|4}',R(3,4)),('kx + 3y = 1 ile 6x − 4y = 7 dik ise k kaçtır?','2',2)))
t=TestM(AD,'<span>Uzunluk • Toplama • İç çarpım •</span><span>İzdüşüm • Vektörel denklem</span>',163); k=t.q
k(f'A(−2, 3) ve B(6, −3) olduğuna göre |{V("AB")}| kaçtır?','10',10,['6','8','2√7','12','14'],'(8, −6): √(64 + 36) = 10.')
k(f'{V("AB")} = (4, −7) ve B(1, 2) olduğuna göre A noktasının koordinatları toplamı kaçtır?','6',6,['−6','0','3','5','12'],'A = B − AB = (−3, 9). Toplam 6.')
k(f'{u} = (2, 5), {v} = (−1, 3) olduğuna göre 3{u} − 2{v} vektörünün bileşenleri toplamı kaçtır?','17',17,['13','15','19','21','25'],'(6, 15) − (−2, 6) = (8, 9).')
k(f'{u} = (k − 1, 6) ile {v} = (3, 9) paralel olduğuna göre k kaçtır?','3',3,['1','2','4','5','{11|2}'],'{k − 1|3} = {6|9} → k − 1 = 2.')
k(f'{u} = (a, b) birim vektördür ve a = {{5|13}}, b &gt; 0 olduğuna göre b kaçtır?','{12|13}',R(12,13),['{8|13}','{5|12}','{1|13}','{10|13}','1'],'a² + b² = 1 → b² = {144|169}.')
k(f'(5, 1) = m · (1, 1) + n · (1, −1) olduğuna göre m · n kaçtır?','6',6,['2','3','4','5','8'],'m + n = 5, m − n = 1 → m = 3, n = 2.')
k(f'{u} = (4, −3), {v} = (2, k) ve {u} · {v} = 14 olduğuna göre k kaçtır?','−2',-2,['−6','−1','2','3','{22|3}'],'8 − 3k = 14 → k = −2.')
k(f'{u} = (√3, 1) ile {v} = (0, 4) arasındaki açı kaç derecedir?','60',60,['30','45','90','120','75'],'cos θ = {4|2 · 4} = {1|2}.')
k(f'(m, 4) ile (m, −9) vektörleri dik olduğuna göre m’nin pozitif değeri kaçtır?','6',6,['4','5','9','13','36'],'m² − 36 = 0.')
k(f'|{u}| = 5, |{v}| = 8 ve aralarındaki açı 60° olduğuna göre |{u} − {v}| kaçtır?','7',7,['3','6','8','√89','√129'],'25 + 64 − 2 · 20 = 49.')
k(f'|{u} + {v}| = 10 ve |{u} − {v}| = 6 olduğuna göre {u}&nbsp;·&nbsp;{v} kaçtır?','16',16,['4','8','15','32','64'],'100 − 36 = 4 (u · v) → 16.')
k(f'(6, 2) vektörünün (1, 1) vektörü üzerine izdüşümünün uzunluğu kaçtır?','4√2',4*q(2),['4','2√2','8','2√10','6'],'{8|√2} = 4√2.')
k('A(1, 2), B(4, 6) ve C(5, 1) noktaları veriliyor. AB ile AC vektörlerinin iç çarpımı kaçtır?','8',8,['4','6','10','12','16'],'(3, 4) · (4, −1) = 12 − 4 = 8.')
p=Pl(200,140,(0,7),(0,5)); p.b+=pg([(p.X(a),p.Y(b_)) for a,b_ in((1,1),(5,.5),(6.5,3.5),(2.5,4))],'#fcf1f3',K,2.6); p.l(1,1,'A(1, 1)',-2,18,D,12.5).l(5,.5,'B(5, 0)',6,17,D,12.5).l(6.5,3.5,'C(7, 3)',2,-8,D,12.5).l(2.5,4,'D',-6,-8,D,14)
p=Pl(200,140,(0,7.6),(-.6,5)); p.b+=pg([(p.X(a),p.Y(b_)) for a,b_ in((1,1),(5,0),(7,3),(3,4))],'#fcf1f3',K,2.6); p.l(1,1,'A(1, 1)',-2,18,D,12.5).l(5,0,'B(5, 0)',4,17,D,12.5).l(7,3,'C(7, 3)',2,-8,D,12.5).l(3,4,'D',-6,-8,D,14)
k('ABCD bir paralelkenardır.','7',7,['5','6','8','9','4'],'D = A + BC = (1, 1) + (2, 3) = (3, 4). Toplam 7.',p.yaz(10,225),'D noktasının koordinatları toplamı kaçtır?')
k('x = 1 + 2t, y = 7 − 3t doğrusunun y = x doğrusunu kestiği noktanın apsisi kaçtır?','{17|5}',R(17,5),['{6|5}','3','{7|2}','4','5'],'1 + 2t = 7 − 3t → t = {6|5}, x = 1 + {12|5} = {17|5}.')
t.qs('(2, −1) noktasından geçen ve (3, 1) vektörüne dik olan doğrunun denklemi aşağıdakilerden hangisidir?','3x + y − 5 = 0',['x − 3y − 5 = 0','3x + y + 5 = 0','x + 3y + 1 = 0','3x − y − 7 = 0'],'Normal (3, 1): 3(x − 2) + (y + 1) = 0.')
k('Yönleri (1, 2) ve (3, k) olan doğrular dik kesiştiğine göre k kaçtır?','−{3|2}',-R(3,2),['−6','−{2|3}','{3|2}','6','−3'],'3 + 2k = 0.')
b=ok(110,100,210,100,K,3.4)+ok(110,100,110,25,A,3.4)+ln(210,100,210,25,'#c9a5af',1.6,'5 4')+ln(110,25,210,25,'#c9a5af',1.6,'5 4')+ci(110,100,7,D,D)+tx(168,120,'24 N',14,K)+tx(84,62,'18 N',14,A)
k('Şekildeki cisme birbirine dik iki kuvvet uygulanıyor.','30',30,['21','27','36','42','6'],'√(24² + 18²) = 6 · √(16 + 9) = 30.',svg((50,10,180,122),b,185),'Bileşke kuvvet kaç newtondur?')
k('Akıntı hızı 3 m/sn olan nehirde, suya göre hızı 5 m/sn olan bir tekne karşı kıyıya dik olarak ulaşmak istiyor. Karşıya geçiş hızı saniyede kaç metredir?','4',4,['2','3','√34','5','8'],'Teknenin hızının akıntı yönündeki parçası 3 olmalı; dik parça √(25 − 9) = 4.')
k('Köşeleri A(0, 0), B(4, 2) ve C(1, 3) olan üçgende A açısı kaç derecedir?','45',45,['30','60','75','90','50'],'(4, 2) · (1, 3) = 10; uzunluklar √20 ve √10. cos A = {10|√200} = {√2|2}.')
cikti(O,t,'vektorler',AD,G)
