"""TYT Sayı ve Kesir Problemleri: blog şekilleri, yazı html'i, is json'u ve kapak çizimi (yeşil tema).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-sayi-kesir-problemleri.py ; python3 araclar/gorsel.py tyt-sayi-kesir-problemleri
Şekilleri özetin uret.py'sinden okur; özet dosyalarını yeniden yazmaz."""
import os,json,re
from fractions import Fraction as F
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='tyt-sayi-kesir-problemleri'
PDFID='tyt-sayi-ve-kesir-problemleri'
BASLIK='Sayı ve Kesir Problemleri: Cümleyi Denkleme Çevirme Yolları'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{PDFID}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
OZ={'__file__':oz};exec(src[:src.index('ust_yazi=')],OZ)
KOYU=OZ['KOYU']

# ---------- şekiller (yalnız metnin anlatamadığı iki yerde) ----------
SEK=[('1',OZ['model'](),'Parça modeli: bütünün 1/3’ü ayrılıyor, kalanın 1/4’ü kalandan alınıyor'),
     ('2',OZ['ip'](),'İpin bir ucundan k kadar kesilince orta noktanın k/2 kayması')]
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
x=10;assert F(2*x+8,2)==2*(x-3)
x=30;assert x-F(x,3)-F(3,5)*(x-F(x,3))==8
x=6;assert 12*x+10==14*x-2==82
x=7;assert 3*x+2*(18-x)==43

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
    ('tyt-denklem-cozme','Denklem Çözme','kurduğun denklemi hatasız çözmek için'),
    ('tyt-rasyonel-sayilar','Rasyonel Sayılar','kesirlerle toplama, çıkarma ve çarpma için'),
    ('tyt-oran-oranti','Oran Orantı','parçaları x cinsinden yazarken işine yarar')))

Y=f"""<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="TYT sayı ve kesir problemleri konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Problem sorusunda işlem çoğu zaman kısadır; asıl iş cümleyi doğru denkleme çevirmektir. Önce ne sorulduğunu bul, neye x diyeceğine ona göre karar ver. Aşağıda TYT için konu özeti PDF'i, 30 soruluk yeni nesil test, temel kurallar ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{PDFID}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{PDFID}-yeni-nesil-test"></div>

<h2>Cümleden denkleme</h2>
<p>Aranana <strong>x</strong> de ve cümleyi söylendiği sırayla çevir. İşlemlerin sırası sonucu değiştirir; parantezi buna göre koy.</p>
{tablo(('Cümle','Matematik dili'),[('Bir sayının 3 katının 5 fazlası','3x + 5'),('Bir sayının 5 fazlasının 3 katı','3(x + 5)'),('Bir sayının yarısının 4 eksiği','x/2 − 4'),('Toplamları 40 olan iki sayı','x ve 40 − x')])}

<h2>Bütünün ve kalanın kesri</h2>
<p>Bütüne, paydalara bölünebilen bir değer ver: 5x ya da 12x gibi. <strong>“Kalanın”</strong> dediği kesri bütünden değil, elinde kalan miktardan al.</p>
{sek('1')}
<p>Şekilde bütün 6 eş parçadır. Önce 1/3'ü (2 parça) ayrılır. Kalanın 1/4'ü, geriye kalan 4 parçadan 1 tanesidir; son kalan 3 parça olur.</p>

<h2>Ardışık sayılar</h2>
<p>Sayılar arasındaki fark sabittir. Ardışık sayılar <strong>x, x + 1, x + 2</strong>; ardışık çift ya da tek sayılar <strong>x, x + 2, x + 4</strong>; 5'in ardışık katları <strong>x, x + 5, x + 10</strong> diye yazılır. Üç ardışık tek ya da çift sayıda ortadakine x dersen toplam doğrudan <strong>3x</strong> olur.</p>

<h2>Paylaştırma ve gruplama</h2>
<p>Değişmeyen çokluğu iki farklı yoldan yaz ve eşitle. Artan ya da açıkta kalan eklenir, eksik olan çıkarılır. Boş kalan sıra veya masa ise önce <strong>sıra ya da masa sayısından</strong> düşülür: x sıraya 4'er oturulup 2 sıra boş kalıyorsa kişi sayısı <strong>4(x − 2)</strong> olur.</p>

<h2>Adet ve değer</h2>
<p>Toplam adet n ise bir türe <strong>x</strong>, ötekine <strong>n − x</strong> de. Denklemi adet üzerinden değil, toplam değer üzerinden (TL, ayak, tekerlek) kur.</p>

<h2>Alıp verme ve eşitleme</h2>
<p>Biri ötekine a kadar verirse biri a azalır, öteki a artar; <strong>toplam değişmez</strong>. İki kişiyi eşitlemek için farkın <strong>yarısı</strong> aktarılır. Birikim sorularında ise para dışarıdan gelir: t hafta sonraki miktar <strong>başlangıç + t · haftalık birikim</strong> olur.</p>

<h2>İp, direk, depo ve kap soruları</h2>
<p>Her parçayı bütünün kesri olarak yaz. Boyanan direkte ya da kesilen ipte kalan kısım, boydan parçaların çıkarılmasıyla bulunur. Depoya eklenen su <strong>(son kesir − ilk kesir) · hacim</strong> kadardır. Sulu kabın ağırlığında boş kabı ayrı tut: yalnız suyun ağırlığı doluluk oranıyla değişir.</p>
<p>İpin bir ucundan k kadar kesilirse orta nokta, kesilen uçtan uzağa doğru <strong>k/2</strong> kayar:</p>
{sek('2')}

<h2>Sık tuzaklar</h2>
<ul>
<li>“Bir sayının 5 eksiği” <strong>x − 5</strong> demektir, 5 − x değil.</li>
<li>Bir sayının 2/3'ü 24 ise sayıyı bulmak için 24'ü <strong>3/2</strong> ile çarp.</li>
<li>“a, b'den 6 fazladır” cümlesi <strong>a = b + 6</strong> demektir.</li>
<li>x'i bulunca durma; soru büyük sayıyı ya da toplamı istiyor olabilir.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Bir sayının 2 katının 8 fazlasının yarısı, aynı sayının 3 eksiğinin 2 katına eşittir. Bu sayı kaçtır?","Cümleyi sırayla yaz: (2x + 8) / 2 = 2(x − 3). Sol taraf x + 4, sağ taraf 2x − 6 olur.","x = 10")}
{ex(2,"Bir çiftçi tarlasının 1/3'üne domates, kalanın 3/5'ine biber ekiyor. Geriye 8 dönüm boş yer kaldığına göre tarla kaç dönümdür?","Tarlaya 15x de. Domates 5x, kalan 10x; biber 10x'in 3/5'i, yani 6x. Boş kalan 4x = 8 olduğundan x = 2.","15x = 30 dönüm")}
{ex(3,"Bir gezide öğrenciler minibüslere 12'şer binerse 10 öğrenci açıkta kalıyor, 14'er binerse 2 koltuk boş kalıyor. Kaç öğrenci vardır?","Minibüs sayısı x olsun. Öğrenci sayısını iki yoldan yaz: 12x + 10 = 14x − 2. Buradan x = 6 bulunur.","12 · 6 + 10 = 82 öğrenci")}
{ex(4,"Bir parkta iki ve üç tekerlekli toplam 18 bisiklet vardır. Tekerlek sayısı 43 olduğuna göre kaç tanesi üç tekerleklidir?","Üç tekerlekliler x, iki tekerlekliler 18 − x tanedir. 3x + 2(18 − x) = 43 denkleminden x + 36 = 43 olur.","x = 7")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda kuralı oku, örnekleri çözümü kapatarak çöz.</li>
<li>Yukarıdaki dört örnekte denklemi önce kendin kur, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarında hatanın denklemde mi işlemde mi olduğunu ayır, özetteki “Sık hata” bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Her soruda bilinmeyene x demek zorunda mıyım?</h3>
<p>Hayır. Kesirli sorularda bütüne paydalara bölünen 12x, 15x gibi bir değer vermek işlemi kısaltır.</p>

<h3>Denklemi kuramıyorsam ne yapmalıyım?</h3>
<p>Cümleyi parçalara ayır ve her parçayı ayrı yaz. “Eşittir”, “fazladır”, “eksiktir” dediği yer eşitliğin nerede kurulacağını gösterir.</p>

<h3>Bulduğum sonucu nasıl kontrol ederim?</h3>
<p>Sayıyı denklemde değil, sorudaki cümlede dene. Denklemi yanlış kurduysan bunu ancak böyle fark edersin.</p>

<!-- mf-ilgili -->
<h2>Sayı ve Kesir Problemleri öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
{ILGILI}</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
"""
os.makedirs(KOK+'blogger/yazilar',exist_ok=True)
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Sayı ve Kesir Problemleri","Problemler","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: bütün, ayrılan ve kalanın kesri (parça modeli) ----------
def kr(x,y,w,h,d):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{d}" stroke="{KOYU}" stroke-width="2.5"/>'
def tx(x,y,m,boy=17,renk=KOYU):return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{boy}" font-weight="700" fill="{renk}">{m}</text>'
def ay(x0,x1,y,u):return f'<path d="M{x0} {y+u}V{y}H{x1}V{y+u}" fill="none" stroke="{KOYU}" stroke-width="2"/>'
o=''.join(kr(i*44,0,44,52,'#1b8a5a' if i<2 else '#8fd0ae' if i<3 else '#fff') for i in range(6))
o+=ay(3,261,-14,8)+tx(132,-23,'bütün')+ay(91,261,66,-8)+tx(176,89,'kalan')
o+=ay(3,85,66,-8)+tx(44,89,'1/3')+tx(110,34,'¼',21)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-12 -72 288 196" width="420" height="286" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Matematik","baslik":"Sayı ve Kesir Problemleri","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"3<i>x</i> + 5 = 5<i>x</i> − 7","tema":"yesil"}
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
    H_=pg.evaluate('document.documentElement.scrollHeight')
    for i,y in enumerate(range(0,H_,1700),1):
        pg.screenshot(path=f'/tmp/blog-onizleme-{i}.png',full_page=True,clip={'x':0,'y':y,'width':390,'height':min(1700,H_-y)});print('onizleme',i)
    print('genislik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
