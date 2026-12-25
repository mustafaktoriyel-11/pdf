"""7. Sınıf Yansıma, Orta Dikme ve Açıortay: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-7-sinif-donusum.py
sonra: flock /home/claude/is/gorsel.lock python3 araclar/gorsel.py 7-sinif-donusum"""
import os,json,re,sys,fcntl
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
sys.path.insert(0,KOK+'kaynak/7-sinif-donusum-konu-ozeti');sys.dont_write_bytecode=True
from ciz import *
AD='7-sinif-donusum'
ONIZ='/home/claude/is/yazi/7-sinif-donusum/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='7. Sınıf Yansıma, Orta Dikme ve Açıortay: Adım Adım Çizim'
assert len(BASLIK)<=65

# ---------- çözümlü örneklerin denetimi ----------
assert 2*(150-60)==180
aob=124;assert aob/2+(180-aob)/2==90
yarim=[(0,0),(3,0),(3,5),(0,5)];tam={*yarim,*[(int(a),int(b)) for a,b in (yans(p,(0,0),(0,1)) for p in yarim)]}
assert 2*((max(x for x,_ in tam)-min(x for x,_ in tam))+5)==22

# ---------- şekiller (360 birim genişlik) ----------
# 1 yaprak ve görüntüsü
yaprak=[(160,28),(126,58),(138,66),(100,96),(122,102),(84,138),(160,132)]
sag=[(float(x),float(y)) for x,y in (yans(p,(180,0),(180,1)) for p in yaprak)]
p,q=(100,96),(260,96)
f1=svg(360,184,cok(yaprak),cok(sag,SARI,A),eksen(180,8,180,166),yazi(192,18,'d',17,A),
       cz(*p,*q,KOYU,1.3,True),nokta(*p),nokta(*q,A),diklik(180,96,-1,-1),centik(p,(180,96)),centik((180,96),q),
       yazi(86,95,'K',16),yazi(276,95,'K′',16,A),yazi(100,180,'şekil',15),yazi(260,180,'görüntü',15,A))
# 2 kareli kâğıt: yatay doğru
z=Kare(30,10,10,8,30)
U=[(2,1),(8,1),(6,3),(3,3)]
V=[yans(v,(0,4),(1,4)) for v in U]
assert V==[(2,7),(8,7),(6,5),(3,5)]
g=[z.zemin(),z.cok(U),z.cok(V,SARI,A),z.eksen((-.4,4),(10.4,4)),yazi(z.P((10,4))[0]+20,z.P((0,4))[1]+5,'d',17,A),
   cz(*z.P((2,1)),*z.P((2,7)),KOYU,1.3,True),z.nokta((2,1),'A',-13,0,KK,16),z.nokta((2,7),'A′',-15,8,A,16),
   yazi(z.P((2,2.5))[0]-7,z.P((2,2.5))[1]+5,'3 br',13,KK,'end'),yazi(z.P((2,5.5))[0]-7,z.P((2,5.5))[1]+5,'3 br',13,A,'end')]
f2=svg(360,260,*g)
# 3 orta dikme
f3=svg(360,270,orta_dikme(180,135,112,3,True,17))
# 4 açıortay
f4=svg(360,250,aciortay((40,218),66,290,3,True,17))
# 5 yarım desen -> tam desen
H=[(0,1),(1,0),(1,1),(2,1),(2,2),(1,3),(3,3),(2,4),(3,5),(0,5),(1,5)]
z1=Kare(8,30,4,6,26);z2=Kare(144,30,8,6,26)
tamH=[(3-i,j) for i,j in H]+[(4+i,j) for i,j in H]
sol=[(3-i,j) for i,j in H]
g=[yazi(60,19,'yarım desen',14),z1.zemin(),z1.boya(sol),z1.eksen((4,-.2),(4,6.2)),yazi(129,113,'→',22,A),
   yazi(248,19,'yansımasıyla tamamı',14),z2.zemin(),z2.boya(sol),z2.boya([(4+i,j) for i,j in H]),z2.eksen((4,-.2),(4,6.2))]
assert {(7-i,j) for i,j in tamH}==set(tamH)
f5=svg(360,194,*g)

SEK=[('1',f1,'Bir yaprağın yarısı ve d doğrusuna göre yansıması; K ile K′ doğruya eşit uzaklıkta'),
('2',f2,'Kareli kâğıtta bir dörtgenin yatay d doğrusuna göre yansıması'),
('3',f3,'AB doğru parçasının orta dikmesinin pergelle çizimi'),
('4',f4,'O köşeli bir açının açıortayının pergelle çizimi'),
('5',f5,'Kareli kâğıtta yarım desenin yansıtılarak tamamlanması')]
with sync_playwright() as p_:
    b=p_.chromium.launch();pg=b.new_page(device_scale_factor=3)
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="7. sınıf yansıma, orta dikme ve açıortay konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Aynaya baktığında sağ elin, görüntünde sol elmiş gibi durur. Matematikte bu ayna işine <strong>yansıma</strong> denir. Bu yazıda yansımanın kurallarını, kareli kâğıtta nasıl çizildiğini ve pergelle orta dikme ile açıortayın nasıl çizildiğini sırayla göreceksin. Veli olarak okuyorsan: evde bir pergel, bir cetvel ve kareli defter yeter.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Yansıma ve Açıortay – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Yansıma ve Açıortay – Yeni Nesil Test (PDF)</a></div>

<h2>Yansıma ve simetri doğrusu</h2>
<p>Kâğıdı bir çizgiden katladığında iki parça tam üst üste geliyorsa o çizgi <strong>simetri doğrusudur</strong>. Bir noktanın görüntüsünü kesme işaretine benzeyen küçük bir çizgiyle yazarız: K noktasının görüntüsü K′ olur.</p>
{sek('1')}
<p>K noktası doğrunun üstünde değilse şunlar her zaman doğrudur:</p>
<ul>
<li>K ile K′ arasındaki parça simetri doğrusunu <strong>dik</strong> (90°) keser.</li>
<li>K ve K′ doğruya <strong>eşit uzaklıktadır</strong>.</li>
<li>Şekil ile görüntüsü <strong>eştir</strong>: kenar uzunlukları ve açılar değişmez, yalnız yön ters döner.</li>
</ul>
<p>Bir nokta doğrunun tam üstündeyse görüntüsü kendisidir.</p>

<h2>Kareli kâğıtta yansıma nasıl çizilir?</h2>
<ol>
<li>Bir köşeden simetri doğrusuna dik yönde kaç kare olduğunu say.</li>
<li>Doğrunun öbür yanında aynı sayıda kare ilerle ve noktayı işaretle.</li>
<li>Bütün köşeler için aynısını yap, sonra noktaları aynı sırayla birleştir.</li>
</ol>
{sek('2')}
<p>Doğru yatay verildiyse yukarı ve aşağı sayarsın; dikey verildiyse sağa ve sola. Karelerin köşegeninden geçen eğik bir doğruda ise dik yön öbür köşegen yönüdür.</p>
<p>İki eş şeklin simetrik olup olmadığını anlamak için karşılıklı köşeleri birleştir. Bu parçaların orta noktaları, hepsine dik olan tek bir doğruya diziliyorsa şekiller simetriktir. Yalnızca eş olmaları yetmez.</p>

<h2>Pergelle orta dikme çizimi</h2>
<p>Bir doğru parçasını tam ortasından dik kesen doğruya <strong>orta dikme</strong> denir. Ölçü yapmadan, yalnız pergel ve ölçüsüz cetvelle çizebilirsin:</p>
<ol>
<li>Pergeli AB’nin yarısından daha fazla aç.</li>
<li>Sivri ucu A’ya koy, parçanın üstüne ve altına birer yay çiz.</li>
<li>Açıklığı hiç değiştirmeden aynısını B’den yap.</li>
<li>Yayların kesiştiği K ve L noktalarını cetvelle birleştir.</li>
</ol>
{sek('3')}
<p>Orta dikme, AB parçasının simetri doğrusudur. Bu yüzden üzerindeki her nokta A’ya ve B’ye aynı uzaklıktadır. M noktası da parçanın orta noktasıdır.</p>

<h2>Pergelle açıortay çizimi</h2>
<p>Bir açıyı iki eş açıya bölen ışına <strong>açıortay</strong> denir.</p>
<ol>
<li>Pergelin ucunu açının köşesi O’ya koy. Bir yayla iki kolu D ve E noktalarında kes.</li>
<li>Ucu D’ye koyup açının içine bir yay çiz.</li>
<li>Aynı açıklıkla E’den bir yay daha çiz; yaylar F’de kesişsin.</li>
<li>O’dan F’ye bir ışın çiz.</li>
</ol>
{sek('4')}
<p>Kâğıdı bu ışın boyunca katlarsan açının iki kolu üst üste gelir. Demek ki açıortay, açının simetri doğrusu üzerindedir.</p>

<h2>Çini ve kilimlerde simetri</h2>
<p>Desen ustaları çoğu zaman küçük bir parça çizip onu yansıtarak büyütür. Kilimlerde, çinilerde, yapraklarda ve kelebek kanatlarında bu düzene rastlarsın.</p>
{sek('5')}

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Uzaklığı doğruya dik olarak değil, gelişigüzel eğik bir yönde ölçmek.</li>
<li>Şekli çevirmeden karşı tarafa kaydırmak.</li>
<li>Her eş şekil çiftini simetrik sanmak.</li>
<li>İki yay çizerken pergel açıklığını yanlışlıkla değiştirmek.</li>
<li>Dikdörtgenin köşegenlerini simetri doğrusu sanmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Mert boy aynasının 150 cm önünde duruyor. Aynaya doğru 60 cm yürürse kendisi ile görüntüsü arasında kaç cm kalır?","Yeni uzaklık 150 − 60 = 90 cm olur. Görüntü de aynanın 90 cm arkasındaymış gibi görünür: 90 + 90 = 180.","180 cm")}
{ex(2,"A, O ve C noktaları doğrusal. OB ışını, AOC doğru açısını iki açıya ayırıyor ve AOB açısı 124° oluyor. AOB ile BOC açılarının açıortayları arasındaki açı kaç derecedir?","BOC açısı 180° − 124° = 56° olur. Açıortaylar OB’nin iki yanında 124° : 2 = 62° ve 56° : 2 = 28° bırakır. Toplam 62° + 28° = 90°.","90°")}
{ex(3,"Kenarları 3 cm ve 5 cm olan bir dikdörtgen, 5 cm’lik kenarından geçen doğruya göre yansıtılıyor. Şekil ile görüntüsünün birlikte oluşturduğu büyük şeklin çevresi kaç cm’dir?","Görüntü eş bir dikdörtgendir ve ortak kenar içeride kalır. Büyük şeklin kenarları 3 + 3 = 6 cm ve 5 cm olur: 2 × (6 + 5) = 22.","22 cm")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetindeki her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Bir doğru parçası ve bir açı çizip pergelle orta dikmeyi ve açıortayı kendin oluştur; sonra katlayarak kontrol et.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Yansımada şeklin boyu değişir mi?</h3>
<p>Hayır. Simetri doğrusundan uzaklaşan bir şeklin görüntüsü de uzaklaşır ama boyu aynı kalır.</p>
<h3>Orta dikme çizerken cetvelin üzerindeki sayıları kullanabilir miyim?</h3>
<p>Bu çizimde cetvel yalnız düz çizgi çekmek içindir. Uzunlukları pergel taşır. Sayıları ancak sonunda kontrol için kullanabilirsin.</p>
<h3>Her şeklin simetri doğrusu var mıdır?</h3>
<p>Hayır. Örneğin kenarları birbirinden farklı bir üçgenin hiç simetri doğrusu yoktur; karenin ise dört tane vardır.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> doğru, doğru parçası ve ışın; dik açı; açı ölçme; üçgen, kare ve dikdörtgenin özellikleri.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["7. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak ----------
o=''
bayrak=[(20,30),(140,60),(100,110),(140,160),(60,215),(20,170)]
o+=cok(bayrak,DOLGU,KK,3)+cok([(float(x),float(y)) for x,y in (yans(p,(175,0),(175,1)) for p in bayrak)],SARI,A,3)
o+=eksen(175,8,175,240,KK,3.5)+cz(20,30,330,30,KOYU,1.8,True)+nokta(20,30,KK,7)+nokta(330,30,A,7)+diklik(175,30,-1,1,14)
o+=centik((20,30),(175,30),1,KOYU,9)+centik((175,30),(330,30),1,KOYU,9)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"7. Sınıf · Matematik","baslik":"Yansıma ve Açıortay","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"A ↔ A′ : eşit uzaklık","tema":"lgs"}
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
with sync_playwright() as p_:
    b=p_.chromium.launch();pg=b.new_page(viewport={'width':400,'height':860},device_scale_factor=1.5)
    pg.goto('file://'+ONIZ+'onizleme.html');pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ+'onizleme.png',full_page=True)
    print('genişlik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
