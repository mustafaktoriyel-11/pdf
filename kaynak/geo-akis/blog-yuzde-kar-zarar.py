"""TYT Yüzde, Kâr ve Zarar Problemleri: blog şekilleri, yazı html'i, is json'u ve kapak çizimi (yeşil tema).
Kullanım (depo kökünden): python3 kaynak/geo-akis/blog-yuzde-kar-zarar.py ; python3 araclar/gorsel.py yuzde-kar-zarar
Özet ve test dosyalarına dokunmaz."""
import os,re,json
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='yuzde-kar-zarar'
PDF='tyt-yuzde-kar-ve-zarar-problemleri'
BASLIK='Yüzde, Kâr ve Zarar Problemleri: Zam, İndirim, KDV, 30 Soru'
assert len(BASLIK)<=65
KOY,YE,AC,CIZ,MET,KIR='#0f5c3a','#1b8a5a','#eef8f2','#c3e4d3','#4b6658','#d02a2a'
y=lambda a:F(a,100)

# ---------- denetimler (metindeki ve şekillerdeki sayılar) ----------
assert F(90)/y(15)==600 and F(18,45)*100==40
assert F(500-400,400)*100==25 and F(500-400,500)*100==20
assert 100*(1+y(20))==120 and 120*(1-y(20))==96
assert 100*(1+y(50))==150 and 150*(1-y(20))==120
assert F(600)/(1+y(20))==500 and F(600)/(1-y(20))==750 and 1250-1200==50 and F(50,1250)*100==4
assert F(660)/(1+y(10))==600
assert (1+y(40))*(1-y(15))==1+y(19)
alis=F(756)/((1+y(80))*(1-y(30)));assert alis==600
assert 40*30==1200 and 40*(1-y(10))==36 and 36*45==1620 and F(1620-1200,1200)*100==35

# ---------- şekiller ----------
def tx(x,yy,s,c=KOY,b=15,w=700,a='middle'):return f'<text x="{x}" y="{yy}" fill="{c}" font-size="{b}" font-weight="{w}" text-anchor="{a}">{s}</text>'
def akis(dugum,oklar,sonuc):
    o=''
    for i,(ad,d,alt) in enumerate(dugum):
        x=4+i*193
        o+=f'<rect x="{x}" y="8" width="86" height="76" rx="12" fill="{AC}" stroke="{YE}" stroke-width="2"/>'+tx(x+43,32,ad,MET,13,400)+tx(x+43,59,d,KOY,23)+tx(x+43,76,alt,MET,11,400)
        if i<len(oklar):
            u,v=oklar[i]
            o+=f'<path d="M{x+96} 47H{x+181}" stroke="{YE}" stroke-width="3"/><path d="M{x+185} 47l-11 -7v14z" fill="{YE}"/>'+tx(x+139.5,35,u,KOY,13)+tx(x+139.5,68,v,KOY,13)
    o+=f'<rect x="72" y="100" width="336" height="34" rx="17" fill="{KOY}"/>'+tx(240,122,sonuc,'#fff',15)
    return f'<svg viewBox="0 0 480 140" width="480" height="140" font-family="DejaVu Sans">{o}</svg>'
s1=akis([('Başlangıç','100',''),('Zamlı','120',''),('Son','96','')],[('%20 zam','· 1,20'),('%20 indirim','· 0,80')],'100 → 96 : toplamda %4 azalış')
s2=akis([('Alış','100x','maliyet'),('Etiket','150x',''),('Satış','120x','')],[('%50 fazlası','· 1,50'),('%20 indirim','· 0,80')],'Kâr = 120x − 100x = 20x → %20')
# fire: 10 kasalık şerit
o=tx(4,18,'Alınan: 100 kg (maliyetin tamamı ödenir)',KOY,14,700,'start')
for i in range(10):o+=f'<rect x="{4+i*47}" y="28" width="44" height="34" rx="5" fill="{AC}" stroke="{YE}" stroke-width="2"/>'+tx(26+i*47,50,'10',KOY,13)
o+=tx(4,90,'Satılan: 80 kg (gelir yalnız sağlam maldan)',KOY,14,700,'start')
for i in range(10):
    x=4+i*47;iyi=i<8
    o+=f'<rect x="{x}" y="100" width="44" height="34" rx="5" fill="{YE if iyi else "#fff5f5"}" stroke="{YE if iyi else KIR}" stroke-width="2"/>'+tx(x+22,122,'10' if iyi else '✗','#fff' if iyi else KIR,13 if iyi else 17)
o+=tx(474,154,'%20 fire',KIR,13,700,'end')
s3=f'<svg viewBox="0 0 480 162" width="480" height="162" font-family="DejaVu Sans">{o}</svg>'
SEK=[('1',s1,'100 TL’nin %20 zamla 120, ardından %20 indirimle 96 olduğunu gösteren akış şeması'),
     ('2',s2,'Alış 100x, etiket 150x, indirimli satış 120x akış şeması'),
     ('3',s3,'100 kg malın yüzde 20’si fire olunca satılacak 80 kg kaldığını gösteren şerit şeması')]
olc={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(device_scale_factor=3)
    for a,s,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:12px 14px;background:#fff">{s}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:640px;height:auto;border-radius:12px" /></p>'

def tablo(bas,sat):
    h=f'style="border:1px solid {CIZ};padding:6px 10px;background:#dcf1e6;color:{KOY}"';d=f'style="border:1px solid {CIZ};padding:6px 10px"'
    return ('<table style="border-collapse:collapse;margin:12px auto;text-align:center"><tr>'+''.join(f'<th {h}>{x}</th>' for x in bas)+'</tr>'
            +''.join('<tr>'+''.join(f'<td {d}>{x}</td>' for x in r)+'</tr>' for r in sat)+'</table>')
def ex(n,s,c,r):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s}</p>\n<p><strong>Çözüm:</strong> {c}</p>\n<p><strong>Sonuç:</strong> {r}</p>\n'

OZU,TESTU=f'https://pdf.mustafaktoriyel.com/k/{PDF}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{PDF}-yeni-nesil-test/'
W='https://www.mustafaktoriyel.com'
Y=f'''<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="Yüzde, kâr ve zarar problemleri konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Yüzde sorularında hataların çoğu işlemden değil, yüzdenin <strong>neyin üzerinden</strong> alındığını karıştırmaktan çıkar. Bir soruya başlarken önce bunu bul. Aşağıda konu özeti PDF'i, 30 soruluk yeni nesil test, kuralların kısa anlatımı ve üç çözümlü örnek var.</p>

<div class="mf-pdf" data-pdf="{PDF}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{PDF}-yeni-nesil-test"></div>

<h2>Yüzde hesabı</h2>
<p>Bir sayının %b'sini bulmak için sayıyı b/100 ile çarparsın. %b'si bilinen sayıyı ararken bu kez b/100'e bölersin: %15'i 90 olan sayı 90 : 0,15 = 600 olur. "A, B'nin yüzde kaçı?" sorusunda A/B · 100 yazılır; 18 sayısı 45'in %40'ıdır.</p>
{tablo(['Yüzde','%10','%20','%25','%50','%75'],[['Kesir','1/10','1/5','1/4','1/2','3/4']])}

<h2>Zam ve indirim: çarpanla düşün</h2>
<p>%15 zam, fiyatı 1,15 ile; %15 indirim ise 0,85 ile çarpmak demektir. Değişim yüzdesini bulurken farkı <strong>ilk değere</strong> bölersin. 400 TL'den 500 TL'ye çıkış %25 artıştır; 500 TL'den 400 TL'ye iniş ise %20 azalıştır.</p>

<h2>Art arda değişim</h2>
<p>Yüzdeler toplanmaz, <strong>çarpanlar çarpılır</strong>. Çünkü ikinci yüzde, ilk değişimden sonra oluşan yeni tutardan hesaplanır.</p>
{sek('1')}

<h2>Alış, satış, kâr ve zarar</h2>
<p>Satış fiyatı, alışa kârın eklenmesiyle ya da alıştan zararın çıkarılmasıyla bulunur. Soru aksini söylemedikçe kâr ve zarar yüzdesi <strong>alış fiyatından</strong> alınır. "Satış fiyatı üzerinden %20 kâr" deniyorsa satışa 100x dersin; kâr 20x, alış 80x olur.</p>

<h2>Etiket fiyatı ve indirim</h2>
<p>İndirim etiketten, kâr alıştan hesaplanır. Tutar verilmemişse alışa 100x demek iki yüzdeyi ayırmanı kolaylaştırır.</p>
{sek('2')}

<h2>Birden çok mal satışı</h2>
<p>Kâr oranlarını toplama ya da ortalamasını alma. <strong>Toplam satıştan toplam maliyeti çıkar</strong>, sonucu toplam maliyete oranla. İki malın her biri 600 TL'ye satılsın:</p>
{tablo(['','Alış','Satış'],[['%20 kârlı mal','500 TL','600 TL'],['%20 zararlı mal','750 TL','600 TL'],['<strong>Toplam</strong>','<strong>1250 TL</strong>','<strong>1200 TL</strong>']])}
<p>Yüzdeler aynı görünse de sonuç 50 TL, yani <strong>%4 zarardır</strong>.</p>

<h2>Fire, KDV ve komisyon</h2>
<p><strong>Fire</strong> sorusunda maliyeti alınan malın tamamından, geliri satılabilen kısımdan hesapla.</p>
{sek('3')}
<p><strong>KDV</strong> dahil fiyattan KDV'siz fiyata dönerken (1 + oran) ile bölersin: oran %10 olan bir soruda 660 TL'lik tutarın KDV'sizi 660 : 1,10 = 600 TL'dir. <strong>Komisyonda</strong> ise kesintinin hangi tutar üzerinden yapıldığını sorudan oku.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>%50 azalan bir değerin eski hâline dönmesi için <strong>%100 artması</strong> gerekir.</li>
<li>A, B'den %25 fazlaysa B, A'dan <strong>%20 azdır</strong>.</li>
<li>%20'si verilen sayıyı ararken 0,20 ile çarpma, <strong>0,20'ye böl</strong>.</li>
<li>Zararla satılan malın alışını bulmak için satışa yüzde ekleme; satışı <strong>çarpana böl</strong>.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Bir ürünün fiyatı önce %40 artırılıyor, sonra yeni fiyat üzerinden %15 indirim yapılıyor. Fiyat ilk duruma göre yüzde kaç değişmiştir?","İlk fiyata 100 dersen: 100 · 1,40 = 140 ve 140 · 0,85 = 119.","%19 artmıştır.")}
{ex(2,"Alış fiyatının %80 fazlasıyla etiketlenen bir sırt çantası, %30 indirimle 756 TL'ye satılıyor. Alış fiyatı kaç TL'dir?","Alış a olsun. Satış a · 1,80 · 0,70 = 1,26a = 756 olur.","a = 600 TL")}
{ex(3,"Bir manav kilosu 30 TL'den 40 kg çilek alıyor. Çileklerin %10'u eziliyor, kalanın kilosu 45 TL'den satılıyor. Manavın kârı yüzde kaçtır?","Maliyet 40 · 30 = 1200 TL. Sağlam 36 kg, satış 36 · 45 = 1620 TL. Kâr 420 TL olur; 420 / 1200 · 100 = 35.","%35")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda kuralı oku, iki örneği çözümü kapatarak çöz.</li>
<li>"Sık hata" satırlarında yanlış yolun neden farklı sonuç verdiğini sayıyla dene.</li>
<li>30 soruluk testi 50 dakika tutarak çöz.</li>
<li>Yanlışlarında önce yüzdeyi hangi tutardan aldığına bak.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Kâr yüzdesi alıştan mı, satıştan mı hesaplanır?</h3>
<p>Soruda başka bir şey yazmıyorsa alıştan hesaplanır.</p>

<h3>100 ya da 100x ne zaman seçilir?</h3>
<p>Soruda yalnız oranlar varsa ve bir tutar verilmemişse başlangıca 100 demek işlemi kısaltır. Tutar verilmişse bilinmeyeni o tutara göre kur.</p>

<h3>Aynı oranda zam ve indirim birbirini götürür mü?</h3>
<p>Götürmez. İndirim zamlı fiyattan, yani daha büyük bir tutardan alındığı için son fiyat ilk fiyatın altında kalır.</p>

<!-- mf-ilgili -->
<h2>Yüzde Problemlerinden önce ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/11/rasyonel-saylar-konu-ozeti-30-yeni.html">Rasyonel Sayılar</a>: kesir ve ondalık işlemler</li>
<li><a href="{W}/2026/11/oran-orant-konu-ozeti-30-yeni-nesil-soru.html">Oran Orantı</a>: parça ile bütünü karşılaştırma</li>
<li><a href="{W}/2026/11/denklem-cozme-konu-ozeti-ve-30-yeni.html">Denklem Çözme</a>: bilinmeyen fiyatı denklemle bulma</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
'''
L_=json.load(open(KOK+'liste.json',encoding='utf-8'))['pdfler']
yay={e.get('yazi') for e in L_}
for u in re.findall(W+r'(/20[^"]+)',Y):assert u in yay,u
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Yüzde Problemleri","Matematik","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: fiyat etiketi ve akış ----------
o=(f'<path d="M22 78 L96 14 H236 a12 12 0 0 1 12 12 V130 a12 12 0 0 1 -12 12 H96 Z" fill="{AC}" stroke="{KOY}" stroke-width="5" stroke-linejoin="round"/>'
   f'<circle cx="76" cy="78" r="11" fill="#fff" stroke="{KOY}" stroke-width="5"/>'+tx(172,104,'%',KOY,82))
o+=f'<rect x="262" y="42" width="106" height="72" rx="14" fill="{KOY}"/>'+tx(315,74,'%20','#fff',24)+tx(315,100,'indirim','#D3EEDF',16,400)
for i,(a,d) in enumerate((('alış','100'),('etiket','150'),('satış','120'))):
    x=22+i*128
    o+=f'<rect x="{x}" y="178" width="90" height="74" rx="12" fill="#fff" stroke="{YE}" stroke-width="4"/>'+tx(x+45,205,a,MET,16,400)+tx(x+45,238,d,KOY,28)
    if i<2:o+=f'<path d="M{x+96} 215h18" stroke="{YE}" stroke-width="5"/><path d="M{x+124} 215l-13 -9v18z" fill="{YE}"/>'
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="12 0 370 268" width="420" height="304" font-family="DejaVu Sans">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Matematik","baslik":"Yüzde, Kâr ve Zarar","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"Kâr = Satış − Alış","tema":"yesil"}
if not any(k['ad']==AD for k in json.load(open(j,encoding='utf-8'))):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))

# ---------- yerel önizleme (telefon genişliği) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #8fc4aa;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#4b6658;font-size:13px">PDF görüntüleyici: \1</div>',P_)
os.makedirs('/tmp/onizleme-yuzde',exist_ok=True)
open('/tmp/onizleme-yuzde/blog.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
def onizle():
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
        pg.goto('file:///tmp/onizleme-yuzde/blog.html');pg.wait_for_load_state('load')
        pg.screenshot(path='/tmp/onizleme-yuzde/onizleme.png',full_page=True)
        print('genişlik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
onizle()
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',len(BASLIK),olc)
