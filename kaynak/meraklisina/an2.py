from mlib import *
AD='Genelleştirilmiş İntegral'; G='İntegral'; ex,L,oo,pi=sp.exp,sp.log,sp.oo,sp.pi; q=sp.sqrt; m=math; e_=lambda z:'e'+us(z); X=sp.symbols('X',positive=True)
J=lambda f,a,b:sp.simplify(sp.integrate(f.subs(x,X),(X,a,b)))
def alan(p,g,a,b,c='#fbe3b3'): p.b=path('M'+f'{p.X(a):.1f} {p.Y(0):.1f} L'+' L'.join(f'{p.X(a+(b-a)*i/60):.1f} {p.Y(g(a+(b-a)*i/60)):.1f}' for i in range(61))+f' L{p.X(b):.1f} {p.Y(0):.1f}Z',c,'none',0)+p.b; return p
O=Ozet(AD,'Sonsuz sınırlı integral • Yakınsak mı, ıraksak mı? • İki ucu sonsuz<br>Süreksiz noktalar • Karşılaştırma ve uygulama')
g=lambda v:1/v**2; p=Pl(300,140,(0,7.4),(0,1.6)); alan(p,g,1,7.4).f(g,.8,7.4,K,3).ks(1,0,1,1).i((1,'1')).l(2.7,.5,'y = 1/x²',6,-4,K,14,'start').l(7.4,.1,'…',12,0,D,16)
O.sayfa('Sonsuz Sınırlı İntegral','Sonsuzu b ile değiştir, sonra limit al',ekle(p.yaz(180,480),(372,66,'Bölge sonsuza uzanır',D,14),(372,90,'ama alanı 1’dir.',TR,14.5)),[f'{It("a","∞")} f(x) dx = lim<sub>b→∞</sub> {It("a","b")} f(x) dx'],1,
('Şekildeki alan',f'{It(1,"∞")} {{1|x²}} dx kaçtır?',[(f'{It(1,"b")} {{1|x²}} dx = 1 − {{1|b}}','ilkel −{1|x}'),(chk('1',J(1/x**2,1,oo)),'b → ∞')]),
('Üstel',f'{It(0,"∞")} {e_("−2x")} dx kaçtır?',[(f'{{1|2}} − {{{e_("−2b")}|2}}','ilkel −{'+e_('−2x')+'|2}'),(chk('{1|2}',J(ex(-2*x),0,oo)),e_('−2b')+' → 0')]),
'Eğri yeterince hızlı alçalırsa eklenen her yeni parça küçülür ve toplam sonlu bir sayıyı aşamaz.',
'∞’u sayı gibi yerine koymak. Önce b yazılır, integral alınır, en son limite geçilir.',
ss((f'{It(2,"∞")} {{1|x²}} dx kaçtır?','{1|2}',J(1/x**2,2,oo)),(f'{It(1,"∞")} {{1|x³}} dx kaçtır?','{1|2}',J(1/x**3,1,oo)),(f'{It(0,"∞")} {e_("−x/3")} dx kaçtır?','3',J(ex(-x/3),0,oo))))
p=Pl(300,140,(0,8.4),(0,1.5)); p.f(lambda v:1/v,.68,8.4,A,2.6).f(g,.83,8.4,K,2.6).i((1,'1')).ks(1,0,1,1).l(4,.25,'1/x: alan sonsuz',10,-12,A,13.5,'start').l(3,.06,'1/x²: alan 1',4,25,K,13.5,'start')
O.sayfa('Yakınsak mı, Iraksak mı?','Limit bir sayıysa yakınsak, değilse ıraksaktır',ekle(p.yaz(230,480),(376,66,'İki eğri benzer görünür',D,13.5),(376,88,'ama biri yeterince',D,13.5),(376,110,'hızlı alçalmaz.',D,13.5)),[f'p &gt; 1 ise {It(1,"∞")} {{1|x{us("p")}}} dx = {{1|p − 1}}','p ≤ 1 ise ıraksak'],2,
('Iraksak örnek',f'{It(1,"∞")} {{1|x}} dx yakınsak mıdır?',[(f'{It(1,"b")} {{1|x}} dx = ln b','ilkel ln x'),('ln b → ∞, ıraksak','p = 1')]),
('Köklü',f'{It(1,"∞")} {{1|x√x}} dx kaçtır?',[('x√x = x'+us('3/2'),'p = {3|2} &gt; 1'),('{1|3/2 − 1} = '+chk('2',J(1/(x*q(x)),1,oo)),'formül')]),
'p &gt; 1 iken ilkelde paydada x kalır ve 0’a gider. p &lt; 1 iken x payda değil paydadır; sonsuza gider.'.replace('x payda değil paydadır','x payda kalmaz, paya çıkar'),
'Fonksiyon 0’a gidiyorsa integral yakınsar sanmak. {1|x} de 0’a gider ama integrali ıraksaktır.',
ss((f'{It(1,"∞")} {{1|x⁵}} dx kaçtır?','{1|4}',J(1/x**5,1,oo)),(f'{It(1,"∞")} {{1|√x}} dx yakınsak mıdır?','ıraksak',None),(f'{It(1,"∞")} {{1|x{us("p")}}} dx = {{1|2}} ise p kaçtır?','3',3)))
p=Pl(300,130,(-5.4,5.4),(0,1.15)); h=lambda v:1/(1+v*v); alan(p,h,-5.4,5.4).f(h,-5.4,5.4,K,3).l(1.2,.62,'y = 1/(1 + x²)',10,-4,K,13.5,'start').l(0,.3,'π',12,4,TR,17,'start')
O.sayfa('İki Ucu Sonsuz İntegral','Bir yerden ikiye böl, iki parçayı ayrı hesapla',ekle(p.yaz(240,490),(378,70,'Alan tam olarak π',TR,14.5),(378,94,'y eksenine göre simetrik',D,13.5)),[f'{It("−∞","∞")} f(x) dx = {It("−∞","c")} f(x) dx + {It("c","∞")} f(x) dx'],1,
('Şekildeki alan',f'{It("−∞","∞")} {{1|1 + x²}} dx kaçtır?',[(f'2 · {It(0,"∞")} {{1|1 + x²}} dx','çift fonksiyon'),('2 · {π|2} = '+chk('π',pi),'arctan b → {π|2}')]),
('Dikkat',f'{It("−∞","∞")} x dx kaçtır?',[(f'{It(0,"∞")} x dx = ∞','parçalardan biri'),('Iraksak','0 yazılmaz')]),
'İki parçadan biri bile ıraksaksa integralin tamamı ıraksaktır.',
f'{It("−b","b")} x dx = 0 diye sonucu 0 yazmak. İki uç birbirinden bağımsız olarak sonsuza gider.',
ss((f'{It("−∞","∞")} {{1|x² + 4}} dx kaçtır?','{π|2}',pi/2),(f'{It("−∞",0)} {e_("x")} dx kaçtır?','1',sp.integrate(ex(x),(x,-oo,0))),(f'{It("−∞","∞")} {e_("−|x|")} dx kaçtır?','2',2)))
r=lambda v:1/m.sqrt(v); p=Pl(200,150,(0,1.55),(0,5)); alan(p,r,.041,1).f(r,.041,1.55,K,3).ks(1,0,1,1).i((1,'1')).l(.35,1.9,'y = 1/√x',10,-6,K,14,'start')
O.sayfa('Süreksiz Noktalar','Fonksiyonun patladığı noktaya da limitle yaklaş',ekle(p.yaz(250,450),(290,60,'x = 0’da fonksiyon sonsuz',D,14),(290,84,'ama alan 2’dir.',TR,14.5)),[f'f, a’da tanımsızsa {It("a","b")} f(x) dx = lim<sub>c→a⁺</sub> {It("c","b")} f(x) dx'],1,
('Şekildeki alan',f'{It(0,1)} {{1|√x}} dx kaçtır?',[(f'{It("c",1)} {{1|√x}} dx = 2 − 2√c','ilkel 2√x'),(chk('2',J(1/q(x),0,1)),'c → 0⁺')]),
('Gizli tuzak',f'{It(-1,1)} {{1|x²}} dx kaçtır?',[('x = 0’da tanımsız','aralığın içinde'),(f'{It(0,1)} {{1|x²}} dx = ∞','böl ve bak'),('Iraksak','−2 değil!')]),
'0’a yakın bölgede kuvvet küçükse alan sonludur: '+It(0,1)+' {1|x'+us('p')+'} dx yalnız p &lt; 1 iken yakınsar.',
'Aralığın içindeki tanımsız noktayı görmemek. Artı değerli fonksiyonun integrali eksi çıkıyorsa bir yer yanlıştır.',
ss((f'{It(0,1)} ln x dx kaçtır?','−1',J(L(x),0,1)),(f'{It(0,9)} {{1|√x}} dx kaçtır?','6',J(1/q(x),0,9)),(f'{It(0,1)} {{1|x}} dx yakınsak mıdır?','ıraksak',None)))
p=Pl(300,130,(0,4.6),(0,1.1)); w=lambda v:m.exp(-v); alan(p,lambda v:m.exp(-v*v),1,4.6).f(w,0,4.6,A,2.6).f(lambda v:m.exp(-v*v),0,4.6,K,2.6).ks(1,0,1,.37).i((1,'1')).l(1.7,.18,'e'+'<tspan dy="-6" font-size="10">−x</tspan>',8,-10,A,15,'start').l(.55,.74,'e'+'<tspan dy="-6" font-size="10">−x²</tspan>',12,-6,K,15,'start')
O.sayfa('Karşılaştırma ve Uygulama','İntegrali alamıyorsan büyüğüyle karşılaştır',ekle(p.yaz(250,490),(376,70,'x ≥ 1 iken e⁻ˣ üstte kalır;',D,13.5),(376,92,'onun alanı sonlu,',D,13.5),(376,114,'alttaki de sonlu.',TR,13.5)),['0 ≤ f ≤ g ve g’nin integrali yakınsaksa f’ninki de yakınsaktır'],1,
('Karşılaştır',f'{It(1,"∞")} {{1|x² + √x}} dx yakınsak mıdır?',[('{1|x² + √x} &lt; {1|x²}','payda büyük, kesir küçük'),('Yakınsak',f'{It(1,"∞")} {{1|x²}} dx = 1')]),
('Toplam ilaç','Böbrek saatte 6'+e_('−0,2t')+' mg ilaç atıyor. Toplam kaç mg atılır?',[(f'{It(0,"∞")} 6{e_("−0,2t")} dt','bütün zamanlar'),('{6|0,2} = '+chk('30',30),'mg')]),
'Olasılıkta da böyledir: sonsuza uzanan bir yoğunluk eğrisinin altındaki toplam alan 1 olmalıdır.',
'Küçükle karşılaştırıp yakınsak demek. Küçük olanın yakınsaması büyük olan hakkında bir şey söylemez.',
ss((f'{It(0,"∞")} x{e_("−x")} dx kaçtır?','1',J(x*ex(-x),0,oo)),(f'{It(0,"∞")} k{e_("−5x")} dx = 1 ise k kaçtır?','5',5),(f'{It(1,"∞")} {{1|x + {e_("x")}}} dx yakınsak mıdır?','yakınsak',None)))
t=TestM(AD,'<span>Sonsuz sınır • Yakınsaklık •</span><span>Süreksiz noktalar • Uygulamalar</span>',223); k=t.q
kt=lambda a,b,f,F,ans,pool,coz,A_=None,B_=None: k(f'{It(a,b)} {f} dx integralinin değeri kaçtır?',ans,J(F,a if A_ is None else A_,B_ if B_ is not None else oo if b=='∞' else b),pool,coz)
kt(1,'∞','{1|x⁴}',1/x**4,'{1|3}',['{1|5}','{1|4}','{1|2}','1','3'],'{1|p − 1} = {1|3}.')
kt(4,'∞','{1|x√x}',1/(x*q(x)),'1',['{1|4}','{1|2}','2','4','{2|3}'],'İlkel −{2|√x}: 0 + {2|2} = 1.')
kt(0,'∞',e_('−3x'),ex(-3*x),'{1|3}',['{1|9}','{1|2}','{2|3}','1','3'],'{1|3} − lim {'+e_('−3b')+'|3}.')
kt(0,'∞','{1|x² + 4}',1/(x**2+4),'{π|4}',['{π|8}','{1|4}','{π|2}','π','2π'],'İlkel {1|2} arctan {x|2}: {1|2} · {π|2}.')
k(f'{It("−∞","∞")} {{1|x² + 9}} dx integralinin değeri kaçtır?','{π|3}',2*J(1/(x**2+9),0,oo),['{π|9}','{π|6}','{2π|3}','π','3π'],'2 · {1|3} · {π|2}.')
kt(0,'∞','x'+e_('−2x'),x*ex(-2*x),'{1|4}',['{1|8}','{1|2}','1','2','{3|4}'],'Kısmi integrasyon: {1|2²}.')
kt(0,'∞','x'+e_('−x²'),x*ex(-x**2),'{1|2}',['{1|4}','1','2','{3|2}','{3|4}'],'u = x²: {1|2} · '+It(0,'∞')+' '+e_('−u')+' du.')
kt(0,4,'{1|√x}',1/q(x),'4',['{1|2}','1','2','8','16'],'İlkel 2√x: 2 · 2 − 0.')
kt(0,8,'{1|∛x}',x**R(-1,3),'6',['2','3','4','8','12'],'İlkel {3|2} · x'+us('2/3')+': {3|2} · 4 = 6.')
k(f'{It(0,"e")} ln x dx integralinin değeri kaçtır?','0',J(L(x),0,sp.E),['−1','−e','1','e','{e|2}'],'İlkel x ln x − x: (e − e) − 0.')
kt(0,2,'{1|√(4 − x²)}',1/q(4-x**2),'{π|2}',['{π|6}','{π|4}','{π|3}','π','2π'],'İlkel arcsin {x|2}; arcsin 1 = {π|2}.')
t.qs('Aşağıdaki integrallerden hangisi yakınsaktır?',f'{It(1,"∞")} {{1|x√x}} dx',[f'{It(1,"∞")} {{1|√x}} dx',f'{It(1,"∞")} {{1|x}} dx',f'{It(0,1)} {{1|x²}} dx',f'{It(1,"∞")} {{x|x² + 1}} dx'],'p = {3|2} &gt; 1. Diğerleri sonsuza gider.')
k(f'{It(1,"∞")} {{1|x{us("p")}}} dx = {{1|4}} olduğuna göre p kaçtır?','5',5,['2','3','4','6','{5|4}'],'{1|p − 1} = {1|4}.')
kt('e','∞','{1|x · (ln x)²}',1/(x*L(x)**2),'1',['{1|2}','{1|e}','2','e','{3|2}'],'u = ln x: '+It(1,'∞')+' {1|u²} du = 1.',sp.E)
k(f'{It(1,"∞")} {{1|x(x + 1)}} dx integralinin değeri kaçtır?','ln 2',L(2),['{1|2}','1','ln 3','2 ln 2','{ln 2|2}'],'ln {b|b + 1} − ln {1|2} → ln 2.'); assert abs(sp.N(sp.Integral(1/(x*(x+1)),(x,1,oo)))-L(2).evalf())<1e-9
k(f'{It(2,"∞")} {{2|x² − 1}} dx integralinin değeri kaçtır?','ln 3',L(3),['ln 2','{1|2}','{ln 3|2}','2','2 ln 3'],'{1|x − 1} − {1|x + 1}: 0 − ln {1|3} = ln 3.'); assert abs(sp.N(sp.Integral(2/(x**2-1),(x,2,oo)))-L(3).evalf())<1e-9
t.qs(f'{It("−1",1)} {{1|x²}} dx integrali için aşağıdakilerden hangisi doğrudur?','Iraksaktır.',['Değeri −2’dir.','Değeri 0’dır.','Değeri 1’dir.','Değeri 2’dir.'],'Fonksiyon x = 0’da tanımsızdır ve '+It(0,1)+' {1|x²} dx sonsuzdur.')
u=lambda v:4/v**2; p=Pl(210,120,(0,9.4),(0,1.6)); alan(p,u,2,9.4).f(u,1.6,9.4,K,3).ks(2,0,2,1).i((2,'2')).l(3,.7,'y = 4/x²',8,-6,K,13.5,'start')
k('Şekildeki boyalı bölge sağa doğru sonsuza uzanıyor.','2',J(4/x**2,2,oo),['{1|2}','1','4','8','{3|2}'],It(2,'∞')+' {4|x²} dx = {4|2} = 2.',p.yaz(0,215),'Bölgenin alanı kaç birimkaredir?')
k(f'Bir ampulün ömrünün olasılık yoğunluğu x ≥ 0 için k{e_("−x/500")} (x saat) biçimindedir. Toplam olasılık 1 olduğuna göre k kaçtır?','{1|500}',R(1,500),['{1|1000}','{1|250}','{1|50}','1','500'],It(0,'∞')+' k'+e_('−x/500')+' dx = 500k = 1.')
k(f'Bir musluktan t dakika sonra dakikada 12{e_("−0,3t")} litre su akıyor. Musluk hiç kapatılmazsa toplam kaç litre su akar?','40',40,['12','30','36','48','120'],'{12|0,3} = 40.')
cikti(O,t,'genellestirilmis-integral',AD,G)
