from tlib import *
AD='L’Hospital Kuralı'; ex,L,s,c,tn,q=sp.exp,sp.log,sp.sin,sp.cos,sp.tan,sp.sqrt; oo=sp.oo; e_=math.exp
lm=lambda a:f'lim<sub>x → {a}</sub> '
O=Ozet(AD,'0/0 ve ∞/∞ belirsizlikleri • Kuralı tekrar uygulama<br>Çarpım ve fark belirsizlikleri • Üslü belirsizlikler')
p=Pl(300,150,(-.5,.95),(-.9,2)).f(lambda v:math.sin(3*v),-.36,.95).f(lambda v:e_(2*v)-1,-.5,.54,A).tg(0,0,3,.2,.5).tg(0,0,2,.36,.6,GR).n(0,0,D).l(.95,.29,'f(x) = sin 3x',8,6,K,13.5,'start').l(.54,1.95,ts('g(x) = e','2x',' − 1'),10,4,A,13.5,'start')
O.sayfa('0/0 Belirsizliği','Payın türevi bir yana, paydanın türevi bir yana',p.yaz(130,470),['{f(x)|g(x)} → {0|0} ise &nbsp; lim {f(x)|g(x)} = lim {f′(x)|g′(x)}'],1,
('Eğimlerin oranı',lm(0)+f'{{sin 3x|e{us("2x")} − 1}} kaçtır?',[('{0|0}','önce belirsizliği gör'),(f'{{3 · cos 3x|2 · e{us("2x")}}}','ayrı ayrı türev'),(chk('{3|2}',lim(s(3*x)/(ex(2*x)-1),0)),'x = 0 yaz')]),
('Logaritma',lm(1)+'{x³ − 1|ln x} kaçtır?',[('{0|0}','önce belirsizliği gör'),('{3x²|1/x} = 3x³','ayrı ayrı türev'),(chk('3',lim((x**3-1)/L(x),1)),'x = 1 yaz')]),
'İki eğri de aynı noktada 0 ise o noktanın çok yakınında yükseklikleri eğimleriyle orantılıdır.',
'Bölüm kuralı uygulamak. Pay ve payda ayrı ayrı türetilir; yeni oranın limiti de var olmalıdır.',
ss((lm(0)+'{sin 5x|x} kaçtır?','5',lim(s(5*x)/x,0)),(lm(2)+'{x³ − 8|x² − 4} kaçtır?','3',lim((x**3-8)/(x**2-4),2)),(lm(0)+f'{{e{us("x")} − 1|sin 2x}} kaçtır?','{1|2}',lim((ex(x)-1)/s(2*x),0))))
p=Pl(330,165,(0,6.4),(0,11)).f(e_,0,2.38).f(lambda v:v,0,6.4,A).f(math.log,1,6.4,GR).l(2.38,10.8,ts('y = e','x'),10,6,K,14,'start').l(6.4,6.4,'y = x',-6,-8,A,14,'end').l(6.4,1.86,'y = ln x',-6,-9,GR,14,'end')
O.sayfa('∞/∞ Belirsizliği','Büyüme yarışı: ln x &lt; x &lt; e üzeri x',p.yaz(20,420),[lm('∞')+'{ln x|x} = 0',lm('∞')+f'{{x|e{us("x")}}} = 0'],2,
('Logaritma yavaştır',lm('∞')+'{ln x|x} kaçtır?',[('{∞|∞}','belirsizlik'),('{1/x|1} = {1|x}','ayrı ayrı türev'),(chk('0',lim(L(x)/x,oo)),'x büyüdükçe')]),
('Polinomlar',lm('∞')+'{3x² + x|2x² − 1} kaçtır?',[('{6x + 1|4x}','yine {∞|∞}'),('{6|4}','bir kez daha'),(chk('{3|2}',lim((3*x**2+x)/(2*x**2-1),oo)),'sadeleştir')]),
'Üstel fonksiyon her polinomu geçer. Polinomun türevi her adımda küçülür, e üzeri x aynı kalır.',
'Belirsizlik bitince de türev almaya devam etmek. Her adımda önce x’in değerini yerine koyup bak.',
ss((lm('∞')+f'{{x²|e{us("x")}}} kaçtır?','0',lim(x**2/ex(x),oo)),(lm('∞')+'{ln x|√x} kaçtır?','0',lim(L(x)/q(x),oo)),(lm('∞')+'{4x² − 3|5x² + x} kaçtır?','{4|5}',lim((4*x**2-3)/(5*x**2+x),oo))))
p=Pl(340,140,(-2.6,2.6),(0,2.6)).f(lambda v:1-math.cos(v),-2.6,2.6).f(lambda v:v*v/2,-2.25,2.25,A).n(0,0).l(2.25,2.53,'y = x²/2',10,2,A,14,'start').l(2.6,1.86,'y = 1 − cos x',8,12,K,14,'start')
O.sayfa('Kuralı Tekrar Uygulama','Hâlâ 0/0 çıkıyorsa bir kez daha türev al',p.yaz(110,470),[],1,
('Kosinüs',lm(0)+'{1 − cos x|x²} kaçtır?',[('{0|0} → {sin x|2x}','birinci türev'),('{0|0} → {cos x|2}','ikinci türev'),(chk('{1|2}',lim((1-c(x))/x**2,0)),'x = 0 yaz')]),
('Üstel',lm(0)+f'{{e{us("x")} − 1 − x|x²}} kaçtır?',[(f'{{0|0}} → {{e{us("x")} − 1|2x}}','birinci türev'),(f'{{0|0}} → {{e{us("x")}|2}}','ikinci türev'),(chk('{1|2}',lim((ex(x)-1-x)/x**2,0)),'x = 0 yaz')]),
'0’a yakın x için 1 − cos x ile {x²|2} neredeyse aynıdır. Şekilde iki eğri orijin çevresinde üst üste biner.',
'Birinci türevden sonra 0/0 görünce “limit yok” demek. Belirsizlik sürüyorsa kural yeniden uygulanır.',
ss((lm(0)+'{x − sin x|x³} kaçtır?','{1|6}',lim((x-s(x))/x**3,0)),(lm(0)+'{1 − cos 4x|x²} kaçtır?','8',lim((1-c(4*x))/x**2,0)),(lm(1)+'{ln x − x + 1|(x − 1)²} kaçtır?','−{1|2}',lim((L(x)-x+1)/(x-1)**2,1))))
p=Pl(320,150,(0,1.6),(-.55,.75)).f(lambda v:v*math.log(v) if v>0 else 0,.0005,1.6).n(0,0).n(1/math.e,-1/math.e,D).l(1.6,.752,'y = x · ln x',8,4,K,14,'start').l(0,0,'limit 0',10,-12,TR,13,'start').i((1,'1')).l(1/math.e,-1/math.e,'(1/e, −1/e)',0,19,D,12.5)
O.sayfa('Çarpım ve Fark Belirsizlikleri','0 · ∞ ve ∞ − ∞ önce tek bir kesre çevrilir',p.yaz(70,430),[],1,
('0 · ∞','lim<sub>x → 0⁺</sub> x · ln x kaçtır?',[('{ln x|1/x}','{∞|∞} biçimine çevir'),('{1/x|−1/x²} = −x','ayrı ayrı türev'),(chk('0',lim(x*L(x),0)),'x → 0')]),
('∞ − ∞',lm(1)+'({1|ln x} − {1|x − 1}) kaçtır?',[('{x − 1 − ln x|(x − 1) · ln x}','payda eşitle'),('{x − 1|x · ln x + x − 1}','bir kez türev'),(chk('{1|2}',lim(1/L(x)-1/(x-1),1)),'bir kez daha: {1|ln x + 2}')]),
'Kural yalnız {0|0} ve {∞|∞} için geçerlidir. Diğer biçimler önce bu ikisinden birine çevrilir.',
'0 · ∞ = 0 ya da ∞ − ∞ = 0 demek. Bu biçimlerin sonucu her sayı olabilir.',
ss((lm('∞')+'x · sin {2|x} kaçtır?','2',lim(x*s(2/x),oo)),('lim<sub>x → 0⁺</sub> √x · ln x kaçtır?','0',lim(q(x)*L(x),0)),(lm(0)+'({1|sin x} − {1|x}) kaçtır?','0',lim(1/s(x)-1/x,0))))
p=Pl(360,150,(0,20),(0,3.1)).f(lambda v:(1+1/v)**v if v>0 else 1,.0005,20).ks(0,math.e,20,math.e,TR).l(0,math.e,'e',-12,5,TR,15).l(0,1,'1',-12,5,'#444',12.5).l(9,(1+1/9)**9,ts('y = (1 + 1/x)','x'),0,26,K,14,'start').i((5,'5'),(10,'10'),(15,'15'),(20,'20')).l(20,math.e,'e ≈ 2,718',0,-8,TR,13,'end')
O.sayfa('Üslü Belirsizlikler','1 üzeri ∞, 0 üzeri 0, ∞ üzeri 0: önce ln al',p.yaz(0,430),[lm('∞')+f'(1 + {{a|x}}){us("x")} = e{us("a")}'],1,
('1 üzeri ∞',lm('∞')+f'(1 + {{2|x}}){us("x")} kaçtır?',[('ln y = x · ln(1 + {2|x})','ln al'),('{ln(1 + 2/x)|1/x} → 2','{0|0}, kuralı uygula'),('y → '+chk('e²',lim((1+2/x)**x,oo)),'ln’i geri çevir')]),
('0 üzeri 0',f'lim<sub>x → 0⁺</sub> x{us("x")} kaçtır?',[('ln y = x · ln x','ln al'),('x · ln x → 0','4. bölümden'),('y → e⁰ = '+chk('1',lim(x**x,0)),'ln’i geri çevir')]),
'Banka faizi yılda bir yerine her an işletilirse 1 lira yıl sonunda %100 faizle e lira olur.',
f'1{us("∞")} = 1 sanmak. Taban 1’e yaklaşırken üs büyür; sonuç ikisinin hızına bağlıdır.',
ss((lm('∞')+f'(1 + {{5|x}}){us("x")} kaçtır?','e⁵',lim((1+5/x)**x,oo)),(lm(0)+f'(1 + 3x){us("1/x")} kaçtır?','e³',lim((1+3*x)**(1/x),0)),(lm('∞')+f'x{us("1/x")} kaçtır?','1',lim(x**(1/x),oo))))
# ---- test
t=Test2(AD,'<span>0/0 ve ∞/∞ • Kuralı tekrar uygulama •</span><span>0 · ∞, ∞ − ∞ ve üslü belirsizlikler</span>',57)
def l_(a,yz_,f,ans,pool,coz,A_=None): t.q((lm(a) if a!='0⁺' else 'lim<sub>x → 0⁺</sub> ')+yz_+' limitinin değeri kaçtır?',ans,lim(f,{'∞':oo,'0⁺':0}.get(a,a)),pool,coz)
l_(0,'{sin 5x|3x}',s(5*x)/(3*x),'{5|3}',['0','{3|5}','1','3','5'],'{0|0}. {5 · cos 5x|3} → {5|3}.')
l_(1,'{x⁵ − 1|x − 1}',(x**5-1)/(x-1),'5',['0','1','4','6','{1|5}'],'{0|0}. {5x⁴|1} → 5.')
l_(0,f'{{e{us("2x")} − 1|x}}',(ex(2*x)-1)/x,'2',['0','{1|2}','1','e','e²'],f'{{0|0}}. 2 · e{us("2x")} → 2.')
l_(1,'{ln x|x² − 1}',L(x)/(x**2-1),'{1|2}',['0','{1|4}','1','2','e'],'{0|0}. {1/x|2x} → {1|2}.')
l_(0,'{1 − cos 2x|x²}',(1-c(2*x))/x**2,'2',['0','{1|2}','1','4','{1|4}'],'{0|0}. {2 · sin 2x|2x} yine {0|0}. {4 · cos 2x|2} → 2.')
l_(0,'{tan x − x|x³}',(tn(x)-x)/x**3,'{1|3}',['0','{1|6}','{1|2}','1','3'],'{0|0}. {tan² x|3x²} = {1|3} · ({tan x|x})² → {1|3}.')
l_(0,f'{{3{us("x")} − 2{us("x")}|x}}',(3**x-2**x)/x,'ln {3|2}',['0','ln {2|3}','1','ln 6','{3|2}'],f'{{0|0}}. 3{us("x")} · ln 3 − 2{us("x")} · ln 2 → ln 3 − ln 2 = ln {{3|2}}.')
l_('∞','{5x² − x|2x² + 3}',(5*x**2-x)/(2*x**2+3),'{5|2}',['0','{2|5}','1','{5|4}','5'],'{∞|∞}. {10x − 1|4x} yine {∞|∞}. {10|4} = {5|2}.')
l_('∞','{ln(x² + 1)|ln x}',L(x**2+1)/L(x),'2',['0','{1|2}','1','4','e'],'{∞|∞}. {2x/(x² + 1)|1/x} = {2x²|x² + 1} → 2.')
l_('∞',f'{{e{us("x")} + x|2e{us("x")} − 1}}',(ex(x)+x)/(2*ex(x)-1),'{1|2}',['0','1','2','e','{1|4}'],f'{{∞|∞}}. {{e{us("x")} + 1|2e{us("x")}}} yine {{∞|∞}}. {{e{us("x")}|2e{us("x")}}} = {{1|2}}.')
l_('0⁺','x² · ln x',x**2*L(x),'0',['−1','−{1|2}','{1|2}','1','2'],'{ln x|1/x²} → {1/x|−2/x³} = −{x²|2} → 0.')
l_('∞','x · sin {3|x}',x*s(3/x),'3',['0','{1|3}','1','6','9'],'u = {3|x} → 0 yaz: {3 · sin u|u} → 3 · cos 0 = 3.')
l_(0,f'({{1|x}} − {{1|e{us("x")} − 1}})',1/x-1/(ex(x)-1),'{1|2}',['−{1|2}','0','1','{1|e}','2'],f'{{e{us("x")} − 1 − x|x(e{us("x")} − 1)}}, {{0|0}}. İki kez türev: {{e{us("x")}|2e{us("x")} + x · e{us("x")}}} → {{1|2}}.')
l_('∞',f'(1 + {{3|x}}){us("x")}',(1+3/x)**x,'e³',['1','3','e','3e','e⁶'],'ln y = {ln(1 + 3/x)|1/x} → 3. y → e³.')
l_(0,f'(cos x){us("1/x²")}',c(x)**(1/x**2),'{1|√e}',['0','{1|e²}','{1|e}','1','√e'],'ln y = {ln(cos x)|x²}. {−tan x|2x} → −{1|2}. y → {1|√e}.')
f=(x**2+2*x-3)/(x-1); assert lim(f,1)==4
t.q(lm(1)+'{x² + ax − 3|x − 1} = b olduğuna göre a + b kaçtır? (a ve b gerçek sayı)','6',2+lim(f,1),['2','3','4','5','8'],'Payda 0 olduğundan pay da 0 olmalı: 1 + a − 3 = 0, a = 2. {2x + 2|1} → 4 = b. Toplam 6.')
t.q('f türevlenebilir bir fonksiyon, f(2) = 0 ve f′(2) = 6 olduğuna göre '+lm(2)+'{f(x)|x² − 4} kaçtır?','{3|2}',sp.Rational(6,4),['0','{2|3}','3','6','{1|2}'],'{0|0}. {f′(x)|2x} → {6|4} = {3|2}.')
t.q('f türevlenebilir bir fonksiyon ve f′(3) = 4 olduğuna göre lim<sub>h → 0</sub> {f(3 + h) − f(3 − h)|h} kaçtır?','8',8,['0','2','4','12','16'],'f(3 + h) − f(3) ve f(3) − f(3 − h) ayrı ayrı h’ye bölünür, ikisi de 4’e gider. Toplam 8.')
l_(0,'{cos x|x + 2}',c(x)/(x+2),'{1|2}',['0','−1','1','2','−{1|2}'],'Belirsizlik yok: {1|2}. Kural burada uygulanamaz; uygulanırsa yanlış sonuç (0) bulunur.')
pl=Pl(190,130,(0,4),(-1.4,2.4)); pl.tg(2,0,1.2,1.2,1.9).tg(2,0,-.6,1.9,1.9,A).n(2,0,D).l(3.9,2.28,'f',8,4,TR,15,'start').l(3.9,-1.14,'g',8,6,A,15,'start').l(2,0,'2',-2,20,'#444').n(3,1.2,TR).n(3,-.6,A).ks(3,1.2,3,-.6).ks(0,1.2,3,1.2).ks(0,-.6,3,-.6).l(0,1.2,'4',-11,5,'#444').l(0,-.6,'−2',-14,5,'#444').l(3,0,'3',9,-6,'#444')
t.q('f ve g doğrusal fonksiyonlarının grafikleri x eksenini aynı noktada kesmektedir.','−2',-2,['−4','−{1|2}','{1|2}','2','−1'],'{0|0}. f’nin eğimi {4 − 0|3 − 2} = 4, g’nin eğimi −2. {f′|g′} = {4|−2} = −2.',pl.yaz(0,225),lm(2)+'{f(x)|g(x)} kaçtır?')
cikti(O,t,'lhospital-kurali',AD)
