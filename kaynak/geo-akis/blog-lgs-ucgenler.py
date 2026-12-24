"""8. Sınıf LGS Üçgenler: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-ucgenler.py ; python3 araclar/gorsel.py lgs-ucgenler"""
import os,sys,json,re,fcntl
from math import isqrt,sqrt
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
sys.path.insert(0,KOK+'kaynak/lgs-ucgenler-konu-ozeti');sys.dont_write_bytecode=True
from cizim import *
AD='lgs-ucgenler'
ONIZ='/home/claude/is/yazi/ucgenler/';os.makedirs(ONIZ,exist_ok=True)
BASLIK='LGS Üçgenler: Üçgen Eşitsizliğinden Pisagor Bağıntısına'
assert len(BASLIK)<=65

def sv(h,*g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{"".join(g)}</svg>'
def tam(x):
    r=isqrt(x);assert r*r==x;return r
def olur(a,b,c):return a+b>c and a+c>b and b+c>a

# 1 yardımcı elemanlar (her biri ayrı köşeden)
gA,gB,gC=(3.5,6),(0,0),(10,0)
H,M,N=izdusum(gA,gB,gC),orta(gA,gC),aciortay_ayagi(gC,gA,gB)
a,b,c,h,m,n=sigdir([gA,gB,gC,H,M,N],28,28,304,160);o=agirlik([a,b,c])
f1=sv(240,cok([a,b,c]),cz(a,h,A,2.5),cz(b,m,K,2.5),cz(c,n,KOYU,2.5),dik_isaret(h,a,c,9),cizgicik(a,m),cizgicik(m,c),
      yay(c,a,n,38),yay(c,n,b,46),kose(a,o,'A'),kose(b,o,'B'),kose(c,o,'C'),
      yazi(h[0],h[1]+19,'H',15,A),yazi(m[0]+12,m[1]-4,'M',15,K),yazi(n[0]-13,n[1],'N',15,KOYU),
      yazi(60,232,'[AH] yükseklik',12,A),yazi(182,232,'[BM] kenarortay',12,K),yazi(303,232,'[CN] açıortay',12,KOYU))
# 2 eşitsizlik: 4 ve 6 ile üçüncü kenar
assert [x for x in range(1,30) if olur(4,6,x)]==list(range(3,10))
X=lambda v:30+v*27
g=[cz((X(0),62),(X(11),62),KOYU,1.6),cz((X(2),62),(X(10),62),K,9)]
for v in range(12):g+=[cz((X(v),56),(X(v),68),KOYU,1.4),yazi(X(v),90,str(v),14,KOYU)]
g+=[f'<circle cx="{X(v)}" cy="62" r="7" fill="#fff" stroke="{K}" stroke-width="3"/>' for v in (2,10)]
g+=[yazi(180,24,'İki kenar 4 ve 6 ise üçüncü kenar x:',14),yazi(180,120,'2 &lt; x &lt; 10',18,K)]
f2=sv(132,*g)
# 3 kenar - açı
gA,gB,gC=acilardan(10,84,51)
a,b,c=sigdir([gA,gB,gC],60,28,240,155);o=agirlik([a,b,c])
assert uzak(gB,gC)>uzak(gA,gC)>uzak(gA,gB)
f3=sv(232,cok([a,b,c]),cz(b,c,'#c0392b',5),yay(a,b,c,24,'84°','#c0392b',14,16),yay(b,a,c,34,'51°',A,14,16),yay(c,a,b,26,'45°',KK,14,16),
      kose(a,o,'A'),kose(b,o,'B'),kose(c,o,'C'),yazi(180,224,'en büyük açı 84° → en uzun kenar [BC]',13))
# 4 çizim bilgileri
g=[]
for i,(ad,alt) in enumerate((('KKK','üç kenar'),('KAK','iki kenar, ara açı'),('AKA','bir kenar, iki açı'))):
    x=6+i*120
    p,q,r=(x+8,100),(x+100,100),(x+38,36)
    g+=[cok([p,q,r],ACIK,SOLUK,1.5),yazi(x+54,20,ad,15),yazi(x+54,128,alt,11)]
    if ad=='KKK':g+=[cz(p,q,A,4),cz(q,r,A,4),cz(r,p,A,4)]
    elif ad=='KAK':g+=[cz(p,q,A,4),cz(p,r,A,4),yay(p,q,r,18,renk=A)]
    else:g+=[cz(p,q,A,4),yay(p,q,r,18,renk=A),yay(q,p,r,18,renk=A)]
f4=sv(138,*g)
# 5 Pisagor: 15, 8, 17
gV,gP,gQ=(0,0),(15,0),(0,8)
assert tam(15**2+8**2)==17
u=(8,15) # hipotenüsün dış normali
kareler=[[gV,gP,(15,-15),(0,-15)],[gQ,gV,(-8,0),(-8,8)],[gP,gQ,(8,23),(23,15)]]
tum=[p for k in kareler for p in k]
e=sigdir(tum,20,10,320,320)
it=iter(e);S=[[next(it) for _ in range(4)] for k in kareler]
g=[cok(S[0],DOLGU),cok(S[1],ACIK),cok(S[2],AA,A),cok([S[0][0],S[0][1],S[1][0]],'#fff',KK,2.5),dik_isaret(S[0][0],S[0][1],S[1][0],9)]
for s,m_,r in zip(S,('15² = 225','8² = 64','17² = 289'),(KK,KK,A)):
    q=agirlik(s);g.append(yazi(q[0],q[1]+5,m_,14 if '64' in m_ else 16,r))
f5=sv(340,*g)
# 6 koordinat
P_,R_=(-2,3),(2,-4)
assert (R_[0]-P_[0])**2+(R_[1]-P_[1])**2==65
T=lambda x,y:(160+x*26,110-y*26)
g=[cz(T(x,-5),T(x,4),'#cfe6ea',1) for x in range(-4,5)]+[cz(T(-4,y),T(4,y),'#cfe6ea',1) for y in range(-5,5)]
g+=[cz(T(-4,0),T(4.4,0),KOYU,1.4),cz(T(0,-5),T(0,4),KOYU,1.4),yazi(T(4.4,0)[0]+9,T(0,0)[1]+4,'x',13,KOYU),yazi(T(0,4)[0]+10,T(0,4)[1]+6,'y',13,KOYU)]
p,r,k=T(*P_),T(*R_),T(P_[0],R_[1])
g+=[cz(p,k,A,3),cz(k,r,A,3),cz(p,r,K,3.5),dik_isaret(k,p,r),nokta(p,K,5),nokta(r,K,5),yazi(p[0]+2,p[1]-10,'P(−2, 3)',14,K),
    yazi(r[0]+10,r[1]+5,'R(2, −4)',14,K,'start'),yazi(k[0]-9,(p[1]+k[1])/2+5,'7',16,A),yazi((k[0]+r[0])/2-16,k[1]+22,'4',16,A)]
f6=sv(250,*g)

SEK=[('1',f1,'ABC üçgeninde A köşesinden yükseklik, B köşesinden kenarortay, C köşesinden açıortay'),
('2',f2,'Kenarları 4 ve 6 olan üçgende üçüncü kenarın 2 ile 10 arasında olduğunu gösteren sayı doğrusu'),
('3',f3,'Açıları 84, 51 ve 45 derece olan üçgende en büyük açının karşısındaki en uzun kenar'),
('4',f4,'Üçgen çizmek için yeterli bilgi türleri: KKK, KAK ve AKA'),
('5',f5,'Kenarları 8, 15 ve 17 olan dik üçgenin kenarlarına çizilmiş kareler'),
('6',f6,'P(−2, 3) ve R(2, −4) noktaları arasındaki uzaklığın dik üçgenle bulunması')]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(device_scale_factor=3)
    olc={}
    for a,s,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:6px;background:#fff">{s}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[s[2] for s in SEK if s[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:480px;height:auto;border-radius:12px" /></p>'

# ---------- örneklerin denetimi ----------
assert len([a for a in range(1,15) if 15-2*a>0 and olur(a,a,15-2*a)])==4
assert [x for x in range(1,30) if olur(7,5,x) and x>7]==[8,9,10,11]
assert tam(37**2-12**2)==35

# ---------- yazı ----------
S='https://pdf.mustafaktoriyel.com'
OZ,TS=f'{AD}-konu-ozeti',f'{AD}-yeni-nesil-test'
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="8. sınıf LGS üçgenler konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>8. sınıfta üçgenler konusu birkaç ayrı fikirden oluşur: köşeden çizilen özel doğru parçaları, hangi uzunluklarla üçgen kurulabileceği, açı ve kenar ilişkisi, üçgen çizimi ve Pisagor bağıntısı. Aşağıda hepsini sırayla anlatıyorum; sonunda üç çözümlü örnek var. Önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Üçgenler – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Üçgenler – Yeni Nesil Test (PDF)</a></div>

<h2>Kenarortay, açıortay ve yükseklik</h2>
<p>Üçünün de bir ucu üçgenin köşesindedir; farkları neyi böldükleridir.</p>
{sek('1')}
<ul>
<li><strong>Kenarortay</strong>, karşı kenarın orta noktasına gider.</li>
<li><strong>Açıortay</strong>, köşedeki açıyı iki eş açıya ayırır.</li>
<li><strong>Yükseklik</strong>, karşı kenara ya da o kenarın uzantısına dik iner.</li>
</ul>
<p>İkizkenar üçgende, eş kenarların birleştiği tepe köşesinden tabana çizilen üçü aynı doğru parçasıdır. Eşkenar üçgende bu her köşede olur. Dik üçgende iki dik kenar aynı zamanda yüksekliktir. Geniş açılı üçgende bazı yükseklikler üçgenin dışına düşer.</p>

<h2>Üçgen eşitsizliği</h2>
<p>Her üç uzunluk üçgen oluşturmaz. Bir kenar, diğer ikisinin toplamından küçük, farkından büyük olmalıdır: <strong>|b − c| &lt; a &lt; b + c</strong>.</p>
{sek('2')}
<p>Uç değerler dahil değildir. x tam 10 ya da tam 2 olursa üç köşe aynı doğru üzerine gelir ve üçgen oluşmaz.</p>

<h2>Kenar ve karşısındaki açı</h2>
<p>Bir üçgende büyük açının karşısında uzun kenar, küçük açının karşısında kısa kenar bulunur. Sıralama için önce üçüncü açıyı bul; üç açının toplamı 180°’dir.</p>
{sek('3')}

<h2>Üçgen çizmek için hangi bilgiler yeter?</h2>
<p>Üç kenar, iki kenar ile aralarındaki açı ya da bir kenar ile iki ucundaki açı verilirse üçgenin biçimi ve büyüklüğü belli olur.</p>
{sek('4')}
<p>Yalnız üç açı verilirse aynı biçimde ama farklı büyüklükte pek çok üçgen çizebilirsin.</p>

<h2>Pisagor bağıntısı</h2>
<p>Dik üçgende 90°’lik açının karşısındaki en uzun kenara <strong>hipotenüs</strong> denir. Dik kenarların kareleri toplamı hipotenüsün karesine eşittir: <strong>a² + b² = c²</strong>.</p>
{sek('5')}
<p>Şekilde küçük iki karenin alanları toplamı 225 + 64 = 289 olur; bu da büyük karenin alanıdır. Bağıntıyı tersinden de kullanabilirsin: en uzun kenarın karesi diğer ikisinin kareleri toplamına eşitse üçgen dik üçgendir.</p>

<h2>Koordinat düzleminde uzaklık</h2>
<p>İki nokta arasındaki eğik uzaklığı bulmak için eksenlere paralel çizgilerle bir dik üçgen kur. Yatay ve dikey farkları say, sonra Pisagor bağıntısını uygula.</p>
{sek('6')}
<p>Burada yatay fark 4, dikey fark 7’dir. Buradan |PR|² = 16 + 49 = 65 ve |PR| = √65 birim olur.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Kenarortay ile açıortayı karıştırmak.</li>
<li>Üçgen eşitsizliğinde uç değerleri de kabul etmek.</li>
<li>En uzun kenarı, en büyük açının köşesine değen kenarlardan seçmek.</li>
<li>Hipotenüsü bulurken kenarları doğrudan toplamak.</li>
<li>Dik üçgen olmayan bir üçgende Pisagor bağıntısını kullanmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Çevresi 15 cm ve kenar uzunlukları tam sayı olan kaç farklı ikizkenar üçgen çizilebilir?","Eş kenarlar a ise üçüncü kenar 15 − 2a olur ve 15 − 2a &lt; 2a olmalıdır. a = 4, 5, 6, 7 için üçüncü kenar 7, 5, 3, 1 cm bulunur.","4 farklı üçgen")}
{ex(2,"ABC üçgeninde |AB| = 7 cm ve |BC| = 5 cm’dir. En büyük açı B köşesindeyse ve |AC| tam sayıysa |AC| kaç farklı değer alabilir?","En büyük açının karşısında en uzun kenar bulunur, yani |AC| &gt; 7. Üçgen eşitsizliğinden |AC| &lt; 7 + 5 = 12. Değerler 8, 9, 10 ve 11’dir.","4 farklı değer")}
{ex(3,"37 dm boyundaki bir merdiven duvara dayanmıştır. Alt ucu duvardan 12 dm uzaktaysa üst ucu yerden kaç dm yüksektedir?","Duvar ile yer diktir, merdiven hipotenüstür: 37² − 12² = 1369 − 144 = 1225. √1225 = 35.","35 dm")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutunun şeklini incele, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Hipotenüs her zaman en uzun kenar mıdır?</h3>
<p>Evet. Dik üçgende en büyük açı 90°’dir, karşısındaki kenar da en uzun kenardır.</p>
<h3>Üçgen eşitsizliğinde üç toplamı da denemek gerekir mi?</h3>
<p>Üç uzunluk belliyse en kısa ikisinin toplamı en uzundan büyük mü diye bakman yeter.</p>
<h3>Ölçerek cevap bulabilir miyim?</h3>
<p>Hayır. Soru şekilleri ölçekli olmayabilir; açı ve uzunluk bilgilerinden hesapla.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> üçgenin iç açıları toplamı, tam kare sayılar ve karekök, koordinat düzleminde nokta işaretleme.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: dik üçgen ve kenar kareleri (8-15-17 dışı oran: 3'e 2) ----------
v,pp,q=(0,0),(6,0),(0,4)
kk=[[v,pp,(6,-6),(0,-6)],[q,v,(-4,0),(-4,4)],[pp,q,(4,10),(10,6)]]
assert sum((x-y)**2 for x,y in zip((4,10),q))==6**2+4**2
e=sigdir([p for k in kk for p in k],20,8,310,232);it=iter(e);Z=[[next(it) for _ in range(4)] for k in kk]
o=cok(Z[0],'#b9dfe6',KK,3)+cok(Z[1],DOLGU,KK,3)+cok(Z[2],AA,A,3)+cok([Z[0][0],Z[0][1],Z[1][0]],'#fff',KK,3.5)+dik_isaret(Z[0][0],Z[0][1],Z[1][0],12)
for s_,m_ in zip(Z,('a²','b²','c²')):
    c_=agirlik(s_);o+=yazi(c_[0],c_[1]+10,m_,28,KK)
o=o.replace('font-family="DejaVu Sans"','font-family="R"')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Üçgenler","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"<i>a</i><sup>2</sup> + <i>b</i><sup>2</sup> = <i>c</i><sup>2</sup>","tema":"lgs"}
with open('/home/claude/is/konular.lock','a') as kilit:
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
    b=p.chromium.launch();pg=b.new_page(viewport={'width':400,'height':860},device_scale_factor=1)
    pg.goto('file://'+ONIZ+'onizleme.html');pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ+'onizleme.png',full_page=True)
    print('genişlik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
