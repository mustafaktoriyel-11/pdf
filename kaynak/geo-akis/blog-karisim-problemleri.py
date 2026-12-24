"""TYT Karışım Problemleri: blog şekilleri, yazı html'i, is json'u ve kapak çizimi (yeşil tema).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-karisim-problemleri.py ; python3 araclar/gorsel.py karisim-problemleri
Şekilleri özetin uret.py'sinden okur; özet dosyalarını yeniden yazmaz."""
import os,json,re
from fractions import Fraction as F
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='karisim-problemleri'
PDFID='tyt-karisim-problemleri'
BASLIK='Karışım Problemleri: Saf Maddeyi Takip Ederek Çözme Yolu'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{PDFID}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
OZ={'__file__':oz};exec(src[:src.index('ust_yazi=')],OZ)
KOYU=OZ['KOYU']

# ---------- şekiller (yalnız anlamaya yaradığı iki yerde) ----------
SEK=[('1',OZ['s3'],'Su eklenince kaptaki saf madde aynı kalır, yüzde düşer'),
     ('2',OZ['adim'](),'Alıp yerine koyma: kaptan a litre karışım alınır, yerine a litre su konur')]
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

# ---------- örnek denetimleri (testteki ve özetteki kurgulardan ayrı) ----------
assert F(15,60+15+225)*100==5
x=100;assert 300*F(8,100)+x*F(20,100)==(300+x)*F(11,100)
assert (40-8)*F(25,100)+8==16 and F(16,40)*100==40
x=4;assert F(18*22,18+x)==18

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
    ('tyt-oran-oranti','Oran Orantı','a : b biçiminde verilen karışımları paylara ayırmak için'),
    ('tyt-denklem-cozme','Denklem Çözme','bilinmeyen miktarı hatasız bulmak için'),
    ('tyt-sayi-ve-kesir-problemleri','Sayı ve Kesir Problemleri','cümleyi denkleme çevirme alışkanlığı için')))

Y=f"""<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="TYT karışım problemleri konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Karışım sorusunda yüzdeler değişir, kaplar birleşir, bir kısmı dökülür. Hepsinde aynı soruyu sor: <strong>kapta ne kadar saf madde var?</strong> Aşağıda TYT için konu özeti PDF'i, 30 soruluk yeni nesil test, temel kurallar ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{PDFID}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{PDFID}-yeni-nesil-test"></div>

<h2>Karışım yüzdesi</h2>
<p><strong>Yüzde = saf madde : tüm karışım</strong>. Paydaya yalnız suyu değil, kaptaki her şeyin toplamını yaz. Tersinden gidersen <strong>saf madde = karışım miktarı · yüzde</strong> olur.</p>
<p>20 g şeker ile 80 g su karıştırılırsa şeker oranı 20/100, yani %20'dir; 20/80 değil.</p>

<h2>İki karışımı birleştirme</h2>
<p>Miktarlar toplanır, saf maddeler toplanır; <strong>yüzdeler toplanmaz</strong>. Soruyu tabloya dökmek denklemi hazır verir:</p>
{tablo(('','Miktar','Yüzde','Saf madde'),[('1. karışım','a','%m','a · m/100'),('2. karışım','b','%n','b · n/100'),('<strong>Yeni karışım</strong>','a + b','%k','(a + b) · k/100')])}
<p>Buradan <strong>am + bn = (a + b)k</strong> çıkar. Yeni yüzde her zaman iki yüzdenin arasında kalır; sonucun bunun dışındaysa işlemini kontrol et.</p>

<h2>Su ya da saf madde ekleme</h2>
<p>Denklemi <strong>eklenmeyen</strong> madde üzerinden kur. Su eklerken saf madde değişmez, saf madde eklerken su değişmez. Formülde suyun yüzdesi 0, saf maddenin yüzdesi 100 alınır.</p>
{sek('1')}

<h2>Buharlaştırma, süzme ve dökme</h2>
<p>Yalnız su uçuyor ya da süzülüyorsa katı madde aynı kalır, toplam azalır ve katının yüzdesi artar. Karışımın kendisi dökülüyorsa içindekiler aynı oranda eksilir: <strong>yüzde değişmez</strong>, yalnız miktar azalır.</p>

<h2>Alıp yerine koyma</h2>
<p>Alınan kısımda da kaptaki yüzde vardır. Önce alınanla giden saf maddeyi çıkar, sonra yerine konanı ekle. Su konuyorsa ekleyecek saf madde yoktur.</p>
{sek('2')}
<p>T litrelik kaptan a litre alınıp yerine su konduğunda her seferinde <strong>kalan saf madde = önceki saf madde · (T − a)/T</strong> olur.</p>

<h2>Oranla verilen karışımlar</h2>
<p>Süt : su = a : b ise karışım <strong>a + b paydır</strong>; sütün kesri a/b değil <strong>a/(a + b)</strong> olur. Eşit miktarda iki karışım birleştirilecekse önce iki kabın toplam pay sayısını eşitle: 2 : 3 oranını 4 : 6 yazarsan 7 : 3 ile doğrudan toplayabilirsin.</p>

<h2>Fiyat ve alaşım karışımları</h2>
<p>Karışımın birim fiyatı <strong>toplam TL : toplam kg</strong> olarak bulunur. Altın alaşımlarında saf altın 24 ayardır; bir parçadaki saf altın <strong>gram · ayar : 24</strong> kadardır. Alaşıma bakır gibi başka bir metal katılırsa saf altın değişmez, ayar düşer.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>%10'luk ve %30'luk iki karışımı birleştirince %40 olmaz; miktarlar eşitse %20 olur.</li>
<li>Karışıma 20 g tuz eklersen yalnız paya değil, <strong>paydaya da</strong> 20 eklenir.</li>
<li>Karışımın yarısı dökülürse yüzde yarıya inmez, aynı kalır.</li>
<li>Saf maddeyi bulunca durma; soru suyu, eklenen miktarı ya da yeni yüzdeyi istiyor olabilir.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"60 g limon suyu, 15 g şeker ve 225 g su karıştırılarak limonata yapılıyor. Limonatanın şeker yüzdesi kaçtır?","Tüm karışım 60 + 15 + 225 = 300 g. Şeker oranı 15/300 = 5/100.","%5")}
{ex(2,"Asit oranı %8 olan 300 mL sirkeye, asit oranı %20 olan sirkeden kaç mL katılırsa asit oranı %11 olur?","Eklenen x mL olsun. Asit miktarlarını topla: 300 · 8 + 20x = 11(300 + x). Buradan 9x = 900 bulunur.","x = 100 mL")}
{ex(3,"Antifriz oranı %25 olan 40 litre karışımdan 8 litre alınıp yerine saf antifriz konuyor. Yeni antifriz yüzdesi kaçtır?","Başta 10 L antifriz var. 8 L karışımla 2 L antifriz gider, 8 L kalır. Saf antifriz eklenince 16 L olur; 16/40 = 40/100.","%40")}
{ex(4,"18 gramlık 22 ayar altına kaç gram bakır katılırsa 18 ayar olur?","Bakır eklenince saf altın değişmez: 18 · 22 = (18 + x) · 18. Buradan 18 + x = 22 olur.","x = 4 g")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda kuralı oku, örnekleri çözümü kapatarak çöz.</li>
<li>Yukarıdaki dört örnekte neyin değişmediğini önce kendin söyle, sonra çözümle karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarında hangi miktarı kaçırdığını bul, özetteki “Sık hata” bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Miktar verilmemişse ne yapmalıyım?</h3>
<p>Kolay bir miktar seç. Yüzde sorularında 100 g, oranla verilen karışımlarda pay sayısına bölünen bir değer işlemi kısaltır.</p>

<h3>Her soruda denklem kurmam gerekir mi?</h3>
<p>Hayır. Miktarlar belliyse saf maddeyi toplayıp toplam karışıma bölmek yeter. Bilinmeyen bir miktar varsa denklem kur.</p>

<h3>Sonucu nasıl kontrol ederim?</h3>
<p>Bulduğun miktarı yerine koy ve yüzdeyi yeniden hesapla. Su ekledikten sonra yüzde artmışsa ya da birleşen karışım iki yüzdenin dışında kalmışsa hata vardır.</p>

<!-- mf-ilgili -->
<h2>Karışım Problemleri öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
{ILGILI}</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
"""
os.makedirs(KOK+'blogger/yazilar',exist_ok=True)
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Karışım Problemleri","Problemler","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: iki kap birleşiyor (yükseklikler miktarla, koyu kısım saf maddeyle orantılı) ----------
def tx(x,y,m,boy=20,renk=KOYU):return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{boy}" font-weight="700" fill="{renk}">{m}</text>'
def kp(x,w,h,saf,m):
    return (f'<rect x="{x}" y="{150-h}" width="{w}" height="{h}" fill="#d9f2e6"/><rect x="{x}" y="{150-saf}" width="{w}" height="{saf}" fill="#1b8a5a"/>'
            f'<path d="M{x} {150-h-14}V150H{x+w}V{150-h-14}" fill="none" stroke="{KOYU}" stroke-width="3.5" stroke-linejoin="round"/>'+tx(x+w/2,180,m))
assert F(90*10+30*50,120)==20   # 9 + 15 = 24 birim saf madde
o=kp(0,62,90,9,'%10')+tx(84,118,'+',30)+kp(106,62,30,15,'%50')+tx(196,118,'=',30)+kp(224,72,120,24,'%20')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-6 8 308 184" width="420" height="251" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Matematik","baslik":"Karışım Problemleri","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>am</i> + <i>bn</i> = (<i>a</i> + <i>b</i>)<i>k</i>","tema":"yesil"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc,len(BASLIK))

# ---------- yerel önizleme (telefon genişliği, ekran boyu parçalar) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #9c9;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#575;font-size:13px">PDF görüntüleyici: \1</div>',P_)
open('/tmp/blog-karisim.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHR);pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    pg.goto('file:///tmp/blog-karisim.html');pg.wait_for_load_state('load')
    pg.screenshot(path='/tmp/blog-karisim.png',full_page=True)
    print('boy',pg.evaluate('document.documentElement.scrollHeight'),'genislik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
