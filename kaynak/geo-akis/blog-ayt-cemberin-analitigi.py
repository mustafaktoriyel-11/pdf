"""AYT Çemberin Analitiği: blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-ayt-cemberin-analitigi.py ; python3 araclar/gorsel.py ayt-cemberin-analitigi
Onaylı özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='ayt-cemberin-analitigi'
BASLIK='Çemberin Analitiği: Denklem, Teğet, Kiriş ve 30 Soru'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('H_=ozet_sayfa(')],g)
from sekil import *
OZ=g
globals().update({k:v for k,v in OZ.items() if not k.startswith('__') and k not in('g','AD','BASLIK','KOK')})

# ---------- birden çok şekilli kutular ----------
def svgler(h):return re.findall(r'<svg.*?</svg>',h,re.S)
def izgara(adlar,parcalar,sutun):
    assert len(adlar)==len(parcalar)
    return f'<div style="display:grid;grid-template-columns:repeat({sutun},auto);gap:14px 18px;justify-items:center;align-items:end">'+''.join(
        f'<div style="text-align:center;font:700 12.5px/1.5 \'DejaVu Sans\';color:#1b2a5b{";grid-column:1/-1" if i==len(adlar)-1 and len(adlar)%sutun==1 else ""}">{t}<br>{v}</div>' for i,(t,v) in enumerate(zip(adlar,parcalar)))+'</div>'
s3=svgler(OZ['top3']);s5=svgler(OZ['top5']);assert len(s3)==3 and len(s5)==3
f3=izgara(('x eksenine teğet: r = |b|','y eksenine teğet: r = |a|','İki eksene teğet: r = |a| = |b|'),s3,2)
f5=izgara(('d &lt; r: iki nokta','d = r: teğet','d &gt; r: kesmez'),s5,2)

# ---------- 3 yeni örnek şekli (yalnız verilenler çizilir) ----------
olcek(1)
# 1: çapın uçlarından denklem
A,B=(-1,2),(5,10);M=ara(A,B,.5);es(M[0],2);es(M[1],6);es(dist(M,A),5)
b1=Dz(-4,8,-1,12,17).cem(M,5).seg(A,B,M_,2.4).nk(A,M_).nk(B,M_).t(A,'A(−1, 2)',M_,11.5,(-22,10)).t(B,'B(5, 10)',M_,11.5,(22,-11)).svg(10)
# 2: genel denklemli çembere dış noktadan teğet
M,r,P=(2,-1),5,(14,4);es(S(4+1+20),r);es(dist(M,P),13)
ph=math.atan2(P[1]-M[1],P[0]-M[0])-math.acos(r/13);T=(M[0]+r*math.cos(ph),M[1]+r*math.sin(ph))
es(dist(P,T),12);es((T[0]-M[0])*(P[0]-T[0])+(T[1]-M[1])*(P[1]-T[1]),0)
b2=Dz(-4,16,-7,7,13).cem(M,r).seg(P,T,M_,2.4).nk(P,M_).nk(T).t(P,'P(14, 4)',M_,11.5,(4,-13)).t(T,'T',KOY,12,(9,11)).svg(10)
# 3: kiriş uzunluğundan k
M,r,H0=(1,2),5,(-1.4,.2);es(uz_dogru(M,4,3,5),3);es(4*H0[0]+3*H0[1]+5,0)
A,B=(H0[0]-2.4,H0[1]+3.2),(H0[0]+2.4,H0[1]-3.2);es(dist(A,M),r);es(dist(B,M),r);es(dist(A,B),8)
b3=Dz(-6,8,-5,8,17).cem(M,r).seg(A,B,M_,3).nk(M,TUR).nk(A,M_).nk(B,M_).t(M,'M(1, 2)',TUR,11.5,(6,-12)).t(A,'A',KOY,11.5,(-11,-5)).t(B,'B',KOY,11.5,(7,11)).t(ara(A,B,.36),'8',M_,13,(11,-6)).svg(10)

SEK=[('1',OZ['f1'],'Koordinat düzleminde M(a, b) merkezli, r yarıçaplı çember ve üzerindeki P(x, y) noktası'),
('2',OZ['f2'],'Genel denklemi verilen çemberin merkezi M(−D/2, −E/2) ve yarıçapı r'),
('3',f3,'x eksenine, y eksenine ve iki eksene birden teğet çemberler'),
('4',OZ['f4'],'Çemberin içindeki K, üzerindeki L, dışındaki P noktaları ve P noktasının çembere en yakın ve en uzak uzaklığı'),
('5',f5,'Doğrunun çemberi iki noktada kesmesi, teğet olması ve kesmemesi'),
('6',OZ['f6'],'Çemberin T noktasındaki teğeti, normali ve dış noktadan çizilen PT teğet parçası'),
('7',OZ['f7'],'AB kirişine merkezden inen dikme, d uzaklığı ve r yarıçapı'),
('ornek-1',b1,'A(−1, 2) ve B(5, 10) noktaları çapın uçları olan çember'),
('ornek-2',b2,'P(14, 4) noktasından çembere T noktasında değen teğet'),
('ornek-3',b3,'M(1, 2) merkezli çemberde uzunluğu 8 olan AB kirişi')]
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
Y=f"""<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="AYT çemberin analitiği konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Analitik çember sorusunda ilk iş merkezi ve yarıçapı bulmaktır. Teğet, kiriş ve uzaklık soruları bu ikisiyle çözülür. Bu sayfada AYT için şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Çember denklemi</h2>
{sek('1')}
<p>Merkezi M(a, b), yarıçapı r olan çemberin denklemi <strong>(x − a)² + (y − b)² = r²</strong> olur. Merkez orijindeyse denklem <strong>x² + y² = r²</strong> biçimine iner.</p>

<h2>Genel denklem</h2>
{sek('2')}
<p><strong>x² + y² + Dx + Ey + F = 0</strong> denkleminde merkez <strong>(−D/2, −E/2)</strong>, yarıçap <strong>r = ½ · √(D² + E² − 4F)</strong> olur. Çember belirtmesi için <strong>D² + E² − 4F &gt; 0</strong> gerekir. Bu ifade sıfırsa tek nokta, negatifse boş küme elde edilir.</p>

<h2>Eksenlere teğet çemberler</h2>
{sek('3')}
<p>x eksenine teğet çemberde <strong>r = |b|</strong>, y eksenine teğet çemberde <strong>r = |a|</strong> olur. Eksenin kestiği kirişi bulmak için x ekseninde y = 0, y ekseninde x = 0 yaz.</p>

<h2>Nokta ile çember</h2>
{sek('4')}
<p>P noktasının merkeze uzaklığı yarıçaptan küçükse nokta içeride, eşitse çember üzerinde, büyükse dışarıdadır. Çembere en yakın uzaklık <strong>|PM − r|</strong>, en uzak uzaklık <strong>PM + r</strong> olur.</p>

<h2>Doğru ile çember</h2>
{sek('5')}
<p>Merkezin doğruya uzaklığı <strong>d = |Aa + Bb + C| / √(A² + B²)</strong> formülüyle bulunur. <strong>d &lt; r</strong> ise iki kesişim, <strong>d = r</strong> ise teğetlik vardır; <strong>d &gt; r</strong> ise doğru çemberi kesmez.</p>

<h2>Teğet, normal ve teğet uzunluğu</h2>
{sek('6')}
<p>Teğet, değme noktasında yarıçapa <strong>diktir</strong>. Normal ise teğete T noktasında dik olan ve merkezden geçen doğrudur. Dış noktadan çizilen teğet parçasının uzunluğu <strong>|PT| = √(PM² − r²)</strong> olur.</p>

<h2>Kiriş uzunluğu</h2>
{sek('7')}
<p>Merkezden kirişe inen dikme kirişi iki eş parçaya böler. Bu yüzden <strong>|AB| = 2 · √(r² − d²)</strong> yazılır. Çemberin içindeki P noktasından geçen en kısa kiriş <strong>MP'ye dik</strong> olandır.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>(x + 3)² + (y − 2)² = 16 çemberinin merkezi <strong>(−3, 2)</strong> noktasıdır; işaretler değişir.</li>
<li>Denklemin sağ tarafı r değil, <strong>r²</strong> değeridir.</li>
<li>Genel denklemde x² ile y² katsayısı 1 değilse önce <strong>katsayıya böl</strong>.</li>
<li>Teğet uzunluğu PM − r değildir; <strong>dik üçgenden</strong> bulunur.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"A(−1, 2) ve B(5, 10) noktaları bir çemberin çapının uçlarıdır. Bu çemberin denklemi nedir?","Merkez [AB] parçasının orta noktası M(2, 6) olur. |AB| = √(6² + 8²) = 10 olduğundan r = 5 bulunur.","(x − 2)² + (y − 6)² = 25")}
{ex(2,"P(14, 4) noktasından x² + y² − 4x + 2y − 20 = 0 çemberine çizilen PT teğet parçası kaç birimdir?","Merkez M(2, −1), yarıçap r² = 4 + 1 + 20 = 25 eşitliğinden 5 olur. |PM| = √(12² + 5²) = 13 ve |PT| = √(169 − 25) = 12.","12")}
{ex(3,"4x + 3y + k = 0 doğrusu, (x − 1)² + (y − 2)² = 25 çemberinde 8 birimlik kiriş ayırıyor. k pozitif olduğuna göre kaçtır?","Yarım kiriş 4 olduğundan d = √(25 − 16) = 3 olur. |4 + 6 + k| / 5 = 3 eşitliğinden 10 + k = 15 ya da 10 + k = −15 gelir.","k = 5")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda önce şekle bak, sonra formülü kendin yaz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Her x² + y² + Dx + Ey + F = 0 denklemi çember midir?</h3>
<p>Hayır. Yalnız D² + E² − 4F pozitifse çember belirtir.</p>

<h3>Doğrunun çembere teğet olduğu nasıl anlaşılır?</h3>
<p>Merkezin doğruya uzaklığı yarıçapa eşitse teğettir. Ortak çözümde diskriminantın sıfır çıkması da aynı sonucu verir.</p>

<h3>Çemberin dışındaki bir noktadan kaç teğet çizilir?</h3>
<p>İki teğet çizilir ve bu noktadan değme noktalarına olan uzunluklar eşittir.</p>

<!-- mf-ilgili -->
<h2>Çemberin Analitiği öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/12/ayt-analitik-geometri-nokta-egim-dogru.html">Analitik Geometri</a>: uzaklık, eğim ve doğru denklemi</li>
<li><a href="{W}/2026/12/cember-ve-daire-kiris-cevre-aci-teget.html">Çember ve Daire</a>: teğet ve kiriş özellikleri</li>
<li><a href="{W}/2026/11/ikinci-dereceden-denklemler-konu-ozeti.html">İkinci Dereceden Denklemler</a>: ortak çözüm ve diskriminant</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Çemberin Analitiği","Geometri","AYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: merkez, yarıçap ve teğet ----------
C=(-12,4);R=66;th=math.radians(50);T=(C[0]+R*math.cos(th),C[1]-R*math.sin(th));v=(math.sin(th),math.cos(th))
o=ln((-104,44),(112,44),'#8a8178',2.5)+ln((-56,90),(-56,-98),'#8a8178',2.5)
o+=f'<circle cx="{C[0]}" cy="{C[1]}" r="{R}" fill="#fde0c2" fill-opacity=".55" stroke="{CC}" stroke-width="4.5"/>'
o+=ln((-56,44),(112,44),'#8a8178',2.5)+ln((-56,70),(-56,-66),'#8a8178',2.5)
o+=ln((T[0]-v[0]*52,T[1]-v[1]*52),(T[0]+v[0]*78,T[1]+v[1]*78),CA,4.5)+ln(C,T,CB,3.5)
u=((C[0]-T[0])/R*11,(C[1]-T[1])/R*11);w=(v[0]*11,v[1]*11)
o+=ln((T[0]+u[0],T[1]+u[1]),(T[0]+u[0]+w[0],T[1]+u[1]+w[1]),KOY,2)+ln((T[0]+u[0]+w[0],T[1]+u[1]+w[1]),(T[0]+w[0],T[1]+w[1]),KOY,2)
o+=f'<circle cx="{C[0]}" cy="{C[1]}" r="5" fill="{CC}"/><circle cx="{T[0]:.1f}" cy="{T[1]:.1f}" r="5" fill="{KOY}"/>'
o+=tx(C[0]-15,C[1]-10,'M',CC,16,'Serif')+tx((C[0]+T[0])/2+12,(C[1]+T[1])/2+6,'r',CB,16,'Serif')+tx(T[0]+11,T[1]-12,'T',KOY,16,'Serif')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-108 -102 228 196" width="420" height="300" font-family="R">{o}</svg>')
kayit={"ad":AD,"etiket":"AYT Geometri","baslik":"Çemberin Analitiği","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"(<i>x</i> − <i>a</i>)² + (<i>y</i> − <i>b</i>)² = <i>r</i>²","tema":"turuncu"}
j=KOK+'kaynak/gorsel/konular.json'
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- yerel önizleme (telefon genişliği) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #c9a;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#855;font-size:13px">PDF görüntüleyici: \1</div>',P_)
os.makedirs('/tmp/blog',exist_ok=True)
open('/tmp/blog/onizleme.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    pg.goto('file:///tmp/blog/onizleme.html');pg.wait_for_load_state('load')
    pg.screenshot(path=f'/tmp/blog/onizleme.png',full_page=True)
    print(pg.evaluate('document.documentElement.scrollWidth'));b.close()
