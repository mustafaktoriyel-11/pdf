"""7. Sınıf Tam Sayılar ve Rasyonel Sayılar: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-7-sinif-sayilar-1.py ; python3 araclar/gorsel.py 7-sinif-sayilar-1"""
import os,json,re,fcntl
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='7-sinif-sayilar-1'
ONIZ='/home/claude/is/yazi/7-sinif-sayilar-1/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='7. Sınıf Tam ve Rasyonel Sayılar: İşaretleri Karıştırma'
assert len(BASLIK)<=65 and BASLIK.startswith('7. Sınıf')
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'

# ---------- sayısal ifadelerin denetimi ----------
assert -6+4==-2 and 3-8==-5 and 3+(-8)==-5 and 2-(-7)==9
assert (-1)*3==-3 and (-1)*(-3)==3 and (-4)*(-9)==36 and F(-54,6)==-9
assert F(3,4)==F('0.75') and F(2,5)==F('0.4')
assert F(5,12)-F(3,4)==F(-1,3) and F(-4,7)*F(21,8)==F(-3,2) and F(2)/F(2,5)==5
assert [(a,b) for a in range(-12,13) for b in range(a,13) if a*b==-12 and a+b==-1]==[(-4,3)]
assert 2-5+0-(-3+1)==-1 and F(1,3)-F(-2,5)==F(11,15)

# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'

# 1 baraj gölü: normal seviye 0
g='<rect x="70" y="70" width="270" height="86" fill="#d4eef2"/>'+ln(40,70,340,70,'#a86400',3)+tx(36,75,'0',17,'#a86400','end')
g+=ln(70,22,340,22,K,2)+tx(36,27,'+3',17,K,'end')+ln(70,118,340,118,KK,2)+tx(36,123,'−3',17,KK,'end')
g+=tx(205,17,'ilkbahar: normalin 3 m üstü',13,K)+tx(205,62,'normal seviye',13,'#a86400')+tx(205,140,'yaz sonu: normalin 3 m altı',13,KK)
f1=sv(164,g)
# 2 sayı doğrusunda toplama
def X(v):return 40+(v+7)*35
g=ln(20,80,345,80,KOY,1.8)
for v in range(-7,2):
    g+=ln(X(v),74,X(v),86,KOY,1.4)+tx(X(v),106,str(v).replace('-','−'),15)
g+=f'<path d="M{X(-6)} 72Q{X(-4)} 6 {X(-2)} 72" fill="none" stroke="{K}" stroke-width="2.6"/><path d="M{X(-2)} 72l-11 -7l9 -6z" fill="{K}"/>'
g+=tx(X(-4),28,'+4',17,K)+f'<circle cx="{X(-6)}" cy="80" r="6" fill="{KK}"/><circle cx="{X(-2)}" cy="80" r="6" fill="{K}"/>'
g+=tx(180,134,'(−6) + 4 = −2',19)
f2=sv(144,g)
# 3 (−1) ile çarpmak: 0'ın öbür yanına geçmek
def X(v):return 180+v*42
def yayc(a,b,y,r):
    s=1 if b>a else -1
    return (f'<path d="M{X(a)} {y}Q{X(0)} {y-66} {X(b)} {y}" fill="none" stroke="{r}" stroke-width="2.6"/>'
            f'<path d="M{X(b)} {y}l{-12*s} -3l{7*s} -8z" fill="{r}"/>')
g=''
for y,a,r,m in ((66,3,K,'(−1) × 3 = −3'),(168,-3,'#a86400','(−1) × (−3) = 3')):
    g+=ln(12,y,348,y,KOY,1.8)
    for v in range(-4,5):g+=ln(X(v),y-5,X(v),y+5,KOY,1.3)+tx(X(v),y+24,str(v).replace('-','−'),14)
    g+=yayc(a,-a,y-8,r)+f'<circle cx="{X(a)}" cy="{y}" r="6" fill="{r}"/>'+tx(180,y+48,m,17,r)
f3=sv(226,g)
# 4 yüzlük kare
def yuzluk(x0,n,m1,m2):
    g=''
    for i in range(100):
        sut,sat=i//10,i%10
        g+=f'<rect x="{x0+sut*15}" y="{8+sat*15}" width="15" height="15" fill="{K if i<n else "#fff"}" stroke="{KK}" stroke-width=".7"/>'
    return g+tx(x0+75,182,m1,17)+tx(x0+75,204,m2,13,'#4b6a72')
f4=sv(212,yuzluk(14,75,'3/4 = 0,75','100 karenin 75’i')+yuzluk(196,40,'2/5 = 0,4','100 karenin 40’ı'))
# 5 bölme: 2'nin içinde kaç tane 2/5
def X(v):return 30+v*150
g=ln(20,70,345,70,KOY,1.8)
for i in range(11):
    g+=ln(X(i/5),64,X(i/5),76,KOY,1.3)
for v in (0,1,2):g+=tx(X(v),96,str(v),17)
for i in range(5):
    a,b=X(2*i/5),X(2*(i+1)/5)
    g+=f'<path d="M{a} 62Q{(a+b)/2} 10 {b} 62" fill="none" stroke="{K}" stroke-width="2.4"/>'+tx((a+b)/2,26,str(i+1),15,K)
g+=tx(180,124,'2 ÷ 2/5 = 5',19)
f5=sv(134,g)

SEK=[('1',f1,'Baraj gölünde normal su seviyesi 0; 3 metre üstü +3, 3 metre altı −3'),
('2',f2,'Sayı doğrusunda −6 noktasından 4 birim sağa gidip −2 noktasına varma'),
('3',f3,'Bir sayıyı −1 ile çarpınca sayı doğrusunda sıfırın öbür yanındaki eşit uzaklıktaki noktaya geçilir'),
('4',f4,'Yüzlük karede 3/4 ve 2/5 kesirlerinin ondalık gösterimleri'),
('5',f5,'Sayı doğrusunda 2’ye kadar 2/5 uzunluğunda beş sıçrama')]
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="7. sınıf tam sayılar ve rasyonel sayılar konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Tam sayılar ve rasyonel sayılar 7. sınıf matematiğinin temel taşıdır. Bu konuda en çok işaretler karışır. Aşağıda her kuralı bir resimle anlatıyorum; sonunda üç çözümlü örnek var. Veliler de aynı resimleri kullanarak evde birlikte çalışabilir. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Tam ve Rasyonel Sayılar – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Tam ve Rasyonel Sayılar – Yeni Nesil Test (PDF)</a></div>

<h2>Tam sayılar ne işe yarar?</h2>
<p>Doğal sayılarla “kaç tane” olduğunu söylersin. Bir de <strong>yön</strong> belirtmek gerektiğinde tam sayılar devreye girer. Başlangıç olarak seçtiğin yere 0 dersin. Bir yana doğru pozitif, öbür yana doğru negatif sayılar kullanırsın.</p>
{sek('1')}
<p>Bir sayının 0’a olan uzaklığına <strong>mutlak değer</strong> denir. +3 ile −3 farklı yönleri gösterir ama ikisinin de mutlak değeri 3’tür: |3| = |−3| = 3.</p>

<h2>Toplama ve çıkarma</h2>
<p>Sayı doğrusunda pozitif sayı eklemek sağa, negatif sayı eklemek sola gitmektir.</p>
{sek('2')}
<p>Çıkarma için tek bir kural yeter: <strong>çıkan sayının işaretini değiştirip topla.</strong> Örneğin 3 − 8 = 3 + (−8) = −5 ve 2 − (−7) = 2 + 7 = 9 olur.</p>

<h2>Çarpma ve bölmede işaret</h2>
<p>Bir sayıyı −1 ile çarpmak, onu 0’ın öbür yanındaki eşine götürür. Bunu iki kez yaparsan başladığın yere dönersin.</p>
{sek('3')}
<ul>
<li><strong>İşaretler aynıysa</strong> sonuç pozitiftir: (−4) × (−9) = 36</li>
<li><strong>İşaretler farklıysa</strong> sonuç negatiftir: (−54) ÷ 6 = −9</li>
</ul>
<p>Bu kural yalnız çarpma ve bölme içindir. Toplamada iki eksi yan yana gelince sonuç artı olmaz: (−2) + (−5) = −7.</p>

<h2>Rasyonel sayılar ve ondalık gösterim</h2>
<p>a ve b tam sayı, b sıfırdan farklı olmak üzere a/b biçiminde yazılabilen her sayı <strong>rasyonel sayıdır</strong>. Payı paydaya bölersen ondalık gösterimi bulursun.</p>
{sek('4')}
<p>Bölme bitiyorsa gösterim <strong>sonludur</strong>. Kalanlar tekrar ediyorsa bir ya da birkaç rakam durmadan yinelenir; buna <strong>devirli</strong> gösterim denir. Örneğin 5/9 = 0,555… olur.</p>

<h2>Rasyonel sayılarla dört işlem</h2>
<ul>
<li><strong>Toplama ve çıkarma:</strong> paydaları eşitle. 5/12 − 3/4 = 5/12 − 9/12 = −4/12 = −1/3</li>
<li><strong>Çarpma:</strong> paylar kendi arasında, paydalar kendi arasında çarpılır. (−4/7) × (21/8) = −3/2</li>
<li><strong>Bölme:</strong> bölenin çarpmaya göre tersiyle çarp. Bölme, “içinde kaç tane var?” sorusunu da cevaplar.</li>
</ul>
{sek('5')}

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Negatif sayılarda 0’a daha uzak olanı daha büyük sanmak. −9, −4’ten küçüktür.</li>
<li>Kesirleri toplarken paydaları da toplamak.</li>
<li>Bölmede bölünen kesri ters çevirmek. Ters çevrilen, bölen kesirdir.</li>
<li>Çıkarma ve bölmede sayıların yerini değiştirmek.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Çarpımları −12, toplamları −1 olan iki tam sayı hangileridir?","Çarpım negatif olduğuna göre sayılardan biri pozitif, biri negatiftir. 12’yi veren çiftleri dene: 1 ve 12, 2 ve 6, 3 ve 4. Toplamı −1 yapan çift 3 ile −4’tür.","3 ve −4")}
{ex(2,"Bir sayı tablosunda her satırın toplamı aynıdır. Birinci satırda 2, −5, 0; ikinci satırda −3, ▢, 1 yazıyor. ▢ kaçtır?","Birinci satırın toplamı 2 + (−5) + 0 = −3 olur. İkinci satırda −3 + 1 = −2 var. −3’e ulaşmak için −1 eklenir.","−1")}
{ex(3,"Sayı doğrusunda −2/5 ile 1/3 noktaları arasındaki uzaklık kaç birimdir?","Sağdaki sayıdan soldakini çıkar: 1/3 − (−2/5) = 1/3 + 2/5 = 5/15 + 6/15 = 11/15.","11/15 birim")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetindeki 10 kutuyu sırayla oku, “Sen dene” sorularını çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Her tam sayı rasyonel sayı mıdır?</h3>
<p>Evet. Paydasına 1 yazabilirsin: −8 = −8/1.</p>
<h3>Sıfır pozitif mi negatif mi?</h3>
<p>İkisi de değildir. Pozitif ve negatif sayıları ayıran noktadır.</p>
<h3>İki kesir arasında her zaman başka bir sayı var mı?</h3>
<p>Evet. Paydaları büyüterek ya da iki sayının tam ortasını alarak her seferinde yeni bir rasyonel sayı bulabilirsin.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> kesirlerde sadeleştirme ve genişletme, ondalık gösterimde basamaklar, dört işlem.</p>
"""
Y=Y.replace(' × ','&nbsp;×&nbsp;').replace(' ÷ ','&nbsp;÷&nbsp;')
assert 'LGS' not in Y and '8. Sınıf' not in Y
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["7. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: sayı doğrusu ve sıfır çiftleri ----------
o=''
def pul(x,y,art):
    r,d=(K,'#d4eef2') if art else ('#a86400','#ffe6a8')
    return f'<circle cx="{x}" cy="{y}" r="24" fill="{d}" stroke="{r}" stroke-width="3"/>'+tx(x,y+11,'+' if art else '−',32,r)
for i in range(4):
    x=58+i*78
    if i<2:o+=f'<rect x="{x-32}" y="10" width="64" height="124" rx="30" fill="none" stroke="#5f7378" stroke-width="2.5"/>'
    if i<2:o+=pul(x,42,True)
    o+=pul(x,102,False)
def X(v):return 175+v*50
o+=ln(8,188,342,188,KOY,3)
for v in range(-3,4):o+=ln(X(v),180,X(v),196,KOY,2.4)+tx(X(v),224,str(v).replace('-','−'),22)
o+=f'<circle cx="{X(-2)}" cy="188" r="10" fill="#a86400"/><path d="M{X(0)} 176Q{X(-1)} 132 {X(-2)} 176" fill="none" stroke="#a86400" stroke-width="3.5"/><path d="M{X(-2)} 176l5 -16l10 9z" fill="#a86400"/>'
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"7. Sınıf · Matematik","baslik":"Tam ve Rasyonel Sayılar","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"(+2) + (−4) = −2","tema":"lgs"}
with open('/home/claude/is/konular.lock','w') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    L=json.load(open(j,encoding='utf-8'))
    if not any(k['ad']==AD for k in L):
        t=open(j,encoding='utf-8').read().rstrip();assert t.endswith(']')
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
