"""Analitik Geometri (nokta ve doğru, AYT): blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-analitik-geometri.py ; python3 araclar/gorsel.py ayt-analitik-geometri
Onaylı özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='ayt-analitik-geometri'
BASLIK='AYT Analitik Geometri: Nokta, Eğim, Doğru Denklemi ve 30 Soru'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('H=ozet_sayfa(')],g)
from sekil import *
OZ=g
globals().update({k:v for k,v in OZ.items() if not k.startswith('__') and k not in('g','AD','BASLIK','KOK')})


# ---------- birden çok şekilli kutular ----------
def svgler(h):return re.findall(r'<svg.*?</svg>',h,re.S)
def izgara(ogeler,sutun):
    return f'<div style="display:grid;grid-template-columns:repeat({sutun},auto);gap:10px 18px;justify-items:center;align-items:end">'+''.join(
        f'<div style="text-align:center;font:700 12.5px \'DejaVu Sans\';color:#1b2a5b">{t}<br>{v}</div>' for t,v in ogeler)+'</div>'
def dortlu(top,adlar):
    s=svgler(OZ[top]);f=re.findall(r'<div class="df">(.*?)</div>',OZ[top],re.S);assert len(s)==len(f)==4
    return izgara([(a,v+f'<div style="color:#222">{m}</div>') for a,v,m in zip(adlar,s,f)],2)
def ikili(kutu_,adlar):return izgara(list(zip(adlar,svgler(OZ[kutu_])[:2])),2)
f1=ikili('B1',('Koordinat bölgeleri','İki nokta arası uzaklık'))
f2=dortlu('top2',('Orta nokta','Bölen nokta','Ağırlık merkezi','Paralelkenar'))
f3=dortlu('top3',('Pozitif eğim','Negatif eğim','Sıfır eğim','Tanımsız eğim'))
f4=dortlu('top4',('Eğim – nokta','Genel denklem','Eksen kesenleri','Eksenlere paralel'))
f5=dortlu('top5',('Kesişen','Paralel','Çakışık','Dik'))
f6=ikili('B6',('Noktanın doğruya uzaklığı','Paralel iki doğru'))
f7=ikili('B7',('Üç köşesi bilinen üçgen','Eksenlerle oluşan üçgen'))

# ---------- 3 yeni örnek şekli ----------
# 1: A(-1,8), B(4,-2) -> y = -2x + 6, x eksenini (3,0)
A,B,C_=(-1,8),(4,-2),(3,0)
assert egim(A,C_)==egim(A,B)==-2
g_=Duz(19,-3.4,7,-3,9.4,w=216,O=False);g_.t((0,0),'O',8,10,z=10,f='Serif')
g_.l((-1.5,9),(4.4,-2.8),Y,2);g_.iz(A,'−1','8');g_.iz(B,'4','−2');g_.n(A,'A',10,-5);g_.n(B,'B',11,-2);g_.n(C_);g_.t(C_,'C',-9,10,CA,12,'Serif')
b1=g_.svg()
# 2: P(7,6), x + 2y - 9 = 0 -> H(5,2), |PH| = 2√5
P,H=(7,6),(5,2)
assert H[0]+2*H[1]-9==0 and (P[0]-H[0])*2+(P[1]-H[1])*(-1)==0 and dist(P,H)**2-20<1e-9 and abs(dist(P,H)-abs(P[0]+2*P[1]-9)/math.sqrt(5))<1e-9
g_=Duz(19,-1.4,11,-1.4,7.4,w=260)
g_.l((-1,5),(10.6,-.8),Y,2);g_.l(P,H,CB,2.4);g_.o+=da(g_.p(*H),g_.p(10.6,-.8),g_.p(*P),7);g_.iz(P,'7','6');g_.n(P,'P',10,-4);g_.n(H);g_.t(H,'H',-4,13,CA,12,'Serif')
g_.t((3.4,.62),'x + 2y − 9 = 0',0,0,z=10.5)
b2=g_.svg()
# 3: 5x + 12y - 60 = 0 -> kesenler 12 ve 5, O'ya uzaklık 60/13
Hx=(F(5*60,169),F(12*60,169));assert 5*Hx[0]+12*Hx[1]==60 and Hx[0]**2+Hx[1]**2==F(60,13)**2
g_=Duz(19,-1.4,14,-1.6,7,w=300)
g_.o+=cok([g_.p(0,0),g_.p(12,0),g_.p(0,5)],'#e3ecff','none',0);g_.l((-1.2,5.5),(13.6,-2/3),Y,2)
h_=(float(Hx[0]),float(Hx[1]));g_.l((0,0),h_,CB,2.4);g_.o+=da(g_.p(*h_),g_.p(12,0),g_.p(0,0),7);g_.t(ara((0,0),h_,.55),'h',9,3,CB,14)
g_.t((9.5,4),'5x + 12y − 60 = 0',0,0,z=10.5)
b3=g_.svg()

SEK=[('1',f1,'Koordinat düzleminin dört bölgesi ve A, B noktaları arasındaki uzaklığı gösteren dik üçgen'),
('2',f2,'Orta nokta, bölen nokta, üçgenin ağırlık merkezi ve paralelkenarın köşegenleri'),
('3',f3,'Pozitif, negatif, sıfır ve tanımsız eğimli doğrular'),
('4',f4,'Eğim-nokta, genel, eksen kesenleri ve eksenlere paralel doğru denklemleri'),
('5',f5,'Kesişen, paralel, çakışık ve dik doğru çiftleri'),
('6',f6,'Bir noktanın doğruya uzaklığı ve paralel iki doğru arasındaki uzaklık'),
('7',f7,'Köşe koordinatları verilen üçgen ve doğrunun eksenlerle oluşturduğu üçgen'),
('ornek-1',b1,'A(−1, 8) ve B(4, −2) noktalarından geçip x eksenini C noktasında kesen doğru'),
('ornek-2',b2,'P(7, 6) noktasından x + 2y − 9 = 0 doğrusuna inilen PH dikmesi'),
('ornek-3',b3,'5x + 12y − 60 = 0 doğrusuna orijinden inilen h uzunluğundaki dikme')]
olc={}
from playwright.sync_api import sync_playwright
CHR='/usr/bin/google-chrome'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHR);pg=b.new_page(device_scale_factor=3)
    for a,s_,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff;font-family:\'DejaVu Sans\'"><style>svg{{display:block;margin:0 auto}}</style><div id="k" style="display:inline-block;padding:12px 16px;background:#fff">{s_}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*(1.35 if w<400 else 1.6))}px;height:auto;border-radius:12px" /></p>'
OZU,TESTU=f'https://pdf.mustafaktoriyel.com/k/{AD}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{AD}-yeni-nesil-test/'
W='https://www.mustafaktoriyel.com'
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n{sek(f"ornek-{n}")}\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
Y_=f'''<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="AYT analitik geometri nokta ve doğru konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Analitik geometri sorusunda ilk iş noktaları düzleme yerleştirip şekli çizmektir. Sonra eğime ve dik üçgene bakılır. Bu sayfa AYT Geometri'nin nokta ve doğru bölümünü kapsar: şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Koordinat düzlemi ve iki nokta arası uzaklık</h2>
{sek('1')}
<p>P(a, b) noktasının x eksenine uzaklığı <strong>|b|</strong>, y eksenine uzaklığı <strong>|a|</strong> olur. İki nokta arasındaki uzaklık, dik üçgenin hipotenüsüdür: <strong>|AB| = √(Δx² + Δy²)</strong>.</p>

<h2>Orta nokta, bölen nokta ve ağırlık merkezi</h2>
{sek('2')}
<p>Orta noktanın koordinatları uçların ortalamasıdır. Ağırlık merkezinde <strong>üç köşenin ortalaması</strong> alınır. Paralelkenarda karşı köşeler için <strong>A + C = B + D</strong> yazılır. Her işlem x ve y için ayrı yapılır.</p>

<h2>Doğrunun eğimi</h2>
{sek('3')}
<p><strong>m = tan α = Δy / Δx</strong> olur; α, doğrunun x ekseninin pozitif yönüyle yaptığı açıdır. Yatay doğrunun eğimi 0'dır, düşey doğrunun eğimi tanımsızdır. Üç nokta doğrusalsa ikişer ikişer eğimleri eşittir.</p>

<h2>Doğru denklemi yazma</h2>
{sek('4')}
<p>Bir nokta ve eğim biliniyorsa <strong>y − y₁ = m(x − x₁)</strong> kullanılır. <strong>ax + by + c = 0</strong> doğrusunun eğimi <strong>−a / b</strong> (b ≠ 0) olur. Eksenleri (a, 0) ve (0, b) noktalarında kesen doğru <strong>x / a + y / b = 1</strong> biçiminde yazılır.</p>

<h2>Paralel, dik ve kesişen doğrular</h2>
{sek('5')}
<p>Paralel doğruların eğimleri eşittir. Eğimleri olan dik iki doğruda <strong>m₁ · m₂ = −1</strong> olur. Kesişim noktası iki denklem birlikte çözülerek bulunur.</p>

<h2>Noktanın doğruya uzaklığı</h2>
{sek('6')}
<p>P(x₀, y₀) noktasının ax + by + c = 0 doğrusuna uzaklığı <strong>|ax₀ + by₀ + c| / √(a² + b²)</strong> olur. x ve y katsayıları aynı olan iki paralel doğrunun arası <strong>|c₁ − c₂| / √(a² + b²)</strong> ile bulunur.</p>

<h2>Koordinatlarla üçgen alanı</h2>
{sek('7')}
<p>Köşeleri bilinen üçgende alan <strong>½ |x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)|</strong> olur. Eksenleri a ve b noktalarında kesen doğrunun eksenlerle oluşturduğu üçgenin alanı <strong>|a · b| / 2</strong> olur.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>Eğimde Δx / Δy değil, <strong>Δy / Δx</strong> yaz.</li>
<li>ax + by + c = 0 doğrusunun eğimi a / b değil, <strong>−a / b</strong> olur.</li>
<li>Paralel doğrular arası uzaklıkta önce <strong>x ve y katsayılarını eşitle</strong>.</li>
<li>Bölme oranında <strong>|AP| / |PB|</strong> ile <strong>|AP| / |AB|</strong> oranını karıştırma.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"A(−1, 8) ve B(4, −2) noktalarından geçen doğru x eksenini C noktasında kesiyor. C noktasının apsisi kaçtır?","Eğim (−2 − 8) / (4 + 1) = −2 olur. y − 8 = −2(x + 1) denkleminde y = 0 yazılırsa x = 3.","3")}
{ex(2,"P(7, 6) noktasından x + 2y − 9 = 0 doğrusuna inilen [PH] dikmesinin uzunluğu kaç birimdir?","|7 + 2 · 6 − 9| / √(1² + 2²) = 10 / √5 = 2√5.","2√5")}
{ex(3,"5x + 12y − 60 = 0 doğrusunun orijine uzaklığı h kaç birimdir?","h = |−60| / √(5² + 12²) = 60 / 13. Aynı sonuç, kenarları 12, 5 ve 13 olan dik üçgenin yüksekliğidir.","60/13")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda önce şekle bak, sonra formülü kendin yaz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Her doğrunun eğimi var mıdır?</h3>
<p>Hayır. y eksenine paralel x = a doğrularının eğimi tanımsızdır.</p>

<h3>Eğim açısı geniş açıysa eğimin işareti ne olur?</h3>
<p>Negatif olur. Örneğin α = 135° için m = tan 135° = −1 bulunur.</p>

<h3>Bu sayfada çemberin analitiği var mı?</h3>
<p>Hayır. Burada yalnız nokta ve doğru anlatılır; çemberin analitiği ve dönüşüm geometrisi kapsam dışıdır.</p>

<!-- mf-ilgili -->
<h2>Analitik Geometri öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/11/denklem-cozme-konu-ozeti-ve-30-yeni.html">Denklem Çözme</a>: kesişim noktası ve doğru denklemi</li>
<li><a href="{W}/2026/12/dik-ucgen-ve-pisagor-konu-ozeti-30-yeni.html">Dik Üçgen ve Pisagor</a>: iki nokta arası uzaklık</li>
<li><a href="{W}/2026/12/dortgenler-yamuk-paralelkenar-eskenar.html">Dörtgenler</a>: paralelkenarın köşegenleri</li>
<li><a href="{W}/2026/12/ucgende-alan-konu-ozeti-30-soru.html">Üçgende Alan</a>: alan ve yükseklik ilişkisi</li>
<li><a href="{W}/2026/10/trigonometri-konu-ozeti-90-yeni-nesil.html">Trigonometri</a>: eğim açısı ve tanjant</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
'''
yayinda={x.get('yazi') for x in json.load(open(KOK+'liste.json',encoding='utf-8'))['pdfler']}
for u_ in re.findall(re.escape(W)+r'(/20[^"]+)',Y_):assert u_ in yayinda,u_
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y_)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Analitik Geometri","Geometri","AYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: eğim açısı ve iki nokta ----------
def P_(x,y):return (x*24,-y*24)
o=ok_(P_(-4.4,0),P_(5.4,0))+ok_(P_(0,-1.4),P_(0,5.2))
A,B=P_(1,1.5),P_(3,3.5);K_=(B[0],A[1])
o+=cok([A,K_,B],'#E3ECFF','none',0)+ln(P_(-2.2,-1.7),P_(4.4,4.9),CA,5)+ln(A,K_,CB,3.5)+ln(K_,B,CC,3.5)+da(K_,A,B,9)
o+=aciy(P_(-.5,0),26,0,45).replace('stroke-width="2"','stroke-width="4"')+tx(P_(-.5,0)[0]+39,-15,'α',CC,22)
o+=''.join(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="6" fill="{KOY}"/>' for q in(A,B))+tx(P_(2,1.5)[0],A[1]+13,'Δx',CB,16)+tx(B[0]+17,(A[1]+B[1])/2,'Δy',CC,16)
o+=tx(P_(5.4,0)[0]-2,13,'x',GR,14,'Serif')+tx(12,P_(0,5.2)[1]+4,'y',GR,14,'Serif')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-115 -132 252 180" width="420" height="300" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"AYT Geometri","baslik":"Analitik Geometri","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>m</i> = tan <i>α</i>","tema":"turuncu"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(BASLIK),len(re.sub('<[^>]+>',' ',Y_).split()),'sözcük',olc)

# ---------- yerel önizleme (telefon genişliği) ----------
Q=Y_.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
Q=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #c9a;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#855;font-size:13px">PDF görüntüleyici: \1</div>',Q)
os.makedirs('/tmp/blog',exist_ok=True)
open('/tmp/blog/onizleme.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{Q}')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHR);pg=b.new_page(viewport={'width':420,'height':844},device_scale_factor=1)
    pg.goto('file:///tmp/blog/onizleme.html');pg.wait_for_load_state('load')
    pg.screenshot(path='/tmp/blog/onizleme.png',full_page=True)
    print(pg.evaluate('[document.documentElement.scrollWidth,[...document.images].every(i=>i.naturalWidth>0),document.documentElement.scrollHeight]'));b.close()
