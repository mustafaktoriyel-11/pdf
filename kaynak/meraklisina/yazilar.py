import re,sys,math,json,os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))+'/';os.makedirs('/tmp/merakli/gorsel',exist_ok=True);os.chdir('/tmp/merakli')  # yazılar ve kapaklar buraya çıkar; gorsel/meraklisina-*, blogger/yazilar/meraklisina-* diye kopyalanır
sys.path.insert(0,R+'kaynak/meraklisina')
from lib import tx,ln,rc,ci,path,pg
from playwright.sync_api import sync_playwright
K,A,D,TR='#7A1230','#A61E45','#4A0E1C','#b35f00'
S,C,pi,q=math.sin,math.cos,math.pi,math.sqrt
c_=lambda d:C(math.radians(d));s_=lambda d:S(math.radians(d))
def svg(x,y,w,h,b,W): return f'<svg viewBox="{x} {y} {w} {h}" width="{W}" height="{h*W/w:.0f}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
def yay(cx,cy,r,a,b,c,k=2):
    p=lambda t:(cx+r*c_(t),cy-r*s_(t));(x1,y1),(x2,y2)=p(a),p(b);return path(f'M{x1:.1f} {y1:.1f}A{r} {r} 0 {int(b-a>180)} 0 {x2:.1f} {y2:.1f}',s=c,k=k)
def ok(x1,y1,x2,y2,c,k=2.6,h=11):
    t=math.atan2(y2-y1,x2-x1);return ln(x1,y1,x2-6*C(t),y2-6*S(t),c,k)+pg([(x2,y2),(x2-h*C(t-.4),y2-h*S(t-.4)),(x2-h*C(t+.4),y2-h*S(t+.4))],c,c,1)
# ---- doğrulama
ya=lambda a,b,e=1e-9:abs(a-b)<e
assert ya(c_(105)+c_(15),q(2)/2)
def kokler(f,a,b,n=99991):
    v=[f(a+(b-a)*i/n) for i in range(n+1)];return sum(v[i]*v[i+1]<0 for i in range(n))
assert kokler(lambda x:C(3*x)+C(x),0.01,2*pi+.01)==6 and all(ya(C(3*x)+C(x),0) for x in(pi/4,pi/2,3*pi/4,5*pi/4,3*pi/2,7*pi/4))
d=lambda F,x:(F(x+1e-5)-F(x-1e-5))/2e-5
F3=lambda x:S(4*x)/4-S(6*x)/6
assert all(ya(d(F3,x),2*S(5*x)*S(x),1e-6) for x in(.3,1.1,2.2))
x=2*pi-math.acos(-7/25);assert pi<x<1.5*pi and ya(S(x/2),4/5) and ya(C(x/2),-3/5)
x=math.asin(5/13);assert ya(math.tan(x/2),1/5)
x=math.asin(3/5);assert ya(S(3*x),117/125)
assert kokler(lambda x:S(3*x)-2*S(x),-.01,pi+.01)==4 and all(ya(S(3*x),2*S(x)) for x in(0,pi/6,5*pi/6,pi))
for a,b in((.4,1.7),(2.1,-.6)):
    p,m=(a+b)/2,(a-b)/2
    assert ya(S(a)+S(b),2*S(p)*C(m)) and ya(S(a)-S(b),2*C(p)*S(m)) and ya(C(a)+C(b),2*C(p)*C(m)) and ya(C(a)-C(b),-2*S(p)*S(m))
    assert ya(2*S(a)*C(b),S(a+b)+S(a-b)) and ya(2*C(a)*S(b),S(a+b)-S(a-b)) and ya(2*C(a)*C(b),C(a+b)+C(a-b)) and ya(2*S(a)*S(b),C(a-b)-C(a+b))
# ---- şekiller: özet PDF'lerinin kaynağından
def ozetsek(ad): return [m for m in re.findall(r'<div class="sekil">(<svg.*?</svg>)',open(R+f'kaynak/meraklisina/{ad}-konu-ozeti.html',encoding='utf-8').read(),re.S)]
oa,ob=ozetsek('donusum-formulleri'),ozetsek('yarim-ve-uc-kat-aci');print(len(oa),len(ob))
X=lambda x:40+x*78;Y=lambda y:75-y*30
g=ln(26,75,556,75,'#444',1.3)+ln(40,142,40,8,'#444',1.3)+path('M'+'L'.join(f'{X(2*pi*i/400):.1f} {Y(C(6*pi*i/400)+C(2*pi*i/400)):.1f}' for i in range(401)),s=K,k=2.4)+tx(566,80,'x',13,'#444')
for v,l,dx,dy in((pi/4,'π/4',-15,20),(pi/2,'π/2',0,-14),(3*pi/4,'3π/4',20,-9),(5*pi/4,'5π/4',-20,-9),(3*pi/2,'3π/2',0,-14),(7*pi/4,'7π/4',19,20)): g+=ci(X(v),75,4.4,TR,TR)+tx(X(v)+dx,75+dy,l,12.5,TR)
g+=tx(X(pi),22,'y = cos 3x + cos x',14.5,K)
f2=svg(14,0,562,148,g,500)
def kirp(v,x,y,w,h,W,sil=()):
    for m in re.findall(r'<text[^>]*>[^<]*</text>',v):
        if any(z in m for z in sil): v=v.replace(m,'')
    ic=re.search(r'<svg[^>]*>(.*)</svg>',v,re.S)[1];return svg(x,y,w,h,ic,W)
z0=oa[0].replace('x2="400.0"','x2="290.0"').replace('x="410.0"','x="302.0"');assert z0!=oa[0]
z0=kirp(z0,-62,-56,380,282,330,('yön:','uzunluk:'));z1=kirp(ob[0],110,0,200,194,240,('Taban','(2 ·','sin²'));z2=kirp(ob[1],90,8,290,156,330,('tan(x/2)','= sin x'));z4=kirp(ob[3],44,4,226,176,250,('cos 60°','1/2 =','8t³'))
SEK={'donusum-1':(z0,'1 birimlik iki ok ve toplamları: toplam ok, a ile b açılarının tam ortasına bakar'),'donusum-2':(oa[4],'İki yakın frekanslı sesin toplamı: güçlenip zayıflayan dalga'),'donusum-ornek-2':(f2,'y = cos 3x + cos x grafiğinin [0, 2π) aralığındaki altı kökü'),
'yarim-1':(z1,'Tepe açısı x, eşit kenarları 1 olan ikizkenar üçgende taban 2 sin(x/2)'),'yarim-2':(z2,'Birim çemberde merkez açı x, aynı yayı gören çevre açı x/2'),'yarim-3':(ob[2],'sin x ve sin 3x grafikleri [0, π] aralığında'),'yarim-4':(z4,'60 derecelik açının 20 derecelik üç eşit parçası')}
# ---- kapak çizimleri
ox,oy,r=0,0,100;P=lambda t:(r*c_(t),-r*s_(t));a,b=P(78),P(18);u=(a[0]+b[0],a[1]+b[1])
k1=ln(-22,0,172,0,'#9b8a8f',2.5)+ln(0,20,0,-150,'#9b8a8f',2.5)+ln(*a,*u,'#d3a9b4',2.5,'5 6')+ln(*b,*u,'#d3a9b4',2.5,'5 6')+ok(0,0,*u,'#D9931E',5.5,15)+ok(0,0,*a,A,4.5,14)+ok(0,0,*b,A,4.5,14)+yay(0,0,34,0,78,K,2.4)+yay(0,0,66,0,18,K,2.4)+tx(42,-23,'a',15,K)+tx(80,-8,'b',15,K)+tx(u[0]+8,u[1]-8,'a + b nin ortası',0)
k1=k1.replace(tx(u[0]+8,u[1]-8,'a + b nin ortası',0),'')
k1=svg(-60,-160,250,190,k1,400)
r=80;th=56;p=(r*c_(th),-r*s_(th));L0=(-r,0)
k2=ci(0,0,r,'#fcf1f3',K,3)+ln(-100,0,100,0,'#9b8a8f',2.5)+pg([L0,p,(p[0],0)],'#f7dfe5',A,4)+ln(0,0,*p,'#D9931E',4)+yay(0,0,20,0,th,'#D9931E',3)+yay(*L0,36,0,th/2,A,3)+tx(31,-11,'x',16,'#8a5a00')+tx(-28,-8,'x/2',14,K)+ci(0,0,4,D,D)
k2=svg(-125,-92,250,184,k2,400)
KAP={'donusum':('Dönüşüm ve Ters Dönüşüm Formülleri',k1,'sin <i>a</i> + sin <i>b</i> = 2 sin <span class="kk"><u><i>a</i>+<i>b</i></u><s>2</s></span> cos <span class="kk"><u><i>a</i>−<i>b</i></u><s>2</s></span>'),'yarim':('Yarım Açı ve Üç Kat Açı',k2,'sin 3<i>x</i> = 3 sin <i>x</i> − 4 sin<sup>3</sup><i>x</i>')}
sab=open(R+'kaynak/gorsel/sablon.html',encoding='utf-8').read().replace('</style>','''.k.merakli{background:linear-gradient(125deg,#4A0E1C 0%,#7A1230 48%,#A61E45 100%)}
.k.merakli:after{background:radial-gradient(circle,rgba(242,184,75,.26),rgba(242,184,75,0) 70%)}
.k.merakli .hap{background:#F2B84B;color:#4A0E1C}.k.merakli .dip i{background:#F2B84B}
.k.merakli .alt{color:#F3D3DB}.k.merakli .dip{color:#E3B3BF}
.k.merakli .sag{background:#FFFDFD;box-shadow:0 20px 50px rgba(40,4,14,.45)}
.k.merakli .sag .f{background:#FCF1F3;color:#7A1230;font-size:25px;white-space:nowrap}.kk{display:inline-block;vertical-align:middle;font-size:21px;line-height:1.2}.kk u,.kk s{display:block;text-decoration:none;padding:0 3px}.kk u{border-bottom:2px solid}.f sup{font-size:.65em;line-height:0}
</style>''',1)
olc={}
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome');pgx=br.new_page(device_scale_factor=3)
    for n,(s,_) in SEK.items():
        pgx.set_content(f'<body style="margin:0;background:#fff"><div id="k" style="display:inline-block;padding:12px 16px;background:#fff">{s}</div>')
        e=pgx.query_selector('#k');bb=e.bounding_box();olc[n]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'gorsel/{n}.png')
    pgk=br.new_page(viewport={'width':1200,'height':630})
    for n,(bas,s,f) in KAP.items():
        h=sab.replace('{{tema}}','merakli').replace('var f=104','var f=%d'%(82 if n=='donusum' else 104)).replace('{{etiket}}','Meraklısına').replace('{{baslik}}',bas).replace('{{alt}}','<b>Konu Özeti</b> + 20 Soruluk Test').replace('{{formul}}',f).replace('{{svg}}',s).replace('url(font/','url(file://'+R+'kaynak/gorsel/font/').replace('../logo-ikon.png','file://'+R+'kaynak/logo-ikon.png')
        open(f'kapak-{n}.html','w',encoding='utf-8').write(h);pgk.goto(f'file:///tmp/merakli/kapak-{n}.html');pgk.evaluate('document.fonts.ready');pgk.wait_for_timeout(300);pgk.screenshot(path=f'gorsel/{n}.jpg',type='jpeg',quality=90)
    br.close()
# ---- yazılar
def kes(s):
    s=re.sub(r'\b(sin|cos|tan)([²³]?) (?=[\w{])',r'\1\2&nbsp;',s)
    return re.sub(r'((?:(?:sin|cos|tan)[²³]?&nbsp;|−)?)\{([^{}|]+)\|([^{}|]+)\}([.,;]?)',r'<span style="white-space:nowrap">\1<span style="display:inline-block;vertical-align:middle;text-align:center;line-height:1.25;font-size:.88em;margin:0 2px"><span style="display:block;border-bottom:1.5px solid currentColor;padding:0 3px">\2</span><span style="display:block;padding:0 3px">\3</span></span>\4</span>',s)
def kf(*l): return '<div style="background:var(--mavi-z,#fcf1f3);border-radius:12px;padding:10px 14px;margin:1em 0;text-align:center;font-weight:700;line-height:2.5">'+'<br />'.join(kes(x) for x in l)+'</div>'
def sek(n): w,h=olc[n];return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/meraklisina-{n}.png" alt="{SEK[n][1]}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*1.1)}px;height:auto;border-radius:12px" /></p>'
def p(s): return '<p>'+kes(s)+'</p>'
def h2(s): return f'\n<h2>{s}</h2>'
def ul(*l): return '<ul>'+''.join(f'<li>{kes(x)}</li>' for x in l)+'</ul>'
def ex(n,s,c,r,f=''): return f'\n<h3>Örnek {n}</h3>\n'+p('<strong>Soru:</strong> '+s)+f+p('<strong>Çözüm:</strong> '+c)+p('<strong>Sonuç:</strong> '+r)
def ss(a,b): return f'\n<h3>{a}</h3>\n'+p(b)
def bas(n,idd,alt): return f'<p style="text-align:center"><a href="https://pdf.mustafaktoriyel.com/k/{idd}-konu-ozeti/"><img src="https://pdf.mustafaktoriyel.com/gorsel/meraklisina-{n}.jpg" alt="{alt}" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>'
def kart(i): return f'<div class="mf-pdf" data-pdf="{i}-konu-ozeti"></div>\n<div class="mf-pdf" data-pdf="{i}-test"></div>'
W='https://www.mustafaktoriyel.com';TRI=f'<a href="{W}/2026/10/trigonometri-konu-ozeti-90-yeni-nesil.html">Trigonometri</a>';MER=f'<a href="{W}/p/meraklisina.html">Meraklısına Matematik</a>'
i1,i2='meraklisina-donusum-formulleri','meraklisina-yarim-ve-uc-kat-aci'
Y1='\n'.join([bas('donusum',i1,'Dönüşüm ve ters dönüşüm formülleri konu özeti ve 20 soruluk test'),
p('Dönüşüm formülleri iki sinüsün ya da iki kosinüsün toplamını çarpıma çevirir. Ters dönüşüm bunun tersini yapar. Bu formüller 12. sınıf programında yok; üniversite matematiğinde denklem ve integral çözerken işine yarar.'),kart(i1),
h2('Nereden geliyor?'),p('Toplam–fark formüllerini bilmen yeterli. İki açılımı alt alta yaz ve topla:'),kf('sin(u + v) = sin u · cos v + cos u · sin v','sin(u − v) = sin u · cos v − cos u · sin v'),
p('cos u · sin v terimleri gider, <strong>sin(u + v) + sin(u − v) = 2 · sin u · cos v</strong> kalır. Burada u + v = a ve u − v = b dersen u, a ile b’nin <strong>yarı toplamı</strong>; v ise <strong>yarı farkı</strong> olur. Diğer formüller de aynı yolla çıkar.'),
h2('Toplamı çarpıma çevirme'),kf('sin a + sin b = 2 · sin {a + b|2} · cos {a − b|2}','sin a − sin b = 2 · cos {a + b|2} · sin {a − b|2}','cos a + cos b = 2 · cos {a + b|2} · cos {a − b|2}','cos a − cos b = −2 · sin {a + b|2} · sin {a − b|2}'),
sek('donusum-1'),p('Şekilde 1 birimlik iki ok toplanıyor. Sonuç oku ikisinin tam ortasına bakar; yarı toplam buradan gelir. Okun yüksekliği sin a + sin b’dir.'),
h2('Çarpımı toplama çevirme'),kf('2 · sin a · cos b = sin(a + b) + sin(a − b)','2 · cos a · sin b = sin(a + b) − sin(a − b)','2 · cos a · cos b = cos(a + b) + cos(a − b)','2 · sin a · sin b = cos(a − b) − cos(a + b)'),
p('Çarpımın önünde 2 yoksa sağ tarafı 2’ye böl.'),
h2('Hangisini ne zaman kullanmalı?'),ul('<strong>Denklem çözerken</strong> toplamı çarpıma çevir. Çarpım 0 ise çarpanlardan en az biri 0’dır.','<strong>İntegral alırken</strong> çarpımı toplama çevir. Toplamın her teriminin integrali ayrı ayrı alınır.'),
h2('Çözümlü örnekler'),
ex(1,'cos 105° + cos 15° toplamı kaçtır?','Yarı toplam 60°, yarı fark 45°’dir. Toplam 2 · cos 60° · cos 45° = 2 · {1|2} · {√2|2} olur.','{√2|2}'),
ex(2,'cos 3x + cos x = 0 denkleminin [0, 2π) aralığında kaç kökü vardır?','Çarpıma çevir: 2 · cos 2x · cos x = 0. cos x = 0 ise x = {π|2}, {3π|2}. cos 2x = 0 ise x = {π|4}, {3π|4}, {5π|4}, {7π|4}. Köklerin hepsi farklıdır.','6 kök',sek('donusum-ornek-2')),
ex(3,'∫ 2 · sin 5x · sin x dx integralini bul.','Toplama çevir: 2 · sin 5x · sin x = cos 4x − cos 6x. Şimdi terim terim integral al.','{sin 4x|4} − {sin 6x|6} + C'),
h2('Nerede karşına çıkar?'),p('440 Hz ve 442 Hz’lik iki ses birlikte çalınınca ses saniyede 2 kez güçlenip zayıflar. Buna <strong>vuru</strong> denir.'),sek('donusum-2'),p('Dönüşüm formülü bunu açıklar: toplam, 441 Hz’lik bir ses ile yavaş değişen bir kosinüsün çarpımıdır. Müzisyenler çalgılarını akort ederken vuruları dinler.'),
h2('Sık yapılan hatalar'),ul('sin a + sin b yerine sin(a + b) yazmak.','cos a − cos b formülündeki <strong>eksiyi</strong> unutmak.','Çarpımı toplama çevirirken 2’ye bölmeyi atlamak.'),
h2('Sık sorulan sorular'),ss('Formülleri ezberlemek şart mı?','Hayır. Toplam–fark formüllerini biliyorsan alt alta toplayıp çıkararak hepsini kısa sürede yeniden bulabilirsin.'),
ss('sin a + cos b toplamı da çarpıma çevrilir mi?','Evet. Önce cos b = sin(90° − b) yaz, sonra iki sinüsün toplamı formülünü kullan.'),
p(f'Toplam–fark formüllerini hatırlamak için {TRI} yazısına, diğer konular için {MER} sayfasına bakabilirsin.')])
Y2='\n'.join([bas('yarim',i2,'Yarım açı ve üç kat açı konu özeti ve 20 soruluk test'),
p('Yarım açı formülleri 30° ve 45°’den 15° ve 22,5°’ye geçmeni sağlar. Üç kat açı formülleri ise sin 3x ve cos 3x’i yalnız sin x ve cos x ile yazar. Hepsi, bildiğin iki kat açı ve toplam formüllerinden çıkar.'),kart(i2),
h2('Yarım açı formülleri'),p('cos 2t = 1 − 2 sin² t = 2 cos² t − 1 eşitliğinde t yerine {x|2} yaz:'),kf('sin² {x|2} = {1 − cos x|2}','cos² {x|2} = {1 + cos x|2}'),sek('yarim-1'),
p('Şekilde eşit kenarları 1, tepe açısı x olan bir ikizkenar üçgen var. Tabanı 2 · sin {x|2} olur. Kosinüs teoremi ise tabanın karesini 2 − 2 · cos x verir. İkisini eşitleyince ilk formül çıkar.'),p('Formül kareyi verir. <strong>İşareti {x|2} açısının bölgesine bakarak</strong> sen seçersin.'),
h2('tan(x/2) için pratik yol'),kf('tan {x|2} = {sin x|1 + cos x} = {1 − cos x|sin x}'),sek('yarim-2'),p('Birim çemberde çevre açı, aynı yayı gören merkez açının yarısıdır. Karşı kenar sin x, komşu kenar 1 + cos x olur. Bu formülde karekök de işaret seçimi de yoktur.'),
h2('Üç kat açı formülleri'),kf('sin 3x = 3 · sin x − 4 · sin³ x','cos 3x = 4 · cos³ x − 3 · cos x'),p('3x = 2x + x yazıp toplam formülünü aç, sonra sin² x + cos² x = 1 kullan.'),sek('yarim-3'),p('sin 3x, 3 · sin x demek değildir. Şekilde sin 3x’in 1’i hiç aşmadığını görebilirsin.'),
h2('Çözümlü örnekler'),
ex(1,'180° &lt; x &lt; 270° ve cos x = −{7|25} ise cos {x|2} kaçtır?','cos² {x|2} = {1 − 7/25|2} = {9|25}. Burada {x|2}, 90° ile 135° arasındadır. İkinci bölgede kosinüs eksidir.','−{3|5}'),
ex(2,'x dar açı ve sin x = {5|13} ise tan {x|2} kaçtır?','5-12-13 üçgeninden cos x = {12|13}. tan {x|2} = {5/13|1 + 12/13} = {5|25} olur.','{1|5}'),
ex(3,'sin x = {3|5} ise sin 3x kaçtır?','3 · {3|5} − 4 · {27|125} = {225|125} − {108|125}','{117|125}'),
ex(4,'sin 3x = 2 · sin x denkleminin [0, π] aralığında kaç kökü vardır?','3 sin x − 4 sin³ x = 2 sin x ise sin x · (1 − 4 sin² x) = 0 olur. sin x = 0 için x = 0 ve π. sin² x = {1|4} için, bu aralıkta sin x eksi olamayacağından sin x = {1|2}; x = {π|6} ve {5π|6}.','4 kök'),
h2('Bir açı üçe bölünebilir mi?'),sek('yarim-4'),p('cos 3x formülünde x = 20° yazıp t = cos 20° dersen <strong>8t³ − 6t − 1 = 0</strong> denklemi çıkar. Bu denklemin kökleri yalnız karekök kullanılarak yazılamaz. Cetvel ve pergelle ise ancak karekökler çizilebilir. Bu yüzden 60°’lik açı cetvel ve pergelle üçe bölünemez.'),
p('Bu, her açı için geçerli değildir: 90° üçe bölünür, çünkü 30° çizilebilir.'),
h2('Sık yapılan hatalar'),ul('x’in bölgesine bakıp işaret seçmek. Bakılacak yer <strong>{x|2}</strong> açısının bölgesidir.','tan {x|2} yerine {tan x|2} yazmak.','sin 3x = 3 · sin x sanmak.'),
h2('Sık sorulan sorular'),ss('Üç kat açı formüllerini karıştırmamak için ne yapabilirim?','Bildiğin bir açıyla dene. x = 30° için sin 90° = 3 · {1|2} − 4 · {1|8} = 1 çıkmalı.'),
ss('Yarım açı formülü hangi açılarda işe yarar?','Kosinüsünü bildiğin her açının yarısında. 30°’den 15°, 45°’den 22,5° bulunur.'),
p(f'İki kat açı ve toplam formüllerini hatırlamak için {TRI} yazısına, diğer konular için {MER} sayfasına bakabilirsin.')])
for n,y in(('donusum',Y1),('yarim',Y2)):
    assert '{' not in y and '|' not in re.sub('<[^>]+>','',y);open(f'{n}.html','w',encoding='utf-8').write(y)
