"""5. Sınıf Dikdörtgenin Çevresi ve Alanı: blog şekilleri, yazı html'i, json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-5-sinif-cevre-ve-alan.py ; python3 araclar/gorsel.py 5-sinif-cevre-ve-alan"""
import os,json,re,fcntl
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='5-sinif-cevre-ve-alan'
ONIZ='/home/claude/is/yazi/5-sinif-cevre-ve-alan/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='5. Sınıf Çevre ve Alan: Etrafını mı, İçini mi Ölçüyorsun?'
assert len(BASLIK)<=65 and BASLIK.startswith('5. Sınıf')
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
AMB,SARI,CIM='#a86400','#ffe6a8','#d5efd0'

def cevre(a,b):return 2*(a+b)
def alan(a,b):return len({(i,j) for i in range(a) for j in range(b)})

# ---------- sayısal ifadelerin denetimi ----------
assert cevre(7,3)==20 and cevre(4,4)==16==4*4
assert [(12-k,k) for k in range(1,7)]==[(11,1),(10,2),(9,3),(8,4),(7,5),(6,6)] and all(cevre(12-k,k)==24 for k in range(1,7))
assert alan(9,3)==27 and cevre(10,1)==cevre(6,5)==22 and (alan(10,1),alan(6,5))==(10,30)
assert alan(15,2)==alan(10,3)==alan(6,5)==30 and [cevre(15,2),cevre(10,3),cevre(6,5)]==[34,26,22]
assert alan(8,3)==alan(4,6)==24 and (cevre(8,3),cevre(4,6))==(22,20)
assert [(a,b) for a in range(1,29) for b in range(a,29) if cevre(a,b)==28 and a*b==40]==[(4,10)]
assert alan(10,6)//alan(2,2)==15
assert alan(6,6)==alan(9,4)==36 and (cevre(6,6),cevre(9,4))==(24,26)

# ---------- şekiller (360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def us(a,n,b=17):
    return f'{a}<tspan dy="{-b*.42:.1f}" font-size="{b*.72:.1f}">{str(n).replace("-","−")}</tspan><tspan dy="{b*.42:.1f}">&#8203;</tspan>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'

def iz(x,y,a,b,u,f=A,s='#6fa9b3',d=KK,w=2.4):
    g=''.join(f'<rect x="{x+i*u}" y="{y+j*u}" width="{u}" height="{u}" fill="{f}" stroke="{s}" stroke-width="1"/>' for i in range(a) for j in range(b))
    return g+f'<rect x="{x}" y="{y}" width="{a*u}" height="{b*u}" fill="none" stroke="{d}" stroke-width="{w}"/>'

# 1 çevre
g=f'<rect x="75" y="32" width="210" height="90" fill="{CIM}"/>'
g+=ln(75,32,285,32,K,6)+ln(285,32,285,122,AMB,6)+ln(285,122,75,122,K,6)+ln(75,122,75,32,AMB,6)
g+=tx(180,22,'7 m',17,K)+tx(180,146,'7 m',17,K)+tx(62,83,'3 m',17,AMB,'end')+tx(298,83,'3 m',17,AMB,'start')+tx(180,83,'bostan',16,'#3f7a3a')
g+=tx(180,176,'7 + 3 + 7 + 3 = 20 m',18)
f1=sv(188,g)
# 2 çevrenin yarısı
g=tx(180,20,'Çevre 24 cm → iki kenarın toplamı 12 cm',13)
for i,(a,b) in enumerate([(11,1),(10,2),(9,3),(8,4),(7,5),(6,6)]):
    y=34+i*34
    g+=kut(20,y,a*22,26,A,K,4)+kut(20+a*22,y,b*22,26,SARI,AMB,4)+tx(20+a*11,y+19,a,15)+tx(20+a*22+b*11,y+19,b,15)
    g+=tx(322,y+19,f'{a} ve {b}',12,'#4b6a72')
f2=sv(240,g)
# 3 birim kare
g=iz(45,30,9,3,30)+''.join(iz(45,30+j*30,9,1,30,SARI if j==1 else A) for j in range(3))
g+=''.join(tx(45+i*30+15,50,i+1,14) for i in range(9))
g+=tx(180,20,'bir sırada 9 kare',14,K)+tx(180,146,'3 sıra: 9 + 9 + 9 = 9 × 3 = 27',16)
f3=sv(158,g)
# 4 aynı çevre
g=tx(180,20,'İkisinin de çevresi 22 birim',15,AMB)
g+=iz(30,82,10,1,18,CIM)+tx(120,126,'10 × 1',15)+tx(120,148,'alan 10',16,K)
g+=iz(232,36,6,5,18,CIM)+tx(286,148,'6 × 5',15)+tx(286,170,'alan 30',16,K)
f4=sv(180,g)
# 5 aynı alan
g=tx(180,20,'Üçünün de alanı 30 birim kare',15,AMB)
g+=iz(75,34,15,2,14)+tx(180,82,'15 × 2 → çevre 34',14)
g+=iz(22,108,10,3,14)+tx(92,170,'10 × 3 → çevre 26',14)
g+=iz(232,98,6,5,14)+tx(274,188,'6 × 5 → çevre 22',14)
f5=sv(198,g)
# 6 kes birleştir
u=20
g=iz(12,50,4,3,u)+iz(92,50,4,3,u,SARI,'#d3ad5a')
g+=ln(92,36,92,124,'#c0392b',2.4)+tx(92,32,'✂',18,'#c0392b')
g+=ln(184,80,218,80,AMB,3)+f'<path d="M230 80l-13 -7v14z" fill="{AMB}"/>'
g+=iz(250,20,4,3,u)+iz(250,80,4,3,u,SARI,'#d3ad5a')
g+=tx(92,142,'8 × 3',15)+tx(92,162,'alan 24, çevre 22',13,'#4b6a72')
g+=tx(290,162,'4 × 6',15)+tx(290,182,'alan 24, çevre 20',13,'#4b6a72')
f6=sv(192,g)

SEK=[('1',f1,'7 metreye 3 metrelik bostanın etrafı: kenarların toplamı 20 metre'),
('2',f2,'Çevresi 24 santimetre olan dikdörtgenlerde iki kenarın toplamı 12 santimetre'),
('3',f3,'Her sırada 9 birim kare bulunan 3 sıralı dikdörtgen'),
('4',f4,'Çevreleri aynı, alanları farklı iki dikdörtgen'),
('5',f5,'Alanları 30 birim kare olan üç farklı dikdörtgen'),
('6',f6,'8 × 3 dikdörtgenin ikiye kesilip 4 × 6 olarak birleştirilmesi')]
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
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="5. sınıf dikdörtgenin çevresi ve alanı konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Bir resme çerçeve yaptırmakla bir odaya halı almak aynı şey değildir. Çerçeve resmin etrafını dolaşır. Halı ise odanın içini kaplar. İlkine <strong>çevre</strong>, ikincisine <strong>alan</strong> deriz. Aşağıda ikisini de şekillerle anlatıyorum. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Çevre ve Alan – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Çevre ve Alan – Yeni Nesil Test (PDF)</a></div>

<h2>Çevre nasıl bulunur?</h2>
<p><strong>Çevre, şeklin etrafını bir kez dolaşınca gidilen yoldur.</strong> Dikdörtgende karşılıklı kenarlar eşittir. Bu yüzden iki uzun ve iki kısa kenarı toplarsın.</p>
{sek('1')}
<p>Karenin dört kenarı da eşittir. Bir kenarı 4 cm olan karenin çevresi 4 × 4 = 16 cm olur. ABCD dikdörtgeninin çevresini kısaca <strong>Ç(ABCD)</strong> diye yazarız.</p>

<h2>Çevre belliyse kenarlar ne olabilir?</h2>
<p>Çevrenin yarısı, yan yana duran iki kenarın toplamıdır. Çevresi 24 cm olan bir dikdörtgende bu toplam 12 cm’dir. Kenarlar doğal sayıysa aşağıdaki altı dikdörtgeni bulursun. Sonuncusu karedir; kare de özel bir dikdörtgendir.</p>
{sek('2')}

<h2>Alan nedir?</h2>
<p><strong>Alan, bir şeklin içini kaplayan birim kare sayısıdır.</strong> Kareler arasında boşluk kalmamalı, kareler üst üste de gelmemeli.</p>
{sek('3')}
<p>Her sırada aynı sayıda kare vardır. Bu yüzden tek tek saymak yerine <strong>yan yana duran iki kenarı çarparız</strong>. Kenarlar santimetreyse alan <strong>santimetrekare (cm²)</strong>, metreyse <strong>metrekare (m²)</strong> olur. Kenarı 1 cm olan karenin alanı 1 cm²’dir. ABCD dikdörtgeninin alanını <strong>A(ABCD)</strong> diye yazarız.</p>

<h2>Aynı çevre, farklı alan</h2>
<p>Eşit uzunlukta iki iple farklı büyüklükte yerler çevirebilirsin. İnce uzun dikdörtgenin içi küçük kalır. Kenarlar birbirine yaklaştıkça alan büyür.</p>
{sek('4')}

<h2>Aynı alan, farklı çevre</h2>
<p>30 eş kareyi farklı dikdörtgenler hâlinde dizebilirsin. Kare sayısı değişmez ama etrafındaki yol değişir.</p>
{sek('5')}

<h2>Kes, birleştir: alan değişmez</h2>
<p>Bir kâğıdı kesip parçaları boşluk bırakmadan ve üst üste koymadan birleştirirsen kare eklenmez, kare kaybolmaz. Alan aynı kalır. Çevre ise değişebilir.</p>
{sek('6')}

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Çevre bulurken yalnız iki kenarı toplamak.</li>
<li>Alan sorusunda kenarları toplamak, çevre sorusunda çarpmak.</li>
<li>Alanın yanına cm, çevrenin yanına cm² yazmak.</li>
<li>Çevresi eşit şekillerin alanını da eşit sanmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>
{ex(1,"Bir dikdörtgenin çevresi 28 cm, alanı 40 cm². Kenarları doğal sayı ise kaç cm’dir?","Çevrenin yarısı 14 cm’dir. Toplamı 14, çarpımı 40 olan iki sayı ararız: 13 ile 1 (13), 12 ile 2 (24), 11 ile 3 (33), 10 ile 4 (40).","10 cm ve 4 cm")}
{ex(2,"10 cm’ye 6 cm’lik bir kart, kenarı 2 cm olan kare çıkartmalarla boşluksuz kaplanacak. Kaç çıkartma gerekir?","Kartın alanı 10 × 6 = 60 cm². Bir çıkartmanın alanı 2 × 2 = 4 cm². 60 ÷ 4 = 15.","15 çıkartma")}
{ex(3,"Bir oda 6 m × 6 m, öteki oda 9 m × 4 m. Hangisine daha çok halı, hangisine daha çok süpürgelik gerekir? Kapı boşluklarını sayma.","Halı alanla ilgilidir: 6 × 6 = 36 m² ve 9 × 4 = 36 m². Süpürgelik çevreyle ilgilidir: ilk odada 24 m, ikinci odada 9 + 4 + 9 + 4 = 26 m.","Halı eşit; süpürgelik 9 m × 4 m’lik odaya daha çok gerekir.")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetindeki kutuları sırayla oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Her soruda önce sor: Etrafı mı isteniyor, içi mi?</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Çocuğum çevre ile alanı karıştırıyor, ne yapabilirim?</h3>
<p>Evde somut bir nesne kullanın. Bir masanın kenarından parmağını yürütmesi çevredir. Masanın üstünü eş kâğıtlarla kaplaması alandır.</p>
<h3>Kare bir dikdörtgen midir?</h3>
<p>Evet. Kare, bütün kenarları eşit olan özel bir dikdörtgendir.</p>
<h3>Alanı büyük olanın çevresi de büyük müdür?</h3>
<p>Her zaman değil. 15 × 2 dikdörtgenin alanı 30, çevresi 34’tür. 6 × 6 karenin alanı 36 olduğu hâlde çevresi 24’tür.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> doğal sayılarda toplama, çarpma ve bölme; dikdörtgenin ve karenin kenar özellikleri.</p>
"""
Y=Y.replace(' × ','&nbsp;×&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["5. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: kareli dikdörtgen ----------
o=iz(55,70,6,4,40,A)+ln(55,70,295,70,AMB,9)+ln(295,70,295,230,AMB,9)+ln(295,230,55,230,AMB,9)+ln(55,230,55,70,AMB,9)
o+=tx(175,48,'çevre: etrafı',24,AMB)+tx(175,160,'alan: içi',28,KK)+tx(175,266,'6',24,K)+tx(30,158,'4',24,K)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 280" width="380" height="304" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"5. Sınıf · Matematik","baslik":"Çevre ve Alan","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"6 × 4 = 24 birim kare","tema":"lgs"}
with open('/home/claude/is/konular.lock','a') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    L=json.load(open(j,encoding='utf-8'))
    if not any(k['ad']==AD for k in L):
        t=open(j,encoding='utf-8').read().rstrip();assert t.endswith(']')
        yeni=t[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n'
        json.loads(yeni);open(j,'w',encoding='utf-8').write(yeni)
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
