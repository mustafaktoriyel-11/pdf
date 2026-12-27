from tlib import *
AD='Ters Trigonometrik Fonksiyonların Türevi'; aS,aC,aT=sp.asin,sp.acos,sp.atan; pi=sp.pi; q=sp.sqrt; P=math.pi
def ucgen(a,b,ka,kb,hip,ac,w=210,h=130):     # dik üçgen: taban a, yükseklik b (piksel)
    x0,y0=40,h+14; return pg([(x0,y0),(x0+a,y0),(x0+a,y0-b)],'#fcf1f3',K,2.4)+ln(x0+a-10,y0-10,x0+a,y0-10,K,1.4)+ln(x0+a-10,y0-10,x0+a-10,y0,K,1.4)+yay(x0,y0,34,0,math.degrees(math.atan2(b,a)),TR,1.8)+tx(x0+48,y0-9,ac,14,TR)+tx(x0+a/2,y0+18,ka,14,D)+tx(x0+a+12,y0-b/2+5,kb,14,D,'start')+tx(x0+a/2-12,y0-b/2-10,hip,14,D,'end')
O=Ozet(AD,'arcsin, arccos, arctan nedir? • Türev formülleri<br>Ters fonksiyonun türevi • En iyi görüş açısı')
p=Pl(200,176,(-1,1),(-1.6,1.98)).f(math.asin,-1,1).n(1,P/2).n(-1,-P/2).n(.5,P/6).ks(.5,0,.5,P/6).ks(0,P/6,.5,P/6).l(0,P/2,'π/2',-22,5,'#444',12.5).l(0,-P/2,'−π/2',26,5,'#444',12.5).l(0,P/6,'π/6',-18,5,TR,12.5).l(.5,0,'1/2',0,18,TR,12.5).l(1,0,'1',0,18,'#444',12.5).l(-1,0,'−1',0,18,'#444',12.5)
chk('{π|6}',aS(sp.Rational(1,2))); assert sp.cos(aS(sp.Rational(3,5)))==sp.Rational(4,5)
O.sayfa('arcsin, arccos ve arctan Nedir?','arcsin a: “sinüsü a olan açı hangisi?”',p.yaz(210,470).replace('</svg>',yz(300,52,'y = arcsin x',K,15)+yz(300,84,'arcsin (1/2) = π/6',TR,14)+yz(300,108,'çünkü sin (π/6) = 1/2',TR,14)+'</svg>'),['arcsin x: [−{π|2}, {π|2}]','arccos x: [0, π]','arctan x: (−{π|2}, {π|2})'],3,
('Değer','arcsin {1|2} + arctan 1 kaçtır?',[('sin {π|6} = {1|2} → {π|6}','arcsin'),('tan {π|4} = 1 → {π|4}','arctan'),(chk('{5π|12}',aS(sp.Rational(1,2))+aT(1)),'topla')]),
('Üçgenle','cos(arcsin {3|5}) kaçtır?',[('sin a = {3|5}','a = arcsin {3|5}'),('3-4-5 üçgeni','dik üçgen çiz'),('cos a = {4|5}','komşu ÷ hipotenüs')]),
'sin x aynı değeri çok kez alır. Tersini kurmak için yalnız [−{π|2}, {π|2}] aralığına bakılır.',
'arcsin x’i {1|sin x} sanmak. arcsin x bir açıdır, sinüsün çarpmaya göre tersi değildir.',
ss(('arccos {1|2} kaçtır?','{π|3}',aC(sp.Rational(1,2))),('arcsin(−1) kaçtır?','−{π|2}',aS(-1)),('tan(arcsin {5|13}) kaçtır?','{5|12}',sp.tan(aS(sp.Rational(5,13))))))
O.sayfa('arcsin x ve arccos x’in Türevi','−1 &lt; x &lt; 1 için geçerlidir',svg((10,0,520,166),ucgen(170,105,'√(1 − x²)','x','1','y')+yz(300,54,'sin y = x',D,15)+yz(300,82,'cos y · y′ = 1',D,15)+yz(300,112,'y′ = 1 ÷ cos y = 1 ÷ √(1 − x²)',TR,14),460),['(arcsin x)′ = {1|√(1 − x²)}','(arccos x)′ = −{1|√(1 − x²)}'],2,
('Yerine koy','f(x) = arcsin x ise f′({1|2}) kaçtır?',[('{1|√(1 − 1/4)} = {2|√3}','x = {1|2}'),(chk('{2√3|3}',d(aS(x),sp.Rational(1,2))),'paydayı düzenle')]),
('Zincirle','f(x) = arccos 3x ise f′(0) kaçtır?',[('f′(x) = −{3|√(1 − 9x²)}','u = 3x, u′ = 3'),('f′(0) = '+chk('−3',d(aC(3*x),0)),'x = 0 yaz')]),
'Hipotenüsü 1, karşı kenarı x olan üçgende komşu kenar √(1 − x²)’dir; cos y buradan okunur.',
'Zincir kuralında u’nun karesini eksik almak: u = 3x ise u² = 9x²’dir, 3x² değil.',
ss(('f(x) = arcsin x ise f′(0) kaçtır?','1',d(aS(x),0)),('f(x) = arccos x ise f′({3|5}) kaçtır?','−{5|4}',d(aC(x),sp.Rational(3,5))),('f(x) = arcsin(x²) ise f′(x) nedir?','{2x|√(1 − x⁴)}',2*x/q(1-x**4))))
p=Pl(360,140,(-5,5),(-1.75,1.75)).f(math.atan,-5,5).ks(-5,P/2,5,P/2,'#999').ks(-5,-P/2,5,-P/2,'#999').tg(0,0,1,1).n(0,0).tg(1,P/4,.5,1).n(1,P/4).l(0,P/2,'π/2',-20,16,'#444',12.5).l(0,-P/2,'−π/2',24,-7,'#444',12.5).l(1,P/4,'eğim 1/2',12,20,TR,13,'start').l(0,0,'eğim 1',14,20,TR,13,'start').l(-3,0,'y = arctan x',0,-14,K,14)
assert d(aS(x**2))-2*x/q(1-x**4)==0
O.sayfa('arctan x’in Türevi','Karekök yok, her x için geçerli',p.yaz(0,430),['(arctan x)′ = {1|1 + x²}','(arctan u)′ = {u′|1 + u²}'],2,
('Yerine koy','f(x) = arctan x ise f′(3) kaçtır?',[('f′(x) = {1|1 + x²}','kural'),(chk('{1|10}',d(aT(x),3)),'x = 3 yaz')]),
('Zincirle','f(x) = arctan(x²) ise f′(1) kaçtır?',[('f′(x) = {2x|1 + x⁴}','u = x², u′ = 2x'),('{2|2} = '+chk('1',d(aT(x**2),1)),'x = 1 yaz')]),
'tan y = x’in türevi (1 + tan² y) · y′ = 1’dir. tan y yerine x yazılınca y′ = {1|1 + x²} çıkar.',
'(arctan x)′ = {1|1 − x²} yazmak. Payda toplamdır ve hiçbir zaman 0 olmaz.',
ss(('f(x) = arctan 2x ise f′(0) kaçtır?','2',d(aT(2*x),0)),('f(x) = x · arctan x ise f′(1) kaçtır?','{π|4} + {1|2}',d(x*aT(x),1)),('f(x) = arctan({1|x}) ise f′(1) kaçtır?','−{1|2}',d(aT(1/x),1))))
f_=lambda v:(v**3+v)/2
import bisect
p=Pl(190,190,(0,2.6),(0,2.6)); pts=[(v/300*1.44) for v in range(301)]
p.b+=path('M'+'L'.join(f'{p.X(v):.1f} {p.Y(f_(v)):.1f}' for v in pts),s=K,k=2.5)+path('M'+'L'.join(f'{p.X(f_(v)):.1f} {p.Y(v):.1f}' for v in pts),s=A,k=2.5)
f_=lambda v:v**3+v
p=Pl(190,190,(0,3),(0,3)); pts=[v/300*1.21 for v in range(301)]
p.b+=path('M'+'L'.join(f'{p.X(v):.1f} {p.Y(f_(v)):.1f}' for v in pts),s=K,k=2.5)+path('M'+'L'.join(f'{p.X(f_(v)):.1f} {p.Y(v):.1f}' for v in pts),s=A,k=2.5)
p.ks(0,0,2.9,2.9,'#999').tg(1,2,4,.2).tg(2,1,.25,.75).n(1,2).n(2,1).l(1,2,'(1, 2)',-10,-4,TR,12.5,'end').l(2,1,'(2, 1)',6,20,TR,12.5,'start').l(1.21,2.98,'f',10,2,K,15,'start').l(2.98,1.21,ts('f','−1'),8,-2,A,15,'start').l(2.55,2.55,'y = x',-6,-12,'#777',12.5,'end')
F=x**3+x; assert d(F,1)==4 and F.subs(x,1)==2
O.sayfa('Ters Fonksiyonun Türevi','Ters grafikte eğim de ters döner',p.yaz(300,520).replace('</svg>',yz(290,70,'(1, 2) noktasında f’nin eğimi 4',K,14)+yz(290,98,'(2, 1) noktasında tersinin eğimi 1/4',A,14)+'</svg>'),[f'(f{us("−1")})′(b) = {{1|f′(a)}} &nbsp;&nbsp; (f(a) = b)'],1,
('Tersini bulmadan',f'f(x) = x³ + x ise (f{us("−1")})′(2) kaçtır?',[('f(1) = 2','a = 1, b = 2'),('f′(x) = 3x² + 1, f′(1) = 4','türev'),('{1|4}','ters çevir')]),
('Üstel ile',f'f(x) = 2x + e{us("x")} ise (f{us("−1")})′(1) kaçtır?',[('f(0) = 1','a = 0, b = 1'),(f'f′(x) = 2 + e{us("x")}, f′(0) = 3','türev'),('{1|3}','ters çevir')]),
f'f{us("−1")}(f(x)) = x’in türevi (f{us("−1")})′(f(x)) · f′(x) = 1’dir.',
'b’yi doğrudan f′’te yazmak. Önce f(a) = b eşitliğinden a bulunur, f′(a) hesaplanır.',
ss((f'f(x) = x³ + 2x − 1 ise (f{us("−1")})′(2) kaçtır?','{1|5}',1/d(x**3+2*x-1,1)),(f'f(x) = x + ln x ise (f{us("−1")})′(1) kaçtır?','{1|2}',1/d(x+sp.log(x),1)),(f'f(3) = 7 ve f′(3) = {{2|5}} ise (f{us("−1")})′(7) kaçtır?','{5|2}',sp.Rational(5,2))))
assert (x**3+2*x-1).subs(x,1)==2
X0,Y0,k=60,166,38; X1=X0+4.6*k; b=ln(20,Y0,X1+30,Y0,'#999',1.3,'5 4')+pg([(X1,Y0-k),(X1+12,Y0-k),(X1+12,Y0-4*k),(X1,Y0-4*k)],'#f7dfe5',K,2)+ln(X0,Y0,X1,Y0-k,TR,2)+ln(X0,Y0,X1,Y0-4*k,TR,2)+ci(X0,Y0,5,D,D)+tx(X0-14,Y0+20,'göz',13,D)+yay(X0,Y0,62,math.degrees(math.atan(1/4.6)),math.degrees(math.atan(4/4.6)),TR,2)+tx(X0+76*c_(26),Y0-76*s_(26)+3,'θ',15,TR)+tx(X0+2.3*k,Y0+18,'x',15,D)+tx(X1+22,Y0-2.5*k+5,'ekran: 3 m',13,D,'start')+tx(X1+22,Y0-.5*k+5,'1 m',13,D,'start')+ln(X1+6,Y0,X1+6,Y0-k,'#999',1.3,'3 3')
th=aT(4/x)-aT(1/x); assert d(th,2)==0 and float(th.subs(x,2))>max(float(th.subs(x,v)) for v in(1,1.8,2.2,3,6))
O.sayfa('En İyi Görüş Açısı','Çok yakın da çok uzak da iyi değildir',svg((10,4,440,190),b,430),['θ(x) = arctan {4|x} − arctan {1|x}'],1,
('Nereye oturmalı?','Alt kenarı göz hizasından 1 m, üst kenarı 4 m yukarıda olan ekran için θ en büyükken x kaçtır?',[('−{4|x² + 16} + {1|x² + 1} = 0','θ′ = 0'),('4(x² + 1) = x² + 16','içler dışlar'),('x² = 4, x = 2 m','sonuç')]),
('Sabit toplam','f(x) = arcsin x + arccos x ise f′(x) nedir?',[('{1|√(1 − x²)} − {1|√(1 − x²)} = 0','türevleri topla'),('f sabittir','−1 &lt; x &lt; 1'),('f(0) = {π|2}','her x için aynı')]),
'Ekrana yaklaşınca alt kenarın açısı hızla büyür, uzaklaşınca ekran küçülür. En iyisi arada bir yerdedir.',
'(arctan {4|x})′ hesabında içteki −{4|x²} çarpanını unutmak.',
ss(('Ekranın alt kenarı 2 m, üst kenarı 8 m yukarıda olsa θ en büyükken x kaç metre olurdu?','4',4),('f(x) = arctan x + arctan {1|x} (x &gt; 0) ise f′(x) kaçtır?','0',sp.simplify(d(aT(x)+aT(1/x),2))),('f(x) = 2 arctan x − x fonksiyonunun x &gt; 0 için en büyük değeri kaçtır?','{π|2} − 1',(2*aT(x)-x).subs(x,1))))
assert d(aT(8/x)-aT(2/x),4)==0 and d(2*aT(x)-x,1)==0
# ---- test
t=Test2(AD,'<span>arcsin, arccos, arctan •</span><span>Zincir kuralı • Ters fonksiyonun türevi • Uygulamalar</span>',31); R=sp.Rational; h=R(1,2)
t.q('arcsin {√3|2} + arccos {1|2} toplamı kaçtır?','{2π|3}',aS(q(3)/2)+aC(h),['{π|3}','{π|2}','{3π|4}','{5π|6}','π'],'arcsin {√3|2} = {π|3}, arccos {1|2} = {π|3}. Toplam {2π|3}.')
t.q('tan(arccos {3|5}) değeri kaçtır?','{4|3}',sp.tan(aC(R(3,5))),['{3|5}','{3|4}','{4|5}','{5|4}','{5|3}'],'cos a = {3|5} olan 3-4-5 üçgeninde tan a = {4|3}.')
t.q('f(x) = arcsin x olduğuna göre f′({√3|2}) kaçtır?','2',d(aS(x),q(3)/2),['{1|2}','{2√3|3}','√3','√2','4'],'f′(x) = {1|√(1 − x²)}. √(1 − 3/4) = {1|2} olduğundan f′({√3|2}) = 2.')
t.q('f(x) = arctan x olduğuna göre f′(2) kaçtır?','{1|5}',d(aT(x),2),['−{1|3}','{1|4}','{1|3}','{2|5}','{1|2}'],'f′(x) = {1|1 + x²}. f′(2) = {1|5}.')
t.q('f(x) = arccos x olduğuna göre f′(0) kaçtır?','−1',d(aC(x),0),['−2','−{1|2}','0','1','{π|2}'],'f′(x) = −{1|√(1 − x²)}. f′(0) = −1.')
t.q('f(x) = arcsin 2x olduğuna göre f′({1|4}) kaçtır?','{4√3|3}',d(aS(2*x),R(1,4)),['{√3|3}','{2√3|3}','√3','2√3','4'],'f′(x) = {2|√(1 − 4x²)}. x = {1|4} için {2|√(3/4)} = {4√3|3}.')
t.q('f(x) = arctan 3x olduğuna göre f′(x) aşağıdakilerden hangisidir?','{3|1 + 9x²}',d(aT(3*x)),['{1|1 + 9x²}','{3|1 + 3x²}','{3|1 + x²}','{3|1 − 9x²}'],'u = 3x, u′ = 3 ve u² = 9x². f′(x) = {3|1 + 9x²}.')
t.q('f(x) = arctan √x olduğuna göre f′(1) kaçtır?','{1|4}',d(aT(q(x)),1),['{1|8}','{1|2}','1','{3|4}','2'],'f′(x) = {1|2√x} · {1|1 + x}. f′(1) = {1|2} · {1|2} = {1|4}.')
t.q('f(x) = x · arcsin x olduğuna göre f′(0) kaçtır?','0',d(x*aS(x),0),['−1','{1|2}','1','{π|2}','{π|4}','−{π|2}'],'f′(x) = arcsin x + {x|√(1 − x²)}. f′(0) = 0 + 0 = 0.')
t.q('x &gt; 0 olmak üzere arctan x + arctan {1|x} toplamının değeri kaçtır?','{π|2}',aT(3)+aT(R(1,3)),['0','{π|4}','1','{3π|4}','π'],'Fonksiyonun türevi {1|1 + x²} − {1|x² + 1} = 0, yani toplam sabittir. x = 1 için {π|4} + {π|4} = {π|2}.')
t.q('f(x) = (arctan x)² olduğuna göre f′(1) kaçtır?','{π|4}',d(aT(x)**2,1),['{1|2}','{π|8}','1','{π|2}','π'],'f′(x) = 2 · arctan x · {1|1 + x²}. f′(1) = 2 · {π|4} · {1|2} = {π|4}.')
t.q(f'f(x) = arctan(e{us("x")}) olduğuna göre f′(0) kaçtır?','{1|2}',d(aT(sp.exp(x)),0),['0','{1|4}','1','{e|2}','2'],f'f′(x) = {{e{us("x")}|1 + e{us("2x")}}}. f′(0) = {{1|2}}.')
t.q('f(x) = ln(arctan x) olduğuna göre f′(1) kaçtır?','{2|π}',d(sp.log(aT(x)),1),['{1|π}','{1|2}','{4|π}','{π|2}','{π|4}'],'f′(x) = {1|(1 + x²) · arctan x}. f′(1) = {1|2 · π/4} = {2|π}.')
t.q('y = arctan x eğrisinin x = 1 noktasındaki teğeti y eksenini hangi ordinatta keser?','{π|4} − {1|2}',(aT(1)-h),['−{1|2}','0','{1|2}','{π|4}','{π|4} + {1|2}'],'Teğet: y − {π|4} = {1|2} (x − 1). x = 0 için y = {π|4} − {1|2}.')
t.q(f'f(x) = x³ + 3x olduğuna göre (f{us("−1")})′(4) kaçtır?','{1|6}',1/d(x**3+3*x,1),['{1|51}','{1|4}','{1|3}','4','6'],'f(1) = 4, f′(x) = 3x² + 3, f′(1) = 6. Sonuç {1|6}.')
t.q(f'f(x) = e{us("x")} + x olduğuna göre (f{us("−1")})′(1) kaçtır?','{1|2}',1/d(sp.exp(x)+x,0),['{1|e}','{1|e + 1}','1','2','e + 1'],f'f(0) = 1, f′(x) = e{us("x")} + 1, f′(0) = 2. Sonuç {{1|2}}.')
pl=Pl(200,130,(0,7),(0,7)); g=lambda v:5+.75*(v-3)-.09*(v-3)**2; pl.f(g,0,6.6).tg(3,5,.75,3,2.6).n(3,5,D).ks(3,0,3,5).ks(0,5,3,5).i((3,'3')).l(0,5,'5',-12,5,'#444').l(6.6,g(6.6),'f',10,10,K,15,'start').l(0,2.75,'',0,0).ks(0,0,0,0).n(-0,2.75,TR).l(0,2.75,'11/4',-25,5,TR,12.5)
t.q('Şekilde f fonksiyonunun grafiği ve (3, 5) noktasındaki teğeti verilmiştir. Teğet y eksenini {11|4} ordinatında kesmektedir.','{4|3}',R(4,3),['{3|4}','{11|12}','{5|3}','{1|3}','3'],f'f′(3) = {{5 − 11/4|3}} = {{3|4}}. Ters fonksiyonda (f{us("−1")})′(5) = {{1|f′(3)}} = {{4|3}}.',pl.yaz(0,240,26),f'Buna göre (f{us("−1")})′(5) kaçtır?')
t.q('f(x) = 4 arctan x − 2x fonksiyonunun [0, √3] aralığındaki en büyük değeri kaçtır?','π − 2',4*aT(1)-2,['0','{4π|3} − 2√3','π','{π|2}','π − 1'],'{4|1 + x²} − 2 = 0 → x = 1. f(0) = 0, f(1) = π − 2, f(√3) = {4π|3} − 2√3. En büyüğü π − 2.')
assert d(4*aT(x)-2*x,1)==0 and 4*P/3-2*3**.5<P-2
X0,Y0=40,140; b=ln(20,Y0,230,Y0,'#444',1.4)+ln(X0,Y0,200,Y0-110,TR,2)+ln(200,Y0,200,Y0-94,'#999',1.4,'4 4')+ci(200,Y0-116,16,'#f7dfe5',K,2)+ci(X0,Y0,4,D,D)+yay(X0,Y0,34,0,34.5,TR,1.8)+tx(X0+48,Y0-11,'θ',15,TR)+tx(120,Y0+18,'30 m',13.5,D)+tx(210,Y0-45,'h',14,D,'start')
t.q('Gözlemciden 30 metre uzakta yerden bırakılan balon, saniyede 3 metre hızla dik olarak yükseliyor.','{1|20}',R(1,20),['{1|40}','{1|30}','{1|15}','{1|10}','{1|5}'],'θ = arctan {h|30}. {dθ|dt} = {1/30|1 + (h/30)²} · 3. h = 30 için {1|60} · 3 = {1|20}.',svg((10,0,240,164),b,215),'Balon 30 metre yükseklikteyken θ açısı saniyede kaç radyan artar?')
assert sp.simplify(d(aT(x/30),30)*3)==R(1,20)
t.q('Alt kenarı göz hizasından 1 metre, üst kenarı 9 metre yukarıda olan bir tabloya x metre uzaktan bakılıyor. Tablonun görüldüğü açı en büyükken x kaçtır?','3',3,['1','2','4','5','4,5'],'θ = arctan {9|x} − arctan {1|x}. θ′ = 0 → 9(x² + 1) = x² + 81 → x² = 9, x = 3.')
assert d(aT(9/x)-aT(1/x),3)==0
cikti(O,t,'ters-trigonometrik-fonksiyonlarin-turevi',AD)
