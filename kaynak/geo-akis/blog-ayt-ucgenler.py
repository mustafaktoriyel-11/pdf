"""AYT Üçgenler: blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-ayt-ucgenler.py ; python3 araclar/gorsel.py ayt-ucgenler
Onaylı özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='ayt-ucgenler'
BASLIK='AYT Üçgenler: Kosinüs, Sinüs ve Çevrel Çember, 30 Soru'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('if G.hata:')],g)
OZ=g
globals().update({k:v for k,v in OZ.items() if not k.startswith('__') and k not in('g','AD','BASLIK','KOK')})

# ---------- 3 yeni örnek şekli (yalnız verilenler çizilir) ----------
# 1: ikizkenar üçgende iç uzunluk (AD² = 49 − 3·5)
A,B,C=ucgen(8,7,7);P=(3,0);yakin(dist(A,P),S(34))
q=G([A,B,C],250,170).poly([A,B,C]).ln(A,P,MAV,2.2);koseler(q,A,B,C).ad(P,'D',0,11)
q.kn(B,A,'7',7).kn(A,C,'7',7).kn(B,P,'3',-8).kn(P,C,'5',-8).kn(P,A,'x',5,MAV,t=.45);e1=q.svg()
# 2: dik açının açıortayı
A,B,C=(0,0),(0,4),(12,0);P=kes(A,(1,1),B,C);yakin(dist(A,P),3*S(2));yakin(aci(A,B,P),45)
q=G([A,B,C],270,110).poly([A,B,C]).ln(A,P,MAV,2.2).dik(A,B,C,8)
q.ad(A,'A',-10,7).ad(B,'B',-8,-7).ad(C,'C',11,4).ad(P,'D',5,-11)
q.kn(A,B,'4',8).kn(A,C,'12',-9).kn(A,P,'x',6,MAV,t=.55);e2=q.svg()
# 3: kenarortay ile kesen doğru parçası
A,B,C=(3.4,7),(0,0),(11,0);Q=(5.5,0);E=ara(A,C,2/3);P=kes(A,Q,B,E);yakin(dist(B,P)/dist(P,E),3/2)
q=G([A,B,C],260,160).poly([A,B,C]).ln(A,Q,MAV,2).ln(B,E,TUR,2);koseler(q,A,B,C).ad(Q,'D',0,11).ad(E,'E',11,-5).nk(P).oto(P,'P')
q.cent(B,Q).cent(Q,C).kn(A,E,'2k',8).kn(E,C,'k',8);e3=q.svg()
assert not G.hata,G.hata

SEK=[('1',OZ['f1'],'ABC üçgeninde AD parçası: D noktasındaki iki açı bütünler'),
('2',OZ['f2'],'ABC üçgeni ve çevrel çemberi: a kenarı, A açısı ve R yarıçapı'),
('3',OZ['f3'],'İç teğet çember ve köşelerden çıkan eşit teğet parçaları x, y, z'),
('4',OZ['f4'],'ABC üçgeninde iç teğet çember yarıçapı r ve çevrel çember yarıçapı R'),
('5',OZ['f5'],'A açısının açıortayı AD ve iki eş yarım açı'),
('6',OZ['f6'],'Yüksekliklerin kesiştiği H noktası ve BHC açısı'),
('7',OZ['f7'],'AD ile BE doğru parçalarının P noktasında kesişmesi ve ABE, DBE alanları'),
('ornek-1',e1,'Kenarları 7, 7 ve 8 olan üçgende A köşesinden D noktasına çizilen parça'),
('ornek-2',e2,'Dik kenarları 4 ve 12 olan üçgende dik açının açıortayı'),
('ornek-3',e3,'AD kenarortayı ile BE doğru parçasının P noktasında kesişmesi')]
olc_={}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(device_scale_factor=3)
    for a,s_,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block;margin:auto}}</style><div id="k" style="display:inline-block;padding:12px 16px;background:#fff">{s_}</div></body>')
        el=pg.query_selector('#k');bb=el.bounding_box();olc_[a]=(round(bb['width']),round(bb['height']));el.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc_[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*(1.35 if w<400 else 1.6))}px;height:auto;border-radius:12px" /></p>'
OZU,TESTU=f'https://pdf.mustafaktoriyel.com/k/{AD}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{AD}-yeni-nesil-test/'
W='https://www.mustafaktoriyel.com'
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n{sek(f"ornek-{n}")}\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
Y_=f"""<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="AYT üçgenler konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>AYT üçgen sorusunda şekle üçgen üçgen bak: ortak kenar, ortak açı ya da ortak alan çözümü açar. Bu sayfada şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Kosinüs teoremiyle iç uzunluk</h2>
{sek('1')}
<p>D'deki iki açı bütünlerdir, bu yüzden <strong>cos(180° − θ) = −cos θ</strong> olur. İki küçük üçgende kosinüs teoremini yaz, ortak kenar x iki denklemi bağlar.</p>

<h2>Sinüs teoremi ve çevrel çember</h2>
{sek('2')}
<p><strong>a / sin A = b / sin B = c / sin C = 2R</strong>. Aynı kirişi aynı yaydan gören açılar eşittir.</p>

<h2>İç teğet çember</h2>
{sek('3')}
<p>u yarı çevre ise <strong>x = u − a, y = u − b, z = u − c</strong> ve <strong>Alan = u · r</strong>.</p>

<h2>Alandan r, R ve yükseklik</h2>
{sek('4')}
<p><strong>Alan = √(u(u−a)(u−b)(u−c)) = u · r = abc / 4R = a · h<sub>a</sub> / 2</strong>. Üç kenar verildiyse önce Heron ile alanı bul.</p>

<h2>Açıortay uzunluğu</h2>
{sek('5')}
<p>m(BAC) = 2α ve |AD| = n ise iki küçük alanın toplamı büyük alana eşittir: <strong>n = 2bc · cos α / (b + c)</strong>.</p>

<h2>Yükseklikler ve diklik merkezi</h2>
{sek('6')}
<p>Dar açılı üçgende <strong>m(BHC) = 180° − m(A)</strong>. Her üçgende <strong>a · h<sub>a</sub> = b · h<sub>b</sub> = c · h<sub>c</sub></strong>.</p>

<h2>Kesişen doğrularda alan oranı</h2>
{sek('7')}
<p>BE ortak tabandır: <strong>|AP| / |PD| = Alan(ABE) / Alan(DBE)</strong>.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li><strong>cos 120° = −½</strong>, işareti unutma.</li>
<li>a / sin A yarıçapı değil <strong>çapı (2R)</strong> verir.</li>
<li>Alan = u · r formülünde u çevre değil <strong>yarı çevredir</strong>.</li>
<li>Açıortay karşı kenarın her zaman ortasına inmez.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"|AB| = |AC| = 7, |BD| = 3 ve |DC| = 5 ise |AD| = x kaçtır?","cos(ADB) + cos(ADC) = 0 olur: (x² − 40) / 6x + (x² − 24) / 10x = 0. Buradan x² = 34.","√34")}
{ex(2,"A açısı 90°, |AB| = 4 ve |AC| = 12. [AD] açıortay ise |AD| = x kaçtır?","Alanları topla: ½ · 4 · 12 = ½ · 4x · sin 45° + ½ · 12x · sin 45°. Buradan 24 = 4√2 · x.","3√2")}
{ex(3,"[AD] kenarortay ve |AE| = 2|EC| ise |BP| / |PE| kaçtır?","Alan(ABC) = 6S olsun. Alan(ABD) = 3S ve Alan(AED) = 2S olur. |BP| / |PE| = Alan(ABD) / Alan(AED).","3/2")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda önce şekle bak, sonra formülü kendin yaz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Kosinüs teoremi mi, sinüs teoremi mi?</h3>
<p>İki kenar ve aradaki açı ya da üç kenar varsa kosinüs; bir kenar ile karşısındaki açı biliniyorsa sinüs teoremi işe yarar.</p>

<h3>Çevrel çemberin merkezi her zaman üçgenin içinde mi?</h3>
<p>Hayır. Dar açılı üçgende içinde, dik üçgende hipotenüsün ortasında, geniş açılı üçgende dışındadır.</p>

<!-- mf-ilgili -->
<h2>Üçgenler öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/10/trigonometri-konu-ozeti-90-yeni-nesil.html">Trigonometri</a>: sinüs ve kosinüs teoremleri</li>
<li><a href="{W}/2026/12/ozel-ucgenler-konu-ozeti-30-yeni-nesil.html">Özel Üçgenler</a>: 30°, 45°, 60° kenar oranları</li>
<li><a href="{W}/2026/12/ucgende-alan-konu-ozeti-30-soru.html">Üçgende Alan</a>: ortak yükseklik ve alan oranı</li>
<li><a href="{W}/2026/12/acortay-konu-ozeti-30-yeni-nesil-soru.html">Açıortay</a>: kenar oranı ve iç teğet çember</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y_)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Üçgenler","Geometri","AYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: üçgen, çevrel ve iç teğet çember ----------
A,B,C=ucgen(10,8.6,7.6);O,R=dism(A,B,C);I,r=icm(A,B,C);u_=88/R
m=lambda p:((p[0]-O[0])*u_,-(p[1]-O[1])*u_)
a_,b_,c_=m(A),m(B),m(C);i_=m(I);d_=m(ayak(I,B,C));o_=(0,0)
o=cok([a_,b_,c_],'#fde0c2',CC,4.5)+f'<circle cx="0" cy="0" r="88" fill="none" stroke="{CA}" stroke-width="3.5"/>'
o+=f'<circle cx="{i_[0]:.1f}" cy="{i_[1]:.1f}" r="{r*u_:.1f}" fill="#dff3e8" stroke="{CB}" stroke-width="3.5"/>'
o+=ln(i_,d_,CB,2.5,'5 5')+ln(o_,c_,CA,2.5,'5 5')
o+=f'<circle cx="0" cy="0" r="4" fill="{CA}"/><circle cx="{i_[0]:.1f}" cy="{i_[1]:.1f}" r="4" fill="{CB}"/>'
o+=tx((o_[0]+c_[0])/2+2,(o_[1]+c_[1])/2-11,'R',CA,16,'Serif')+tx(i_[0]-10,(i_[1]+d_[1])/2,'r',CB,16,'Serif')
for p,s_ in((a_,'A'),(b_,'B'),(c_,'C')):o+=tx(p[0]*1.17,p[1]*1.17,s_,KOY,16,'Serif')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-122 -112 244 216" width="420" height="330" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"AYT Geometri","baslik":"Üçgenler","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>a</i> / sin <i>A</i> = 2<i>R</i>","tema":"turuncu"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y_).split()),'sözcük',olc_)

# ---------- yerel önizleme (telefon genişliği 400 px; kapak için gorsel.py'den sonra yeniden çalıştır) ----------
P_=Y_.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #c9a;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#855;font-size:13px">PDF görüntüleyici: \1</div>',P_)
os.makedirs('/tmp/blog',exist_ok=True)
open('/tmp/blog/blog.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':400,'height':850},device_scale_factor=1.5)
    pg.goto('file:///tmp/blog/blog.html');pg.wait_for_load_state('load')
    pg.screenshot(path=f'/tmp/blog/{AD}.png',full_page=True)
    print('genişlik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
