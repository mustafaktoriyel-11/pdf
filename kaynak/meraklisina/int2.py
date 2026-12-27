from tlib import *
AD='Basit Kesirlere Ayırma'; G='İntegral'; L,aT,q=sp.log,sp.atan,sp.sqrt; pi=sp.pi; R=sp.Rational; ex=sp.exp
def ay(sol,sag): assert sp.simplify(sol-sag)==0,(sol,sag); return True
O=Ozet(AD,'Farklı çarpanlar ve kapatma yöntemi • Tekrarlı çarpan<br>Arctan’lı integraller • Bölme ve belirli integral')
ay((5*x-1)/(x**2-x-2),2/(x+1)+3/(x-2)); ay(1/(x**2-1),R(1,2)/(x-1)-R(1,2)/(x+1))
def kesir(x0,y0,a,b,w,c=K): return tx(x0,y0-8,a,15,c)+ln(x0-w/2,y0,x0+w/2,y0,c,1.6)+tx(x0,y0+18,b,15,c)
b=rc(10,20,170,84,'#fcf1f3',K,1.8,10)+kesir(95,62,'5x − 1','(x + 1)(x − 2)',130)+ok(194,62,246,62,TR,3)+rc(260,20,120,84,'#fff3dc','#e6c07a',1.8,10)+kesir(320,62,'2','x + 1',60)+tx(400,68,'+',20,K)+rc(420,20,120,84,'#fff3dc','#e6c07a',1.8,10)+kesir(480,62,'3','x − 2',60)+tx(95,128,'integrali zor',13.5,D)+tx(400,128,'her parçanın integrali ln',13.5,TR)
O.sayfa('Kesri Parçalara Ayır','Ortak payda işleminin tersi',svg((0,10,552,126),b,500),['∫ {1|x − a} dx = ln|x − a| + C'],1,
('Parçalı hâlin integrali','∫ {5x − 1|(x + 1)(x − 2)} dx nedir?',[('{2|x + 1} + {3|x − 2}','şekildeki ayrım'),(chi('2 · ln|x + 1| + 3 · ln|x − 2| + C',(5*x-1)/((x+1)*(x-2))),'terim terim')]),
('İki kare farkı','∫ {1|x² − 1} dx nedir?',[('{1|2} · ({1|x − 1} − {1|x + 1})','ayır'),(chi('{1|2} · ln|{x − 1|x + 1}| + C'.replace('|{x − 1|x + 1}|','({x − 1|x + 1})'),1/(x**2-1)).replace('ln({x − 1|x + 1})','ln|{x − 1|x + 1}|'),'farkı birleştir')]),
'Paydası çarpanlara ayrılan her kesir, paydaları o çarpanlar olan daha basit kesirlerin toplamıdır.',
'∫ {1|x² − 1} dx = ln|x² − 1| yazmak. Payda x’in kendisi değilse önce ayır ya da payda türevi ara.',
ss(('∫ {1|x(x + 1)} dx nedir?',None,None) if 0 else ('∫ ({4|x} − {1|x + 3}) dx nedir?','4 · ln|x| − ln|x + 3| + C',4/x-1/(x+3)),('∫ {2x|x² − 1} dx nedir?','ln|x² − 1| + C',2*x/(x**2-1)),('∫ {2|x² − 1} dx nedir?','ln|x − 1| − ln|x + 1| + C',2/(x**2-1))))
ay((7*x+4)/((x-2)*(x+4)),3/(x-2)+4/(x+4)); ay((3*x+1)/((x-1)*(x+3)),1/(x-1)+2/(x+3))
b=''
for i,(h,a,s1,c1) in enumerate((('x = 2 için','x − 2’yi kapat','(7 · 2 + 4) ÷ (2 + 4)','A = 3'),('x = −4 için','x + 4’ü kapat','(7 · (−4) + 4) ÷ (−4 − 2)','B = 4'))):
    x0=14+i*274; b+=rc(x0,8,258,112,'#fcf1f3',K,1.8,10)+tx(x0+129,32,h,15,K)+tx(x0+129,54,a,13,D)+tx(x0+129,78,s1,13.5,D)+tx(x0+129,106,c1,17,TR)
O.sayfa('Farklı Çarpanlar: Kapatma Yöntemi','Çarpanı kapat, onu 0 yapan x’i kalana yaz',svg((4,0,552,128),b,500),['{7x + 4|(x − 2)(x + 4)} = {A|x − 2} + {B|x + 4}'],1,
('Tamamla','∫ {7x + 4|(x − 2)(x + 4)} dx nedir?',[('A = 3, B = 4','şekilden'),(chi('3 · ln|x − 2| + 4 · ln|x + 4| + C',(7*x+4)/((x-2)*(x+4))),'integral')]),
('Önce çarpanla','∫ {3x + 1|x² + 2x − 3} dx nedir?',[('(x − 1)(x + 3)','paydayı çarpanla'),('A = {4|4} = 1, B = {−8|−4} = 2','kapat'),(chi('ln|x − 1| + 2 · ln|x + 3| + C',(3*x+1)/(x**2+2*x-3)),'integral')]),
'Eşitliği x − 2 ile çarpıp x = 2 yazınca B’li terim 0 olur, geriye yalnız A kalır.',
'Payın derecesi paydanınkinden küçük değilken ayırmak. Önce polinom bölmesi yapılmalıdır.',
ss(('{x + 7|(x − 1)(x + 3)} = {A|x − 1} + {B|x + 3} ise A · B kaçtır?','−2',-2),('∫ {1|x(x + 1)} dx nedir?','ln|x| − ln|x + 1| + C',1/(x*(x+1))),('∫ {x + 5|x² + x − 2} dx nedir?','2 · ln|x − 1| − ln|x + 2| + C',(x+5)/(x**2+x-2))))
ay((x+7)/((x-1)*(x+3)),2/(x-1)-1/(x+3))
ay(x/(x-1)**2,1/(x-1)+1/(x-1)**2); ay((3*x+5)/(x+1)**2,3/(x+1)+2/(x+1)**2); ay(1/(x**2*(x+1)),1/x**2-1/x+1/(x+1))
p=Pl(330,150,(-2.4,4.6),(-2.6,5.4)); f=lambda v:v/(v-1)**2
p.f(f,-2.4,.36).f(f,1.62,4.6).ks(1,-2.6,1,5.4,'#999').l(1,0,'x = 1',4,18,'#777',12.5,'start').l(1.7,3.4,'y = x ÷ (x − 1)²',16,0,K,14,'start')
O.sayfa('Tekrarlı Çarpan','(x − a)² için iki kesir gerekir',p.yaz(60,420),['∫ {1|(x − a)²} dx = −{1|x − a} + C'],1,
('Payı düzenle','∫ {x|(x − 1)²} dx nedir?',[('x = (x − 1) + 1','payı yaz'),('{1|x − 1} + {1|(x − 1)²}','ayır'),(chi('ln|x − 1| − {1|x − 1} + C',x/(x-1)**2),'integral')]),
('Katsayı bul','∫ {3x + 5|(x + 1)²} dx nedir?',[('3x + 5 = 3(x + 1) + 2','payı yaz'),('{3|x + 1} + {2|(x + 1)²}','ayır'),(chi('3 · ln|x + 1| − {2|x + 1} + C',(3*x+5)/(x+1)**2),'integral')]),
'Payda (x − 1)² ise yalnız {A|(x − 1)²} yetmez; payda x’li terim kalabileceği için {B|x − 1} de gerekir.',
'{1|(x − 1)²}’nin integraline ln yazmak. Bu bir kuvvettir, integrali −{1|x − 1}’dir.',
ss(('∫ {x + 3|(x + 2)²} dx nedir?','ln|x + 2| − {1|x + 2} + C',(x+3)/(x+2)**2),('∫ {2x|(x − 3)²} dx nedir?','2 · ln|x − 3| − {6|x − 3} + C',2*x/(x-3)**2),('∫ {1|x²(x + 1)} dx nedir?','−{1|x} − ln|x| + ln|x + 1| + C',1/(x**2*(x+1)))))
p=Pl(340,120,(-4,4),(0,1.15)); XX,YY=p.X,p.Y; g=lambda v:1/(1+v*v); p.b=path(f'M{XX(0):.1f} {YY(0):.1f} L'+' L'.join(f'{XX(i/60):.1f} {YY(g(i/60)):.1f}' for i in range(61))+f' L{XX(1):.1f} {YY(0):.1f}Z','#f7dfe5','none',0)+p.b
p.f(g,-4,4).i((1,'1')).l(1.25,.86,'y = 1 ÷ (x² + 1)',10,0,K,14,'start').l(0,0,'0',-9,16,'#444',12.5).l(.5,.3,'π/4',0,0,K,14)
O.sayfa('Çarpanlanmayan Payda: arctan','x² + a² çarpanlara ayrılmaz, arctan verir',p.yaz(20,430),['∫ {1|x² + a²} dx = {1|a} · arctan {x|a} + C','∫ {2x|x² + a²} dx = ln(x² + a²) + C'],2,
('İkiye ayır','∫ {2x + 3|x² + 1} dx nedir?',[('{2x|x² + 1} + {3|x² + 1}','payı böl'),(chi('ln(x² + 1) + 3 · arctan x + C',(2*x+3)/(x**2+1)),'integral')]),
('Kareye tamamla','∫ {1|x² + 2x + 5} dx nedir?',[('(x + 1)² + 2²','kareye tamamla'),(chi('{1|2} · arctan {x + 1|2} + C',1/(x**2+2*x+5)),'a = 2')]),
'Paydanın diskriminantı negatifse gerçek kökü yoktur. O zaman kareye tamamlanıp arctan kullanılır.',
'Baştaki {1|a} çarpanını unutmak: ∫ {1|x² + 9} dx = {1|3} · arctan {x|3} + C.',
ss(('∫ {1|x² + 4} dx nedir?','{1|2} · arctan {x|2} + C',1/(x**2+4)),('∫ {x + 1|x² + 1} dx nedir?','{1|2} · ln(x² + 1) + arctan x + C',(x+1)/(x**2+1)),('∫ {1|x² − 4x + 5} dx nedir?','arctan(x − 2) + C',1/(x**2-4*x+5))))
ay(x**2/(x**2-1),1+R(1,2)/(x-1)-R(1,2)/(x+1)); assert esit(bi(2/(x**2-1),2,3),L(R(3,2)))
p=Pl(300,140,(1.1,4),(0,3.4),eksen=(1.1,0)); XX,YY=p.X,p.Y; g=lambda v:2/(v*v-1)*1.6; p.b=path(f'M{XX(2):.1f} {YY(0):.1f} L'+' L'.join(f'{XX(2+i/60):.1f} {YY(g(2+i/60)):.1f}' for i in range(61))+f' L{XX(3):.1f} {YY(0):.1f}Z','#f7dfe5','none',0)+p.b
p.f(g,1.4,4).i((2,'2'),(3,'3')).l(1.5,2.6,'y = 2 ÷ (x² − 1)',8,0,K,14,'start').ks(2,0,2,g(2)).ks(3,0,3,g(3)).l(2.42,.26,'ln (3/2)',0,0,K,12.5)
O.sayfa('Bölme ve Belirli İntegral','Payın derecesi büyük ya da eşitse önce böl',p.yaz(10,380),[],1,
('Önce böl','∫ {x²|x² − 1} dx nedir?',[('1 + {1|x² − 1}','polinom bölmesi'),('x + ∫ {1|x² − 1} dx','ilk terim'),('x + {1|2} · ln|{x − 1|x + 1}| + C','1. bölümden')]),
('Alan',It(2,3)+' {2|x² − 1} dx kaçtır?',[('[ln {x − 1|x + 1}], 2’den 3’e','ayır ve integral al'),('ln {1|2} − ln {1|3}','sınırları yaz'),(chk('ln {3|2}',bi(2/(x**2-1),2,3)),'farkı böl')]),
'Dereceler eşitse kesir büyük x’lerde 0’a gitmez; içinde ayrılması gereken bir polinom vardır.',
'Aralığın içinde paydayı 0 yapan değer varken sınırları yazmak. O zaman integral bu yolla hesaplanamaz.',
ss(('∫ {x|x + 1} dx nedir?','x − ln|x + 1| + C',x/(x+1)),('∫ {x² + 1|x − 1} dx nedir?','{x²|2} + x + 2 · ln|x − 1| + C',(x**2+1)/(x-1)),(It(1,2)+' {1|x(x + 1)} dx kaçtır?','ln {4|3}',bi(1/(x*(x+1)),1,2))))
# ---- test
t=Test2(AD,'<span>Kapatma yöntemi • Tekrarlı çarpan •</span><span>arctan’lı integraller • Belirli integral</span>',71)
bz=lambda m,f,ans,pool,coz: t.q(f'∫ {m} dx aşağıdakilerden hangisine eşittir?',ans+' + C',f,[z+' + C' for z in pool],coz)
bl=lambda a,b,m,f,ans,pool,coz: t.q(f'{It(a,b)} {m} dx integralinin değeri kaçtır?',ans,bi(f,oku(str(a)),oku(str(b))),pool,coz)
def ab(m,f,p1,p2,A_,B_,istek,ans,dg,pool,coz): ay(f,A_/p1[1]+B_/p2[1]); t.q(f'{m} = {{A|{p1[0]}}} + {{B|{p2[0]}}} olduğuna göre {istek} kaçtır?',ans,dg,pool,coz)
ab('{4x + 1|(x − 2)(x + 1)}',(4*x+1)/((x-2)*(x+1)),('x − 2',x-2),('x + 1',x+1),3,1,'A','3',3,['−1','1','2','4','9'],'x − 2’yi kapat, x = 2 yaz: {9|3} = 3.')
ab('{x − 9|x² − 9}',(x-9)/(x**2-9),('x − 3',x-3),('x + 3',x+3),-1,2,'A − B','−3',-3,['−2','−1','1','2','3'],'A = {−6|6} = −1, B = {−12|−6} = 2. A − B = −3.')
bz('{1|x² − 4}',1/(x**2-4),'{1|4} · ln|x − 2| − {1|4} · ln|x + 2|',['{1|2} · ln|x − 2| − {1|2} · ln|x + 2|','ln|x² − 4|','{1|4} · ln|x² − 4|','{1|2} · arctan {x|2}'],'{1|x² − 4} = {1|4} · ({1|x − 2} − {1|x + 2}).')
bz('{3x − 1|x² − 1}',(3*x-1)/(x**2-1),'ln|x − 1| + 2 · ln|x + 1|',['2 · ln|x − 1| + ln|x + 1|','3 · ln|x² − 1|','ln|x − 1| − 2 · ln|x + 1|','3 · ln|x − 1| − ln|x + 1|'],'A = {2|2} = 1, B = {−4|−2} = 2.')
bl(1,3,'{1|x(x + 1)}',1/(x*(x+1)),'ln {3|2}',['ln {4|3}','ln 2','ln 3','ln 6','{1|2}'],'[ln {x|x + 1}], 1’den 3’e: ln {3|4} − ln {1|2} = ln {3|2}.')
bl(3,4,'{1|x² − 3x + 2}',1/(x**2-3*x+2),'ln {4|3}',['ln {3|4}','ln {3|2}','ln 2','ln 3','ln {5|4}'],'{1|x − 2} − {1|x − 1}. [ln {x − 2|x − 1}]: ln {2|3} − ln {1|2} = ln {4|3}.')
bz('{x|(x + 1)²}',x/(x+1)**2,'ln|x + 1| + {1|x + 1}',['ln|x + 1| − {1|x + 1}','ln|x + 1|','−{1|x + 1}','{x²|2(x + 1)}'],'x = (x + 1) − 1: {1|x + 1} − {1|(x + 1)²}.')
bl(0,1,'{4x|(x + 1)²}',4*x/(x+1)**2,'4 ln 2 − 2',['2 ln 2 − 1','4 ln 2','2','4 ln 2 − 1','1'],'4 · [ln(x + 1) + {1|x + 1}], 0’dan 1’e: 4 · (ln 2 + {1|2} − 1) = 4 ln 2 − 2.')
bl(0,3,'{1|x² + 9}',1/(x**2+9),'{π|12}',['{π|9}','{π|6}','{π|4}','{π|3}','{π|36}'],'{1|3} · arctan 1 = {1|3} · {π|4} = {π|12}.')
bz('{1|x² + 25}',1/(x**2+25),'{1|5} · arctan {x|5}',['arctan {x|5}','5 · arctan {x|5}','{1|5} · arctan 5x','{1|25} · arctan {x|5}'],'a = 5: {1|a} · arctan {x|a}.')
bz('{4x + 5|x² + 1}',(4*x+5)/(x**2+1),'2 · ln(x² + 1) + 5 · arctan x',['4 · ln(x² + 1) + 5 · arctan x','2 · ln(x² + 1) + arctan x','5 · ln(x² + 1) + 4 · arctan x','2 · ln(x² + 1)'],'4x = 2 · 2x olduğundan 2 · {2x|x² + 1} + {5|x² + 1}.')
bl('−1',1,'{1|x² + 2x + 5}',1/(x**2+2*x+5),'{π|8}',['{π|16}','{π|4}','{π|2}','{1|4}','{π|12}'],'(x + 1)² + 4. [{1|2} · arctan {x + 1|2}], −1’den 1’e: {1|2} · {π|4}.')
bl(0,1,'{x²|x² + 1}',x**2/(x**2+1),'1 − {π|4}',['{π|4}','1 − ln 2','1','1 + {π|4}','{1|3}'],'{x²|x² + 1} = 1 − {1|x² + 1}. 1 − arctan 1 = 1 − {π|4}.')
bl(0,2,'{x²|x + 1}',x**2/(x+1),'ln 3',['ln 2','2','2 + ln 3','ln 3 − 2','2 ln 3'],'Bölme: x − 1 + {1|x + 1}. [{x²|2} − x + ln(x + 1)], 0’dan 2’ye: 0 + ln 3.')
ay((x**2+x+2)/(x*(x**2+1)),2/x+(1-x)/(x**2+1)); 
t.q('{x² + x + 2|x(x² + 1)} = {A|x} + {Bx + C|x² + 1} olduğuna göre A + B + C kaçtır?','2',2,['0','1','3','4','−1'],'x’i kapat: A = 2. x² katsayısı: A + B = 1 → B = −1. x katsayısı: C = 1. Toplam 2.')
bl(1,'√3','{1|x³ + x}',1/(x**3+x),'{1|2} ln {3|2}',['ln {3|2}','{1|2} ln 2','{1|2} ln 3','{π|12}','{1|4} ln {3|2}'],'{1|x} − {x|x² + 1}. [ln x − {1|2} ln(x² + 1)]: {1|2} ln 3 − {1|2} ln 4 + {1|2} ln 2 = {1|2} ln {3|2}.')
e=us('x'); bl(0,'ln 2',f'{{1|e{e} + 1}}',1/(ex(x)+1),'ln {4|3}',['ln {3|4}','ln {3|2}','ln 2','ln 3','{1|2}'],f'e{e} = u: ∫ {{1|u(u + 1)}} du = [ln {{u|u + 1}}], 1’den 2’ye: ln {{2|3}} − ln {{1|2}} = ln {{4|3}}.')
bl(0,'π/2','{cos x|sin² x + 3 sin x + 2}',sp.cos(x)/(sp.sin(x)**2+3*sp.sin(x)+2),'ln {4|3}'.replace('4|3','4|3'),['ln {3|4}','ln {3|2}','ln 2','ln 3','ln {2|3}'],'sin x = u: ∫ {1|(u + 1)(u + 2)} du = [ln {u + 1|u + 2}], 0’dan 1’e: ln {2|3} − ln {1|2} = ln {4|3}.')
p=Pl(200,130,(2.1,5),(0,2.2),eksen=(2.1,0)); XX,YY=p.X,p.Y; g=lambda v:2.2/(v*v-4)*1.2; p.b=path(f'M{XX(3):.1f} {YY(0):.1f} L'+' L'.join(f'{XX(3+i/60):.1f} {YY(g(3+i/60)):.1f}' for i in range(61))+f' L{XX(4):.1f} {YY(0):.1f}Z','#f7dfe5','none',0)+p.b; p.f(g,2.27,5).i((3,'3'),(4,'4')).ks(3,0,3,g(3)).ks(4,0,4,g(4)).l(2.6,1.4,'y = 4 ÷ (x² − 4)',16,0,K,13.5,'start')
t.q('Şekilde y = {4|x² − 4} eğrisinin bir parçası verilmiştir.','ln {5|3}',bi(4/(x**2-4),3,4),['ln {3|5}','ln {4|3}','ln {3|2}','ln 5','ln 3'],'{4|x² − 4} = {1|x − 2} − {1|x + 2}. [ln {x − 2|x + 2}], 3’ten 4’e: ln {1|3} − ln {1|5} = ln {5|3}.',p.yaz(20,235),'Boyalı bölgenin alanı kaç birimkaredir?')
t.q('Bir hastalıkta hasta oranı p için p′ = p(1 − p) (t gün) kabul ediliyor. Oranın {1|5}’ten {1|2}’ye çıkması kaç gün sürer?','2 ln 2',sp.integrate(1/(x*(1-x)),(x,R(1,5),R(1,2))),['ln 2','ln 3','ln 5','3 ln 2','ln {5|2}'],'t = ∫ {1|p(1 − p)} dp = [ln {p|1 − p}], {1|5}’ten {1|2}’ye: ln 1 − ln {1|4} = ln 4 = 2 ln 2.')
cikti(O,t,'basit-kesirlere-ayirma',AD,G)
