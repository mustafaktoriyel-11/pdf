"""6. Sınıf Deneysel Olasılık: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-6-sinif-olasilik.py ; python3 araclar/gorsel.py 6-sinif-olasilik"""
import os,json,re,fcntl
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='6-sinif-olasilik'
ONIZ='/home/claude/is/yazi/6-sinif-olasilik/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='6. Sınıf Deneysel Olasılık: Göreli Sıklık Nasıl Bulunur?'
assert len(BASLIK)<=65
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'

# ---------- veriler ve denetim ----------
dik_,yan_=4,21
N=dik_+yan_
assert N==25 and F(dik_,N)==F(16,100) and F(yan_,N)==F(84,100)
on=[0,3,1,4,0,2]            # 10 atışlık altı deney: dik durma sayıları
yuz=[14,17,15,18,16,15]     # 100 atışlık altı deney
assert max(on)/10-min(on)/10 > 5*(max(yuz)/100-min(yuz)/100)
assert F(14,50)==F(28,100) and F(200)*F("0.12")==24 and 200-24==176 and [(25*F(v)).denominator==1 for v in ("0.48","0.30","0.52")]==[True,False,True]

# ---------- şekiller ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def el(x,y,rx,ry,f=A):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{KK}" stroke-width="1.8"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'
M='#e4c79a'
def mantar_dik(x,y,w=46,h=60):
    return f'<path d="M{x-w/2} {y}V{y+h}A{w/2} {w/6} 0 0 0 {x+w/2} {y+h}V{y}Z" fill="{M}" stroke="{KK}" stroke-width="1.8"/>'+el(x,y,w/2,w/6,'#f1dcb8')
def mantar_yan(x,y,w=70,h=46):
    return f'<path d="M{x-w/2} {y}H{x+w/2}A{h/6} {h/2} 0 0 1 {x+w/2} {y+h}H{x-w/2}Z" fill="{M}" stroke="{KK}" stroke-width="1.8"/>'+el(x-w/2,y+h/2,h/6,h/2,'#f1dcb8')

# 1 çıktılar
g=tx(180,20,'Deney: mantarı havaya atmak',16)+mantar_dik(95,50)+mantar_yan(262,66)+tx(95,146,'dik',18,K)+tx(262,146,'yan',18,K)+tx(180,176,'2 çıktı: dik ve yan',15,'#4b6a72')
f1=sv(186,g)
# 2 çetele ve sıklık
def cetele(x,y,n):
    g=''
    for i in range(n):
        grup,j=divmod(i,5);bx=x+grup*30
        g+=ln(bx+j*5.5,y,bx+j*5.5,y+22,KK,2) if j<4 else ln(bx-3,y+18,bx+20,y+4,KK,2)
    return g
g=kut(8,8,344,34,A,K,4)+tx(48,31,'Durum',15)+tx(178,31,'Çetele',15)+tx(317,31,'Sıklık',15)
for i,(a,n) in enumerate([('dik',dik_),('yan',yan_)]):
    y=42+i*44
    g+=kut(8,y,344,44,'#fff',K,0)+tx(48,y+28,a,16)+cetele(100,y+11,n)+tx(317,y+29,str(n),20)
g+=ln(88,8,88,130,K)+ln(282,8,282,130,K)+tx(180,156,f'toplam: {dik_} + {yan_} = {N} atış',15,'#4b6a72')
f2=sv(166,g)
# 3 yüzlük kart
g=''.join(f'<rect x="{20+(i//10)*17}" y="{10+(i%10)*17}" width="17" height="17" fill="{K if i<16 else "#fff"}" stroke="#85b4bd"/>' for i in range(100))
for i,(a,v) in enumerate([('kesir','4/25'),('ondalık','0,16'),('yüzde','%16')]):
    y=22+i*54
    g+=tx(275,y+8,a,13,'#4b6a72')+kut(230,y+14,90,32,'#fff')+tx(275,y+37,v,19)
f3=sv(192,g)
# 4 dalgalanma
X=lambda v:66+v*640
g=''
for y,ad,veri,n in ((60,'10 atış',on,10),(150,'100 atış',yuz,100)):
    g+=tx(30,y+5,ad.split()[0],17,K)+tx(30,y+23,'atış',12,K)+ln(X(0),y,X(.4),y,KOY)
    for t,m in ((0,'0'),(.1,'0,1'),(.2,'0,2'),(.3,'0,3'),(.4,'0,4')):
        g+=ln(X(t),y-5,X(t),y+5,KOY)+tx(X(t),y+22,m,12,KOY)
    say={}
    for v in veri:
        x=round(X(v/n),1);say[x]=say.get(x,0)+1
        g+=f'<circle cx="{x}" cy="{y-3-say[x]*11}" r="5" fill="{K}"/>'
g+=tx(180,190,'Her nokta bir deneyde dik durmanın göreli sıklığı',12,'#4b6a72')
f4=sv(198,g)

SEK=[('1',f1,'Şişe mantarı atma deneyinin iki çıktısı: dik durma ve yan durma'),
('2',f2,'25 mantar atışının çetele ve sıklık tablosu: 4 dik, 21 yan'),
('3',f3,'Yüzlük kartta 16 kare boyalı: 4/25, 0,16 ve yüzde 16'),
('4',f4,'10 atışlık deneylerde göreli sıklıklar dağınık, 100 atışlık deneylerde birbirine yakın')]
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="6. sınıf deneysel olasılık konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Bir şişe mantarını havaya atsan yere dik mi düşer, yan mı yatar? Bakarak kesin bir şey söyleyemezsin. Ama mantarı defalarca atıp sonuçları yazarsan elinde bir sayı olur. Deneysel olasılık tam olarak budur. Aşağıda konuyu adım adım bulacaksın. Veliler de örnekleri evde bir mantar ya da bir şişe kapağıyla çocuklarıyla deneyebilir.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Deneysel Olasılık – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Deneysel Olasılık – Yeni Nesil Test (PDF)</a></div>

<h2>Deney ve çıktı ne demek?</h2>
<p>Sonucunu önceden kesin bilemediğin bir işi yapıp sonucuna bakmaya <strong>deney</strong>, elde edilebilecek her sonuca <strong>çıktı</strong> denir. Mantar atma deneyinde iki çıktı vardır: dik durmak ve yan yatmak.</p>
{sek('1')}
<p>İki çıktı olması, ikisinin eşit sıklıkta olacağı anlamına gelmez. Bunu ancak deney yaparak görürsün.</p>

<h2>Sonuçları nasıl kaydedersin?</h2>
<p>Her atıştan sonra bir çizgi çek. Beşinci çizgiyi dördünün üstüne çapraz at; sayması kolaylaşır. Bir durumun kaç kez görüldüğü onun <strong>sıklığıdır</strong>. Mantarı 25 kez attığımızı ve şu sonucu bulduğumuzu düşünelim:</p>
{sek('2')}
<p>Sıklıkların toplamı tekrar sayısını vermelidir. Vermiyorsa bir atışı atlamış ya da iki kez yazmışsındır. Aynı veriyi nokta grafiğiyle de gösterebilirsin: her atış için bir nokta koyarsın.</p>

<h2>Göreli sıklık ve deneysel olasılık</h2>
<p><strong>Göreli sıklık = olayın gerçekleşme sayısı ÷ tekrar sayısı.</strong> “Mantarın dik durması” olayı 25 atışın 4’ünde gerçekleşti. Göreli sıklık 4/25 olur. Bu değere olayın <strong>deneysel olasılığı</strong> denir. Kesir, ondalık gösterim ya da yüzde olarak yazabilirsin:</p>
<p><strong>4/25 = 16/100 = 0,16 = %16</strong></p>
{sek('3')}
<p>Yan yatma için göreli sıklık 21/25, yani %84’tür. İki yüzdenin toplamı %100 eder, çünkü her atışta bu iki durumdan biri olmuştur.</p>

<h2>Aynı deney neden farklı sonuç verir?</h2>
<p>Deney rastgeledir. Arkadaşın aynı mantarı 25 kez atarsa 4 yerine 3 ya da 6 kez dik durduğunu görebilir. Bu, birinizin hata yaptığını göstermez.</p>
<p>Tekrar sayısı az olduğunda göreli sıklıklar çok oynar. Tekrar arttıkça dalgalanma genellikle azalır ve değerler belli bir sayıya yaklaşma eğilimi gösterir.</p>
{sek('4')}
<p>Yukarıdaki örnekte 10 atışlık deneyler 0 ile 0,4 arasına dağılmış. 100 atışlık deneyler ise 0,14 ile 0,18 arasında kalmış. Bu yüzden çok tekrarlı deneye daha çok güvenilir. Yine de “mutlaka aynı sayı çıkar” diyemezsin.</p>

<h2>Tahmin et, sonra dene</h2>
<p>Deneye başlamadan önce bir tahmin yaz ve nedenini söyle. Sonra deneyi yap ve iki değeri yüzde olarak karşılaştır. Fark büyükse deneyi daha çok tekrarla. Sonuç hâlâ tahminden uzaksa tahminini değiştir.</p>

<h2>Deneyden yaklaşık sayı bulma</h2>
<p>Göreli sıklığı bildiğinde daha çok tekrarda ne bekleyeceğini hesaplayabilirsin: <strong>göreli sıklık × yeni tekrar sayısı</strong>. Bulduğun sayı yaklaşıktır, söz vermez.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Paydaya tekrar sayısı yerine öbür sonucun sayısını yazmak (4/21 değil, 4/25).</li>
<li>İki çıktı var diye her birine hemen %50 demek.</li>
<li>Arka arkaya hep aynı sonuç gelince “sıra artık öbüründe” sanmak.</li>
<li>Az sayıda denemeye bakıp kesin yargıya varmak.</li>
<li>Hesapla bulunan beklenen sayıyı kesin sonuç sanmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>
{ex(1,"Ela bir leğendeki oyuncak balıklardan birini oltayla yakalıyor, işaretli olup olmadığına bakıp geri bırakıyor. 50 denemede 14 kez işaretli balık geliyor. İşaretli balık yakalamanın deneysel olasılığı yüzde kaçtır?","14/50 = 28/100 olur.","%28")}
{ex(2,"Takmalı bir oyun parçası 200 kez atılıyor ve dik durmanın göreli sıklığı 0,12 çıkıyor. Parça kaç atışta dik durmamıştır?","Dik durduğu atış sayısı 200 × 0,12 = 24 olur. Kalan atışlar 200 − 24 = 176’dır.","176 atış")}
{ex(3,"Kerem yarım ceviz kabuğunu 25 kez atıyor. Üç arkadaşı, çukurun yukarıda kalmasının göreli sıklığı için 0,48; 0,30 ve 0,52 diyor. Hangisi bu deneyin sonucu olamaz?","Atış sayısını bulmak için göreli sıklığı 25 ile çarparız: 25 × 0,48 = 12, 25 × 0,30 = 7,5 ve 25 × 0,52 = 13. Bir olay 7,5 kez gerçekleşemez.","0,30 olamaz")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetindeki 8 kutuyu sırayla oku, “Sen dene” sorularını çöz.</li>
<li>Evde bir kapakla 40 atışlık bir deney yap, çetelesini tut.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et, sonra özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Göreli sıklık 1’den büyük olabilir mi?</h3>
<p>Hayır. Bir olay, yapılan denemelerden daha çok kez gerçekleşemez. Değer 0 ile 1 arasındadır.</p>
<h3>Deneysel olasılık 0 çıktıysa olay imkânsız mıdır?</h3>
<p>Her zaman değil. 10 atışta mantar hiç dik durmamış olabilir; daha çok atışta dik durduğunu görebilirsin.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> kesirleri genişletme ve sadeleştirme, ondalık gösterim, yüzde, sıklık tablosu okuma.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["6. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: nokta grafiği ----------
o=ln(20,190,330,190,KK,4)
for i,n in enumerate([5,3,7,4]):
    x=60+i*78
    o+=''.join(f'<circle cx="{x}" cy="{172-j*25}" r="11" fill="{K if i%2==0 else "#4fb3c4"}"/>' for j in range(n))+tx(x,222,str(i+1),26,KK)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 236" width="420" height="283" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"6. Sınıf · Matematik","baslik":"Deneysel Olasılık","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"göreli sıklık = olay ÷ tekrar","tema":"lgs"}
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
