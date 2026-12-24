"""8. Sınıf LGS Çarpanlar ve Katlar: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-carpanlar.py ; python3 araclar/gorsel.py lgs-carpanlar"""
import os,json,re,fcntl
from math import gcd
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='lgs-carpanlar'
ONIZ='/home/claude/is/yazi/carpanlar/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='LGS Çarpanlar ve Katlar: EBOB mu EKOK mu, Nasıl Anlarsın?'
assert len(BASLIK)<=65
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'


def bol(n): return [d for d in range(1,n+1) if n%d==0]
def ekok(a,b): return a*b//gcd(a,b)
def carp(L):
    r=1
    for x in L: r*=x
    return r
def asalmi(n): return len(bol(n))==2

# ---------- sayısal ifadelerin denetimi ----------
assert bol(32)==[1,2,4,8,16,32]
assert carp([2,3,3,7])==126 and carp([2,3,5,5])==150 and carp([2,2,3,11])==132
assert bol(20)==[1,2,4,5,10,20] and bol(28)==[1,2,4,7,14,28] and gcd(20,28)==4
assert ekok(9,15)==45 and ekok(9,15)!=9*15
assert gcd(16,25)==1 and gcd(18,33)==3
assert gcd(80,60)==20==2**2*5 and ekok(80,60)==240==2**4*3*5 and 80==2**4*5 and 60==2**2*3*5
assert [d for d in bol(84) if d%6==0]==[6,12,42,84]
assert [n for n in range(101,150) if n%14==0 and n%21==0]==[126] and ekok(14,21)==42
assert [(a,40//a) for a in range(2,7) if 40%a==0 and gcd(a,40//a)==1]==[(5,8)]

# ---------- şekiller ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def us(a,n,b=17):
    return f'{a}<tspan dy="{-b*.42:.1f}" font-size="{b*.72:.1f}">{str(n).replace("-","−")}</tspan><tspan dy="{b*.42:.1f}">&#8203;</tspan>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'


# 1 çarpan çiftleri
g=''
for i,(a,b) in enumerate([(1,32),(2,16),(4,8)]):
    assert a*b==32
    y=8+i*50
    g+=kut(60,y,70,38,A)+tx(95,y+26,a,19)+tx(180,y+26,'·',24)+kut(230,y,70,38,'#fff')+tx(265,y+26,b,19)
g+=tx(180,178,'çarpanlar: 1, 2, 4, 8, 16, 32',15)
f1=sv(190,g)
# 2 çarpan ağacı 126
def yuv(x,y,n):
    if asalmi(n): return f'<circle cx="{x}" cy="{y}" r="19" fill="#ffe6a8" stroke="#a86400" stroke-width="2"/>'+tx(x,y+6,n,17,KOY)
    return kut(x-27,y-18,54,36,A)+tx(x,y+6,n,18)
g=ln(180,26,110,86)+ln(180,26,250,86)+ln(110,86,70,146)+ln(110,86,150,146)+ln(150,146,120,206)+ln(150,146,180,206)
for x,y,n in ((180,26,126),(110,86,14),(250,86,9),(70,146,2),(150,146,7)):
    pass
g=ln(180,26,100,86)+ln(180,26,260,86)+ln(100,86,60,146)+ln(100,86,140,146)+ln(260,86,220,146)+ln(260,86,300,146)
for x,y,n in ((180,26,126),(100,86,14),(260,86,9),(60,146,2),(140,146,7),(220,146,3),(300,146,3)):
    g+=yuv(x,y,n)
assert 14*9==126
f2=sv(174,g)
# 3 bölme listesi 150
g='';n=150
for i,d in enumerate([2,3,5,5,None]):
    y=30+i*34
    g+=tx(150,y,n,20,KK,'end')
    if d: g+=tx(190,y,d,20,K);assert n%d==0;n//=d
assert n==1
g+=ln(168,8,168,174,KOY,2)
f3=sv(182,g)
# 4 EBOB kümeleri 20, 28
g=f'<circle cx="135" cy="115" r="98" fill="{A}" fill-opacity=".8" stroke="{K}" stroke-width="2"/><circle cx="225" cy="115" r="98" fill="#ffe6a8" fill-opacity=".55" stroke="#a86400" stroke-width="2"/>'
g+=tx(80,14,'20',17,K)+tx(280,14,'28',17,'#a86400')
for x,y,m in ((80,85,5),(72,120,10),(88,155,20),(280,85,7),(288,120,14),(272,155,28),(180,80,1),(180,112,2),(180,148,4)):
    g+=tx(x,y,m,19,KOY)
g+=f'<circle cx="180" cy="141" r="17" fill="none" stroke="{KK}" stroke-width="2.6"/>'+tx(180,238,'EBOB(20, 28) = 4',17)
f4=sv(248,g)
# 5 katlar 9, 15
g=''
for y,adim,ad in ((8,9,'9’un katları'),(84,15,'15’in katları')):
    g+=tx(12,y+14,ad,14,'#4b6a72','start')
    for i in range(5):
        v=adim*(i+1);x=12+i*68;es=v==45
        g+=kut(x,y+22,60,38,K if es else A)+tx(x+30,y+47,v,18,'#fff' if es else KK)
g+=tx(180,172,'ilk ortak kat: 45',16)
f5=sv(184,g)
# 6 aralarında asal
def sira(y,a,b,iyi):
    o=sorted(set(bol(a))&set(bol(b)))
    return (kut(16,y,56,36,A)+tx(44,y+25,a,18)+kut(80,y,56,36,'#ffe6a8','#a86400')+tx(108,y+25,b,18)
            +tx(152,y+16,'ortak çarpan: '+', '.join(map(str,o)),14,KK,'start')+tx(152,y+35,'aralarında asal' if iyi else 'aralarında asal değil',14,'#12894f' if iyi else '#b3261e','start'))
f6=sv(112,sira(8,16,25,True)+sira(64,18,33,False))

SEK=[('1',f1,'32 sayısının çarpan çiftleri'),
('2',f2,'126 sayısının çarpan ağacı'),
('3',f3,'150 sayısının asal sayılara bölünerek asal çarpanlarına ayrılması'),
('4',f4,'20 ve 28 sayılarının çarpanları ve ortak çarpanları'),
('5',f5,'9 ve 15 sayılarının katları ve ilk ortak kat'),
('6',f6,'16 ile 25 aralarında asal, 18 ile 33 aralarında asal değil')]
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
def s(a,n):return f'{a}<sup>{n}</sup>'
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="8. sınıf LGS çarpanlar ve katlar konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Çarpanlar ve katlar konusunda işlemler zor değildir; çoğu öğrenci “Burada EBOB mu, EKOK mu?” sorusunda takılır. Aşağıda konuyu adım adım anlatıyorum ve bu kararı nasıl vereceğini gösteriyorum. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Çarpanlar ve Katlar – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Çarpanlar ve Katlar – Yeni Nesil Test (PDF)</a></div>

<h2>Bir sayının çarpanları</h2>
<p>Bir pozitif tam sayıyı kalansız bölen pozitif tam sayılar o sayının <strong>çarpanlarıdır</strong>. Hiçbirini atlamamak için çarpanları ikişer ikişer yaz: 1’den başla ve çarpımı sayıyı veren eşleri bul.</p>
{sek('1')}

<h2>Asal sayılar ve asal çarpanlar</h2>
<p>Yalnız iki pozitif çarpanı olan sayılar <strong>asaldır</strong>: 2, 3, 5, 7, 11, 13… 1’in tek çarpanı olduğu için 1 asal değildir. 2 ise çift olan tek asal sayıdır.</p>
<p>Bir sayının asal çarpanlarını bulmak için çarpan ağacı çizebilirsin. Dallar asal sayıya ulaşınca durur.</p>
{sek('2')}
<p><strong>126 = 2 · {s(3,2)} · 7</strong> olur. Aynı işi bölme listesiyle de yaparsın: sayıyı 1 kalana kadar asal sayılara bölersin.</p>
{sek('3')}
<p><strong>150 = 2 · 3 · {s(5,2)}</strong></p>

<h2>EBOB: en büyük ortak bölen</h2>
<p>İki sayının ikisini de bölen sayıların en büyüğü <strong>EBOB</strong>’dur. Küçük sayılarda çarpanları yazıp ortak olanlara bakmak yeterlidir.</p>
{sek('4')}

<h2>EKOK: en küçük ortak kat</h2>
<p>İki sayının ikisine de kat olan en küçük pozitif sayı <strong>EKOK</strong>’tur. Sayıların katlarını sırayla yaz ve ilk ortak sayıda dur.</p>
{sek('5')}
<p>EKOK(9, 15) = 45’tir. 9 · 15 = 135 de ortak kattır ama en küçüğü değildir.</p>

<h2>Büyük sayılarda asal çarpanları kullan</h2>
<p>80 = {s(2,4)} · 5 ve 60 = {s(2,2)} · 3 · 5 olsun.</p>
<ul>
<li><strong>EBOB:</strong> yalnız ortak asal çarpanları, küçük üsleriyle al: {s(2,2)} · 5 = 20.</li>
<li><strong>EKOK:</strong> bütün asal çarpanları, büyük üsleriyle al: {s(2,4)} · 3 · 5 = 240.</li>
</ul>

<h2>Aralarında asal sayılar</h2>
<p>1’den başka ortak böleni olmayan iki doğal sayı <strong>aralarında asaldır</strong>. Sayıların tek tek asal olması gerekmez.</p>
{sek('6')}
<p>Aralarında asal iki sayının EBOB’u 1, EKOK’u ise bu sayıların çarpımıdır.</p>

<h2>Problemde EBOB mu, EKOK mu?</h2>
<ul>
<li>Elindeki miktarları <strong>eşit parçalara ayırıyor</strong>, en büyük parçayı ya da en çok grubu arıyorsan EBOB.</li>
<li>Bir şeyler <strong>eşit aralıklarla tekrar ediyor</strong> ve ne zaman buluşacaklarını arıyorsan EKOK.</li>
<li>Aranan sayı verilen sayıların <strong>ikisine de bölünecekse</strong> EKOK.</li>
<li>Aranan sayı verilen sayıların <strong>ikisini de bölecekse</strong> EBOB.</li>
</ul>
<p>Yalnız “en çok” ya da “en az” sözüne bakma. Önce aradığın sayının verilenlerden büyük mü, küçük mü olacağını düşün.</p>

<h2>Çözümlü örnekler</h2>

{ex(1,"132’nin farklı asal çarpanlarının toplamı kaçtır?",f"132 = 2 · 66 = 2 · 2 · 33 = {s(2,2)} · 3 · 11. Farklı asal çarpanlar 2, 3 ve 11’dir: 2 + 3 + 11 = 16.","16")}
{ex(2,"84 sayısının pozitif çarpanlarından kaçı 6’nın katıdır?","84’ün çarpanları 1, 2, 3, 4, 6, 7, 12, 14, 21, 28, 42 ve 84’tür. Bunlardan 6’ya kalansız bölünenler 6, 12, 42 ve 84’tür.","4 tane")}
{ex(3,"Sayfa sayısı 100 ile 150 arasında olan bir kitap, günde 14 sayfa okunsa da 21 sayfa okunsa da son gün artan sayfa kalmadan bitiyor. Kitap kaç sayfadır?","Sayfa sayısı hem 14’e hem 21’e bölünmelidir. EKOK(14, 21) = 42. 42’nin katları 42, 84, 126, 168’dir; aralıktaki tek sayı 126’dır.","126")}
{ex(4,"1’den büyük ve aralarında asal iki doğal sayının EKOK’u 40’tır. Bu sayıların toplamı kaçtır?","Aralarında asal sayıların EKOK’u çarpımlarına eşittir; yani çarpımları 40’tır. 40 = 2<sup>3</sup> · 5 olduğundan 2’lerin hepsi aynı sayıda kalmalıdır: sayılar 8 ve 5’tir. 8 + 5 = 13.","13")}
<h2>Sık yapılan hatalar</h2>
<ul>
<li>1’i asal sayı sanmak.</li>
<li>Çarpanları yazarken 1’i ve sayının kendisini unutmak.</li>
<li>EBOB yerine ortak bölenlerden küçük olanını almak.</li>
<li>İki sayının çarpımını her zaman EKOK sanmak.</li>
<li>Aralarında asal olmak için iki sayının da asal olması gerektiğini düşünmek.</li>
</ul>

<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Her problemde işlemden önce “EBOB mu, EKOK mu?” kararını yaz; yanlışlarını kısa çözümlerden kontrol et.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Ardışık iki sayı aralarında asal mıdır?</h3>
<p>Evet. İkisini birden bölen bir sayı, aralarındaki fark olan 1’i de bölmek zorundadır.</p>
<h3>Biri öbürünün katı olan iki sayıda EBOB ve EKOK nedir?</h3>
<p>EBOB küçük sayı, EKOK büyük sayıdır. Örneğin 7 ile 35 için EBOB 7, EKOK 35’tir.</p>
<h3>Asal çarpanların sırası önemli mi?</h3>
<p>Hayır. Ağacı nasıl kurarsan kur, sonunda aynı asal çarpanlara ulaşırsın.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> doğal sayılarda çarpma ve kalanlı bölme, 2, 3 ve 5 ile bölünebilme, üslü gösterim.</p>
"""
assert gcd(7,35)==7 and ekok(7,35)==35
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: 12 ve 18'in asal çarpan kümeleri ----------
assert 12==2*(2*3) and 18==(2*3)*3 and gcd(12,18)==6 and ekok(12,18)==36
o=(f'<circle cx="130" cy="108" r="92" fill="#4fb3c4" fill-opacity=".35" stroke="{K}" stroke-width="3.5"/>'
   f'<circle cx="220" cy="108" r="92" fill="#ffd58a" fill-opacity=".5" stroke="#a86400" stroke-width="3.5"/>')
o+=tx(70,28,'12',24,KK)+tx(282,28,'18',24,'#a86400')
o+=tx(88,120,'2',38,KK)+tx(175,88,'2',38,KK)+tx(175,146,'3',38,KK)+tx(262,120,'3',38,KK)
o+=tx(92,234,'EBOB = 6',21,KK)+tx(258,234,'EKOK = 36',21,K)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Çarpanlar ve Katlar","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"60 = 2<sup>2</sup> · 3 · 5","tema":"lgs"}
with open('/home/claude/is/konular.lock','w') as kl:
    fcntl.flock(kl,fcntl.LOCK_EX)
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
