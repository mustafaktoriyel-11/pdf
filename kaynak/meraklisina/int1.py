from tlib import *
AD='Kısmi İntegrasyon'; G='İntegral'; ex,L,s,c,aT,aS,q=sp.exp,sp.log,sp.sin,sp.cos,sp.atan,sp.asin,sp.sqrt; pi=sp.pi; R=sp.Rational; X_=us('x')
O=Ozet(AD,'Formül ve u seçimi • Tablo yöntemi<br>Başa dönen integraller • Belirli integral ve alan')
u_=lambda v:.55*v*v+.35
p=Pl(300,160,(0,2.3),(0,2.6),ad=('v','u')); XX,YY=p.X,p.Y; a0,a1=.7,1.85; f=lambda v:.55*v*v+.35
yol=lambda A_,B_:' L'.join(f'{XX(A_+(B_-A_)*i/60):.1f} {YY(f(A_+(B_-A_)*i/60)):.1f}' for i in range(61))
p.b=path(f'M{XX(a0):.1f} {YY(0):.1f} L{yol(a0,a1)} L{XX(a1):.1f} {YY(0):.1f}Z','#f7dfe5','none',0)+path(f'M{XX(0):.1f} {YY(f(a0)):.1f} L{yol(a0,a1)} L{XX(0):.1f} {YY(f(a1)):.1f}Z','#fff3dc','none',0)+p.b; p.f(f,.25,2.05).l(1.35,.55,'∫ u dv',0,0,K,15).l(.62,1.45,'∫ v du',0,0,'#8a5a00',15).ks(a1,0,a1,f(a1)).ks(0,f(a1),a1,f(a1)).ks(a0,0,a0,f(a0)).ks(0,f(a0),a0,f(a0)).n(a0,f(a0)).n(a1,f(a1))
O.sayfa('Formül Nereden Gelir?','Çarpım kuralının tersi',p.yaz(210,470).replace('</svg>',yz(372,70,'(u · v)′ = u′ · v + u · v′',D,15)+yz(372,98,'İki tarafın integralini al,',D,13.5)+yz(372,118,'birini karşıya geçir.',D,13.5)+'</svg>'),['∫ u dv = u · v − ∫ v du'],1,
('Üstel',f'∫ x · e{X_} dx nedir?',[(f'u = x, dv = e{X_} dx','seç'),(f'du = dx, v = e{X_}','türev, integral'),(f'x · e{X_} − ∫ e{X_} dx','formül'),(chi(f'x · e{X_} − e{X_} + C',x*ex(x)),'sonuç')]),
('Kosinüs','∫ x · cos x dx nedir?',[('u = x, dv = cos x dx','seç'),('du = dx, v = sin x','türev, integral'),('x · sin x − ∫ sin x dx','formül'),(chi('x · sin x + cos x + C',x*c(x)),'sonuç')]),
'Şekilde iki boyalı alanın toplamı, büyük dikdörtgenden küçük dikdörtgen çıkarılınca kalan alandır.',
'dv’nin içinde dx’i unutmak ya da v yerine dv’nin türevini almak.',
ss(('∫ x · sin x dx nedir?','−x · cos x + sin x + C',x*s(x)),(f'∫ x · e{us("2x")} dx nedir?',f'{{x · e{us("2x")}|2}} − {{e{us("2x")}|4}} + C',x*ex(2*x)),('∫ (x + 1) · cos x dx nedir?','(x + 1) · sin x + cos x + C',(x+1)*c(x))))
b=''
for i,(h,a,o) in enumerate((('L','Logaritma','ln x'),('A','Arc','arctan x'),('P','Polinom','x²'),('T','Trigonometrik','sin x'),('Ü','Üstel','e üzeri x'))): b+=rc(10+i*114,10,104,84,'#fcf1f3' if i else '#f7dfe5',K,1.8,10)+tx(62+i*114,42,h,24,K)+tx(62+i*114,62,a,12,D)+tx(62+i*114,82,o,12.5,TR)
b+=ok(20,114,560,114,TR)+tx(150,136,'önce gelen u olur',14,TR)+tx(440,136,'sonra gelen dv olur',14,TR)
O.sayfa('u’yu Nasıl Seçmeli? LAPTÜ','Türevi basitleşen u, integrali kolay olan dv olsun',svg((0,2,586,142),b,520),[],1,
('Yalnız ln x','∫ ln x dx nedir?',[('u = ln x, dv = dx','L önce gelir'),('du = {1|x} dx, v = x','türev, integral'),('x · ln x − ∫ 1 dx','formül'),(chi('x · ln x − x + C',L(x)),'sonuç')]),
('Yalnız arctan x','∫ arctan x dx nedir?',[('u = arctan x, dv = dx','A önce gelir'),('x · arctan x − ∫ {x|1 + x²} dx','formül'),(chi('x · arctan x − {1|2} · ln(1 + x²) + C',aT(x)),'sonuç')]),
'ln x ve arctan x’in integralini doğrudan bilmeyiz ama türevleri çok basittir. Bu yüzden u olurlar.',
f'∫ x · e{X_} dx’te u = e{X_} seçmek. O zaman integral basitleşmez, x²’li hâle gelir.',
ss(('∫ x · ln x dx nedir?','{x²|2} · ln x − {x²|4} + C',x*L(x)),('∫ x² · ln x dx nedir?','{x³|3} · ln x − {x³|9} + C',x**2*L(x)),('∫ {ln x|x²} dx nedir?','−{ln x|x} − {1|x} + C',L(x)/x**2)))
b=''; rows=[('+','x²',ts('e','x')),('−','2x',ts('e','x')),('+','2',ts('e','x')),('','0',ts('e','x'))]
b+=tx(130,20,'türev al',13,TR)+tx(290,20,'integral al',13,TR)
for i,(z,u,v) in enumerate(rows):
    y0=50+i*36; b+=tx(60,y0,z,18,TR)+tx(130,y0,u,16,K)+tx(290,y0,v,16,K)
    if i<3: b+=ok(150,y0-2,268,y0+28,A,2)
b+=tx(360,80,'okları takip et,',13.5,D,'start')+tx(360,100,'işaretler sırayla',13.5,D,'start')+tx(360,120,'+ − + −',16,TR,'start')
O.sayfa('Tablo Yöntemi','Polinom 0 olana kadar türev, diğeri hep integral',svg((30,4,470,168),b,440),[],1,
('Tablodan oku',f'∫ x² · e{X_} dx nedir?',[(f'+x² · e{X_}','1. ok'),(f'−2x · e{X_}','2. ok'),(f'+2 · e{X_}','3. ok'),(chi(f'(x² − 2x + 2) · e{X_} + C',x**2*ex(x)),'topla')]),
('Sinüsle','∫ x² · sin x dx nedir?',[('x², 2x, 2, 0','türevler'),('−cos x, −sin x, cos x','integraller'),(chi('−x² · cos x + 2x · sin x + 2 · cos x + C',x**2*s(x)),'işaretlerle topla')]),
'Her satır bir kısmi integrasyondur. Tablo, aynı işlemi iki üç kez yazmaktan kurtarır.',
'İşaretleri hep artı almak. Sıra + ile başlar ve her satırda değişir.',
ss(('∫ x² · cos x dx nedir?','x² · sin x + 2x · cos x − 2 · sin x + C',x**2*c(x)),(f'∫ x² · e{us("−x")} dx nedir?',f'−(x² + 2x + 2) · e{us("−x")} + C',x**2*ex(-x)),(f'∫ x³ · e{X_} dx nedir?',f'(x³ − 3x² + 6x − 6) · e{X_} + C',x**3*ex(x))))
p=Pl(360,150,(0,6.6),(-8,8)); g=lambda v:math.exp(.3*v)*math.sin(2*v); p.f(g,0,6.6).f(lambda v:math.exp(.3*v),0,6.6,TR,1.6).f(lambda v:-math.exp(.3*v),0,6.6,TR,1.6)
O.sayfa('Başa Dönen İntegraller','Aynı integral yine çıkarsa karşıya geçir',p.yaz(0,400),[],1,
('İki kez uygula',f'I = ∫ e{X_} · sin x dx nedir?',[(f'I = e{X_} · sin x − ∫ e{X_} · cos x dx','1. kez'),(f'I = e{X_} · sin x − e{X_} · cos x − I','2. kez'),(f'2I = e{X_} · (sin x − cos x)','I’yı karşıya geçir'),(f'I = {{e{X_} · (sin x − cos x)|2}} + C','2’ye böl')]),
('Logaritmayla','I = ∫ {ln x|x} dx nedir?',[('u = ln x, dv = {1|x} dx','seç'),('I = (ln x)² − I','yine I çıktı'),('2I = (ln x)²','karşıya geçir'),(chi('{(ln x)²|2} + C',L(x)/x),'2’ye böl')]),
'Üstel ile sinüsün türevi de integrali de kendi türünden çıkar. İki adım sonra baştaki integrale dönülür.',
'İkinci adımda u ile dv’yi değiştirmek. O zaman 0 = 0 bulunur, sonuç çıkmaz.',
ss((f'∫ e{X_} · cos x dx nedir?',f'{{e{X_} · (sin x + cos x)|2}} + C',ex(x)*c(x)),(f'∫ e{X_} · sin x dx integralinin 0’dan π’ye değeri kaçtır?',f'{{e{us("π")} + 1|2}}',None),('∫ sin(ln x) dx nedir?','{x · (sin(ln x) − cos(ln x))|2} + C',None)))
assert esit(sp.diff(ex(x)*(s(x)-c(x))/2,x),ex(x)*s(x)) and esit(bi(ex(x)*s(x),0,pi),(ex(pi)+1)/2) and esit(sp.diff(x*(s(L(x))-c(L(x)))/2,x),s(L(x)))
p=Pl(300,140,(0,3.4),(-.7,1.35)); XX,YY=p.X,p.Y; p.b=path('M'+' L'.join(f'{XX(1+(math.e-1)*i/60):.1f} {YY(math.log(1+(math.e-1)*i/60)):.1f}' for i in range(61))+f' L{XX(math.e):.1f} {YY(0):.1f}Z','#f7dfe5','none',0)+p.b
p.f(math.log,.5,3.4).ks(math.e,0,math.e,1).i((1,'1'),(math.e,'e')).l(2.15,.28,'alan 1',0,0,K,14).l(3.4,1.22,'y = ln x',8,4,K,14,'start')
O.sayfa('Belirli İntegral ve Alan','Sınırlar hem u · v’ye hem kalan integrale uygulanır',p.yaz(70,390),[],1,
('ln x’in altı','y = ln x, x ekseni ve x = e doğrusu arasındaki alan kaçtır?',[(It(1,'e')+' ln x dx','alan'),('[x · ln x − x], 1’den e’ye','bulduğumuz integral'),('(e − e) − (0 − 1) = '+chk('1',bi(L(x),1,sp.E)),'birimkare')]),
('Sinüslü',It(0,'π')+' x · sin x dx kaçtır?',[('[−x · cos x], 0’dan π’ye = π','u · v kısmı'),(It(0,'π')+' cos x dx = 0','kalan integral'),(chk('π',bi(x*s(x),0,pi)),'topla')]),
'Önce belirsiz integrali bulup sınırları en sonda yazmak çoğu zaman daha kolaydır.',
'u · v kısmında alt sınırı unutmak. ln 1 = 0 olsa da −x teriminden −(−1) gelir.',
ss((It(0,1)+f' x · e{X_} dx kaçtır?','1',bi(x*ex(x),0,1)),(It(0,'π/2')+' x · cos x dx kaçtır?','{π|2} − 1',bi(x*c(x),0,pi/2)),(It(0,1)+' arctan x dx kaçtır?','{π|4} − {ln 2|2}',bi(aT(x),0,1))))
# ---- test
t=Test2(AD,'<span>u seçimi • Tablo yöntemi •</span><span>Başa dönen integraller • Belirli integral ve alan</span>',61)
bz=lambda m,f,ans,pool,coz: t.q(f'∫ {m} dx aşağıdakilerden hangisine eşittir?',ans+' + C',f,[z+' + C' for z in pool],coz)
bl=lambda a,b,m,f,A_,B_,ans,pool,coz: t.q(f'{It(a,b)} {m} dx integralinin değeri kaçtır?',ans,bi(f,A_,B_),pool,coz)
bz('x · sin x',x*s(x),'sin x − x · cos x',['x · cos x − sin x','sin x + x · cos x','−x · cos x − sin x','{x²|2} · cos x'],'u = x, dv = sin x dx. −x · cos x + ∫ cos x dx = −x · cos x + sin x.')
E3=us('3x'); bz(f'x · e{E3}',x*ex(3*x),f'{{(3x − 1) · e{E3}|9}}',[f'{{(3x + 1) · e{E3}|9}}',f'{{(x − 1) · e{E3}|3}}',f'{{x · e{E3}|3}}',f'(3x − 1) · e{E3}'],f'u = x, v = {{e{E3}|3}}. {{x · e{E3}|3}} − {{e{E3}|9}}.')
bz('ln x',L(x),'x · ln x − x',['{1|x}','x · ln x + x','x · ln x','{(ln x)²|2}'],'u = ln x, dv = dx. x · ln x − ∫ 1 dx.')
bz('x³ · ln x',x**3*L(x),'{x⁴|4} · ln x − {x⁴|16}',['{x⁴|4} · ln x − {x⁴|4}','{x⁴|4} · ln x + {x⁴|16}','{x⁴|4} · ln x','{x³|3} · ln x − {x³|9}'],'u = ln x, v = {x⁴|4}. Kalan integral ∫ {x³|4} dx = {x⁴|16}.')
bl(0,1,f'x · e{us("−x")}',x*ex(-x),0,1,'1 − {2|e}',['{1|e}','1 − {1|e}','{2|e}','1','{2|e} − {1|2}'],f'[−(x + 1) · e{us("−x")}], 0’dan 1’e: −{{2|e}} + 1.')
bl(0,'π','x · cos x',x*c(x),0,pi,'−2',['−π','−1','0','2','π'],'[x · sin x + cos x], 0’dan π’ye: −1 − 1 = −2.')
bl(1,'e','x · ln x',x*L(x),1,sp.E,'{e² + 1|4}',['{e² − 1|4}','{e²|4}','{e² + 1|2}','{e²|2}','{e + 1|4}'],'[{x²|2} · ln x − {x²|4}], 1’den e’ye: {e²|4} + {1|4}.')
bl(0,'π/2','x · sin x',x*s(x),0,pi/2,'1',['0','{1|2}','{π|2}','{π|2} − 1','2'],'[sin x − x · cos x], 0’dan {π|2}’ye: 1 − 0 = 1.')
bl(0,1,f'x² · e{X_}',x**2*ex(x),0,1,'e − 2',['1','e − 1','e','{e|3}','2e − 2'],f'[(x² − 2x + 2) · e{X_}], 0’dan 1’e: e − 2.')
bz('x² · cos x',x**2*c(x),'x² · sin x + 2x · cos x − 2 · sin x',['x² · sin x − 2x · cos x − 2 · sin x','x² · sin x + 2x · cos x + 2 · sin x','{x³|3} · sin x','−x² · sin x + 2x · cos x'],'Tablo: türevler x², 2x, 2; integraller sin x, −cos x, −sin x. İşaretler +, −, +.')
bl(1,'e','{ln x|x²}',L(x)/x**2,1,sp.E,'1 − {2|e}',['{1|e}','1 − {1|e}','{2|e}','1','{1|2}'],'[−{ln x|x} − {1|x}], 1’den e’ye: −{2|e} + 1.')
t.q(f'I = ∫ e{X_} · cos x dx integraline iki kez kısmi integrasyon uygulanınca 2I aşağıdakilerden hangisine eşit olur? (İntegral sabiti yazılmamıştır.)',f'e{X_} · (sin x + cos x)',ex(x)*(s(x)+c(x)),[f'e{X_} · (sin x − cos x)',f'e{X_} · (cos x − sin x)',f'2e{X_} · sin x',f'e{X_} · cos x'],f'I = e{X_} · cos x + ∫ e{X_} · sin x dx = e{X_} · cos x + e{X_} · sin x − I.')
bl(0,1,'arctan x',aT(x),0,1,'{π|4} − {ln 2|2}',['{π|4}','{π|4} − ln 2','{π|4} + {ln 2|2}','{1|2}','{ln 2|2}'],'[x · arctan x − {1|2} · ln(1 + x²)], 0’dan 1’e: {π|4} − {ln 2|2}.')
bl(0,1,'arcsin x',aS(x),0,1,'{π|2} − 1',['{π|4}','1','{π|2}','{π|2} + 1','{1|2}'],'u = arcsin x: [x · arcsin x + √(1 − x²)], 0’dan 1’e: {π|2} − 1.')
t.q(f'f(1) = 5, f(0) = 2 ve {It(0,1)} f(x) dx = 3 olduğuna göre {It(0,1)} x · f′(x) dx kaçtır?','2',2,['−2','0','1','3','8'],'u = x, dv = f′(x) dx. [x · f(x)] − ∫ f(x) dx = 5 − 3 = 2.')
bl(0,1,f'e{us("√x")}',ex(q(x)),0,1,'2',['1','e − 1','e','2e','2e − 2'],f'√x = t, dx = 2t dt. 2 · {It(0,1)} t · e{us("t")} dt = 2 · 1 = 2.')
p=Pl(210,120,(0,3.6),(-.1,1.4)); f1=lambda v:v*math.sin(v)/1.4; XX,YY=p.X,p.Y; p.b=path(f'M{XX(0):.1f} {YY(0):.1f} L'+' L'.join(f'{XX(P_*i/60):.1f} {YY(f1(P_*i/60)):.1f}' for P_ in [math.pi] for i in range(61))+'Z','#f7dfe5','none',0)+p.b; p.f(f1,0,3.1416).i((math.pi,'π')).l(2.6,1.2,'y = x · sin x',10,-4,K,13.5,'start').l(0,0,'O',-11,16,'#444')
t.q('Şekilde y = x · sin x eğrisinin [0, π] aralığındaki parçası verilmiştir.','π',bi(x*s(x),0,pi),['2','{π|2}','π − 1','4','2π'],f'{It(0,"π")} x · sin x dx = [sin x − x · cos x], 0’dan π’ye = π.',p.yaz(40,240),'Boyalı bölgenin alanı kaç birimkaredir?')
bl(1,'e','(ln x)²',L(x)**2,1,sp.E,'e − 2',['1','e − 1','e','2e − 2','{e|3}'],'[x · (ln x)² − 2x · ln x + 2x], 1’den e’ye: (e − 2e + 2e) − 2 = e − 2.')
t.q(f'Hızı v(t) = t · e{us("−t")} m/sn olan bir cisim ilk 2 saniyede kaç metre yol alır?','1 − {3|e²}',bi(x*ex(-x),0,2),['1 − {1|e²}','{3|e²}','1 − {2|e²}','{2|e²}','1'],f'[−(t + 1) · e{us("−t")}], 0’dan 2’ye: −{{3|e²}} + 1.')
t.q(f'n pozitif tam sayı ve I<sub>n</sub> = {It(1,"e")} (ln x){us("n")} dx olsun. I<sub>1</sub> = 1 olduğuna göre I<sub>3</sub> kaçtır?','6 − 2e',bi(L(x)**3,1,sp.E),['e − 2','e − 3','2e − 5','3 − e','{e|4}'],'Kısmi integrasyon: I<sub>n</sub> = e − n · I<sub>n−1</sub>. I<sub>2</sub> = e − 2, I<sub>3</sub> = e − 3(e − 2) = 6 − 2e.')
cikti(O,t,'kismi-integrasyon',AD,G)
