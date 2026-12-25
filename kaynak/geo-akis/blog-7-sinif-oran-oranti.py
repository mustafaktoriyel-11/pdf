"""7. Sınıf Oran ve Doğru Orantı: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-7-sinif-oran-oranti.py ; flock /home/claude/is/gorsel.lock python3 araclar/gorsel.py 7-sinif-oran-oranti"""
import os,json,re,fcntl,math
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='7-sinif-oran-oranti'
ONIZ='/home/claude/is/yazi/7-sinif-oran-oranti/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='7. Sınıf Oran ve Doğru Orantı: Birim Orandan Yüzdeye'
assert len(BASLIK)<=65
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
AM,SARI='#a86400','#ffe6a8'

# ---------- sayısal ifadelerin denetimi ----------
assert F(6,2)==F(30,10)==3 and 6-2==4 and 30-10==20
assert F(40,60)==F(2,3) and F(40,2*(40+60))==F(1,5)
assert F(150,5)==30 and 30*8==240
assert [2*t for t in (1,3,6,12)]==[2,6,12,24]
assert F(10,100)*60==6 and F(30,100)*60==18 and 60-18==42
assert F(9,6)==F(3,2) and (10-6)*F(3,2)==6
assert F(12,7-4)*(4+7)==44
assert F(84,100-30)*100==120

# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'


def kare_(x,y,n,f,s):
    return ''.join(kut(x+i*15,y,13,24,f,s,2) for i in range(n))
# 1 karşılaştırma: aynı kat, farklı fark
g=''
for i,(ad,m,f,c) in enumerate((('fide',2,A,K),('çalı',6,A,K),('direk',10,SARI,AM),('bina',30,SARI,AM))):
    y=8+i*34+(14 if i>1 else 0)
    g+=tx(8,y+18,ad,14,KK,'start')+kut(70,y,m*8,24,f,c,3)+tx(78+m*8,y+18,f'{m} m',14,KK,'start')
f1=sv(160,g)
# 2 dikdörtgen masa
g=kut(90,30,180,120,A,K,0)+tx(180,22,'60 cm',15)+tx(82,95,'40 cm',15,KK,'end')
g+=tx(180,180,'kısa : uzun = 40 : 60 = 2 : 3',16)+tx(180,206,'kısa : çevre = 40 : 200 = 1 : 5',16)
f2=sv(216,g)
# 3 çift sayı doğrusu: peynir
g=ln(62,50,344,50,K,2.6)+ln(62,88,344,88,AM,2.6)+tx(6,55,'gram',13,K,'start')+tx(6,93,'TL',13,AM,'start')
for x,a,b in ((66,'0','0'),(120,'100','30'),(228,'300','90'),(336,'500','150')):
    g+=ln(x,44,x,94,'#8aa3a9',1.2)+tx(x,34,a,16,K)+tx(x,114,b,16,AM)
assert all(F(b,a)==F(3,10) for a,b in ((100,30),(300,90),(500,150)))
f3=sv(124,g)
# 4 tekerlek tablosu
g=kut(6,20,84,40,A,K,6)+kut(6,60,84,40,A,K,6)+tx(48,46,'tur',15)+tx(48,86,'metre',15)
for i,t in enumerate((1,3,6,12)):
    x=96+i*64
    g+=kut(x,20,60,40,'#fff',K,6)+kut(x,60,60,40,'#fff',K,6)+tx(x+30,46,str(t),18)+tx(x+30,86,str(2*t),18)
g+=tx(180,128,'metre ÷ tur = 2 (her sütunda)',15,K)
f4=sv(138,g)
# 5 grafik: kavanoz - bal
X=lambda v:50+v*52
Y=lambda v:200-v*26
g=''
for i in range(1,6):g+=ln(X(i),200,X(i),Y(6),'#d5e8ec',1)+tx(X(i),219,str(i),13,KOY)
for j in (2,4,6):g+=ln(50,Y(j),X(5),Y(j),'#d5e8ec',1)+tx(40,Y(j)+5,str(j),13,KOY,'end')
g+=ln(50,200,X(5)+16,200,KOY,2)+ln(50,200,50,Y(6)-10,KOY,2)+tx(42,219,'0',13,KOY)
g+=ln(X(0),Y(0),X(5),Y(5),K,3.4)
for i in range(6):g+=f'<circle cx="{X(i)}" cy="{Y(i)}" r="4.5" fill="{K}"/>'
g+=tx(20,24,'bal (kg)',14,KK,'start')+tx(330,240,'kavanoz sayısı',14,KK,'end')
f5=sv(248,g)
# 6 yüzde: 10 dilimli daire
g=''
for i in range(10):
    a0=math.radians(36*i-90);a1=math.radians(36*i-54)
    g+=(f'<path d="M180 100L{180+80*math.cos(a0):.1f} {100+80*math.sin(a0):.1f}A80 80 0 0 1 {180+80*math.cos(a1):.1f} {100+80*math.sin(a1):.1f}Z" '
        f'fill="{SARI if i<3 else A}" stroke="{AM if i<3 else K}" stroke-width="1.6"/>')
g+=tx(180,208,'60 dakikanın %10’u 6 dakika',15)+tx(180,232,'%30’u 18 dakika; kalan 42 dakika',15,K)
f6=sv(242,g)

SEK=[('1',f1,'2 m ile 6 m ve 10 m ile 30 m uzunlukların çubuklarla karşılaştırılması'),
('2',f2,'Kenarları 40 cm ve 60 cm olan dikdörtgen masada oranlar'),
('3',f3,'Peynirin gramı ve fiyatı için çift sayı doğrusu'),
('4',f4,'Bisiklet tekerleğinin tur sayısı ile aldığı yolun tablosu'),
('5',f5,'Kavanoz sayısı ile bal miktarının 0’dan çıkan doğru orantı grafiği'),
('6',f6,'60 dakikanın yüzde 30’unu gösteren on dilimli daire')]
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="7. sınıf oran ve doğru orantı konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>İki çokluğu karşılaştırmanın birden fazla yolu var. Bu yazıda önce oranın ne olduğunu göreceksin, sonra birim oran, doğru orantı ve yüzde problemlerine geçeceksin. Sonunda üç çözümlü örnek var. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene. Veliler için de kısa bir not ekledim.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Oran ve Doğru Orantı – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Oran ve Doğru Orantı – Yeni Nesil Test (PDF)</a></div>

<h2>Kaç fazla mı, kaç katı mı?</h2>
<p>2 metrelik bir fidenin yanında 6 metrelik bir çalı, 10 metrelik bir direğin yanında 30 metrelik bir bina olsun. Aradaki farklar 4 m ve 20 m’dir. Farka bakmak <strong>toplamsal karşılaştırmadır</strong>.</p>
{sek('1')}
<p>Kaç katı olduğuna bakmak ise <strong>çarpımsal karşılaştırmadır</strong>. 6 ÷ 2 = 3 ve 30 ÷ 10 = 3 olduğundan çalı fidenin, bina da direğin 3 katıdır. Farklar başka, kat aynı.</p>

<h2>Oran nedir?</h2>
<p>Oran, iki çokluğu bölerek karşılaştırmaktır. Bir masanın kısa kenarı 40 cm, uzun kenarı 60 cm ise kısa kenarın uzun kenara oranı 40/60 ya da 40 : 60 biçiminde yazılır. İki sayıyı da 20’ye bölersen 2 : 3 elde edersin. Bunlara <strong>denk oran</strong> denir.</p>
{sek('2')}
<p>Neyi neye böldüğüne dikkat et. “Kısa kenarın uzun kenara oranı” ile “kısa kenarın çevreye oranı” aynı şey değildir.</p>
<p>Aynı birimdeki çoklukların oranında birim kalmaz; bu <strong>birimsiz orandır</strong>. Birimler farklıysa (TL ve gram, kilometre ve saat gibi) birim yazılır; bu <strong>birimli orandır</strong>.</p>

<h2>Birim oran ve çift sayı doğrusu</h2>
<p>500 gram peynir 150 TL ise 100 gramı bulmak için parayı 5 eş parçaya bölersin: 150 ÷ 5 = 30 TL. Buradan 300 gramın 90 TL olduğu da çıkar.</p>
{sek('3')}
<p><strong>Birim oran</strong>, bir çokluğun 1 birimine düşen miktardır. Burada 100 gramı bir birim alırsan birim fiyat 30 TL olur. İki paketin hangisinin ucuz olduğunu anlamak için birim fiyatlarına bakarsın.</p>

<h2>Doğru orantı: tablo</h2>
<p>Bir bisiklet tekerleği her turda 2 metre yol alsın. Tur sayısı 3 katına çıkarsa yol da 3 katına çıkar. Böyle iki çokluk <strong>doğru orantılıdır</strong>.</p>
{sek('4')}
<p>Kontrol için her sütunda bölme yap. Bölüm hep aynıysa orantı vardır. “İkisi de artıyor” demek tek başına yetmez. Örneğin boyun da yaşın da artması, boyun yaşla doğru orantılı olduğunu göstermez.</p>

<h2>Doğru orantı: grafik</h2>
<p>Her kavanozda 1 kg bal olsun. 0 kavanozda 0 kg bal vardır; her yeni kavanoz aynı miktarı ekler.</p>
{sek('5')}
<p>Doğru orantılı çoklukların grafiği <strong>0’dan çıkan düz bir ışındır</strong>. Çizgi 0’dan başlamıyorsa ya da eğriyse doğru orantı yoktur.</p>

<h2>Yüzde problemleri</h2>
<p>Yüzde, paydası 100 olan orandır. %20 = 20/100’dür. Bütün her zaman %100’dür.</p>
{sek('6')}
<p>Bir sayıyı yüzdeyle artırmak için yüzdesini bulup eklersin. Azaltmak için yüzdesini bulup çıkarırsın. Art arda iki değişim varsa ikinci yüzdeyi <strong>yeni sayıdan</strong> alırsın.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>“Kaç katı?” sorusunda çıkarma yapmak.</li>
<li>Denk oran bulurken iki sayıya aynı sayıyı eklemek. Çarpman ya da bölmen gerekir.</li>
<li>Farklı birimleri çevirmeden birimsiz oran yazmak.</li>
<li>Artan her iki çokluğu doğru orantılı sanmak.</li>
<li>Yüzdeyi düz sayı gibi eklemek: %20 zam, 20 TL zam demek değildir.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Eş 6 kutunun toplam kütlesi 9 kg’dır. Bu kutulardan 10 tanesi, 6 tanesinden kaç kilogram ağırdır?","10 kutu, 6 kutudan 4 kutu fazladır. 1 kutu 9 ÷ 6 = 1,5 kg’dır. 4 kutu 4 × 1,5 = 6 kg eder.","6 kg")}
{ex(2,"Bir koroda kızların erkeklere oranı 4 : 7’dir. Erkekler kızlardan 12 kişi fazlaysa koroda toplam kaç kişi vardır?","Kızlar 4, erkekler 7 eş parçadır. Fark olan 3 parça 12 kişiyse 1 parça 4 kişidir. Toplam 11 parça: 11 × 4 = 44.","44 kişi")}
{ex(3,"Ela bir kitabın %30’unu okudu. Okunacak 84 sayfası kaldı. Kitap kaç sayfadır?","Kalan kısım %100 − %30 = %70’tir. %70’i 84 ise %10’u 84 ÷ 7 = 12, tamamı 12 × 10 = 120 sayfadır.","120 sayfa")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Velilere kısa not</h2>
<p>Alışveriş bu konu için iyi bir alıştırmadır. Çocuğunuza iki farklı büyüklükteki paketin hangisinin ucuz olduğunu ya da etiketteki indirimden sonra fiyatın kaç olacağını sorabilirsiniz. Cevaptan çok, neden bölme ya da çarpma yaptığını anlatmasını isteyin.</p>

<h2>Sık sorulan sorular</h2>
<h3>Oran ile kesir aynı şey mi?</h3>
<p>Kesirle yazılabilirler ama oran iki parçayı da karşılaştırabilir. 40 : 60 masa örneğinde 60, bütün değil öteki kenardır.</p>
<h3>Problemde tek bir yol mu var?</h3>
<p>Hayır. Birim oranı bulabilir, denk oran tablosu kurabilir ya da çift sayı doğrusu çizebilirsin. Sonucunu bir bölmeyle doğrula.</p>
<h3>Yüzdeyi hızlı nasıl bulurum?</h3>
<p>Önce %10’unu bul (10’a böl). %30 için bunu 3 ile çarp, %5 için yarısını al.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> çarpma ve bölme, kesirleri sadeleştirme, ondalık gösterim ve uzunluk ile zaman birimlerini çevirme.</p>
"""
Y=Y.replace(' ÷ ','&nbsp;÷&nbsp;').replace(' × ','&nbsp;×&nbsp;').replace(' : ','&nbsp;:&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["7. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: 2 : 3 = 4 : 6 parça modeli ----------
o=''
def sira(y,n,f,s):
    return ''.join(f'<rect x="{30+i*48}" y="{y}" width="44" height="38" rx="6" fill="{f}" stroke="{s}" stroke-width="2.5"/>' for i in range(n))
o+=sira(20,2,K,KK)+sira(64,3,'#ffd58a',AM)+tx(322,70,'2 : 3',28,KK,'end')
o+=sira(138,4,K,KK)+sira(182,6,'#ffd58a',AM)+tx(322,166,'4 : 6',28,KK,'end')
o+=f'<path d="M175 110v14" stroke="{KK}" stroke-width="3.5"/><path d="M175 134l-8 -11h16z" fill="{KK}"/>'+tx(190,128,'× 2',22,K,'start')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 232" width="420" height="278" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"7. Sınıf · Matematik","baslik":"Oran ve Doğru Orantı","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"2 : 3 = 4 : 6","tema":"lgs"}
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
