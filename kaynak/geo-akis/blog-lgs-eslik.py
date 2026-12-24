"""8. Sınıf LGS Eşlik ve Benzerlik: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-eslik.py ; python3 araclar/gorsel.py lgs-eslik"""
import os,sys,json,re,fcntl
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
sys.path.insert(0,KOK+'kaynak/lgs-eslik-konu-ozeti');sys.dont_write_bytecode=True
from sekil import *
AD='lgs-eslik'
ONIZ='/home/claude/is/yazi/eslik/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='LGS Eşlik ve Benzerlik: Karşılıklı Kenarları Doğru Eşleştir'
assert len(BASLIK)<=65

# ---------- sayısal denetim ----------
assert F(10,25)==F(14,35)==F(16,40)==F(2,5)
assert 14*F(3,2)==21 and 180-55-65==60
assert 180-2*70==40 and F(6,10)==F(12,20) and F(12,16)!=F(8,12)
assert F(7,11)!=F(7+3,11+3) and F(7,11)==F(14,22)

def tx(x,y,m,b=15,r=KK,h='middle'):return yazi(x,y,m,b,r,h)
def sv(h,*g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{"".join(g)}</svg>'

# 1 eş: aynı üçgen döndürülmüş
T=ucgen(7,5,4)
p1,p2=yerlestir([T,dondur(T,180)],30,24,300,100,50)
g=[cokgen(p1),cokgen(p2),koseler(p1,'ABC'),koseler(p2,'DEF')]
for p in (p1,p2):
    for i in range(3):g.append(cizik(p,i,i+1))
f1=sv(150,*g)
# 2 benzer: 2/5
a,b=ucgen(16,14,10),ucgen(40,35,25)
p1,p2=yerlestir([a,b],30,22,300,140,34)
g=[cokgen(p1,AMBERZ),cokgen(p2),koseler(p1,'KLM',13,11),koseler(p2,'PRS',13,11),
   kenar(p1,0,'16',13,8),kenar(p2,0,'40',13,8),kenar(p2,1,'35',13,7),kenar(p2,2,'25',13,7),kenar(p1,1,'14',12,5),kenar(p1,2,'10',12,5)]
f2=sv(192,*g)
# 3 aynı sayıyı ekleme / aynı sayıyla çarpma
def rk(x,y,w,h,m=4.6,f=DOLGU):
    p=[(x,y),(x+w*m,y),(x+w*m,y+h*m),(x,y+h*m)]
    return cokgen(p,f)+tx(x+w*m/2,y+h*m+17,str(w),13)+tx(x-6,y+h*m/2+5,str(h),13,KK,'end')
g=[rk(30,28,11,7,f=AMBERZ),rk(130,28,14,10),rk(240,28,22,14),tx(55,16,'ilk',13,KOYU),tx(162,16,'+3 ekledim',13,AMBER),tx(290,16,'× 2 yaptım',13,K),
   tx(162,132,'benzer değil ✗',13,AMBER),tx(290,132,'benzer ✓',13,K)]
f3=sv(142,*g)
# 4 noktalı kâğıtta büyütme
kus=[(0,3),(4,3),(4,1),(2,0),(0,1)]
B=17
g=[noktali(10,14,20,9,B)]
for p,ox,oy,ad,c in ((kus,1,3,'verilen',AMBERZ),([(2*x,2*y) for x,y in kus],10,2,'2 oranında',DOLGU)):
    poly,q=izgara_cokgen(10+ox*B,14+oy*B,B,p,c);g+=[poly,tx((q[0][0]+q[1][0])/2,max(v for _,v in q)+22,ad,13)]
f4=sv(196,*g)
# 5 oran tablosu
S=cokgen_aci([105,75,105,75],8,5)
p1,p2=yerlestir([S,buyut(S,1.5)],30,22,300,100,54)
g=[cokgen(p1),cokgen(p2),koseler(p1,'ABCD',13,11),koseler(p2,'EFGH',13,11),kenar(p1,0,'14',13,8),kenar(p2,0,'21',13,8),kenar(p1,1,'8',13,7),kenar(p2,1,'x',14,7,AMBER)]
assert F(14,21)==F(8,12)
f5=sv(146,*g)

SEK=[('1',f1,'Eş ABC ve DEF üçgenleri; karşılıklı eş kenarlar aynı sayıda çizgiyle işaretli'),
('2',f2,'Kenarları 16, 14, 10 olan KLM ile kenarları 40, 35, 25 olan PRS benzer üçgenleri'),
('3',f3,'11 × 7 dikdörtgene 3 eklemek benzerliği bozar, kenarları 2 ile çarpmak korur'),
('4',f4,'Noktalı kâğıtta bir beşgenin 2 oranında büyütülmesi'),
('5',f5,'Benzer ABCD ve EFGH paralelkenarlarında bilinmeyen x kenarı')]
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
S_='https://pdf.mustafaktoriyel.com'
OZ,TS=f'{AD}-konu-ozeti',f'{AD}-yeni-nesil-test'
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S_}/k/{OZ}/"><img src="{S_}/gorsel/{AD}.jpg" alt="8. sınıf LGS eşlik ve benzerlik konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Eşlik ve benzerlikte asıl iş, hangi köşenin hangisine karşılık geldiğini görmektir. Eşleştirme doğruysa gerisi kısa bir orandır. Aşağıda konuyu adım adım anlatıyorum; sonunda üç çözümlü örnek var. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S_}/k/{OZ}/">Eşlik ve Benzerlik – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S_}/k/{TS}/">Eşlik ve Benzerlik – Yeni Nesil Test (PDF)</a></div>

<h2>Eş şekil ne demektir?</h2>
<p>Biçimi ve büyüklüğü aynı olan şekiller <strong>eştir</strong>. Birini kesip çevirerek ötekinin üstüne tam oturtabiliyorsan eşlerdir. Eşlik ≅ işaretiyle gösterilir.</p>
{sek('1')}
<p><strong>ABC ≅ DEF</strong> yazımında sıra önemlidir: A ile D, B ile E, C ile F karşılıklıdır. Bu yüzden |AB| = |DE| ve m(C) = m(F) olur.</p>

<h2>Benzer şekil ne demektir?</h2>
<p>İki çokgende karşılıklı <strong>açılar eşit</strong> ve karşılıklı <strong>kenar uzunlukları orantılı</strong> ise çokgenler benzerdir. Benzerlik ∼ işaretiyle gösterilir. Karşılıklı kenarların oranına <strong>benzerlik oranı</strong> denir.</p>
{sek('2')}
<p>KLM ∼ PRS üçgenlerinde 16/40 = 14/35 = 10/25 = 2/5 olur. KLM’nin PRS’ye benzerlik oranı 2/5, PRS’nin KLM’ye benzerlik oranı 5/2’dir. Hangi şeklin önce söylendiğine dikkat et.</p>

<h2>Eş şekiller benzer midir?</h2>
<p>Evet. Eş şekillerde açılar eşittir ve benzerlik oranı 1’dir. Tersi her zaman doğru değildir: benzer iki şeklin biri öbüründen büyük olabilir.</p>

<h2>Aynı sayıyı eklemek neden işe yaramaz?</h2>
<p>Benzer şekil elde etmek için bütün kenarları aynı pozitif sayıyla <strong>çarparsın</strong>. Her kenara aynı sayıyı eklersen oran bozulabilir.</p>
{sek('3')}
<p>11 × 7 dikdörtgende 7/11 oranı vardır. 14 × 10 dikdörtgende oran 10/14 olur ve bu ikisi eşit değildir. 22 × 14 dikdörtgende ise oran yine 7/11’dir.</p>
<p>Yalnız kenarlara ya da yalnız açılara bakmak da yetmez. Bir kare ile eğik bir eşkenar dörtgenin kenarları orantılıdır ama açıları farklıdır; benzer değildirler.</p>

<h2>Benzer çokgen nasıl çizilir?</h2>
<p>Noktalı ya da kareli kâğıtta her adımı aynı sayıyla çarp. “2 sağa, 1 yukarı” adımı 2 oranında büyütmede “4 sağa, 2 yukarı” olur. Yönleri değiştirme.</p>
{sek('4')}

<h2>Bilinmeyen kenar nasıl bulunur?</h2>
<p>Önce köşeleri eşleştir. Sonra karşılıklı kenarları aynı sırayla oran olarak yaz.</p>
{sek('5')}
<p>Şekilde ABCD ∼ EFGH olduğundan <strong>14/21 = 8/x</strong> yazılır. Buradan 14 · x = 168 ve x = 12 bulunur.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Harf sırasına bakmadan, şekilde aynı yerde duran kenarları eşleştirmek.</li>
<li>Oranın bir tarafını küçükten büyüğe, öbür tarafını büyükten küçüğe yazmak.</li>
<li>Kenarlar büyüyünce açıların da büyüdüğünü sanmak.</li>
<li>Çarpmak yerine aynı sayıyı eklemek.</li>
<li>Her benzer şekil çiftini eş sanmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"ABC ≅ DEF, |AB| = |AC| ve m(E) = 70° ise m(D) kaç derecedir?","B ↔ E olduğundan m(B) = 70° olur. |AB| = |AC| olduğu için m(C) = 70°, m(A) = 180° − 70° − 70° = 40° bulunur. A ↔ D olduğundan m(D) = 40° olur.","40°")}
{ex(2,"Kenarları 6 cm, 9 cm ve 12 cm olan bir üçgene benzer başka bir üçgenin en kısa kenarı 10 cm’dir. Bu üçgenin en uzun kenarı kaç santimetredir?","Büyütmede en kısa kenar en kısa kenara, en uzun kenar en uzun kenara karşılık gelir. 6/10 = 12/x olduğundan 6&nbsp;·&nbsp;x = 120, x = 20 bulunur.","20 cm")}
{ex(3,"12 cm × 16 cm boyutlarındaki dikdörtgen kâğıt, uzun kenarı iki eş parçaya ayrılacak biçimde katlanıyor. Oluşan dikdörtgen ilk kâğıda benzer midir?","Yeni dikdörtgen 8 cm × 12 cm olur. Kısa kenarın uzun kenara oranı ilk kâğıtta 12/16 = 3/4, yeni parçada 8/12 = 2/3’tür. Oranlar eşit değildir.","Benzer değildir.")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Döndürülen ya da ters çevrilen şekil eş kalır mı?</h3>
<p>Evet. Yeri ve duruşu değişse de kenar uzunlukları ve açıları değişmez.</p>
<h3>Bütün kareler benzer midir?</h3>
<p>Evet. Açıların hepsi 90°’dir ve her karenin kenarları kendi içinde eşit olduğundan oranlar hep aynıdır. Dikdörtgenler için bu geçerli değildir.</p>
<h3>Benzerlik oranı 1’den küçük olabilir mi?</h3>
<p>Evet. Küçük şeklin büyük şekle oranı 1’den küçüktür.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> oran ve orantı, üçgenin iç açıları toplamı, çokgenlerde köşe ve kenar adlandırma.</p>
"""
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: aynı biçim, 2 kat büyük ----------
Q_=[(0,0),(4,0),(3,3),(1,3)]
p1,p2=yerlestir([Q_,buyut(Q_,2)],32,44,286,150,56)
o=cokgen(p1,AMBERZ,KK,3.5)+cokgen(p2,DOLGU,KK,3.5)+koseler(p1,'ABCD',20,18,KK)+koseler(p2,'EFGH',20,18,KK)
for p in (p1,p2):
    for i in range(4):o+=aci_yay(p,i,kat=1 if i<2 else 2,r=13)
o+=tx(175,238,'açılar aynı, kenarlar 2 katı',20,KK)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Eşlik ve Benzerlik","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"<i>ABCD</i> ∼ <i>EFGH</i>","tema":"lgs"}
with open('/home/claude/is/konular.lock','w') as kl:
    fcntl.flock(kl,fcntl.LOCK_EX)
    L=json.load(open(j,encoding='utf-8'))
    if not any(k['ad']==AD for k in L):
        t=open(j,encoding='utf-8').read().rstrip();assert t.endswith(']')
        open(j,'w',encoding='utf-8').write(t[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
    json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- önizleme (400 px) ----------
P=Y.replace(S_+'/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P=re.sub(r'<div class="mf-pdf" data-pdf="[^"]+"><a[^>]*>(.*?)</a></div>',r'<div style="border:2px dashed #007A91;border-radius:10px;padding:14px;margin:10px 0;text-align:center;color:#00525F;font-size:13px">PDF görüntüleyici: \1</div>',P)
open(ONIZ+'onizleme.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px;line-height:1.3">{BASLIK}</h1>{P}</body>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':400,'height':860},device_scale_factor=1)
    pg.goto('file://'+ONIZ+'onizleme.html');pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ+'onizleme.png',full_page=True)
    print('genişlik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
