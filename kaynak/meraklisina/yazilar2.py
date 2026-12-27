"""Türev, İntegral, Doğrusal Cebir ve Seriler yazıları + kapakları. Çıktı: blogger/yazilar/meraklisina-<id>.html, gorsel/meraklisina-<id>*.  Örnek cevapları sympy ile denetlenir."""
from mlib import *
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))+'/'
W='https://www.mustafaktoriyel.com'; PD='https://pdf.mustafaktoriyel.com/'
ex,L,s,c,tn,q,aT,aS=sp.exp,sp.log,sp.sin,sp.cos,sp.tan,sp.sqrt,sp.atan,sp.asin; pi=sp.pi; oo=sp.oo; X_=us('x')
FR='<span style="display:inline-block;vertical-align:middle;text-align:center;line-height:1.25;font-size:.88em;margin:0 2px"><span style="display:block;border-bottom:1.5px solid currentColor;padding:0 3px">%s</span><span style="display:block;padding:0 3px">%s</span></span>'
def kes(z):
    z=re.sub(r'\b(arcsin|arccos|arctan|sin|cos|tan|cot|ln|det)([²³⁴]?) (?=[\w{(])',r'\1\2&nbsp;',z)
    return re.sub(r'((?:(?:arcsin|arccos|arctan|sin|cos|tan|cot|ln)[²³]?&nbsp;|−)?)\{([^{}|]+)\|([^{}|]+)\}([.,;)]?)',lambda m:'<span style="white-space:nowrap">'+m[1]+FR%(m[2],m[3])+m[4]+'</span>',z)
kf=lambda *l:'<div style="background:var(--mavi-z,#fcf1f3);border-radius:12px;padding:10px 14px;margin:1em 0;text-align:center;font-weight:700;line-height:2.5">'+'<br />'.join(kes(z) for z in l)+'</div>'
p_=lambda z:'<p>'+kes(z)+'</p>'; h2=lambda z:f'\n<h2>{z}</h2>'; ul=lambda *l:'<ul>'+''.join(f'<li>{kes(z)}</li>' for z in l)+'</ul>'
def ex_(n_,soru_,coz_,son): return f'\n<h3>Örnek {n_}</h3>\n'+p_('<strong>Soru:</strong> '+soru_)+p_('<strong>Çözüm:</strong> '+coz_)+p_('<strong>Sonuç:</strong> '+son)
ss_=lambda a,b:f'\n<h3>{a}</h3>\n'+p_(b)
SEK=[]; Y={}; KAP={}
def S_(idd,i,alt,crop=None):      # özetin i. şekli
    v=re.findall(r'<div class="sekil">(<svg.*?</svg>)',open(idd+'-konu-ozeti.html',encoding='utf-8').read(),re.S)[i]
    vb=crop or tuple(float(z) for z in re.search(r'viewBox="([^"]+)"',v)[1].split()); ic=re.search(r'<svg[^>]*>(.*)</svg>',v,re.S)[1]; ic=re.sub(r'<text[^>]*>ortalama 1/2</text>','',ic)
    w=min(vb[2]*1.15,560); ad=f'meraklisina-{idd}-{i+1}'; SEK.append((ad,f'<svg viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" width="{w:.0f}" height="{w*vb[3]/vb[2]:.0f}" xmlns="http://www.w3.org/2000/svg">{ic}</svg>'))
    W_,H_=round(w)+32,round(w*vb[3]/vb[2])+24
    return f'<p style="text-align:center"><img src="{PD}gorsel/{ad}.png" alt="{alt}" width="{W_*3}" height="{H_*3}" loading="lazy" style="width:100%;max-width:{W_}px;height:auto;border-radius:12px" /></p>'
def yazi(idd,ad,giris,*bl): 
    a,e_=f'{PD}k/meraklisina-{idd}-konu-ozeti/',''
    Y[idd]='\n'.join([f'<p style="text-align:center"><a href="{a}"><img src="{PD}gorsel/meraklisina-{idd}.jpg" alt="{ad} konu özeti ve 20 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>',p_(giris),f'<div class="mf-pdf" data-pdf="meraklisina-{idd}-konu-ozeti"></div>\n<div class="mf-pdf" data-pdf="meraklisina-{idd}-test"></div>',*bl])
def son(*l): return p_(' '.join(l))
A_=lambda slug,ad:f'<a href="{W}/2026/12/{slug}.html">{ad}</a>'; MER=f'Diğer konular için <a href="{W}/p/meraklisina.html">Meraklısına Matematik</a> sayfasına bakabilirsin.'
AYT=f'<a href="{W}/2026/11/turev-konu-ozeti-90-yeni-nesil-soru.html">Türev</a>'; TRG=f'<a href="{W}/2026/10/trigonometri-konu-ozeti-90-yeni-nesil.html">Trigonometri</a>'
SLUG=dict(trig='trigonometrik-fonksiyonlarin-turevi',ustel='ustel-ve-logaritmik-turev',ters='ters-trigonometrik-turev',kapali='kapali-fonksiyonun-turevi',lh='lhospital-kurali',kismi='kismi-integrasyon',basit='basit-kesirlere-ayirma',trint='trigonometrik-integraller',mat='matrisler',det='determinant',sis='dogrusal-denklem-sistemleri',seri='sonsuz-seriler')
# ================== TÜREV
I='trigonometrik-fonksiyonlarin-turevi'
yazi(I,'Trigonometrik Fonksiyonların Türevi','sin x’in türevi cos x, cos x’in türevi −sin x’tir. tan x ve cot x’in türevleri bu ikisinden bölüm kuralıyla çıkar. Açının radyan olduğunu unutma; bu kurallar derece ile çalışmaz.',
h2('sin x ve cos x’in türevi'),kf('(sin x)′ = cos x','(cos x)′ = −sin x'),S_(I,0,'Üstte sin x grafiği ve teğetleri, altta bu eğimlerden oluşan cos x grafiği',(26,0,531,224)),p_('Üstteki eğri sin x’tir. Her noktadaki eğimini alttaki grafiğe işaretlersen cos x çıkar: tepe ve çukurda eğim 0, eksenden geçerken 1 ya da −1.'),
h2('Zincir kuralı'),kf('(sin u)′ = u′ · cos u','(cos u)′ = −u′ · sin u'),p_('Önce dıştaki fonksiyonun türevini al, sonra içtekinin türeviyle çarp. <strong>sin² x</strong> ile <strong>sin x²</strong> farklıdır: ilkinin türevi 2 · sin x · cos x, ikincisinin türevi 2x · cos x² olur.'),
h2('tan x ve cot x’in türevi'),kf('(tan x)′ = 1 + tan² x = {1|cos² x}','(cot x)′ = −(1 + cot² x) = −{1|sin² x}'),p_('tan x = {sin x|cos x} yazıp bölüm kuralını uygula. Pay cos² x + sin² x = 1 olur, geriye {1|cos² x} kalır.'),
h2('Çözümlü örnekler'),ex_(1,'f(x) = x² · cos x ise f′(π) kaçtır?','f′(x) = 2x · cos x − x² · sin x. x = π yazınca 2π · (−1) − 0 kalır.',chk('−2π',d(x**2*c(x),pi))),
ex_(2,'f(x) = sin² 3x ise f′({π|12}) kaçtır?','f′(x) = 2 · sin 3x · 3 · cos 3x = 3 · sin 6x. x = {π|12} için 3 · sin {π|2} bulunur.',chk('3',d(s(3*x)**2,pi/12))),
ex_(3,'f(x) = 2 sin x + cos 2x fonksiyonunun [0, {π|2}] aralığındaki en büyük değeri kaçtır?','f′(x) = 2 cos x − 2 sin 2x = 2 cos x · (1 − 2 sin x) = 0. Buradan x = {π|2} ya da x = {π|6}. f(0) = 1, f({π|6}) = {3|2}, f({π|2}) = 1.',chk('{3|2}',(2*s(x)+c(2*x)).subs(x,pi/6))),
S_(I,3,'y = x + 2 cos x eğrisinin tepe noktasında yatay teğet'),p_('Tepe noktasında teğet yataydır. Bu yüzden en büyük değer ararken önce f′(x) = 0 çözülür, sonra uç noktalara da bakılır.'),
h2('Sık yapılan hatalar'),ul('cos x’in türevindeki <strong>eksiyi</strong> unutmak.','sin 3x’in türevinde 3 çarpanını yazmamak.','En büyük değeri ararken uç noktaları hesaba katmamak.'),
h2('Sık sorulan sorular'),ss_('Neden radyan kullanılıyor?','sin h ÷ h oranı, h sıfıra giderken yalnız radyanda 1’e yaklaşır. Derece kullanılsaydı her türevde {π|180} çarpanı taşımak gerekirdi.'),ss_('sin x’in 50. türevi nasıl bulunur?','Türevler dörtte bir tekrarlar: cos x, −sin x, −cos x, sin x. 50’nin 4 ile bölümünden kalan 2 olduğundan 50. türev −sin x’tir.'),
son(f'Türevin temellerini hatırlamak için {AYT} yazısına bakabilirsin. Sıradaki konu: {A_(SLUG["ustel"],"Üstel ve Logaritmik Fonksiyonların Türevi")}.',MER))
I='ustel-ve-logaritmik-fonksiyonlarin-turevi'
yazi(I,'Üstel ve Logaritmik Fonksiyonların Türevi',f'e{X_} kendi türevidir; ln x’in türevi {{1|x}}’tir. Bu iki kural ve zincir kuralı, üstel ve logaritmik bütün fonksiyonlara yeter. Taban e değilse yanına bir ln çarpanı gelir.',
h2(f'e üzeri x ve a üzeri x'),kf(f'(e{X_})′ = e{X_}',f'(a{X_})′ = a{X_} · ln a'),S_(I,0,'y = e üzeri x eğrisi; x = 0’da eğim 1, x = 1’de eğim e',(0,0,410,194)),p_('Eğrinin her noktasındaki eğim, o noktanın yüksekliğine eşittir: x = 0’da ikisi de 1, x = 1’de ikisi de e.'),
h2('Üsteki fonksiyon'),kf(f'(e{us("u")})′ = u′ · e{us("u")}'),p_(f'Üs aynen kalır, üssün türevi çarpan olur. Örneğin (e{us("3x")})′ = 3 · e{us("3x")}.'),
h2('Logaritmanın türevi'),kf('(ln x)′ = {1|x}','(ln u)′ = {u′|u}','(log<sub>a</sub> x)′ = {1|x · ln a}'),p_('ln 5x’in türevi {1|5x} değil {1|x}’tir, çünkü ln 5x = ln 5 + ln x’tir ve ln 5 sabittir.'),
h2('Logaritmik türev'),p_(f'x{X_} gibi hem tabanı hem üssü değişken olan fonksiyonlarda önce iki tarafın ln’i alınır: ln y = x · ln x. Türev alınca {{y′|y}} = ln x + 1, yani <strong>y′ = x{X_} · (ln x + 1)</strong> bulunur.'),
h2('Çözümlü örnekler'),ex_(1,f'f(x) = (x² + 1) · e{X_} ise f′(1) kaçtır?',f'f′(x) = 2x · e{X_} + (x² + 1) · e{X_} = (x + 1)² · e{X_}. x = 1 için 4 · e.',chk('4e',d((x**2+1)*ex(x),1))),
ex_(2,'f(x) = ln(x³ + 2x) ise f′(1) kaçtır?','f′(x) = {3x² + 2|x³ + 2x}. x = 1 yaz.',chk('{5|3}',d(L(x**3+2*x),1))),
ex_(3,f'x &gt; 0 için f(x) = x² · e{us("−2x")} fonksiyonunun en büyük değeri kaçtır?',f'f′(x) = 2x · (1 − x) · e{us("−2x")} = 0 → x = 1. f(1) = e{us("−2")}.',chk('{1|e²}',(x**2*ex(-2*x)).subs(x,1))),
h2('Nerede karşına çıkar?'),S_(I,4,'80 dereceden oda sıcaklığı olan 20 dereceye soğuyan kahvenin grafiği'),p_(f'Kahvenin sıcaklığı T(t) = 20 + 60 · e{us("−0,1t")} ise T′(0) = −6’dır: ilk anda dakikada 6 °C hızla soğur. Oda sıcaklığına yaklaştıkça soğuma yavaşlar.'),
h2('Sık yapılan hatalar'),ul(f'e{X_}’in türevine x · e{us("x − 1")} demek.',f'x{X_} için kuvvet kuralı kullanmak.',f'2{X_}’in türevinde ln 2 çarpanını unutmak.'),
h2('Sık sorulan sorular'),ss_('e sayısı neden özel?','Türevi kendisine eşit olan üstel fonksiyonun tabanı e’dir (yaklaşık 2,718). Başka her tabanda fazladan ln a çarpanı çıkar.'),ss_('ln x negatif x için türetilir mi?','ln x yalnız x &gt; 0 için tanımlıdır. x &lt; 0 için ln|x| kullanılır ve türevi yine {1|x} olur.'),
son(f'Önceki konu: {A_(SLUG["trig"],"Trigonometrik Fonksiyonların Türevi")}. Sıradaki konu: {A_(SLUG["ters"],"Ters Trigonometrik Fonksiyonların Türevi")}.',MER))
I='ters-trigonometrik-fonksiyonlarin-turevi'; assert sp.simplify(s(aT(sp.Rational(3,4))))==R(3,5) and 1/d(x**5+x+1,1)==R(1,6)
yazi(I,'Ters Trigonometrik Fonksiyonların Türevi','arcsin a, “sinüsü a olan açı” demektir. Bu fonksiyonların türevinde trigonometri kaybolur; geriye yalnız kök ve kesir kalır. Bu yüzden integral hesabında çok işe yararlar.',
h2('arcsin, arccos ve arctan'),S_(I,0,'y = arcsin x grafiği; arcsin 1/2 = π/6',(0,0,275,220)),p_('Şekilde y = arcsin x var. sin {π|6} = {1|2} olduğundan arcsin {1|2} = {π|6}. arcsin x’in sonucu [−{π|2}, {π|2}], arccos x’in sonucu [0, π], arctan x’in sonucu (−{π|2}, {π|2}) aralığındadır.'),
h2('Türev formülleri'),kf('(arcsin x)′ = {1|√(1 − x²)}','(arccos x)′ = −{1|√(1 − x²)}','(arctan x)′ = {1|1 + x²}'),p_('y = arcsin x ise sin y = x’tir. İki tarafın türevi cos y · y′ = 1 verir. cos y = √(1 − x²) olduğundan formül çıkar. İçeride u varsa sonucu u′ ile çarp.'),
S_(I,2,'y = arctan x grafiği; x = 0’da eğim 1, x = 1’de eğim 1/2'),
h2('Ters fonksiyonun türevi'),kf(f'f(a) = b ise &nbsp; (f{us("−1")})′(b) = {{1|f′(a)}}'),p_('Ters fonksiyonun formülünü bulman gerekmez. Önce f(a) = b eşitliğinden a’yı bul, sonra f′(a)’yı ters çevir.'),
h2('Çözümlü örnekler'),ex_(1,'sin(arctan {3|4}) kaçtır?','tan a = {3|4} olan 3-4-5 üçgenini çiz. sin a = {3|5} okunur.','{3|5}'),
ex_(2,'f(x) = arcsin {x|2} ise f′(1) kaçtır?','f′(x) = {1/2|√(1 − x²/4)} = {1|√(4 − x²)}. x = 1 için {1|√3}.',chk('{√3|3}',d(aS(x/2),1))),
ex_(3,f'f(x) = x⁵ + x + 1 ise (f{us("−1")})′(3) kaçtır?','f(1) = 3 olduğundan a = 1. f′(x) = 5x⁴ + 1, f′(1) = 6.','{1|6}'),
h2('Nerede karşına çıkar? En iyi görüş açısı'),S_(I,4,'Alt kenarı 1 metre, üst kenarı 4 metre yukarıda olan ekrana bakan göz ve görüş açısı'),p_('Sinemada ekrana çok yakın oturursan da çok uzak oturursan da görüş açın küçülür. Şekilde açı arctan {4|x} − arctan {1|x}’tir. Türevi 0 yapınca x² = 4 · 1, yani en iyi uzaklık 2 metre çıkar.'),
h2('Sık yapılan hatalar'),ul('arcsin x’i {1|sin x} sanmak. arcsin x bir açıdır.','arctan formülünün paydasına 1 − x² yazmak.','arcsin 3x’te x yerine 3x’in karesini, yani 9x² yazmayı unutmak.'),
h2('Sık sorulan sorular'),ss_('arcsin x + arccos x neden hep {π|2}’dir?'.replace('{π|2}','π/2'),'Türevleri birbirinin eksi işaretlisidir, toplamın türevi 0 olur. Türevi 0 olan fonksiyon sabittir; x = 0 için değer {π|2}’dir.'),ss_('arctan x’in türevi neden köksüz?','tan y = x’in türevi (1 + tan² y) · y′ = 1’dir. tan y yerine doğrudan x yazılır, kök almaya gerek kalmaz.'),
son(f'Önceki konu: {A_(SLUG["ustel"],"Üstel ve Logaritmik Fonksiyonların Türevi")}. Sıradaki konu: {A_(SLUG["kapali"],"Kapalı Fonksiyonun Türevi")}.',MER))
I='kapali-fonksiyonun-turevi'
yazi(I,'Kapalı Fonksiyonun Türevi','x² + y² = 25 gibi denklemlerde y’yi yalnız bırakmak zor ya da olanaksız olabilir. Kapalı türevde buna gerek yoktur: iki tarafın türevini alır, sonra y′ çözülür.',
h2('Temel fikir'),kf('(y²)′ = 2y · y′','(x · y)′ = y + x · y′'),p_('y, x’e bağlı bir fonksiyondur. İçinde y geçen her terimin türevinde zincir kuralı <strong>y′ çarpanını</strong> getirir.'),S_(I,0,'x² + y² = 25 çemberi ve (3, 4) noktasındaki teğeti',(0,0,250,220)),p_('Çemberde 2x + 2y · y′ = 0, yani y′ = −{x|y} olur. (3, 4) noktasında eğim −{3|4}’tür. Yarıçapın eğimi {4|3} olduğundan ikisi birbirine diktir.'),
h2('Çözüm adımları'),'<ol><li>İki tarafın x’e göre türevini al.</li><li>y′ içeren terimleri bir tarafa topla.</li><li>y′ parantezine al ve böl.</li><li>Verilen noktanın iki koordinatını da yerine yaz.</li></ol>',
h2('Çözümlü örnekler'),ex_(1,'x² + 2y² = 9 eğrisinin (1, 2) noktasındaki teğetinin eğimi kaçtır?','2x + 4y · y′ = 0 → y′ = −{x|2y}. (1, 2) yaz.',chk('−{1|4}',kap(x**2+2*y**2-9,1,2))),
ex_(2,'x³ + y³ = 6xy eğrisinin (3, 3) noktasındaki teğetinin eğimi kaçtır?','3x² + 3y² · y′ = 6y + 6x · y′. (3, 3) için 27 + 27y′ = 18 + 18y′ → 9y′ = −9.',chk('−1',kap(x**3+y**3-6*x*y,3,3))),
ex_(3,f'y · e{X_} + y² = 2 eğrisinin (0, 1) noktasındaki teğetinin eğimi kaçtır?',f'y′ · e{X_} + y · e{X_} + 2y · y′ = 0. (0, 1) için y′ + 1 + 2y′ = 0.',chk('−{1|3}',kap(y*ex(x)+y**2-2,0,1))),
h2('Yatay ve dikey teğetler'),S_(I,2,'x² − xy + y² = 3 eğrisinin yatay ve dikey teğetleri',(0,0,258,220)),p_('x² − xy + y² = 3 için y′ = {y − 2x|2y − x} olur. Pay 0 ise (y = 2x) teğet yatay, payda 0 ise (x = 2y) teğet dikeydir. Bulduğun koşulu eğrinin denklemine geri yazmayı unutma.'),
h2('İlişkili hızlar'),S_(I,4,'Duvara dayalı 5 metrelik merdivenin ayağı saniyede 1 metre uzaklaşıyor'),p_('5 metrelik merdivende x² + y² = 25’tir. Zamana göre türev alınca x · x′ + y · y′ = 0 olur. x = 3, y = 4 ve x′ = 1 için y′ = −{3|4}: üst uç saniyede 0,75 metre iner.'),
h2('Sık yapılan hatalar'),ul('y²’nin türevini 2y yazıp <strong>y′</strong> çarpanını atlamak.','x · y teriminde çarpım kuralını uygulamamak.','Hız sorularında değişen uzunlukları türevden önce yerine yazmak.'),
h2('Sık sorulan sorular'),ss_('Sonuçta neden hem x hem y var?','Bir x değerine eğri üzerinde birden çok nokta karşılık gelebilir. Eğimi belirlemek için noktanın iki koordinatı da gerekir.'),
son(f'Önceki konu: {A_(SLUG["ters"],"Ters Trigonometrik Fonksiyonların Türevi")}. Sıradaki konu: {A_(SLUG["lh"],"L’Hospital Kuralı")}.',MER))
I='lhospital-kurali'; lm=lambda a:f'lim<sub>x → {a}</sub> '; assert sp.simplify(sp.limit((1+5/x)**(2*x),x,oo)-ex(10))==0
yazi(I,'L’Hospital Kuralı','Limit hesabında {0|0} ya da {∞|∞} çıkınca pay ile paydanın türevi ayrı ayrı alınır ve limit yeniden hesaplanır. Bu kurala L’Hospital kuralı denir.',
kf('lim {f(x)|g(x)} = lim {f′(x)|g′(x)}'),h2('Neden çalışır?'),S_(I,0,'Orijinde kesişen sin 3x ve e üzeri 2x − 1 eğrileri ile teğetleri'),p_('İki eğri de aynı noktada 0 oluyorsa, o noktanın çok yakınında yükseklikleri teğetlerinin eğimiyle orantılıdır. Yüksekliklerin oranı eğimlerin oranına yaklaşır.'),
h2('Ne zaman kullanılır?'),ul('Yalnız {0|0} ve {∞|∞} belirsizliklerinde.','Türevlerin oranının limiti varsa (ya da sonsuzsa).','Belirsizlik sürüyorsa kural yeniden uygulanabilir.'),
h2('Büyüme yarışı'),S_(I,1,'ln x, x ve e üzeri x fonksiyonlarının büyüme karşılaştırması'),p_(f'x sonsuza giderken ln x en yavaş, e{X_} en hızlı büyür. Bu yüzden {{ln x|x}} ve {{x|e{X_}}} oranlarının ikisi de 0’a gider.'),
h2('Diğer belirsizlikler'),ul('<strong>0 · ∞:</strong> çarpanlardan birini paydaya indir. Örneğin x · ln x = {ln x|1/x}.','<strong>∞ − ∞:</strong> payda eşitleyip tek kesir yaz.',f'<strong>1{us("∞")}, 0⁰, ∞⁰:</strong> önce ln al, limiti bul, sonra e üssüne geri dön.'),kf(lm('∞')+f'(1 + {{a|x}}){X_} = e{us("a")}'),
h2('Çözümlü örnekler'),ex_(1,lm(0)+f'{{sin 4x|e{us("2x")} − 1}} kaçtır?',f'{{0|0}}. Türevlerin oranı {{4 · cos 4x|2 · e{us("2x")}}}. x = 0 için {{4|2}}.',chk('2',lim(s(4*x)/(ex(2*x)-1),0))),
ex_(2,lm('∞')+'{(ln x)²|x} kaçtır?','{∞|∞}. Bir kez türev: {2 · ln x|x}. Yine {∞|∞}; bir kez daha: {2|x} → 0.',chk('0',lim(L(x)**2/x,oo))),
ex_(3,lm('∞')+f'(1 + {{5|x}}){us("2x")} kaçtır?',f'ln y = 2x · ln(1 + {{5|x}}) → 2 · 5 = 10. Öyleyse y → e{us("10")}.',f'e{us("10")}'),
h2('Sık yapılan hatalar'),ul('Kesre <strong>bölüm kuralı</strong> uygulamak. Pay ve payda ayrı ayrı türetilir.','Belirsizlik yokken kuralı kullanmak. Örneğin x → 0 iken {cos x|x + 2} doğrudan {1|2}’dir.',f'1{us("∞")} biçimine bakıp sonuca hemen 1 demek.'),
h2('Sık sorulan sorular'),ss_('L’Hospital nasıl okunur?','“Lopital” diye okunur. Kural, Fransız matematikçi Guillaume de l’Hospital’in 1696 tarihli kitabıyla tanınmıştır.'),ss_('Her limit sorusunda kullanılabilir mi?','Hayır. Belirsizlik yoksa yanlış sonuç verir. Bazen çarpanlara ayırmak ya da sadeleştirmek de daha kısadır.'),
son(f'Limitin temelleri için <a href="{W}/2026/11/limit-ve-sureklilik-konu-ozeti-60-yeni.html">Limit ve Süreklilik</a> yazısına bakabilirsin. Önceki konu: {A_(SLUG["kapali"],"Kapalı Fonksiyonun Türevi")}.',MER))
# ================== İNTEGRAL
I='kismi-integrasyon'
yazi(I,'Kısmi İntegrasyon',f'x · e{X_} ya da ln x gibi fonksiyonların integralinde değişken değiştirme işe yaramaz. Kısmi integrasyon, çarpım kuralını tersinden kullanarak zor integrali daha kolay bir integrale çevirir.',
kf('∫ u dv = u · v − ∫ v du'),h2('Formül nereden geliyor?'),S_(I,0,'u-v düzleminde iki alan: ∫ u dv ve ∫ v du',(0,0,362,204)),p_('Çarpım kuralı (u · v)′ = u′ · v + u · v′’dür. İki tarafın integralini alıp terimlerden birini karşıya geçirince formül çıkar. Şekilde iki boyalı alanın toplamı, büyük dikdörtgenden küçük dikdörtgen çıkarılınca kalan alandır.'),
h2('u nasıl seçilir?'),p_('<strong>LAPTÜ</strong> sıralamasında önce gelen u olur: <strong>L</strong>ogaritma, <strong>A</strong>rc fonksiyonları, <strong>P</strong>olinom, <strong>T</strong>rigonometrik, <strong>Ü</strong>stel. Kalan kısım dv’dir. Amaç, türevi basitleşeni u seçmektir.'),
h2('Çözümlü örnekler'),ex_(1,'∫ x · cos 2x dx nedir?','u = x, dv = cos 2x dx → v = {sin 2x|2}. Sonuç {x · sin 2x|2} − ∫ {sin 2x|2} dx.',chi('{x · sin 2x|2} + {cos 2x|4} + C',x*c(2*x))),
ex_(2,'∫ ln x dx nedir?','u = ln x, dv = dx. x · ln x − ∫ x · {1|x} dx = x · ln x − ∫ 1 dx.',chi('x · ln x − x + C',L(x))),
ex_(3,It(0,1)+f' x · e{us("2x")} dx kaçtır?',f'[{{x · e{us("2x")}|2}} − {{e{us("2x")}|4}}] ifadesinde sınırları yaz: ({{e²|2}} − {{e²|4}}) − (0 − {{1|4}}).',chk('{e² + 1|4}',bi(x*ex(2*x),0,1))),
h2('Tablo yöntemi'),p_(f'∫ x² · e{X_} dx gibi integrallerde kısmi integrasyon birkaç kez gerekir. Bir sütunda polinomun türevlerini 0 olana kadar, öbür sütunda diğer çarpanın integrallerini yaz. Çapraz çarpımları <strong>+, −, +, −</strong> işaretleriyle topla:'),kf(f'∫ x² · e{X_} dx = (x² − 2x + 2) · e{X_} + C'),
h2('Başa dönen integraller'),p_(f'∫ e{X_} · sin x dx’te iki adım sonra baştaki integral yeniden çıkar. Onu karşı tarafa geçirip 2’ye böl:'),kf(f'∫ e{X_} · sin x dx = {{e{X_} · (sin x − cos x)|2}} + C'),
h2('Alan hesabı'),S_(I,4,'y = ln x eğrisi ile x ekseni arasında 1’den e’ye kadar olan alan 1 birimkaredir'),p_('y = ln x eğrisinin altında, 1’den e’ye kadar olan alan tam 1 birimkaredir.'),
h2('Sık yapılan hatalar'),ul(f'∫ x · e{X_} dx’te u = e{X_} seçmek; integral daha da zorlaşır.','Tabloda işaretleri değiştirmeyi unutmak.','Belirli integralde sınırları u · v kısmına yazmamak.'),
h2('Sık sorulan sorular'),ss_('Değişken değiştirme mi, kısmi integrasyon mu?',f'Bir çarpan diğerinin içindekinin türeviyse değişken değiştir: ∫ 2x · e{us("x²")} dx gibi. İki farklı türden fonksiyon çarpılıyorsa kısmi integrasyonu dene.'),
son(f'Sıradaki konu: {A_(SLUG["basit"],"Basit Kesirlere Ayırma")}.',MER))
I='basit-kesirlere-ayirma'; assert sp.simplify((5*x+1)/((x-1)*(x+2))-2/(x-1)-3/(x+2))==0
yazi(I,'Basit Kesirlere Ayırma','Paydası çarpanlara ayrılan bir kesrin integrali, kesir parçalara bölününce kolaylaşır. Her parçanın integrali ya logaritma ya kuvvet ya da arctan verir.',
h2('Fikir: ortak paydanın tersi'),S_(I,0,'(5x − 1) / ((x + 1)(x − 2)) kesrinin 2/(x + 1) ve 3/(x − 2) kesirlerine ayrılması'),p_('Soldaki kesri doğrudan integrallemek zordur. Sağdaki iki kesrin integrali ise 2 · ln|x + 1| + 3 · ln|x − 2| + C’dir.'),
h2('Hangi çarpan hangi kesri verir?'),ul('<strong>x − a</strong> çarpanı: {A|x − a} → integrali A · ln|x − a|','<strong>(x − a)²</strong> çarpanı: {A|x − a} + {B|(x − a)²} → ikincinin integrali −{B|x − a}','<strong>x² + a²</strong> çarpanı: {Bx + C|x² + a²} → ln ve arctan'),
h2('Kapatma yöntemi'),p_('Farklı doğrusal çarpanlarda katsayılar çok hızlı bulunur. {5x + 1|(x − 1)(x + 2)} için A’yı bulurken x − 1’i kapat ve kalana x = 1 yaz: {6|3} = 2. B için x + 2’yi kapat, x = −2 yaz: {−9|−3} = 3.'),
h2('Çözümlü örnekler'),ex_(1,'∫ {5x + 1|(x − 1)(x + 2)} dx nedir?','Yukarıda A = 2 ve B = 3 bulduk. İki kesrin integralini ayrı ayrı al.',chi('2 · ln|x − 1| + 3 · ln|x + 2| + C',(5*x+1)/((x-1)*(x+2)))),
ex_(2,'∫ {x + 4|(x + 1)²} dx nedir?','x + 4 = (x + 1) + 3 yaz: {1|x + 1} + {3|(x + 1)²}.',chi('ln|x + 1| − {3|x + 1} + C',(x+4)/(x+1)**2)),
ex_(3,It(0,2)+' {1|x² + 4} dx kaçtır?','∫ {1|x² + a²} dx = {1|a} · arctan {x|a}. a = 2 için {1|2} · (arctan 1 − arctan 0).',chk('{π|8}',bi(1/(x**2+4),0,2))),
h2('arctan ne zaman çıkar?'),S_(I,3,'y = 1/(x² + 1) eğrisinin altında 0’dan 1’e kadar olan alan π/4’tür'),p_('Paydanın gerçek kökü yoksa çarpanlara ayıramazsın. Kareye tamamla ve arctan kullan. Örneğin x² + 2x + 5 = (x + 1)² + 2².'),
h2('Önce bölme'),p_('Payın derecesi paydanınkine eşit ya da ondan büyükse önce polinom bölmesi yap: {x²|x² − 1} = 1 + {1|x² − 1}.'),
h2('Sık yapılan hatalar'),ul('Tekrarlı çarpan için tek kesir yazmak.','{1|(x − 1)²}’nin integraline ln demek.','arctan’ın başındaki {1|a} çarpanını unutmak.'),
h2('Sık sorulan sorular'),ss_('Bulduğum katsayıları nasıl denetlerim?','x yerine paydayı 0 yapmayan bir sayı yaz. İki taraf eşit çıkmalı.'),
son(f'Önceki konu: {A_(SLUG["kismi"],"Kısmi İntegrasyon")}. Sıradaki konu: {A_(SLUG["trint"],"Trigonometrik İntegraller ve Dönüşümler")}.',MER))
I='trigonometrik-integraller'
yazi(I,'Trigonometrik İntegraller ve Dönüşümler','sin² x ya da √(4 − x²) gibi ifadelerin integralinde trigonometrik özdeşlikler yol gösterir. Hangi özdeşliği seçeceğini kuvvetin tek ya da çift olması belirler.',
h2('Çift kuvvetler'),kf('sin² x = {1 − cos 2x|2}','cos² x = {1 + cos 2x|2}'),S_(I,0,'y = sin² x eğrisi 1/2 çevresinde salınır',(0,0,425,154)),p_('sin² x, {1|2} çevresinde salınır. Bu yüzden 0’dan π’ye integrali π · {1|2} = {π|2} olur.'),
h2('Tek kuvvetler'),p_('Tek kuvvetli olandan bir çarpan ayır, kalanı sin² x + cos² x = 1 ile diğerine çevir. ∫ sin³ x dx için: ∫ (1 − cos² x) · sin x dx, u = cos x.'),kf('∫ sin³ x dx = −cos x + {cos³ x|3} + C'),
h2('tan x içerenler'),kf('∫ tan x dx = −ln|cos x| + C','∫ tan² x dx = tan x − x + C'),
h2('Köklü ifadeler: x = a sin θ'),S_(I,3,'Hipotenüsü a, bir dik kenarı x olan dik üçgen',(10,10,270,154)),p_('√(a² − x²) görünce x = a · sin θ yaz. Kök a · cos θ olur ve kaybolur. a² + x² varsa x = a · tan θ dönüşümü aynı işi görür.'),
h2('Çözümlü örnekler'),ex_(1,It(0,'π/4')+' cos² x dx kaçtır?','[{x|2} + {sin 2x|4}] ifadesinde sınırları yaz.',chk('{π|8} + {1|4}',bi(c(x)**2,0,pi/4))),
ex_(2,'∫ sin³ x · cos² x dx nedir?','∫ (1 − cos² x) · cos² x · sin x dx, u = cos x → −∫ (u² − u⁴) du.',chi('−{cos³ x|3} + {cos⁵ x|5} + C',s(x)**3*c(x)**2)),
ex_(3,It(0,4)+' √(16 − x²) dx kaçtır?','Bu, yarıçapı 4 olan çeyrek dairenin alanıdır: {16π|4}. x = 4 · sin θ dönüşümü de aynı sonucu verir.',chk('4π',bi(q(16-x**2),0,4))),
h2('Güzel bir sonuç: elipsin alanı'),S_(I,4,'Yarı eksenleri a ve b olan elips',(272,8,240,170)),p_('Yarı eksenleri a ve b olan elipsin alanı <strong>π · a · b</strong>’dir. a = b olunca dairenin alanı πr² çıkar.'),
h2('Sık yapılan hatalar'),ul('∫ sin² x dx = {sin³ x|3} yazmak.','u = cos x iken du’daki eksiyi unutmak.','x’i değiştirip sınırları ya da dx’i değiştirmemek.'),
h2('Sık sorulan sorular'),ss_('Belirli integralde geri dönmek gerekir mi?','Sınırları θ’ya çevirdiysen hayır. Yalnız belirsiz integralde sonucu yeniden x cinsinden yazman gerekir.'),
son(f'Önceki konu: {A_(SLUG["basit"],"Basit Kesirlere Ayırma")}. Yarım açı formülleri için {A_("yarim-aci-ve-uc-kat-aci","Yarım Açı ve Üç Kat Açı")} yazısına bakabilirsin.',MER))
# ================== DOĞRUSAL CEBİR
I='matrisler'; A1=Mx([[2,0],[1,3]]); B1=Mx([[1,4],[5,2]]); T1=Mx([[4,1],[7,2]])
yazi(I,'Matrisler','Matris, sayıların satır ve sütunlara dizildiği bir tablodur. Denklem sistemleri, bilgisayar grafikleri ve veri işleme matris çarpımına dayanır.',
h2('Toplama ve sayı ile çarpma'),p_('Boyutları aynı iki matris, aynı yerdeki ögeler toplanarak toplanır. Bir sayıyla çarparken her öge o sayıyla çarpılır. Satırlarla sütunların yer değiştirmesine <strong>transpoz</strong> denir.'),
h2('Matris çarpımı'),kf('(m × n) · (n × p) = m × p'),S_(I,1,'İki matrisin çarpımında ilk satır ile ilk sütunun çarpılması',(24,16,372,98)),p_('Soldaki matrisin satırını, sağdakinin sütunuyla çarpıp topla: 1 · 5 + 2 · 7 = 19. Çarpım için soldakinin sütun sayısı, sağdakinin satır sayısına eşit olmalıdır. <strong>A · B ile B · A çoğu zaman farklıdır.</strong>'),
h2('Ters matris'),S_(I,3,'2 × 2 matrisin tersi: a ile d yer değiştirir, b ile c işaret değiştirir',(24,20,365,104)),p_('A · A⁻¹ = I (birim matris) olur. <strong>ad − bc = 0</strong> ise matrisin tersi yoktur. A · X = B denklemi X = A⁻¹ · B ile çözülür.'),
h2('Çözümlü örnekler'),ex_(1,f'{M(A1)} · {M(B1)} çarpımı nedir?','1. satır: 2 · 1 + 0 · 5 = 2 ve 2 · 4 + 0 · 2 = 8. 2. satır: 1 · 1 + 3 · 5 = 16 ve 1 · 4 + 3 · 2 = 10.',M(A1*B1)),
ex_(2,f'{M(T1)} matrisinin tersi nedir?','ad − bc = 8 − 7 = 1. Köşegendekiler yer değiştirir, diğerleri işaret değiştirir.',M(T1.inv())),
ex_(3,f'A = {M([[1,4],[0,1]])} ise A{us("25")} matrisinin sağ üst ögesi kaçtır?',f'A² = {M([[1,8],[0,1]])}. Her çarpımda sağ üst öge 4 artar: 25 · 4.',chk('100',(Mx([[1,4],[0,1]])**25)[0,1])),
h2('Nerede karşına çıkar? Döndürme'),S_(I,4,'(3, 1) noktasının orijin etrafında 90 derece dönerek (−1, 3) olması',(0,0,280,194)),p_(f'Bir noktayı {M([[0,-1],[1,0]])} matrisiyle çarpmak, onu orijin etrafında 90° döndürür. Oyunlarda ve animasyonlarda dönüşler böyle hesaplanır.'),
h2('Sık yapılan hatalar'),ul('Çarpımda aynı yerdeki ögeleri çarpmak.','(A + B)² = A² + 2AB + B² yazmak; AB ile BA eşit olmayabilir.','A · X = B’yi B · A⁻¹ ile çözmek.'),
h2('Sık sorulan sorular'),ss_('Her kare matrisin tersi var mı?',f'Hayır. Determinantı 0 olanların tersi yoktur. Ayrıntısı {A_(SLUG["det"],"Determinant")} yazısında.'),
son(f'Sıradaki konu: {A_(SLUG["det"],"Determinant")}.',MER))
I='determinant'; D3=[[2,1,3],[0,1,4],[1,0,2]]; ar=abs(Mx([[4,2],[1,5]]).det())/sp.Integer(2)
yazi(I,'Determinant','Determinant, her kare matrise karşılık gelen tek bir sayıdır. Matrisin tersinin olup olmadığını, denklem sisteminin tek çözümü bulunup bulunmadığını ve şekillerin alanını söyler.',
h2('2 × 2 determinant'),kf(f'{Dt([["a","b"],["c","d"]])} = a · d − b · c'),S_(I,0,'(3, 1) ve (2, 3) oklarının kurduğu, alanı 7 olan paralelkenar',(0,0,285,184)),p_('Satırları iki ok gibi düşün. Determinantın mutlak değeri, bu iki okun kurduğu paralelkenarın alanıdır: 3 · 3 − 1 · 2 = 7.'),
h2('3 × 3 determinant: Sarrus kuralı'),S_(I,1,'Sarrus kuralı: ilk iki sütun sağa yazılır, köşegenler çarpılır',(24,16,262,140)),p_('İlk iki sütunu sağa yaz. Soldan sağa inen üç köşegenin çarpımlarını topla, sağdan sola inenlerinkini çıkar. Bu kural yalnız 3 × 3 için geçerlidir.'),
h2('Özellikler'),ul('İki satır yer değiştirirse determinantın <strong>işareti</strong> değişir.','Bir satır k ile çarpılırsa determinant da k ile çarpılır.','Bir satıra başka bir satırın katını eklemek sonucu <strong>değiştirmez</strong>.','İki satır orantılıysa determinant 0’dır.','det(A · B) = det A · det B ve det A⁻¹ = {1|det A}'),
h2('Çözümlü örnekler'),ex_(1,f'{Dt(D3)} kaçtır?','Soldan sağa: 2 · 1 · 2 + 1 · 4 · 1 + 3 · 0 · 0 = 8. Sağdan sola: 3 · 1 · 1 + 2 · 4 · 0 + 1 · 0 · 2 = 3.',chk('5',Mx(D3).det())),
ex_(2,'A, 3 × 3 türünde ve det A = 2 ise det(3A) kaçtır?','Üç satırın her birinden 3 çıkar: 3³ · 2.','54'),
ex_(3,'Köşeleri A(1, 1), B(5, 3) ve C(2, 6) olan üçgenin alanı kaçtır?',f'AB = (4, 2), AC = (1, 5). {Dt([[4,2],[1,5]])} = 18. Üçgen, paralelkenarın yarısıdır.',chk('9',ar)+' birimkare'),
h2('Sık yapılan hatalar'),ul('det(A + B) = det A + det B sanmak.','det(kA) = k · det A yazmak. n × n matriste k<sup>n</sup> çıkar.','4 × 4 determinantta Sarrus kuralını kullanmak.'),
h2('Sık sorulan sorular'),ss_('Determinant eksi çıkarsa ne demektir?','Okların sırası ters yöndedir. Alan hesaplarken mutlak değerini al.'),ss_('Büyük determinantlar nasıl hesaplanır?','Bol sıfırlı bir satır ya da sütun seçip ona göre açılım yap. Gerekirse önce satır işlemleriyle sıfır üret.'),
son(f'Önceki konu: {A_(SLUG["mat"],"Matrisler")}. Sıradaki konu: {A_(SLUG["sis"],"Doğrusal Denklem Sistemleri")}.',MER))
I='dogrusal-denklem-sistemleri'
def sis(*l): return '<span style="display:inline-grid;vertical-align:middle;border-left:1.6px solid;border-radius:.5em 0 0 .5em;padding:1px .5em;line-height:1.45;margin:0 2px">'+''.join(f'<span>{z}</span>' for z in l)+'</span>'
v3=list(Mx([[1,1,1],[1,2,-1],[2,-1,1]]).LUsolve(Mx([6,2,3]))); assert v3==[1,2,3]
assert Mx([[3,2],[1,-1]]).det()==-5 and list(Mx([[3,2],[1,-1]]).LUsolve(Mx([12,-1])))==[2,3]
yazi(I,'Doğrusal Denklem Sistemleri','Birkaç denklemi aynı anda sağlayan sayıları bulmak, mühendislikten ekonomiye her yerde karşına çıkar. Bu yazıda üç yol var: Gauss yok etme, ters matris ve Cramer kuralı.',
h2('Kaç çözüm olabilir?'),S_(I,0,'İki doğru kesişirse tek çözüm, paralelse çözüm yok, çakışıksa sonsuz çözüm'),p_('İki bilinmeyenli her denklem bir doğrudur. Doğrular kesişirse <strong>tek</strong> çözüm vardır. Paralelse çözüm <strong>yoktur</strong>, üst üsteyse <strong>sonsuz</strong> çözüm vardır. Başka olasılık yoktur.'),
h2('Gauss yok etme yöntemi'),S_(I,1,'Üç denklemli sistemin satır işlemleriyle merdiven biçimine getirilmesi'),p_('Katsayıları ve sabitleri bir tabloya yaz. Satır işlemleriyle köşegenin altını sıfırla. Son satırdan başlayıp yukarı doğru çöz. Büyük sistemlerde bilgisayarlar da bu yolu kullanır.'),
h2('Cramer kuralı'),kf('x = {Dx|D}, &nbsp; y = {Dy|D}'),p_('D, katsayıların determinantıdır. Dx’i bulmak için x’in sütununa sabitleri yaz. D = 0 ise bu kural kullanılamaz.'),
h2('Çözümlü örnekler'),ex_(1,f'{sis("3x + 2y = 12","x − y = −1")} sisteminde x ve y kaçtır?',f'D = {Dt([[3,2],[1,-1]])} = −5, Dx = {Dt([[12,2],[-1,-1]])} = −10, Dy = {Dt([[3,12],[1,-1]])} = −15.','x = 2, y = 3'),
ex_(2,f'{sis("x + y + z = 6","x + 2y − z = 2","2x − y + z = 3")} sisteminde z kaçtır?','2. − 1.: y − 2z = −4. 3. − 2 · 1.: −3y − z = −9. İlkinin 3 katını ikinciye ekle: −7z = −21.','z = 3 (x = 1, y = 2)'),
ex_(3,f'{sis("2x + 6y = 5","x + ky = 4")} sisteminin çözümü yoksa k kaçtır?','{2|1} = {6|k} ≠ {5|4} olmalı.','k = 3'),
h2('Nerede karşına çıkar?'),p_('%10 ve %40’lık iki tuzlu sudan %20’lik 30 litre karışım yapmak istiyorsun. x + y = 30 ve 0,1x + 0,4y = 6 sistemini çözünce 20 litre ve 10 litre çıkar. Kimyada tepkime denkleştirmek de aynı iştir.'),
h2('Sık yapılan hatalar'),ul('Satır işlemini sabit terime uygulamayı unutmak.','D = 0 görünce hemen “çözüm yok” demek; sonsuz çözüm de olabilir.','Cramer kuralında sabitleri yanlış sütuna yazmak.'),
h2('Sık sorulan sorular'),ss_('Hangi yöntemi seçmeliyim?','İki bilinmeyende yok etme ya da Cramer kısadır. Üç ve daha çok bilinmeyende Gauss daha az işlem ister. Sağ taraf sık değişiyorsa ters matrisi bir kez bulmak kazançlıdır.'),
son(f'Önceki konu: {A_(SLUG["det"],"Determinant")}.',MER))
# ================== SERİLER
I='sonsuz-seriler'; n=sp.symbols('n',integer=True,positive=True); s1=Sg('n = 1')
yazi(I,'Sonsuz Seriler','Sonsuz tane sayıyı toplayınca sonuç her zaman sonsuz olmaz: {1|2} + {1|4} + {1|8} + … toplamı tam 1’dir. Bu yazıda hangi serilerin bir sayıya yaklaştığını, hangilerinin yaklaşmadığını nasıl anlayacağını göreceksin.',
h2('Geometrik seri'),S_(I,0,'Yarısı, kalanın yarısı… boyanarak dolan birim kare',(10,4,170,162)),p_('Karenin önce yarısını, sonra hep kalanın yarısını boya. Boyalı alan 1’e yaklaşır. Her terimin bir öncekine oranı sabitse seri geometriktir:'),kf('|r| &lt; 1 ise &nbsp; a + ar + ar² + … = {a|1 − r}'),
h2('İlk bakılacak şey: terimler 0’a gidiyor mu?'),p_('Terimler 0’a yaklaşmıyorsa seri kesinlikle ıraksar. Ama tersi doğru değildir: {1|n} 0’a gider, yine de 1 + {1|2} + {1|3} + … toplamı sınırsız büyür.'),
h2('Harmonik seri ve p serisi'),S_(I,2,'Harmonik serinin terimleri kadar alanı olan dikdörtgenler ve y = 1/x eğrisi'),p_('Dikdörtgenlerin toplam alanı eğrinin altındaki alandan büyüktür. O alan ln x gibi sınırsız büyüdüğü için harmonik seri de ıraksar.'),kf(s1+f' {{1|n{us("p")}}}: &nbsp; p &gt; 1 ise yakınsak, p ≤ 1 ise ıraksak'),
h2('Oran testi'),p_('Ardışık terimlerin oranının mutlak değeri L sayısına yaklaşıyorsa: L &lt; 1 iken seri yakınsar, L &gt; 1 iken ıraksar. L = 1 iken test sonuç vermez.'),
h2('Çözümlü örnekler'),ex_(1,'8 + 4 + 2 + 1 + … toplamı kaçtır?','a = 8, r = {1|2}. {8|1 − 1/2} = 16.','16'),
ex_(2,s1+' {1|(2n − 1)(2n + 1)} toplamı kaçtır?','{1|2} · ({1|2n − 1} − {1|2n + 1}) yaz. Ara terimler birbirini götürür, geriye {1|2} · 1 kalır.',chk('{1|2}',sp.summation(1/((2*n-1)*(2*n+1)),(n,1,oo)))),
ex_(3,'0,363636… sayısını kesir olarak yaz.','{36|100} + {36|100²} + … geometrik serisidir. {36/100|99/100} = {36|99}.',chk('{4|11}',R(36,99))),
h2('Kuvvet serileri'),S_(I,4,'sin x eğrisi ve ona yaklaşan polinomlar'),p_('Bazı fonksiyonlar sonsuz bir polinom gibi yazılabilir. Hesap makineleri de sin ve e gibi değerleri buna benzer polinom yaklaşımlarıyla hesaplayabilir:'),kf(f'e{X_} = 1 + x + {{x²|2!}} + {{x³|3!}} + …','sin x = x − {x³|3!} + {x⁵|5!} − …'),
h2('Sık yapılan hatalar'),ul('|r| ≥ 1 iken geometrik seri formülünü kullanmak.','“Terimler 0’a gidiyor, öyleyse yakınsar” demek.','Oran testinde L = 1 çıkınca karar vermek.'),
h2('Sık sorulan sorular'),ss_('0,999… gerçekten 1’e eşit mi?','Evet. {9|10} + {9|100} + … geometrik serisinin toplamı {9/10|1 − 1/10} = 1’dir.'),ss_('Harmonik seri ne kadar yavaş büyür?','Çok yavaş. İlk 1000 teriminin toplamı bile yaklaşık 7,5’tir.'),
son(MER))
# ================== KAPAKLAR
Pc=lambda W_,H_,xr,yr,**k:Pl(W_,H_,xr,yr,**k)
def kapsvg(p,w=None): return f'<svg viewBox="0 0 {p.W+p.pay[0]+34} {p.H+p.pay[1]+26}" width="400" height="{400*(p.H+p.pay[1]+26)/(p.W+p.pay[0]+34):.0f}">{p.b}</svg>'
kq=lambda b,vb,W_=400:f'<svg viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" width="{W_}" height="{W_*vb[3]/vb[2]:.0f}">{b}</svg>'
AL='#D9931E'; m=math
g=Pc(260,130,(0,6.6),(-1.3,1.3)); g.f(m.sin,0,6.4,A,4.5).tg(m.pi/2,1,0,.8,c=AL).tg(m.pi,0,-1,.75,c=AL).n(m.pi/2,1,D).n(m.pi,0,D); KAP['trigonometrik-fonksiyonlarin-turevi']=('Trigonometrik Fonksiyonların Türevi',kapsvg(g),'(sin <i>x</i>)′ = cos <i>x</i>',72)
g=Pc(230,160,(-1.8,1.7),(0,4.6)); g.f(m.exp,-1.8,1.48,A,4.5).tg(1,m.e,m.e,.62,c=AL).n(1,m.e,D).tg(0,1,1,.9,c=AL).n(0,1,D); KAP['ustel-ve-logaritmik-fonksiyonlarin-turevi']=('Üstel ve Logaritmik Fonksiyonların Türevi',kapsvg(g),'(<i>e<sup>x</sup></i>)′ = <i>e<sup>x</sup></i> &nbsp; (ln <i>x</i>)′ = 1/<i>x</i>',68)
g=Pc(280,140,(-4.6,4.6),(-1.8,1.8)); g.ks(-4.6,m.pi/2,4.6,m.pi/2,'#b9a5aa').ks(-4.6,-m.pi/2,4.6,-m.pi/2,'#b9a5aa').f(m.atan,-4.6,4.6,A,4.5).tg(0,0,1,1.2,c=AL).n(0,0,D).l(4.6,1,'arctan x',0,8,K,15,'end'); KAP['ters-trigonometrik-fonksiyonlarin-turevi']=('Ters Trigonometrik Fonksiyonların Türevi',kapsvg(g),'(arctan <i>x</i>)′ = <span class="kk"><u>1</u><s>1 + <i>x</i><sup>2</sup></s></span>',72)
g=Pc(180,180,(-6,6),(-6,6)); g.b+=ci(g.X(0),g.Y(0),5*180/12,'none',A,4.5); g.ks(0,0,3,4,'#b9a5aa').tg(3,4,-.75,2.6,2.8,c=AL).n(3,4,D); KAP['kapali-fonksiyonun-turevi']=('Kapalı Fonksiyonun Türevi',kq(g.b,(-20,8,290,206)),'<i>x</i><sup>2</sup> + <i>y</i><sup>2</sup> = 25 → <i>y</i>′ = −<i>x</i>/<i>y</i>',80)
g=Pc(260,150,(-.5,1),(-.9,2)); g.f(lambda v:m.sin(3*v),-.38,1,A,4.5).f(lambda v:m.exp(2*v)-1,-.5,.54,AL,4.5).n(0,0,D).l(.95,.7,'f',6,-6,A,17).l(.54,1.9,'g',12,6,'#8a5a00',17); KAP['lhospital-kurali']=('L’Hospital Kuralı',kapsvg(g),'lim <span class="kk"><u><i>f</i></u><s><i>g</i></s></span> = lim <span class="kk"><u><i>f</i>′</u><s><i>g</i>′</s></span>',104)
h_=lambda v:.55*v*v+.35; g=Pc(250,160,(0,2.2),(0,2.6),ad=('v','u')); Xx,Yy=g.X,g.Y; a0,a1=.7,1.85; pt=' L'.join(f'{Xx(a0+(a1-a0)*i/60):.1f} {Yy(h_(a0+(a1-a0)*i/60)):.1f}' for i in range(61))
g.b=path(f'M{Xx(a0):.1f} {Yy(0):.1f} L{pt} L{Xx(a1):.1f} {Yy(0):.1f}Z','#f2c9d3','none',0)+path(f'M{Xx(0):.1f} {Yy(h_(a0)):.1f} L{pt} L{Xx(0):.1f} {Yy(h_(a1)):.1f}Z','#fde6b8','none',0)+g.b; g.f(h_,.2,2.05,A,4.5).l(1.35,.55,'∫u dv',0,0,K,16).l(.62,1.5,'∫v du',0,0,'#8a5a00',16); KAP['kismi-integrasyon']=('Kısmi İntegrasyon',kapsvg(g),'∫ <i>u dv</i> = <i>uv</i> − ∫ <i>v du</i>',96)
kk=lambda x0,a,b_,w,c_:rc(x0,30,w,96,'#fcf1f3' if c_==K else '#fff3dc',c_ if c_==K else '#e6b65a',3,14)+tx(x0+w/2,68,a,22,K)+ln(x0+14,78,x0+w-14,78,K,2.4)+tx(x0+w/2,106,b_,20,K)
KAP['basit-kesirlere-ayirma']=('Basit Kesirlere Ayırma',kq(kk(8,'5x − 1','(x+1)(x−2)',150,K)+tx(176,86,'=',24,D)+kk(194,'2','x + 1',84,AL)+tx(293,86,'+',24,D)+kk(308,'3','x − 2',84,AL),(0,14,400,128)),'∫ <span class="kk"><u><i>dx</i></u><s><i>x</i> − <i>a</i></s></span> = ln|<i>x</i> − <i>a</i>| + <i>C</i>',92)
x0,y0,w_,h__=60,170,190,118; KAP['trigonometrik-integraller']=('Trigonometrik İntegraller ve Dönüşümler',kq(pg([(x0,y0),(x0+w_,y0),(x0+w_,y0-h__)],'#fcf1f3',A,4.5)+ln(x0+w_-14,y0-14,x0+w_,y0-14,A,2.4)+ln(x0+w_-14,y0-14,x0+w_-14,y0,A,2.4)+yay(x0,y0,44,0,m.degrees(m.atan2(h__,w_)),AL,4)+tx(x0+60,y0-12,'θ',20,'#8a5a00')+tx(x0+w_/2,y0+28,'√(a² − x²)',19,K)+tx(x0+w_+18,y0-h__/2+6,'x',20,K)+tx(x0+w_/2-16,y0-h__/2-14,'a',20,K),(20,34,280,176),360),'<i>x</i> = <i>a</i> · sin θ',66)
KAP['matrisler']=('Matrisler',kq(sm(20,40,[[1,2],[3,4]],44,44,A,hl=[(0,0),(0,1)],sz=22)+tx(126,92,'·',28,D)+sm(146,40,[[5,6],[7,8]],44,44,A,hl=[(0,0),(1,0)],sz=22)+tx(254,92,'=',24,D)+sm(274,40,[[19,22],[43,50]],50,44,K,hl=[(0,0)],sz=22,bg='#fde6b8'),(4,22,384,126)),'1 · 5 + 2 · 7 = 19',104)
g=Pc(250,160,(-.3,5.4),(-.3,4.5)); Xx,Yy=g.X,g.Y; g.b=pg([(Xx(a),Yy(b_)) for a,b_ in((0,0),(3,1),(5,4),(2,3))],'#f7dfe5','#d3a9b4',2)+g.b+ok(Xx(0),Yy(0),Xx(3),Yy(1),A,5)+ok(Xx(0),Yy(0),Xx(2),Yy(3),AL,5); g.l(2.5,2,'alan 7',0,6,K,18); KAP['determinant']=('Determinant',kapsvg(g),'3 · 3 − 1 · 2 = 7',104)
g=Pc(250,150,(-.4,5.8),(-.4,4.4)); g.f(lambda v:5-v,.7,5.3,A,4.5).f(lambda v:v/2+.5,-.4,5.8,AL,4.5).n(3,2,D).l(3,2,'(3, 2)',0,-24,D,16); KAP['dogrusal-denklem-sistemleri']=('Doğrusal Denklem Sistemleri',kapsvg(g),'<i>x</i> + <i>y</i> = 5, &nbsp; <i>x</i> − 2<i>y</i> = −1',80)
b='';cx,cy,cw,ch=20,10,180,180; T_=[]
for i in range(8):
    if i%2==0: T_.append((cx,cy,cw/2,ch)); cx+=cw/2; cw/=2
    else: T_.append((cx,cy,cw,ch/2)); cy+=ch/2; ch/=2
for i,(a,b_,c_,d_) in enumerate(T_): b+=rc(a,b_,c_,d_,['#f2c9d3','#fde6b8'][i%2],K,2)
for i,z in enumerate(('1/2','1/4','1/8')): a,b_,c_,d_=T_[i]; b+=tx(a+c_/2,b_+d_/2+7,z,[24,20,15][i],K)
KAP['sonsuz-seriler']=('Sonsuz Seriler',kq(b+rc(20,10,180,180,'none',K,4),(-60,2,340,196)),'<span class="kk"><u>1</u><s>2</s></span> + <span class="kk"><u>1</u><s>4</s></span> + <span class="kk"><u>1</u><s>8</s></span> + … = 1',104)
sab=open(KOK+'kaynak/gorsel/sablon.html',encoding='utf-8').read().replace('</style>',re.search(r"replace\('</style>','''(.*?)</style>'''",open('yazilar.py',encoding='utf-8').read(),re.S)[1]+'</style>',1)
if __name__=='__main__':
    assert set(Y)==set(KAP); os.makedirs('/tmp/merakli',exist_ok=True)
    for i,h in Y.items():
        d_=re.sub('<[^>]+>','',h); assert '{' not in d_ and '}' not in d_,(i,re.findall(r'.{30}[{}].{30}',d_)); open(f'{KOK}blogger/yazilar/meraklisina-{i}.html','w',encoding='utf-8').write(h)
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pp=br.new_page(device_scale_factor=3)
        for a,z in SEK:
            pp.set_content(f'<body style="margin:0;background:#fff"><div id="k" style="display:inline-block;padding:12px 16px;background:#fff">{z}</div>'); pp.query_selector('#k').screenshot(path=f'{KOK}gorsel/{a}.png')
        pk=br.new_page(viewport={'width':1200,'height':630})
        for i,(ad,z,f,b0) in KAP.items():
            h=sab.replace('{{tema}}','merakli').replace('var f=104','var f=%d'%b0).replace('{{etiket}}','Meraklısına').replace('{{baslik}}',ad).replace('{{alt}}','<b>Konu Özeti</b> + 20 Soruluk Test').replace('{{formul}}',f).replace('{{svg}}',z).replace('url(font/','url(file://'+KOK+'kaynak/gorsel/font/').replace('../logo-ikon.png','file://'+KOK+'kaynak/logo-ikon.png')
            open('/tmp/merakli/k.html','w',encoding='utf-8').write(h); pk.goto('file:///tmp/merakli/k.html'); pk.evaluate('document.fonts.ready'); pk.wait_for_timeout(200); pk.screenshot(path=f'{KOK}gorsel/meraklisina-{i}.jpg',type='jpeg',quality=90)
        br.close()
    print(len(Y),'yazı',len(SEK),'şekil')
