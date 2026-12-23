"""AYT Dönüşüm Geometrisi: blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-ayt-donusum-geometrisi.py ; python3 araclar/gorsel.py ayt-donusum-geometrisi
Onaylı özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='ayt-donusum-geometrisi'
BASLIK='Dönüşüm Geometrisi: Öteleme, Simetri, Dönme ve 30 Soru'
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
f2=izgara(('x ekseni: (x, −y)','y ekseni: (−x, y)','Orijin: (−x, −y)','y = x: (y, x)','y = −x: (−y, −x)'),svgler(OZ['top2']),2)
f3=izgara(('P(a, b) noktasına göre','x = a doğrusuna göre','y = b doğrusuna göre'),svgler(OZ['top3']),2)
f5=izgara(('90°: (−y, x)','180°: (−x, −y)','270°: (y, −x)','α açısı'),svgler(OZ['top5']),2)
f6=izgara(('y = f(x − a) + b','y = −f(x)','y = f(−x)'),svgler(OZ['top6']),2)
s7=svgler(OZ['top7']);assert len(s7)==3
f7=izgara(('Önce 3 sağa, sonra y eksenine','Önce y eksenine, sonra 3 sağa','En kısa yol: |A′B|'),s7,2)

# ---------- 3 yeni örnek şekli (yalnız verilenler çizilir) ----------
# 1: bileşke öteleme + x ekseni simetrisi
A=(2,-3);A1=otele(A,-4,5);A2=dsim(A1,0,1,0);assert es(A1,(-2,2)) and es(A2,(-2,-2))
b1=Dz(-5,4,-4,4,20).nk(A).t(A,'A(2, −3)',8,13,TUR).svg(6,14,10,8)
# 2: y = x + 1 doğrusuna göre simetri
A=(5,2);A2=dsim(A,1,-1,1);assert es(A2,(1,6))
b2=Dz(-2,7,-1,7,21,o=(8,9)).dogru(1,1,YES,1.8).nk(A).t(A,'A(5, 2)',4,-12,TUR).t((5,6),'y = x + 1',34,4,YES,10.5).svg(6,34,10,8)
# 3: en kısa yol
A,B=(1,4),(13,1);A2,P_=yol(1,A,B);assert abs(dist(A2,B)-13)<1e-9
b3=Dz(-1,14,-2,5,17,o=(-8,9)).nk(A).nk(B).t(A,'A(1, 4)',18,-10,TUR).t(B,'B(13, 1)',-4,-12,TUR).svg(6,14,10,8)

SEK=[('1',OZ['f1'],'Koordinat düzleminde ABC üçgeninin a birim yatay, b birim düşey ötelenmesi'),
('2',f2,'Bir üçgenin x eksenine, y eksenine, orijine, y = x ve y = −x doğrularına göre simetrikleri'),
('3',f3,'A noktasının P noktasına, x = a doğrusuna ve y = b doğrusuna göre simetriği'),
('4',OZ['f4'],'A noktasının eğik d doğrusuna göre simetriği: AA′ doğruya dik, orta noktası H doğru üzerinde'),
('5',f5,'A noktasının orijin etrafında 90, 180, 270 ve alfa derece döndürülmesi'),
('6',f6,'f grafiğinin ötelenmesi, x eksenine ve y eksenine göre simetrikleri'),
('7',f7,'Bileşke dönüşümde sıranın etkisi ve x ekseni üzerindeki P noktasıyla en kısa yol'),
('ornek-1',b1,'Koordinat düzleminde A(2, −3) noktası'),
('ornek-2',b2,'A(5, 2) noktası ve y = x + 1 doğrusu'),
('ornek-3',b3,'x ekseninin üstünde A(1, 4) ve B(13, 1) noktaları')]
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
Y=f"""<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="AYT dönüşüm geometrisi konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Dönüşüm sorusunda ilk iş tek bir noktanın nereye gittiğini bulmaktır. Doğru, çember ve grafik de aynı kurala uyar. Bu sayfada AYT için şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Öteleme</h2>
{sek('1')}
<p>Öteleme her noktayı aynı yönde, aynı miktarda kaydırır: <strong>(x, y) → (x + a, y + b)</strong>. Doğru ya da çember denkleminde ise <strong>x yerine x − a, y yerine y − b</strong> yazılır.</p>

<h2>Eksen, orijin, y = x ve y = −x simetrisi</h2>
{sek('2')}
<p>x eksenine göre simetride y'nin, y eksenine göre simetride x'in işareti değişir; orijine göre ikisi de değişir. <strong>y = x</strong> doğrusunda koordinatlar yer değiştirir, <strong>y = −x</strong> doğrusunda hem yer hem işaret değiştirir.</p>

<h2>Noktaya ve x = a, y = b doğrusuna göre simetri</h2>
{sek('3')}
<p>P(a, b) noktasına göre görüntü <strong>(2a − x, 2b − y)</strong> olur. x = a doğrusunda <strong>(2a − x, y)</strong>, y = b doğrusunda <strong>(x, 2b − y)</strong> yazılır.</p>

<h2>Eğik doğruya göre simetri</h2>
{sek('4')}
<p>[AA′] doğruya diktir ve orta noktası doğrunun üzerindedir. Bu yüzden eğimler çarpımı <strong>−1</strong> olur. Doğrunun eğimi <strong>1 ya da −1</strong> ise denklemden x ve y çekilip noktanın koordinatları doğrudan yerine yazılabilir.</p>

<h2>Dönme</h2>
{sek('5')}
<p><strong>Saat yönünün tersi pozitif</strong> yöndür. Orijin etrafında α açısıyla dönmede görüntü <strong>(x cos α − y sin α, x sin α + y cos α)</strong> olur. Merkez başka bir P noktasıysa önce P'yi çıkar, döndür, sonra P'yi geri ekle.</p>

<h2>Grafik dönüşümleri</h2>
{sek('6')}
<p><strong>y = f(x − a) + b</strong> grafiği a birim sağa, b birim yukarı kaydırır (negatif değerlerde sola, aşağı). <strong>y = −f(x)</strong> x eksenine göre, <strong>y = f(−x)</strong> y eksenine göre simetriktir.</p>

<h2>Bileşke dönüşüm ve en kısa yol</h2>
{sek('7')}
<p>Art arda yapılan dönüşümlerde <strong>sıra sonucu değiştirebilir</strong>, adımları verilen sırayla uygula. A ve B doğrunun aynı tarafındaysa ve P doğru üzerindeyse |PA| + |PB| toplamının en küçük değeri <strong>|A′B|</strong> olur; A′, A'nın doğruya göre simetriğidir.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>3 birim sağa ötelerken denklemde x yerine <strong>x − 3</strong> yaz.</li>
<li><strong>y = x</strong> ile <strong>y = −x</strong> kurallarını karıştırma.</li>
<li>Pozitif açıda saat yönünün <strong>tersine</strong> dön.</li>
<li>Eğik doğruda dikme ayağı görüntü değildir; aynı uzaklık kadar <strong>karşıya geç</strong>.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"A(2, −3) noktası 4 birim sola ve 5 birim yukarı öteleniyor, sonra x eksenine göre simetriği alınıyor. Son görüntü hangi noktadır?","Öteleme (2 − 4, −3 + 5) = (−2, 2) noktasını verir. x eksenine göre simetride y'nin işareti değişir.","(−2, −2)")}
{ex(2,"A(5, 2) noktasının y = x + 1 doğrusuna göre simetriği hangi noktadır?","Doğrudan x = y − 1 ve y = x + 1 çekilir; sağ taraflara A'nın koordinatları yazılır. Görüntünün apsisi 2 − 1 = 1, ordinatı 5 + 1 = 6 olur.","(1, 6)")}
{ex(3,"A(1, 4) ve B(13, 1) veriliyor. P noktası x ekseni üzerindeyse |PA| + |PB| en az kaçtır?","A'nın x eksenine göre simetriği A′(1, −4) olur. |A′B| = √(12² + 5²) = 13.","13")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda önce şekle bak, sonra kuralı kendin yaz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Öteleme, simetri ve dönme uzunlukları değiştirir mi?</h3>
<p>Hayır. Bu üç dönüşümde uzunluklar, açılar ve alan korunur; yalnız şeklin yeri ya da yönü değişir.</p>

<h3>Orijine göre simetri ile 180° dönme aynı mı?</h3>
<p>Evet. İkisi de (x, y) noktasını (−x, −y) noktasına götürür.</p>

<h3>270° dönme saat yönünde 90° dönme demek mi?</h3>
<p>Evet. Saat yönünün tersine 270° dönmek, saat yönünde 90° dönmekle aynı görüntüyü verir.</p>

<!-- mf-ilgili -->
<h2>Dönüşüm Geometrisi öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/10/trigonometri-konu-ozeti-90-yeni-nesil.html">Trigonometri</a>: α açısıyla dönmede sinüs ve kosinüs</li>
<li><a href="{W}/2026/11/fonksiyonlarda-uygulamalar-konu-ozeti.html">Fonksiyonlarda Uygulamalar</a>: grafik öteleme ve simetri</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Dönüşüm Geometrisi","Geometri","AYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: bir üçgenin O etrafında 90° dönmesi ----------
T=[(30,-6),(92,-6),(92,-48)];T2=[(y,-x) for x,y in T]   # ekran koordinatı, saat yönünün tersi
o=ln((-72,0),(108,0),'#8a8178',2.5)+ln((0,72),(0,-104),'#8a8178',2.5)
o+=cok(T,'#fde0c2',CC,4.5)+cok(T2,'#dfe7ff',CA,4.5)
o+=ln((0,0),T[0],CC,2.5,'5 6')+ln((0,0),T2[0],CA,2.5,'5 6')
o+=f'<path d="M58.0 -52.0 A78 78 0 0 0 22 -75" fill="none" stroke="{CB}" stroke-width="3.5"/><polygon points="14 -76 25 -81 24 -69" fill="{CB}"/>'
o+=tx(58,-77,'90°',CB,16)+f'<circle cx="0" cy="0" r="5" fill="{KOY}"/>'+tx(-12,13,'O',KOY,16,'Serif')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-108 -110 228 188" width="420" height="300" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"AYT Geometri","baslik":"Dönüşüm Geometrisi","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"(<i>x</i>, <i>y</i>) → (−<i>y</i>, <i>x</i>)","tema":"turuncu"}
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
