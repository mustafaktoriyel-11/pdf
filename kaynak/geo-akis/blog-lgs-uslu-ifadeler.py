"""8. Sınıf LGS Üslü İfadeler: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-uslu-ifadeler.py ; python3 araclar/gorsel.py lgs-uslu-ifadeler"""
import os,json,re
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='lgs-uslu-ifadeler'
ONIZ='/home/claude/is/yazi/'
BASLIK='LGS Üslü İfadeler: Negatif Üsten Bilimsel Gösterime'
assert len(BASLIK)<=65
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
def d(x):return F(x.replace(' ','').replace(',','.'))
T=F(10)

# ---------- sayısal ifadelerin denetimi ----------
assert [(-7)**n for n in (1,2,3,4)]==[-7,49,-343,2401]
assert (-11)**2==121 and -(11**2)==-121
assert [F(6)**n for n in (2,1,0,-1,-2)]==[36,6,1,F(1,6),F(1,36)]
assert F(17)**0==1 and F(2,7)**-2==F(49,4) and F(7,2)**2==F(49,4)
assert 11**2*11**3==11**5 and F(11)**6*F(11)**-4==121 and F(13)**8/F(13)**9==F(1,13)
assert (11**3)**2==11**6 and 25**3*4**3==100**3==10**6 and F(18**4,6**4)==81==3**4
assert 2**3+2**3==2**4
assert d('5083,06')==5*T**3+8*T+3+6*T**-2
assert 81*T**3==d('8,1')*T**4==810*T**2==81000
assert d('93000')==d('9,3')*T**4 and d('0,00000064')==d('6,4')*T**-7
assert d('6,5')*T**-9>8*T**-10 and d('2,4')*T**5<d('4,2')*T**5
assert F(9)**4*F(3)**-5==27 and 9**4==3**8
assert 2*T**4*5*T**-5==1 and 30*1==30
x,y,z=d('0,52')*T**6,d('4,8')*T**5,61*T**4
assert (x,y,z)==(d('5,2')*T**5,d('4,8')*T**5,d('6,1')*T**5) and y<x<z

# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def us(a,n,b=17):
    return f'{a}<tspan dy="{-b*.42:.1f}" font-size="{b*.72:.1f}">{str(n).replace("-","−")}</tspan><tspan dy="{b*.42:.1f}">&#8203;</tspan>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'

# 1 işaret
g=''
for i,(v,) in enumerate([('−7',),('49',),('−343',),('2401',)]):
    n=i+1;x=6+i*88;cift=n%2==0
    g+=kut(x,8,84,86,K if cift else '#fff')
    r='#fff' if cift else KK
    g+=tx(x+42,37,us('(−7)',n,18),18,r)+tx(x+42,66,v,19,r)+tx(x+42,86,'pozitif' if cift else 'negatif',12,r)
f1=sv(102,g)
# 2 merdiven
g=''
for i,(n,v) in enumerate([(2,'36'),(1,'6'),(0,'1'),(-1,'1/6'),(-2,'1/36')]):
    y=8+i*52
    g+=kut(70,y,200,40,A if n>=0 else '#fff')+tx(125,y+27,us(6,n,20),20)+tx(170,y+26,'=',18)+tx(218,y+26,v,19)
    if i<4:
        g+=f'<path d="M278 {y+22}q30 26 0 48" fill="none" stroke="{K}" stroke-width="2"/><path d="M274 {y+72}l12 -9l1 10z" fill="{K}"/>'+tx(326,y+51,': 6',16,K)
    g+=tx(35,y+26,f'üs {str(n).replace("-","−")}',13,'#4b6a72')
f2=sv(264,g)
# 3 aynı taban / kuvvetin kuvveti
def kutucuk(x,y):return kut(x,y,44,34,A,K,6)+tx(x+22,y+23,'11',16)
g=tx(180,20,us(11,2,18)+' · '+us(11,3,18)+' = '+us(11,5,18),18)
for i,x in enumerate((48,96,168,216,264)):g+=kutucuk(x,34)
g+=tx(154,57,'·',22)
g+=tx(94,90,'2 tane',13,K)+tx(238,90,'3 tane',13,K)
g+=ln(10,108,350,108,'#a9d6de')+tx(180,134,'('+us(11,3,18)+')'+us('',2,18)+' = '+us(11,6,18),18)
for x in (20,66,112,204,250,296):g+=kutucuk(x,148)
g+=tx(180,171,'·',22)+tx(88,204,'3 tane',13,K)+tx(272,204,'3 tane',13,K)+tx(180,226,'2 grup, toplam 2 · 3 = 6 tane 11',14)
f3=sv(236,g)
# 4 çözümleme tablosu
g=''
for i,(r,n) in enumerate(zip('508306',(3,2,1,0,-1,-2))):
    x=4+i*58+(8 if n<0 else 0);bos=r=='0'
    g+=kut(x,8,52,50,'#fff' if bos else A)+tx(x+26,43,r,26,'#8aa3a9' if bos else KK)+tx(x+26,84,us(10,n,17),17,K)
g+=tx(236,52,',',30,KOY)
g+=tx(119,108,'tam kısım',13,'#4b6a72')+tx(302,108,'ondalık kısım',13,'#4b6a72')
f4=sv(118,g)
# 5 virgül kaydırma
def kaydir(y,rakamlar,eski,yeni,sonuc,etiket):
    w=28;x0=180-w*len(rakamlar)/2
    g=''.join(tx(x0+i*w+w/2,y,r,24) for i,r in enumerate(rakamlar))
    a,b=x0+eski*w,x0+yeni*w
    adim=abs(eski-yeni);s=1 if yeni>eski else -1
    for k in range(adim):
        p=a+s*k*w;q=p+s*w
        g+=f'<path d="M{p} {y+9}Q{(p+q)/2} {y+27} {q} {y+9}" fill="none" stroke="{K}" stroke-width="2"/>'
    g+=f'<circle cx="{a}" cy="{y+4}" r="3.5" fill="#8aa3a9"/><circle cx="{b}" cy="{y+4}" r="4.5" fill="{K}"/>'
    return g+tx(180,y+43,etiket,13,'#4b6a72')+tx(180,y+68,sonuc,18)
g=kaydir(30,'93000',5,1,'93 000 = 9,3 · '+us(10,4,18),'virgül 4 basamak sola: üs 4')
g+=ln(10,112,350,112,'#a9d6de')
g+=kaydir(146,'000000064',1,8,'0,000 000 64 = 6,4 · '+us(10,-7,18),'virgül 7 basamak sağa: üs −7')
f5=sv(224,g)
# 6 karşılaştırma (Örnek 3'ten bağımsız)
def satir(y,a,n,b,m,isaret,neden):
    return (kut(20,y,130,40)+tx(85,y+27,a+' · '+us(10,n,18),18)+tx(180,y+29,isaret,24,K)
            +kut(210,y,130,40,'#fff')+tx(275,y+27,b+' · '+us(10,m,18),18)+tx(180,y+60,neden,13,'#4b6a72'))
g=satir(8,'6,5',-9,'8',-10,'&gt;','üsler farklı: −9, −10’dan büyük')+satir(92,'2,4',5,'4,2',5,'&lt;','üsler eşit: 2,4 sayısı 4,2’den küçük')
f6=sv(164,g)

SEK=[('1',f1,'(−7) sayısının 1, 2, 3 ve 4. kuvvetleri: tek üste sonuç negatif, çift üste pozitif'),
('2',f2,'6 sayısının 2, 1, 0, −1 ve −2. kuvvetleri; her basamakta sonuç 6’ya bölünüyor'),
('3',f3,'Aynı tabanda çarpmada üslerin toplanması, kuvvetin kuvvetinde üslerin çarpılması'),
('4',f4,'5083,06 sayısının basamak tablosu ve her basamağın 10’un kuvveti'),
('5',f5,'93 000 ve 0,000 000 64 sayılarında virgülün kaydırılması'),
('6',f6,'Bilimsel gösterimle yazılmış sayıların karşılaştırılması')]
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
def s(a,n):return f'{a}<sup>{str(n).replace("-","−")}</sup>'
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="8. sınıf LGS üslü ifadeler konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Üslü ifadeler, aynı sayının tekrar tekrar çarpılmasını kısaca yazmanın yoludur. Kuralları ezberlemeden önce nereden geldiklerini görürsen karıştırman zorlaşır. Aşağıda konuyu adım adım anlatıyorum; sonunda üç çözümlü örnek var. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Üslü İfadeler – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Üslü İfadeler – Yeni Nesil Test (PDF)</a></div>

<h2>Üs neyi anlatır, işaret nasıl bulunur?</h2>
<p>{s('a','n')} yazımında <strong>a tabandır, n üstür</strong>. n pozitif tam sayıysa a sayısını n kez yan yana çarparsın. Taban negatifse eksi çarpanlar ikişer ikişer eşleşip artı yapar. Bu yüzden <strong>çift üs pozitif, tek üs negatif</strong> sonuç verir.</p>
{sek('1')}
<p>Parantez çok önemlidir. {s('(−11)',2)} = 121 olur, çünkü karesi alınan sayı −11’dir. −{s(11,2)} = −121 olur, çünkü üs yalnız 11’e aittir ve eksi sonradan gelir.</p>

<h2>Sıfır ve negatif üs</h2>
<p>Üssü 1 azalttığında sonuç tabana bölünür. Bunu sürdürürsen 0. kuvvette 1’e, ardından kesirlere ulaşırsın.</p>
{sek('2')}
<p>a sıfırdan farklı olmak üzere <strong>{s('a',0)} = 1</strong> ve <strong>{s('a','-n')} = 1/{s('a','n')}</strong> olur. Örneğin {s(17,0)} = 1’dir. Taban kesirse ters çevirip üssü pozitif yaparsın: {s('(2/7)',-2)} = {s('(7/2)',2)} = 49/4.</p>
<p>Negatif üs, sayıyı negatif yapmaz. Yalnızca tabanı ters çevirir.</p>

<h2>Üs kuralları</h2>
<p>Kuralı unutursan üslü ifadeleri açık açık yaz ve çarpanları say.</p>
{sek('3')}
<ul>
<li><strong>Aynı taban, çarpma:</strong> üsler toplanır. {s(11,6)} · {s(11,-4)} = {s(11,2)} = 121</li>
<li><strong>Aynı taban, bölme:</strong> paydaki üsten paydadaki üs çıkarılır. {s(13,8)} : {s(13,9)} = {s(13,-1)} = 1/13</li>
<li><strong>Kuvvetin kuvveti:</strong> üsler çarpılır. {s('('+s(11,3)+')',2)} = {s(11,6)}</li>
<li><strong>Aynı üs, çarpma:</strong> tabanlar çarpılır. {s(25,3)} · {s(4,3)} = {s(100,3)} = {s(10,6)}</li>
<li><strong>Aynı üs, bölme:</strong> tabanlar bölünür. {s(18,4)} : {s(6,4)} = {s(3,4)} = 81</li>
</ul>
<p>Bu kurallar <strong>toplama için geçerli değildir</strong>. {s(2,3)} + {s(2,3)} işleminde iki tane {s(2,3)} vardır; sonuç 2 · {s(2,3)} = {s(2,4)} olur, {s(2,6)} olmaz.</p>

<h2>Ondalık gösterimi çözümleme</h2>
<p>Her rakamı bulunduğu basamağın 10 kuvvetiyle çarpar, sonra hepsini toplarsın. Virgülün solundaki ilk basamak {s(10,0)}, sağındaki ilk basamak {s(10,-1)} ile gösterilir.</p>
{sek('4')}
<p><strong>5083,06 = 5 · {s(10,3)} + 8 · {s(10,1)} + 3 · {s(10,0)} + 6 · {s(10,-2)}</strong></p>
<p>Rakamı 0 olan basamakları yazmasan da olur. Ama yerlerini unutma; aksi hâlde sonraki üsleri kaydırırsın.</p>

<h2>Aynı sayıyı farklı 10 kuvvetleriyle yazma</h2>
<p>Bir çarpanı 10’a bölersen öbür çarpanı 10 ile çarpmalısın. Böylece değer aynı kalır:</p>
<p><strong>81 · {s(10,3)} = 8,1 · {s(10,4)} = 810 · {s(10,2)}</strong></p>
<p>Kısa kontrol: öndeki sayı küçüldüyse üs büyümeli, öndeki sayı büyüdüyse üs küçülmeli.</p>

<h2>Bilimsel gösterim</h2>
<p>Çok büyük ya da çok küçük pozitif sayılar <strong>a · {s(10,'n')}</strong> biçiminde yazılır. Burada <strong>1 ≤ a &lt; 10</strong> olmalı ve n bir tam sayı olmalıdır. Virgülü, a sayısı bu aralığa girene kadar kaydır.</p>
{sek('5')}

<h2>Büyüklükleri karşılaştırma</h2>
<p>İki sayı da bilimsel gösterimle yazılmışsa <strong>önce 10’un üslerine bak</strong>. Üssü büyük olan sayı daha büyüktür. Üsler eşitse öndeki a sayılarını karşılaştır.</p>
{sek('6')}
<p>Sayılar bilimsel gösterimle verilmemişse önce hepsini bu biçime çevir. Yalnız öndeki sayıya bakmak seni yanıltır.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Parantezli ve parantezsiz negatif tabanı aynı sanmak.</li>
<li>Negatif üs görünce sonucun başına eksi koymak.</li>
<li>Aynı tabanlı çarpmada üsleri toplamak yerine çarpmak.</li>
<li>Toplama işleminde üs kurallarını kullanmak.</li>
<li>Bilimsel gösterimde a sayısını 10 ya da daha büyük bırakmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,f"{s(9,4)} · {s(3,-5)} işleminin sonucu kaçtır?",f"Önce tabanları eşitle: 9 = {s(3,2)} olduğundan {s(9,4)} = {s(3,8)} olur. Aynı tabanda çarpmada üsler toplanır: {s(3,8)} · {s(3,-5)} = {s(3,3)}.","27")}
{ex(2,f"Damlatan bir musluktan günde 2 · {s(10,4)} damla su akıyor. Bir damla 5 · {s(10,-5)} litre ise 30 günde kaç litre su boşa gider?",f"Bir günde 2 · {s(10,4)} · 5 · {s(10,-5)} = 10 · {s(10,-1)} = 1 litre su akar. 30 günde 30 · 1 = 30 litre olur.","30 litre")}
{ex(3,f"A = 0,52 · {s(10,6)}, B = 4,8 · {s(10,5)} ve C = 61 · {s(10,4)} sayılarını küçükten büyüğe sırala.",f"Hepsini bilimsel gösterimle yaz: A = 5,2 · {s(10,5)}, B = 4,8 · {s(10,5)}, C = 6,1 · {s(10,5)}. Üsler eşit olduğu için 4,8; 5,2 ve 6,1 sayılarını karşılaştırırsın.","B &lt; A &lt; C")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Üs negatifse sonuç da negatif mi olur?</h3>
<p>Hayır. Sonucun işaretini tabanın işareti ve üssün tek ya da çift olması belirler. Pozitif bir tabanın her tam sayı kuvveti pozitiftir.</p>
<h3>Sıfırın sıfırıncı kuvveti 1 midir?</h3>
<p>Hayır, {s(0,0)} tanımsızdır. “Sıfırıncı kuvvet 1’dir” kuralı sıfırdan farklı tabanlar içindir.</p>
<h3>Tabanlar farklıysa ne yapmalıyım?</h3>
<p>Önce tabanları aynı sayının kuvveti olarak yazmayı dene. Bu olmuyorsa ve üsler aynıysa tabanları çarp ya da böl.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> tam sayılarda çarpma ve işaret kuralları, kesrin çarpmaya göre tersi, ondalık gösterimde basamak adları.</p>
"""
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: 3⁰, 3¹, 3², 3³ kare sayısı ----------
o=''
def blok(x0,y0,sut,sat,h=16):
    return ''.join(f'<rect x="{x0+i*h}" y="{y0+j*h}" width="{h-2}" height="{h-2}" rx="2.5" fill="{K if (i//3)%2==0 else "#4fb3c4"}"/>' for i in range(sut) for j in range(sat))
for n,(x,sut,sat) in enumerate([(14,1,1),(58,1,3),(108,3,3),(196,9,3)]):
    assert sut*sat==3**n
    o+=blok(x,170-sat*16,sut,sat)
    cx=x+sut*8-1
    o+=tx(cx,205,us(3,n,28),28,KK)+tx(cx,234,str(3**n),20,K)
o+=f'<path d="M30 74Q180 18 318 82" fill="none" stroke="{KK}" stroke-width="3.5"/><path d="M325 87l-17 -2l9 -13z" fill="{KK}"/>'+tx(178,32,'her adımda 3 katı',20,KK)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Üslü İfadeler","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"<i>a</i><sup>−<i>n</i></sup> = 1 / <i>a</i><sup><i>n</i></sup>","tema":"lgs"}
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
