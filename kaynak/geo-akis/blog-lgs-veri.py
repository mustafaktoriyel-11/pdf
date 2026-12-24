"""8. Sınıf LGS Veri Analizi: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-veri.py ; python3 araclar/gorsel.py lgs-veri"""
import os,sys,json,re,fcntl
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
sys.path.insert(0,KOK+'kaynak/lgs-veri-konu-ozeti')
sys.dont_write_bytecode=True
from grafik import K,KK,AMBER,AK,KOYU,SOLUK,yazi,cz,dik,anahtar,sutun,cizgi,pasta
AD='lgs-veri'
ONIZ='/home/claude/is/yazi/veri/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='LGS Veri Analizi: Sütun, Çizgi ve Daire Grafiği Okuma'
assert len(BASLIK)<=65
LILA='#ece6f6'

def sv(h,*g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{"".join(g)}</svg>'

# 1 sütun
simit=[24,36,30,48]
assert simit[3]-simit[0]==24 and sum(simit)==138
f1=sv(196,yazi(180,16,'Satılan simit sayısı',15),sutun(36,42,314,126,['Pzt','Salı','Çar','Per'],[simit],48,12,deger=True,boy=14))
# 2 üç veri grubu
atik=[[18,24],[12,15],[9,6]]
assert [sum(a[j] for a in atik) for j in (0,1)]==[39,45]
f2=sv(218,yazi(180,16,'Toplanan atık (kg)',15),anahtar(48,40,['Kâğıt','Plastik','Cam'],100,13),
      sutun(36,62,314,128,['Mart','Nisan'],atik,30,6,deger=True,boy=14))
# 3 çizgi
km=[2,3,3,5,4]
assert [b-a for a,b in zip(km,km[1:])]==[1,0,2,-1]
f3=sv(190,yazi(180,16,'Günlük koşu mesafesi (km)',15),cizgi(30,38,322,120,['Pzt','Salı','Çar','Per','Cuma'],[km],6,1,boy=14))
# 4 tablodan daireye
hay=[9,6,5];ac=[n*360//sum(hay) for n in hay]
assert ac==[162,108,90] and sum(hay)==20
g=[yazi(180,16,'20 öğrencinin sevdiği hayvan',15),pasta(98,120,82,[(a,r,f'{a}°','') for a,r in zip(ac,[K,AMBER,LILA])],15)]
for i,(ad,n,r) in enumerate(zip(['Kedi','Köpek','Kuş'],hay,[K,AMBER,LILA])):
    g.append(dik(212,70+i*34,16,16,r)+yazi(236,83+i*34,f'{ad}: {n} kişi',15,KOYU,'start'))
g.append(yazi(212,180,'1 kişi = 18°',15,AK,'start'))
f4=sv(212,*g)
# 5 ölçek yanıltması: aynı veri, iki farklı dikey eksen
v5=[20,40,60]
g=[yazi(96,18,'Eksen 0–60',14,AK),yazi(276,18,'Eksen 0–240',14),
   cizgi(34,40,138,136,['1','2','3'],[v5],60,20,boy=14),cz(180,10,180,200,'#a9d6de'),
   cizgi(214,40,138,136,['1','2','3'],[v5],240,60,boy=14),yazi(180,218,'Aynı veri: 20, 40, 60',13,SOLUK)]
f5=sv(224,*g)

SEK=[('1',f1,'Dört günde satılan simit sayılarının sütun grafiği'),
('2',f2,'Mart ve nisanda toplanan kâğıt, plastik ve cam atıklarının üç gruplu sütun grafiği'),
('3',f3,'Beş günlük koşu mesafesinin çizgi grafiği: artış, sabit kalma ve azalış'),
('4',f4,'20 öğrencinin sevdiği hayvanların daire grafiği: 162, 108 ve 90 derece'),
('5',f5,'Aynı üç değer, dikey ekseni 60’a ve 240’a kadar çizilen iki çizgi grafiğinde')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(device_scale_factor=3)
    olc={}
    for a,s,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:6px;background:#fff">{s}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[s[2] for s in SEK if s[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:480px;height:auto;border-radius:12px" /></p>'

# ---------- örneklerin denetimi ----------
katil,degil=[18,21,16],[6,9,4]
oran=[F(a,a+b) for a,b in zip(katil,degil)]
assert oran==[F(3,4),F(7,10),F(4,5)] and max(katil)==katil[1]
ela,mert=[15,20,30,25],[25,20,15,35]
assert sum(ela)==90 and sum(mert)==95 and [i+1 for i,(a,b) in enumerate(zip(ela,mert)) if a>b]==[3]
assert F((14+10)*360,14+10+12)==240

# ---------- yazı ----------
S='https://pdf.mustafaktoriyel.com'
OZ,TS=f'{AD}-konu-ozeti',f'{AD}-yeni-nesil-test'
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="8. sınıf LGS veri analizi konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Veri analizinde işin çoğu grafiği doğru okumaktır. Hesaplar genellikle kısadır; hata, eksene ya da anahtara bakmadan acele edince gelir. Aşağıda sütun, çizgi ve daire grafiğini adım adım anlatıyorum; sonunda üç çözümlü örnek var. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Veri Analizi – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Veri Analizi – Yeni Nesil Test (PDF)</a></div>

<h2>Sütun grafiği nasıl okunur?</h2>
<p>Önce <strong>başlığa</strong>, sonra <strong>eksen adlarına</strong>, en son <strong>ölçeğe</strong> bak. Ölçek, iki çizgi arasının kaç birim olduğunu söyler. Değeri bulmak için sütunun tepesinden sola doğru ilerlersin.</p>
{sek('1')}
<p>Bu grafikte perşembe 48, pazartesi 24 simit satılmıştır. Perşembeki satış 24 fazladır, yani 2 katıdır.</p>

<h2>Üç veri grubu aynı grafikte</h2>
<p>Bir grafikte en fazla üç veri grubunu yan yana görebilirsin. Hangi rengin ya da desenin hangi gruba ait olduğunu <strong>anahtar</strong> gösterir.</p>
{sek('2')}
<p>Aynı kümedeki sütunlar grupları karşılaştırır. Aynı rengi kümeden kümeye izlersen değişimi görürsün: kâğıt artmış, cam azalmıştır.</p>

<h2>Çizgi grafiği ve değişim</h2>
<p>Çizgi grafiği en çok zamana bağlı verilerde işe yarar. Çizgi yükseliyorsa artış, iniyorsa azalış vardır; yatay parça değerin değişmediğini anlatır. Daha dik parça, aynı sürede daha büyük değişim demektir.</p>
{sek('3')}
<p>İki ya da üç çizgi varsa aynı noktadaki yükseklikleri karşılaştır. Çizgilerin kesiştiği yerde değerler eşittir.</p>

<h2>Daire grafiği nasıl çizilir?</h2>
<p>Dairenin tamamı <strong>360°</strong> ve verinin tamamıdır. Bir dilimin açısını <strong>(grubun sayısı : toplam) · 360°</strong> ile bulursun.</p>
{sek('4')}
<p>Tersine giderken de aynı orantıyı kullanırsın: <strong>grubun sayısı = (açı : 360°) · toplam</strong>. Toplam bilinmiyorsa daire grafiği yalnız oranı gösterir, kişi sayısını söylemez.</p>

<h2>Gösterimler arasında dönüşüm</h2>
<p>Tablo, sütun grafiği ve daire grafiği aynı veriyi farklı biçimde anlatır. Sütundan daireye geçerken önce bütün sütunları toplar, sonra her birinin payını açıya çevirirsin.</p>
<ul>
<li><strong>Sütun grafiği:</strong> sayıları karşılaştırmak kolaydır; bütündeki pay hemen görülmez.</li>
<li><strong>Çizgi grafiği:</strong> zamanla değişimi gösterir; parça–bütün ilişkisini göstermez.</li>
<li><strong>Daire grafiği:</strong> payları gösterir; sayılar doğrudan okunmaz.</li>
</ul>

<h2>Grafik ne zaman yanıltır?</h2>
<p>Dikey eksenin ölçeği değişirse aynı veri bambaşka görünebilir.</p>
{sek('5')}
<p>Soldaki çizgi dik, sağdaki neredeyse yatık durur; oysa ikisinde de değerler 20, 40 ve 60’tır. Eğime bakıp karar vermeden önce eksendeki sayıları oku.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Ölçeği okumadan her çizgiyi 1 birim saymak.</li>
<li>Anahtara bakmadan sütunları sırasıyla eşleştirmek.</li>
<li>Kişi sayısını doğrudan açı ya da yüzde sanmak.</li>
<li>Çizgi grafiğinde büyük bir düşüşü değişim saymamak.</li>
<li>Toplamı bilmeden iki daire grafiğindeki dilimleri sayı olarak karşılaştırmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Bir sütun grafiğine göre geziye 8/A’da 18 kişi katılmış, 6 kişi katılmamış; 8/B’de 21 kişi katılmış, 9 kişi katılmamış; 8/C’de 16 kişi katılmış, 4 kişi katılmamıştır. Katılım oranı en yüksek sınıf hangisidir?","Her sınıfta katılanı sınıf mevcuduna böl: 18/24 = %75, 21/30 = %70, 16/20 = %80. En uzun “katılan” sütunu 8/B’nindir ama oranı en düşüktür.","8/C")}
{ex(2,"Ela dört haftada 15, 20, 30, 25; Mert ise 25, 20, 15, 35 sayfa okumuştur. Bu veriler çizgi grafiğiyle gösterilirse Ela’nın çizgisi hangi haftada Mert’inkinden yukarıdadır?","Haftaları tek tek karşılaştır: 15 &lt; 25, 20 = 20, 30 &gt; 15, 25 &lt; 35. Ela yalnız üçüncü haftada öndedir.","3. hafta")}
{ex(3,"Bir tabloda okula otobüsle 14, metroyla 10, yürüyerek 12 öğrenci geldiği yazıyor. Daire grafiğinde otobüs ve metro “toplu taşıma” adıyla tek dilim yapılırsa bu dilim kaç derece olur?","Toplam 36 öğrencidir, 1 öğrenci 360° : 36 = 10° eder. Toplu taşımayı 14 + 10 = 24 öğrenci kullanır; 24 · 10° = 240°.","240°")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Hangi grafiği seçeceğime nasıl karar veririm?</h3>
<p>Sorulan şeye bak. Grupları karşılaştıracaksan sütun, zamanla değişimi izleyeceksen çizgi, bir bütünün paylaşımını göstereceksen daire grafiği uygundur.</p>
<h3>Daire grafiğinde açıların toplamı neden 360°’dir?</h3>
<p>Dilimler bir tam daireyi oluşturur. Bu yüzden eksik bir dilimin açısını, öbür açıları 360°’den çıkararak bulursun.</p>
<h3>Yüzde verilmişse açıya nasıl geçerim?</h3>
<p>%100 karşılığı 360° olduğundan %1, 3,6° eder. Örneğin %15’lik dilim 54°’dir.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> kesrin bir çokluğa uygulanması, yüzde hesabı, doğru orantı ve açı ölçüsü.</p>
"""
assert F(36,10)*15==54
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: aynı veri sütun ve daire olarak ----------
v=[6,3,2,1];R=[K,AMBER,LILA,'#fff']
assert [n*360//sum(v) for n in v]==[180,90,60,30]
o=cz(14,214,166,214,KK,3)
for i,(n,r) in enumerate(zip(v,R)):
    x=24+i*36
    o+=dik(x,214-n*26,28,n*26,r,KK,2.5,3)+yazi(x+14,206-n*26,str(n),20,KK)
o+=pasta(262,150,74,[(n*30,r,'','') for n,r in zip(v,R)])
o+=f'<path d="M82 36Q180 0 244 62" fill="none" stroke="{KK}" stroke-width="3.5"/><path d="M250 70l-17 -5l12 -11z" fill="{KK}"/>'
o=o.replace(' font-family="DejaVu Sans"','')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Veri Analizi","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"açı = <i>pay</i> · 360°","tema":"lgs"}
with open('/home/claude/is/konular.lock','w') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    t=open(j,encoding='utf-8').read().rstrip()
    if not any(k['ad']==AD for k in json.loads(t)):
        assert t.endswith(']')
        open(j,'w',encoding='utf-8').write(t[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
    json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- önizleme (400 px) ----------
P=Y.replace(S+'/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P=re.sub(r'<div class="mf-pdf" data-pdf="[^"]+"><a[^>]*>(.*?)</a></div>',r'<div style="border:2px dashed #007A91;border-radius:10px;padding:14px;margin:10px 0;text-align:center;color:#00525F;font-size:13px">PDF görüntüleyici: \1</div>',P)
open(ONIZ+'onizleme.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px;line-height:1.3">{BASLIK}</h1>{P}</body>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':400,'height':860},device_scale_factor=1.5)
    pg.goto('file://'+ONIZ+'onizleme.html');pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ+'onizleme.png',full_page=True)
    print('genişlik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
