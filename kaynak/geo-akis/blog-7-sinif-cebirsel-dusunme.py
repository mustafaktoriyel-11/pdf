"""7. Sınıf Cebirsel İfadeler, Denklem, Eşitsizlik, Algoritma: blog şekilleri, yazı html'i, json, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-7-sinif-cebirsel-dusunme.py ; python3 araclar/gorsel.py 7-sinif-cebirsel-dusunme"""
import os,json,re,fcntl
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='7-sinif-cebirsel-dusunme'
ONIZ='/home/claude/is/yazi/7-sinif-cebirsel-dusunme/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='7. Sınıf Cebir: Benzer Terimden Algoritmaya Adım Adım'
assert len(BASLIK)<=65 and BASLIK.startswith('7. Sınıf')
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
AMB,AZ='#a86400','#ffe6a8'

# ---------- sayısal ifadelerin denetimi ----------
NOK=range(-9,10)
assert all(4*(x+2)==4*x+8 for x in NOK)
assert all(9*m-4*m+2==5*m+2 for m in NOK)
assert [x for x in range(-99,99) if 6*x+9==45]==[6]
assert [x for x in range(-99,99) if 9*x-5==4*x+30]==[7]
assert [2*x+1<9 for x in (2,3,4,5)]==[True,True,False,False]
assert all(n+(n+1)+(n+2)==3*(n+1) for n in NOK)
assert all((7*a-3)+(3*a+7)==10*a+4 for a in NOK)
assert [t for t in range(0,39) if 38-t==14+t]==[12]
assert max(x for x in range(7,100) if 2*(x+6)<40)==13
assert all((-3*x>12)==(x<-4) for x in NOK)
def enbuyuk(a,b,c):
    en=a
    if b>en: en=b
    if c>en: en=c
    return en
assert enbuyuk(14,23,19)==23

# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def us(a,n,b=17):
    return f'{a}<tspan dy="{-b*.42:.1f}" font-size="{b*.72:.1f}">{str(n).replace("-","−")}</tspan><tspan dy="{b*.42:.1f}">&#8203;</tspan>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'

# 1 torbalar
g=''
for i in range(4):
    x=10+i*88
    g+=f'<path d="M{x+20} 24q18 8 36 0l-6 12q28 18 22 52q-4 14-34 14t-34-14q-6-34 22-52z" fill="{A}" stroke="{K}" stroke-width="1.8"/>'
    g+=tx(x+38,72,'x bilye',15)
    for j in range(2): g+=f'<circle cx="{x+27+j*22}" cy="124" r="9" fill="{AZ}" stroke="{AMB}" stroke-width="1.8"/>'
g+=tx(180,165,'4(x + 2) = 4x + 8',21,K)+tx(180,190,'4 torba: 4x bilye, açıkta 4 · 2 = 8 bilye',13,'#4b6a72')
f1=sv(200,g)
# 2 denklem basamakları
g=''
for i,m in enumerate(('6x + 9 = 45','6x = 36','x = 6')):
    y=8+i*76
    g+=kut(70,y,180,42,A if i==2 else '#fff')+tx(160,y+28,m,20)
for i,m in enumerate(('− 9','÷ 6')):
    y=8+i*76
    g+=f'<path d="M260 {y+24}q34 34 0 68" fill="none" stroke="{K}" stroke-width="2.2"/><path d="M257 {y+94}l13 -9v11z" fill="{K}"/>'+tx(312,y+56,m,19,AMB)+tx(312,y+74,'iki tarafa',11,'#4b6a72')
g+=tx(180,224,'Kontrol: 6 · 6 + 9 = 45',14,K)
f2=sv(234,g)
# 3 deneme kartları
g=tx(180,20,'2x + 1 &lt; 9',20)
for i,x in enumerate((2,3,4,5)):
    v=2*x+1; ok=v<9; px=8+i*88
    g+=kut(px,34,80,92,A if ok else '#fff')+tx(px+40,58,f'x = {x}',16)+tx(px+40,86,f'{v} &lt; 9',16,K if ok else '#8a6a6a')+tx(px+40,114,'✓ doğru' if ok else '✗ yanlış',13,'#12894f' if ok else '#d02a2a')
g+=tx(180,148,'Sınır 4’tür: çözüm x &lt; 4',15,AMB)
f3=sv(158,g)
# 4 ardışık üç sayı
def sutun(x0,boylar,isaret=None):
    g=''
    for i,h in enumerate(boylar):
        for j in range(h):
            renk=(AZ,AMB) if isaret==(i,j) else (A,K)
            g+=kut(x0+i*28,126-j*22,24,19,renk[0],renk[1],4)
    return g
g=sutun(20,(3,4,5),(2,4))+tx(62,170,'3 + 4 + 5',16)+tx(180,92,'→',30,AMB)+tx(180,116,'1 kare taşı',12,AMB)+sutun(240,(4,4,4),(0,3))+tx(282,170,'3 · 4',16)
g+=tx(180,204,'n + (n + 1) + (n + 2) = 3(n + 1)',18,K)
f4=sv(216,g)
# 5 en büyük sayı algoritması
g=''
for i,(m,v) in enumerate((('en ← a','en = 14'),('b &gt; en ise en ← b','en = 23'),('c &gt; en ise en ← c','en = 23'),('en’i yaz','çıktı: 23'))):
    y=40+i*48
    g+=kut(10,y,220,36,'#fff')+tx(22,y+24,f'{i+1}. {m}',15,KK,'start')+kut(250,y,100,36,A)+tx(300,y+23,v,14)
    if i<3: g+=ln(120,y+36,120,y+48,K,2)
g+=tx(180,24,'a = 14, b = 23, c = 19',16,AMB)
f5=sv(232,g)

SEK=[('1',f1,'Her birinde x bilye olan 4 torba ve her torbanın yanında 2 bilye: 4(x + 2) = 4x + 8'),
('2',f2,'6x + 9 = 45 denkleminin iki tarafa aynı işlem yapılarak çözülmesi'),
('3',f3,'2x + 1 < 9 eşitsizliğinde x yerine 2, 3, 4 ve 5 yazılarak deneme'),
('4',f4,'3, 4 ve 5 kareli sütunlardan bir kare taşınınca üç eşit sütun oluşuyor'),
('5',f5,'Üç sayının en büyüğünü bulan algoritmanın adım adım çalışması')]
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
def s(a,n):return f'{a}<sup>{str(n).replace("-","−")}</sup>'
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="7. sınıf cebirsel ifadeler, denklem, eşitsizlik ve algoritma konu özeti ve test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Cebirde bilmediğin ya da değişebilen bir sayının yerine harf yazarsın. Böylece bir kuralı tek satırla anlatabilir, bilinmeyeni adım adım bulabilirsin. Bu yazı 7. sınıf öğrencileri ve onlara eşlik eden veliler için: konuyu sırayla anlatıyorum, sonunda üç çözümlü örnek var.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Cebir ve Algoritma – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Cebir ve Algoritma – Yeni Nesil Test (PDF)</a></div>

<h2>Terim, katsayı ve benzer terim</h2>
<p>9m − 4m + 2 ifadesinde <strong>+ ve − ile ayrılan her parça bir terimdir</strong>. Harfin önündeki sayıya katsayı, harfsiz sayıya sabit terim denir. Burada katsayılar 9 ve −4, sabit terim 2’dir.</p>
<p>Harfli kısmı aynı olan terimler <strong>benzer terimdir</strong> ve birleşir: 9m − 4m + 2 = 5m + 2. Sabit terim 2, m’li terimle birleşmez.</p>

<h2>Parantezin önündeki sayı ne yapar?</h2>
<p>Parantezin önündeki sayı, içerideki her terimle çarpılır. Dört torbayı düşün: her torbada x bilye var, her torbanın yanında da 2 bilye duruyor.</p>
{sek('1')}
<p>4(x + 2) ile 4x + 8, x yerine hangi sayıyı yazarsan yaz aynı sonucu verir. Böyle ifadelere <strong>denk ifadeler</strong> denir.</p>

<h2>Denklem çözmek</h2>
<p>Denklem, iki tarafın eşit olduğunu söyler. Eşitliği bozmamak için <strong>bir tarafa ne yaparsan öbür tarafa da aynısını yaparsın</strong>. Bulduğun sayıyı denklemde yerine yazıp kontrol et.</p>
{sek('2')}
<p>İki tarafta da x varsa önce x’li terimleri bir tarafa topla. 9x − 5 = 4x + 30 denkleminde iki taraftan 4x çıkarırsan 5x − 5 = 30 olur. Buradan 5x = 35, x = 7 bulunur.</p>
<p>Problem çözerken dört adım izle: bilinmeyene harf ver, cümleyi denkleme çevir, çöz, sonucu sorunun cümlesinde dene.</p>

<h2>Eşitsizlik: çözüm tek sayı olmayabilir</h2>
<p>“Küçüktür” (&lt;), “büyüktür” (&gt;), “küçük ya da eşit” (≤) ve “büyük ya da eşit” (≥) işaretleriyle kurulan cümlelere eşitsizlik denir. 2x + 1 &lt; 9 eşitsizliğini birkaç sayıyla deneyelim.</p>
{sek('3')}
<p>Denemek fikir verir; bütün çözümleri bulmak için iki taraftan 1 çıkarıp 2’ye bölersin: x &lt; 4.</p>
<p>Dikkat: iki tarafı <strong>negatif bir sayıyla çarpar ya da bölersen eşitsizliğin yönü değişir</strong>. −3x &gt; 12 ise x &lt; −4 olur.</p>

<h2>Varsayımdan ispata</h2>
<p>3 + 4 + 5 = 12 ve 6 + 7 + 8 = 21. İkisi de ortadaki sayının 3 katı. Bu gözlem şimdilik bir <strong>varsayımdır</strong>: birkaç örnek, her zaman doğru olduğunu göstermez.</p>
{sek('4')}
<p>En küçük sayıya n dersen toplam n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1) olur. n hangi tam sayı olursa olsun sonuç ortadaki sayının 3 katıdır. İşte bu bir <strong>cebirsel ispattır</strong>.</p>

<h2>Algoritma</h2>
<p>Algoritma, bir işi yapmak için sırayla izlenen açık adımlardır. Günlük dille, sözde kodla ya da akış şemasıyla yazılabilir. Aşağıdaki algoritma üç sayının en büyüğünü bulur.</p>
{sek('5')}
<p>“en ← a” yazımı, a’nın değerini “en” adlı kutuya koy demektir. Her adımda kutudaki sayı yalnız daha büyüğü gelirse değişir.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>x’li terimle sabit terimi toplamak.</li>
<li>Parantezin önündeki sayıyı yalnız ilk terimle çarpmak.</li>
<li>Denklemde işlemi yalnız bir tarafa uygulamak.</li>
<li>Negatif sayıya bölerken eşitsizliğin yönünü unutmak.</li>
<li>Birkaç örneğe bakıp “ispatladım” demek.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"(7a − 3) + ▢ = 10a + 4 eşitliğinde kutuya hangi ifade gelmelidir?","Kutudaki ifade, 10a + 4 ile 7a − 3’ün farkıdır: 10a + 4 − (7a − 3) = 10a + 4 − 7a + 3.","3a + 7")}
{ex(2,"Bir rafta 38, diğerinde 14 kitap var. Birinci raftan ikinciye kaç kitap taşınırsa iki rafta eşit sayıda kitap olur?","Taşınan kitap sayısı t olsun: 38 − t = 14 + t. İki tarafa t ekle: 38 = 14 + 2t. Buradan 2t = 24, t = 12.","12 kitap")}
{ex(3,"Bir dikdörtgenin kısa kenarı 6 cm, uzun kenarı x cm’dir. Çevresi 40 cm’den küçükse x en büyük hangi tam sayı olabilir?","Çevre 2(x + 6) = 2x + 12 olur: 2x + 12 &lt; 40. Buradan 2x &lt; 28, x &lt; 14.","13")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>
<p><strong>Veliler için:</strong> Sonucu söylemek yerine “İki tarafa ne yaptın?” ve “Bulduğun sayıyı yerine yazınca oluyor mu?” diye sorun. Bu iki soru hatayı çocuğun kendisinin görmesini sağlar.</p>

<h2>Sık sorulan sorular</h2>
<h3>Harf her zaman x mi olmalı?</h3>
<p>Hayır. İstediğin harfi kullanabilirsin. Kitap sayısına k, yaşa y demek neyi aradığını hatırlatır.</p>
<h3>Denklem ile eşitsizliğin farkı nedir?</h3>
<p>Denklemde iki taraf eşittir; bu konudaki denklemlerin tek bir çözümü olur. Eşitsizlikte ise bir tarafın küçük ya da büyük olduğu söylenir ve çoğu zaman pek çok sayı çözümdür.</p>
<h3>Akış şemasındaki eşkenar dörtgen ne işe yarar?</h3>
<p>Karar adımını gösterir. İçindeki soruya verilen “evet” ya da “hayır” cevabına göre farklı bir yoldan devam edersin.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> tam sayılarda ve rasyonel sayılarda dört işlem, işlem önceliği, tek ve çift sayılar.</p>
"""
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["7. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: karolarla 2x + 3 = 11 ve akış okları ----------
def kr(x,y,w,m,f=A,s=K):return kut(x,y,w,44,f,s,8)+tx(x+w/2,y+30,m,22,s if s==AMB else KK)
o=kr(8,26,72,'x')+kr(86,26,72,'x')+''.join(kr(170+i*48,26,42,'1',AZ,AMB) for i in range(3))
o+=tx(175,104,'= 13',30,KK)
o+=f'<path d="M175 116v26" stroke="{K}" stroke-width="3.5"/><path d="M175 154l-9 -14h18z" fill="{K}"/>'
o+=kr(62,162,82,'x')+tx(174,194,'=',30,KK)+kr(204,162,84,'5',AZ,AMB)
o+=tx(175,238,'−3, sonra ÷2',20,K)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"7. Sınıf · Matematik","baslik":"Cebir ve Algoritma","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"<i>ax</i> + <i>b</i> = <i>c</i>","tema":"lgs"}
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
