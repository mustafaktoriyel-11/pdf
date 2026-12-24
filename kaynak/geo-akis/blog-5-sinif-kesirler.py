"""5. Sınıf Kesirler: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-5-sinif-kesirler.py ; flock /home/claude/is/gorsel.lock python3 araclar/gorsel.py 5-sinif-kesirler"""
import os,json,re,math,fcntl
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='5-sinif-kesirler'
ONIZ='/home/claude/is/yazi/5-sinif-kesirler/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='5. Sınıf Kesirler ve Yüzde: Ondalık Gösterimle Adım Adım'
assert len(BASLIK)<=65 and BASLIK.startswith('5. Sınıf')
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
AM,AMA,BOYA='#a86400','#ffe6a8','#6cc6d4'

# ---------- sayısal ifadelerin denetimi ----------
assert F(7,3)==2+F(1,3)
assert F(1,2)==F(2,4)==F(4,8) and F(14,21)==F(2,3)
assert F(1,4)==F(25,100)==F('0.25') and F(9,10)==F('0.9') and F(2,100)==F('0.02')
assert F(22,40)==F(11,20)==F(55,100)
assert F(11,25)==F('0.44') and F('0.44')>F('0.4')
assert F(5,12)<F(1,2)<F(4,7)<1<F(11,10)

# ---------- şekiller ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def kut(x,y,w,h,f=A,s=K,r=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def kes(x,y,a,b,s=20,r=KK):
    w=max(len(str(a)),len(str(b)))*s*.34+4
    return tx(x,y-s*.28,a,s,r)+ln(x-w,y,x+w,y,r,2)+tx(x,y+s*.98,b,s,r)
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'
def bar(x,y,w,h,n,dolu,f=BOYA):return ''.join(kut(x+i*w/n,y,w/n,h,f if i<dolu else '#fff') for i in range(n))

# 1 birim kesir: 6 şeritli kilim
def kilim(x,dolu):
    g=''.join(kut(x+i*24,10,24,96,BOYA if i<dolu else '#fff',KK) for i in range(6))
    return g+''.join(ln(x+5+i*9,106,x+5+i*9,116,AM,2) for i in range(16))
f1=sv(178,kilim(16,1)+kilim(200,4)+kes(88,146,1,6)+kes(272,146,4,6))
# 2 bileşik kesir: üçer bölmeli kalıplar
g=''
for i,d in enumerate((3,3,1)):
    g+=kut(8+i*118,8,108,74,'#f4ece2','#b99a78',10)+bar(14+i*118,16,96,58,3,d,'#a56f3b')
g+=tx(62,104,'1 bütün',13,K)+tx(180,104,'1 bütün',13,K)+kes(298,108,1,3,15,K)
g+=kes(125,154,7,3,24)+tx(178,162,'=',24)+tx(218,165,'2',32,AM)+kes(244,154,1,3,22,AM)
f2=sv(190,g)
# 3 kesir duvarı
g=''
for j,n in enumerate((2,4,8)):
    y=10+j*46
    g+=bar(12,y,288,40,n,n//2)+kes(332,y+20,n//2,n,15)
g+=ln(156,4,156,152,AM,3)
f3=sv(156,g)
# 4 dört eş karo: biri, ikincide 25 küçük parçaya bölünmüş
def karo(x,ince):
    g=''.join(kut(x+(i%2)*65,10+(i//2)*65,65,65,BOYA if i==0 else '#fff',KK) for i in range(4))
    if ince:
        for i in range(4):
            x0,y0=x+(i%2)*65,10+(i//2)*65
            g+=''.join(ln(x0+13*j,y0,x0+13*j,y0+65,KK,.6)+ln(x0,y0+13*j,x0+65,y0+13*j,KK,.6) for j in range(1,5))
    return g
g=karo(18,False)+karo(212,True)+tx(180,82,'→',24,AM)
g+=tx(83,160,'4 eş karo',13,K)+tx(277,160,'100 küçük kare',13,K)
g+=kes(48,190,1,4,19)+tx(92,196,'=',20)+kes(134,190,25,100,19)+tx(180,196,'=',20)+tx(232,197,'0,25',21)+tx(278,196,'=',20)+tx(322,197,'%25',21)
f4=sv(220,g)
# 5 yarıma ve 1'e göre yer
X=lambda v:24+float(v)*250
g=ln(10,62,346,62,KOY,1.8)+f'<path d="M356 62l-10 -5v10z" fill="{KOY}"/>'
for v,m in ((0,'0'),(1,'1')):
    g+=ln(X(v),50,X(v),74,KOY,2.4)+tx(X(v),96,m,18)
g+=ln(X(F(1,2)),50,X(F(1,2)),74,KOY,2.4)+kes(X(F(1,2)),98,1,2,15)
for v,a,b,r in ((F(5,12),5,12,K),(F(4,7),4,7,AM),(F(11,10),11,10,K)):
    g+=f'<circle cx="{X(v):.1f}" cy="62" r="6" fill="{r}"/>'+kes(round(X(v)+(-8 if v<F(1,2) else 8 if v<1 else 0),1),26,a,b,16,r)
f5=sv(128,g)

SEK=[('1',f1,'Altı eş şeritli iki kilim: birinde 1 şerit, ötekinde 4 şerit boyalı'),
('2',f2,'Üçer eş parçalı kalıplardan 7 parça: 2 bütün ve 1 parça'),
('3',f3,'Kesir duvarı: yarım, iki çeyrek ve dört sekizde bir aynı uzunlukta'),
('4',f4,'Dört eş karodan biri boyalı; her karo 25 küçük kareye bölününce 100 küçük karenin 25’i boyalı olur'),
('5',f5,'Sayı doğrusunda 5/12 yarımdan küçük, 4/7 yarımdan büyük, 11/10 ise 1’den büyük')]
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
def k(a,b):return f'<span style="display:inline-block;vertical-align:middle;text-align:center;line-height:1.15;font-size:.9em;margin:0 2px"><span style="display:block;border-bottom:1.5px solid currentColor;padding:0 3px">{a}</span><span style="display:block">{b}</span></span>'
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="5. sınıf Kesirler ve Yüzde konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Kesir, ondalık gösterim ve yüzde ayrı üç konu gibi görünür. Aslında üçü de bir bütünün ne kadarından söz ettiğimizi anlatır. Bu yazıda bunu adım adım göreceksin. Sonunda üç çözümlü örnek ve velilere kısa bir not var.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Kesirler ve Yüzde – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Kesirler ve Yüzde – Yeni Nesil Test (PDF)</a></div>

<h2>Birim kesir nedir?</h2>
<p>Bir bütünü eş parçalara ayır. Parçalardan <strong>bir tanesi birim kesirdir</strong>. Aşağıdaki kilim 6 eş şeride ayrılmış. Bir şerit kilimin {k(1,6)}’sıdır. Dört şerit ise 4 tane {k(1,6)}, yani {k(4,6)} eder.</p>
{sek('1')}
<p>Alttaki sayıya <strong>payda</strong> denir ve bütünün kaç eş parça olduğunu söyler. Üstteki sayı <strong>paydır</strong> ve kaç parça aldığını gösterir. Parçalar eş değilse bu şekilde kesir yazamazsın.</p>

<h2>Bileşik kesir ve tam sayılı kesir</h2>
<p>Parça sayısı bir bütünü geçebilir. Her kalıpta 3 eş parça olsun. Elinde 7 parça varsa {k(7,3)} yazarsın. Buna <strong>bileşik kesir</strong> denir. Pay ile payda eşitse de kesir bileşiktir.</p>
{sek('2')}
<p>7 parçanın 6’sı iki tam kalıp doldurur, 1 parça artar. Bunu 2{k(1,3)} diye yazarsın. Bu yazıma <strong>tam sayılı kesir</strong> denir.</p>

<h2>Denk kesirler</h2>
<p>Aşağıdaki üç şeridin boyu aynı. Boyalı yerler de aynı yerde bitiyor. Yalnız parça sayıları farklı. Bu yüzden {k(1,2)}, {k(2,4)} ve {k(4,8)} <strong>denk kesirlerdir</strong>.</p>
{sek('3')}
<ul>
<li><strong>Genişletme:</strong> pay ve paydayı aynı sayıyla çarparsın.</li>
<li><strong>Sadeleştirme:</strong> pay ve paydayı aynı sayıya bölersin. Örneğin {k(14,21)} kesrinde ikisini de 7’ye bölersen {k(2,3)} bulursun.</li>
</ul>
<p>Kullandığın sayı 0 olamaz. Pay ve paydaya aynı sayıyı eklemek ise kesri genişletmez.</p>

<h2>Ondalık gösterim ve yüzde</h2>
<p>Paydası 10 ya da 100 olan kesri virgülle de yazabilirsin: {k(9,10)} = 0,9 ve {k(2,100)} = 0,02 olur. <strong>Yüzde</strong> ise bütün 100 eş parçaya ayrılınca kaç parça alındığını söyler.</p>
<p>Bir zemin 4 eş karodan oluşsun ve 1 karo boyalı olsun. Her karoyu 25 küçük eş kareye bölersen 100 küçük kare elde edersin. Boyalı yer değişmez: {k(1,4)} yerine {k(25,100)} yazarsın.</p>
{sek('4')}
<p>Payda 10 ya da 100 değilse önce genişletmeyi veya sadeleştirmeyi dene.</p>

<h2>Kesirleri karşılaştırma</h2>
<ul>
<li><strong>Paydalar eşitse</strong> payı büyük olan kesir büyüktür.</li>
<li><strong>Birim kesirlerde</strong> paydası küçük olan büyüktür. Bütün az parçaya bölününce her parça büyük kalır.</li>
<li><strong>Paydalar farklıysa</strong> yarıma ve 1’e bakmak çoğu zaman yeter.</li>
</ul>
{sek('5')}
<p>Farklı biçimde yazılmış sayıları sıralarken hepsini aynı biçime çevir. Sayı doğrusunda sağda duran sayı daha büyüktür.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Eş olmayan parçaları sayıp kesir yazmak.</li>
<li>{k(2,100)} kesrini 0,2 diye yazmak. Doğrusu 0,02’dir.</li>
<li>Paydası büyük olan birim kesri daha büyük sanmak.</li>
<li>Virgülden sonraki rakam sayısına bakıp büyüklüğe karar vermek. 0,8 ile 0,80 aynı sayıdır.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Bir otoparkta 40 eş park yeri var, 22’sinde araba duruyor. Otoparkın yüzde kaçı dolu?",f"Dolu kısım {k(22,40)} kesridir. Pay ve paydayı 2’ye bölersen {k(11,20)} olur. Şimdi 5 ile genişlet: {k(55,100)}.","%55")}
{ex(2,f"{k(11,25)} mi büyüktür, 0,4 mü?",f"{k(11,25)} kesrini 4 ile genişlet: {k(44,100)} = 0,44. 0,4 ise 0,40 demektir. 0,44 daha büyüktür.",k(11,25)+" büyüktür.")}
{ex(3,f"{k(4,7)}, {k(11,10)} ve {k(5,12)} kesirlerini küçükten büyüğe sırala.",f"5, 12’nin yarısından azdır; {k(5,12)} yarımdan küçüktür. 4, 7’nin yarısından çoktur ama 7’den azdır; {k(4,7)} yarım ile 1 arasındadır. {k(11,10)} ise 1’den büyüktür.",f"{k(5,12)} &lt; {k(4,7)} &lt; {k(11,10)}")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Velilere kısa not</h2>
<p>Çocuğunuza cevabı söylemeden önce “Bütün hangisi, kaç eş parçaya ayrılmış?” diye sorun. Ekmek, kâğıt şerit ya da bozuk para ile denemek işini kolaylaştırır. Takıldığı yerde kuralı tekrar ettirmek yerine şekil çizdirin.</p>

<h2>Sık sorulan sorular</h2>
<h3>Yüzde her zaman 100 tane nesne mi demektir?</h3>
<p>Hayır. %25, bütünün 100 eş parçasından 25’i kadar demektir. Bütün 4 eş parçaysa bunlardan 1’i de %25 eder.</p>
<h3>Bileşik kesir 1’den küçük olabilir mi?</h3>
<p>Hayır. Bileşik kesir 1’e eşit ya da 1’den büyüktür.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> doğal sayılarda çarpma ve bölme, bir bütünü eş parçalara ayırma, yarım ve çeyrek.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["5. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: dörtte üç pizza ----------
o=''
cx,cy,r=175,108,92
o+=f'<circle cx="{cx}" cy="{cy}" r="{r+10}" fill="#f4ece2" stroke="#d9c4a4" stroke-width="2"/>'
for i in range(4):
    a,b=[2*math.pi*t/4-math.pi/2 for t in (i,i+1)]
    dolu=i<3
    o+=(f'<path d="M{cx} {cy}L{cx+r*math.cos(a):.1f} {cy+r*math.sin(a):.1f}A{r} {r} 0 0 1 {cx+r*math.cos(b):.1f} {cy+r*math.sin(b):.1f}Z" '
        f'fill="{"#ffd98a" if dolu else "#fff"}" stroke="{"#c98a3c" if dolu else "#d9c4a4"}" stroke-width="4"/>')
    if dolu:
        m=(a+b)/2
        for dr,da in ((.62,-.3),(.4,.3),(.75,.2)):
            o+=f'<circle cx="{cx+r*dr*math.cos(m+da):.1f}" cy="{cy+r*dr*math.sin(m+da):.1f}" r="9" fill="#c8402f"/>'
o+=kes(52,232,3,4,24)+tx(175,244,'0,75',32,K)+tx(298,244,'%75',32,AM)+tx(105,242,'=',26)+tx(238,242,'=',26)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 262" width="400" height="299" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"5. Sınıf · Matematik","baslik":"Kesirler ve Yüzde","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"Kalan dilim: 1/4 = %25","tema":"lgs"}
with open('/home/claude/is/konular.lock','a') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    L=json.load(open(j,encoding='utf-8'))
    if not any(k_['ad']==AD for k_ in L):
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
