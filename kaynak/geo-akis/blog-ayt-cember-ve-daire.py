"""AYT Çember ve Daire: blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-ayt-cember-ve-daire.py ; python3 araclar/gorsel.py ayt-cember-ve-daire
Onaylı özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='ayt-cember-ve-daire'
BASLIK='AYT Çember ve Daire: İki Çember, Ortak Teğet, Yuvarlanma'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('H=ozet_sayfa(')],g)
from sekil import *
OZ=g
globals().update({k:v for k,v in OZ.items() if not k.startswith('__') and k not in('g','AD','BASLIK','KOK')})

# ---------- birden çok şekilli kutular ----------
def svgler(h):return re.findall(r'<svg.*?</svg>',h,re.S)
def izgara(adlar,parcalar,sutun):
    assert len(adlar)==len(parcalar)
    return f'<div style="display:grid;grid-template-columns:repeat({sutun},auto);gap:14px 18px;justify-items:center;align-items:end">'+''.join(
        f'<div style="text-align:center;font:700 12.5px/1.5 \'DejaVu Sans\';color:#1b2a5b{";grid-column:1/-1" if i==len(adlar)-1 and len(adlar)%sutun==1 else ""}">{t}<br>{v}</div>' for i,(t,v) in enumerate(zip(adlar,parcalar)))+'</div>'
f1=izgara(('Dıştan ayrık: d &gt; R + r','Dıştan teğet: d = R + r','Kesişen: R − r &lt; d &lt; R + r','İçten teğet: d = R − r','İç içe: d &lt; R − r'),svgler(OZ['top1']),2)
f2=izgara(('Dış ortak teğet','İç ortak teğet'),svgler(OZ['f2']),1)
f3=izgara(('d = R + r','d = R − r','R = r√2 + r'),svgler(OZ['top3']),2)
f4=izgara(('a / sin A = 2R','k = 2R · sin(α / 2)'),svgler(OZ['f4']),2)
f5=izgara(('Teğet parçaları','r = (a + b − c) / 2'),svgler(OZ['f5']),1)
f6=izgara(('60° için','120° için'),svgler(OZ['f6']),2)
f7=izgara(('2π(R + r)','çevre + 2πr','¾ · πL²'),svgler(OZ['top7']),2)

# ---------- 3 yeni örnek şekli (yalnız verilenler çizilir) ----------
# 1: doğruya teğet, birbirine dıştan teğet iki çember
u=13;R,r=8*u,2*u;d=S((R+r)**2-(R-r)**2);es(d,8*u);M,N=(0,-R),(d,-r)
o=ln((-R-8,0),(d+r+22,0),Y,2)+cem(R,M,ACIK[0])+cem(r,N,ACIK[1])+nok(M)+nok(N)+nok(O,CB,3.5)+nok((d,0),CB,3.5)
o+=ln(M,pt(R,140,M),CC,1.8)+ln(N,pt(r,40,N),CA,1.8)+yn(M,pt(R,140,M),'8',-10,.55,z=13)+tx(d-7,-r-11,'2',CA,13)+ko(O,'A',0,12)+ko((d,0),'B',0,12)
b1=kutuk(284,[(-R,-2*R),(d+r+22,0)],o,8,24)
# 2: 150 derecelik daire parçası
es(PI*36*150/360-.5*36*math.sin(math.radians(150)),15*PI-9)
o,A,B=parcafig(120,150,'')
o+=tx(0,-20,'150°',CC,12)+yn(O,A,'6',-11,.6,z=13)+yn(O,B,'6',11,.6,z=13)+tx(0,13,'O',KOY,11.5,'Serif')+hf(B,'A',165)+hf(A,'B',15)
b2=cb(300,120,o,10,10)
# 3: dik üçgen içinde merkezi [BC] üzerinde yarım daire
u=30;A,B,C_=(0,-6*u),(0,0),(8*u,0);M=(3*u,0)
es(abs((C_[0]-A[0])*(M[1]-A[1])-(C_[1]-A[1])*(M[0]-A[0]))/dist(A,C_),3*u)
o=yol_(f'M0 0 A{3*u} {3*u} 0 0 1 {6*u} 0 Z',ACIK[1],CA)+cok([A,B,C_])+da(B,A,C_,9)+nok(M)+ko(A,'A',-10,-4)+ko(B,'B',-10,6)+ko(C_,'C',11,4)+ko(M,'O',0,13)
o+=dim((-20,0),(-20,-6*u),'6',9)+dim((0,27),(8*u,27),'8',-11)
b3=kutuk(300,[(-32,-6*u),(8*u+14,27)],o,14,26)

SEK=[('1',f1,'İki çemberin merkezler arası uzaklığa göre beş durumu ve ortak teğetleri'),
('2',f2,'İki çemberin dış ve iç ortak teğet uzunluğunu veren dik üçgenler'),
('3',f3,'Dıştan teğet, içten teğet ve çeyrek daire içine çizilen teğet çemberler'),
('4',f4,'Üçgenin çevrel çemberi ve merkez açısı alfa olan k kirişi'),
('5',f5,'Üçgenin iç teğet çemberi, eşit teğet parçaları ve dik üçgende r yarıçapı'),
('6',f6,'60 ve 120 derecelik merkez açılı daire parçaları'),
('7',f7,'Çember ve dikdörtgen çevresinde yuvarlanan paranın merkez yolu, köşeye bağlı hayvanın taradığı alan'),
('ornek-1',b1,'Aynı doğruya A ve B noktalarında teğet, birbirine dıştan teğet, yarıçapları 8 ve 2 olan çemberler'),
('ornek-2',b2,'Yarıçapı 6, merkez açısı 150 derece olan daire parçası'),
('ornek-3',b3,'ABC dik üçgeninde merkezi BC üzerinde olan ve AC kenarına teğet yarım daire')]
olc={}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(device_scale_factor=3)
    for a,s_,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block;margin:auto}}</style><div id="k" style="display:inline-block;padding:12px 16px;background:#fff">{s_}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*(1.35 if w<400 else 1.6))}px;height:auto;border-radius:12px" /></p>'
OZU,TESTU=f'https://pdf.mustafaktoriyel.com/k/{AD}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{AD}-yeni-nesil-test/'
W='https://www.mustafaktoriyel.com'
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n{sek(f"ornek-{n}")}\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
Y=f"""<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="AYT çember ve daire konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Sorunda iki çember varsa önce merkezleri birleştir, sonra yarıçapları değme noktalarına çiz. Çoğu zaman aradığın dik üçgen ortaya çıkar. Bu sayfada AYT için şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>İki çemberin birbirine göre durumu</h2>
{sek('1')}
<p>Merkezler arası uzaklık <strong>d</strong>, <strong>R + r</strong> ve <strong>R − r</strong> ile karşılaştırılır (R &gt; r). Ortak teğet sayısı dıştan ayrıkta 4, dıştan teğette 3, kesişmede 2, içten teğette 1, iç içe durumda 0 olur.</p>

<h2>Ortak teğet uzunluğu ve kayış</h2>
{sek('2')}
<p>Küçük çemberin merkezinden teğete paralel çizince dik üçgen oluşur. Dış teğette <strong>t² = d² − (R − r)²</strong>, iç teğette <strong>t² = d² − (R + r)²</strong> yazılır. Yarıçapı r olan eş iki kasnağa gerilen düz kayışın boyu <strong>2d + 2πr</strong> olur.</p>

<h2>Teğet çemberler</h2>
{sek('3')}
<p>Değme noktası merkezlerden geçen doğrunun üzerindedir. Dıştan teğette <strong>d = R + r</strong>, içten teğette <strong>d = R − r</strong> olur. R yarıçaplı çeyrek daireye içten teğet çemberde <strong>R = r√2 + r</strong> yazılır.</p>

<h2>Çevrel çember ve sinüs teoremi</h2>
{sek('4')}
<p><strong>a / sin A = b / sin B = c / sin C = 2R</strong> bağıntısında R çevrel çemberin yarıçapıdır. α merkez açısını gören kirişin uzunluğu ise <strong>2R · sin(α / 2)</strong> olur.</p>

<h2>İç teğet çember</h2>
{sek('5')}
<p>u yarı çevre olsun. A köşesinden çizilen teğet parçası <strong>u − a</strong> kadardır ve üçgenin alanı <strong>u · r</strong> ile bulunur. Dik üçgende <strong>r = (a + b − c) / 2</strong> olur; c hipotenüstür.</p>

<h2>Daire parçasının alanı</h2>
{sek('6')}
<p>Dilimin alanından <strong>(πr² · α / 360)</strong> merkezdeki üçgenin alanını <strong>(½ · r² · sin α)</strong> çıkar. Bu formül 180°'den küçük α için parçayı verir.</p>

<h2>Yuvarlanma ve taranan alan</h2>
{sek('7')}
<p>r yarıçaplı para dışta yuvarlanırken merkezi kenardan hep r uzakta kalır. R yarıçaplı çemberin çevresinde merkezin yolu <strong>2π(R + r)</strong>, dışbükey çokgenin çevresinde <strong>çevre + 2πr</strong> olur. Dikdörtgen yapının köşesine L uzunluğunda iple bağlı hayvan, L kenarlardan uzun değilse <strong>¾ · πL²</strong> alanda otlar.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>İç ortak teğette <strong>R + r</strong>, dış ortak teğette <strong>R − r</strong> kullan.</li>
<li>a / sin A oranı yarıçapa değil, <strong>çapa (2R)</strong> eşittir.</li>
<li>Daire parçasında <strong>üçgeni çıkarmayı</strong> unutma.</li>
<li>Dışta yuvarlanan paranın merkez yolunda yarıçap <strong>R + r</strong> olur.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Yarıçapları 8 ve 2 olan, birbirine dıştan teğet iki çember aynı doğruya A ve B noktalarında teğettir. |AB| kaç birimdir?","Merkezler arası uzaklık 8 + 2 = 10, yarıçaplar farkı 6 olur. |AB|² = 10² − 6² = 64.","8")}
{ex(2,"Yarıçapı 6 birim olan O merkezli dairede AB kirişi 150°'lik merkez açıyı görüyor. Kiriş ile küçük yay arasında kalan boyalı alan kaç birimkaredir?","Dilim π · 6² · 150 / 360 = 15π olur. Üçgen ½ · 6² · sin 150° = 9 olur. Fark alınır.","15π − 9")}
{ex(3,"ABC dik üçgeninde [AB] ⊥ [BC], |AB| = 6 ve |BC| = 8'dir. Merkezi [BC] üzerinde olan yarım dairenin çapının bir ucu B'dir ve yarım daire [AC]'ye teğettir. Yarıçap kaç birimdir?","|AC| = 10 olur. [AB] de yarım daireye B'de teğettir. A'dan çizilen teğet parçaları eşit olduğundan değme noktası A'dan 6, C'den 4 birim uzaktadır. Merkezden değme noktasına çizilen yarıçapla oluşan dik üçgende r² + 4² = (8 − r)².","3")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda önce şekle bak, sonra formülü kendin yaz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>İki çemberin kaç ortak teğeti olabilir?</h3>
<p>Birbirinden farklı iki çemberde duruma göre 0, 1, 2, 3 ya da 4 ortak teğet olur.</p>

<h3>Çevrel çember ile iç teğet çember arasındaki fark nedir?</h3>
<p>Çevrel çember üçgenin köşelerinden geçer. İç teğet çember üçgenin içinde kalır ve üç kenara da teğettir.</p>

<h3>Çember denklemi bu konuda var mı?</h3>
<p>Bu sayfada yok. Burada çemberler şekil üzerinden işlenir; denklem, Çemberin Analitiği konusudur.</p>

<!-- mf-ilgili -->
<h2>AYT Çember ve Daire öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/12/cember-ve-daire-kiris-cevre-aci-teget.html">TYT Çember ve Daire</a>: kiriş, çevre açı, teğet ve alan</li>
<li><a href="{W}/2026/10/trigonometri-konu-ozeti-90-yeni-nesil.html">Trigonometri</a>: sinüs teoremi ve 120°, 150° değerleri</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Çember ve Daire","Geometri","AYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: iki çember ve dış ortak teğetler ----------
R,r,d=52,28,105;c_=(R-r)/d;s_=S(1-c_*c_);M=(d,0)
o=cem(R,f='#fde0c2',k=CC,w=4.5)+cem(r,M,'#dfe7ff',CA,4.5)
for y in(-1,1):
    p=(R*c_,y*R*s_);q=(d+r*c_,y*r*s_);o+=ln(p,q,CB,4)+nok(p,CB,4.5)+nok(q,CB,4.5)
o+=ln(O,M,KOY,2.5,'5 6')+nok(O,KOY,5)+nok(M,KOY,5)+tx(d/2+8,-13,'d',KOY,17,'Serif')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-66 -70 224 140" width="420" height="300" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"AYT Geometri","baslik":"Çember ve Daire","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>a</i> / sin <i>A</i> = 2<i>R</i>","tema":"turuncu"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- yerel önizleme (telefon genişliği) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #c9a;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#855;font-size:13px">PDF görüntüleyici: \1</div>',P_)
os.makedirs('/tmp/blog-onizleme',exist_ok=True)
open('/tmp/blog-onizleme/blog.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    pg.goto('file:///tmp/blog-onizleme/blog.html');pg.wait_for_load_state('load')
    pg.screenshot(path=f'/tmp/blog-onizleme/{AD}.png',full_page=True)
    print(pg.evaluate('document.documentElement.scrollWidth'));b.close()
