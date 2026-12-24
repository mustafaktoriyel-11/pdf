"""5. Sınıf İşlemlerle Cebirsel Düşünme: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-5-sinif-cebirsel-dusunme.py ; python3 araclar/gorsel.py 5-sinif-cebirsel-dusunme"""
import os,json,re,fcntl
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='5-sinif-cebirsel-dusunme'
ONIZ='/home/claude/is/yazi/5-sinif-cebirsel-dusunme/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='5. Sınıf Cebirsel Düşünme: Teraziden Algoritmaya'
assert len(BASLIK)<=65 and BASLIK.startswith('5. Sınıf')
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
T,TT='#a86400','#ffe6a8'

# ---------- sayısal ifadelerin denetimi ----------
assert 9+6==15 and (9+4)+6==15+4==19
assert 3*(20+4)==3*20+3*4==72
assert 5**2==25 and 2**3==8
assert 6+2*4**2==38
assert [5*n+1 for n in (1,2,3)]==[6,11,16]
assert (12-5)*3==21

# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}" stroke-linecap="round"/>'
def da(x,y,r,f=A,s=K):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ok(x,y1,y2):return ln(x,y1,x,y2-7,T,2.4)+f'<path d="M{x} {y2}l-6 -9h12z" fill="{T}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'

# 1 eşitlik: şerit modeli
def serit(y,parcalar):
    x,g=10,''
    for n,f in parcalar:
        w=n*17;g+=kut(x,y,w,30,f,K,4)+tx(x+w/2,y+21,n,16);x+=w
    return g
g=tx(10,18,'9 + 6 = 15',17,KK,'start')+serit(26,[(9,A),(6,TT)])+serit(60,[(15,'#fff')])
g+=ok(180,98,132)+tx(194,120,'iki yana 4 ekle',14,T,'start')
g+=tx(10,152,'13 + 6 = 19',17,KK,'start')+serit(160,[(4,'#9fd3dc'),(9,A),(6,TT)])+serit(194,[(4,'#9fd3dc'),(15,'#fff')])
f1=sv(232,g)
# 2 dağılma
g=tx(180,20,'3 × 24 = 3 × (20 + 4)',17)
for i in range(3):
    for j in range(24):
        g+=kut(12+j*14+(6 if j>=20 else 0),34+i*20,14,20,A if j<20 else TT,'#5ba3b0',0)
g+=tx(152,118,'3 × 20 = 60',16,K)+tx(306,118,'3 × 4 = 12',14,T)+tx(180,148,'60 + 12 = 72',19)
f2=sv(160,g)
# 3 kare ve küp
g=tx(90,20,'5 sıra, her sırada 5',12,'#4b6a72')
for i in range(5):
    for j in range(5):g+=kut(30+j*24,30+i*24,24,24,A if (i+j)%2==0 else TT,KK,0)
g+=tx(90,178,'5 × 5 = 25',18)+tx(270,20,'2 kat, her katta 4 küp',12,'#4b6a72')
def kup(x,y,a=38):
    d=a*.4
    return (f'<path d="M{x} {y}l{d} {-d}h{a}l{-d} {d}z" fill="#ecf9fb" stroke="{KK}" stroke-width="1.5"/>'
            f'<path d="M{x+a} {y}l{d} {-d}v{a}l{-d} {d}z" fill="#9fd3dc" stroke="{KK}" stroke-width="1.5"/>'+kut(x,y,a,a,A,KK,0))
d=38*.4
for dx in (d,0):
    for r in (1,0):
        for c in (0,1):g+=kup(220+c*38+dx,70+r*38-dx)
g+=tx(270,178,'2 × 2 × 2 = 8',18)+ln(180,30,180,180,'#a9d6de')
f3=sv(190,g)
# 4 işlem önceliği
g=''
for i,(m,ne) in enumerate([('6 + 2 × 4²','önce kare'),('6 + 2 × 16','sonra çarpma'),('6 + 32','en son toplama'),('38','')]):
    y=8+i*56
    g+=kut(40,y,160,36,TT if not ne else '#fff',T if not ne else K)+tx(120,y+25,m,19)
    if ne:g+=ok(120,y+36,y+56)+tx(216,y+24,ne,14,T,'start')
f4=sv(214,g)
# 5 altıgen çubuk örüntüsü
def altigen(y,n):
    g,say='',0;r=22;w=r*1.732
    kenar=set()
    for i in range(n):
        cx=24+w/2+i*w
        p=[(cx,y-r),(cx+w/2,y-r/2),(cx+w/2,y+r/2),(cx,y+r),(cx-w/2,y+r/2),(cx-w/2,y-r/2)]
        p=[(round(a,1),round(b,1)) for a,b in p]
        for k in range(6):
            e=frozenset((p[k],p[(k+1)%6]))
            if e in kenar:continue
            kenar.add(e);(a,b),(c,d_)=sorted(e)
            g+=ln(a,b,c,d_,T if (i==n-1 and n>1) else K,4)
    assert len(kenar)==5*n+1
    return g
g=''
for n,y in ((1,30),(2,88),(3,146)):
    g+=altigen(y,n)+tx(190,y+6,f'{n}. adım',14,'#4b6a72','start')+tx(345,y+6,f'{5*n+1} çubuk',17,KK,'end')
f5=sv(176,g)
# 6 algoritma
g=''
for i,(m,v) in enumerate([('Bir sayı al','12'),('5 çıkar','7'),('3 ile çarp','21'),('Sonucu yaz','21')]):
    y=8+i*56
    g+=kut(40,y,180,36,A if i in (1,2) else '#fff')+tx(130,y+24,m,16)+kut(262,y,60,36,TT,T)+tx(292,y+25,v,18)
    if i<3:g+=ok(130,y+36,y+56)
f6=sv(214,g)

SEK=[('1',f1,'Şerit modeli: 9 + 6 = 15 eşitliğinin iki yanına 4 eklenince 13 + 6 = 19 olur'),
('2',f2,'3 × 24 işlemi kareli modelde 3 × 20 ve 3 × 4 parçalarına ayrılıyor'),
('3',f3,'5’in karesi 25 birim kare, 2’nin küpü 8 birim küp'),
('4',f4,'6 + 2 × 4² işleminde sırayla kare, çarpma ve toplama'),
('5',f5,'Yan yana altıgenler 6, 11 ve 16 çubukla yapılıyor'),
('6',f6,'Algoritma: 12 sayısından 5 çıkarılıp sonuç 3 ile çarpılıyor')]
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="5. sınıf işlemlerle cebirsel düşünme konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>İşlemlerle cebirsel düşünme, sayılar arasındaki ilişkiyi fark etmektir. Bir terazinin dengesi, üst üste dizilmiş küpler ya da bir robotun izlediği komutlar bu konunun içindedir. Aşağıda konuyu küçük adımlarla anlatıyorum. Sonunda üç çözümlü örnek var. Önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Cebirsel Düşünme – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Cebirsel Düşünme – Yeni Nesil Test (PDF)</a></div>

<h2>Eşitlik nasıl korunur?</h2>
<p>Eşittir işareti “iki yanın değeri aynı” demektir. İki yana aynı sayıyı eklersen ya da iki yandan aynı sayıyı çıkarırsan eşitlik bozulmaz.</p>
{sek('1')}
<p>İki yanı aynı sayıyla çarpabilir ya da bölebilirsin. Bu sayı 0 olmamalıdır. Bilinmeyen sayıyı ▢ ile gösteririz. Onu bulmak için bu kuraldan yararlanırız.</p>

<h2>Değişme, birleşme ve dağılma</h2>
<p><strong>Değişme:</strong> Toplananların ya da çarpılanların yeri değişince sonuç aynı kalır: 8 + 26 = 26 + 8.</p>
<p><strong>Birleşme:</strong> Hangi iki sayıyı önce işleme alacağını seçebilirsin: (7 × 5) × 2 = 7 × (5 × 2). Bu iki özellik çıkarmada ve bölmede yoktur.</p>
<p><strong>Dağılma:</strong> Büyük bir sayıyı iki parçaya ayırırsın. Dışarıdaki sayıyı iki parçayla da çarparsın.</p>
{sek('2')}
<p>Çıkarmada da aynı yol işler: 3 × (20 − 4) = 3 × 20 − 3 × 4 = 48.</p>

<h2>Karesi ve küpü</h2>
<p>Bir sayının <strong>karesi</strong>, sayının kendisiyle çarpımıdır. <strong>Küpü</strong>, sayının üç kez yazılıp çarpılmasıdır. 5² = 25 ve 2³ = 8 olur.</p>
{sek('3')}
<p>Dikkat et: 5², 5 × 2 demek değildir. 2³ de 2 × 3 demek değildir.</p>

<h2>İşlem önceliği</h2>
<p>Bir işlemde şu sıra izlenir:</p>
<ol>
<li>Parantezin içi</li>
<li>Kare ve küp</li>
<li>Çarpma ve bölme (soldan sağa)</li>
<li>Toplama ve çıkarma (soldan sağa)</li>
</ol>
{sek('4')}

<h2>Sayı ve şekil örüntüleri</h2>
<p>Örüntü, bir kurala göre ilerleyen dizidir. Dizideki her sayıya <strong>terim</strong> denir. Şekil örüntüsünde neyin sabit kaldığına, neyin arttığına bakarsın.</p>
{sek('5')}
<p>Burada her yeni altıgen 5 çubuk ister, çünkü bir kenarı komşusuyla ortaktır. Kural şudur: çubuk sayısı, adım sayısının 5 katının 1 fazlasıdır. 20. adımda 5 × 20 + 1 = 101 çubuk gerekir.</p>

<h2>Algoritma</h2>
<p>Algoritma, sırası belli komutlardır. Bir yemek tarifi gibi düşün. Komutların sırasını değiştirirsen çoğu zaman sonuç da değişir.</p>
{sek('6')}
<p>Aynı sayıda önce 3 ile çarpıp sonra 5 çıkarsaydın 31 bulurdun.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Eşitliğin yalnız bir yanında işlem yapmak.</li>
<li>Çıkarmada sayıların yerini değiştirmek.</li>
<li>Parantez dışındaki sayıyı yalnız ilk sayıyla çarpmak.</li>
<li>Kareyi 2 ile çarpmak sanmak.</li>
<li>Çarpma dururken önce toplama yapmak.</li>
<li>Örüntünün kuralını yalnız ilk iki sayıya bakarak seçmek.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Bisiklet kiralamak için önce 20 TL, sonra her saat için 15 TL ödeniyor. Ece bisikleti 3 saat kullanırsa kaç TL öder?","İşlemi yaz: 20 + 3 × 15. Önce çarpma yapılır: 3 × 15 = 45. Sonra 20 + 45 = 65.","65 TL")}
{ex(2,"125 × 7 × 8 işlemini zihinden yapalım.","Yerleri ve grupları değiştir: (125 × 8) × 7. 125 × 8 = 1000 olduğundan 1000 × 7 = 7000 bulunur.","7000")}
{ex(3,"Bir salonda 1. sırada 14, 2. sırada 18, 3. sırada 22 koltuk var. Koltuk sayısı hep aynı miktarda artarsa 9. sırada kaç koltuk olur?","Her sırada 4 koltuk artıyor. 1. sıradan 9. sıraya 8 artış vardır: 14 + 8 × 4 = 14 + 32 = 46.","46 koltuk")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kendin çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Veliler ve öğrenciler soruyor</h2>
<h3>Çarpma her zaman bölmeden önce mi yapılır?</h3>
<p>Hayır. İkisi aynı sıradadır. Soldan başlayarak hangisi önce geliyorsa o yapılır: 24 ÷ 4 × 2 = 12.</p>
<h3>Örüntünün kuralını nasıl kontrol ederim?</h3>
<p>Bulduğun kuralı yalnız ilk iki sayıda değil, verilen bütün sayılarda dene.</p>
<h3>Evde nasıl çalışılabilir?</h3>
<p>Kibrit çubuğu ya da düğmelerle şekil örüntüsü kurulabilir. Çocuktan kuralı kendi sözleriyle anlatmasını isteyin.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> doğal sayılarda dört işlem, çarpım tablosu, eşittir işaretinin anlamı.</p>
"""
Y=Y.replace(' × ','&nbsp;×&nbsp;').replace(' ÷ ','&nbsp;÷&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["5. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: dengedeki terazi + kare ----------
o=ln(40,128,310,128,KK,7)+f'<path d="M175 132l-32 56h64z" fill="{A}" stroke="{KK}" stroke-width="3"/>'+ln(120,190,230,190,KK,6)
for m in (85,265):o+=ln(m,128,m,110,KK,5)+kut(m-75,102,150,9,KK,KK,4)
o+=kut(20,44,58,58,TT,T,8)+tx(49,85,'?',34,T)
for x,y in ((100,89),(128,89)):o+=da(x,y,13,A,KK)
for i in range(4):o+=da(224+i*28,89,13,A,KK)
for i in range(3):o+=da(238+i*28,63,13,A,KK)
assert 5+2==7
o+=tx(175,228,'? + 2 = 7',28,KK)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"5. Sınıf · Matematik","baslik":"Cebirsel Düşünme","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"2 + 3 × 4 = 14","tema":"lgs"}
with open('/home/claude/is/konular.lock','a') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    t=open(j,encoding='utf-8').read().rstrip();L=json.loads(t)
    if not any(k['ad']==AD for k in L):
        assert t.endswith(']')
        yeni=t[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n'
        json.loads(yeni)
        open(j,'w',encoding='utf-8').write(yeni)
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
