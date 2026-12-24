"""Hız ve Hareket Problemleri: blog şekilleri, yazı html'i, is json'u ve kapak çizimi (yeşil tema).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-hiz-ve-hareket.py ; python3 araclar/gorsel.py tyt-hiz-ve-hareket-problemleri
Şekil yardımcılarını onaylı özetin uret.py'sinden okur; özet dosyalarını yazmaz."""
import os,json,re
from fractions import Fraction as F
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='tyt-hiz-ve-hareket-problemleri'
BASLIK='Hız ve Hareket Problemleri: Yetişme, Ortalama Hız, Pist, Tren'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('# ---------- kutular')],g)
yazi,cizgi,ok,nokta,olcu,pist=(g[a] for a in ('yazi','cizgi','ok','nokta','olcu','pist'))
KOYU,YESIL,TURUNCU=g['KOYU'],g['YESIL'],g['TURUNCU']
def svg(x,w,h,o):return f'<svg viewBox="{x} 0 {w} {h}" width="{w}" height="{h}">{o}</svg>'

# ---------- şekiller (telefonda okunacak darlıkta) ----------
o=cizgi(30,50,370,50)+nokta(30,50,YESIL)+nokta(370,50,TURUNCU)+cizgi(224,41,224,59)
o+=ok(30,29,62,YESIL)+ok(370,29,-48,TURUNCU)+yazi(112,34,'v₁',17,YESIL)+yazi(292,34,'v₂',17,TURUNCU)+yazi(224,28,'karşılaşma')
s1=svg(0,400,101,o+olcu(30,370,70,'aradaki yol = (v₁ + v₂) · t'))
o=cizgi(30,62,370,62)+nokta(30,62,YESIL)+nokta(170,62,TURUNCU)+cizgi(340,52,340,72)
o+=ok(30,38,76,YESIL)+ok(170,38,44,TURUNCU)+yazi(70,19,'hızlı: v₁',15,YESIL)+yazi(205,19,'yavaş: v₂',15,TURUNCU)+yazi(340,38,'yetişme')
s2=svg(0,400,95,o+olcu(30,170,82,'aradaki fark'))
s2=s2.replace('height="95"','height="116"').replace('0 0 400 95','0 0 400 116')
def dar_pist(a):
    return pist(a).replace('viewBox="0 0 260 196" width="260"','viewBox="30 0 200 196" width="200"').replace('font-size="16"','font-size="14"')
s3=f'<div style="display:flex;gap:4px">{dar_pist(False)}{dar_pist(True)}</div>'
o=cizgi(15,62,385,62)+f'<rect x="100" y="63" width="200" height="10" fill="#8fd0ae"/>'
o+=f'<rect x="20" y="32" width="80" height="24" rx="6" fill="{YESIL}"/><rect x="300" y="32" width="80" height="24" rx="6" fill="#fff" stroke="{KOYU}" stroke-width="1.6" stroke-dasharray="5 4"/>'
o+=yazi(60,20,'ilk an')+yazi(340,20,'son an')+yazi(200,50,'köprü')
s4=svg(0,400,120,o+olcu(100,380,88,'yol = köprü boyu + tren boyu'))

SEK=[('1',s1,'Aralarındaki yolu v1 ve v2 hızlarıyla birbirine doğru kapatan iki hareketli'),
('2',s2,'Aynı yönde giden hızlı hareketlinin aradaki farkı kapatıp yavaş olana yetişmesi'),
('3',s3,'Dairesel pistte zıt yönde ve aynı yönde ilk buluşma süreleri'),
('4',s4,'Köprüyü tamamen geçen trenin köprü boyu ile tren boyunun toplamı kadar yol alması')]
olc={}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(device_scale_factor=3)
    for a,s_,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:10px 8px;background:#fff">{s_}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*1.35)}px;height:auto;border-radius:12px" /></p>'

def tablo(bas,sat):
    h='border:1px solid #c3e4d3;padding:6px 8px;text-align:center'
    return ('<table style="border-collapse:collapse;margin:12px auto;width:100%;max-width:560px"><tr>'+''.join(f'<th style="{h};background:#dcf1e6;color:#0f5c3a">{x}</th>' for x in bas)+'</tr>'
        +''.join('<tr>'+''.join(f'<td style="{h}">{x}</td>' for x in s)+'</tr>' for s in sat)+'</table>')

# ---------- örnek denetimleri (özet ve testtekinden farklı sayılar) ----------
assert F(390,72+58)==3 and 72*3==216
assert F(2*30*70,30+70)==42 and F(210,30)+F(210,70)==10 and F(420,10)==42
assert F(72*10,36)==20 and F(120+480,20)==30
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'

OZU,W=f'https://pdf.mustafaktoriyel.com/k/{AD}-konu-ozeti/','https://www.mustafaktoriyel.com'
Y=f'''<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="Hız ve hareket problemleri konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Hız sorusunda ilk iş birimleri eşitlemek, sonra yolu bir çizgiyle göstermektir. Kim nereden, ne zaman, hangi yöne çıkıyor? Bunu yazdığında geriye çoğu zaman tek bir denklem kalır. Aşağıda konu özeti PDF'ini, 30 soruluk yeni nesil testi, kısa anlatımı ve çözümlü örnekleri bulacaksın.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Yol, hız, zaman</h2>
<p>Temel bağıntı <strong>x = v · t</strong> olur: x yol, v hız, t süredir. İkisini biliyorsan üçüncüsünü bulursun. Hız km/sa ise yolu km, süreyi saat olarak yazmalısın.</p>
{tablo(['Çevirme','İşlem','Örnek'],[['km/sa → m/sn','3,6’ya böl','54 km/sa = 15 m/sn'],['m/sn → km/sa','3,6 ile çarp','10 m/sn = 36 km/sa'],['dakika → saat','60’a böl','90 dk = 1,5 sa']])}
<p>2 saat 30 dakikayı 2,30 saat diye yazma; doğrusu <strong>2,5 saattir</strong>.</p>

<h2>Karşılaşma ve zıt yönde uzaklaşma</h2>
<p>İki hareketli birbirine yaklaşırken de zıt yönlere uzaklaşırken de <strong>hızlarını toplarsın</strong>. Aynı anda yola çıktılarsa aradaki yolun değişimi (v₁ + v₂) · t olur. Biri daha önce çıktıysa önce onun tek başına aldığı yolu ayır.</p>
{sek('1')}

<h2>Yetişme ve arayı açma</h2>
<p>Aynı yönde giden iki hareketlide <strong>hız farkını</strong> kullanırsın. Ara, her birim zamanda v₁ − v₂ kadar kapanır ya da açılır. Arkadaki hızlıysa yetişme süresi, aradaki farkın hız farkına bölümüdür.</p>
{sek('2')}

<h2>Aynı yol, farklı hız</h2>
<p>Yol değişmiyorsa <strong>hız ile süre ters orantılıdır</strong>. Hızlarının oranı 4 : 5 olan iki aracın aynı yoldaki süreleri 5k ve 4k olur. Erken ve geç varma sorularında k değerini süre farkından bulursun.</p>
{tablo(['Varış durumları','Süre farkı'],[['10 dk erken, diğeri tam vaktinde','10 dk'],['10 dk erken, diğeri 5 dk geç','10 + 5 = 15 dk'],['10 dk geç, diğeri 5 dk geç','10 − 5 = 5 dk']])}

<h2>Ortalama hız</h2>
<p>Ortalama hız, <strong>toplam yolun toplam süreye</strong> bölümüdür. Mola verildiyse o süre de toplama girer. Hızları doğrudan toplayıp ikiye bölmek yalnız süreler eşitken doğru sonuç verir.</p>
{tablo(['İki hız için durum','Ortalama hız'],[['Süreler eşit','(v₁ + v₂) / 2'],['Yollar eşit','2 · v₁ · v₂ / (v₁ + v₂)']])}

<h2>Dairesel pist</h2>
<p>Aynı noktadan aynı anda çıkanlar zıt yönlere gidiyorsa ilk buluşmaya kadar ikisi <strong>toplam bir tur</strong> atar. Aynı yöne gidiyorlarsa hızlı olan, yavaşa yetiştiğinde <strong>bir tur fazla</strong> atmış olur.</p>
{sek('3')}

<h2>Tren, tünel ve akıntı</h2>
<p>Köprüyü ya da tüneli <strong>tamamen</strong> geçen tren, yapının boyuna kendi boyunu eklediğin kadar yol alır. Bir direğin yanından geçerken yalnız kendi boyu kadar ilerler.</p>
{sek('4')}
<p>Akıntı yönünde giden teknenin hızı <strong>v + a</strong>, akıntıya karşı giden teknenin hızı <strong>v − a</strong> olur. Burada v durgun sudaki hız, a akıntı hızıdır.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>km/sa cinsinden hızı saniyeyle çarpma; önce <strong>m/sn'ye çevir</strong>.</li>
<li>Farklı saatte yola çıkanlarda <strong>önce çıkanın aldığı yolu</strong> hesaba kat.</li>
<li>Karşılaşma noktasını yolun ortası sanma; hızlı olan daha çok yol alır.</li>
<li>Gidiş ve dönüş yolu eşitse ortalama hız, iki hızın tam ortası değildir.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Aralarında 390 km olan iki araç aynı anda 72 km/sa ve 58 km/sa hızla birbirine doğru yola çıkıyor. Karşılaştıklarında hızlı olan kaç km yol almıştır?","Hızlar toplanır: 390 : (72 + 58) = 3 saat. Hızlı aracın yolu 72 · 3 = 216.","216 km")}
{ex(2,"Bir bisikletli tepeye 30 km/sa hızla çıkıp aynı yoldan 70 km/sa hızla iniyor. Bütün yolculuktaki ortalama hızı kaç km/sa olur?","Yollar eşit: 2 · 30 · 70 / (30 + 70) = 4200 / 100 = 42.","42 km/sa")}
{ex(3,"Uzunluğu 120 m olan bir tren 72 km/sa hızla 480 m'lik bir tüneli kaç saniyede tamamen geçer?","72 : 3,6 = 20 m/sn. Alınan yol 480 + 120 = 600 m, süre 600 : 20 = 30.","30 saniye")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutunun kuralını oku, örneklerin çözümünü kapatıp kendin çöz.</li>
<li>Yukarıdaki üç örneği de kâğıtta yol çizgisi çizerek tekrar çöz.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" satırlarına dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>km/sa neden 3,6'ya bölünerek m/sn olur?</h3>
<p>1 km 1000 metre, 1 saat 3600 saniyedir. 1000 / 3600 = 1 / 3,6 olduğu için sayıyı 3,6'ya bölersin.</p>

<h3>Hızlar ne zaman toplanır, ne zaman çıkarılır?</h3>
<p>Zıt yönlerde (yaklaşma ya da uzaklaşma) toplanır, aynı yönde çıkarılır.</p>

<h3>Ortalama hız iki hızın ortalaması mıdır?</h3>
<p>Yalnız iki hızla eşit süre gidildiyse öyledir. Diğer durumlarda toplam yolu toplam süreye bölmelisin.</p>

<!-- mf-ilgili -->
<h2>Hız ve Hareket Problemleri öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/11/oran-orant-konu-ozeti-30-yeni-nesil-soru.html">Oran Orantı</a>: ters orantı ve süre oranları</li>
<li><a href="{W}/2026/11/denklem-cozme-konu-ozeti-ve-30-yeni.html">Denklem Çözme</a>: yol denklemini kurup çözmek</li>
<li><a href="{W}/2026/11/rasyonel-saylar-konu-ozeti-30-yeni.html">Rasyonel Sayılar</a>: kesirli süre ve hız işlemleri</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
'''
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Hız ve Hareket Problemleri","Problemler","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: aynı yolda karşılıklı gelen iki araç ----------
def arac(x,renk,yon):
    return (f'<rect x="{x}" y="96" width="92" height="30" rx="9" fill="{renk}"/><path d="M{x+22} 96l12 -20h30l14 20z" fill="{renk}"/>'
        +''.join(f'<circle cx="{x+d}" cy="128" r="11" fill="{KOYU}" stroke="#F8FDFA" stroke-width="3"/>' for d in (22,70))
        +ok(x+(8 if yon>0 else 84),52,62*yon,renk))
o=arac(14,YESIL,1)+arac(314,TURUNCU,-1)+cizgi(10,142,410,142,KOYU,5)+f'<path d="M210 60V142" stroke="{KOYU}" stroke-width="2.5" stroke-dasharray="7 6"/>'
o+=yazi(60,34,'v₁',26,YESIL)+yazi(360,34,'v₂',26,TURUNCU)+cizgi(14,166,406,166,KOYU,1.6)+cizgi(14,159,14,173,KOYU,1.6)+cizgi(406,159,406,173,KOYU,1.6)+yazi(210,201,'(v₁ + v₂) · t',24)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 420 212" width="420" height="212">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Matematik","baslik":"Hız ve Hareket","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>x</i> = <i>v</i> · <i>t</i>","tema":"yesil"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(BASLIK),len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- yerel önizleme (telefon genişliği) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #8cc4a8;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#2f6b4f;font-size:13px">PDF görüntüleyici: \1</div>',P_)
os.makedirs('/tmp/onizleme-hiz',exist_ok=True)
open('/tmp/onizleme-hiz/blog.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    pg.goto('file:///tmp/onizleme-hiz/blog.html');pg.wait_for_load_state('load')
    if os.path.exists(KOK+f'gorsel/{AD}.jpg'):pg.screenshot(path='/tmp/blog-onizleme.png',full_page=True)
    print(pg.evaluate('document.documentElement.scrollWidth'));b.close()
