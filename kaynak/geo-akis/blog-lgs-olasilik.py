"""8. Sınıf LGS Olasılık: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-olasilik.py ; python3 araclar/gorsel.py lgs-olasilik"""
import os,json,re,math,fcntl
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='lgs-olasilik'
ONIZ='/home/claude/is/yazi/olasilik/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='LGS Olasılık: Olası Durumları Say, Olasılığı Bul'
assert len(BASLIK)<=65
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
def d(x):return F(x.replace(' ','').replace(',','.'))
T=F(10)

# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'


def yay(cx,cy,r,a1,a2,f):
    p=lambda a:(cx+r*math.sin(math.radians(a)),cy-r*math.cos(math.radians(a)))
    (x1,y1),(x2,y2)=p(a1),p(a2)
    return f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{r} {r} 0 {int(a2-a1>180)} 1 {x2:.1f} {y2:.1f}Z" fill="{f}" stroke="{KK}" stroke-width="1.6"/>'
def nk(x,y,r,f,s=KK):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
SARI='#f2b544'

# 1 olası durumlar: dondurma çeşitleri
g=tx(180,20,'Deney: bir dondurma topu seçmek',15)
for i,(ad,r) in enumerate((('vanilya','#fff3cf'),('çikolata','#b98a6a'),('çilek','#f6b9ba'),('fıstık','#bfdc8c'),('limon','#f6e36a'))):
    x=40+i*70
    g+=f'<path d="M{x-17} 66L{x} 108L{x+17} 66Z" fill="#e8c48c" stroke="{KK}" stroke-width="1.6"/>'+nk(x,54,23,r)+tx(x,130,ad,13)
g+=tx(180,162,'5 olası durum',17,K)
f1=sv(174,g)
# 2 olasılık dili
g=ln(42,50,318,50,KK,5)
for i,(ad,alt) in enumerate((('imkânsız','0'),('az olası',''),('eşit şans','1/2'),('çok olası',''),('kesin','1'))):
    x=42+i*69
    g+=nk(x,50,9,K if i in (0,4) else '#fff')+tx(x,28,ad,12)
    if alt:g+=tx(x,82,alt,18,K)
g+=tx(180,108,'sağa gittikçe olasılık büyür',13,'#4b6a72')
f2=sv(118,g)
# 3 eş dilimli çark
g=''
for i,h in enumerate('12345'):
    g+=yay(180,112,100,i*72,(i+1)*72,A if i%2==0 else '#fff')
    a=math.radians(i*72+36);g+=tx(round(180+66*math.sin(a),1),round(119-66*math.cos(a),1),h,20)
g+=nk(180,112,8,'#fff',KOY)+tx(180,238,'her sayının olasılığı 1/5',17,K)
f3=sv(250,g)
# 4 istenen / tüm
def yildiz(cx,cy,f):
    p=' '.join(f'{cx+(26 if k%2==0 else 11)*math.sin(k*math.pi/5):.1f},{cy-(26 if k%2==0 else 11)*math.cos(k*math.pi/5):.1f}' for k in range(10))
    return f'<polygon points="{p}" fill="{f}" stroke="{KK}" stroke-width="1.6"/>'
g=''
dizi='YDYKDYKYD'
for i,t in enumerate(dizi):
    x=52+(i%5)*64+(32 if i>4 else 0);y=36+(i//5)*64
    g+=yildiz(x,y,SARI) if t=='Y' else (nk(x,y,23,A) if t=='D' else kut(x-21,y-21,42,42,'#fff'))
assert dizi.count('Y')==4 and len(dizi)==9
g+=tx(180,158,'yıldız seçme olasılığı: 4 / 9',17,K)
f4=sv(170,g)
# 5 olma + olmama
g=yay(100,100,86,0,72,SARI)+yay(100,100,86,72,360,A)+tx(130,56,'1/5',17)+tx(80,142,'4/5',20)
g+=kut(208,44,20,20,SARI,KK,4)+tx(236,60,'gelir',15,KK,'start')+kut(208,82,20,20,A,KK,4)+tx(236,98,'gelmez',15,KK,'start')
g+=tx(274,146,'1/5 + 4/5 = 1',17,K)
assert F(1,5)+F(4,5)==1
f5=sv(200,g)
# 6 olasılıktan sayıya: 12 bardak, 1/3'ü ödüllü
g=tx(180,20,'12 eş bardak, ödül çıkma olasılığı 1/3',15)
for i in range(12):
    x=45+(i%6)*54;y=44+(i//6)*62
    g+=f'<path d="M{x-20} {y}L{x+20} {y}L{x+13} {y+46}L{x-13} {y+46}Z" fill="{SARI if i<4 else A}" stroke="{KK}" stroke-width="1.6"/>'
g+=tx(180,190,'12 · 1/3 = 4 bardak ödüllü',17,K)
assert 12*F(1,3)==4
f6=sv(202,g)

# ---------- örneklerin denetimi ----------
ayni=[n for n in range(60) if n//10==n%10]
assert ayni==[0,11,22,33,44,55] and F(len(ayni),60)==F(1,10)
kazanma=F(3,4);assert kazanma==3*(1-kazanma)
toplam=9/(1-F(2,5));assert toplam==15 and toplam-9==6

SEK=[('1',f1,'Beş dondurma çeşidi; bir top seçme deneyinin olası durumları'),
('2',f2,'İmkânsızdan kesine olasılık doğrusu: 0, 1/2 ve 1'),
('3',f3,'5 eş dilimli çarkta her sayının olasılığı 1/5'),
('4',f4,'Yıldız, daire ve karelerden oluşan 9 şekilde yıldız seçme olasılığı'),
('5',f5,'Bir olayın olma olasılığı 1/5 ve olmama olasılığı 4/5 olan daire modeli'),
('6',f6,'12 bardağın üçte biri ödüllüyse 4 bardak ödüllü')]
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="8. sınıf LGS olasılık konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Olasılık, bir olayın gerçekleşme şansını sayıyla anlatır. 8. sınıfta işin temeli saymaktır: kaç sonuç çıkabilir, bunların kaçı senin istediğin? Aşağıda konuyu adım adım anlatıyorum; sonunda üç çözümlü örnek var. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Olasılık – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Olasılık – Yeni Nesil Test (PDF)</a></div>

<h2>Olası durum ve olay ne demek?</h2>
<p>Sonucunu önceden kesin olarak bilemediğin bir denemeye <strong>deney</strong> diyelim. Deneyde çıkabilecek her sonuç bir <strong>olası durum</strong>, yani çıktıdır. Beklediğin sonuçların oluşturduğu gruba da <strong>olay</strong> denir.</p>
{sek('1')}
<p>Beş çeşitten bir top seçiyorsan 5 olası durum vardır. “Meyveli çeşit gelmesi” olayında ise yalnız çilek ve limon yer alır.</p>

<h2>Daha fazla, eşit, daha az olasılık</h2>
<p>Bütün sonuçlar aynı şansa sahipse, daha çok çıktısı olan olay daha olasıdır. Çıktı sayıları aynıysa olaylar <strong>eş olasılıklıdır</strong>.</p>
{sek('2')}
<p>Olasılık her zaman <strong>0 ile 1 arasındadır</strong>. Gerçekleşmesi mümkün olmayan olayın olasılığı 0, kesin gerçekleşecek olayınki 1’dir.</p>

<h2>Eş olasılıklı durumlar</h2>
<p>n tane eş olasılıklı çıktı varsa her birinin olasılığı <strong>1/n</strong> olur.</p>
{sek('3')}
<p>Dilimler eş olmasaydı bunu söyleyemezdin. Geniş dilimin şansı daha büyük olurdu. Bu yüzden saymadan önce parçaların eş olup olmadığına bak.</p>

<h2>Basit olayın olasılığı nasıl hesaplanır?</h2>
<p>Çıktılar eş olasılıklıysa şu oranı kurarsın:</p>
<p><strong>Olasılık = istenen durum sayısı / tüm olası durum sayısı</strong></p>
{sek('4')}
<p>Burada toplam 9 şekil, istenen 4 yıldız var. Paydaya “yıldız olmayanların” sayısını değil, <strong>bütün şekillerin</strong> sayısını yazarsın. Kesir sadeleşiyorsa sadeleştir.</p>

<h2>Olmama olasılığı</h2>
<p>Bir olay ya gerçekleşir ya da gerçekleşmez. Bu yüzden iki olasılığın toplamı 1’dir.</p>
{sek('5')}
<p><strong>Olmama olasılığı = 1 − olma olasılığı</strong>. İstemediğin durumları saymak daha kolaysa bu yolu kullan.</p>

<h2>Olasılıktan sayıya geçmek</h2>
<p>Olasılık verildiyse istenen durum sayısını bulmak için toplamı olasılıkla çarparsın. Torbaya top eklendiğinde ya da torbadan top alındığında ise <strong>toplam da değişir</strong>.</p>
{sek('6')}

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Paydaya bütün durumlar yerine yalnız diğer durumları yazmak.</li>
<li>Renk ya da bölge sayısını, çıktı sayısı sanmak.</li>
<li>Eş olmayan parçaların her birine aynı olasılığı vermek.</li>
<li>Az olası bir olaya imkânsız demek.</li>
<li>Top ekleyince toplam sayıyı güncellemeyi unutmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Bir dijital saatin dakika bölümünde 00’dan 59’a kadar her değerin görünme olasılığı eşittir. Saate rastgele bakıldığında dakikanın iki rakamının aynı olma olasılığı kaçtır?","İstenen değerler 00, 11, 22, 33, 44 ve 55’tir. 60 durumun 6’sı istenendir: 6/60 = 1/10.","1/10")}
{ex(2,"Bir oyunda kazanma olasılığı, kazanmama olasılığının 3 katıdır. Kazanma olasılığı kaçtır?","İki olasılığın toplamı 1’dir. Kazanmama 1 pay ise kazanma 3 paydır; toplam 4 pay 1’e eşittir. Bir pay 1/4, kazanma 3/4 olur.","3/4")}
{ex(3,"Bir kavanozda yalnız siyah ve beyaz eş düğmeler vardır. 9 tanesi beyazdır ve rastgele alınan düğmenin siyah olma olasılığı 2/5’tir. Kaç siyah düğme vardır?","Beyaz gelme olasılığı 1 − 2/5 = 3/5’tir. Toplamın 5 eş payından 3’ü 9 düğmeyse bir pay 3 düğmedir. Siyah 2 pay, yani 6 düğmedir.","6")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Olasılık 1’den büyük olabilir mi?</h3>
<p>Hayır. İstenen durumların sayısı tüm durumların sayısını geçemez. 1’den büyük bir sonuç bulduysan payla paydayı karıştırmış olabilirsin.</p>
<h3>Olasılığı yüzdeyle yazabilir miyim?</h3>
<p>Evet. 1/4, 0,25 ve %25 aynı olasılığı anlatır. Sorudaki şıklar hangi biçimdeyse cevabını ona çevir.</p>
<h3>Az olası bir olay hiç gerçekleşmez mi?</h3>
<p>Gerçekleşebilir. Olasılığı 0’dan büyük olan her olay mümkündür; küçük olasılık yalnız şansının az olduğunu anlatır.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> kesirleri sadeleştirme ve sıralama, 1’den kesir çıkarma, kat ve bölen, asal sayılar.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: çark + zar ----------
o=''
ren=[K,'#d4eef2','#f2b544','#d4eef2',K,'#d4eef2','#f2b544','#d4eef2']
for i,r in enumerate(ren):o+=yay(122,124,112,i*45,(i+1)*45,r)
o+=f'<path d="M122 124L178 70" stroke="{KK}" stroke-width="7" stroke-linecap="round"/>'+nk(122,124,13,'#fff')
o+=f'<rect x="246" y="140" width="92" height="92" rx="18" fill="#fff" stroke="{KK}" stroke-width="3.5"/>'
for i,j in ((1,1),(3,1),(2,2),(1,3),(3,3)):o+=nk(246+23*i,140+23*j,8,KK)
o+=tx(292,70,'?',60,K)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Olasılık","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"0 ≤ <i>olasılık</i> ≤ 1","tema":"lgs"}
with open('/home/claude/is/konular.lock','w') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    if not any(k['ad']==AD for k in json.load(open(j,encoding='utf-8'))):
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
