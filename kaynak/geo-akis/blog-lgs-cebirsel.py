"""8. Sınıf LGS Cebirsel İfadeler ve Özdeşlikler: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-cebirsel.py ; python3 araclar/gorsel.py lgs-cebirsel"""
import os,json,re,fcntl
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='lgs-cebirsel'
ONIZ='/home/claude/is/yazi/cebirsel/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='LGS Cebirsel İfadeler: Özdeşlikler ve Çarpanlara Ayırma'
assert len(BASLIK)<=65
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
# ---------- yazıdaki eşitliklerin denetimi ----------
def es(f,g):
    for a in range(-6,7):
        for b in range(-6,7): assert f(a,b)==g(a,b),(a,b)
es(lambda x,y:8*x-3+2*x+10,lambda x,y:10*x+7)
es(lambda x,y:4*x*(x+3),lambda x,y:4*x*x+12*x)
es(lambda x,y:(x+4)*(x+1),lambda x,y:x*x+5*x+4)
es(lambda x,y:(x+y)**2,lambda x,y:x*x+2*x*y+y*y)
es(lambda x,y:(x-y)**2,lambda x,y:x*x-2*x*y+y*y)
es(lambda x,y:x*x-y*y,lambda x,y:(x-y)*(x+y))
es(lambda x,y:14*x+35,lambda x,y:7*(2*x+5))
es(lambda x,y:x*x+18*x+81,lambda x,y:(x+9)**2)
es(lambda x,y:49*x*x-4,lambda x,y:(7*x-2)*(7*x+2))
es(lambda x,y:(x+6)**2-x*(x+10),lambda x,y:2*x+36)
es(lambda x,y:2*x*x-50,lambda x,y:2*(x-5)*(x+5))
assert 75**2-25**2==(75-25)*(75+25)==5000

# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    m=re.sub(r'\^(\d)',lambda g:f'<tspan dy="{-b*.42:.1f}" font-size="{b*.72:.1f}">{g[1]}</tspan><tspan dy="{b*.42:.1f}">&#8203;</tspan>',m)
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kut(x,y,w,h,f=A,s=K,r=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'
S2,AM='#ffe6a8','#a86400'

# 1 benzer terimler
g=''
for i,(m,f) in enumerate([('8x',A),('−3',S2),('+2x',A),('+10',S2)]):
    g+=kut(14+i*86,10,74,42,f,K if f==A else AM,9)+tx(51+i*86,38,m,20)
g+=tx(180,82,'x’li terimler: 8x + 2x = 10x',15,K)+tx(180,108,'sabit terimler: −3 + 10 = 7',15,AM)+tx(180,146,'10x + 7',24)
f1=sv(158,g)
# 2 dağılma
g=kut(50,34,200,84)+kut(250,34,90,84,S2)+tx(150,24,'x',18)+tx(295,24,'3',18)+tx(28,82,'4x',18)+tx(150,83,'4x^2',22)+tx(295,83,'12x',22,AM)
g+=tx(195,152,'4x(x + 3) = 4x^2 + 12x',18)
f2=sv(164,g)
# 3 iki terimlilerin çarpımı: tablo
g=''
for j,a in enumerate(('x','+4')):g+=tx(46,77+j*52,a,19)
for i,b in enumerate(('x','+1')):g+=tx(132+i*110,30,b,19)
for i,j,m in ((0,0,'x^2'),(1,0,'x'),(0,1,'4x'),(1,1,'4')):
    g+=kut(77+i*110,45+j*52,110,52,A if i==j else '#fff')+tx(132+i*110,78+j*52,m,21)
g+=tx(180,182,'(x + 4)(x + 1) = x^2 + 5x + 4',18)
f3=sv(194,g)
# 4 toplamın karesi
g=kut(60,32,160,160)+kut(220,32,70,160,'#fff')+kut(60,192,160,70,'#fff')+kut(220,192,70,70,S2)
g+=tx(140,22,'x',18)+tx(255,22,'y',18,AM)+tx(40,118,'x',18)+tx(40,233,'y',18,AM)
g+=tx(140,121,'x^2',28)+tx(255,119,'xy',21,K)+tx(140,234,'xy',21,K)+tx(255,235,'y^2',22,AM)
g+=tx(180,294,'(x + y)^2 = x^2 + 2xy + y^2',18)
f4=sv(306,g)
# 5 iki kare farkı: iki yamuk
g=f'<path d="M20 34H190L132 92H78Z" fill="none"/>'
g=f'<polygon points="30,34 170,34 170,94 90,94" fill="{A}" stroke="{K}" stroke-width="1.6"/><polygon points="30,34 90,94 90,174 30,174" fill="{S2}" stroke="{K}" stroke-width="1.6"/>'
g+=f'<rect x="90" y="94" width="80" height="80" fill="none" stroke="#8aa3a9" stroke-width="1.6" stroke-dasharray="5 4"/>'
g+=tx(100,24,'a',18)+tx(14,110,'a',18)+tx(130,141,'b^2',20,'#6b868d')+tx(130,193,'b',17,'#6b868d')+tx(186,139,'b',17,'#6b868d')
g+=tx(272,88,'a^2 − b^2',21)+tx(272,122,'=',20)+tx(272,156,'(a − b)(a + b)',18)
f5=sv(204,g)
# 6 ortak çarpan
g=tx(110,30,'14x',22)+tx(250,30,'+ 35',22)
g+=tx(110,66,'7 · 2 · x',18,K)+tx(250,66,'7 · 5',18,K)
g+=f'<ellipse cx="78.5" cy="60" rx="10.5" ry="18" fill="none" stroke="{AM}" stroke-width="2.4"/><ellipse cx="234" cy="60" rx="10.5" ry="18" fill="none" stroke="{AM}" stroke-width="2.4"/>'
g+=tx(180,108,'ortak çarpan: 7',15,AM)+tx(180,146,'14x + 35 = 7(2x + 5)',21)
f6=sv(158,g)

SEK=[('1',f1,'8x − 3 + 2x + 10 ifadesinde benzer terimlerin toplanması'),
('2',f2,'4x ile x + 3 çarpımının iki parçalı dikdörtgenle gösterimi'),
('3',f3,'x + 4 ile x + 1 çarpımının tablo ile gösterimi'),
('4',f4,'Kenarı x + y olan karenin dört parçaya ayrılması'),
('5',f5,'Kenarı a olan kareden kenarı b olan köşe karenin çıkarılması'),
('6',f6,'14x + 35 ifadesinde ortak çarpanın bulunması')]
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
def cb(m):return re.sub(r'\^(\d)',r'<sup>\1</sup>',m)
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="8. sınıf LGS cebirsel ifadeler ve özdeşlikler konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Cebirsel ifadelerde harf, henüz bilmediğin ya da değişebilen bir sayının yerini tutar. Özdeşlikleri ezberlemeden önce alan modelleriyle görürsen hangi terimin nereden geldiğini unutmazsın. Aşağıda konuyu adım adım anlatıyorum; sonunda üç çözümlü örnek var. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Cebirsel İfadeler ve Özdeşlikler – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Cebirsel İfadeler ve Özdeşlikler – Yeni Nesil Test (PDF)</a></div>

<h2>Terim, katsayı ve benzer terim</h2>
<p>Bir ifadede + ve − işaretleriyle ayrılan parçaların her biri <strong>terimdir</strong>. Terimdeki sayı çarpanı <strong>katsayıdır</strong>; harf içermeyen terime <strong>sabit terim</strong> denir. Değişkeni ve üssü aynı olan terimler <strong>benzer terimlerdir</strong> ve yalnız onlar toplanır.</p>
{sek('1')}
<p>İşaret, terimle birlikte gider. Bu ifadede sabit terimlerden biri 3 değil, −3’tür.</p>

<h2>Tek terimli ile çarpma</h2>
<p>Parantezin önündeki terim, içerideki <strong>her terimle</strong> çarpılır. Dikdörtgenin toplam alanı, iki parçanın alanları toplamıdır.</p>
{sek('2')}

<h2>İki terimlileri çarpma</h2>
<p>Birinci çarpanın her terimini ikinci çarpanın her terimiyle çarp. Dört çarpım elde edersin; sonra benzer terimleri birleştirirsin.</p>
{sek('3')}

<h2>Toplamın ve farkın karesi</h2>
<p><strong>Özdeşlik</strong>, içindeki harflere hangi sayıyı verirsen ver doğru kalan eşitliktir. Kenarı x + y olan kareyi parçalarsan bir x<sup>2</sup>, bir y<sup>2</sup> ve <strong>iki tane</strong> xy görürsün.</p>
{sek('4')}
<p>Farkın karesinde orta terim eksi, son terim yine artıdır: <strong>(x − y)<sup>2</sup> = x<sup>2</sup> − 2xy + y<sup>2</sup></strong>.</p>

<h2>İki kare farkı</h2>
<p>Büyük kareden köşedeki küçük kareyi çıkar. Kalan alan iki eş yamuğa ayrılır. Yamuklardan biri çevrilip diğerinin yanına konursa kenarları a − b ve a + b olan bir dikdörtgen oluşur.</p>
{sek('5')}

<h2>Çarpanlara ayırma</h2>
<p>Çarpanlara ayırmak, toplam ya da fark biçimindeki bir ifadeyi <strong>çarpım biçiminde</strong> yazmaktır. İlk iş olarak her terimde bulunan ortak çarpanı ara.</p>
{sek('6')}
<p>Ortak çarpandan sonra özdeşliklere bak:</p>
<ul>
<li><strong>Tam kare:</strong> baştaki ve sondaki terim kare, ortadaki terim köklerin çarpımının 2 katıysa. x<sup>2</sup> + 18x + 81 = (x + 9)<sup>2</sup></li>
<li><strong>İki kare farkı:</strong> iki kare arasında eksi varsa. 49x<sup>2</sup> − 4 = (7x − 2)(7x + 2)</li>
</ul>
<p>Sonucu çarparak kontrol et. İlk ifadeye dönemiyorsan bir yerde işaret ya da terim kaçmıştır.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>x ile x<sup>2</sup> terimlerini benzer sanıp toplamak.</li>
<li>Eksi bir çarpanı parantezin yalnız ilk terimine dağıtmak.</li>
<li>(x + y)<sup>2</sup> yerine yalnız x<sup>2</sup> + y<sup>2</sup> yazmak.</li>
<li>Farkın karesinde son terimi eksi yazmak.</li>
<li>Ortak çarpanı alırken parantezde kalması gereken 1’i unutmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"75<sup>2</sup> − 25<sup>2</sup> işleminin sonucunu kareleri hesaplamadan bul.","İki kare farkı: (75 − 25) · (75 + 25) = 50 · 100.","5000")}
{ex(2,"(x + 6)<sup>2</sup> − x(x + 10) ifadesini sadeleştir.","Önce iki parçayı ayrı aç: x<sup>2</sup> + 12x + 36 ve x<sup>2</sup> + 10x. İkincisini çıkarırken iki terimin de işareti değişir: x<sup>2</sup> + 12x + 36 − x<sup>2</sup> − 10x.","2x + 36")}
{ex(3,"2x<sup>2</sup> − 50 ifadesini çarpanlarına ayır.","Ortak çarpan 2’dir: 2(x<sup>2</sup> − 25). Parantezin içi iki kare farkıdır: x<sup>2</sup> − 5<sup>2</sup>.","2(x − 5)(x + 5)")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Özdeşlik ile denklem arasındaki fark nedir?</h3>
<p>Özdeşlik harfin her değeri için doğrudur. Denklem ise yalnız bazı değerler için sağlanır.</p>
<h3>Özdeşliği unutursam ne yapabilirim?</h3>
<p>Kareyi aynı parantezin iki kez çarpımı olarak yaz ve her terimi her terimle çarp.</p>
<h3>Çarpanlara ayırmaya nereden başlamalıyım?</h3>
<p>Önce ortak çarpana bak, sonra tam kare ya da iki kare farkı olup olmadığını kontrol et.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> tam sayılarla dört işlem, çarpmanın toplama üzerine dağılma özelliği, üslü gösterim, kare ve dikdörtgenin alanı.</p>
"""
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: kenarı a + b olan kare ----------
def kp(x,y,w,h,f):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{KK}" stroke-width="2.5"/>'
def it(x,y,m,b,r=KK):return tx(x,y,m,b,r)
o=kp(70,34,140,140,'#d4eef2')+kp(210,34,66,140,'#eef9fb')+kp(70,174,140,66,'#eef9fb')+kp(210,174,66,66,'#4fb3c4')
o+=it(140,24,'a',24)+it(243,24,'b',24,K)+it(48,112,'a',24)+it(48,215,'b',24,K)
o+=it(140,116,'a^2',38)+it(243,113,'ab',26,K)+it(140,216,'ab',26,K)+it(243,217,'b^2',28)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Cebirsel İfadeler","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"(<i>a</i> + <i>b</i>)<sup>2</sup> = <i>a</i><sup>2</sup> + 2<i>ab</i> + <i>b</i><sup>2</sup>","tema":"lgs"}
with open('/home/claude/is/konular.lock','a') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    L=json.load(open(j,encoding='utf-8'))
    if not any(k['ad']==AD for k in L):
        t=open(j,encoding='utf-8').read().rstrip();assert t.endswith(']')
        open(j,'w',encoding='utf-8').write(t[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
    json.load(open(j,encoding='utf-8'))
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
