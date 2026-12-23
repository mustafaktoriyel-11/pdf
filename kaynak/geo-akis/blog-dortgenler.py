"""Dörtgenler: blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-dortgenler.py ; python3 araclar/gorsel.py tyt-dortgenler
Onaylı özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='tyt-dortgenler'
BASLIK='Dörtgenler: Yamuk, Paralelkenar, Eşkenar Dörtgen ve 30 Soru'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('H=ozet_sayfa(')],g)
from sekil import *
OZ=g
globals().update({k:v for k,v in OZ.items() if not k.startswith('__') and k not in('g','AD','BASLIK','KOK')})

# ---------- 3 yeni örnek şekli ----------
# 1: paralelkenarda m(A)=3x+10, m(B)=x+30
x_=35;assert (3*x_+10)+(x_+30)==180
h=110;P=pk(190,-h/math.tan(math.radians(65)),h);A,B,C_,E=P
assert abs(aciz(A,B,E)-(3*x_+10))<1e-6 and abs(aciz(B,A,C_)-(x_+30))<1e-6
o=cok(P)+arc(A,B,E,20,CC)+arc(B,C_,A,24,CB)+tx(A[0]+46,A[1]-42,'(3x + 10)°',CC,12)+tx(B[0]-66,B[1]-42,'(x + 30)°',CB,12)+kose(P,'ABCD',11)
b1=kutuk(270,P,o,22,22)
# 2: eşkenar dörtgen, alan 96, |AC|=12
u=11;P=del_(8*u,6*u,6*u);A,B,C_,E=P
assert abs(dist(A,B)-10*u)<1e-6 and 12*16/2==96
o=cok(P)+ln(A,C_,CA,1.8)+ln(B,E,GR,1.2,'5 3')+da((0,0),E,A,8)+tx(13,26,'12',CA,13)+dis(A,B,'x',(0,0),13,CC,15)+kose(P,'ABCD',11)
for a_,b_ in((A,B),(B,C_),(C_,E),(E,A)):o+=tik(a_,b_)
b2=kutuk(250,P,o,22,22)
# 3: yamuk, |AB|=16, h=6, alan 72
u=12;P=K(yam(8,16,6,3),u);A,B,C_,E=P
assert (16+8)*6/2==72
o=cok(P)+par(E,C_,.5)+par(A,B,.5)+ln(E,(3*u,0),GR,1.3,'5 3')+da((3*u,0),B,E,8)+tx(3*u+11,-3*u,'6',KOY,13)+tx(7*u,-6*u-13,'x',CC,15)+tx(8*u,13,'16',KOY,13)+kose(P,'ABCD',11)
b3=kutuk(250,P,o,24,22)

SEK=[('1',OZ['f1'],'Köşegenleri dik kesişen, kenarları a, b, c, d ve köşegenleri e, f olan dörtgen'),
('2',OZ['f2'],'Yamukta orta taban m ve yükseklik h'),
('3',OZ['f3'],'Köşegenleriyle dört üçgene ayrılan yamukta S1, S2 ve eşit S alanları'),
('4',OZ['f4'],'Paralelkenarda eşit kenarlar, eşit açılar ve birbirini ortalayan köşegenler'),
('5',OZ['f5'],'Paralelkenarın içindeki P noktasıyla oluşan S1, S2, S3 ve S4 üçgenleri'),
('6',OZ['f6'],'Dik köşegenli eşkenar dörtgen ve deltoid'),
('7',OZ['f7'],'Dikdörtgenin içindeki P noktasının köşelere uzaklıkları ve a kenarlı karenin köşegeni'),
('ornek-1',b1,'A açısı 3x + 10, B açısı x + 30 derece olan ABCD paralelkenarı'),
('ornek-2',b2,'AC köşegeni 12 olan ABCD eşkenar dörtgeninde x kenarı'),
('ornek-3',b3,'Alt tabanı 16, yüksekliği 6, üst tabanı x olan ABCD yamuğu')]
olc={}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(device_scale_factor=3)
    for a,s_,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:12px 16px;background:#fff">{s_}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*(1.35 if w<400 else 1.6))}px;height:auto;border-radius:12px" /></p>'
O,Te=f'https://pdf.mustafaktoriyel.com/k/{AD}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{AD}-yeni-nesil-test/'
W='https://www.mustafaktoriyel.com'
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n{sek(f"ornek-{n}")}\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
Y=f'''<p style="text-align:center"><a href="{O}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="Dörtgenler konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Dörtgen sorusunda işe iki hamleyle başla: köşegeni çiz ya da dikmeyi indir. Bu sayfada şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var. Anlatılanlar dışbükey dörtgenler içindir.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Dörtgende açı ve köşegen</h2>
{sek('1')}
<p>İç açılar toplamı <strong>360°</strong> olur. Köşegenler <strong>dik kesişiyorsa</strong> a² + c² = b² + d² eşitliği sağlanır ve alan <strong>e · f / 2</strong> ile bulunur.</p>

<h2>Yamuk</h2>
{sek('2')}
<p>Orta taban <strong>m = (a + c) / 2</strong>, alan <strong>(a + c) · h / 2</strong> olur. İkizkenar yamukta iki dikme indirince uçlarda <strong>(c − a) / 2</strong> uzunluğunda parçalar kalır.</p>

<h2>Yamukta köşegenler</h2>
{sek('3')}
<p>Üst ve alt üçgen benzerdir: <strong>OC / OA = a / c</strong>. Yan üçgenlerin alanları eşittir ve <strong>S² = S₁ · S₂</strong> olur.</p>

<h2>Paralelkenar</h2>
{sek('4')}
<p>Karşılıklı kenarlar ve açılar eşit, komşu açıların toplamı <strong>180°</strong> olur. Köşegenler birbirini ortalar. Bir açıortay çizilirse <strong>ikizkenar üçgen</strong> oluşur.</p>

<h2>Paralelkenarda alan</h2>
{sek('5')}
<p>Alan <strong>taban · yükseklik</strong> ile bulunur. İçteki bir noktadan köşelere çizgi çekilirse <strong>S₁ + S₃ = S₂ + S₄</strong> olur; her toplam alanın yarısıdır. İki köşegen ise <strong>dört eşit alan</strong> oluşturur.</p>

<h2>Eşkenar dörtgen ve deltoid</h2>
{sek('6')}
<p>İkisinde de köşegenler diktir ve alan <strong>e · f / 2</strong> olur. Eşkenar dörtgende iki köşegen de ortalanır; deltoidde <strong>yalnız biri</strong> ortalanır.</p>

<h2>Dikdörtgen ve kare</h2>
{sek('7')}
<p>Köşegenler eşit uzunluktadır. İçteki bir P noktası için <strong>PA² + PC² = PB² + PD²</strong> yazılır. Kenarı a olan karenin köşegeni <strong>a√2</strong> olur.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>Yamukta orta taban, tabanların farkı değil <strong>ortalamasıdır</strong>.</li>
<li>Paralelkenarda yan kenarı <strong>yükseklik sanma</strong>.</li>
<li>Eşkenar dörtgenin alanında e · f sonucunu <strong>2'ye bölmeyi</strong> unutma.</li>
<li>Deltoidde köşegenlerin <strong>ikisi birden ortalanmış olmak zorunda değildir</strong>.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"ABCD paralelkenarında m(A) = (3x + 10)° ve m(B) = (x + 30)° ise x kaçtır?","Komşu açılar bütünlerdir: (3x + 10) + (x + 30) = 180. Buradan 4x = 140, x = 35.","35")}
{ex(2,"Alanı 96 birimkare olan ABCD eşkenar dörtgeninde |AC| = 12 birimdir. Bir kenarı x kaç birimdir?","12 · |BD| / 2 = 96 olduğundan |BD| = 16. Köşegenler dik ve ortalı: dik kenarlar 6 ve 8, x = 10.","10")}
{ex(3,"[AB] // [DC] olan ABCD yamuğunda |AB| = 16, yükseklik 6 ve alan 72 birimkaredir. |DC| = x kaç birimdir?","(16 + x) · 6 / 2 = 72 olduğundan 16 + x = 24, x = 8.","8")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda önce şekle bak, sonra formülü kendin yaz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Her kare bir eşkenar dörtgen midir?</h3>
<p>Evet. Karenin dört kenarı eşittir; ek olarak açıları da 90°'dir.</p>

<h3>Köşegenleri dik olan her dörtgen deltoid midir?</h3>
<p>Hayır. Deltoidde ayrıca ikişer komşu kenar eşit olmalıdır.</p>

<h3>Paralelkenarda köşegenler eşit midir?</h3>
<p>Genel olarak hayır. Eşit olmaları durumunda paralelkenar bir dikdörtgendir.</p>

<!-- mf-ilgili -->
<h2>Dörtgenler öncesinde ve sonrasında ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/12/cokgenler-kosegen-sayisi-ic-ve-dis.html">Çokgenler</a>: bir önceki konu, iç açılar toplamı</li>
<li><a href="{W}/2026/12/ucgende-benzerlik-konu-ozeti-30-yeni.html">Üçgende Benzerlik</a>: yamukta köşegen oranları</li>
<li><a href="{W}/2026/12/ucgende-alan-konu-ozeti-30-soru.html">Üçgende Alan</a>: alan paylaşımı buradan gelir</li>
<li><a href="{W}/2026/12/ozel-ucgenler-konu-ozeti-30-yeni-nesil.html">Özel Üçgenler</a>: dikmeyle oluşan dik üçgenler</li>
</ul>
<p><strong>Sıradaki konu:</strong> Çember ve Daire.</p>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
'''
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Dörtgenler","Geometri","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: yamuk köşegenleriyle dört alan ----------
P=K(yam(105,210,135,42),1);A,B,C_,E=P;O=kos(P);o=''
for t,r,s_,k in(([E,O,C_],'#FFE3C7','S₁',CC),([A,O,B],'#E3ECFF','S₂',CA),([A,O,E],'#DEF3E7','S',CB),([B,O,C_],'#DEF3E7','S',CB)):
    o+=cok(t,r,'none',0)
for t,s_,k in(([E,O,C_],'S₁',CC),([A,O,B],'S₂',CA),([A,O,E],'S',CB),([B,O,C_],'S',CB)):
    m=cen(t);o+=tx(m[0],m[1],s_,k,23)
o+=cok(P,'none',KOY,6)+ln(A,C_,KOY,3.5)+ln(B,E,KOY,3.5)+f'<circle cx="{O[0]:.1f}" cy="{O[1]:.1f}" r="6" fill="{KOY}"/>'
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-16 -151 242 167" width="420" height="300" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Geometri","baslik":"Dörtgenler","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>S</i>² = <i>S</i>₁ · <i>S</i>₂","tema":"turuncu"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- yerel önizleme (telefon genişliği) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #c9a;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#855;font-size:13px">PDF görüntüleyici: \1</div>',P_)
os.makedirs('/home/claude/onizleme/blog',exist_ok=True)
open('/home/claude/onizleme/blog/blog.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    pg.goto('file:///home/claude/onizleme/blog/blog.html');pg.wait_for_load_state('load')
    pg.screenshot(path='/home/claude/onizleme/blog/blog.png',full_page=True)
    print(pg.evaluate('document.documentElement.scrollWidth'));b.close()
