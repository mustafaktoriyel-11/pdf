from mlib import *
import mpmath as mp; mp.mp.dps=40
AD='Parametrik Eğriler'; G='Eğriler'; ex,L,pi,R,q,m=sp.exp,sp.log,sp.pi,sp.Rational,sp.sqrt,math; e_=lambda z:'e'+us(z); C_,S_=sp.cos(x),sp.sin(x)
# aşağıda sympy değişkeni x, metindeki t parametresidir
qd=lambda f,a,b: sp.Float(mp.quad(sp.lambdify(x,f,'mpmath'),[mp.mpf(sp.N(a,40)),mp.mpf(sp.N(b,40))]),36)
eg=lambda X,Y,a: sp.simplify((sp.diff(Y,x)/sp.diff(X,x)).subs(x,a)); ik=lambda X,Y: sp.simplify(sp.diff(sp.diff(Y,x)/sp.diff(X,x),x)/sp.diff(X,x)); U=lambda X,Y,a,b: qd(q(sp.diff(X,x)**2+sp.diff(Y,x)**2),a,b); AA=lambda X,Y,a,b: qd(Y*sp.diff(X,x),a,b)
O=Ozet(AD,'Parametre ne işe yarar? • Türev ve teğet • Eğik atış<br>Sikloid • Eğri uzunluğu')
p=Pl(220,150,(-3.4,4.6),(-.4,5)); par(p,lambda t:2*t,lambda t:t*t,-1.6,2.2,K,3)
for v in(-1,0,1,2): p.n(2*v,v*v,D)
p.l(-2,1,'t = −1',7,2,TR,11.5,'start').l(0,0,'t = 0',22,18,TR,13).l(2,1,'t = 1',10,8,TR,13,'start').l(4,4,'t = 2',-12,-4,TR,13,'end')
O.sayfa('Parametre Ne İşe Yarar?','x ve y ayrı ayrı t’ye bağlıdır; t değiştikçe nokta yürür',ekle(p.yaz(230,480),(330,66,'x = 2t',K,15),(330,90,'y = t²',K,15),(330,118,'Eğri hem yolu hem yönü gösterir.',D,13)).replace('Eğri hem yolu hem yönü gösterir.','Yol da yön de bellidir.'),['x = f(t), &nbsp; y = g(t)'],1,
('Parametreyi yok et','x = 2t, y = t² eğrisinin denklemi nedir?',[('t = {x|2}','x’ten t’yi çek'),('y = {x²|4}','yerine yaz')]),
('Çember','x = 3 cos t, y = 3 sin t hangi eğridir?',[('x² + y² = 9 cos² t + 9 sin² t','karelerini topla'),('x² + y² = 9','yarıçap 3')]),
'Bir çember y = f(x) biçiminde tek formülle yazılamaz; aynı x’e iki y düşer. Parametreyle yazılır.',
'x’in alabileceği değerleri unutmak. x = t², y = t⁴ yalnız x ≥ 0 olan yarım paraboldür.',
ss(('x = t + 1, y = t² − 2 eğrisinin denklemi nedir?','y = (x − 1)² − 2',None),('x = 2t + 1, y = t² için t = 3 noktası nedir?','(7, 9)',None),('x = 5 cos t, y = 2 sin t elipsinin alanı kaçtır?','10π',10*pi)))
p=Pl(210,160,(-.7,4.6),(-3.2,3.2)); par(p,lambda t:t*t,lambda t:t**3/1.6,-1.7,1.7,K,3); m0=(3/1.6)*1.2/2; x1,y1=1.44,1.2**3/1.6; p.tg(x1,y1,m0,1.15,1.9).n(x1,y1,D)
O.sayfa('Türev ve Teğet','Eğim: y’nin hızı bölü x’in hızı',ekle(p.yaz(220,470),(322,66,'teğetin eğimi',TR,14.5),(322,90,'dy/dt ÷ dx/dt',TR,14.5)),['{dy|dx} = {dy/dt|dx/dt}','{d²y|dx²} = ({dy|dx})′ ÷ {dx|dt}'],2,
('Eğim','x = t², y = t³ eğrisinin t = 2 noktasındaki teğet eğimi kaçtır?',[('{3t²|2t} = {3t|2}','böl ve sadeleştir'),(chk('3',eg(x**2,x**3,2)),'t = 2')]),
('İkinci türev','Aynı eğride t = 2 için {d²y|dx²} kaçtır?',[('({3t|2})′ = {3|2}','t’ye göre türev'),('{3|2} ÷ 2t = {3|4t}','dx/dt’ye böl'),(chk('{3|8}',ik(x**2,x**3).subs(x,2)),'t = 2')]),
'Zincir kuralı: {dy|dt} = {dy|dx} · {dx|dt}. İki tarafı {dx|dt}’ye bölünce formül çıkar.',
'İkinci türevde {y″|x″} yazmak. İlk türevin t’ye göre türevi alınır, sonra yeniden x′’ye bölünür.',
ss(('x = t² + 1, y = t³ − 3t için t = 2’de eğim kaçtır?','{9|4}',eg(x**2+1,x**3-3*x,2)),('x = t² − 6t, y = t³ eğrisinin teğeti hangi t’de dikeydir?','3',3),(f'x = {e_("t")}, y = {e_("−t")} için t = 0’da eğim kaçtır?','−1',eg(ex(x),ex(-x),0))))
xt=lambda t:10*m.sqrt(3)*t; yt=lambda t:10*t-5*t*t
p=Pl(290,95,(0,38),(0,6.4)); par(p,xt,yt,0,2,K,3); p.n(0,0,D).n(xt(1),5,TR).n(xt(2),0,D).ks(xt(1),0,xt(1),5).l(xt(1),5,'tepe: 5 m',0,-10,TR,13).i((xt(2),'20√3 m')); p.b+=ok(p.X(0),p.Y(0),p.X(5.6),p.Y(5.6*.577*95/6.4*0+3.2),A,2.6)
O.sayfa('Eğik Atış','Yatayda sabit hız, düşeyde yerçekimi',ekle(p.yaz(140,480),(362,60,'hız 20 m/s',A,14),(362,84,'açı 30°, g = 10',D,14)),['x = (v cos α) · t','y = (v sin α) · t − {g|2} · t²'],2,
('Uçuş süresi','v = 20 m/s ve α = 30° ise cisim kaç saniye havada kalır?',[('y = 10t − 5t²','v sin α = 10'),('5t(2 − t) = 0','yere düşünce y = 0'),('2 s','sonuç')]),
('Menzil ve tepe','Aynı atışta menzil ve en büyük yükseklik kaçtır?',[('x = 10√3 · 2 = 20√3 m','menzil'),('10 − 10t = 0 → t = 1','tepede düşey hız 0'),('y = 10 − 5 = 5 m','yükseklik')]),
't yok edilince y, x’e göre ikinci derece çıkar. Bu yüzden atılan top hava direnci yoksa parabol çizer.',
'Tepe noktasında hızı 0 sanmak. Yalnız düşey hız 0’dır, yatay hız hiç değişmez.',
ss(('x = 30t, y = 40t − 5t² ise uçuş süresi kaç saniyedir?','8',8),('Aynı atışta menzil kaç metredir?','240',240),('Aynı atışın ilk hızı kaç m/s’dir?','50',50)))
p=Pl(380,100,(0,2*m.pi+1.1),(0,2.25)); sx,sy=lambda t:t-m.sin(t),lambda t:1-m.cos(t); u=(p.X(1)-p.X(0))
p=Pl(380,2.25*380/(2*m.pi+1.1),(0,2*m.pi+1.1),(0,2.25)); u=p.X(1)-p.X(0); tc=2.1
p.b=path('M'+' L'.join(f'{p.X(sx(2*m.pi*i/120)):.1f} {p.Y(sy(2*m.pi*i/120)):.1f}' for i in range(121))+'Z','#fcf1f3','none',0)+p.b
p.b+=ci(p.X(tc),p.Y(1),u,'rgba(242,184,75,.25)',TR,2.2)+ln(p.X(tc),p.Y(1),p.X(sx(tc)),p.Y(sy(tc)),TR,2.2); par(p,sx,sy,0,2*m.pi,K,3); p.n(tc,1,TR).n(sx(tc),sy(tc),A).i((2*m.pi,'2πr')).l(4.1,.75,'alan 3πr²',0,0,K,14)
O.sayfa('Sikloid','Yuvarlanan tekerlekteki bir noktanın çizdiği yol',p.yaz(0,470),['x = r(t − sin t), &nbsp; y = r(1 − cos t)','A = '+It('t₁','t₂')+' y · x′ dt'],2,
('Bir yayın alanı','Sikloidin bir yayı ile x ekseni arasındaki alan nedir?',[('r² '+It(0,'2π')+' (1 − cos t)² dt','y · x′'),('r² · (2π + π)','kareyi aç'),('3πr²','çemberin 3 katı')]),
('Bir yayın uzunluğu','Sikloidin bir yayının uzunluğu nedir?',[('√(x′² + y′²) = 2r sin {t|2}','yarım açı'),(It(0,'2π')+' 2r sin {t|2} dt','uzunluk'),('8r','π çıkmaz!')]),
'Tekerlek kaymadan yuvarlanınca ilerlediği yol, yere değen yay kadardır: bir turda 2πr.',
'Bir turda ilerlenen yol 2πr ile noktanın çizdiği yol 8r’yi karıştırmak.',
ss(('r = 3 olan sikloidin bir yayının uzunluğu kaçtır?','24',2*0+U(3*(x-S_),3*(1-C_),0,2*pi)),('r = 1 için bir yayın altındaki alan kaçtır?','3π',AA(x-S_,1-C_,0,2*pi)),('r = 5 olan sikloidde nokta en çok ne kadar yükselir?','10',10)))
p=Pl(200,150,(-.6,9.6),(-1,11)); par(p,lambda t:3*t*t,lambda t:2*t**3,0,m.sqrt(3),K,3); p.n(0,0,D).n(9,2*3*m.sqrt(3),D); a1,a2=1.05,1.42; f1,f2_=(3*a1*a1,2*a1**3),(3*a2*a2,2*a2**3); p.b+=ln(p.X(f1[0]),p.Y(f1[1]),p.X(f2_[0]),p.Y(f1[1]),A,2.2)+ln(p.X(f2_[0]),p.Y(f1[1]),p.X(f2_[0]),p.Y(f2_[1]),A,2.2)+ln(p.X(f1[0]),p.Y(f1[1]),p.X(f2_[0]),p.Y(f2_[1]),TR,2.8); p.l((f1[0]+f2_[0])/2,f1[1],'x′ dt',0,17,A,13).l(f2_[0],(f1[1]+f2_[1])/2,'y′ dt',8,5,A,13,'start')
O.sayfa('Eğri Uzunluğu','Hızın büyüklüğünü topla, gidilen yolu bul',ekle(p.yaz(240,480),(318,66,'küçük adım:',D,14),(318,90,'√(x′² + y′²) dt',TR,14.5)),['L = '+It('t₁','t₂')+' √(x′(t)² + y′(t)²) dt'],1,
('Şekildeki eğri','x = 3t², y = 2t³, 0 ≤ t ≤ √3 eğrisinin uzunluğu kaçtır?',[('√(36t² + 36t⁴) = 6t√(1 + t²)','x′ = 6t, y′ = 6t²'),('2 · (4√4 − 1)','u = 1 + t²'),(chk('14',U(3*x**2,2*x**3,0,q(3))),'birim')]),
('Astroid','x = cos³ t, y = sin³ t eğrisinin tamamı kaç birimdir?',[('√(x′² + y′²) = 3 sin t cos t','ilk çeyrekte'),('{3|2} · [sin² t] = {3|2}','0’dan {π|2}’ye'),('4 · {3|2} = '+chk('6',4*U(C_**3,S_**3,0,pi/2)),'dört eş parça')]),
'√(x′² + y′²) noktanın o andaki süratidir. Süratin zamana göre integrali alınan yoldur.',
'Kökten çıkarken mutlak değeri unutmak. Astroid 0’dan 2π’ye doğrudan integre edilirse sonuç 0 çıkar.',
ss(('x = 3t, y = 4t, 0 ≤ t ≤ 5 parçasının uzunluğu kaçtır?','25',U(3*x,4*x,0,5)),('x = 2 cos t, y = 2 sin t, 0 ≤ t ≤ π yayının uzunluğu kaçtır?','2π',U(2*C_,2*S_,0,pi)),(f'x = {e_("t")} cos t, y = {e_("t")} sin t, 0 ≤ t ≤ ln 2 uzunluğu kaçtır?','√2',U(ex(x)*C_,ex(x)*S_,0,L(2)))))
t=TestM(AD,'<span>Parametre • Teğet • Eğik atış •</span><span>Alan ve uzunluk</span>',233); k=t.q
k('x = 2t + 1, y = t² eğrisi üzerinde t = 3’e karşılık gelen noktanın koordinatları toplamı kaçtır?','16',16,['9','12','13','15','19'],'(7, 9) noktası.')
t.qs('x = t + 1, y = t² − 2 eğrisinin x ve y’ye bağlı denklemi aşağıdakilerden hangisidir?','y = (x − 1)² − 2',['y = (x + 1)² − 2','y = x² − 2','y = x² − 1','y = (x − 2)² − 1'],'t = x − 1.')
k('x = 3 + 2 cos t, y = 1 + 2 sin t eğrisinin çevrelediği alan kaç birimkaredir?','4π',4*pi,['2π','3π','6π','9π','10π'],'Merkezi (3, 1), yarıçapı 2 olan çember.')
k('x = 4 cos t, y = 3 sin t elipsinin odakları arasındaki uzaklık kaç birimdir?','2√7',2*q(7),['√7','5','6','8','10'],'c² = 16 − 9 = 7, uzaklık 2c.')
k('x = t², y = t³ − 3t eğrisine t = 2 noktasında çizilen teğetin eğimi kaçtır?','{9|4}',eg(x**2,x**3-3*x,2),['{4|9}','2','{3|2}','3','9'],'{3t² − 3|2t} = {9|4}.')
k('t &gt; 0 olmak üzere x = t² + t, y = t³ − 12t eğrisinin teğeti hangi t değerinde yataydır?','2',sp.solve(sp.diff(x**3-12*x,x),x)[1],['1','√3','3','4','2√3'],'3t² − 12 = 0.')
k('x = t² − 6t, y = t³ + 1 eğrisinin teğeti hangi t değerinde dikeydir?','3',3,['0','1','2','4','6'],'2t − 6 = 0 ve y′ = 27 ≠ 0.')
k('x = t², y = t³ eğrisinde t = 2 için {d²y|dx²} kaçtır?','{3|8}',ik(x**2,x**3).subs(x,2),['{3|16}','{3|4}','{3|2}','3','6'],'({3t|2})′ ÷ 2t = {3|4t}.')
t.qs(f'x = {e_("t")}, y = {e_("−t")} eğrisine t = 0 noktasında çizilen teğetin denklemi aşağıdakilerden hangisidir?','x + y = 2',['x − y = 0','x + y = 1','x + y = 0','2x + y = 3'],'Nokta (1, 1), eğim −1.')
k('x = cos³ t, y = sin³ t eğrisine t = {π|3} noktasında çizilen teğetin eğimi kaçtır?','−√3',eg(C_**3,S_**3,pi/3),['−{√3|3}','−1','{√3|3}','√3','−3'],'{3 sin² t cos t|−3 cos² t sin t} = −tan t.')
X1,Y1=x**2-1,x**3-x
p=Pl(150,120,(-1.35,1.6),(-1.4,1.4)); par(p,lambda t:t*t-1,lambda t:t**3-t,-1.52,1.52,K,3); p.n(0,0,TR)
k('Şekildeki x = t² − 1, y = t³ − t eğrisi orijinden iki kez geçiyor.','−1',eg(X1,Y1,1)*eg(X1,Y1,-1),['−2','−{1|2}','0','1','{1|2}'],'t = 1 için eğim 1, t = −1 için eğim −1.',p.yaz(0,185),'Orijindeki iki teğetin eğimleri çarpımı kaçtır?')
k('Bir top x = 30t, y = 40t − 5t² (metre, saniye) kuralıyla atılıyor. Top yere düştüğünde atıldığı yerden kaç metre uzaktadır?','240',240,['80','120','160','200','320'],'40t − 5t² = 0 → t = 8; x = 240.')
k('Bir top x = 30t, y = 40t − 5t² (metre, saniye) kuralıyla atılıyor. Topun ulaştığı en büyük yükseklik kaç metredir?','80',80,['40','60','120','160','75'],'40 − 10t = 0 → t = 4; y = 160 − 80.')
k('Konumu x = 3t, y = 4t − 5t² olan cismin t = 1 anındaki sürati kaç birimdir?','3√5',q(9+36),['3','6','9','√13','3√2'],'x′ = 3, y′ = 4 − 10 = −6; √(9 + 36).')
k('x = 3t², y = 2t³ eğrisinin 0 ≤ t ≤ √8 parçasının uzunluğu kaç birimdir?','52',U(3*x**2,2*x**3,0,q(8)),['26','48','50','54','56'],'2 · (27 − 1).')
k(f'x = {e_("t")} cos t, y = {e_("t")} sin t eğrisinin 0 ≤ t ≤ ln 2 parçasının uzunluğu kaç birimdir?','√2',U(ex(x)*C_,ex(x)*S_,0,L(2)),['1','ln 2','2','2√2','4'],'Sürat √2 · '+e_('t')+'; √2 · (2 − 1).')
k('Yarıçapı 2 olan tekerlek kaymadan bir tur yuvarlanıyor. Çevresindeki bir noktanın çizdiği yol kaç birimdir?','16',U(2*(x-S_),2*(1-C_),0,2*pi),['4π','8','8π','12','32'],'Sikloidin bir yayı: 8r.')
p=Pl(195,2.2*195/(2*m.pi+.7),(0,2*m.pi+.7),(0,2.2)); p.b=path('M'+' L'.join(f'{p.X(sx(2*m.pi*i/120)):.1f} {p.Y(sy(2*m.pi*i/120)):.1f}' for i in range(121))+'Z','#fbe3b3','none',0)+p.b; par(p,sx,sy,0,2*m.pi,K,3); p.i((2*m.pi,'4π'))
k('Şekilde x = 2(t − sin t), y = 2(1 − cos t) sikloidinin bir yayı verilmiştir.','12π',AA(2*(x-S_),2*(1-C_),0,2*pi),['4π','6π','8π','16π','24π'],'3πr² = 3π · 4.',p.yaz(0,215),'Boyalı bölgenin alanı kaç birimkaredir?')
k('x = 2 cos³ t, y = 2 sin³ t astroidinin tamamının uzunluğu kaç birimdir?','12',4*U(2*C_**3,2*S_**3,0,pi/2),['6','8','4π','16','24'],'4 · '+It(0,'π/2')+' 6 sin t cos t dt = 4 · 3.')
k('0 ≤ t ≤ 4 olmak üzere x = t², y = 4t − t² eğrisi ile x ekseni arasındaki alan kaç birimkaredir?','{128|3}',AA(x**2,4*x-x**2,0,4),['{32|3}','{64|3}','32','{256|3}','64'],It(0,4)+' (4t − t²) · 2t dt = {512|3} − 128.')
cikti(O,t,'parametrik-egriler',AD,G)
