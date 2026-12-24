"""TYT Grafik Problemleri: blog şekilleri, yazı html'i, is json'u, kapak çizimi ve yerel önizleme (yeşil tema).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-grafik-problemleri.py ; python3 araclar/gorsel.py grafik-problemleri
Çizim işlevlerini özetin uret.py'sinden okur; özet dosyalarını yeniden yazmaz."""
import os,json,re,math
from fractions import Fraction as F
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='grafik-problemleri'
PDFID='tyt-grafik-problemleri'
BASLIK='Grafik Problemleri: Sütun, Çizgi ve Daire Grafiği Nasıl Okunur?'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{PDFID}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
OZ={'__file__':oz};exec(src[:src.index('ust_yazi=')],OZ)
KOYU,ANA,ACIK,SOLUK=(OZ[k] for k in ('KOYU','ANA','ACIK','SOLUK'))
Eksen,yazi,kare,svg,daire,dogrusal=(OZ[k] for k in ('Eksen','yazi','kare','svg','daire','dogrusal'))

# ---------- şekiller (hepsi veriden hesaplanır) ----------
W_=360
cicek=[('Gül',60),('Lale',30),('Papatya',50),('Karanfil',20)]
e=Eksen(W_,230,70,10,'Satılan çiçek sayısı');e.sutun(cicek,46);S1=svg(W_,230,e.g)

pist=[('Kasım',200),('Aralık',250),('Ocak',400),('Şubat',300),('Mart',150)]
e=Eksen(W_,248,450,50,'Ziyaretçi sayısı')
p=[]
for i,(a,v) in enumerate(pist):
    e.olcekte(v);p.append((e.yer(i,len(pist)),e.Y(v)));e.ad(p[-1][0],a)
e.g+=f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in p)}" fill="none" stroke="{ANA}" stroke-width="2.6"/>'
e.g+=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="{KOYU}"/>' for x,y in p)
S2=svg(W_,248,e.g)

atik=[('Kâğıt',162),('Plastik',90),('Cam',72),('Metal',36)]
S3=daire(W_,230,[(a,[n,f'{a}°']) for n,a in atik],72,boy=13)

ay=[('Nisan',30,20),('Mayıs',45,25),('Haziran',35,40),('Temmuz',65,35)]
e=Eksen(W_,262,70,5,'Tutar (bin TL)');e.cift(ay,28)
lej=''.join(kare(x,270,13,13,r)+yazi(x+19,281,m,12,hiza='start') for x,r,m in ((105,ANA,'Gelir'),(210,ACIK,'Gider')))
S4=svg(W_,290,e.g+lej)

S5=dogrusal(40,5,6,(0,10),(5,35),'Fidenin boyu (cm)','Süre (hafta)')

def panel(tepe,adim,alt,ust):
    e=Eksen(176,214,tepe,adim,'Puan',alt=alt,sol=34,sag=4)
    veri=[('A',92),('B',96)]
    for i,(a,v) in enumerate(veri):
        x=e.yer(i,2);e.g+=kare(x-19,e.Y(v),38,e.y1-e.Y(v),ANA)+yazi(x,e.Y(v)+16,str(v),12,'#fff');e.ad(x,a)
    return f'<div style="text-align:center">{svg(176,214,e.g)}<div style="font:700 12px DejaVu Sans;color:{KOYU};margin-top:4px">{ust}</div></div>'
S6=f'<div style="display:flex;gap:8px">{panel(98,2,90,"Eksen 90’dan başlıyor")}{panel(100,20,0,"Eksen 0’dan başlıyor")}</div>'

SEK=[('1',S1,'Sütun grafiği: bir çiçekçinin sattığı gül, lale, papatya ve karanfil sayıları'),
     ('2',S2,'Çizgi grafiği: bir buz pistine kasımdan marta gelen ziyaretçi sayıları'),
     ('3',S3,'Daire grafiği: toplanan atıkların kâğıt, plastik, cam ve metal dağılımı'),
     ('4',S4,'Çift sütun grafiği: bir dükkânın dört aylık gelir ve gideri'),
     ('5',S5,'Doğrusal grafik: bir fidenin boyunun haftalara göre değişimi'),
     ('6',S6,'Aynı iki puanın 90’dan ve 0’dan başlayan eksenle gösterimi')]
olc={}
from playwright.sync_api import sync_playwright
CHR="/usr/bin/google-chrome"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHR);pg=b.new_page(device_scale_factor=3)
    for a,s_,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block;margin:auto}}</style><div id="k" style="display:inline-block;padding:12px 10px;background:#fff">{s_}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*1.35)}px;height:auto;border-radius:12px" /></p>'

# ---------- metindeki hesapların denetimi ----------
c=dict(cicek);assert sum(c.values())==160 and F(c['Gül'],c['Karanfil'])==3 and F(c['Karanfil'],160)*360==45 and F(c['Gül'],160)*360==135
q=dict(pist);assert F(q['Ocak']-q['Aralık'],q['Aralık'])*100==60 and F(q['Ocak']-q['Şubat'],q['Ocak'])*100==25 and F(q['Şubat']-q['Mart'],q['Şubat'])*100==50
d=dict(atik);assert sum(d.values())==360 and [F(d[n],360)*100 for n,_ in atik]==[45,25,20,10] and F(200*360,d['Plastik'])==800 and F(800*d['Kâğıt'],360)-F(800*d['Cam'],360)==200
assert sum(u for _,u,v in ay)==175 and sum(v for _,u,v in ay)==120 and [u-v for _,u,v in ay]==[10,20,-5,30]
assert F(35-10,5)==5 and 10+12*5==70
assert 250-(70+45+80)==55

def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
TD='style="border:1px solid #c3e4d3;padding:5px 10px"'
def tablo(bas,satirlar):
    return ('<table style="border-collapse:collapse;margin:10px auto">\n<tr>'+''.join(f'<th style="border:1px solid #c3e4d3;padding:5px 10px;background:#dcf1e6;color:#0c4a2f">{h}</th>' for h in bas)+'</tr>\n'
            +''.join('<tr>'+''.join(f'<td {TD}>{h}</td>' for h in s)+'</tr>\n' for s in satirlar)+'</table>')
OZU,TESTU=f'https://pdf.mustafaktoriyel.com/k/{PDFID}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{PDFID}-yeni-nesil-test/'
W='https://www.mustafaktoriyel.com'

# ---------- mf-ilgili: yalnız liste.json'da yazısı olan konular ----------
PDFLER=json.load(open(KOK+'liste.json',encoding='utf-8'))['pdfler']
def yazi_url(pid):
    y=[p['yazi'] for p in PDFLER if p['id']==pid and p.get('yazi')];assert len(y)==1,pid
    return W+y[0]
ILGILI=''.join(f'<li><a href="{yazi_url(i+"-konu-ozeti")}">{ad}</a>: {neden}</li>\n' for i,ad,neden in (
    ('tyt-oran-oranti','Oran Orantı','daire dilimlerini açı, yüzde ve miktar arasında çevirmek için'),
    ('tyt-veri-ve-istatistik','Veri ve İstatistik','grafik türlerini ve verinin düzenlenişini tanımak için'),
    ('tyt-sayi-ve-kesir-problemleri','Sayı ve Kesir Problemleri','“kaçta kaçı” ve “kaç fazlası” cümlelerini işleme çevirmek için')))

Y=f"""<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="TYT grafik problemleri konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Grafik sorusunda hesap çoğunlukla dört işlem ve yüzdeden ibarettir; puan, grafiği yanlış okuyunca gider. Bu yazıda sütun, çizgi, daire ve doğrusal grafiklerin nasıl okunacağını örneklerle bulacaksın. TYT için konu özeti PDF'i ve 30 soruluk yeni nesil test de hemen aşağıda.</p>

<div class="mf-pdf" data-pdf="{PDFID}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{PDFID}-yeni-nesil-test"></div>

<h2>Sayılara geçmeden önce neye bakmalısın?</h2>
<p>Önce başlığı oku: grafik neyi sayıyor? Sonra eksen adına ve <strong>birime</strong> bak; eksende “bin TL” yazıyorsa 45 sayısı 45 000 TL demektir. Ardından <strong>ölçeğe</strong> bak: iki çizgi arası 1 de olabilir, 50 de. Birden fazla veri varsa renk açıklamasını da oku.</p>

<h2>Sütun grafiği problemleri</h2>
<p>Her sütunun boyu bir değeri gösterir. Sütunun tepesinden sola bakıp değeri oku. <strong>Fark</strong> için çıkar, <strong>toplam</strong> için topla, <strong>kat</strong> ve <strong>kesir</strong> soruları için böl.</p>
{sek('1')}
<p>Bu çiçekçide gül sayısı 60, karanfil sayısı 20 olduğundan güller karanfillerin <strong>3 katıdır</strong>. Toplam satış 60 + 30 + 50 + 20 = 160 eder; karanfilin bu toplam içindeki payı 20/160 = <strong>1/8</strong> olur.</p>

<h2>Çizgi grafiği ve yüzde değişim</h2>
<p>Yükselen parça artışı, alçalan parça azalışı, yatay parça ise değerin değişmediğini gösterir. Yüzde sorulduğunda değişim miktarını her zaman <strong>ilk değere</strong> böl:</p>
<p style="text-align:center"><strong>Yüzde değişim = (değişim : ilk değer) · 100</strong></p>
{sek('2')}
<p>Aralıktan ocağa ziyaretçi 250'den 400'e çıkmış; 150 / 250 = <strong>%60 artış</strong>. Ocaktan şubata 400'den 300'e inmiş; 100 / 400 = <strong>%25 azalış</strong>.</p>

<h2>Daire grafiği: açı, yüzde, miktar</h2>
<p>Dairenin tamamı <strong>360°</strong>, <strong>%100</strong> ve toplam miktardır. Bu üçü orantılıdır: %1'lik pay 3,6°, %25'lik pay 90° eder.</p>
{sek('3')}
<p>Plastik dilimi 90°, yani dairenin dörtte biridir. Plastik 200 kg ise toplanan atığın tamamı 4 · 200 = <strong>800 kg</strong> olur. Toplam ya da bir dilimin miktarı verilmeden yalnız açıya bakıp kilogram söylenemez.</p>

<h2>Grafikten grafiğe dönüştürme</h2>
<p>Aynı veri sütun, daire ya da tabloyla gösterilebilir. Sütundan daireye geçerken önce toplamı bul, sonra her değer için <strong>(miktar : toplam) · 360°</strong> hesabını yap. Yukarıdaki çiçekçinin verisinde karşılıklar şöyledir:</p>
{tablo(('Çiçek','Adet','Pay','Merkez açı'),[('Gül','60','3/8','135°'),('Lale','30','3/16','67,5°'),('Papatya','50','5/16','112,5°'),('Karanfil','20','1/8','45°')])}
<p>Açıların toplamı 360° çıkmıyorsa bir yerde hata vardır.</p>

<h2>İki veri serisi: gelir ve gider</h2>
<p>Çift sütun ya da çift çizgide her rengin neyi gösterdiğini belirle. <strong>Kâr = gelir − gider</strong> olur. Gider gelirden büyükse o dönemde zarar vardır ve toplam hesaplanırken bu tutar çıkarılır.</p>
{sek('4')}
<p>Haziranda gider 40, gelir 35 bin TL olduğu için dükkân <strong>5 bin TL zarar</strong> etmiştir. Kârın en yüksek olduğu ay, iki sütun arasındaki farkın gelir lehine en büyük olduğu temmuzdur.</p>

<h2>Doğrusal grafikler</h2>
<p>Grafik tek bir doğru parçasıysa eşit sürelerde değer aynı miktarda değişir. <strong>Birim değişimi</strong> bulmak için değer farkını süre farkına böl. Sıfırıncı andaki değer başlangıçtır ve değişime sonradan eklenir.</p>
{sek('5')}
<p>Fide dikildiğinde 10 cm, 5. haftada 35 cm'dir. Haftalık uzama (35 − 10) / 5 = <strong>5 cm</strong> bulunur. 35'i 5'e bölmek yanlış olur; çünkü fidenin ilk 10 cm'si bu haftalarda uzamamıştır.</p>

<h2>Eksik bilgiyi bulma</h2>
<p>Bir sütun silinmişse verilen toplamdan bilinenleri çıkar. Örneğin dört günde 250 bardak limonata satılmış, üç günün satışı 70, 45 ve 80 ise dördüncü gün 250 − 195 = <strong>55 bardak</strong> satılmıştır. Dairede bir dilimin açısı silinmişse bilinen açıların toplamını 360°'den çıkar.</p>

<h2>Sık tuzaklar</h2>
<p>En çok yanıltan durum, dikey eksenin sıfırdan başlamamasıdır. Aşağıdaki iki grafik aynı puanları gösterir: soldakinde B sütunu A'nın 3 katı uzunlukta görünür, oysa puanlar arasında yalnız 4 fark vardır.</p>
{sek('6')}
<ul>
<li>Eksen birimini atlama: “bin adet” yazan eksende 2,5 değeri 2500 adettir.</li>
<li>Birikimli grafikte her nokta o ana kadarki toplamdır; bir günün miktarı için önceki toplamı çıkar.</li>
<li>Toplamları farklı iki daire grafiğinde yalnız yüzdeleri karşılaştırma, önce miktarları hesapla.</li>
<li>“Yüzde kaç fazla” sorusunda böleceğin sayı, karşılaştırmanın yapıldığı değerdir.</li>
</ul>

<h2>Çözümlü örnekler</h2>
<p>Sorular yukarıdaki grafiklere aittir.</p>

{ex(1,"Buz pistine şubatta gelenlere göre martta gelen ziyaretçi sayısı yüzde kaç azalmıştır?","Şubatta 300, martta 150 kişi gelmiş. Azalış 150 kişidir; ilk değer olan 300'e bölünür: 150 / 300.","%50 azalış")}
{ex(2,"Toplanan atık 800 kg ise kâğıt, camdan kaç kg fazladır?","Açı farkı 162° − 72° = 90°. Bu, dairenin dörtte biridir: 800 / 4.","200 kg")}
{ex(3,"Dükkânın dört ayın sonundaki toplam kârı kaç TL'dir?","Toplam gelir 30 + 45 + 35 + 65 = 175, toplam gider 20 + 25 + 40 + 35 = 120 bin TL'dir. Fark 175 − 120.","55 000 TL")}
{ex(4,"Fide aynı hızla uzamayı sürdürürse 12. haftanın sonunda boyu kaç cm olur?","Başlangıç 10 cm, haftalık uzama 5 cm. 10 + 12 · 5 hesaplanır.","70 cm")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda grafiği önce soruya bakmadan oku: başlık, birim, ölçek.</li>
<li>Örneklerin çözümünü kapatıp işlemi kendin yaz.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarında hatanın okumada mı hesapta mı olduğunu ayır ve özetteki “Sık hata” bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Grafikteki değeri gözle tahmin edebilir miyim?</h3>
<p>Hayır. Değeri ölçek çizgisinden ya da üzerinde yazan sayıdan al; iki sütunun boyunu göz kararı oranlamak, eksen sıfırdan başlamıyorsa seni yanıltır.</p>

<h3>Daire grafiğinde açıyla mı yüzdeyle mi çalışmalıyım?</h3>
<p>Soru hangisini veriyorsa onunla. 90°, 180° gibi açılarda kesre geçmek (1/4, 1/2) çoğu zaman en kısa yoldur.</p>

<h3>Yüzde artış ile yüzde azalış neden aynı çıkmıyor?</h3>
<p>Çünkü böldüğün ilk değer değişiyor. 200'den 250'ye çıkış %25 artıştır; 250'den 200'e iniş ise %20 azalıştır.</p>

<!-- mf-ilgili -->
<h2>Grafik Problemleri öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
{ILGILI}</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
"""
os.makedirs(KOK+'blogger/yazilar',exist_ok=True)
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Grafik Problemleri","Problemler","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: ölçekli sütun ve daire ----------
o=''.join(f'<line x1="0" y1="{150-v*2}" x2="150" y2="{150-v*2}" stroke="#cfd8d3" stroke-width="2"/>' for v in (20,40,60))
o+=''.join(f'<rect x="{14+i*34}" y="{150-v*2}" width="24" height="{v*2}" fill="{ANA if v==60 else ACIK}" stroke="{KOYU}" stroke-width="2.5"/>' for i,(_,v) in enumerate(cicek))
o+=f'<path d="M0 12V150H152" fill="none" stroke="{KOYU}" stroke-width="3"/>'
bas=0
for (_,a),r in zip(atik,(ANA,ACIK,SOLUK,'#fff')):
    P=lambda t:(236+56*math.sin(math.radians(t)),94-56*math.cos(math.radians(t)))
    (x0,y0),(x1,y1)=P(bas),P(bas+a);bas+=a
    o+=f'<path d="M236 94L{x0:.2f} {y0:.2f}A56 56 0 0 1 {x1:.2f} {y1:.2f}Z" fill="{r}" stroke="{KOYU}" stroke-width="2.5"/>'
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-6 0 304 166" width="420" height="229" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Matematik","baslik":"Grafik Problemleri","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"%25 = 90° = 1/4","tema":"yesil"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc,len(BASLIK))

# ---------- yerel önizleme (telefon genişliği, ekran boyu parçalar) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #9c9;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#575;font-size:13px">PDF görüntüleyici: \1</div>',P_)
open('/tmp/blog-onizleme.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHR);pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    pg.goto('file:///tmp/blog-onizleme.html');pg.wait_for_load_state('load')
    pg.screenshot(path='/tmp/blog-onizleme.png',full_page=True)
    print('genislik',pg.evaluate('document.documentElement.scrollWidth'),'yukseklik',pg.evaluate('document.documentElement.scrollHeight'));b.close()
