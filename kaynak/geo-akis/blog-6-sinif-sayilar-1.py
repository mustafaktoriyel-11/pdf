"""6. Sınıf Çarpanlar ve Katlar: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-6-sinif-sayilar-1.py ; python3 araclar/gorsel.py 6-sinif-sayilar-1"""
import os,json,re,fcntl
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='6-sinif-sayilar-1'
ONIZ='/home/claude/is/yazi/6-sinif-sayilar-1/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='6. Sınıf Çarpanlar ve Katlar: Bölünebilmeden Asal Sayılara'
assert len(BASLIK)<=65 and BASLIK.startswith('6. Sınıf')
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
AM,AMZ='#a86400','#ffe6a8'

def bol(n):return [d for d in range(1,n+1) if n%d==0]
def ac(n):
    r,d=[],2
    while n>1:
        while n%d==0:r.append(d);n//=d
        d+=1
    return r
def rt(n):return sum(map(int,str(n)))

# ---------- sayısal ifadelerin denetimi ----------
assert bol(64)==[1,2,4,8,16,32,64] and [7*i for i in range(1,7)]==[7,14,21,28,35,42]
assert rt(5238)==18 and 5238%9==0 and 5238%3==0 and 5238%6==0 and 5238%2==0 and 5238%4!=0
assert ac(56)==[2,2,2,7] and ac(132)==[2,2,3,11]
assert min(n for n in range(1,200) if n%6==0 and n%10==0)==30
assert sorted(set(bol(30))&set(bol(45)))==[1,3,5,15]
assert rt(6258)==21 and next(k for k in range(100) if (6258+k)%9==0)==6 and 6258+6==6264
assert max(n for n in range(10,100) if n%6==0 and rt(n)==12)==84

# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def us(a,n,b=17):
    return f'{a}<tspan dy="{-b*.42:.1f}" font-size="{b*.72:.1f}">{str(n).replace("-","−")}</tspan><tspan dy="{b*.42:.1f}">&#8203;</tspan>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'

def daire(x,y,r,f,s=KK,w=1.8):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'

# 1 çarpan gökkuşağı (64)
g=''
xs=[30+i*50 for i in range(7)]
for i in range(3):
    a,b=xs[i],xs[6-i]
    g+=f'<path d="M{a} 100Q{(a+b)/2} {-44+i*40} {b} 100" fill="none" stroke="{[KK,K,AM][i]}" stroke-width="2.6"/>'
for i,(x,d) in enumerate(zip(xs,bol(64))):
    g+=daire(x,118,19,AMZ if d==8 else A)+tx(x,124,d,16)
g+=tx(180,164,'1×64 = 2×32 = 4×16 = 8×8 = 64',15)
f1=sv(176,g)
# 2 katlar: 7'şer sıçrama
g=ln(14,70,346,70,KOY,1.8)
for i in range(7):
    x=24+i*52
    g+=ln(x,64,x,76,KOY,1.6)+tx(x,96,7*i,16)
    if i<6:g+=f'<path d="M{x} 62Q{x+26} 14 {x+52} 62" fill="none" stroke="{K}" stroke-width="2.4"/>'+tx(x+26,30,'+7',12,K)
g+=tx(180,128,'7’nin katları: 7, 14, 21, 28, 35, 42, …',14)
f2=sv(140,g)
# 3 bölünebilme kuralları
g=''
for i,(n,k) in enumerate([('2','birler basamağı çift'),('3','rakamlar toplamı 3’ün katı'),('4','son iki basamak 4’ün katı ya da 00'),
        ('5','birler basamağı 0 ya da 5'),('6','hem 2’ye hem 3’e bölünür'),('9','rakamlar toplamı 9’un katı'),('10','birler basamağı 0')]):
    y=6+i*38
    g+=kut(8,y,48,32,K)+tx(32,y+22,n,17,'#fff')+kut(62,y,290,32,A if i%2==0 else '#fff')+tx(207,y+21,k,13)
f3=sv(276,g)
# 4 rakam toplamı
g=''
for i,r in enumerate('5238'):
    x=50+i*70
    g+=kut(x,8,52,52)+tx(x+26,44,r,28)
    if i<3:g+=tx(x+61,42,'+',20,K)
g+=tx(180,92,'= 18',24,AM)+tx(180,120,'18; 3’ün ve 9’un katıdır.',14)
f4=sv(132,g)
# 5 asal çarpanlar: bölme listesi
g=''
n=56
for i,d in enumerate(ac(56)+[None]):
    y=30+i*38
    g+=tx(150,y,n,20,KK,'end')
    if d:
        g+=daire(192,y-7,16,AMZ,AM,2)+tx(192,y-1,d,17,KOY)
        n//=d
g+=ln(170,8,170,190,KOY,2)+tx(180,222,'56 = 2 × 2 × 2 × 7',20)
f5=sv(234,g)
# 6 ortak kat: iki şerit
g=''
for j,(s,y,f) in enumerate([(6,30,A),(10,106,AMZ)]):
    g+=tx(8,y-10,f'{s}’nın katları' if s==6 else f'{s}’un katları',13,K,'start')
    liste=[s*i for i in range(1,(5 if s==10 else 5)+1)] if s==10 else [6,12,18,24,30]
    for i,v in enumerate(liste):
        x=8+i*70
        g+=kut(x,y,62,40,K if v==30 else f)+tx(x+31,y+26,v,18,'#fff' if v==30 else KK)
g+=tx(180,178,'İlk ortak kat: 30',17,AM)
f6=sv(190,g)

SEK=[('1',f1,'64 sayısının çarpan çiftleri yaylarla eşleştirilmiş: 1 ve 64, 2 ve 32, 4 ve 16, 8 ve 8'),
('2',f2,'Sayı doğrusunda 0’dan 42’ye yedişer sıçrayışlarla 7’nin katları'),
('3',f3,'2, 3, 4, 5, 6, 9 ve 10 ile bölünebilme kuralları tablosu'),
('4',f4,'5238 sayısının rakamları toplamı 18'),
('5',f5,'56 sayısının bölme listesiyle asal çarpanlarına ayrılması'),
('6',f6,'6 ve 10 sayılarının katları; ilk ortak kat 30')]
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="6. sınıf çarpanlar ve katlar konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Çarpanlar ve katlar, bir sayının hangi sayılardan oluştuğunu anlamanı sağlar. Bu yazıda çarpandan asal sayılara kadar adım adım ilerleyeceksin; sonunda üç çözümlü örnek var. Önce konu özetini açabilir, ardından 20 soruluk testle kendini deneyebilirsin.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Çarpanlar ve Katlar – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Çarpanlar ve Katlar – Yeni Nesil Test (PDF)</a></div>

<h2>Çarpan (bölen) nedir?</h2>
<p>Bir doğal sayıyı kalansız bölen doğal sayılara o sayının <strong>çarpanları</strong> ya da <strong>bölenleri</strong> denir. Çarpanlar çift çift gelir: biri küçükse eşi büyüktür. 1’den başlayıp eşleri yazarsan hiçbirini atlamazsın.</p>
{sek('1')}
<p>64’te 8 kendisiyle eşleşir ve listeye bir kez yazılır: 1, 2, 4, 8, 16, 32, 64.</p>

<h2>Katlar</h2>
<p>Bir sayıyı 1, 2, 3, 4, … ile çarptığında <strong>katlarını</strong> bulursun. Sayı doğrusunda bu, hep aynı uzunlukta sıçramak demektir.</p>
{sek('2')}
<p>Çarpanların bir sonu vardır. Katlar ise bitmez, çünkü her zaman bir sıçrayış daha yapabilirsin.</p>

<h2>Bölünebilme kuralları</h2>
<p>Bu kurallar, bölme işlemi yapmadan kalan olup olmadığını söyler.</p>
{sek('3')}
<p>5 238 sayısını deneyelim. Birler basamağı 8 olduğu için 2’ye bölünür; 5’e ve 10’a bölünmez. Son iki basamağı 38’dir ve 38, 4’ün katı değildir.</p>
{sek('4')}
<p>Rakamlar toplamı 18 olduğundan sayı 3’e ve 9’a bölünür. Hem 2’ye hem 3’e bölündüğü için 6’ya da bölünür.</p>

<h2>Asal sayılar ve asal çarpanlar</h2>
<p>Tam iki çarpanı olan doğal sayıya <strong>asal sayı</strong> denir: 2, 3, 5, 7, 11, 13, … 1’in tek çarpanı olduğu için 1 asal değildir. 2 ise çift olan tek asal sayıdır.</p>
<p>1’den büyük ve asal olmayan her doğal sayı, asal sayıların çarpımı olarak yazılabilir. Sayıyı 1 kalana kadar asal sayılara bölersin.</p>
{sek('5')}

<h2>Ortak kat ve ortak bölen</h2>
<p>İki sayının ikisine de kat olan sayılar <strong>ortak katlardır</strong>. İki listeyi yan yana yazınca ilk ortak katı görürsün.</p>
{sek('6')}
<p>İki sayıyı da bölen sayılar <strong>ortak bölenlerdir</strong>. 30 ile 45’in ortak bölenleri 1, 3, 5 ve 15’tir. 1’den başka ortak böleni olmayan iki sayıya <strong>aralarında asal</strong> denir. Örneğin 16 ile 21 aralarında asaldır; ikisinin de asal olması gerekmez.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Çarpan listesinde 1’i ya da sayının kendisini unutmak.</li>
<li>Bir sayının katları ile çarpanlarını karıştırmak.</li>
<li>3 ve 9 kuralında yalnız son rakama bakmak.</li>
<li>6 kuralında yalnız 2’yi ya da yalnız 3’ü denetlemek.</li>
<li>1’i asal sayı sanmak.</li>
<li>Asal çarpanlara ayırırken asal olmayan bir sayıda durmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"132 sayısının kaç farklı asal çarpanı vardır?","Sırayla asal sayılara böl: 132 = 2 × 66 = 2 × 2 × 33 = 2 × 2 × 3 × 11. Farklı asal sayılar 2, 3 ve 11’dir.","3")}
{ex(2,"6 258 sayısına en az kaç eklenirse sayı 9’a kalansız bölünür?","Rakamlar toplamı 6 + 2 + 5 + 8 = 21’dir. 21’den büyük ilk 9 katı 27 olduğundan 6 eklemek gerekir. 6 258 + 6 = 6 264 olur.","6")}
{ex(3,"Rakamlarının toplamı 12 olan ve 6’ya bölünen en büyük iki basamaklı sayı kaçtır?","Rakamları toplamı 12 olan sayılar 3’e bölünür. 6’ya bölünmeleri için çift olmaları da gerekir. Bu sayılar 48, 66 ve 84’tür.","84")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>
<p><strong>Velilere not:</strong> Çocuğunuzdan bir kuralı size örnekle anlatmasını isteyin. Günlük hayattaki sayılar (kapı numarası, fiş tutarı) kısa bir alıştırma için yeterlidir.</p>

<h2>Sık sorulan sorular</h2>
<h3>Çarpan ile bölen aynı şey mi?</h3>
<p>Evet. 6 × 7 = 42 olduğu için 6 sayısı 42’nin çarpanıdır; 42’yi kalansız böldüğü için de bölenidir.</p>
<h3>Her tek sayı asal mıdır?</h3>
<p>Hayır. Örneğin 45 tektir ama 5 ve 9 gibi başka çarpanları da vardır.</p>
<h3>Bir sayı kendisinin hem çarpanı hem katı olur mu?</h3>
<p>Evet. 9 = 9 × 1 olduğundan 9, kendisinin hem çarpanı hem de ilk katıdır.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> çarpım tablosu, kalanlı bölme ve basamak adları.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["6. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: 30'un çarpan ağacı ----------
o=''
for x1,y1,x2,y2 in ((175,40,95,120),(175,40,255,120),(255,120,200,204),(255,120,310,204)):o+=ln(x1,y1,x2,y2,KK,4)
for x,y,n,asal in ((175,40,30,0),(95,120,5,1),(255,120,6,0),(200,204,2,1),(310,204,3,1)):
    o+=daire(x,y,34,AMZ if asal else A,AM if asal else KK,3.5)+tx(x,y+11,n,30,KK)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"6. Sınıf · Matematik","baslik":"Çarpanlar ve Katlar","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"30 = 2 × 3 × 5","tema":"lgs"}
with open('/home/claude/is/konular.lock','w') as kilit:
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
