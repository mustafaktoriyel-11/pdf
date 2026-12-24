"""5. Sınıf Doğal Sayılar ve İşlemler: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-5-sinif-dogal-sayilar.py ; python3 araclar/gorsel.py 5-sinif-dogal-sayilar"""
import os,json,re,fcntl
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='5-sinif-dogal-sayilar'
ONIZ='/home/claude/is/yazi/5-sinif-dogal-sayilar/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='5. Sınıf Doğal Sayılar: Milyarlardan Problem Çözmeye'
assert len(BASLIK)<=65
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
AM,AMA='#a86400','#ffe6a8'
def N(n):return f'{n:,}'.replace(',','\u00a0')

# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'

# 1 bölükler
sayi1=84600007125
assert [sayi1//10**9, sayi1//10**6%1000, sayi1//1000%1000, sayi1%1000]==[84,600,7,125]
g=''
for i,(ad,r,oku) in enumerate([('milyarlar','84','seksen dört'),('milyonlar','600','altı yüz'),('binler','007','yedi'),('birler','125','yüz yirmi beş')]):
    x=4+i*89;c=(K,A) if i%2==0 else (AM,AMA)
    g+=kut(x,6,84,28,c[1],c[0])+tx(x+42,25,ad,13)+kut(x,40,84,48,'#fff',c[0])+tx(x+42,73,r,28)+tx(x+42,110,oku,12,c[0])
    if i<3:g+=tx(x+42,128,('milyar','milyon','bin')[i],12,c[0])
f1=sv(136,g)
# 2 yazma
s2=60000320
assert s2==60*10**6+320
g=kut(40,6,130,34,A,K,17)+tx(105,28,'altmış milyon',14)+kut(236,6,110,34,A,K,17)+tx(291,28,'üç yüz yirmi',13)
for i,(r,ad) in enumerate([('60','milyonlar'),('000','binler'),('320','birler')]):
    x=50+i*100;bos=r=='000'
    g+=kut(x,66,82,50,AMA if bos else '#fff',AM if bos else KK)+tx(x+41,101,r,28,AM if bos else KK)+tx(x+41,136,ad,12,'#4b6a72')
g+=ln(105,42,91,62,K,2.5)+ln(291,42,291,62,K,2.5)+tx(180,162,'Binler söylenmedi: yerine 000 yazılır.',13,AM)
f2=sv(172,g)
# 3 basamak değeri
s3='2908631'
parca=[int(h)*10**(6-i) for i,h in enumerate(s3)]
assert sum(parca)==2908631
ad=['milyonlar','yüz binler','on binler','binler','yüzler','onlar','birler']
g=''
for i,(h,v,a) in enumerate(zip(s3,parca,ad)):
    y=6+i*36;bos=h=='0'
    g+=tx(116,y+22,a,14,'#4b6a72','end')+kut(130,y,44,31,'#fff' if bos else A)+tx(152,y+23,h,19)+tx(204,y+22,'→',17,K)+tx(336,y+22,N(v),18,'#8aa3a9' if bos else KK,'end')
f3=sv(260,g)
# 4 şerit model
toplam=48;pay=toplam//4
assert pay*4==toplam and pay==12
g=tx(8,42,'Armut',14,KK,'start')+kut(78,20,60,36,AMA,AM,4)+tx(108,44,'?',18,AM)+tx(8,92,'Elma',14,KK,'start')
for i in range(3):g+=kut(78+i*60,70,60,36,A,K,4)+tx(108+i*60,94,'?',18,K)
g+=f'<path d="M272 20h10v86h-10" fill="none" stroke="{KK}" stroke-width="2"/>'+tx(320,69,'48 ağaç',15)
g+=tx(180,134,'4 eş parça: 48 ÷ 4 = 12',16)+tx(180,158,'Armut: 12   •   Elma: 3 × 12 = 36',15,K)
f4=sv(170,g)
# 5 sayı doğrusunda sayarak çıkarma
bas,son=5460,8000
adim=[(5460,5500),(5500,6000),(6000,8000)]
assert sum(b-a for a,b in adim)==son-bas==2540
xs={5460:30,5500:98,6000:190,8000:330}
g=ln(14,90,346,90,KOY,2)
for v,x in xs.items():g+=f'<circle cx="{x}" cy="90" r="5" fill="{K}"/>'+tx(x,114,N(v),13)
for a,b in adim:
    p,q=xs[a],xs[b];g+=f'<path d="M{p} 84Q{(p+q)/2} 30 {q} 84" fill="none" stroke="{AM}" stroke-width="2.4"/>'+tx((p+q)/2,46,'+'+N(b-a),14,AM)
g+=tx(180,146,'40 + 500 + '+N(2000)+' = '+N(2540),16)
f5=sv(158,g)
# 6 çarpmayı parçalama
assert 6*200+6*40+6*8==6*248==1488
g=tx(180,20,'6 × 248 = ?',18)
x=44
for w,et,s in ((170,'200',1200),(86,'40',240),(50,'8',48)):
    g+=tx(x+w/2,48,et,16,K)+kut(x,58,w,70,A if et!='40' else AMA,KK,0)+tx(x+w/2,100,N(s),18)
    x+=w
g+=tx(24,100,'6',18,AM)+tx(180,158,N(1200)+' + 240 + 48 = '+N(1488),17)
f6=sv(170,g)
# 7 100 gün kaç hafta
assert divmod(100,7)==(14,2)
g=''
for i in range(100):
    s,h=i//7,i%7
    x=16+(s%5)*68+h*8.4;y=16+(s//5)*24
    g+=f'<circle cx="{x}" cy="{y}" r="3.7" fill="{AM if s==14 else K}"/>'
g+=tx(180,100,'100 = 7 × 14 + 2',18)+tx(180,124,'14 tam hafta ve 2 gün',15,AM)
f7=sv(136,g)

SEK=[('1',f1,'84 600 007 125 sayısının milyarlar, milyonlar, binler ve birler bölükleri'),
('2',f2,'Altmış milyon üç yüz yirmi sayısının bölük kutularına yazılışı'),
('3',f3,'2 908 631 sayısındaki rakamların basamak değerleri'),
('4',f4,'Elma ağaçları armut ağaçlarının 3 katı olan bahçe için şerit model'),
('5',f5,'5 460 ile 8 000 arasındaki farkın sayı doğrusunda üç sıçramayla bulunması'),
('6',f6,'6 çarpı 248 işleminin 200, 40 ve 8 parçalarına ayrılması'),
('7',f7,'100 günün 14 hafta ve 2 gün olarak gruplanması')]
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
assert 235*8+128*6==2648 and 36*25-148==752 and 612+1389+2004==4005 and 600+1400+2000==4000
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="5. sınıf doğal sayılar konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Doğal sayılar 0, 1, 2, 3 diye sayarken kullandığın sayılardır ve sonu yoktur. Bu yazıda büyük sayıları okumayı, yazmayı ve dört işlemle problem çözmeyi öğreneceksin. Her başlıkta bir şekil var. Önce şekle bak, sonra açıklamayı oku.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Doğal Sayılar – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Doğal Sayılar – Yeni Nesil Test (PDF)</a></div>

<h2>Büyük sayılar nasıl okunur?</h2>
<p>Sayının rakamlarını <strong>sağdan başlayarak üçer üçer</strong> ayır. Her üçlü gruba <strong>bölük</strong> denir. Sırasıyla birler, binler, milyonlar ve milyarlar bölüğü vardır.</p>
{sek('1')}
<p>Okurken soldan başla. Her bölükteki sayıyı söyle, sonra bölüğün adını ekle. “Birler” adı söylenmez. {N(84600007125)} sayısı “seksen dört milyar altı yüz milyon yedi bin yüz yirmi beş” diye okunur.</p>

<h2>Büyük sayılar nasıl yazılır?</h2>
<p>En soldaki bölükten sonra gelen her bölükte <strong>üç rakam</strong> olmalıdır. Söylenmeyen bölüğe 000 yazılır. Eksik basamaklar da 0 ile doldurulur.</p>
{sek('2')}

<h2>Basamak değeri ve çözümleme</h2>
<p>Bir rakamın <strong>basamak değeri</strong>, durduğu yere göre değişir. {N(2908631)} sayısındaki 9 rakamı yüz binler basamağındadır. Değeri {N(900000)} olur.</p>
{sek('3')}
<p>Sayıyı basamak değerlerinin toplamı olarak yazmaya <strong>çözümleme</strong> denir:</p>
<p><strong>{N(2908631)} = {N(2000000)} + {N(900000)} + {N(8000)} + 600 + 30 + 1</strong></p>

<h2>Problem çözmenin dört adımı</h2>
<ol>
<li><strong>Anla:</strong> Ne verilmiş, ne soruluyor?</li>
<li><strong>Planla:</strong> Bir şerit model çiz.</li>
<li><strong>Çöz:</strong> İşlemi yap.</li>
<li><strong>Kontrol et:</strong> Sonuç mantıklı mı?</li>
</ol>
<p>Şerit model, sayıları uzunluk gibi gösteren bir çizimdir. Örneğin bir bahçede elma ağaçları armut ağaçlarının 3 katı olsun. Toplam 48 ağaç varsa armuta 1 parça, elmaya 3 parça çizersin.</p>
{sek('4')}

<h2>Toplama ve çıkarma</h2>
<p>Parçaları toplarsan bütünü bulursun. Bütünden bir parçayı çıkarırsan öbür parça kalır. Çıkarmayı, küçük sayıdan büyüğe doğru sayarak da yapabilirsin.</p>
<p>Bir okulun hedefi {N(8000)} kapak toplamak. Şimdiye kadar {N(5460)} kapak toplanmış. Kaç kapak daha gerekir?</p>
{sek('5')}

<h2>Çarpma</h2>
<p>Aynı sayıyı tekrar tekrar topluyorsan çarpabilirsin. Büyük sayıyı yüzlük, onluk ve birliklerine ayırmak işi kolaylaştırır.</p>
{sek('6')}

<h2>Bölme ve kalan</h2>
<p>Bölme, bir çokluğu eş gruplara ayırmaktır. Artan sayıya <strong>kalan</strong> denir ve kalan her zaman bölenden küçüktür. Örneğin 100 günün kaç hafta ettiğini bulalım.</p>
{sek('7')}
<p>Kontrol için <strong>bölen × bölüm + kalan</strong> işlemini yap. Sonuç bölünen sayıyı vermelidir.</p>

<h2>Tahmin ederek kontrol etme</h2>
<p>İşleme başlamadan sayıları yakın onluğa ya da yüzlüğe yuvarla. Bulduğun gerçek sonuç tahminden çok uzaksa işlemi yeniden yap. Bir basamak kaymasını böyle hemen fark edersin.</p>

<h2>Çözümlü örnekler</h2>

{ex(1,"Kermeste tanesi 8 liradan 235 poğaça ve bardağı 6 liradan 128 limonata satıldı. Toplam kaç lira kazanıldı?",f"Poğaçalardan 235 × 8 = {N(1880)} lira, limonatalardan 128 × 6 = 768 lira gelir. İkisini toplarsın: {N(1880)} + 768 = {N(2648)}.",f"{N(2648)} lira")}
{ex(2,"Bir albümde 25 sayfa, her sayfada 36 çıkartma yeri var. 148 yer boş kaldığına göre kaç çıkartma yapıştırılmıştır?","Albümdeki bütün yerler 25 × 36 = 900 tanedir. Boş yerleri çıkarırsın: 900 − 148 = 752.","752 çıkartma")}
{ex(3,f"Bir müze üç ayda sırayla 612, {N(1389)} ve {N(2004)} bilet sattı. Toplamı önce tahmin et, sonra hesapla.",f"Yaklaşık değerler 600, {N(1400)} ve {N(2000)} olur; tahmin {N(4000)} eder. Kesin toplam: 612 + {N(1389)} + {N(2004)} = {N(4005)}. Tahmine çok yakın.",f"{N(4005)} bilet")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetindeki kutuları sırayla oku.</li>
<li>“Sen dene” sorularını kâğıtta kendin çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Veliler için kısa not</h2>
<p>Çocuğunuzdan işlemi yapmadan önce “Ne soruluyor?” sorusunu kendi sözleriyle cevaplamasını isteyin. Market fişi, kilometre sayacı ya da kitap sayfaları büyük sayılar ve tahmin için iyi birer alıştırmadır.</p>

<h2>Sık sorulan sorular</h2>
<h3>En büyük doğal sayı hangisidir?</h3>
<p>Böyle bir sayı yoktur. Hangi sayıyı söylersen söyle, 1 ekleyip daha büyüğünü bulursun.</p>
<h3>Baştaki sıfır yazılır mı?</h3>
<p>Sayının en soluna 0 yazılmaz. Aradaki ve sondaki sıfırlar ise yer tutar; silinirse sayı değişir.</p>
<h3>Kalan bölenden büyük ya da ona eşit çıkarsa ne demektir?</h3>
<p>Bölüm küçük seçilmiştir. Bir grup daha yapabilirsin; bölümü artırıp işlemi düzelt.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> dört basamaklı ve daha büyük sayıları okuma, çarpım tablosu, eldeli toplama ve onluk bozarak çıkarma.</p>
"""
Y=Y.replace(' × ','&nbsp;×&nbsp;').replace(' ÷ ','&nbsp;÷&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["5. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: bölük kutuları ve dört işlem ----------
o=''
for i,(r,ad) in enumerate([('12','milyon'),('005','bin'),('040','birler')]):
    x=12+i*112
    o+=f'<rect x="{x}" y="24" width="102" height="76" rx="12" fill="{"#ffe6a8" if i==1 else "#d4eef2"}" stroke="{KK}" stroke-width="3"/>'+tx(x+51,78,r,40,KK)+tx(x+51,126,ad,18,K)
for i,(m,c) in enumerate([('+',K),('−',AM),('×',KK),('÷','#2f96a8')]):
    x=48+i*85
    o+=f'<circle cx="{x}" cy="188" r="34" fill="{c}"/>'+tx(x,203,m,44,'#fff')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"5. Sınıf · Matematik","baslik":"Doğal Sayılar","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"134 = 30 × 4 + 14","tema":"lgs"}
with open('/home/claude/is/konular.lock','a') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    L=json.load(open(j,encoding='utf-8'))
    t=open(j,encoding='utf-8').read().rstrip();assert t.endswith(']')
    blok=lambda k:'\n'.join(' '+l for l in json.dumps(k,ensure_ascii=False,indent=1).split('\n'))
    eski=[k for k in L if k['ad']==AD]
    if not eski:
        open(j,'w',encoding='utf-8').write(t[:-1].rstrip()+',\n'+blok(kayit)+'\n]\n')
    elif eski[0]!=kayit:  # yalnız kendi kaydını günceller
        assert t.count(blok(eski[0]))==1
        open(j,'w',encoding='utf-8').write(t.replace(blok(eski[0]),blok(kayit))+'\n')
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
