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
assert 3**2==9 and 2**3==8
assert 6+2*4**2==38
assert [4*n+6 for n in (1,2,3,20)]==[10,14,18,86]
assert 25*9*4==900 and 5+3+5+3==16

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
# 2 dağılma: 3 çocuğun parası (20 TL + 4 tane 1 TL)
g=tx(180,20,'3 × 24 = 3 × (20 + 4)',17)
for i,ad in enumerate(['Ali','Ece','Can']):
    y=36+i*42
    g+=tx(12,y+22,ad,14,'#4b6a72','start')+kut(56,y,86,34,'#d9f0dc','#2f7d46',5)+tx(99,y+23,'20 TL',15,'#2f7d46')
    for j in range(4):g+=da(176+j*36,y+17,15,TT,T)+tx(176+j*36,y+22,'1',14,T)
g+=tx(99,180,'3 × 20 = 60',16,K)+tx(230,180,'3 × 4 = 12',16,T)+tx(180,212,'60 + 12 = 72',19)
f2=sv(222,g)
# 3 kare ve küp: dallanan ağaç
def agac(cx,genis,dal,kat):
    g='';ust=[cx]
    for k in range(1,kat+1):
        say=dal**k
        alt=[cx-genis/2+genis*(i+.5)/say for i in range(say)]
        for i,x in enumerate(alt):g+=ln(round(ust[i//dal],1),40+(k-1)*42,round(x,1),40+k*42,K,1.6)
        for x in ust:g+=da(round(x,1),40+(k-1)*42,7,A,KK)
        ust=alt
    for x in ust:g+=da(round(x,1),40+kat*42,7,TT,T)
    assert len(ust)==dal**kat
    return g
g=tx(90,20,'3 dal, sonra 3’er dal',12,'#4b6a72')+agac(90,162,3,2)+tx(270,20,'2, sonra 2, sonra 2 dal',12,'#4b6a72')+agac(270,160,2,3)
g+=tx(90,196,'3 × 3 = 9',18)+tx(270,196,'2 × 2 × 2 = 8',18)+ln(180,28,180,200,'#a9d6de')
f3=sv(206,g)
# 4 işlem önceliği: işaretlerin üstünde sıra numarası
g=''
for x,m in ((60,'6'),(108,'+'),(156,'2'),(204,'×'),(252,'4²')):g+=tx(x,76,m,34)
for x,no in ((108,3),(204,2),(262,1)):g+=da(x,26,15,TT,T)+tx(x,32,no,16,T)
g+=tx(180,118,'① 4² = 16',17,K)+tx(180,146,'② 2 × 16 = 32',17,K)+tx(180,174,'③ 6 + 32 = 38',17,K)
f4=sv(186,g)
# 5 tren: tekerlek örüntüsü
def tren(y,n):
    g=kut(12,y,66,28,TT,T,5)+kut(56,y-12,22,14,TT,T,3);say=0
    for j in range(6):g+=da(17+j*11,y+33,4.5,KK,KK);say+=1
    for i in range(n):
        x=86+i*50;g+=ln(x-8,y+18,x,y+18)+kut(x,y+2,42,26,A,K,4)
        for j in range(4):g+=da(x+6+j*10,y+33,4.5,KK,KK);say+=1
    assert say==4*n+6
    return g
g=''
for n,y in ((1,22),(2,82),(3,142)):
    g+=tren(y,n)+tx(350,y+12,f'{n}. adım',13,'#4b6a72','end')+tx(350,y+32,f'{4*n+6} tekerlek',14,KK,'end')
f5=sv(188,g)
# 6 algoritma: tekrarlı yol komutu ile dikdörtgen
g=kut(4,8,352,56,'#fff')+tx(180,31,'2 kez tekrarla:',15)+tx(180,53,'5 adım git, sağa dön, 3 adım git, sağa dön',13)
x0,y0,a=80,92,40
for i in range(6):
    for j in range(4):g+=da(x0+i*a,y0+j*a,2.5,'#7fb3bd','#7fb3bd')
g+=(ln(x0,y0,x0+5*a,y0,K,4)+ln(x0+5*a,y0,x0+5*a,y0+3*a,T,4)+ln(x0+5*a,y0+3*a,x0,y0+3*a,K,4)+ln(x0,y0+3*a,x0,y0,T,4))
g+=da(x0,y0,8,TT,T)+tx(x0-12,y0+4,'Başla',13,T,'end')+tx(180,238,'Toplam: 5 + 3 + 5 + 3 = 16 adım',16)
f6=sv(248,g)

SEK=[('1',f1,'Şerit modeli: 9 + 6 = 15 eşitliğinin iki yanına 4 eklenince 13 + 6 = 19 olur'),
('2',f2,'3 çocuğun her birinde 20 TL ve 4 tane 1 TL var: 3 × 20 ve 3 × 4'),
('3',f3,'Dallanan ağaçlar: 3’ün karesi 9 uç, 2’nin küpü 8 uç verir'),
('4',f4,'6 + 2 × 4² işleminde önce kare, sonra çarpma, en son toplama yapılır'),
('5',f5,'1, 2 ve 3 vagonlu trenlerde 10, 14 ve 18 tekerlek var'),
('6',f6,'Tekrarlı komutlarla çizilen, kenarları 5 ve 3 adım olan dikdörtgen yol')]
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="5. sınıf cebirsel düşünme konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Cebirsel düşünme, sayılar arasındaki ilişkiyi fark etmektir. Bir terazinin dengesi, üst üste dizilmiş küpler ya da bir robotun izlediği komutlar bu konunun içindedir. Aşağıda konuyu küçük adımlarla anlatıyorum. Sonunda üç çözümlü örnek var. Önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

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
<p>Bir sayının <strong>karesi</strong>, sayının kendisiyle çarpımıdır. <strong>Küpü</strong>, sayının üç kez yazılıp çarpılmasıdır. 3² = 9 ve 2³ = 8 olur.</p>
{sek('3')}
<p>Dikkat et: 3², 3 × 2 demek değildir. 2³ de 2 × 3 demek değildir.</p>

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
<p>Lokomotifin 6 tekerleği hep aynı kalır, her yeni vagon 4 tekerlek getirir. Kural şudur: tekerlek sayısı, adım sayısının 4 katının 6 fazlasıdır. 20 vagonlu trende 4 × 20 + 6 = 86 tekerlek olur.</p>

<h2>Algoritma</h2>
<p>Algoritma, sırası belli komutlardır. Bir yemek tarifi gibi düşün. Komutların sırasını değiştirirsen çoğu zaman sonuç da değişir.</p>
{sek('6')}
<p>Buradaki komut bir dikdörtgen çizdirir. “2 kez tekrarla” yerine “1 kez” yazılsaydı şekil yarım kalırdı.</p>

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
{ex(2,"Bir depoda 25 koli var. Her kolide 9 paket, her pakette 4 sabun bulunuyor. Toplam kaç sabun vardır?","25 × 9 × 4 işleminde yerleri değiştir: (25 × 4) × 9 = 100 × 9 = 900.","900 sabun")}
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
