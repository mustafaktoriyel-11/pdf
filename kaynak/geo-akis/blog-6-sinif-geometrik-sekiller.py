"""6. Sınıf Geometrik Şekiller: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-6-sinif-geometrik-sekiller.py ; python3 araclar/gorsel.py 6-sinif-geometrik-sekiller"""
import os,json,re,math,fcntl
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='6-sinif-geometrik-sekiller'
ONIZ='/home/claude/is/yazi/6-sinif-geometrik-sekiller/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='6. Sınıf Geometrik Şekiller: Paralel Doğrulardan Köşegenlere'
assert len(BASLIK)<=65
K,KK,A,AA,KA,KOY='#007A91','#00525F','#a86400','#ffe6a8','#d4eef2','#1d2b30'

def tx(x,y,m,b=16,r=KK,h='middle'):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def ln(a,b,c,d,r=KOY,w=2.4,k=False):
    e=' stroke-dasharray="5 4"' if k else ''
    return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{r}" stroke-width="{w}" stroke-linecap="round"{e}/>'
def yon(p,r,a):return p[0]+r*math.cos(math.radians(a)),p[1]-r*math.sin(math.radians(a))
def dil(p,a1,a2,r=28,f=KA,s=K):
    u,v=yon(p,r,a1),yon(p,r,a2)
    return f'<path d="M{p[0]:.1f} {p[1]:.1f}L{u[0]:.1f} {u[1]:.1f}A{r} {r} 0 {1 if a2-a1>180 else 0} 0 {v[0]:.1f} {v[1]:.1f}Z" fill="{f}" stroke="{s}" stroke-width="1.5"/>'
def et(p,a1,a2,r,m,c=KK,b=14):
    x,y=yon(p,r,(a1+a2)/2);return tx(x,y+b*.36,m,b,c)
def cok(ps,f=KA,s=KK,w=2.2):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in ps)}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round"/>'
def sv(h,g,w=360):return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="DejaVu Sans">{g}</svg>'
def sekiz(t,y1,y2,cx,deg=None,r=28):
    """paralel iki doğru + kesen; deg: (dar, geniş) yazıları."""
    ct=1/math.tan(math.radians(t));o=(y1+y2)/2
    P,Q=(cx+(o-y1)*ct,y1),(cx+(o-y2)*ct,y2)
    g=''
    for p in (P,Q):
        for a1,a2,dar in ((0,t,1),(t,180,0),(180,180+t,1),(180+t,360,0)):
            g+=dil(p,a1,a2,r,AA if dar else KA,A if dar else K)
            if deg:g+=et(p,a1,a2,r+19,deg[0] if dar else deg[1],A if dar else K)
    g+=ln(20,y1,340,y1,K,3)+ln(20,y2,340,y2,K,3)+ln(*yon(P,44,t),*yon(Q,44,t+180))
    return g,P,Q

# 1 sekiz açı
g,_,_=sekiz(58,66,176,180,('74°','106°'))
f1=sv(232,g+tx(30,56,'a',17,K)+tx(30,166,'b',17,K)+tx(330,126,'a // b',16,K,'end'))
# 2 üçgen: paralel çizgi
a,b,c=(160,52),(62,188),(312,188)
u=math.degrees(math.atan2(a[1]-b[1],b[0]-a[0]))%360   # A'dan B'ye
v=math.degrees(math.atan2(a[1]-c[1],c[0]-a[0]))%360   # A'dan C'ye
g=cok([a,b,c],'#fff')+dil(a,180,u,30)+dil(a,u,v,30,'#ecdcf4','#7b3fa0')+dil(a,v,360,30,AA,A)
g+=dil(b,0,u-180,30)+dil(c,v-180,180,30,AA,A)+ln(20,52,340,52,A,3)+cok([a,b,c],'none')
g+=et(a,180,u,46,'x',K,17)+et(a,u,v,46,'y','#7b3fa0',17)+et(a,v,360,46,'z',A,17)+et(b,0,u-180,45,'x',K,17)+et(c,v-180,180,45,'z',A,17)
f2=sv(236,g+tx(160,30,'A',17)+tx(48,194,'B',17)+tx(326,194,'C',17)+tx(180,224,'x + y + z = 180°',18,A))
# 3 dörtgen ailesi
def kutucuk(x,y,m,f='#fff'):return f'<rect x="{x}" y="{y}" width="150" height="34" rx="8" fill="{f}" stroke="{K}" stroke-width="1.6"/>'+tx(x+75,y+22,m,14)
g=kutucuk(105,6,'Yamuk',KA)+kutucuk(105,70,'Paralelkenar',KA)+kutucuk(14,138,'Dikdörtgen')+kutucuk(196,138,'Eşkenar dörtgen')+kutucuk(105,206,'Kare',AA)
g+=ln(180,40,180,70,K,2)+ln(150,104,89,138,K,2)+ln(210,104,271,138,K,2)+ln(89,172,150,206,K,2)+ln(271,172,210,206,K,2)
f3=sv(246,g)
# 4 köşegenler
def sek4(x,ps,m1,m2):
    p=[(x+a,b) for a,b in ps]
    return cok(p)+ln(*p[0],*p[2],A,2.4)+ln(*p[1],*p[3],'#7b3fa0',2.4)+tx(x+60,132,m1,14)+tx(x+60,151,m2,12,'#4b6a72')
g=sek4(30,[(0,100),(120,100),(120,30),(0,30)],'Dikdörtgen','köşegenler eşit')+sek4(210,[(0,66),(60,108),(120,66),(60,24)],'Eşkenar dörtgen','köşegenler dik')
f4=sv(160,g)

SEK=[('1',f1,'Paralel iki doğru ve bir kesen: dört açı 74 derece, dört açı 106 derece'),
('2',f2,'Üçgenin A köşesinden BC kenarına çizilen paralel ile iç açılar toplamının 180 derece olduğu görülüyor'),
('3',f3,'Yamuk, paralelkenar, dikdörtgen, eşkenar dörtgen ve kare arasındaki ilişki'),
('4',f4,'Dikdörtgenin eşit köşegenleri ile eşkenar dörtgenin dik köşegenleri')]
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

# ---------- ifadelerin denetimi ----------
assert 180-74==106 and 248//4==62 and 180-62==118 and 136//2==68 and 180-136==44 and 68+68+44==180 and 180-2*32==116
# ---------- yazı ----------
S='https://pdf.mustafaktoriyel.com'
OZ,TS=f'{AD}-konu-ozeti',f'{AD}-yeni-nesil-test'
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="6. sınıf geometrik şekiller konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Bu konuda açıları açıölçerle ölçmeden bulmayı öğreniyorsun. Birkaç temel kuralı bilirsen verilen tek bir açıdan başka birçok açıya ulaşırsın. Aşağıda konuyu adım adım anlattım; sonunda üç çözümlü örnek var. Veliler için de kısa bir ipucu: çocuğunuzdan cevabı değil, hangi kuralı kullandığını söylemesini isteyin.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Geometrik Şekiller – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Geometrik Şekiller – Yeni Nesil Test (PDF)</a></div>

<h2>Paralel iki doğru ve bir kesen</h2>
<p>Hiç kesişmeyen, aynı düzlemdeki iki doğruya paralel doğrular denir ve a // b biçiminde gösterilir. İkisini de farklı noktalarda kesen üçüncü doğru <strong>kesendir</strong>. Böylece 8 açı oluşur.</p>
{sek('1')}
<p>Doğrular paralelse bu 8 açıda en çok iki farklı ölçü görürsün ve ikisinin toplamı 180° olur. Açı çiftlerinin adları şöyle:</p>
<ul>
<li><strong>Yöndeş açılar:</strong> iki kesişimde aynı konumda dururlar (örneğin ikisi de sağ üstte).</li>
<li><strong>İç ters açılar:</strong> paralellerin arasında, kesenin farklı yanlarında ve farklı kesişimlerdedirler.</li>
<li><strong>Dış ters açılar:</strong> paralellerin dışında, kesenin farklı yanlarında ve farklı kesişimlerdedirler.</li>
</ul>
<p>Paralel doğrularda bu üç çiftin her birinde açılar eşittir.</p>

<h2>Üçgende iç ve dış açılar</h2>
<p>A köşesinden [BC] kenarına paralel bir doğru çiz. İç ters açılar sayesinde B ve C'deki açılar yukarı taşınır ve üç açı yan yana bir doğru açı oluşturur.</p>
{sek('2')}
<p>Bu yüzden <strong>her üçgenin iç açıları toplamı 180°</strong> olur. Bir kenarı uzattığında oluşan açı dış açıdır. Dış açı, yanındaki iç açıyı 180°’ye tamamlar ve öbür iki iç açının toplamına eşittir. Her köşeden birer dış açı alırsan toplamları 360° eder.</p>

<h2>Dörtgenler nasıl akraba olur?</h2>
<p>En az bir çift kenarı paralel olan dörtgen yamuktur. İki çift kenarı da paralelse paralelkenar olur. Paralelkenarın açıları dikse dikdörtgen, kenarları eşitse eşkenar dörtgen, ikisi birden sağlanırsa kare adını alır.</p>
{sek('3')}
<p>Yamuk ve paralelkenarda paralel kenarları birleştiren bir kenarın iki ucundaki açıların toplamı 180°’dir. Paralelkenarda karşılıklı açılar ayrıca eşittir.</p>

<h2>Köşegenler ne söyler?</h2>
<p>Köşegen, komşu olmayan iki köşeyi birleştiren doğru parçasıdır. Paralelkenarda köşegenler birbirini ortalar, yani kesişme noktası ikisini de ikiye böler.</p>
{sek('4')}
<p>Dikdörtgende köşegenler ayrıca eşittir. Eşkenar dörtgende birbirine diktir. Karede ise hem eşit hem diktir.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Doğrular paralel değilken yöndeş açıları eşit saymak.</li>
<li>Kesenin aynı yanındaki iki iç açıyı iç ters sanmak.</li>
<li>Dış açıyı iç açıdan 360°’ye tamamlamak.</li>
<li>Her paralelkenarın köşegenlerini eşit sanmak.</li>
<li>Açıyı kuraldan bulmak yerine şekle bakarak tahmin etmek.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Paralel iki doğru bir kesenle kesiliyor. Oluşan dört dar açının toplamı 248° ise geniş açılardan biri kaç derecedir?","Dar açıların dördü de eşittir: 248 ÷ 4 = 62. Geniş açı, dar açıyı 180°’ye tamamlar: 180 − 62 = 118.","118°")}
{ex(2,"Bir üçgenin bir köşesindeki dış açı 136°’dir. Bu köşeye komşu olmayan iki iç açı birbirine eşittir. Üçgenin iç açıları kaç derecedir?","Dış açı, komşu olmayan iki iç açının toplamıdır: 136 ÷ 2 = 68. Üçüncü iç açı dış açının bütünleridir: 180 − 136 = 44.","68°, 68° ve 44°")}
{ex(3,"ABCD dikdörtgeni biçimindeki bir kapıda köşegenler O noktasında kesişiyor. OAB açısı 32° ise AOB açısı kaç derecedir?","Köşegenler eşittir ve birbirini ortalar, bu yüzden |OA| = |OB| olur. AOB üçgeni ikizkenardır; OBA açısı da 32°’dir. 180 − 32 − 32 = 116.","116°")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetindeki kutuları sırayla oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Paralel olmayan doğrularda da yöndeş açı olur mu?</h3>
<p>Olur, çünkü yöndeşlik açıların konumunu anlatır. Ama doğrular paralel değilse bu açılar eşit olmaz.</p>
<h3>Kare aynı zamanda dikdörtgen midir?</h3>
<p>Evet. Karenin dört açısı diktir; üstelik kenarları da eşittir.</p>
<h3>Şekle bakıp açıyı tahmin edebilir miyim?</h3>
<p>Hayır. Sorulardaki şekiller ölçekli olmayabilir. Cevabı verilen bilgilerden ve kurallardan bul.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> açı türleri, ters açılar, bütünler açılar, doğru parçası ve çokgenin köşegeni.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["6. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: paralel doğrular ve kesen ----------
g,P,Q=sekiz(60,70,180,175,None,36)
o=g+et(P,0,60,58,'x',A,26)+et(Q,0,60,58,'x',A,26)+tx(30,56,'a',24,K)+tx(30,166,'b',24,K)+tx(310,132,'a // b',22,KK,'middle')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 360 250" width="420" height="292" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"6. Sınıf · Matematik","baslik":"Geometrik Şekiller","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"a // b: yöndeş açılar eşit","tema":"lgs"}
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
