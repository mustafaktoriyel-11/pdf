"""8. Sınıf LGS Doğrusal Denklemler: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-denklemler.py ; python3 araclar/gorsel.py lgs-denklemler"""
import os,json,re
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='lgs-denklemler'
ONIZ='/home/claude/is/yazi/denklemler/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='LGS Doğrusal Denklemler: Denklemden Grafiğe ve Eğime'
assert len(BASLIK)<=65
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
def d(x):return F(x.replace(' ','').replace(',','.'))
T=F(10)

# ---------- sayısal ifadelerin denetimi ----------
def coz(sol,sag):
    f=lambda x:sol(F(x))-sag(F(x));a=f(1)-f(0);assert a!=0;return -f(0)/a
assert coz(lambda x:4*x+7,lambda x:x+25)==6
assert coz(lambda x:2*(x-3),lambda x:14)==10 and coz(lambda x:x/5+1,lambda x:4)==15
assert [2*x+1 for x in (0,1,2,3)]==[1,3,5,7]
assert coz(lambda x:-3*x+6,lambda x:0)==2
assert F(9-1,5-1)==2 and F(2-8,4-1)==-2
assert coz(lambda x:3*x-8,lambda x:19)==9
assert 3*0-2==-2 and 3*4-2==10
assert coz(lambda x:40+x,lambda x:2*(12+x))==16
# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def us(a,n,b=17):
    return f'{a}<tspan dy="{-b*.42:.1f}" font-size="{b*.72:.1f}">{str(n).replace("-","−")}</tspan><tspan dy="{b*.42:.1f}">&#8203;</tspan>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'


def nok(x,y,r=K):return f'<circle cx="{x}" cy="{y}" r="5" fill="{r}"/>'
def duz(h,x0,x1,y0,y1,bx,by,atla=()):
    X=lambda v:round(180+(v-(x0+x1)/2)*bx,1);Yy=lambda v:round(14+(y1-v)*by,1)
    g=''.join(ln(X(i),Yy(y0),X(i),Yy(y1),'#d3e9ed',1) for i in range(x0,x1+1))+''.join(ln(X(x0),Yy(j),X(x1),Yy(j),'#d3e9ed',1) for j in range(y0,y1+1))
    g+=ln(X(x0),Yy(0),X(x1)+8,Yy(0),KOY,1.6)+ln(X(0),Yy(y0),X(0),Yy(y1)-8,KOY,1.6)+tx(X(x1)+16,Yy(0)+5,'x',15,KOY)+tx(X(0)+13,Yy(y1)-2,'y',15,KOY)
    hale=lambda x,y,m,h: f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="13" font-weight="700" fill="{KOY}" stroke="#fff" stroke-width="3" paint-order="stroke">{str(m).replace("-","−")}</text>'
    g+=''.join(hale(X(i),Yy(0)+15,i,'middle') for i in range(x0,x1+1) if i and ('x',i) not in atla)
    g+=''.join(hale(X(0)-6,Yy(j)+4.5,j,'end') for j in range(y0,y1+1) if j and ('y',j) not in atla)
    g+=tx(X(0)-6,Yy(0)+15,'O',13,KOY,'end')
    return X,Yy,g

# 1 denklem adımları
g=''
for i,(m,n) in enumerate([('4x + 7 = x + 25','denklem'),('3x + 7 = 25','iki taraftan x çıkar'),('3x = 18','iki taraftan 7 çıkar'),('x = 6','iki tarafı 3’e böl')]):
    y=8+i*64
    g+=kut(70,y,220,40,A if i==3 else '#fff')+tx(180,y+27,m,19)
    if i:g+=tx(180,y-8,n,13,'#4b6a72')
f1=sv(248,g)
# 2 sıralı ikili
X,Yy,g=duz(0,-4,4,-3,3,36,32)
for a,b,ad,dx,dy in ((3,1,'(3, 1)',0,-11),(1,3,'(1, 3)',30,5),(-3,-2,'(−3, −2)',0,22)):
    g+=nok(X(a),Yy(b))+tx(X(a)+dx,Yy(b)+dy,ad,14)
f2=sv(228,g)
# 3 tablo + grafik
X,Yy,g=duz(0,-2,4,-1,8,40,28)
g+=ln(X(-1),Yy(-1),X(3.5),Yy(8),K,3)
for x in range(4):g+=nok(X(x),Yy(2*x+1))+tx(X(x)+30,Yy(2*x+1)+5,f'({x}, {2*x+1})',13)
g+=tx(70,60,'y = 2x + 1',17)
f3=sv(280,g)
# 4 eksen kesişimleri
X,Yy,g=duz(0,-2,4,-1,7,40,28,atla=(('x',2),('y',6),('y',7)))
g+=ln(X(-1/3),Yy(7),X(7/3),Yy(-1),K,3)+nok(X(0),Yy(6),'#a86400')+nok(X(2),Yy(0),'#a86400')
g+=tx(X(0)+38,Yy(6)+2,'(0, 6)',14,'#a86400')+tx(X(2)+30,Yy(0)-9,'(2, 0)',14,'#a86400')+tx(290,60,'y = −3x + 6',16)
f4=sv(252,g)
# 5 eğim
g=''
for i,(ad,x1,y1,x2,y2,dy,r) in enumerate((('eğim = 2',30,150,90,30,'8 yukarı',K),('eğim = −2',210,30,270,150,'6 aşağı','#a86400'))):
    g+=ln(x1,y1,x2,y2,r,3)+nok(x1,y1,r)+nok(x2,y2,r)
    yatay=max(y1,y2)
    g+=f'<path d="M{x1} {y1}L{x1 if i==0 else x2} {y2 if i==0 else y1}L{x2} {y2}" fill="none" stroke="{KK}" stroke-width="1.6" stroke-dasharray="5 4"/>'
    g+=tx((x1+x2)/2+(0 if i==0 else 0),184,ad,17,r)
g+=tx(24,92,'8',16,KK)+tx(60,22,'4',16,KK)+tx(198,96,'6',16,KK)+tx(240,22,'3',16,KK)
f5=sv(194,g)
# 6 günlük hayat tablosu
g=''
for j,(b,v) in enumerate((('dakika (x)',['0','1','2','3']),('sıcaklık, °C (y)',['18','26','34','42']))):
    g+=kut(8,8+j*46,110,42,A,K,6)+tx(63,8+j*46+27,b,13)
    for i,d in enumerate(v):g+=kut(122+i*58,8+j*46,54,42,'#fff',K,6)+tx(149+i*58,8+j*46+28,d,18)
for i in range(3):
    g+=f'<path d="M{149+i*58} 100q29 22 58 0" fill="none" stroke="{K}" stroke-width="2"/>'+tx(178+i*58,130,'+8',15,K)
g+=tx(180,162,'y = 18 + 8x',20)
f6=sv(174,g)
assert [18+8*x for x in range(4)]==[18,26,34,42]

SEK=[('1',f1,'4x + 7 = x + 25 denkleminin adım adım çözümü'),
('2',f2,'Koordinat düzleminde (3, 1), (1, 3) ve (−3, −2) noktaları'),
('3',f3,'y = 2x + 1 doğrusu ve üzerindeki dört nokta'),
('4',f4,'y = −3x + 6 doğrusunun eksenleri kestiği noktalar'),
('5',f5,'Eğimi 2 olan yükselen doğru ve eğimi −2 olan alçalan doğru'),
('6',f6,'Isıtılan suyun sıcaklık tablosu: her dakikada 8 °C artıyor')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(device_scale_factor=3)
    olc={}
    for a,s,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:6px;background:#fff">{s}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[s[2] for s in SEK if s[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:480px;height:auto;border-radius:12px" /></p>'

# ---------- yazı ----------
S='https://pdf.mustafaktoriyel.com'
OZ,TS=f'{AD}-konu-ozeti',f'{AD}-yeni-nesil-test'
def ex(n,soru,coz_,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz_}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="8. sınıf LGS doğrusal denklemler konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Bu konuda üç şeyi birbirine bağlamayı öğrenirsin: denklem, tablo ve grafik. Üçü aynı ilişkiyi farklı biçimde anlatır. Aşağıda adım adım gidiyorum; sonunda üç çözümlü örnek var. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Doğrusal Denklemler – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Doğrusal Denklemler – Yeni Nesil Test (PDF)</a></div>

<h2>Birinci dereceden denklem nasıl çözülür?</h2>
<p>Denklem bir eşitliktir. İki tarafa aynı sayıyı ekleyebilir, iki taraftan aynı sayıyı çıkarabilir, iki tarafı sıfırdan farklı aynı sayıyla çarpıp bölebilirsin. Amacın <strong>x’i yalnız bırakmaktır</strong>.</p>
{sek('1')}
<p>Parantez varsa önce dağıt. Kesir varsa her terimi paydaların ortak katıyla çarp.</p>

<h2>Koordinat sistemi ve sıralı ikili</h2>
<p><strong>(a, b)</strong> yazımında ilk sayı yatay, ikinci sayı dikey konumu gösterir. Bu yüzden (3, 1) ile (1, 3) farklı noktalardır.</p>
{sek('2')}
<p>İki sayı da pozitifse nokta 1. bölgededir. Bölgeler saat yönünün tersine sayılır: 2. bölgede (−, +), 3. bölgede (−, −), 4. bölgede (+, −).</p>

<h2>Doğrusal ilişki, tablo ve grafik</h2>
<p>x eşit miktarlarda artarken y de eşit miktarlarda değişiyorsa ilişki doğrusaldır. <strong>x bağımsız, y bağımlı değişkendir.</strong> Tablodaki her (x, y) ikilisi grafikte bir noktadır ve bu noktalar aynı doğru üzerinde dizilir.</p>
{sek('3')}

<h2>Doğru eksenleri nerede keser?</h2>
<p>y eksenini bulmak için <strong>x = 0</strong>, x eksenini bulmak için <strong>y = 0</strong> yaz. İki noktayı birleştirdiğinde grafik hazırdır.</p>
{sek('4')}
<ul>
<li><strong>y = mx</strong> doğrusu orijinden geçer.</li>
<li><strong>y = b</strong> (b ≠ 0) doğrusu x eksenine paraleldir.</li>
<li><strong>x = a</strong> (a ≠ 0) doğrusu y eksenine paraleldir.</li>
</ul>

<h2>Eğim</h2>
<p>Eğim, <strong>dikey değişimin yatay değişime oranıdır</strong>. Sağa giderken yükselen doğrunun eğimi pozitif, alçalan doğrunun eğimi negatiftir. y = mx + n biçiminde yazılmış denklemde eğim m’dir.</p>
{sek('5')}

<h2>Günlük hayatta doğrusal denklem</h2>
<p>Başlangıçta bir miktar varsa ve her adımda aynı miktar ekleniyorsa ilişkiyi <strong>y = başlangıç + artış · x</strong> diye yazarsın.</p>
{sek('6')}

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Terimi karşı tarafa geçirirken işlemi tersine çevirmemek.</li>
<li>Denklemi bir sayıyla çarparken bazı terimleri atlamak.</li>
<li>Sıralı ikilide x ile y’nin yerini karıştırmak.</li>
<li>Eğimi bulurken yatayı dikeye bölmek.</li>
<li>x eksenini kestiği nokta için x = 0 yazmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Bir sayının 3 katının 8 eksiği 19 ise bu sayı kaçtır?","Sayıya x dersen 3x − 8 = 19 olur. İki tarafa 8 eklersin: 3x = 27. İki tarafı 3’e bölersin.","9")}
{ex(2,"Eğimi 3 olan bir doğru y eksenini (0, −2) noktasında kesiyor. Bu doğru üzerinde x = 4 iken y kaç olur?","y = mx + n biçiminde eğim m = 3’tür. Doğru (0, −2) noktasından geçtiği için n = −2 olur: y = 3x − 2. x yerine 4 yazarsan y = 12 − 2 bulursun.","y = 10")}
{ex(3,"Ayşe 12, annesi 40 yaşındadır. Kaç yıl sonra annesinin yaşı Ayşe’nin yaşının 2 katı olur?","x yıl sonra yaşlar 12 + x ve 40 + x olur. 40 + x = 2(12 + x) yazarsan 40 + x = 24 + 2x, yani x = 16 bulursun.","16 yıl sonra")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Grafik çizmek için kaç nokta gerekir?</h3>
<p>İki farklı nokta yeter. Üçüncü bir nokta işaretlemek hata yapıp yapmadığını anlamana yardım eder.</p>
<h3>Eğimi büyük olan doğru nasıl görünür?</h3>
<p>Eksenlerde aynı ölçek kullanıldığında, eğimin işarete bakmadan değeri büyüdükçe doğru daha dik görünür.</p>
<h3>Her denklemin grafiği orijinden mi geçer?</h3>
<p>Hayır. Yalnız x = 0 ve y = 0 değerleri denklemi sağlıyorsa orijinden geçer.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> tam sayılarla dört işlem, rasyonel sayılarla işlemler, cebirsel ifadelerde benzer terimleri toplama.</p>
"""
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: kareli düzlemde yükselen doğru ve eğim üçgeni ----------
o=''.join(ln(30+i*36,20,30+i*36,236,'#bfe3e9',1.4) for i in range(9))+''.join(ln(30,20+j*36,318,20+j*36,'#bfe3e9',1.4) for j in range(7))
o+=ln(30,200,330,200,KK,3)+ln(102,240,102,12,KK,3)+'<path d="M338 200l-12 -6v12zM102 6l-6 12h12z" fill="#00525F"/>'
o+=ln(48,218,282,62,K,6)
o+=f'<path d="M138 158H246V86Z" fill="#ffe6a8" stroke="#a86400" stroke-width="2.5"/>'+ln(138,158,246,86,K,6)
o+=nok(138,158,KK)+nok(246,86,KK)+tx(192,182,'3',24,'#a86400')+tx(262,130,'2',24,'#a86400')+tx(318,190,'x',22,KK)+tx(122,24,'y',22,KK)
assert F(158-86,246-138)==F(2,3)==F(218-62,282-48)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Doğrusal Denklemler","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"<i>y</i> = <i>mx</i> + <i>n</i>","tema":"lgs"}
import fcntl
kilit=open('/home/claude/is/konular.lock','w');fcntl.flock(kilit,fcntl.LOCK_EX)
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    t=open(j,encoding='utf-8').read().rstrip();assert t.endswith(']')
    open(j,'w',encoding='utf-8').write(t[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
fcntl.flock(kilit,fcntl.LOCK_UN)
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- önizleme (400 px) ----------
P=Y.replace(S+'/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P=re.sub(r'<div class="mf-pdf" data-pdf="[^"]+"><a[^>]*>(.*?)</a></div>',r'<div style="border:2px dashed #007A91;border-radius:10px;padding:14px;margin:10px 0;text-align:center;color:#00525F;font-size:13px">PDF görüntüleyici: \1</div>',P)
open(ONIZ+'onizleme.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px;line-height:1.3">{BASLIK}</h1>{P}</body>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':400,'height':860},device_scale_factor=1.5)
    pg.goto('file://'+ONIZ+'onizleme.html');pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ+'onizleme.png',full_page=True)
    print('genişlik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
