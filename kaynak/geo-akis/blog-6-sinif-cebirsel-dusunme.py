"""6. Sınıf Cebirsel İfadeler ve Örüntüler: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-6-sinif-cebirsel-dusunme.py ; python3 araclar/gorsel.py 6-sinif-cebirsel-dusunme"""
import os,json,re,fcntl,math
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='6-sinif-cebirsel-dusunme'
ONIZ='/home/claude/is/yazi/6-sinif-cebirsel-dusunme/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='6. Sınıf Cebirsel İfadeler: Harflerden Örüntülere'
assert len(BASLIK)<=65 and BASLIK.startswith('6. Sınıf')
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
T,TT='#a86400','#ffe6a8'

# ---------- sayısal ifadelerin denetimi ----------
assert all(x+(2*x+15)==3*x+15 for x in range(50))
assert 3*40+15==135
assert all(2*n+3*n+4==5*n+4 for n in range(20)) and all(2*(x+7)==2*x+14 for x in range(20))
assert [6*n+3 for n in (1,2,3,10)]==[9,15,21,63]
assert (12-2)*180==1800 and 360//12==30
assert all(5*(x+2)-4==5*x+6 for x in range(20)) and 5*(7+2)-4==41

# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}" stroke-linecap="round"/>'
def da(x,y,r,f=A,s=K):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ok(x,y1,y2):return ln(x,y1,x,y2-7,T,2.4)+f'<path d="M{x} {y2}l-6 -9h12z" fill="{T}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'

# 1 harf: kare çevresi
g=kut(30,16,120,120,A,KK,0)+tx(90,156,'s',20)+tx(166,82,'s',20)+tx(90,12,'s',16)+tx(16,82,'s',20)
g+=tx(270,56,'Karenin çevresi',15)+tx(270,86,'s + s + s + s',18,K)+tx(270,118,'= 4s',24,T)
f1=sv(168,g)
# 2 terimler
g=''
for x,m,f,s,alt in ((8,'5n',A,K,'katsayı 5'),(130,'2k',A,K,'katsayı 2'),(252,'11',TT,T,'sabit terim')):
    g+=kut(x,14,100,56,f,s,10)+tx(x+50,52,m,28)+tx(x+50,94,alt,14,KK if s==K else T)
g+=tx(119,50,'+',26,KOY)+tx(241,50,'+',26,KOY)
f2=sv(104,g)
# 3 denk ifadeler: iki sepet
g=''
for i,x0 in enumerate((14,188)):
    g+=kut(x0,26,158,86,'#fff',T,14)+tx(x0+79,18,f'{i+1}. sepet',13,'#4b6a72')
    g+=kut(x0+10,38,138,28,A,K,6)+tx(x0+79,58,'x elma',15)
    for j in range(7):g+=da(x0+19+j*20,90,8.5,TT,T)
g+=tx(180,134,'7 armut + 7 armut = 14 armut',13,T)+tx(180,166,'2(x + 7) = 2x + 14',20)
f3=sv(178,g)
# 4 örüntü: lamba dizisi (6n + 3)
g=''
def lamba(x,y):return da(x,y,6.5,TT,T)
for n,y in ((1,28),(2,88),(3,148)):
    say=0
    g+=kut(14,y-18,22*3*n+44,40,'#fff','#9fc9d1',20)
    g+=lamba(30,y+1);say+=1
    for i in range(3*n+1):
        g+=lamba(52+i*22,y-7)+lamba(52+i*22,y+10);say+=2
    assert say==6*n+3
    g+=tx(354,y-3,f'{n}. adım',12,'#4b6a72','end')+tx(354,y+16,f'{say} lamba',13,KK,'end')
f4=sv(176,g)
# 5 çokgen: onikigen ve dış açı
P=[(100+78*math.cos(math.radians(15+30*i)),100-78*math.sin(math.radians(15+30*i))) for i in range(12)]
g=f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in P)}" fill="{A}" stroke="{KK}" stroke-width="2.4"/>'
for i in range(2,11):g+=ln(round(P[0][0],1),round(P[0][1],1),round(P[i][0],1),round(P[i][1],1),T,1.4)
g+=da(round(P[0][0],1),round(P[0][1],1),5,T,T)
g+=tx(272,58,'12 kenar',17)+tx(272,86,'10 üçgen',17,T)+tx(272,122,'10 · 180°',17,K)+tx(272,146,'= 1800°',19,K)
f5=sv(190,g)
# 6 algoritma
g=''
adim=[('x’i al','7'),('2 ekle','9'),('5 ile çarp','45'),('4 çıkar','41')]
ifd=['x','x + 2','5(x + 2)','5(x + 2) − 4']
g+=tx(75,18,'Komut',14,'#4b6a72')+tx(212,18,'İfade',14,'#4b6a72')+tx(320,18,'x = 7',14,T)
for i,((k,v),e) in enumerate(zip(adim,ifd)):
    y=28+i*52
    g+=kut(10,y,130,36,A,K,6)+tx(75,y+24,k,15)+kut(152,y,122,36,'#fff',K,6)+tx(213,y+24,e,15)+kut(286,y,68,36,TT,T,6)+tx(320,y+24,v,17)
    if i:g+=ok(75,y-16,y)
f6=sv(232,g)

SEK=[('1',f1,'Kenarı s olan karenin çevresi: 4s'),
('2',f2,'5n + 2k + 11 ifadesinin terimleri, katsayıları ve sabit terimi'),
('3',f3,'İki sepetin her birinde x elma ve 7 armut: 2x + 14'),
('4',f4,'Lamba dizisinde 1, 2 ve 3. adımda 9, 15 ve 21 lamba var'),
('5',f5,'On iki kenarlı çokgen bir köşeden çizilen köşegenlerle 10 üçgene ayrılır'),
('6',f6,'Algoritmanın adımları, ifadesi ve x = 7 için değerleri')]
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="6. sınıf cebirsel ifadeler ve örüntüler konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Matematikte bazen bir sayıyı henüz bilmeyiz, bazen de o sayı sürekli değişir. Böyle durumlarda sayının yerine bir harf yazarız. Aşağıda bu fikri adım adım anlatıyorum: cebirsel ifadeler, örüntüler, çokgen açıları ve algoritmalar. Sonunda üç çözümlü örnek var. Önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Cebirsel İfadeler ve Örüntüler – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Cebirsel İfadeler ve Örüntüler – Yeni Nesil Test (PDF)</a></div>

<h2>Değişken nedir?</h2>
<p><strong>Değişken</strong>, bilinmeyen ya da değişebilen bir sayıyı gösteren harftir. Harf, sayı ve işlemlerle yazılan anlatıma <strong>cebirsel ifade</strong> denir.</p>
{sek('1')}
<p>Buradaki s, kenarın kendisi değil, uzunluğunu gösteren sayıdır. 4s yazımı “4 çarpı s” demektir.</p>

<h2>Terim, katsayı ve sabit terim</h2>
<p>Toplama ve çıkarma işaretleri ifadeyi <strong>terimlere</strong> ayırır. Harfle çarpılan sayı <strong>katsayıdır</strong>. Harfi olmayan sayı <strong>sabit terimdir</strong>.</p>
{sek('2')}
<p>Harfin yanında sayı görünmüyorsa katsayı 1’dir: n = 1 · n.</p>

<h2>Denk ifadeler ve parantez</h2>
<p>Aynı harfli terimler birleşir: 2n + 3n + 4 = 5n + 4. Sabit terim harfli terimlere katılmaz. Parantezin önündeki sayı ise içerideki her terimle çarpılır.</p>
{sek('3')}
<p>Harfin her değeri için aynı sonucu veren ifadelere <strong>denk ifadeler</strong> denir. x = 1 yazarsan iki yan da 16 eder.</p>

<h2>Örüntüde n. adım</h2>
<p>Sayılar hep aynı miktarda artıyorsa o miktar n’nin katsayısıdır. Sonra 1. adımı tutturacak sayıyı eklersin ya da çıkarırsın.</p>
{sek('4')}
<p>Lamba sayısı 9, 15, 21 diye gidiyor. Fark 6’dır. 1. adımda 6 · 1 = 6 eder, 9 için 3 eklemek gerekir. Kural 6n + 3 olur ve 10. adımda 63 lamba bulunur. Adımları yatay eksende, lamba sayısını dikey eksende gösterirsen noktalar aynı doğru üzerinde dizilir.</p>

<h2>Çokgenlerde açı örüntüsü</h2>
<p>Bir çokgeni tek köşesinden köşegenlerle üçgenlere ayırırsan, kenar sayısından 2 eksik üçgen oluşur. Bu yüzden iç açıların toplamı (n − 2) · 180°’dir.</p>
{sek('5')}
<p><strong>Dış açı</strong>, bir kenarın uzantısı ile komşu kenar arasındaki açıdır. Kenarları ve açıları eşit olan <strong>düzgün</strong> çokgende bir dış açı 360° ÷ n olur. Düzgün on ikigende bu 30°’dir.</p>

<h2>Cebirsel ifadeli algoritmalar</h2>
<p><strong>Algoritma</strong>, sırası belli adımlardır. Her adımı ifadeye eklersen algoritmanın çıktısını tek satırda yazarsın.</p>
{sek('6')}
<p>Parantez burada önemlidir. Toplamadan sonra çarpma geldiği için x + 2 paranteze alınır. 5(x + 2) − 4 ifadesi 5x + 6’ya denktir.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Harfi bir nesnenin adı sanmak.</li>
<li>Farklı harfli terimleri toplamak.</li>
<li>Parantez dışındaki sayıyı yalnız ilk terimle çarpmak.</li>
<li>Değer koyarken 4a’yı iki rakam gibi yan yana yazmak.</li>
<li>Örüntünün kuralını yalnız bir adımda denemek.</li>
<li>İç açı toplamında kenar sayısını doğrudan 180 ile çarpmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Ece’nin x TL’si var. Kardeşinin parası, Ece’ninkinin 2 katından 15 TL fazla. İkisinin toplam parasını veren ifade nedir? x = 40 ise toplam kaç TL’dir?","Kardeşinin parası 2x + 15 TL’dir. Toplam: x + 2x + 15 = 3x + 15. x yerine 40 yaz: 3 · 40 + 15 = 135.","3x + 15; x = 40 için 135 TL")}
{ex(2,"Bir kenarı x + 3 santimetre olan eşkenar üçgenin çevresi hangi ifadedir?","Üç kenar eşittir: 3(x + 3). 3 sayısını x ile de 3 ile de çarp.","(3x + 9) cm")}
{ex(3,"Düzgün bir çokgen biçimindeki masanın kenar sayısı 8’dir. İç açılarının toplamı ve bir iç açısı kaç derecedir?","8 − 2 = 6 üçgen oluşur: 6 · 180° = 1080°. Açılar eşit olduğundan 1080° ÷ 8 = 135°.","Toplam 1080°, bir iç açı 135°")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kendin çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Veliler ve öğrenciler soruyor</h2>
<h3>3x ile x + 3 aynı şey mi?</h3>
<p>Hayır. 3x, x’in 3 katıdır; x + 3, x’ten 3 fazladır. x = 5 için biri 15, öteki 8 eder.</p>
<h3>İki ifadenin denk olup olmadığını nasıl anlarım?</h3>
<p>Birkaç sayı deneyebilirsin. Sonuçlar bir kez bile farklı çıkarsa denk değildirler. Denk olduklarını göstermek için ifadeleri sadeleştirip karşılaştır.</p>
<h3>Evde nasıl çalışılabilir?</h3>
<p>Market fişinden ya da bilet fiyatlarından kısa ifadeler yazdırın. Çocuktan her harfin hangi sayıyı gösterdiğini söylemesini isteyin.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> doğal sayılarda dört işlem, işlem önceliği, parantezli işlemler, üçgenin iç açıları toplamı.</p>
"""
Y=Y.replace(' · ','&nbsp;·&nbsp;').replace(' ÷ ','&nbsp;÷&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["6. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: büyüyen kare dizisi ve harfli kutu ----------
o=''
say=[]
for n,x0 in ((1,24),(2,88),(3,180)):
    c=0
    for i in range(n):
        o+=kut(x0+i*26,126,24,24,A,K,4);c+=1
        o+=kut(x0+i*26,152,24,24,A,K,4);c+=1
    o+=kut(x0+n*26,152,24,24,TT,T,4);c+=1
    say.append(c)
    o+=tx(x0+(n+1)*13,200,str(c),22,KK)
assert say==[3,5,7]
o+=tx(315,170,'…',30,KK)
for x,m,f,s in ((60,'n',TT,T),(152,'2n + 1',A,K)):
    w=58 if m=='n' else 150
    o+=kut(x,28,w,58,f,s,10)+tx(x+w/2,68,m,32,KK)
o+=ln(122,57,143,57,T,5)+'<path d="M150 57l-11 -8v16z" fill="#a86400"/>'
o+=tx(175,238,'n. adımda kaç kare?',20,T)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"6. Sınıf · Matematik","baslik":'<span style="display:block;font-size:76px;line-height:1">Cebirsel<br>İfadeler ve<br>Örüntüler</span>',"alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"3(k + 1) = 3k + 3","tema":"lgs"}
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
