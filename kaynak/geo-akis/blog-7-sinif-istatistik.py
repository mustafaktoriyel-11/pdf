"""7. Sınıf İstatistik: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-7-sinif-istatistik.py ; python3 araclar/gorsel.py 7-sinif-istatistik"""
import os,json,re,fcntl
from fractions import Fraction as F
from collections import Counter
from statistics import median
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='7-sinif-istatistik'
ONIZ='/home/claude/is/yazi/7-sinif-istatistik/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='7. Sınıf İstatistik: Araştırma Sorusundan Karara'
assert len(BASLIK)<=65
K,KK,A,KOY,T='#007A91','#00525F','#d4eef2','#1d2b30','#a86400'

def ort(v):return F(sum(v),len(v))
def oms(v):
    m=ort(v);return sum(abs(x-m) for x in v)/len(v)

# ---------- verilerin denetimi ----------
bul=[12,14,11,14,24]
assert ort(bul)==15 and median(bul)==14 and Counter(bul).most_common(1)[0][0]==14 and max(bul)-min(bul)==13
assert sum(abs(x-15) for x in bul)==18 and oms(bul)==F(18,5)
ucak_a,ucak_b=[2,7,7,7,12],[2,2,7,12,12]
assert ort(ucak_a)==ort(ucak_b)==7 and max(ucak_a)-min(ucak_a)==max(ucak_b)-min(ucak_b)==10 and oms(ucak_a)==2 and oms(ucak_b)==4
kedi=[400,500,650,750,900]
assert [b-a for a,b in zip(kedi,kedi[1:])]==[100,150,100,150] and kedi[-1]-kedi[0]==500
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def us(a,n,b=17):
    return f'{a}<tspan dy="{-b*.42:.1f}" font-size="{b*.72:.1f}">{str(n).replace("-","−")}</tspan><tspan dy="{b*.42:.1f}">&#8203;</tspan>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'


# 1 araştırmanın adımları
g=''
for i,(a,b) in enumerate([('1. Soru sor','Cevabı veriden çıkacak'),('2. Veri topla','Ölç, anket yap, hazır veri al'),('3. Düzenle','Tablo ve grafik'),('4. Analiz et','Merkez ve yayılım'),('5. Karar ver','Verinin söylediği kadar')]):
    y=6+i*58
    g+=kut(40,y,280,44,A if i%2==0 else '#fff')+tx(180,y+20,a,16)+tx(180,y+37,b,12,'#4b6a72')
    if i<4:g+=f'<path d="M180 {y+44}v9" stroke="{K}" stroke-width="3"/><path d="M180 {y+58}l-6 -8h12z" fill="{K}"/>'
f1=sv(290,g)
# 2 veri türleri
g=kut(10,8,162,150,A)+kut(188,8,162,150,'#fff',T)+tx(91,34,'Kategorik',18)+tx(269,34,'Nicel',18,T)
for i,m in enumerate(['ağacın türü','yaprak rengi','bulunduğu sokak']):g+=tx(91,68+i*26,m,14,KOY)
for i,m in enumerate(['boyu (sürekli)','gövde çevresi (sürekli)','daldaki kuş sayısı']):g+=tx(269,68+i*26,m,12.5,KOY)
g+=tx(91,148,'ad, grup',12,'#4b6a72')+tx(269,148,'sayı',12,'#4b6a72')
f2=sv(166,g)
# 3 çizgi grafiği: yavru kedi
def Y(v):return 210-v/1000*180
g=tx(8,14,'Kütle (g)',12,KK,'start')
for v in range(0,1001,200):g+=ln(48,Y(v),345,Y(v),'#cfe6ea',1)+tx(42,Y(v)+4,v,11,KOY,'end')
g+=f'<polyline points="{" ".join(f"{75+i*62},{Y(v)}" for i,v in enumerate(kedi))}" fill="none" stroke="{K}" stroke-width="3"/>'
for i,v in enumerate(kedi):
    g+=f'<circle cx="{75+i*62}" cy="{Y(v)}" r="5" fill="{K}"/>'+tx(75+i*62,Y(v)-10,v,13)+tx(75+i*62,230,f'{i+1}. hafta',11,KOY)
f3=sv(240,g)
# 4 merkez ölçüleri sayı doğrusunda
def X(v):return 30+(v-10)*20
g=ln(20,110,340,110,KOY)
for v in range(10,26):
    g+=ln(X(v),106,X(v),114,KOY)
    if v%5==0:g+=tx(X(v),130,v,12,KOY)
c=Counter()
for v in bul:
    g+=f'<circle cx="{X(v)}" cy="{96-c[v]*20}" r="8" fill="{K}"/>';c[v]+=1
g+=ln(X(15),32,X(15),118,T,2.4)+tx(X(15)+6,30,'ortalama 15',13,T,'start')+tx(X(14)-4,52,'ortanca ve',12,KK,'end')+tx(X(14)-4,67,'tepe değer 14',12,KK,'end')
g+=tx(180,152,'Bulmaca çözme süreleri (dakika)',13,'#4b6a72')
f4=sv(162,g)
# 5 iki takımın kâğıt uçakları
g=''
for y,ad,v_,f,r in ((8,'A takımı',ucak_a,A,K),(92,'B takımı',ucak_b,'#fff',T)):
    g+=tx(10,y+16,ad,15,r,'start')
    for i,v in enumerate(v_):
        g+=kut(10+i*69,y+26,62,38,f,r)+tx(41+i*69,y+51,v,18,KOY)
g+=tx(180,188,'Kâğıt uçakların uçuş mesafeleri (m)',13,'#4b6a72')
f5=sv(198,g)
# 6 yanıltıcı resim grafiği
def bardak(x,y,w,h):return f'<path d="M{x} {y}h{w}l{-w*.14} {h}h{-w*.72}z" fill="{A}" stroke="{KK}" stroke-width="2"/>'
g=bardak(60,100,45,55)+bardak(200,45,90,110)+tx(82,178,'100 bardak',14)+tx(245,178,'200 bardak',14)+tx(180,24,'Satış 2 kat, resim 4 kat yer kaplıyor',14,T)
f6=sv(190,g)

SEK=[('1',f1,'İstatistiksel araştırmanın beş adımı: soru, veri toplama, düzenleme, analiz, karar'),
('2',f2,'Ağaçlarla ilgili kategorik ve nicel veri örnekleri'),
('3',f3,'Yavru bir kedinin beş haftalık kütlesini gösteren çizgi grafiği'),
('4',f4,'12, 14, 11, 14, 24 verilerinin nokta grafiğinde ortalama, ortanca ve tepe değer'),
('5',f5,'A ve B takımının beşer kâğıt uçağının uçuş mesafeleri'),
('6',f6,'Eni ve boyu birlikte iki katına çıkarılan bardak resmiyle yanıltıcı grafik')]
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

# ---------- yazı ----------
S='https://pdf.mustafaktoriyel.com'
OZ,TS=f'{AD}-konu-ozeti',f'{AD}-yeni-nesil-test'
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="7. sınıf istatistik konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>İstatistik, merak ettiğin bir şeyi tahminle değil veriyle cevaplamanın yoludur. Bu yazıda bir araştırmanın adımlarını, grafikleri ve sayıları yorumlamayı sade örneklerle anlatıyorum. Önce konu özetini aç, sonra 20 soruluk testle kendini dene (süre 40 dakika).</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">İstatistiksel Araştırma – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">İstatistiksel Araştırma – Yeni Nesil Test (PDF)</a></div>

<h2>Araştırma nasıl ilerler?</h2>
{sek('1')}
<p>İstatistiksel araştırma sorusunun cevabı <strong>değişen verilerden</strong> çıkar. “Bahçedeki şu ağaç kaç metre?” sorusunu tek bir ölçüm cevaplar. “Mahallemizdeki ağaçların boyları nasıl?” sorusu ise birçok ağacı ölçmeni ister. Bu bir <strong>betimleme</strong> sorusudur. “Parktaki ağaçlar mı, cadde kenarındakiler mi daha uzun?” sorusu iki grubu yan yana koyduğu için <strong>karşılaştırma</strong> sorusudur.</p>

<h2>Veri türleri</h2>
<p><strong>Kategorik veri</strong> bir ad ya da grup bildirir. <strong>Nicel veri</strong> sayıdır. Boy gibi ölçülen ve aradaki her değeri alabilen nicel veriye <strong>sürekli veri</strong> denir.</p>
{sek('2')}

<h2>Evren, örneklem ve izin</h2>
<p>Hakkında bilgi istediğin grubun tamamı <strong>evren</strong>, içinden seçip veri aldığın kısım <strong>örneklem</strong>dir. Mahalledeki bütün ağaçlar evrense, her sokaktan rastgele seçtiğin ağaçlar örneklemdir. Yalnız en sevdiğin sokağa bakarsan sonuç yanlı olur.</p>
<p>İnsanlardan veri toplarken izin al, ne için kullanacağını söyle, gerekmeyen kişisel bilgiyi sorma. Velilere not: çocuğunuzun anketinde ad yazdırmak çoğu zaman gereksizdir.</p>

<h2>Grafikler: nokta ve çizgi</h2>
<p><strong>Nokta grafiğinde</strong> her veri bir noktadır; hangi değerin sık görüldüğünü bir bakışta anlarsın. <strong>Çizgi grafiği</strong> ise zaman içindeki değişimi gösterir.</p>
{sek('3')}
<p>Yavru kedi her hafta ağırlaşmış. 1. haftadan 5. haftaya kadar toplam 500 gram almış. Haftalık artışlar sırayla 100, 150, 100 ve 150 gramdır.</p>

<h2>Ortalama, ortanca, tepe değer</h2>
<p>Bir öğrenci beş bulmacayı 12, 14, 11, 14 ve 24 dakikada çözmüş olsun.</p>
{sek('4')}
<ul>
<li><strong>Aritmetik ortalama:</strong> toplam ÷ veri sayısı = 75 ÷ 5 = 15</li>
<li><strong>Ortanca:</strong> sırala (11, 12, 14, 14, 24), ortadaki değer 14</li>
<li><strong>Tepe değer:</strong> en çok tekrar eden 14</li>
</ul>
<p>Uzun süren tek bulmaca (24) ortalamayı yukarı çekmiştir. Böyle uç bir değer varsa ortanca, tipik süreyi daha iyi anlatabilir.</p>

<h2>Yayılım: açıklık ve ortalama mutlak sapma</h2>
<p><strong>Açıklık</strong> en büyük değerden en küçüğü çıkarınca bulunur: 24 − 11 = 13. <strong>Ortalama mutlak sapma</strong> için her verinin ortalamaya uzaklığını bulursun: 3, 1, 4, 1, 9. Bu uzaklıkların ortalaması 18 ÷ 5 = 3,6 dakikadır.</p>

<h2>İki grubu karşılaştırmak</h2>
{sek('5')}
<p>İki takımın da ortalaması 7 metre, açıklığı 10 metre. Yalnız bunlara bakarsan takımları aynı sanırsın. Oysa A takımının ortalama mutlak sapması 2, B takımınınki 4 metredir: A’nın uçuşlarının çoğu ortalamada toplanmış, B’ninkiler uçlara dağılmış. Açıklık yalnız en uçtaki iki veriye bakar; sapma ise bütün verileri hesaba katar.</p>

<h2>Yanıltan grafiği yakala</h2>
{sek('6')}
<p>Resimli grafikte değer iki katına çıkınca resmin hem eni hem boyu iki katına çıkarılırsa göze dört katmış gibi gelir. Grafik okurken eksenin nereden başladığına, aralıkların eşit olup olmadığına, resimlerin boyutuna ve verinin kimden toplandığına bak.</p>

<h2>Çözümlü örnekler</h2>
{ex(1,"Üç kurdelenin boyları 10, 13 ve 16 cm’dir. Her birine 5 cm eklenirse ortalama ve açıklık nasıl değişir?","Eski ortalama 39 ÷ 3 = 13, açıklık 6. Yeni boylar 15, 18, 21 cm: ortalama 54 ÷ 3 = 18, açıklık 21 − 15 = 6.","Ortalama 5 cm artar, açıklık değişmez.")}
{ex(2,"3 kişilik bir takımın sayı ortalaması 10, 2 kişilik öbür takımınki 15’tir. Beş oyuncunun ortalaması kaçtır?","Toplam sayılar 3 × 10 = 30 ve 2 × 15 = 30. Hepsi 60 sayı, 5 oyuncu: 60 ÷ 5 = 12. İki ortalamayı toplayıp ikiye bölmek yanlış olur.","12")}
{ex(3,"Üç arkadaş ip atlarken 21, 24 ve 27 kez zıplıyor. Ortalama mutlak sapma kaçtır?","Ortalama 72 ÷ 3 = 24. Uzaklıklar 3, 0 ve 3. Toplam 6, üçe bölünce 2.","2")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetindeki kutuları oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatıp yeniden yap.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et, özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Ortalama, verilerden biri olmak zorunda mı?</h3>
<p>Hayır. 2 ile 3’ün ortalaması 2,5’tir.</p>
<h3>Tepe değer birden fazla olabilir mi?</h3>
<p>Evet. İki değer aynı sayıda ve en çok tekrar ediyorsa ikisi de tepe değerdir.</p>
<h3>Veli olarak nasıl yardımcı olabilirim?</h3>
<p>Evde küçük bir veri toplayın: bir hafta boyunca akşam yemeği saatini yazın, ortancayı ve açıklığı birlikte bulun.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> dört işlem, ondalık sayılarla bölme, tablo ve sütun grafiği okuma.</p>
"""
assert ort([10,13,16])==13 and ort([15,18,21])==18 and F(3*10+2*15,5)==12 and oms([21,24,27])==2
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["7. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: nokta sütunları + çizgi ----------
o=''
for i,n in enumerate((2,4,6,3,1)):
    x=40+i*66
    o+=''.join(f'<circle cx="{x}" cy="{196-j*28}" r="12" fill="{K if i!=2 else "#4fb3c4"}"/>' for j in range(n))
o+=ln(14,218,336,218,KK,3.5)
o+=f'<path d="M40 104L106 66L172 20L238 92L304 138" fill="none" stroke="{KK}" stroke-width="3.5" stroke-linejoin="round"/>'
o+=tx(175,246,'veri → grafik → karar',19,KK)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 254" width="420" height="305" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"7. Sınıf · Matematik","baslik":"İstatistik","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"ortalama = toplam ÷ veri sayısı","tema":"lgs"}
with open('/home/claude/is/konular.lock','w') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    L=json.load(open(j,encoding='utf-8'))
    if not any(k['ad']==AD for k in L):
        t=open(j,encoding='utf-8').read().rstrip();assert t.endswith(']')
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
