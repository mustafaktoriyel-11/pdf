from mlib import *
AD='Asimptotlar ve Büküm Noktası'; G='Türev'; ex,L=sp.exp,sp.log; lm=lambda f,a,y_='+':sp.limit(f,x,a,y_) if a not in(sp.oo,-sp.oo) else sp.limit(f,x,a); d2=lambda f:sp.solve(sp.diff(f,x,2),x)
O=Ozet(AD,'Düşey asimptot • Yatay asimptot • Eğik asimptot<br>İkinci türev ve büküm noktası • Grafik çizimi')
p=Pl(230,160,(-2.4,6.4),(-5,7)); f=lambda v:(2*v+1)/(v-2); p.f(f,-2.4,1.28).f(f,3.02,6.4).ks(2,-5,2,7,TR).l(2,-4.4,'x = 2',26,4,TR,13.5)
O.sayfa('Düşey Asimptot','Payda 0, pay 0 değilse eğri sonsuza kaçar',ekle(p.yaz(270,460),(310,70,'y = (2x + 1) ÷ (x − 2)',K,15),(310,98,'x, 2’ye sağdan: +∞',D,14),(310,120,'x, 2’ye soldan: −∞',D,14)),['lim f(x) = ±∞ ise x = a düşey asimptot'],1,
('Paydayı incele','f(x) = {x − 2|x² − 4} fonksiyonunun düşey asimptotu nedir?',[('x² − 4 = 0 → x = 2, x = −2','adaylar'),('x = 2: limit {1|4}','pay da 0: delik'),('x = −2','tek düşey asimptot')]),
('Logaritma','f(x) = ln(x − 3) fonksiyonunun düşey asimptotu nedir?',[('x → 3⁺ iken ln → −∞','içi 0’a gider'),('x = 3','asimptot')]),
'Paydası çok küçük olan kesir çok büyür: {1|0,01} = 100, {1|0,001} = 1000.',
'Paydayı 0 yapan her x’i asimptot saymak. Pay da 0 ise önce sadeleştir.',
ss(('f(x) = {x + 1|x² − 1} grafiğinin düşey asimptotu x = k ise k kaçtır?','1',1),('f(x) = {1|x² + 1} grafiğinin kaç düşey asimptotu vardır?','0',0),('f(x) = {3x|x² − 5x + 4} düşey asimptotlarının toplamı kaçtır?','5',5)))
p=Pl(230,150,(-5.4,5.4),(-.6,3)); g=lambda v:2*v*v/(v*v+1.5); p.f(g,-5.4,5.4).ks(-5.4,2,5.4,2,TR).l(4,2,'y = 2',10,-9,TR,13.5)
O.sayfa('Yatay Asimptot','x sonsuza giderken fonksiyon hangi sayıya yaklaşıyor?',ekle(p.yaz(330,490),(310,54,'pay derecesi küçük: y = 0',D,14),(310,80,'dereceler eşit: baş katsayıların oranı',D,14),(310,106,'pay derecesi büyük: yatay yok',D,14)),['lim f(x) = L (x → ±∞) ise y = L yatay asimptot'],1,
('Rasyonel','f(x) = {6x² − 1|2x² + x} grafiğinin yatay asimptotu nedir?',[('dereceler eşit','2 ve 2'),('y = {6|2} = '+chk('3',lm((6*x**2-1)/(2*x**2+x),sp.oo)),'katsayılar')]),
('Üstel','f(x) = {4|1 + e'+us('−x')+'} grafiğinin yatay asimptotları nedir?',[('x → ∞: y = 4','e'+us('−x')+' → 0'),('x → −∞: y = 0','payda sonsuza gider')]),
'Pay ve payda x’in en büyük kuvvetine bölünür. Geriye kalan {1|x}’li terimler 0’a gider.',
'“Grafik asimptotu asla kesmez” demek. {x|x² + 1} grafiği y = 0 asimptotunu x = 0’da keser.',
ss(('f(x) = {5x − 1|2x + 3} yatay asimptotu y = k ise k kaçtır?','{5|2}',R(5,2)),('f(x) = {3x|x² + 1} yatay asimptotu y = k ise k kaçtır?','0',0),('f(x) = 7 + e'+us('x')+' grafiğinin yatay asimptotu y = k ise k kaçtır?','7',7)))
p=Pl(230,170,(-4.6,5.4),(-5,8)); h=lambda v:v+1+1/(v-1)*1.6; p.f(h,-4.6,.72).f(h,1.3,5.4).ks(-4.6,-3.6,5.4,6.4,TR).ks(1,-5,1,8,'#c9a5af').l(3.4,3.4,'y = x + 1',34,8,TR,13)
O.sayfa('Eğik Asimptot','Payın derecesi bir fazlaysa böl, kalanı at',ekle(p.yaz(270,460),(310,76,'bölüm = eğik asimptot',D,14.5),(310,102,'kalan ÷ payda → 0',D,14.5),(310,130,'düşey asimptot ayrıca aranır',TR,14)),['lim (f(x) − (mx + n)) = 0 ise y = mx + n'],1,
('Bölerek','f(x) = {x² + 3x + 5|x + 1} grafiğinin eğik asimptotu nedir?',[('x + 2 + {3|x + 1}','polinom bölmesi'),('y = x + 2','kalan kısım 0’a gider')]),
('Limitle','f(x) = {2x² − x + 1|x − 1} için m ve n nedir?',[('m = lim {f(x)|x} = '+chk('2',lm((2*x**2-x+1)/(x-1)/x,sp.oo)),'eğim'),('n = lim (f(x) − 2x) = '+chk('1',lm((2*x**2-x+1)/(x-1)-2*x,sp.oo)),'sabit'),('y = 2x + 1','sonuç')]),
'x çok büyükken kalanın payı küçük kalır. Eğri ile doğru arasındaki fark gözle görülmez olur.',
'Yalnız baş terimleri bölüp y = x yazmak. Sabit terim ancak bölmeyle ya da limitle bulunur.',
ss(('f(x) = {x² + 1|x} eğik asimptotunun eğimi kaçtır?','1',1),('f(x) = {x² − 2x + 5|x − 3} eğik asimptotu y = x + n ise n kaçtır?','1',lm((x**2-2*x+5)/(x-3)-x,sp.oo)),('f(x) = {3x² + x|x + 2} eğik asimptotu y = 3x + n ise n kaçtır?','−5',lm((3*x**2+x)/(x+2)-3*x,sp.oo))))
p=Pl(250,160,(-.8,3.8),(-1.6,5.4)); u=lambda v:v**3-4.5*v*v+5*v+1.2; p.f(u,-.42,1.5,K,3).f(u,1.5,3.55,A,3).n(1.5,u(1.5),TR).l(1.5,u(1.5),'büküm',-14,24,TR,13.5).l(.95,4,'f″ &lt; 0: ∩',0,0,K,14).l(2.6,0,'f″ &gt; 0: ∪',14,36,A,14)
O.sayfa('Büküm Noktası','Eğriliğin yön değiştirdiği nokta',ekle(p.yaz(230,470),(330,66,'f″ &gt; 0: çukur yukarı bakar',A,14),(330,92,'f″ &lt; 0: çukur aşağı bakar',K,14),(330,118,'büküm: f″ işaret değiştirir',TR,14)),['f″(a) = 0 yetmez; f″ işaret değiştirmeli'],1,
('Bul','f(x) = x³ − 6x² + 5x fonksiyonunun büküm noktası nedir?',[('f″(x) = 6x − 12','iki kez türev al'),('x = 2: − iken + olur','işaret tablosu'),('(2, −6)','f(2) = 8 − 24 + 10')]),
('Aldatıcı sıfır','f(x) = x⁴ fonksiyonunun x = 0’da bükümü var mı?',[('f″(x) = 12x², f″(0) = 0','aday'),('Yok','iki yanda da artı')]),
'f″, eğimin değişme hızıdır. f″ &gt; 0 ise eğim artar ve eğri yukarı doğru kıvrılır.',
'f′ = 0 noktasını büküm sanmak. f′ ekstremum adaylarını, f″ büküm adaylarını verir.',
ss(('f(x) = x³ − 3x² + 4 büküm noktasının ordinatı kaçtır?','2',2),('f(x) = x · e'+us('x')+' büküm noktasının apsisi kaçtır?','−2',d2(x*ex(x))[0]),('f(x) = x⁴ − 6x² kaç büküm noktasına sahiptir?','2',2)))
p=Pl(250,170,(-5.6,5.6),(-4.4,5.6)); w=lambda v:v*v/(v*v-4)
p.f(w,-5.6,-2.28).f(w,-1.8,1.8).f(w,2.28,5.6).ks(-2,-4.4,-2,5.6,TR).ks(2,-4.4,2,5.6,TR).ks(-5.6,1,5.6,1,TR).n(0,0,D)
O.sayfa('Grafik Çizimi','Asimptotlar + türev tablosu = grafik',ekle(p.yaz(250,460),(330,64,'y = x² ÷ (x² − 4)',K,15.5),(330,92,'düşey: x = −2, x = 2',D,14),(330,114,'yatay: y = 1',D,14),(330,140,'(0, 0) yerel maksimum',TR,14)),['1. tanım kümesi','2. kesişimler','3. asimptotlar','4. f′ ve f″'],4,
('Adım adım','y = {x²|x² − 4} için yerel ekstremum nerededir?',[('y′ = {−8x|(x² − 4)²}','bölüm türevi'),('x = 0: + iken − olur','işaret'),('(0, 0) yerel maksimum','sonuç')]),
('Simetri merkezi','y = {2x + 7|x + 3} grafiğinin simetri merkezi nedir?',[('düşey: x = −3','payda 0'),('yatay: y = 2','katsayılar'),('(−3, 2)','asimptotların kesişimi')]),
'Asimptotlar çerçeveyi, f′ iniş çıkışı, f″ kıvrımı verir. Üçü birlikte eğriyi belirler.',
'Düşey asimptotun iki yanını birleştirmek. Eğri orada kopuktur.',
ss(('y = {3x + 1|x − 5} asimptotlarının kesişim noktasının koordinatları toplamı kaçtır?','8',8),('y = {x|x² − 9} grafiğinin toplam kaç asimptotu vardır?','3',3),('y = {x² + 4|x} fonksiyonunun yerel minimum değeri kaçtır?','4',4)))
assert sp.simplify(sp.diff(x**2/(x**2-4),x)+8*x/(x**2-4)**2)==0
t=TestM(AD,'<span>Düşey, yatay ve eğik asimptot •</span><span>İkinci türev • Büküm noktası • Grafik</span>',197); k=t.q
k('f(x) = {x − 3|x² − 9} fonksiyonunun grafiğinin kaç tane düşey asimptotu vardır?','1',1,['0','2','3','4','5'],'x = 3’te sadeleşir (delik), yalnız x = −3.')
k('f(x) = {3x − 2|x + 4} grafiğinin asimptotlarının kesiştiği noktanın koordinatları toplamı kaçtır?','−1',-1,['−7','−4','1','3','7'],'(−4, 3).')
k('f(x) = {8x² − 3x|(2x − 1)²} grafiğinin yatay asimptotu y = k olduğuna göre k kaçtır?','2',lm((8*x**2-3*x)/(2*x-1)**2,sp.oo),['0','1','4','8','{1|2}'],'(2x − 1)² = 4x² − …: {8|4} = 2.')
k('f(x) = {ax + 3|2x − b} grafiğinin asimptotları x = 4 ve y = 5 olduğuna göre a + b kaçtır?','18',18,['9','13','14','20','28'],'b = 8, {a|2} = 5 → a = 10.')
k('f(x) = {x² + 5x + 1|x + 2} grafiğinin eğik asimptotu y = mx + n olduğuna göre m + n kaçtır?','4',1+lm((x**2+5*x+1)/(x+2)-x,sp.oo),['2','3','5','6','7'],'Bölüm x + 3, kalan −5.')
k('f(x) = {2x² + 3|x − 1} grafiğinin eğik asimptotunun eksenlerle oluşturduğu üçgenin alanı kaç birimkaredir?','1',1,['{1|2}','2','4','{3|2}','3'],'y = 2x + 2: {1 · 2|2} = 1.'); assert lm((2*x**2+3)/(x-1)-2*x,sp.oo)==2
k('f(x) = √(x² + 6x) − x fonksiyonunun x → ∞ için yatay asimptotu y = k olduğuna göre k kaçtır?','3',lm(sp.sqrt(x**2+6*x)-x,sp.oo),['0','2','4','6','√6'],'Eşlenikle çarp: 6x ÷ (√(x² + 6x) + x) → 3.')
k('f(x) = {e'+us('x')+'|e'+us('x')+' − 1} grafiğinin düşey ve yatay asimptotlarının toplam sayısı kaçtır?','3',3,['0','1','2','4','5'],'x = 0, y = 1 (x → ∞) ve y = 0 (x → −∞).')
k('f(x) = {x² − x − 6|x² − 9} grafiğindeki deliğin ordinatı kaçtır?','{5|6}',lm((x**2-x-6)/(x**2-9),3),['{1|6}','{2|3}','1','{6|5}','{5|3}'],'{(x − 3)(x + 2)|(x − 3)(x + 3)} → {5|6}.')
k('f(x) = x³ − 9x² + 2x − 1 fonksiyonunun büküm noktasının apsisi kaçtır?','3',d2(x**3-9*x**2+2*x-1)[0],['1','2','4','6','9'],'f″(x) = 6x − 18.')
k('f(x) = x³ − 6x² + 9x + 1 fonksiyonunun büküm noktasının ordinatı kaçtır?','3',3,['1','2','4','5','−3'],'x = 2: 8 − 24 + 18 + 1 = 3.')
k('f(x) = x³ + ax² + bx fonksiyonunun büküm noktası (1, 2) olduğuna göre a · b kaçtır?','−12',-12,['−15','−9','−6','6','12'],'f″(1) = 6 + 2a = 0 → a = −3; 1 − 3 + b = 2 → b = 4.')
k('f(x) = x⁴ − 8x³ + 18x² fonksiyonunun grafiği hangi aralıkta çukuru aşağı bakacak biçimdedir? Bu aralığın uzunluğu kaçtır?','2',2,['1','3','4','6','8'],'f″ = 12(x − 1)(x − 3): (1, 3) aralığı.') 
k('f(x) = x · e'+us('−x')+' fonksiyonunun büküm noktasının apsisi kaçtır?','2',d2(x*ex(-x))[0],['−2','−1','0','1','e'],'f″(x) = (x − 2) · e'+us('−x')+'.')
k('f(x) = ln(x² + 1) fonksiyonunun büküm noktaları arasındaki uzaklık kaçtır?','2',2,['1','√2','2√2','4','ln 2'],'f″ = {2(1 − x²)|(x² + 1)²}: x = ±1, ordinatlar eşit.')
p=Pl(210,130,(-3.6,4.6),(-1.6,2.6),ad=('x','')); v_=lambda z:.11*(z+2)*(z-1)**2*(3-z)*.9; p.f(v_,-2.55,3.42).i((-2,''),(1,'1'),(3,'')).l(-2,0,'−2',14,18,'#444',12.5).l(3,0,'3',-9,18,'#444',12.5).l(2.3,1.6,'y = f″(x)',0,0,K,13.5)
k('Şekilde f fonksiyonunun ikinci türevinin grafiği verilmiştir.','2',2,['0','1','3','4','5'],'f″, x = −2 ve x = 3’te işaret değiştirir; x = 1’de teğet kalır, işaret değişmez.',p.yaz(0,225),'f’nin kaç tane büküm noktası vardır?')
t.qs('f′(2) = 0 ve f″(2) = 5 olduğuna göre f’nin grafiği için aşağıdakilerden hangisi doğrudur?','x = 2’de yerel minimum vardır.',['x = 2’de yerel maksimum vardır.','x = 2’de büküm noktası vardır.','x = 2’de düşey asimptot vardır.','x = 2’de f azalandır.'],'Eğim 0 ve çukur yukarı bakıyor.')
k('Bir ilacın kandaki derişimi t saat sonra C(t) = {20t|t² + 4} mg/L’dir. Derişim en çok kaç mg/L olur?','5',5,['2','4','8','10','20'],'C′ = 0 → t = 2, C(2) = {40|8} = 5. Yatay asimptot y = 0: ilaç zamanla biter.')
k('Bir gölde t yıl sonraki balık sayısı N(t) = {1000|1 + 9e'+us('−t')+'} ile veriliyor. Uzun yıllar sonra balık sayısı hangi değere yaklaşır?','1000',1000,['100','500','900','1100','9000'],'e'+us('−t')+' → 0, yatay asimptot 1000.')
k('Bir üretimde x ürünün birim maliyeti M(x) = {12x + 600|x} TL’dir. Üretim çok artınca birim maliyet kaç TL’ye yaklaşır?','12',12,['0','50','60','600','612'],'M(x) = 12 + {600|x}, yatay asimptot 12.')
cikti(O,t,'asimptotlar-ve-bukum-noktasi',AD,G)
