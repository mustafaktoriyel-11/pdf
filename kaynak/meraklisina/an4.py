from mlib import *
import mpmath as mp; mp.mp.dps=40
AD='Kutupsal Koordinatlar'; G='Eğriler'; ex,L,pi,R,q,m=sp.exp,sp.log,sp.pi,sp.Rational,sp.sqrt,math; e_=lambda z:'e'+us(z); C_,S_=sp.cos(x),sp.sin(x)
qd=lambda f,a,b: sp.Float(mp.quad(sp.lambdify(x,f,'mpmath'),[mp.mpf(sp.N(a,40)),mp.mpf(sp.N(b,40))]),36)
AL_=lambda r,a,b: qd(r**2/2,a,b); UZ=lambda r,a,b: qd(q(r**2+sp.diff(r,x)**2),a,b)
dk=lambda r,t:(sp.simplify(r*sp.cos(t)),sp.simplify(r*sp.sin(t)))
pol=lambda p,r,a,b,c=K,k=3: par(p,lambda t:r(t)*m.cos(t),lambda t:r(t)*m.sin(t),a,b,c,k,240)
def bolge(p,r,a,b,c='#fbe3b3',ic=None):
    P=[(r(a+(b-a)*i/90),a+(b-a)*i/90) for i in range(91)]; P=[(u*m.cos(t),u*m.sin(t)) for u,t in P]
    if ic: P+=[(ic(b-(b-a)*i/90)*m.cos(b-(b-a)*i/90),ic(b-(b-a)*i/90)*m.sin(b-(b-a)*i/90)) for i in range(91)]
    else: P=[(0,0)]+P
    p.b=path('M'+' L'.join(f'{p.X(u):.1f} {p.Y(v):.1f}' for u,v in P)+'Z',c,'none',0)+p.b; return p
O=Ozet(AD,'Nokta: uzaklık ve açı • Denklem çevirme • Kardiyoid, gül, spiral<br>Bölge alanı • Eğri uzunluğu ve ortak bölge')
p=Pl(210,150,(-.6,2.9),(-.4,2.1)); s3=m.sqrt(3)
p.b+=ln(p.X(0),p.Y(0),p.X(2*.85),p.Y(2*s3/2*1.02-.02),A,3)
p=Pl(200,160,(-.7,4.3),(-.4,3.6)); p.b+=ln(p.X(0),p.Y(0),p.X(2),p.Y(2*s3),A,3)+yay(p.X(0),p.Y(0),34,0,60,TR,2.4)+ln(p.X(2),p.Y(0),p.X(2),p.Y(2*s3),'#d8b48a',1.6,'4 4'); p.n(2,2*s3,D).l(2,2*s3,'P(4, 60°)',12,6,D,14,'start').l(.64,2.75,'r = 4',0,0,A,13).l(.95,.42,'θ',2,2,TR,15).l(1,0,'x = 2',0,18,K,13).l(2,1.6,'y = 2√3',8,5,K,13,'start')
O.sayfa('Uzaklık ve Açıyla Nokta','Noktaya “ne kadar uzakta, hangi yönde?” diye bak',ekle(p.yaz(265,490),(320,66,'r: merkeze uzaklık',A,14),(320,90,'θ: x ekseniyle yapılan açı',TR,14)),['x = r · cos θ, &nbsp; y = r · sin θ','r² = x² + y², &nbsp; tan θ = {y|x}'],2,
('Dik koordinata','Kutupsal koordinatları (4, 60°) olan nokta hangisidir?',[('x = 4 · {1|2} = '+chk('2',dk(4,pi/3)[0]),'4 cos 60°'),('y = 4 · {√3|2} = '+chk('2√3',dk(4,pi/3)[1]),'4 sin 60°'),('(2, 2√3)','sonuç')]),
('Kutupsala','(−1, 1) noktasının kutupsal koordinatları nedir?',[('r = √(1 + 1) = √2','uzaklık'),('tan θ = −1, 2. bölge','nokta sol üstte'),('(√2, 135°)','sonuç')]),
'Gemi ve uçak radarı da böyle çalışır: ekrandaki her nokta bir uzaklık ve bir yöndür.',
'Açıyı yalnız tan θ’dan bulmak. tan θ = −1 hem 135° hem 315° için doğrudur; bölgeye bakılır.',
ss(('(6, 30°) noktasının dik koordinatları nedir?','(3√3, 3)',None),('(0, −5) noktası için r ve θ kaçtır? (0° ≤ θ &lt; 360°)','5 ve 270°',None),('(3, 4) noktasının merkeze uzaklığı r kaçtır?','5',5)))
assert dk(6,pi/6)==(3*q(3),3)
p=Pl(170,150,(-.6,2.55),(-1.35,1.43)); pol(p,lambda t:2*m.cos(t),-m.pi/2,m.pi/2,K,3); t0=.62; p.b+=ln(p.X(0),p.Y(0),p.X(2*m.cos(t0)**2),p.Y(2*m.cos(t0)*m.sin(t0)),A,2.6)+yay(p.X(0),p.Y(0),26,0,m.degrees(t0),TR,2.2); p.n(1,0,D).n(2*m.cos(t0)**2,2*m.cos(t0)*m.sin(t0),A).l(1,0,'(1, 0)',4,18,D,13).l(.62,.62,'r',-6,0,A,14).l(2,0,'2',10,17,D,13)
O.sayfa('Denklem Çevirme','İki tarafı r ile çarp, r² yerine x² + y² yaz',ekle(p.yaz(265,475),(290,66,'r = 2 cos θ',K,15),(290,92,'merkezi (1, 0),',D,14),(290,114,'yarıçapı 1 olan çember',D,14)),['r = a: çember','θ = α: ışın','r cos θ = c: düşey doğru','r sin θ = c: yatay doğru'],2,
('Şekildeki çember','r = 2 cos θ eğrisinin dik koordinattaki denklemi nedir?',[('r² = 2r cos θ','r ile çarp'),('x² + y² = 2x','yerine yaz'),('(x − 1)² + y² = 1','kareye tamamla')]),
('Tersine','y = x² parabolünün kutupsal denklemi nedir?',[('r sin θ = r² cos² θ','yerine yaz'),('r = {sin θ|cos² θ}','r’ye böl')]),
'r · cos θ zaten x’tir. Denklemde r cos θ ve r sin θ parçalarını oluşturmak çevirmenin bütün işidir.',
'r = 2 cos θ’yı yarıçapı 2 olan çember sanmak. 2, çemberin çapıdır.',
ss(('r = 5 eğrisinin dik koordinattaki denklemi nedir?','x² + y² = 25',None),('r = 6 sin θ çemberinin yarıçapı kaçtır?','3',3),('r cos θ = 4 hangi doğrudur?','x = 4',None)))
def kucuk(x0,r,a,b,ol,ad,den,c=K,dx=0,dy=0):
    s='M'+' L'.join(f'{x0+dx+ol*r(a+(b-a)*i/300)*m.cos(a+(b-a)*i/300):.1f} {74+dy-ol*r(a+(b-a)*i/300)*m.sin(a+(b-a)*i/300):.1f}' for i in range(301))
    return ln(x0-62,74,x0+62,74,'#b9aeb1',1.1)+ln(x0,16,x0,132,'#b9aeb1',1.1)+path(s,s=c,k=2.8)+tx(x0,152,ad,14,D)+tx(x0,172,den,13.5,c)
b=kucuk(80,lambda t:1+m.cos(t),0,2*m.pi,29,'kardiyoid','r = 1 + cos θ')+kucuk(230,lambda t:m.cos(2*t),0,2*m.pi,54,'4 yapraklı gül','r = cos 2θ',A)+kucuk(380,lambda t:m.cos(3*t),0,m.pi,54,'3 yapraklı gül','r = cos 3θ',A)+kucuk(530,lambda t:t,0,4*m.pi,4.3,'spiral','r = θ',TR)
O.sayfa('Kardiyoid, Gül ve Spiral','θ’ya birkaç kolay değer ver, noktaları birleştir',svg((10,8,584,172),b,510),['r = cos nθ: n tekse n yaprak, n çiftse 2n yaprak'],1,
('Kardiyoid','r = 1 + cos θ eğrisi eksenleri nerede keser?',[('θ = 0 → r = 2','sağda (2, 0)'),('θ = 90° → r = 1','üstte (0, 1)'),('θ = 180° → r = 0','merkezden geçer')]),
('Gül','r = 3 sin 5θ gülünün yaprak sayısı ve boyu kaçtır?',[('n = 5, tek','5 yaprak'),('|sin 5θ| ≤ 1','en büyük r = 3'),('5 yaprak, boyu 3','sonuç')]),
'n tekken eksi r değerleri aynı yaprakların üstünden yeniden geçer. n çiftken yeni yapraklar çizer.',
'r eksi çıkınca noktayı atmak. Eksi r, noktanın ters yönde alınacağını söyler.',
ss(('r = sin 4θ kaç yapraklıdır?','8',8),('r = 2 + 2 cos θ eğrisinde r en çok kaçtır?','4',4),('r = θ spiralinde θ = 2π iken r kaçtır?','2π',2*pi)))
p=Pl(200,170,(-.75,2.45),(-1.36,1.36)); kd=lambda t:1+m.cos(t); bolge(p,kd,0,2*m.pi,'#fcf1f3'); pol(p,kd,0,2*m.pi,K,3); a1,a2=.62,.86; p.b+=path('M'+f'{p.X(0):.1f} {p.Y(0):.1f} L'+' L'.join(f'{p.X(kd(a1+(a2-a1)*i/12)*m.cos(a1+(a2-a1)*i/12)):.1f} {p.Y(kd(a1+(a2-a1)*i/12)*m.sin(a1+(a2-a1)*i/12)):.1f}' for i in range(13))+'Z','rgba(242,184,75,.6)',TR,2)
O.sayfa('Bölge Alanı','Dikdörtgen değil, ince üçgen dilimler topla',ekle(p.yaz(230,460),(318,72,'dilim: tabanı r · dθ,',TR,14),(318,94,'boyu r olan üçgen',TR,14),(318,120,'alanı {r² dθ}/2'.replace('{r² dθ}/2','r² dθ ÷ 2'),D,14)),['A = {1|2} '+It('α','β')+' r² dθ'],1,
('Kardiyoid','r = 1 + cos θ eğrisinin çevrelediği alan kaçtır?',[('{1|2} '+It(0,'2π')+' (1 + cos θ)² dθ','formül'),('{1|2} · (2π + 0 + π)','kareyi aç'),(chk('{3π|2}',AL_(1+C_,0,2*pi)),'birimkare')]),
('Bir yaprak','r = cos 2θ gülünün bir yaprağının alanı kaçtır?',[('−{π|4} ≤ θ ≤ {π|4}','r = 0 olan açılar'),(It(0,'π/4')+' cos² 2θ dθ','simetri'),(chk('{π|8}',AL_(sp.cos(2*x),-pi/4,pi/4)),'birimkare')]),
'Daire dilimiyle aynı: açısı θ olan dilimin alanı {1|2}r²θ’dır. Burada r açıyla birlikte değişir.',
'r² yerine r integre etmek ya da baştaki {1|2}’yi unutmak.',
ss(('r = 3 çemberinin alanını formülle bul.','9π',AL_(sp.Integer(3),0,2*pi)),('r = θ, 0 ≤ θ ≤ π ile sınırlı alan kaçtır?','{π³|6}',AL_(x,0,pi)),('r = 4 sin θ, 0 ≤ θ ≤ π eğrisinin alanı kaçtır?','4π',AL_(4*S_,0,pi))))
p=Pl(200,170,(-1.25,2.45),(-1.57,1.575)); bolge(p,kd,-m.pi/2,m.pi/2,ic=lambda t:1); pol(p,kd,0,2*m.pi,K,3); pol(p,lambda t:1,0,2*m.pi,A,2.4); p.n(0,1,D).n(0,-1,D)
O.sayfa('Uzunluk ve İki Eğri Arası','Dıştaki r’nin karesinden içtekini çıkar',ekle(p.yaz(240,460),(318,70,'r = 1 + cos θ',K,14.5),(318,94,'r = 1',A,14.5),(318,120,'boyalı alan: 2 + π/4',TR,14)),['L = '+It('α','β')+' √(r² + (r′)²) dθ','A = {1|2} '+It('α','β')+' (r₁² − r₂²) dθ'],2,
('Kardiyoidin çevresi','r = 1 + cos θ eğrisinin uzunluğu kaçtır?',[('r² + r′² = 2 + 2 cos θ','r′ = −sin θ'),('√(4 cos² (θ/2)) = 2 cos {θ|2}','yarım açı'),('2 · '+It(0,'π')+' 2 cos {θ|2} dθ = '+chk('8',2*UZ(1+C_,0,pi)),'simetri')]),
('Şekildeki bölge','Kardiyoidin içinde, birim çemberin dışında kalan alan kaçtır?',[('1 + cos θ = 1 → θ = ±{π|2}','kesişim'),(It(0,'π/2')+' (2 cos θ + cos² θ) dθ','simetri'),(chk('2 + {π|4}',AL_(1+C_,-pi/2,pi/2)-AL_(sp.Integer(1),-pi/2,pi/2)),'birimkare')]),
'Küçük parça iki dik kenarlıdır: dışa doğru dr, yana doğru r · dθ. Pisagor bu formülü verir.',
'(r₁ − r₂)² yazmak. Alanların farkı alınır: r₁² − r₂².',
ss((f'r = {e_("θ")}, 0 ≤ θ ≤ ln 2 parçasının uzunluğu kaçtır?','√2',UZ(ex(x),0,L(2))),('r = 6 cos θ çemberinin çevresi kaçtır?','6π',UZ(6*C_,0,pi)),('r = 3 ile r = 1 arasındaki halkanın alanı kaçtır?','8π',8*pi)))
t=TestM(AD,'<span>Koordinat dönüşümü • Eğriler •</span><span>Alan • Uzunluk</span>',229); k=t.q
t.qs('Kutupsal koordinatları (6, 30°) olan noktanın dik koordinatları aşağıdakilerden hangisidir?','(3√3, 3)',['(3, 3√3)','(3√3, 6)','(6√3, 6)','(√3, 3)'],'x = 6 cos 30°, y = 6 sin 30°.')
t.qs('(−2, 2) noktasının kutupsal koordinatları aşağıdakilerden hangisidir?','(2√2, 135°)',['(2√2, 45°)','(2√2, 225°)','(4, 135°)','(2, 135°)'],'r = √(4 + 4), nokta 2. bölgededir.')
k('Kutupsal koordinatları (5, 20°) ve (8, 80°) olan iki nokta arasındaki uzaklık kaç birimdir?','7',q(25+64-40),['3','5','√39','√89','9'],'Aradaki açı 60°: 25 + 64 − 2 · 5 · 8 · {1|2} = 49.')
k('r = 4 cos θ çemberinin yarıçapı kaç birimdir?','2',2,['1','√2','2√2','4','8'],'x² + y² = 4x → (x − 2)² + y² = 4.')
t.qs('r = 6 sin θ eğrisinin dik koordinattaki denklemi aşağıdakilerden hangisidir?','x² + (y − 3)² = 9',['(x − 3)² + y² = 9','x² + (y + 3)² = 9','x² + (y − 6)² = 36','x² + y² = 36'],'r² = 6r sin θ → x² + y² = 6y.')
k('r cos θ = 3 ve r sin θ = 4 doğrularının kesiştiği noktanın merkeze uzaklığı kaç birimdir?','5',5,['3','4','√7','7','12'],'Nokta (3, 4)’tür.')
k('r = cos 3θ gülünün kaç yaprağı vardır?','3',3,['1','2','4','6','9'],'n = 3 tektir.')
k('r = sin 4θ gülünün kaç yaprağı vardır?','8',8,['2','4','6','12','16'],'n = 4 çifttir: 2 · 4.')
k('r = 2 + 2 cos θ eğrisi üzerindeki bir noktanın merkeze uzaklığı en çok kaç birimdir?','4',4,['1','2','3','6','8'],'cos θ en çok 1’dir.')
k('r = 2 + 2 cos θ kardiyoidinin çevrelediği alan kaç birimkaredir?','6π',AL_(2+2*C_,0,2*pi),['2π','3π','4π','8π','12π'],'{1|2} '+It(0,'2π')+' (4 + 8 cos θ + 4 cos² θ) dθ = {8π + 4π|2}.')
k('0 ≤ θ ≤ π olmak üzere r = 4 sin θ eğrisinin çevrelediği alan kaç birimkaredir?','4π',AL_(4*S_,0,pi),['2π','8π','16π','{4π|3}','π'],'Yarıçapı 2 olan çemberdir.')
k('r = sin 3θ gülünün bir yaprağının alanı kaç birimkaredir?','{π|12}',AL_(sp.sin(3*x),0,pi/3),['{π|24}','{π|8}','{π|6}','{π|4}','{π|3}'],'{1|2} '+It(0,'π/3')+' sin² 3θ dθ = {1|2} · {π|6}.')
p=Pl(175,130,(-3.6,3.4),(-2.6,2.6)); pol(p,lambda t:t,0,m.pi,K,3); bolge(p,lambda t:t,0,m.pi)
p=Pl(190,95,(-3.6,1),(-.2,2.1)); bolge(p,lambda t:t,0,m.pi); pol(p,lambda t:t,0,m.pi,K,3); p.i((-m.pi,'−π')); p.l(-1.6,1.75,'r = θ',-34,-6,K,14)
k('Şekilde r = θ spiralinin 0 ≤ θ ≤ π parçası ve x ekseni verilmiştir.','{π³|6}',AL_(x,0,pi),['{π²|6}','{π²|2}','{π³|12}','{π³|3}','{π³|2}'],'{1|2} '+It(0,'π')+' θ² dθ = {1|2} · {π³|3}.',p.yaz(0,205),'Boyalı bölgenin alanı kaç birimkaredir?')
assert abs(2*qd(2*sp.cos(2*x),-pi/4,pi/4)-4)<1e-20
k('Sonsuzluk işaretine benzeyen r² = 4 cos 2θ eğrisinin iki halkasının toplam alanı kaç birimkaredir?','4',4,['1','2','8','2π','4π'],'Bir halka: {1|2} '+It('−π/4','π/4')+' 4 cos 2θ dθ = 2.')
k(f'r = {e_("θ")} eğrisinin 0 ≤ θ ≤ ln 3 parçasının uzunluğu kaç birimdir?','2√2',UZ(ex(x),0,L(3)),['√2','2','3','3√2','4√2'],'r′ = r: '+It(0,'ln 3')+' √2 · '+e_('θ')+' dθ = √2 · (3 − 1).')
k('r = 3 + 3 cos θ kardiyoidinin uzunluğu kaç birimdir?','24',2*UZ(3+3*C_,0,pi),['12','6π','9π','18','32'],'2 · '+It(0,'π')+' 6 cos {θ|2} dθ = 24.')
k('r = θ² eğrisinin 0 ≤ θ ≤ √5 parçasının uzunluğu kaç birimdir?','{19|3}',UZ(x**2,0,q(5)),['5','{16|3}','{20|3}','{27|3}','{38|3}'],It(0,'√5')+' θ√(θ² + 4) dθ = {27 − 8|3}.')
p=Pl(150,122,(-1.25,2.35),(-1.46,1.468)); bolge(p,kd,-m.pi/2,m.pi/2,ic=lambda t:1); pol(p,kd,0,2*m.pi,K,3); pol(p,lambda t:1,0,2*m.pi,A,2.2)
k('Şekilde r = 1 + cos θ kardiyoidi ile r = 1 çemberi verilmiştir.','2 + {π|4}',AL_(1+C_,-pi/2,pi/2)-pi/2,['2','{π|2}','1 + {π|4}','2 + {π|2}','{3π|2} − 1'],It(0,'π/2')+' (2 cos θ + cos² θ) dθ.',p.yaz(0,185),'Boyalı bölgenin alanı kaç birimkaredir?')
f_=1+C_; eg_=sp.simplify((sp.diff(f_,x)*S_+f_*C_).subs(x,pi/2)/(sp.diff(f_,x)*C_-f_*S_).subs(x,pi/2))
k('r = 1 + cos θ eğrisine θ = {π|2} noktasında çizilen teğetin eğimi kaçtır?','1',eg_,['−1','0','{1|2}','2','√3'],'x = r cos θ, y = r sin θ: {dy/dθ|dx/dθ} = {−1|−1}.')
p=Pl(165,128,(-.35,2.35),(-1.05,1.045)); g=lambda t:2*m.cos(t); bolge(p,g,0,m.pi/4); pol(p,g,-m.pi/2,m.pi/2,K,3); p.b+=ln(p.X(0),p.Y(0),p.X(1.25),p.Y(1.25*.8),A,0)+ln(p.X(0),p.Y(0),p.X(1),p.Y(1),A,2.2)+yay(p.X(0),p.Y(0),24,0,45,TR,2); p.l(.62,.16,'45°',-2,2,TR,12.5).l(1.8,.75,'r = 2 cos θ',6,-12,K,13,'start')
k('Şekilde r = 2 cos θ çemberinin 0° ≤ θ ≤ 45° dilimi boyanmıştır.','{π|4} + {1|2}',AL_(2*C_,0,pi/4),['{π|4}','{π|8} + {1|2}','{π|4} + 1','{π|2}','{π|2} + {1|2}'],It(0,'π/4')+' 2 cos² θ dθ = {π|4} + {1|2}.',p.yaz(40,215),'Boyalı bölgenin alanı kaç birimkaredir?')
cikti(O,t,'kutupsal-koordinatlar',AD,G)
