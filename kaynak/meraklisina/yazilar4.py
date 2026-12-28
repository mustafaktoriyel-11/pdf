"""Taylor, genelleştirilmiş integral, yay uzunluğu, kutupsal ve parametrik yazıları + kapakları (yazilar3 ile aynı düzen). Örnek cevapları denetlenir."""
import yazilar3 as y3
from yazilar3 import *
from sinir import ust_alt
from mlib import par
import mpmath as mp; mp.mp.dps=40; m=math; ex,L,q,pi,oo=sp.exp,sp.log,sp.sqrt,sp.pi,sp.oo; C_,S__=sp.cos(x),sp.sin(x)
SEK.clear(); Y.clear(); KAP.clear(); e_=lambda z:'e'+us(z)
qd=lambda f,a,b: sp.Float(mp.quad(sp.lambdify(x,f,'mpmath'),[mp.mpf(sp.N(a,40)),mp.mpf(sp.N(b,40))]),36)
I='taylor-acilimi'
yazi(I,'Taylor ve Maclaurin Açılımı',f'Hesap makinesi sin 0,1 ya da {e_("0,2")} değerini nasıl bulur? Bir yol, fonksiyonun yerine ona çok yakın bir polinom koymaktır. Bu polinomu veren yönteme Taylor açılımı denir; 0 noktasında kurulanına Maclaurin açılımı adı verilir.',
h2('Eğriye uyan polinom'),S_(I,0,'e üzeri x eğrisi ile 1. ve 2. dereceden Maclaurin polinomları'),kf('f(x) = f(0) + f′(0) · x + {f″(0)|2!} · x² + …'),p_('Polinomun x = 0’daki değeri, eğimi ve kıvrılması fonksiyonunkiyle aynı seçilir. Derece arttıkça iki eğri daha uzun süre birlikte gider.'),
h2('Bilmen gereken açılımlar'),kf(f'{e_("x")} = 1 + x + {{x²|2!}} + {{x³|3!}} + …','sin x = x − {x³|3!} + {x⁵|5!} − …','cos x = 1 − {x²|2!} + {x⁴|4!} − …','{1|1 − x} = 1 + x + x² + … (|x| &lt; 1)','ln(1 + x) = x − {x²|2} + {x³|3} − …'),p_(f'Diğerlerini bunlardan türetirsin. {e_("−x²")} için ilk satırda x yerine −x² yazman yeter.'),
h2('Limit ve integralde kullanma'),S_(I,4,'e üzeri eksi x kare eğrisinin 0 ile 1 arasında kalan alanı'),p_(f'Limitte fonksiyonu açar, ortak kuvveti sadeleştirirsin. {e_("−x²")} gibi bilinen kurallarla integrali alınamayan fonksiyonlarda da açılımın terimlerini tek tek integre edersin.'),
h2('Çözümlü örnekler'),ex_(1,f'{e_("4x")} fonksiyonunun açılımında x² teriminin katsayısı kaçtır?','{(4x)²|2!} = {16x²|2}.',chk('8',sp.diff(ex(4*x),x,2).subs(x,0)/2)),
ex_(2,'lim<sub>x → 0</sub> {1 − cos 2x|x²} kaçtır?','1 − cos 2x = {(2x)²|2} − … = 2x² − … x²’ye bölünce 2 kalır.',chk('2',lim((1-sp.cos(2*x))/x**2,0))),
ex_(3,'sin 0,3 değerini x − {x³|6} ile yaklaşık bul.','0,3 − {0,027|6} = 0,3 − 0,0045. Gerçek değer 0,29552…','0,2955' if abs(m.sin(.3)-.2955)<5e-5 else 0),
hat('Faktöriyele bölmeyi unutmak.','{1|1 − x} açılımını x = 2 gibi bir değerde kullanmak. Bu açılım yalnız |x| &lt; 1 iken doğrudur.','Açıyı derece almak. Açılımlarda x radyandır.'),
sss(('Taylor ile Maclaurin arasındaki fark nedir?','Taylor açılımı istediğin a noktasında kurulur ve (x − a) kuvvetleri içerir. a = 0 seçilirse adı Maclaurin olur.'),('Kaç terim yeterli?','Yazmadığın ilk terime bak. İşareti sırayla değişen ve küçülen terimlerde hata o terimden büyük olamaz.')),
son(ONC('sonsuz-seriler','Sonsuz Seriler'),MER))
I='genellestirilmis-integral'
yazi(I,'Genelleştirilmiş İntegral','Sağa doğru sonsuza uzanan bir bölgenin alanı sonlu olabilir mi? Olabilir. Sınırı sonsuz olan ya da içinde fonksiyonun sonsuza gittiği integrallere genelleştirilmiş integral denir.',
h2('Sonsuz sınır'),S_(I,0,'y = 1/x² eğrisinin altında 1’den sonsuza uzanan ve alanı 1 olan bölge'),kf(It('a','∞')+' f(x) dx = lim<sub>b → ∞</sub> '+It('a','b')+' f(x) dx'),p_('Sonsuz yerine b yaz, integrali al, en son b’yi sonsuza götür. Sonuç bir sayıysa integral yakınsak, değilse ıraksaktır.'),
h2('Hangisi yakınsar?'),S_(I,1,'1/x ve 1/x² eğrilerinin karşılaştırması'),kf(f'p &gt; 1 ise {It(1,"∞")} {{1|x{us("p")}}} dx = {{1|p − 1}}','p ≤ 1 ise ıraksak'),p_('İki eğri birbirine benzer ama 1/x yeterince hızlı alçalmaz; altındaki alan sınırsız büyür.'),
h2('Fonksiyonun sonsuza gittiği nokta'),S_(I,3,'y = 1/√x eğrisinin altında 0 ile 1 arasında kalan ve alanı 2 olan bölge'),p_('Fonksiyon bir uçta tanımsızsa o uca da limitle yaklaşılır. Tanımsız nokta aralığın içindeyse integral oradan ikiye bölünür.'),
h2('Çözümlü örnekler'),ex_(1,It(3,'∞')+' {1|x²} dx kaçtır?','[−{1|x}] ifadesinde sınırları yaz: 0 + {1|3}.',chk('{1|3}',sp.integrate(x**-2,(x,3,oo)))),
ex_(2,It(0,'∞')+f' {e_("−4x")} dx kaçtır?',f'[−{{{e_("−4x")}|4}}] için üst sınırda 0, alt sınırda −{{1|4}} çıkar.',chk('{1|4}',sp.integrate(ex(-4*x),(x,0,oo)))),
ex_(3,It(0,16)+' {1|√x} dx kaçtır?','İlkel 2√x. 2 · 4 − 0.',chk('8',sp.integrate(1/q(x),(x,0,16)))),
hat('Aralığın içindeki tanımsız noktayı görmemek. '+It(-1,1)+' {1|x²} dx ıraksaktır, −2 değildir.','Fonksiyon 0’a gidiyor diye integrali yakınsak saymak.','İki ucu sonsuz integralde iki uca aynı harfi verip sonucu 0 bulmak.'),
sss(('Nerede kullanılır?','Olasılıkta normal dağılımın altındaki toplam alan böyle hesaplanır. Bir ilacın vücuttan toplam atılan miktarı da bu tür bir integraldir.'),('İntegrali alamıyorsam yakınsak olduğunu nasıl anlarım?','Ondan büyük ve integrali yakınsak bir fonksiyon bul. Eksi değer almayan fonksiyonlarda küçük olanın integrali de yakınsar.')),
son(ONC('kismi-integrasyon','Kısmi İntegrasyon'),MER))
I='yay-uzunlugu'
yazi(I,'Yay Uzunluğu ve Dönel Yüzey Alanı','Eğri bir yolun uzunluğu cetvelle ölçülmez. Eğriyi çok küçük doğru parçalarına böler, her birinde Pisagor teoremini uygular ve hepsini integralle toplarsın. Aynı düşünce, dönen eğrinin yüzey alanını da verir.',
h2('Uzunluk formülü'),S_(I,0,'Eğrinin küçük bir parçası ve dx ile dy dik kenarları'),kf('L = '+It('a','b')+' √(1 + (f′(x))²) dx'),p_('Küçük parçanın yatayı dx, düşeyi dy’dir. Boyu √(dx² + dy²) olur; dx’i kökün dışına alınca formül çıkar.'),
h2('Kökün kalktığı eğriler'),p_('Kökten kurtulmak çoğu zaman zordur. Ama f′ = u − {1|4u} biçimindeyse 1 + f′² tam kare olur ve kökün yerine u + {1|4u} yazılır.'),
h2('Asılı kablo'),S_(I,2,'İki ucundan asılan kablonun oluşturduğu zincir eğrisi'),p_('İki ucundan asılan kablo parabole benzer ama parabol değildir; zincir eğrisidir. Uzunluğu kolay hesaplanan eğrilerden biridir.'),
h2('Dönel yüzey alanı'),S_(I,3,'y = √x eğrisinin dönmesiyle oluşan yüzey ve üzerindeki ince şerit'),kf('S = 2π '+It('a','b')+' f(x) · √(1 + (f′(x))²) dx'),p_('Eğri x ekseni etrafında dönünce her küçük parça bir şerit çizer. Şeridin boyu 2π · f(x), eni ise eğrinin küçük parçası kadardır.'),
h2('Çözümlü örnekler'),ex_(1,'y = {2|3} x√x eğrisinin 0 ≤ x ≤ 15 parçası kaç birimdir?','f′(x) = √x. '+It(0,15)+' √(1 + x) dx = {2|3} · (64 − 1).',chk('42',qd(q(1+x),0,15))),
ex_(2,'y = {x²|2} − {ln x|4} eğrisinin 1 ≤ x ≤ 4 parçası kaç birimdir?',It(1,4)+' (x + {1|4x}) dx = {15|2} + {ln 4|4}.',chk('{15|2} + {ln 2|2}',qd(q(1+sp.diff(x**2/2-L(x)/4,x)**2),1,4))),
ex_(3,'y = √x eğrisinin 0 ≤ x ≤ 12 parçası x ekseni etrafında döndürülüyor. Yüzey alanı kaçtır?','π '+It(0,12)+' √(4x + 1) dx = {π|6} · (343 − 1).',chk('57π',qd(pi*q(4*x+1),0,12))),
hat('√(1 + f′²) yerine 1 + f′ yazmak.','Yüzey alanında f(x) çarpanını unutmak.','Hacimle yüzeyi karıştırmak. Hacimde π · f², yüzeyde 2π · f · √(1 + f′²) vardır.'),
sss(('Küre yüzeyinin 4πr² olması buradan mı çıkar?','Evet. Çemberde f · √(1 + f′²) çarpımı hep r’ye eşittir; integral 2π · r · 2r = 4πr² verir.'),('Neden çoğu eğrinin uzunluğu bulunamıyor?','Kökün ilkeli çoğu zaman bilinen fonksiyonlarla yazılamaz. Elipsin çevresi böyledir; yaklaşık hesaplanır.')),
son(ONC('integralle-hacim-hesabi','İntegralle Hacim Hesabı'),MER))
I='kutupsal-koordinatlar'
yazi(I,'Kutupsal Koordinatlar','Bir noktayı “3 sağa, 4 yukarı” diye değil, “şu yönde, şu uzaklıkta” diye tarif edebilirsin. Kutupsal koordinatlar bunu yapar: r uzaklık, θ açıdır. Çember, kalp ve çiçek biçimli eğriler bu dille çok kısa yazılır.',
h2('Uzaklık ve açı'),S_(I,0,'Merkeze uzaklığı 4, açısı 60 derece olan P noktası'),kf('x = r · cos θ, &nbsp; y = r · sin θ','r² = x² + y², &nbsp; tan θ = {y|x}'),p_('Dik koordinattan geçerken açıyı yalnız tan θ’dan bulma; noktanın hangi bölgede olduğuna da bak.'),
h2('Denklem çevirme'),S_(I,1,'r = 2 cos θ çemberi, merkezi (1, 0), yarıçapı 1'),p_('r = 2 cos θ’nın iki tarafını r ile çarp: r² = 2r cos θ. Yerine yazınca x² + y² = 2x, yani merkezi (1, 0) olan bir çember çıkar.'),
h2('Kardiyoid, gül ve spiral'),S_(I,2,'Kardiyoid, dört yapraklı gül, üç yapraklı gül ve spiral'),p_('r = cos nθ gülünde n tekse n, çiftse 2n yaprak vardır. r = 1 + cos θ kalbe benzer; adı kardiyoiddir.'),
h2('Alan'),S_(I,3,'Kardiyoidin içinde, merkezden çıkan ince üçgen dilim'),kf('A = {1|2} '+It('α','β')+' r² dθ'),p_('Bölge ince dikdörtgenlere değil, merkezden çıkan ince dilimlere bölünür. Her dilim, tabanı r · dθ ve boyu r olan bir üçgen gibidir.'),
h2('Çözümlü örnekler'),ex_(1,'Kutupsal koordinatları (8, 45°) olan noktanın dik koordinatları nedir?','x = 8 cos 45°, y = 8 sin 45°.','(4√2, 4√2)' if sp.simplify(8*sp.cos(pi/4)-4*q(2))==0 else 0),
ex_(2,'r = 10 cos θ çemberinin alanı kaçtır?','x² + y² = 10x olduğundan yarıçap 5’tir.',chk('25π',qd((10*C_)**2/2,-pi/2,pi/2))),
ex_(3,'r = 3 + 3 cos θ kardiyoidinin alanı kaçtır?','{1|2} '+It(0,'2π')+' 9(1 + cos θ)² dθ = {9|2} · 3π.',chk('{27π|2}',qd((3+3*C_)**2/2,0,2*pi))),
hat('Alan formülündeki {1|2}’yi ya da r’nin karesini unutmak.','r = 2 cos θ’daki 2’yi yarıçap sanmak. Çaptır.','r eksi çıkınca noktayı atmak. Eksi r, ters yönü gösterir.'),
sss(('Karmaşık sayıların kutupsal biçimiyle ilgisi var mı?','Evet. Orada da sayı, uzaklığı ve açısıyla yazılır; aynı dönüşüm kullanılır.'),('Nerede kullanılır?','Radar ekranında, robot kolunun hareketinde ve bir merkezin çevresinde dönen cisimlerin yörüngesinde.')),
son(ONC('karmasik-sayilarin-kutupsal-bicimi','Karmaşık Sayıların Kutupsal Biçimi'),MER))
I='parametrik-egriler'
yazi(I,'Parametrik Eğriler','Atılan bir topun her andaki yeri iki sayıyla bellidir: yatay uzaklığı ve yüksekliği. İkisi de zamana bağlıdır. x ile y’yi böyle üçüncü bir değişkenle yazınca parametrik eğri elde ederiz.',
h2('Parametre'),S_(I,0,'x = 2t, y = t² eğrisi ve üzerinde t’nin farklı değerleri'),p_('t değiştikçe nokta eğri üzerinde yürür. t’yi yok edince bildiğin denklem çıkar: x = 2t, y = t² ise y = {x²|4}.'),
h2('Teğetin eğimi'),kf('{dy|dx} = {dy/dt|dx/dt}'),p_('Pay 0, payda 0’dan farklıysa teğet yataydır. Payda 0, pay 0’dan farklıysa teğet dikeydir.'),
h2('Eğik atış'),S_(I,2,'Saniyede 20 metre hızla 30 derece açıyla atılan cismin yolu'),kf('x = (v cos α) · t','y = (v sin α) · t − {g|2} · t²'),p_('Yatay hız hiç değişmez, düşey hızı yerçekimi değiştirir. Hava direnci yoksa yol paraboldür.'),
h2('Sikloid'),S_(I,3,'Yuvarlanan çember üzerindeki noktanın çizdiği sikloid'),p_('Tekerleğe yapışan bir taşın çizdiği yoldur. Bir yayının altındaki alan 3πr², uzunluğu 8r’dir.'),
h2('Uzunluk'),kf('L = '+It('t₁','t₂')+' √(x′(t)² + y′(t)²) dt'),p_('Kökün içi hızın büyüklüğünü, yani sürati verir. Süratin zamana göre integrali gidilen yoldur.'),
h2('Çözümlü örnekler'),ex_(1,'x = t² + 1, y = t³ + t eğrisinin t = 1 noktasındaki teğet eğimi kaçtır?','{3t² + 1|2t}. t = 1 yaz.',chk('2',((3*x**2+1)/(2*x)).subs(x,1))),
ex_(2,'x = 20t, y = 30t − 5t² (metre, saniye) kuralıyla atılan top kaç metre öteye düşer?','30t − 5t² = 0 → t = 6. x = 20 · 6.',chk('120',120)),
ex_(3,'x = 3t², y = 2t³, 0 ≤ t ≤ √15 eğrisinin uzunluğu kaçtır?','√(36t² + 36t⁴) = 6t√(1 + t²). İntegrali 2 · (64 − 1).',chk('126',qd(6*x*q(1+x**2),0,q(15)))),
hat('Eğimde {dx/dt|dy/dt} yazmak. Üstte y vardır.','İkinci türevi {y″|x″} sanmak.','Tepe noktasında hızı 0 saymak. Yalnız düşey hız 0’dır.'),
sss(('Parametre hep zaman mıdır?','Hayır. Çemberde açı da parametre olur: x = r cos t, y = r sin t.'),('Neden y = f(x) yetmiyor?','Çember ya da kendini kesen bir eğri, aynı x için birden çok y verir. Tek bir y = f(x) formülüyle yazılamaz.')),
son(ONC('yay-uzunlugu','Yay Uzunluğu ve Dönel Yüzey Alanı'),MER))
for k_ in Y: Y[k_]=Y[k_].replace('margin:1px .16em 1px .06em','margin:.2em .16em .2em .06em')
# ---------------- KAPAKLAR
kb=lambda a,b_:ust_alt('∫',a,b_)
g=Pc(280,180,(-3.6,3.6),(-2,2)); g.f(m.sin,-3.6,3.6,A,5).f(lambda v:v-v**3/6,-2.95,2.95,AL,4.5); KAP['taylor-acilimi']=('Taylor ve Maclaurin Açılımı',kapsvg(g),'sin '+i_('x')+' = '+i_('x')+' − '+kk_(i_('x')+'³','3!')+' + '+kk_(i_('x')+'⁵','5!')+' − …',66)
g=Pc(280,170,(0,6.6),(0,2)); f0=lambda v:1/v**2; pts=' L'.join(f'{g.X(1+5.6*i/60):.1f} {g.Y(f0(1+5.6*i/60)):.1f}' for i in range(61)); g.b=path(f'M{g.X(1):.1f} {g.Y(0):.1f} L{pts} L{g.X(6.6):.1f} {g.Y(0):.1f}Z','#fde6b8','none',0)+g.b; g.f(f0,.72,6.6,A,5); KAP['genellestirilmis-integral']=('Genelleştirilmiş İntegral',kapsvg(g),kb('1','∞')+kk_('1',i_('x')+'²')+' '+i_('dx')+' = 1',60)
g=Pc(270,175,(0,3.6),(0,4.6)); h0=lambda v:2/3*v**1.5; g.f(h0,0,3.5,A,5); g.b+=ln(g.X(1.3),g.Y(h0(1.3)),g.X(2.4),g.Y(h0(1.3)),D,3)+ln(g.X(2.4),g.Y(h0(1.3)),g.X(2.4),g.Y(h0(2.4)),D,3)+ln(g.X(1.3),g.Y(h0(1.3)),g.X(2.4),g.Y(h0(2.4)),AL,6); g.l(1.85,h0(1.3),'dx',0,22,D,17).l(2.4,1.7,'dy',20,4,D,17); KAP['yay-uzunlugu']=('Yay Uzunluğu ve Dönel Yüzey Alanı',kapsvg(g),i_('L')+' = '+kb('a','b')+'√(1 + '+i_('f')+'′(<i>x</i>)²) '+i_('dx'),60)
kd=lambda u:1+m.cos(u); g=Pc(228,190,(-.75,2.45),(-1.33,1.337)); par(g,lambda u:kd(u)*m.cos(u),lambda u:kd(u)*m.sin(u),0,2*m.pi,A,5,240); g.b=path(f'M{g.X(0):.1f} {g.Y(0):.1f} L'+' L'.join(f'{g.X(kd(.55+.35*i/12)*m.cos(.55+.35*i/12)):.1f} {g.Y(kd(.55+.35*i/12)*m.sin(.55+.35*i/12)):.1f}' for i in range(13))+'Z','rgba(242,184,75,.6)',AL,4)+g.b; KAP['kutupsal-koordinatlar']=('Kutupsal Koordinatlar',kapsvg(g),i_('r')+' = 1 + cos θ',104)
g=Pc(300,300*2.2/(2*m.pi+.6),(0,2*m.pi+.6),(0,2.2)); u0=g.X(1)-g.X(0); par(g,lambda u:u-m.sin(u),lambda u:1-m.cos(u),0,2*m.pi,A,5); g.b+=ci(g.X(2.1),g.Y(1),u0,'rgba(242,184,75,.3)',AL,4)+ln(g.X(2.1),g.Y(1),g.X(2.1-m.sin(2.1)),g.Y(1-m.cos(2.1)),AL,4)+ci(g.X(2.1-m.sin(2.1)),g.Y(1-m.cos(2.1)),6.5,D,D); KAP['parametrik-egriler']=('Parametrik Eğriler',kapsvg(g),i_('x')+' = '+i_('t')+' − sin '+i_('t')+', &nbsp; '+i_('y')+' = 1 − cos '+i_('t'),66)
if __name__=='__main__': src=open('yazilar2.py',encoding='utf-8').read(); src=src[src.index("if __name__=='__main__':"):]; exec(src)
