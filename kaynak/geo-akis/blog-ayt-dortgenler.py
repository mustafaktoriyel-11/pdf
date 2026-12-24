"""AYT Dörtgenler: blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-ayt-dortgenler.py ; python3 araclar/gorsel.py ayt-dortgenler
Onaylı özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='ayt-dortgenler'
BASLIK='AYT Dörtgenler: Köşegenle Alan, Kosinüs ve Katlama'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('H=ozet_sayfa(')],g)
from sekil import *
OZ=g
globals().update({k:v for k,v in OZ.items() if not k.startswith('__') and k not in('g','AD','BASLIK','KOK')})

# ---------- özet şekilleri ----------
def etiketli(s_,t):return f'<div style="text-align:center;font:700 13px/1.6 \'DejaVu Sans\';color:#1b2a5b">{s_}<br>{t}</div>'
f5='<div style="display:grid;gap:22px;justify-items:center">'+etiketli(OZ['g1'],'|KL| = (a − c) / 2')+etiketli(OZ['g2'],'EF ∥ AB : |EF| = 2ac / (a + c)')+'</div>'

# ---------- 3 yeni örnek şekli (yalnız verilenler çizilir) ----------
# 1: orta nokta dörtgeni eşkenar dörtgen -> köşegenler eşit (10), alan 40, sin θ = 4/5
th=math.degrees(math.asin(.8));P=capraz(4.2*19,5.8*19,4.6*19,5.4*19,th,1);M=ortalar(P);paral(M,P)
es(dist(M[0],M[1]),5*19);es(dist(M[1],M[2]),5*19);es(alan(P),40*19*19)
o=cok(P)+cok(M,ACIK[1],CB,2.2)+ln(P[0],P[2],CA,1.4,'6 4')+ln(P[1],P[3],CA,1.4,'6 4')+ad(P,'ABCD')+ad(M,'KLMN',11)+dis(M[0],M[1],'5',mer(M),11,CB,13)
b1=kutuk(P,o,20,20,20,20)
# 2: yamuk, |DC| = 6, |KL| = 4 -> |AB| = 14, |EF| = 42/5
u=20;P=yam(14,6,7,3,u);A,B,C_,E=P;Kk,L=orta_kos(P);es(dist(Kk,L),4*u);F,O,G_=paralel_kes(P);es(dist(F,G_),42/5*u)
o=govde(P)+ln(Kk,L,CA,3)+nk(Kk,L)+dis(E,C_,'6',mer(P),13,KOY,14)+yaz((Kk[0]-12,Kk[1]),'K',KOY,12)+yaz((L[0]+12,L[1]),'L',KOY,12)+yaz(((Kk[0]+L[0])/2,L[1]+13),'4',CA,14)
b2=kutuk(P,o+ad(P,'ABCD'),20,20,22,24)
# 3: kare, M [BC] orta noktası, AM ile BD arasındaki dar açı: tan = 3
P=kare(200);A,B,C_,E=P;M=ara(B,C_,.5);Kk=kes(A,M,B,E);es(math.tan(math.radians(aciz(Kk,B,M))),3)
o=cok(P)+yayc(Kk,B,M,22)+aciyazi(Kk,B,M,'θ',34,CC,15)+ln(A,M,CA,2)+ln(B,E,CB,2)+tik(B,M)+tik(M,C_)+ad(P,'ABCD')+yaz((M[0],14),'M',KOY,12)
b3=kutuk(P,o,22,22,20,24)

SEK=[('1',OZ['f1'],'ABCD dörtgeninde e ve f köşegenleri ile aralarındaki θ açısı'),
('2',OZ['f2'],'ABCD dörtgeninin kenar orta noktalarını birleştiren KLMN paralelkenarı'),
('3',OZ['f3'],'Komşu kenarları a ve b, aralarındaki açı alfa olan paralelkenar ve yüksekliği'),
('4',OZ['f4'],'Paralelkenarda a, b kenarları, alfa açısı ve e, f köşegenleri'),
('5',f5,'Yamukta köşegen orta noktaları arasındaki KL parçası ve köşegen kesişiminden geçen EF parçası'),
('6',OZ['f6'],'ABCD karesinde M ve N orta noktaları: AM ile BN dik, MAN açısı teta'),
('7',OZ['f7'],'ABCD dikdörtgeninde D köşesinin AE boyunca katlanarak BC üzerindeki F noktasına gelmesi'),
('ornek-1',b1,'ABCD dörtgeni ve kenar orta noktalarının oluşturduğu, bir kenarı 5 olan KLMN eşkenar dörtgeni'),
('ornek-2',b2,'Üst tabanı 6 olan ABCD yamuğunda köşegen orta noktaları arası 4'),
('ornek-3',b3,'ABCD karesinde AM doğru parçası ile BD köşegeni arasındaki teta açısı')]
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
BAG=json.load(open(KOK+'blogger/sayfalar/yks-baglantilar.json',encoding='utf-8'))['konular']
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n{sek(f"ornek-{n}")}\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
Y=f"""<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="AYT dörtgenler konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>AYT düzeyinde dörtgen sorusuna trigonometri de girer: köşegeni çiz, açıyı seç. Alan için sinüs, uzunluk için kosinüs işe yarar. Bu sayfada şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var. Anlatılanlar dışbükey dörtgenler içindir.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Köşegenle alan</h2>
{sek('1')}
<p>Köşegen uzunlukları e ve f, aralarındaki açı θ ise her dışbükey dörtgende <strong>A = ½ · e · f · sin θ</strong> olur. sin θ = sin (180° − θ) olduğundan iki açıdan hangisini aldığın sonucu değiştirmez.</p>

<h2>Orta nokta dörtgeni</h2>
{sek('2')}
<p>Kenar orta noktaları birleştirilince her zaman bir <strong>paralelkenar</strong> oluşur. Kenarları <strong>e/2 ve f/2</strong>, çevresi <strong>e + f</strong>, alanı ana dörtgenin <strong>yarısıdır</strong>. Köşegenler dikse bu şekil dikdörtgen, eşitse eşkenar dörtgendir.</p>

<h2>Paralelkenarda sinüs</h2>
{sek('3')}
<p>Komşu kenarlar ve aradaki açı biliniyorsa <strong>A = a · b · sin α</strong> yazılır. Kenarlar sabit kalıp açı değişirse alan en büyük değerini <strong>α = 90°</strong> iken alır.</p>

<h2>Paralelkenarda kosinüs</h2>
{sek('4')}
<p>α açısının karşısındaki köşegen için <strong>e² = a² + b² − 2ab · cos α</strong>, diğeri için <strong>f² = a² + b² + 2ab · cos α</strong> olur. İkisi toplanınca <strong>e² + f² = 2(a² + b²)</strong> bulunur.</p>

<h2>Yamukta iki özel uzunluk</h2>
{sek('5')}
<p>Tabanları a ve c olan (a &gt; c) yamukta köşegenlerin orta noktaları arası <strong>(a − c) / 2</strong> olur. Köşegenlerin kesiştiği noktadan tabanlara paralel çizilen parça <strong>2ac / (a + c)</strong> uzunluğundadır ve bu nokta parçayı ortalar.</p>

<h2>Karede açı ve uzunluk</h2>
{sek('6')}
<p>M, [BC]'nin; N, [CD]'nin orta noktasıysa <strong>AM ⟂ BN</strong> ve <strong>tan (MAN) = 3/4</strong> olur. İstenen açıyı doğrudan bulamıyorsan bilinen açılara parçala, sonra tanjant formülünü uygula.</p>

<h2>Dikdörtgende katlama</h2>
{sek('7')}
<p>Katlanan parça eski yerindeki parçaya <strong>eştir</strong>: kenar uzunlukları ve açılar korunur. Şekilde |AF| = |AD| ve |EF| = |ED| olur. Kalan dik üçgende Pisagor yaz; açı soruluyorsa tanjanta geç.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>½ çarpanı köşegen formülündedir; <strong>a · b · sin α</strong> ifadesine ekleme.</li>
<li>Kosinüs teoreminde seçtiğin köşegenin <strong>hangi açıyı gördüğüne</strong> bak.</li>
<li>Orta nokta dörtgeninin alanı dörtte bir değil, <strong>yarıdır</strong>.</li>
<li><strong>2ac / (a + c)</strong> ile orta tabanı, yani (a + c) / 2'yi karıştırma.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"ABCD dörtgeninin kenar orta noktaları, bir kenarı 5 birim olan KLMN eşkenar dörtgenini oluşturuyor. ABCD'nin alanı 40 birimkareyse köşegenleri arasındaki dar açının sinüsü kaçtır?","KLMN eşkenar dörtgen olduğundan köşegenler eşittir: e = f = 2 · 5 = 10. ½ · 10 · 10 · sin θ = 40 yazılır.","sin θ = 4/5")}
{ex(2,"[AB] // [DC] olan ABCD yamuğunda |DC| = 6, köşegenlerin orta noktaları arası |KL| = 4 birimdir. Köşegenlerin kesişim noktasından geçen ve tabanlara paralel olan parçanın uzunluğu kaçtır?","(|AB| − 6) / 2 = 4 olduğundan |AB| = 14. Parça 2 · 14 · 6 / (14 + 6) kadardır.","42/5")}
{ex(3,"ABCD karesinde M, [BC]'nin orta noktasıdır. [AM] ile [BD] arasındaki dar açı θ ise tan θ kaçtır?","[BD], [BC] ile 45° yapar. ABM dik üçgeninde tan (AMB) = 2 olur. Kesişimde oluşan üçgende θ, 180° − (45° + AMB açısı) kadardır; tan θ = −(1 + 2) / (1 − 1 · 2) = 3.","3")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda önce şekle bak, sonra formülü kendin yaz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>½ · e · f · sin θ yalnız özel dörtgenlerde mi geçerli?</h3>
<p>Hayır. Her dışbükey dörtgende geçerlidir. Köşegenler dikse sin θ = 1 olur ve alan e · f / 2'ye iner.</p>

<h3>Köşegenleri verilen her dörtgende en büyük alan ne zaman oluşur?</h3>
<p>Köşegen uzunlukları sabitse alan, köşegenler dik kesiştiğinde en büyüktür.</p>

<h3>Paralelkenarın iki köşegeni ne zaman eşit olur?</h3>
<p>cos α = 0, yani α = 90° olduğunda. Bu durumda şekil bir dikdörtgendir.</p>

<!-- mf-ilgili -->
<h2>AYT Dörtgenler öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}{BAG['Dörtgenler']}">TYT Dörtgenler</a>: yamuk, paralelkenar ve diğerlerinin temel özellikleri</li>
<li><a href="{W}{BAG['Trigonometri']}">Trigonometri</a>: sinüs, kosinüs teoremi ve tanjant toplamı</li>
<li><a href="{W}{BAG['Benzerlik']}">Üçgende Benzerlik</a>: yamukta köşegen oranları</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Dörtgenler","Geometri","AYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: köşegenler, aradaki açı ve orta nokta dörtgeni ----------
P=[(-100,8),(-34,66),(104,2),(8,-90)];M=ortalar(P);O=kos(P)
o=cok(P,'#fde0c2',CC,4.5)+cok(M,'#dfe7ff',CA,3.5)+ln(P[0],P[2],KOY,2.5,'6 6')+ln(P[1],P[3],KOY,2.5,'6 6')
o+=yayc(O,P[2],P[3],24,CB)+aciyazi(O,P[2],P[3],'θ',37,CB,18)+''.join(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4.5" fill="{CA}"/>' for p in M)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-112 -100 228 176" width="420" height="300" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"AYT Geometri","baslik":"Dörtgenler","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>A</i> = ½ · <i>e</i> · <i>f</i> · sin <i>θ</i>","tema":"turuncu"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- yerel önizleme (telefon genişliği) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #c9a;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#855;font-size:13px">PDF görüntüleyici: \1</div>',P_)
os.makedirs('/tmp/dortgen',exist_ok=True)
open('/tmp/dortgen/blog.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    pg.goto('file:///tmp/dortgen/blog.html');pg.wait_for_load_state('load')
    pg.screenshot(path=f'/tmp/dortgen/blog.png',full_page=True)
    print(pg.evaluate('document.documentElement.scrollWidth'));b.close()
