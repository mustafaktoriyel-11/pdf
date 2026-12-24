"""8. Sınıf LGS Dönüşüm Geometrisi: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-donusum.py ; python3 araclar/gorsel.py lgs-donusum"""
import os,json,re,sys,fcntl
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
sys.path.insert(0,KOK+'kaynak/lgs-donusum-konu-ozeti');sys.dont_write_bytecode=True
from ciz import *
AD='lgs-donusum'
ONIZ='/home/claude/is/yazi/donusum/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='LGS Dönüşüm Geometrisi: Öteleme ve Yansıma Nasıl Yapılır?'
assert len(BASLIK)<=65

# ---------- çözümlü örneklerin denetimi ----------
def ot(p,a,b):return otele([p],a,b)[0]
assert 6-yy([(2,1)])[0][0]==8
A5=(5,2);B5,C5=yx([A5])[0],yy([A5])[0];assert (A5[1]-B5[1])*(A5[0]-C5[0])/2==20
assert ot((-2,6),0,-12)==yx([(-2,6)])[0]

# ---------- şekiller ----------
S1=[(1,1),(4,1),(4,2),(2,4),(1,4)]
g=Izgara(0,13,0,7,26);T=otele(S1,7,2);g.cok(S1);g.cok(T,SARI,A)
for i in (0,1,4):g.ok(S1[i],T[i],K,1.8,True,3)
g.yazi(6.5,6,'7 sağa, 2 yukarı',KK,15,dx=-40)
f1=g.svg()
g=Izgara(-8,6,-3,4,25,'eksen',pay=20);p=(4,3);q=ot(p,-9,0);r=ot(q,0,-5)
g.ok(p,q,A,3,False,5);g.ok(q,r,K,3,False,6)
g.nokta(p,'R'+nk(p),KK,4,-9);g.nokta(q,None,A);g.nokta(r,'R′'+nk(r),KK,-4,18,14,'end')
g.yazi(-3,3,'9 birim sola',A,14,dy=-9);g.yazi(-5,1,'5 aşağı',K,14,'start',dx=8,dy=-4)
f2=g.svg()
g=Izgara(0,12,0,8,27,'kare');U=[(1,5),(5,7),(3,4.5)];U=[(1,5),(5,7),(3,5)];V=yatay(U,4)
g.cz((0,4),(12,4),A,3.5);g.cok(U);g.cok(V,SARI,A)
for p,ad in ((U[0],'A'),(U[1],'B')):
    w=yatay([p],4)[0];g.cz(p,w,KOYU,1.3,True);g.nokta(p,ad,KK,-6,-6,15,'end');g.nokta(w,ad+'′',A,-6,14,15,'end')
    n=p[1]-4;g.yazi(p[0],4+n/2,f'{n} br',KK,13,'start',dx=5);g.yazi(p[0],4-n/2,f'{n} br',A,13,'start',dx=5,dy=9)
g.yazi(12,4,'d',A,17,'end',dy=-9)
f3=g.svg()
g=Izgara(-5,5,-5,5,26,'eksen',pay=20);W=[(1,1),(4,2),(2,4)]
for P_,d,r,t,x,y in ((W,DOLGU,KK,'şekil',3.6,3.6),(yy(W),SARI,A,'y eksenine göre',-3,4.4),(yx(W),'#d8f0d0','#12894f','x eksenine göre',3,-4.6)):
    g.cok(P_,d,r);g.yazi(x,y,t,r,14)
f4=g.svg()
g=Izgara(0,13,0,6,26,'nokta');F=[(1,1),(3,1),(1,4)];F1=dikey(F,4);F2=otele(F1,5,1)
g.cz((4,0),(4,5),KOYU,1.6,True);g.cok(F);g.cok(F1,'#fff',KK,2,True);g.cok(F2,SARI,A)
g.ok((7,4),(12,5),A,2.4,False,3)
for x,t in ((1.7,'şekil'),(6,'① yansıt'),(11,'② ötele')):g.yazi(x,0,t,KK,14,dy=4)
f5=g.svg()
M_=[(0,0),(2,0),(2,1),(1,3),(0,3)]
g=Izgara(0,12,0,3,27,'bos')
for i in range(4):
    P_=otele(M_,0,0) if i==0 else None
    P_=otele(M_ if i%2==0 else dikey(M_,1.5),3*i,0)
    g.cok([(3*i,0),(3*i+3,0),(3*i+3,3),(3*i,3)],'#f7fbfc','#a9d6de',1.2)
    g.cok(P_,DOLGU if i%2==0 else SARI,KK if i%2==0 else A)
f6=g.svg()
SEK=[('1',f1,'Kareli kâğıtta bir beşgenin 7 birim sağa 2 birim yukarı ötelenmesi'),
('2',f2,'Koordinat sisteminde R(4, 3) noktasının 9 birim sola, 5 birim aşağı ötelenmesi'),
('3',f3,'Yatay simetri doğrusuna göre bir üçgenin yansıması ve eşit uzaklıklar'),
('4',f4,'Bir üçgenin x ve y eksenlerine göre yansımaları'),
('5',f5,'Önce yansıma sonra öteleme uygulanan üçgen'),
('6',f6,'Bir motifin sırayla yansıtılarak yapılan süsleme şeridi')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(device_scale_factor=3)
    olc={}
    for a,s,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block;font-family:DejaVu Sans}}</style><div id="k" style="display:inline-block;padding:6px;background:#fff">{s}</div></body>')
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="8. sınıf LGS dönüşüm geometrisi konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Dönüşüm geometrisinde bir şekli kâğıdın üzerinde taşır ya da bir doğrunun karşısına geçirirsin. 8. sınıfta iki dönüşüm var: <strong>öteleme</strong> ve <strong>yansıma</strong>. İkisinde de şeklin ölçüleri değişmez. Aşağıda adım adım anlatıyorum, sonunda üç çözümlü örnek var.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Dönüşüm Geometrisi – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Dönüşüm Geometrisi – Yeni Nesil Test (PDF)</a></div>

<h2>Öteleme nedir?</h2>
<p>Bir şeklin bütün noktalarını <strong>aynı yönde ve aynı miktarda</strong> kaydırmaya öteleme denir. Kareli kâğıtta tek bir köşeyi izlemen yeter: o köşe nereye gittiyse ötekiler de aynı biçimde gider.</p>
{sek('1')}
<p>Miktarı bulurken iki şeklin arasındaki boşluğu sayma. Bir köşe ile onun görüntüsü arasını say.</p>

<h2>Koordinat sisteminde öteleme</h2>
<p>Sağa ya da sola gitmek x değerini, yukarı ya da aşağı gitmek y değerini değiştirir. a pozitif bir sayı olsun:</p>
<ul>
<li>a birim sağa: (x + a, y)</li>
<li>a birim sola: (x − a, y)</li>
<li>a birim yukarı: (x, y + a)</li>
<li>a birim aşağı: (x, y − a)</li>
</ul>
{sek('2')}

<h2>Yansıma ve simetri doğrusu</h2>
<p>Yansımada şekil, simetri doğrusunun öbür tarafında ayna görüntüsü gibi oluşur. Bir nokta ile görüntüsünü birleştiren doğru parçası <strong>simetri doğrusuna diktir</strong> ve iki uç doğruya <strong>eşit uzaklıktadır</strong>.</p>
{sek('3')}
<p>Doğrunun üzerindeki bir noktanın görüntüsü kendisidir.</p>

<h2>Eksenlere göre yansıma</h2>
<ul>
<li><strong>x eksenine göre:</strong> (x, y) → (x, −y)</li>
<li><strong>y eksenine göre:</strong> (x, y) → (−x, y)</li>
</ul>
{sek('4')}
<p>Karıştırırsan şunu düşün: x ekseninin üstünden altına geçerken sağa sola kaymazsın, bu yüzden x aynı kalır.</p>

<h2>Ardışık dönüşümler</h2>
<p>İki dönüşüm art arda yapılıyorsa ikincisini <strong>ilk görüntüye</strong> uygula. Sırayı değiştirme, çünkü sonuç farklı çıkabilir.</p>
{sek('5')}
<p>İki öteleme art arda yapılırsa tek ötelemeyle de yazılabilir. Aynı yöndeki miktarlar toplanır, zıt yöndekiler çıkarılır.</p>

<h2>Desen, motif ve süsleme</h2>
<p>Çini, seramik ve dokumalarda küçük bir motif tekrar tekrar kullanılır. Motif yönü değişmeden kayıyorsa öteleme, ayna görüntüsü oluşuyorsa yansıma vardır.</p>
{sek('6')}

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Öteleme miktarı yerine iki şekil arasındaki boşluğu saymak.</li>
<li>x eksenine göre yansımada x’in işaretini değiştirmek.</li>
<li>Yatay simetri doğrusunda sağa sola saymak.</li>
<li>Yönü ters dönen görüntüyü eş değil sanmak.</li>
<li>Ardışık işlemlerde sırayı değiştirmek.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"A(2, 1) ve B(6, 1) noktalarını birleştiren AB doğru parçası y eksenine göre yansıtılıyor. B ile A′ arasındaki uzaklık kaç birimdir?","A′ noktası (−2, 1) olur. B ile A′ aynı yatay çizgidedir; x değerleri 6 ve −2’dir. Aradaki uzaklık 6 + 2 = 8 birimdir.","8 birim")}
{ex(2,"A(5, 2) noktasının x eksenine göre görüntüsü B, y eksenine göre görüntüsü C noktasıdır. ABC üçgeninin alanı kaç birimkaredir?","B(5, −2) ve C(−5, 2) olur. AB kenarı 4 birim, AC kenarı 10 birimdir ve birbirine diktir. Alan 4 · 10 : 2 = 20 birimkaredir.","20 birimkare")}
{ex(3,"N(−2, 6) noktasının x eksenine göre görüntüsüne yalnız öteleme ile ulaşmak istersen N’yi nasıl ötelemelisin?","Yansımayla görüntü (−2, −6) olur. x değişmemiş, y 6’dan −6’ya inmiştir. Aradaki fark 12 birimdir.","12 birim aşağı")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Kareli kâğıda bir şekil çiz; ötele, sonra bir doğruya göre yansıt.</li>
<li>Konu özetinde her kutunun “Sen dene” sorularını çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Yanlışlarında şekli yeniden çizip köşeleri tek tek say.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Yansımada şeklin alanı değişir mi?</h3>
<p>Hayır. Görüntü, şekle eştir; kenar uzunlukları, açılar, çevre ve alan aynı kalır. Değişen yalnız yön ve konumdur.</p>
<h3>Dönme dönüşümü bu konuya dahil mi?</h3>
<p>8. sınıf programında bu konu öteleme ve yansıma ile sınırlıdır.</p>
<h3>Simetri doğrusu her zaman eksen mi olur?</h3>
<p>Hayır. Herhangi bir doğru olabilir. Kural yine aynıdır: dik say, eşit uzaklıkta işaretle.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> koordinat sisteminde sıralı ikili, tam sayılarda toplama ve çıkarma, simetri doğrusu.</p>
"""
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: motif, yansıması ve ötelemesi ----------
def cok(P_,x0,f):
    return '<polygon points="'+' '.join(f'{x0+x*24:g},{200-y*24:g}' for x,y in P_)+f'" fill="{f}" stroke="{KK}" stroke-width="3" stroke-linejoin="round"/>'
B_=[(0,0),(1,0),(1,2),(3,3),(1,5),(0,5)]
o=''.join(f'<line x1="{14+i*24}" y1="56" x2="{14+i*24}" y2="224" stroke="#cfe3e7" stroke-width="1"/>' for i in range(15))
o+=''.join(f'<line x1="14" y1="{56+j*24}" x2="350" y2="{56+j*24}" stroke="#cfe3e7" stroke-width="1"/>' for j in range(8))
B1=B_;B2=dikey(B_,4)
o+=cok(B1,38,'#4fb3c4')+cok(B2,38,'#ffd58a')+cok(otele(B1,9,0),38,'#4fb3c4')
o+=f'<line x1="134" y1="50" x2="134" y2="230" stroke="{K}" stroke-width="3.5" stroke-dasharray="9 6"/>'
o+=f'<path d="M50 42Q158 0 262 40" fill="none" stroke="{KK}" stroke-width="3.5"/><path d="M270 44l-17 -2l9 -13z" fill="{KK}"/>'
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 360 248" width="420" height="290" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Dönüşüm Geometrisi","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"(<i>x</i>, <i>y</i>) → (<i>x</i>, −<i>y</i>)","tema":"lgs"}
with open('/home/claude/is/konular.lock','w') as kl:
    fcntl.flock(kl,fcntl.LOCK_EX)
    L=json.load(open(j,encoding='utf-8'))
    if not any(k['ad']==AD for k in L):
        s_=open(j,encoding='utf-8').read().rstrip();assert s_.endswith(']')
        open(j,'w',encoding='utf-8').write(s_[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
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
