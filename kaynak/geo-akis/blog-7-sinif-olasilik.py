"""7. Sınıf Teorik Olasılık: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-7-sinif-olasilik.py ; python3 araclar/gorsel.py 7-sinif-olasilik"""
import fcntl,math,os,json,re
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='7-sinif-olasilik'
ONIZ='/home/claude/is/yazi/7-sinif-olasilik/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='7. Sınıf Olasılık: Örnek Uzaydan Ayrık Olaylara'
assert len(BASLIK)<=65
K,KK,A,KOY,SR,AM='#007A91','#00525F','#d4eef2','#1d2b30','#ffe6a8','#a86400'
def P(c,f):
    c=list(c);return F(sum(1 for x in c if f(x)),len(c))

# ---------- sayısal ifadelerin denetimi ----------
DON=['vanilya','çilek','limon','kakao','karamel']
SARKI,TURKU=18,6
assert F(TURKU,SARKI)==F(1,3) and 1-F(1,3)==F(2,3)
SAY40,SAY4000=[16,6,12,6],[1012,983,1009,996]
assert sum(SAY40)==40 and sum(SAY4000)==4000
assert max(abs(F(t,4000)-F(1,4)) for t in SAY4000)<min(abs(F(t,40)-F(1,4)) for t in SAY40)
RAKAM=range(10)
assert not {n for n in RAKAM if n<3}&{n for n in RAKAM if n>6}
assert {n for n in RAKAM if n<3}&{n for n in RAKAM if n%2}=={1}
assert F(3,8)==F('0.375')
# çözümlü örnekler
assert P(range(1,26),lambda n:n>=10)==F(16,25) and 1-F(16,25)==F(9,25) and F(9,25)==F(36,100)
assert P('KKKKKK',lambda c:c=='M')==0 and P('KKKKKK',lambda c:c=='K')==1
HAYVAN=['kartal','serçe','yarasa','penguen','devekuşu','kedi','Japon balığı']
UCAN,KUS={'kartal','serçe','yarasa'},{'kartal','serçe','penguen','devekuşu'}
assert UCAN&KUS=={'kartal','serçe'} and P(HAYVAN,lambda h:h in UCAN)==F(3,7)

# ---------- şekiller (360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'

# 1 liste: örnek uzay ve içinde olay
g=tx(180,20,'Örnek uzay (5 çıktı)',16)+kut(6,32,348,150,'#fff',KK,14)
g+=f'<rect x="20" y="104" width="240" height="66" rx="14" fill="none" stroke="{AM}" stroke-width="2.4" stroke-dasharray="6 4"/>'
for i,d in enumerate(DON):
    sec=d in ('çilek','limon')
    x,y=([32,146][['çilek','limon'].index(d)],117) if sec else ([22,132,242][['vanilya','kakao','karamel'].index(d)],48)
    g+=kut(x,y,100,40,SR if sec else A,AM if sec else K,20)+tx(x+50,y+26,d,16)
g+=tx(180,204,'kesikli çerçeve: “meyveli” olayı',15,AM)
f1=sv(214,g)
# 2 istenen / tümü
g=''
for i in range(SARKI):
    x=14+(i%6)*56;y=8+(i//6)*52;sec=i<TURKU
    g+=kut(x,y,48,44,SR if sec else '#fff')+tx(x+24,y+32,'♪',25,AM if sec else K)
g+=tx(180,182,'6 türkü (sarı), toplam 18 parça',14)+tx(180,212,'olasılık = 6/18 = 1/3',19,K)
f2=sv(222,g)
# 3 tümleyen: hava kartları
g=''
def bulut(x,y):
    return (f'<path d="M{x-17} {y+4}a9 9 0 0 1 6-16a12 12 0 0 1 22 0a9 9 0 0 1 6 16z" fill="#b9cdd2" stroke="{KK}" stroke-width="1.6"/>'
            +''.join(ln(x+d,y+10,x+d-4,y+19,K,2.4) for d in (-8,3,14)))
def gunes(x,y):
    return (''.join(ln(x+11*math.cos(k*math.pi/4),y+11*math.sin(k*math.pi/4),x+18*math.cos(k*math.pi/4),y+18*math.sin(k*math.pi/4),'#e8890c',2.4) for k in range(8))
            +f'<circle cx="{x}" cy="{y}" r="8" fill="{SR}" stroke="#e8890c" stroke-width="2"/>')
for i in range(8):
    x,y=12+(i%4)*86,8+(i//4)*62
    g+=kut(x,y,76,52,'#fff')+(bulut(x+38,y+22) if i in (0,3,6) else gunes(x+38,y+26))
g+=tx(180,152,'yağmurlu 3/8  +  yağmursuz 5/8  =  1',16,K)+tx(180,176,'0,375 + 0,625 = 1',15)+tx(180,198,'%37,5 + %62,5 = %100',15)
f3=sv(208,g)
# 4 göreli sıklık: dört kartın payları
g=''
TON=[K,'#8fcbd6',SR,'#fff']
def pay(y,baslik,say):
    n=sum(say);g=tx(180,y,baslik,15);x=10
    for i,(t,renk) in enumerate(zip(say,TON)):
        w=340*t/n;v=F(t,n)
        g+=kut(round(x,1),y+10,round(w,1),38,renk,KK,2)+tx(round(x+w/2,1),y+35,'ABCD'[i],16,'#fff' if renk==K else KK)
        g+=tx(round(x+w/2,1),y+66,f'{float(v):.2f}'.replace('.',','),13)
        x+=w
    return g
g+=pay(18,'40 çekiliş',SAY40)+pay(112,'4000 çekiliş',SAY4000)+pay(206,'teorik olasılık',[1,1,1,1])
f4=sv(280,g)
# 5 ayrık / ayrık değil
def serit(y,baslik,a,b,sonuc):
    g=tx(180,y,baslik,15)
    for n in range(10):
        x=10+n*34
        ia,ib=n in a,n in b
        g+=kut(x,y+12,31,36,A if ia else '#fff',K,5)
        if ia and ib:g+=f'<path d="M{x+31} {y+12}V{y+48}H{x}Z" fill="{SR}"/>'
        elif ib:g+=kut(x,y+12,31,36,SR,AM,5)
        g+=tx(x+15.5,y+37,str(n),17)
    return g+tx(180,y+72,sonuc,14,K)
g=serit(18,'“3’ten küçük” ve “6’dan büyük”',{0,1,2},{7,8,9},'ortak rakam yok: ayrık')
g+=ln(10,108,350,108,'#a9d6de')
g+=serit(134,'“3’ten küçük” ve “tek rakam”',{0,1,2},{1,3,5,7,9},'1 ortak: ayrık değil')
f5=sv(214,g)

SEK=[('1',f1,'Beş çeşit dondurmalık örnek uzay listesi; çilek ve limon meyveli olayında'),
('2',f2,'18 parçalık listede 6 türkü; türkü çalma olasılığı 1/3'),
('3',f3,'Sekiz hava kartından üçü yağmurlu, beşi güneşli: olasılıklar toplamı 1'),
('4',f4,'A, B, C, D kartlarının 40 ve 4000 çekilişteki göreli sıklıkları ve teorik olasılık'),
('5',f5,'0’dan 9’a rakamlarda ayrık olan ve ayrık olmayan olay çiftleri')]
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="7. sınıf teorik olasılık konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Bir şeyin olup olmayacağını önceden bilemeyebilirsin, ama ne kadar mümkün olduğunu hesaplayabilirsin. Olasılık bu işe yarar. Aşağıda konuyu adım adım anlatıyorum; sonunda üç çözümlü örnek var. Konu özetini açıp okuyabilir, ardından 20 soruluk testle kendini deneyebilirsin.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Teorik Olasılık – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Teorik Olasılık – Yeni Nesil Test (PDF)</a></div>

<h2>Deney, çıktı, örnek uzay, olay</h2>
<p>Sonucu önceden kesin bilinmeyen bir işleme <strong>deney</strong> denir. Deneyin her sonucu bir <strong>çıktıdır</strong>. Bütün çıktılar <strong>örnek uzayı</strong> oluşturur. Örnek uzaydan seçtiğin çıktılar da bir <strong>olaydır</strong>.</p>
<p>Diyelim ki beş çeşit dondurmadan biri kurayla seçiliyor. Örnek uzayı aşağıdaki gibi liste ile ya da ağaç şeması ile gösterebilirsin. “Meyveli dondurma gelmesi” olayının çıktıları çilek ve limondur.</p>
{sek('1')}

<h2>Olasılık nasıl hesaplanır?</h2>
<p>Bütün çıktıların şansı eşitse şu bölmeyi yaparsın:</p>
<p><strong>Olayın olasılığı = olayın çıktı sayısı ÷ tüm çıktı sayısı</strong></p>
<p>18 parçalık bir çalma listesinde 6 türkü olsun. Sıradaki parça rastgele seçiliyorsa türkü çalma olasılığı 6/18, yani 1/3’tür.</p>
{sek('2')}

<h2>0 ile 1 arasında: kesir, ondalık, yüzde</h2>
<p>Her olasılık 0 ile 1 arasındadır. <strong>İmkânsız olayın olasılığı 0, kesin olayın olasılığı 1’dir.</strong> Aynı olasılığı üç biçimde yazabilirsin: 3/8 = 0,375 = %37,5.</p>
<p>İki olayın olasılıkları eşitse bunlara <strong>eşit olasılıklı olaylar</strong> denir. Yalnız “iki seçenek var” diye ikisine de 1/2 yazma. Önce her seçeneğin kaç çıktısı olduğuna bak.</p>

<h2>Tümleyen olay</h2>
<p>Bir olayın gerçekleşmemesi, o olayın <strong>tümleyenidir</strong>. Bir olay ile tümleyeninin olasılıkları toplamı 1’dir. Sekiz eş kartın üçünde yağmurlu, beşinde güneşli hava resmi varsa ve biri rastgele çekiliyorsa iki olasılık birbirini 1’e tamamlar.</p>
{sek('3')}

<h2>Deney sayısı artınca ne olur?</h2>
<p>Bir olayın gerçekleşme sayısını deney sayısına bölersen <strong>göreli sıklığı</strong> bulursun. Teorik olasılık ise deney yapmadan, çıktıları sayarak bulunur.</p>
<p>Üzerinde A, B, C, D yazan dört eş karttan biri çekilip geri konsun. Her harfin teorik olasılığı 1/4 = 0,25’tir. Aşağıdaki örnek denemede çekiliş sayısı artınca dört harfin göreli sıklığı da bu değere yaklaşmıştır.</p>
{sek('4')}
<p>Her denemede aynı sayılar çıkmaz. Az sayıda denemede sonuç teorik değerden çok uzak olabilir. Ayrıca kartlar önceki çekilişleri hatırlamaz.</p>

<h2>Ayrık olan ve olmayan olaylar</h2>
<p>Aynı örnek uzaydaki iki olayın ortak çıktısı yoksa bu olaylar <strong>ayrıktır</strong>. En az bir ortak çıktı varsa <strong>ayrık değildir</strong>. 0’dan 9’a kadar rakamlardan biri seçiliyor olsun:</p>
{sek('5')}
<p>Bir olay ile tümleyeni her zaman ayrıktır. Ama her ayrık çift birbirinin tümleyeni değildir: tümleyen olması için ikisi birlikte bütün çıktıları içermelidir.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Olayın adını çıktı sanmak.</li>
<li>Toplam çıktı yerine “diğer” çıktıların sayısına bölmek.</li>
<li>Her iki seçenekli durumda olasılığa 1/2 demek.</li>
<li>Art arda aynı sonuç gelince sıradakinin değişeceğini düşünmek.</li>
<li>Ayrık olayları tümleyen olaylarla karıştırmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"1’den 25’e kadar numaralı dolaplardan biri kurayla veriliyor. Numaranın tek basamaklı olma olasılığı yüzde kaçtır?","İki basamaklı numaralar 10’dan 25’e kadar 16 tanedir; olasılığı 16/25’tir. Tek basamaklı olması bunun tümleyenidir: 1 − 16/25 = 9/25 = 36/100.","%36")}
{ex(2,"Bir torbadaki eş bilyelerin hepsi kırmızıdır. Bir bilye çekiliyor. “Kırmızı gelmesi” ve “mavi gelmesi” olaylarının olasılıkları kaçtır? Bu iki olay ayrık mıdır?","Her çıktı kırmızı olduğundan kırmızı gelmesi kesin, mavi gelmesi imkânsız olaydır. İki olayın ortak çıktısı yoktur.","Olasılıklar 1 ve 0; olaylar ayrıktır")}
{ex(3,"Kartal, serçe, yarasa, penguen, devekuşu, kedi ve Japon balığı resimli yedi eş karttan biri çekiliyor. “Uçabilen hayvan” ve “kuş” olayları ayrık mıdır? Uçabilen bir hayvan gelme olasılığı kaçtır?","Uçabilenler kartal, serçe ve yarasa; kuşlar kartal, serçe, penguen ve devekuşudur. Kartal ile serçe iki olayda da vardır. 7 kartın 3’ünde uçabilen bir hayvan var.","Ayrık değildir; olasılık 3/7")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 40 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Velilere not</h2>
<p>Evde bir para ya da zarla küçük bir deney yapabilirsiniz. Çocuğunuz önce teorik olasılığı söylesin, sonra atışları sayıp göreli sıklığı hesaplasın. Sonuçların birebir tutmaması normaldir; aradaki farkı konuşmak konuyu pekiştirir.</p>

<h2>Sık sorulan sorular</h2>
<h3>Olasılık 1’den büyük çıkabilir mi?</h3>
<p>Hayır. Olayın çıktı sayısı tüm çıktı sayısını geçemez. Böyle bir sonuç bulduysan sayımını kontrol et.</p>
<h3>Teorik olasılık 1/2 ise 10 atışta tam 5 yazı mı gelir?</h3>
<p>Gelmek zorunda değil. 7 ya da 3 kez de yazı gelebilir. Atış sayısı çok arttığında yazının göreli sıklığının 0,5’e yaklaşması beklenir.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> kesirleri sadeleştirme, kesri ondalık gösterim ve yüzde olarak yazma, kat ve asal sayı.</p>
"""
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["7. Sınıf"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: sekiz eş bölmeli çark, üçü boyalı ----------
o=''
cx,cy,r=175,126,108
def nk(a,rr=r):return cx+rr*math.sin(math.radians(a)),cy-rr*math.cos(math.radians(a))
for i in range(8):
    (x0,y0),(x1,y1)=nk(i*45),nk(i*45+45)
    o+=f'<path d="M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}Z" fill="{K if i<3 else "#eaf7f9"}" stroke="{KK}" stroke-width="3" stroke-linejoin="round"/>'
o+=f'<path d="M{cx} {cy}L{nk(67,82)[0]:.1f} {nk(67,82)[1]:.1f}" stroke="#e8890c" stroke-width="8" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="11" fill="{KK}"/>'
o+=tx(318,40,'3/8',30,K)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"7. Sınıf · Matematik","baslik":"Teorik Olasılık","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"0 ≤ olasılık ≤ 1","tema":"lgs"}
with open('/home/claude/is/konular.lock','w') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    L=json.load(open(j,encoding='utf-8'))
    if not any(k['ad']==AD for k in L):
        t=open(j,encoding='utf-8').read().rstrip();assert t.endswith(']')
        open(j,'w',encoding='utf-8').write(t[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
    json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- önizleme (400 px) ----------
V=Y.replace(S+'/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
V=re.sub(r'<div class="mf-pdf" data-pdf="[^"]+"><a[^>]*>(.*?)</a></div>',r'<div style="border:2px dashed #007A91;border-radius:10px;padding:14px;margin:10px 0;text-align:center;color:#00525F;font-size:13px">PDF görüntüleyici: \1</div>',V)
open(ONIZ+'onizleme.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px;line-height:1.3">{BASLIK}</h1>{V}</body>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':400,'height':860},device_scale_factor=1.5)
    pg.goto('file://'+ONIZ+'onizleme.html');pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ+'onizleme.png',full_page=True)
    print('genişlik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
