"""6. Sınıf İstatistiksel Araştırma: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-6-sinif-istatistik.py"""
import os,json,re,fcntl
from collections import Counter
from fractions import Fraction as F
from statistics import median
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='6-sinif-istatistik'
ONIZ='/home/claude/is/yazi/6-sinif-istatistik/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='6. Sınıf İstatistik: Ortalama, Ortanca ve Tepe Değer'
assert len(BASLIK)<=65
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
AM='#a86400'

# ---------- veriler ve denetim ----------
pil=[24,18,31,27,24,35,42,19,30,24]
s_=sorted(pil)
ort=F(sum(pil),len(pil))
assert sum(pil)==274 and ort==F('27.4') and median(pil)==25.5 and Counter(pil).most_common(2)==[(24,3),(18,1)] and max(pil)-min(pil)==24
bisiklet=[2,3,0,5,3,1,3,2,4,3,5,2]
C=Counter(bisiklet)
masa=[2,2,3,3,20]
assert F(sum(masa),5)==6 and median(masa)==3
dugme=[4,11,6]
assert F(sum(dugme),3)==7
assert F(3*8+2*13,5)==10
sayfa=[30,30,45,50,55,60,65]
assert Counter(sayfa).most_common(1)==[(30,2)] and sum(x>30 for x in sayfa)==5 and median(sayfa)==50

# ---------- şekiller (360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'

def daire(x,y,r=10,f=K):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{KK}" stroke-width="1.2"/>'
# 1 veri türü
g=''
for x,renk,dolgu,ad,ornekler in ((6,K,A,'Kategorik',['kapı rengi','kan grubu','doğduğu şehir']),(186,AM,'#ffe6a8','Kesikli nicel',['kümesteki yumurta','evdeki sandalye','çözülen bulmaca'])):
    g+=kut(x,6,168,140,'#fff',renk,12)+kut(x,6,168,40,dolgu,renk,12)+tx(x+84,32,ad,17)
    for i,o in enumerate(ornekler):g+=tx(x+84,74+i*28,o,14)
f1=sv(154,g)
# 2 nokta grafiği
g=ln(20,170,340,170,KOY,1.8)
for v in range(6):
    x=40+v*56
    g+=ln(x,166,x,175,KOY)+tx(x,194,v,16,KOY)
    for i in range(C[v]):g+=daire(x,156-i*25,10)
g+=tx(180,220,'bisiklete binilen gün sayısı',13,'#4b6a72')
f2=sv(230,g)
# 3 kök-yaprak
g=kut(40,6,80,34,'#ffe6a8',AM,4)+tx(80,29,'Kök',16)+kut(120,6,200,34,A,K,4)+tx(220,29,'Yaprak',16)
for i,k_ in enumerate((1,2,3,4)):
    y=40+i*38
    g+=kut(40,y,80,38,'#fff',AM,0)+kut(120,y,200,38,'#fff',K,0)+tx(80,y+26,k_,20,AM)
    for j,u in enumerate(v%10 for v in s_ if v//10==k_):g+=tx(142+j*32,y+26,u,20,K)
g+=tx(180,215,'Anahtar: 1 | 8 = 18',14)
f3=sv(224,g)
# 4 ortalama: eşit paylaşım
def yigin(x,n):return ''.join(daire(x,150-i*13,6.5,A) for i in range(n))
g=''
for i,n in enumerate(dugme):g+=yigin(32+i*40,n)+tx(32+i*40,177,n,17)
for i in range(3):g+=yigin(248+i*40,7)+tx(248+i*40,177,7,17)
g+=f'<path d="M140 100h64" stroke="{AM}" stroke-width="3"/><path d="M216 100l-14 -8v16z" fill="{AM}"/>'+tx(178,86,'eşitle',14,AM)
g+=tx(180,207,'(4 + 11 + 6) ÷ 3 = 7',18)
f4=sv(218,g)
# 5 ortanca: on veri
g=''
for i,v in enumerate(s_):
    x=4+i*35.4;o=i in (4,5)
    g+=kut(x,10,32,42,'#ffe6a8' if o else '#fff',AM if o else K,6)+tx(x+16,38,v,16)
g+=tx(180,80,'(24 + 27) ÷ 2 = 25,5',18,AM)+tx(180,104,'solda 4 veri, sağda 4 veri',13,'#4b6a72')
f5=sv(114,g)
# 6 uçtaki değer: beşinci masadan önce ve sonra
g=kut(6,6,132,34,'#fff',K,4)+tx(72,29,'Masalar',14)+kut(138,6,108,34,A,K,4)+tx(192,29,'Ortalama',14)+kut(246,6,108,34,A,K,4)+tx(300,29,'Ortanca',14)
for i,(ad,o1,o2,r) in enumerate((('2, 2, 3, 3','2,5','2,5',KK),('2, 2, 3, 3, 20','6','3',AM))):
    y=40+i*44
    g+=kut(6,y,132,44,'#fff',K,0)+kut(138,y,108,44,'#fff',K,0)+kut(246,y,108,44,'#fff',K,0)+tx(72,y+28,ad,14)+tx(192,y+30,o1,20,r)+tx(300,y+30,o2,20,r)
f6=sv(134,g)
assert F(10,4)==F('2.5') and median(masa[:4])==2.5

SEK=[('1',f1,'Kategorik veri ve kesikli nicel veri örnekleri'),
('2',f2,'12 öğrencinin bir haftada bisiklete bindiği gün sayısının nokta grafiği'),
('3',f3,'On öğrencinin topladığı atık pil sayılarının kök-yaprak gösterimi'),
('4',f4,'4, 11 ve 6 düğmelik üç yığının 7’şer düğmeye eşitlenmesi'),
('5',f5,'Sıralanmış on veride ortadaki iki sayıdan ortancanın bulunması'),
('6',f6,'Uçtaki değer eklenmeden önce ve sonra ortalama ile ortanca')]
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="6. sınıf istatistiksel araştırma konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Sınıfındakiler en çok neyle ilgileniyor? Bir haftada kaç gün bisiklete biniyorlar? Böyle soruları tahminle değil, veri toplayarak cevaplarsın. Bu yazıda veriyi toplamayı, göstermeyi ve yorumlamayı adım adım anlatıyorum. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">İstatistiksel Araştırma – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">İstatistiksel Araştırma – Yeni Nesil Test (PDF)</a></div>

<h2>Araştırma sorusu ve veri türleri</h2>
<p><strong>Araştırma sorusu</strong>, cevaplamak için veri topladığın ve cevapları değişebilen sorudur. “Sokağımızdaki kapılar en çok hangi renk?” bir araştırma sorusudur. “Bir saatte kaç dakika var?” değildir, çünkü tek cevabı vardır.</p>
<p>Cevap bir ad ya da grupsa veri <strong>kategorik</strong>, sayarak bulunan bir sayıysa <strong>kesikli nicel</strong> veridir.</p>
{sek('1')}

<h2>Nokta grafiği</h2>
<p>12 öğrenciye bir haftada kaç gün bisiklete bindiklerini sorduğunu düşün. Cevaplar: {', '.join(map(str,bisiklet))}. Sayı doğrusunda her cevap için bir nokta koyarsın.</p>
{sek('2')}
<p>Noktaları say: toplam 12 olmalı. En uzun sütun 3’ün üstünde, yani en sık verilen cevap 3 gündür.</p>

<h2>Kök-yaprak gösterimi</h2>
<p>On öğrenci atık pil toplamış: {', '.join(map(str,pil))}. İki basamaklı bu sayılarda onlar basamağı <strong>kök</strong>, birler basamağı <strong>yaprak</strong> olur. Yaprakları küçükten büyüğe yaz, tekrar eden sayıyı her seferinde yaz.</p>
{sek('3')}

<h2>Aritmetik ortalama</h2>
<p>Ortalama, toplamı herkese eşit paylaştırınca her birine düşen miktardır: <strong>verilerin toplamı ÷ veri sayısı</strong>.</p>
{sek('4')}
<p>Pil verisinde toplam 274’tür. 274 ÷ 10 = 27,4 olduğundan ortalama 27,4 pildir. Ortalama, verilerin arasında olmayan bir sayı çıkabilir.</p>

<h2>Ortanca, tepe değer ve açıklık</h2>
<p><strong>Ortanca</strong> için verileri sıralarsın. Veri sayısı tekse ortadaki sayıyı alırsın; çiftse ortadaki iki sayıyı toplayıp 2’ye bölersin.</p>
{sek('5')}
<p><strong>Tepe değer</strong> en çok tekrar eden veridir. Pil verisinde 24 üç kez geçtiği için tepe değer 24’tür. Birden çok tepe değer olabilir; her veri yalnız bir kez geçiyorsa tepe değer yoktur.</p>
<p><strong>Açıklık</strong> en büyük veriden en küçüğü çıkarınca bulunur: 42 − 18 = 24. Açıklık büyükse veriler geniş bir aralığa yayılmıştır.</p>

<h2>Hangi ölçüyü kullanmalısın?</h2>
<p>Bir kafedeki beş masada 2, 2, 3, 3 ve 20 kişi oturuyor. 20, diğerlerinden çok uzaktaki bir <strong>uçtaki değerdir</strong>. Ortalama 6 çıkar ama dört masada 6’dan az kişi vardır. Ortanca olan 3, tipik bir masayı daha iyi anlatır.</p>
{sek('6')}
<p>Kategorik veride sayılar toplanıp sıralanamadığı için yalnız tepe değerden söz edilir.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Sıralamadan ortadaki sayıyı ortanca sanmak.</li>
<li>Tepe değer yerine tekrar sayısını söylemek.</li>
<li>Ortalama hesaplarken 0 olan veriyi saymamak.</li>
<li>Açıklıkta son yazılan sayıdan ilk yazılanı çıkarmak.</li>
<li>Birkaç kişinin cevabını herkesin cevabı gibi anlatmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"A grubundaki 3 öğrencinin ortalaması 8, B grubundaki 2 öğrencinin ortalaması 13 fındıktır. Beş öğrencinin ortalaması kaçtır?","Ortalamalardan toplamları bul: 3 × 8 = 24 ve 2 × 13 = 26. Hepsi 50 fındıktır; 50 ÷ 5 = 10. İki ortalamayı toplayıp 2’ye bölmek yanlış olur, çünkü gruplardaki kişi sayıları farklıdır.","10")}
{ex(2,"Yedi öğrencinin okuduğu sayfa sayıları 30, 30, 45, 50, 55, 60 ve 65’tir. Deren “Tepe değer 30, demek ki çoğu öğrenci 30 sayfa okumuş.” diyor. Haklı mı?","30 sayfa okuyan yalnız 2 öğrencidir. Diğer 5 öğrenci 30’dan çok okumuştur. Ortadaki veri, yani ortanca 50’dir.","Deren haklı değildir.")}
{ex(3,"Bir okulda kan grubu sayımı yapılmış: A grubundan 11, B grubundan 6, AB grubundan 3, 0 grubundan 9 öğrenci var. Tepe değer nedir? Ortalama kan grubu bulunabilir mi?","Kan grubu kategorik veridir. En çok öğrenci A grubundadır; tepe değer 11 sayısı değil, A grubudur. Grup adları toplanıp bölünemediği için ortalama kan grubu yoktur.","Tepe değer A grubudur; ortalama bulunmaz.")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetindeki kutuları oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Evde küçük bir araştırma yap: bir soru seç, veri topla, nokta grafiği çiz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Veliler için not</h2>
<p>Çocuğunuzdan yalnız sonucu değil, neden o ölçüyü seçtiğini de anlatmasını isteyin. Evdeki küçük sayımlar, örneğin bir hafta boyunca kurulan sofradaki tabak sayısı, bu konu için iyi bir alıştırmadır.</p>

<h2>Sık sorulan sorular</h2>
<h3>Ortalama her zaman verilerden biri midir?</h3>
<p>Hayır. 2 ile 5’in ortalaması 3,5’tir.</p>
<h3>Ortalamaları aynı olan iki veri grubu aynı mıdır?</h3>
<p>Hayır. 9, 10, 11 ile 1, 10, 19 verilerinin ortalaması 10’dur ama ikincisi çok daha dağınıktır.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> dört işlem, sayıları küçükten büyüğe sıralama, basamak adları, sıklık tablosu okuma.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["6. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: nokta grafiği ve denge ----------
o=ln(20,190,330,190,KK,4)
for i,n in enumerate([1,3,5,3,1]):
    x=55+i*60
    o+=ln(x,184,x,197,KK,3)+tx(x,222,i+1,22,KK)
    for j in range(n):o+=f'<circle cx="{x}" cy="{166-j*33}" r="15" fill="{K if i==2 else "#4fb3c4"}"/>'
o+=f'<path d="M175 228l-14 19h28z" fill="{AM}"/>'
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"6. Sınıf · Matematik","baslik":"İstatistiksel Araştırma","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"ortalama = toplam ÷ sayı","tema":"lgs"}
os.makedirs('/home/claude/is',exist_ok=True)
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
