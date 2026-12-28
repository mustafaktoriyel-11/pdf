from mlib import *
AD='Taylor ve Maclaurin Açılımı'; G='Seriler'; ex,L=sp.exp,sp.log; q=sp.sqrt
co=lambda f,n,a=0: sp.simplify(sp.diff(f,x,n).subs(x,a)/sp.factorial(n))
Tn=lambda f,n,a=0: sum(co(f,k,a)*(x-a)**k for k in range(n+1)); e_=lambda z:'e'+us(z); f2='f″'; m=math
O=Ozet(AD,'Eğriye uyan polinom • Hazır açılımlar • a noktası etrafında açılım<br>Yaklaşık hesap ve hata • Limit ve integralde kullanma')
p=Pl(250,170,(-2.6,2.1),(-.8,6)); p.f(m.exp,-2.6,1.78,K,3).f(lambda v:1+v,-1.7,2.1,A,2).f(lambda v:1+v+v*v/2,-2.6,2.1,TR,2.2).n(0,1,D).l(1.62,5.6,'eˣ',-10,0,K,15,'end').l(2.1,3.1,'1 + x',6,4,A,13,'start').l(2.1,5.3,'1 + x + x²/2',6,0,TR,13,'start')
O.sayfa('Eğriye Uyan Polinom','x = 0’da değeri ve türevleri aynı olan polinomu kur',ekle(p.yaz(340,500),(410,140,'Derece arttıkça polinom',D,13.5),(410,160,'eğriye daha uzun süre yapışır.',D,13.5)),[f'f(x) = f(0) + f′(0) · x + {{{f2}(0)|2!}} · x² + {{f‴(0)|3!}} · x³ + …'],1,
('Üstel fonksiyon',f'{e_("x")} için 3. dereceden Maclaurin polinomu nedir?',[('f(0) = f′(0) = 1','türev hep '+e_('x')),('f″(0) = f‴(0) = 1','hepsi 1'),(chk('1 + x + {x²|2} + {x³|6}',Tn(ex(x),3)),'2! = 2, 3! = 6')]),
('Köklü fonksiyon','√(1 + x) için 2. dereceden Maclaurin polinomu nedir?',[('f(0) = 1, f′(0) = {1|2}','değer ve eğim'),('f″(0) = −{1|4}','ikinci türev'),(chk('1 + {x|2} − {x²|8}',Tn(q(1+x),2)),'2! = 2’ye böl')]),
'a₂x² teriminin ikinci türevi 2a₂’dir. f″(0) ile eşitlenince a₂ = {f″(0)|2} çıkar; 2! buradan gelir.',
'Faktöriyele bölmeyi unutmak. x³ teriminin katsayısı f‴(0) değil, {f‴(0)|6}’dır.',
ss((f'{e_("2x")} açılımında x³’ün katsayısı kaçtır?','{4|3}',co(ex(2*x),3)),('f(0) = 3, f′(0) = 2, f″(0) = −4 ise T₂(x) nedir?','3 + 2x − 2x²',3+2*x-2*x**2),('T₂(x) = 1 − x + 5x² ise f″(0) kaçtır?','10',10)))
p=Pl(300,150,(-6.4,6.4),(-2.6,2.6)); T1=lambda v:v; T3=lambda v:v-v**3/6; T5=lambda v:v-v**3/6+v**5/120
p.f(m.sin,-6.4,6.4,K,3).f(T1,-2.5,2.5,'#c9a5af',2).f(T3,-3.25,3.25,A,2).f(T5,-3.95,3.95,TR,2.2)
O.sayfa('Hazır Açılımlar','Beş açılımı bil, gerisini yerine koyarak bul',ekle(p.yaz(210,500),(376,44,'y = sin x',K,14),(376,70,'x',"#a07f89",14),(376,94,'x − x³/3!',A,14),(376,118,'x − x³/3! + x⁵/5!',TR,14)),[f'{e_("x")} = 1 + x + {{x²|2!}} + {{x³|3!}} + …','sin x = x − {x³|3!} + {x⁵|5!} − …','cos x = 1 − {x²|2!} + {x⁴|4!} − …','{1|1 − x} = 1 + x + x² + … (|x| &lt; 1)','ln(1 + x) = x − {x²|2} + {x³|3} − …'],2,
('Yerine koy',f'{e_("−x²")} açılımının ilk üç terimi nedir?',[(f'{e_("x")}’te x yerine −x² yaz','hazır açılım'),(chk('1 − x² + {x⁴|2}',Tn(ex(-x**2),4)),'(−x²)² = x⁴')]),
('Çarp','x · cos x açılımında x³’ün katsayısı kaçtır?',[('x · (1 − {x²|2} + …)','cos x açılımı'),(chk('−{1|2}',co(x*sp.cos(x),3)),'x · x² = x³')]),
'sin x’in türevleri 0’da 0, 1, 0, −1 diye döner. Bu yüzden yalnız tek kuvvetler kalır, işaretler sırayla değişir.',
f'Her x için geçerli sanmak. {{1|1 − x}} açılımı yalnız |x| &lt; 1 iken doğrudur; {e_("x")}, sin x ve cos x’inki her x için doğrudur.',
ss(('sin 2x açılımında x³’ün katsayısı kaçtır?','−{4|3}',co(sp.sin(2*x),3)),('{1|1 + x²} açılımında x⁴’ün katsayısı kaçtır?','1',co(1/(1+x**2),4)),('ln(1 + 3x) açılımında x²’nin katsayısı kaçtır?','−{9|2}',co(L(1+3*x),2))))
p=Pl(250,150,(0,9.4),(0,3.4)); p.f(m.sqrt,0,9.4,K,3).f(lambda v:2+(v-4)/4,.2,9.2,A,2).f(lambda v:2+(v-4)/4-(v-4)**2/64,0,9.4,TR,2.2).n(4,2,D).ks(4,0,4,2).i((4,'4')).l(4,2,'(4, 2)',-4,-12,D,13)
O.sayfa('a Noktası Etrafında Açılım','Hesap yapacağın sayıya yakın, kolay bir nokta seç',ekle(p.yaz(230,470),(330,60,'y = √x',K,14),(330,86,'teğet (1. derece)',A,14),(330,112,'2. derece polinom',TR,14)),['f(x) = f(a) + f′(a)(x − a) + {f″(a)|2!}(x − a)² + …'],1,
('Karekök','√x fonksiyonunun a = 4 etrafında 2. dereceden Taylor polinomu nedir?',[('f(4) = 2, f′(4) = {1|4}','değer ve eğim'),('f″(4) = −{1|32}','ikinci türev'),(chk('2 + {x − 4|4} − {(x − 4)²|64}',Tn(q(x),2,4)),'2! = 2’ye böl')]),
('Logaritma','ln x fonksiyonunun a = 1 etrafında 3. dereceden Taylor polinomu nedir?',[('f(1) = 0, f′(1) = 1','değer ve eğim'),('f″(1) = −1, f‴(1) = 2','sonraki türevler'),(chk('(x − 1) − {(x − 1)²|2} + {(x − 1)³|3}',Tn(L(x),3,1)),'2! ve 3!’e böl')]),
'Birinci derece terimler zaten teğet doğrusudur. Taylor açılımı, teğete eğrilik ekleyerek devam eder.',
'(x − a) yerine x yazmak. a = 0 dışında her terimde x − a bulunur. a = 0 özel hâline Maclaurin denir.',
ss(('{1|x} fonksiyonunun a = 1 açılımında (x − 1)² katsayısı kaçtır?','1',co(1/x,2,1)),(f'{e_("x")} fonksiyonunun a = 2 açılımında (x − 2) katsayısı kaçtır?',e_('2'),ex(2)),('x³ fonksiyonunun a = 1 açılımında (x − 1)² katsayısı kaçtır?','3',co(x**3,2,1))))
b=''; v=0; F=1; rows=[['derece','0','1','2','3','4','5','6'],['e ≈']]
for k in range(7): F=F*k if k else 1; v+=1/F; rows[1].append(f'{v:.4f}'.rstrip('0').rstrip('.').replace('.',',') if k<3 else f'{v:.4f}'.replace('.',','))
b=tablo(16,16,rows,66,32,sz=14)+tx(280,104,'gerçek değer: e = 2,7183…',14.5,TR)
O.sayfa('Yaklaşık Hesap ve Hata','Hata, yazmadığın ilk terim kadardır',svg((8,8,546,106),b,470),['|hata| ≤ {M|(n + 1)!} · |x − a|'+us('n + 1')+' &nbsp; (M: aradaki en büyük |f'+us('(n+1)')+'|)'],1,
('Üstel',f'{e_("0,1")} değerini 2. dereceden polinomla yaklaşık bul.',[('1 + 0,1 + {0,01|2}','x = 0,1'),(chk('1,105',R(1105,1000)),'gerçeği 1,10517…')]),
('Hata sınırı','cos 0,2 ≈ 1 − {0,04|2} = 0,98 yazılırsa hata en çok kaçtır?',[('{x⁴|4!} = {0,0016|24}','yazılmayan ilk terim'),('0,00007’den küçük','gerçeği 0,98007')]),
'Terimler hızla küçülür, çünkü faktöriyel kuvvetten çok daha hızlı büyür. x küçükse iki üç terim yeter.',
'x’i derece cinsinden almak. sin 1° için x = 1 değil, x = {π|180} yazılır.',
ss(('ln 1,1 değerinin 2. derece yaklaşığı kaçtır?','0,095',R(95,1000)),('sin 0,1 ≈ 0,1 yazılırsa hata yaklaşık kaçtır?','{1|6000}',R(1,6000)),('√(1,1) değerinin 1. derece yaklaşığı kaçtır?','1,05',R(105,100))))
assert abs(L(1.1).evalf()-.095)<.001
p=Pl(250,140,(-2.4,2.4),(0,1.15)); g=lambda v:m.exp(-v*v); p.b=path('M'+f'{p.X(0):.1f} {p.Y(0):.1f} L'+' L'.join(f'{p.X(i/40):.1f} {p.Y(g(i/40)):.1f}' for i in range(41))+f' L{p.X(1):.1f} {p.Y(0):.1f}Z','#fbe3b3','none',0)+p.b; p.f(g,-2.4,2.4,K,3).i((1,'1')).l(1.2,.62,'y = e'+'<tspan dy="-6" font-size="10">−x²</tspan>',26,-10,K,14)
val=1-R(1,3)+R(1,10); assert abs(float(sp.N(sp.Integral(ex(-x**2),(x,0,1))))-float(val))<.025
O.sayfa('Limit ve İntegralde Kullanma','Fonksiyonun yerine açılımını yaz',ekle(p.yaz(290,490),(322,70,'Bu eğrinin altındaki alan',D,14),(322,92,'bilinen kurallarla bulunamaz,',D,14),(322,114,'Taylor ile bulunur.',TR,14)),[],1,
('Limit','lim'+'<sub>x→0</sub>'+' {sin x − x|x³} kaçtır?',[('{−x³/6 + x⁵/120 − …|x³}','sin x’i aç, x’ler gider'),(chk('−{1|6}',lim((sp.sin(x)-x)/x**3,0)),'kalan terimler 0’a gider')]),
('Alan',f'{It(0,1)} {e_("−x²")} dx değerini ilk üç terimle yaklaşık bul.',[(f'{It(0,1)} (1 − x² + {{x⁴|2}}) dx','açılımı yaz'),('1 − {1|3} + {1|10} = '+chk('{23|30}',val),'≈ 0,767; gerçeği 0,747')]),
'Polinomun limiti de integrali de kolaydır. Zor fonksiyon yerine ona çok yakın bir polinomla çalışırsın.',
'Limitte erken durmak. Payda x³ ise payı en az x³ terimine kadar açmalısın.',
ss(('lim<sub>x→0</sub> {1 − cos x|x²} kaçtır?','{1|2}',R(1,2)),(f'lim<sub>x→0</sub> {{{e_("x")} − 1 − x|x²}} kaçtır?','{1|2}',lim((ex(x)-1-x)/x**2,0)),('1 − {1|2!} + {1|4!} − {1|6!} + … toplamı nedir?','cos 1',sp.cos(1))))
t=TestM(AD,'<span>Maclaurin polinomu • Hazır açılımlar •</span><span>Yaklaşık hesap • Limit ve integral</span>',211); k=t.q
kt=lambda fn,g,n,ans,pool,coz: k(f'{fn} fonksiyonunun Maclaurin açılımında {["","x","x²","x³","x⁴","x⁵","x⁶"][n]} teriminin katsayısı kaçtır?',ans,co(g,n),pool,coz)
kt(e_('3x'),ex(3*x),2,'{9|2}',['{3|2}','3','{9|4}','9','{27|2}'],'{(3x)²|2!} = {9|2} x².')
kt('sin 2x',sp.sin(2*x),3,'−{4|3}',['−{8|3}','−{2|3}','−{1|6}','{4|3}','{2|3}'],'−{(2x)³|3!} = −{8|6} x³.')
kt('cos 3x',sp.cos(3*x),2,'−{9|2}',['−9','−{3|2}','−{1|2}','{9|2}','{3|2}'],'−{(3x)²|2!}.')
kt('ln(1 + x)',L(1+x),4,'−{1|4}',['−{1|2}','−{1|24}','{1|24}','{1|4}','−{1|8}'],'x − {x²|2} + {x³|3} − {x⁴|4}: paydada faktöriyel yoktur.')
kt('{1|1 − 2x}',1/(1-2*x),5,'32',['5','10','16','31','64'],'(2x)⁵ = 32x⁵.')
kt('x · '+e_('x'),x*ex(x),4,'{1|6}',['{1|120}','{1|24}','{1|4}','{1|2}','1'],'x · {x³|3!}.')
kt(e_('−x²'),ex(-x**2),6,'−{1|6}',['−{1|2}','−{1|3}','−{1|720}','{1|720}','{1|6}'],'{(−x²)³|3!} = −{x⁶|6}.')
k('√(1 + x) fonksiyonunun 2. dereceden Maclaurin polinomu aşağıdakilerden hangisidir?','1 + {x|2} − {x²|8}',Tn(q(1+x),2),['1 + {x|2} + {x²|8}','1 + {x|2} − {x²|4}','1 − {x|2} − {x²|8}','1 + x − {x²|8}'],'f″(0) = −{1|4}, 2’ye bölünür.')
k('ln x fonksiyonunun x = 1 etrafındaki 2. dereceden Taylor polinomu aşağıdakilerden hangisidir?','(x − 1) − {(x − 1)²|2}',Tn(L(x),2,1),['(x − 1) + {(x − 1)²|2}','1 + (x − 1) − {(x − 1)²|2}','x − {x²|2}','(x − 1) − (x − 1)²'],'f(1) = 0, f′(1) = 1, f″(1) = −1.')
k('√x fonksiyonunun x = 4 etrafındaki açılımında (x − 4)² teriminin katsayısı kaçtır?','−{1|64}',co(q(x),2,4),['−{1|8}','−{1|16}','−{1|32}','{1|64}','{1|32}'],'f″(4) = −{1|32}, 2’ye bölünür.')
k('f(0) = 2, f′(0) = −3 ve f″(0) = 8 olan f fonksiyonunun 2. dereceden Maclaurin polinomu T’dir. T(1) kaçtır?','3',3,['−1','1','4','5','7'],'T(x) = 2 − 3x + 4x².')
k('f fonksiyonunun 3. dereceden Maclaurin polinomu 4 − x + 5x³ olduğuna göre f‴(0) kaçtır?','30',30,['{5|6}','5','10','15','60'],'{f‴(0)|3!} = 5.')
k(f'lim<sub>x→0</sub> {{{e_("x")} − 1 − x − x²/2|x³}} değeri kaçtır?','{1|6}',lim((ex(x)-1-x-x**2/2)/x**3,0),['0','{1|24}','{1|3}','{1|2}','1'],'Payda kalan ilk terim {x³|3!}’dir.')
k('lim<sub>x→0</sub> {sin x − x + x³/6|x⁵} değeri kaçtır?','{1|120}',lim((sp.sin(x)-x+x**3/6)/x**5,0),['0','{1|720}','{1|60}','{1|24}','{1|5}'],'Payda kalan ilk terim {x⁵|5!}’dir.')
k(f'{e_("0,2")} değerinin 2. dereceden Maclaurin polinomuyla bulunan yaklaşık değeri kaçtır?','1,22',R(122,100),['1,02','1,2','1,21','1,24','1,4'],'1 + 0,2 + {0,04|2} = 1,22.')
k('cos 0,1 değerinin 2. dereceden Maclaurin polinomuyla bulunan yaklaşık değeri kaçtır?','0,995',R(995,1000),['0,9','0,95','0,99','0,9995','1,005'],'1 − {0,01|2} = 0,995.')
k(f'{It(0,1)} sin(x²) dx integralinin, açılımın ilk iki terimiyle bulunan yaklaşık değeri kaçtır?','{13|42}',R(1,3)-R(1,42),['{11|42}','{2|7}','{1|3}','{5|14}','{1|6}'],'x² − {x⁶|6} integre edilir: {1|3} − {1|42}.')
k('π − {π³|3!} + {π⁵|5!} − {π⁷|7!} + … toplamı kaçtır?','0',0,['−1','{1|2}','1','{π|2}','π'],'Bu, sin x açılımının x = π için değeridir: sin π = 0.')
k('Sarkaç hesabında küçük açılar için sin x yerine x yazılır. x = 0,3 radyan için hata, yazılmayan ilk terime göre yaklaşık kaçtır?','0,0045',R(45,10000),['0,0009','0,0027','0,009','0,027','0,045'],'{0,3³|6} = {0,027|6} = 0,0045.')
p=Pl(210,130,(-2.9,2.9),(-1.3,1.25)); p.f(m.cos,-2.9,2.9,K,3).f(lambda v:1-v*v/2,-2.12,2.12,TR,2.4).n(2**.5,0,TR).l(2**.5,0,'a',-9,17,TR,15).l(.8,.85,'y = cos x',12,-2,K,12.5,'start')
k('Şekilde y = cos x eğrisi ile onun 2. dereceden Maclaurin polinomu verilmiştir.','√2',q(2),['1','{3|2}','{π|2}','√3','2'],'1 − {x²|2} = 0 → x² = 2. cos x ise {π|2}’de sıfır olur.',p.yaz(0,215),'Polinomun x eksenini pozitif tarafta kestiği a noktasının apsisi kaçtır?')
cikti(O,t,'taylor-acilimi',AD,G)
