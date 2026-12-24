"""8. Sınıf LGS Kareköklü İfadeler: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-karekoklu.py ; python3 araclar/gorsel.py lgs-karekoklu"""
import os,json,re,fcntl
from math import isqrt
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='lgs-karekoklu'
ONIZ='/home/claude/is/yazi/karekoklu/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='LGS Kareköklü İfadeler: Tam Kareden İrrasyonel Sayıya'
assert len(BASLIK)<=65
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
def d(x):return F(x.replace(' ','').replace(',','.'))
T=F(10)

# ---------- sayısal ifadelerin denetimi ----------
def tam(n):return isqrt(n)**2==n
def sade(n):
    a=max(i for i in range(1,isqrt(n)+1) if n%(i*i)==0)
    return a,n//(a*a)
assert isqrt(36)==6 and tam(36) and isqrt(196)==14 and tam(196)
assert 49<55<64 and 55-49<64-55
assert sade(108)==(6,3) and 5*5*7==175
assert isqrt(8*18)==12 and tam(8*18) and 180//5==36 and isqrt(36)==6
assert sade(44)==(2,11) and sade(99)==(3,11)
assert sade(63)==(3,7) and isqrt(63*7)==21 and tam(63*7)
assert F('1.4')**2==F('1.96')
assert sade(147)==(7,3) and sade(75)==(5,3) and 7-5+1==3
assert 22**2<500<23**2
assert F('1.6')**2==F('2.56') and F('0.7')**2==F('0.49') and F('1.6')-F('0.7')==F('0.9')

# ---------- şekiller (telefonda okunacak boyda, 360 birim genişlik) ----------
def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kk(x,y,a,b,boy=18,r=KK,h='middle'):
    """SVG'de a√b."""
    a,b=str(a),str(b)
    wa=len(a)*boy*.7;wb=sum(.38 if c in ',.' else .7 for c in b)*boy+boy*.1
    w=wa+boy*.56+wb
    x0=x-w/2 if h=='middle' else x-w if h=='end' else x
    g=tx(x0,y,a,boy,r,'start') if a else ''
    s0=x0+wa
    g+=(f'<path d="M{s0+boy*.04:g} {y-boy*.34:g}l{boy*.12:g} {-boy*.07:g}l{boy*.17:g} {boy*.39:g}L{s0+boy*.52:g} {y-boy*.95:g}H{s0+boy*.56+wb:g}" '
        f'fill="none" stroke="{r}" stroke-width="{boy*.095:g}"/>')
    return g+tx(s0+boy*.58,y,b,boy,r,'start')
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'

# 1 kare ve kenarı
g=''.join(kut(100+i*27,8+j*27,27,27,A,K,0) for i in range(6) for j in range(6))
g+=f'<path d="M100 178v8H262v-8" fill="none" stroke="{KK}" stroke-width="2"/>'+tx(84,95,'6',22,K)+kk(150,214,'',36,22)+tx(180,214,'= 6',22,KK,'start')+tx(312,95,'alan 36',16)
f1=sv(226,g)
# 2 sayı doğrusu (√55)
X=lambda v:40+(v-7)*280
g=ln(20,70,340,70,KOY,2)
for i in range(11):g+=ln(X(7+i/10),65,X(7+i/10),75,'#7fa9b1',1)
for n in (7,8):g+=ln(X(n),60,X(n),80,KK,3)+tx(X(n),102,str(n),20)+kk(X(n),130,'',n*n,16,'#4b6a72')
v=55**.5
g+=f'<circle cx="{X(v):g}" cy="70" r="7" fill="{K}"/>'+kk(X(v),42,'',55,22,K)+tx(250,42,'7’ye yakın',14,'#4b6a72')
f2=sv(140,g)
# 3 √108 = 6√3 : 36 kare, her birinin alanı 3
g=''.join(kut(105+i*25,30+j*25,25,25,A if (i+j)%2==0 else '#fff',K,0)+tx(117.5+i*25,47+j*25,'3',11) for i in range(6) for j in range(6))
g+=tx(180,20,'36 kare, her birinin alanı 3',14,'#4b6a72')+f'<path d="M105 186v8H255v-8" fill="none" stroke="{KK}" stroke-width="2"/>'+kk(180,222,6,3,22,K)
f3=sv(234,g)
# 4 çarpma ve bölme
g=kut(12,8,336,58,'#fff')+kk(62,45,'',8,21)+tx(106,45,'·',22)+kk(150,45,'',18,21)+tx(202,45,'=',21)+kk(252,45,'',144,21)+tx(292,45,'= 12',21,KK,'start')
g+=kut(12,80,336,58,A)+kk(62,117,'',180,21)+tx(112,117,':',22)+kk(150,117,'',5,21)+tx(198,117,'=',21)+kk(246,117,'',36,21)+tx(282,117,'= 6',21,KK,'start')
f4=sv(146,g)
# 5 toplama: eş parçalar
def parca(x,y,f):return kut(x,y,58,36,f,K,4)+kk(x+29,y+24,'',11,16)
g=''.join(parca(22+i*58,30,A) for i in range(2))+tx(154,55,'+',22)+''.join(parca(170+i*58,30,'#fff') for i in range(3))
g+=kk(80,20,'',44,17,K)+kk(257,20,'',99,17,K)
g+=''.join(parca(35+i*58,88,A if i<2 else '#fff') for i in range(5))+tx(18,113,'=',22)+f'<path d="M35 132v8H325v-8" fill="none" stroke="{KK}" stroke-width="2"/>'+kk(180,170,5,11,22)
f5=sv(180,g)
# 6 ondalık
g=''.join(kut(20+i*11,10+j*11,11,11,A,'#8fbcc5',0) for i in range(14) for j in range(14))
g+=ln(130,10,130,164,KK,2.4)+ln(20,120,174,120,KK,2.4)+kut(20,10,110,110,'none',K,0)
g+=tx(266,44,'196 küçük kare',15)+tx(266,68,'= 1,96 birimkare',15)+tx(266,108,'kenar: 14 tane 0,1',15,K)+kk(214,150,'','1,96',20,K,'start')+tx(294,150,'= 1,4',20,K,'start')
f6=sv(174,g)

SEK=[('1',f1,'Alanı 36 birimkare olan karenin kenarı 6 birimdir'),
('2',f2,'Kök 55 sayısının sayı doğrusunda 7 ile 8 arasında, 7’ye yakın gösterimi'),
('3',f3,'Alanı 3 olan 36 kareden oluşan büyük karenin kenarı 6 kök 3'),
('4',f4,'Kök 8 ile kök 18 çarpımı 12, kök 180 bölü kök 5 bölümü 6'),
('5',f5,'Kök 44 ile kök 99 toplamının 5 kök 11 olduğunu gösteren eş parçalar'),
('6',f6,'196 küçük kareden oluşan 1,96 birimkarelik karenin kenarı 1,4')]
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
def q(b,a=''):return f'{a}√<span style="border-top:1px solid currentColor;padding:0 1px">{b}</span>'
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="8. sınıf LGS kareköklü ifadeler konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Karekök, “Karesi bu sayı olan uzunluk hangisi?” sorusunun cevabıdır. Konuyu karenin alanı ve kenarı üzerinden düşünürsen kuralların nereden geldiğini görürsün. Aşağıda adım adım anlatıyorum; sonunda üç çözümlü örnek var. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Kareköklü İfadeler – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Kareköklü İfadeler – Yeni Nesil Test (PDF)</a></div>

<h2>Tam kare sayılar ve karekök</h2>
<p>Bir doğal sayının kendisiyle çarpımına <strong>tam kare sayı</strong> denir. Alanı tam kare olan bir karenin kenarı doğal sayıdır. Alanı 36 ise kenarı 6’dır, yani {q(36)} = 6.</p>
{sek('1')}

<h2>Tam kare değilse karekök nerededir?</h2>
<p>Sayıdan önceki ve sonraki tam kareleri bul. 55 sayısı 49 ile 64 arasındadır. Bu yüzden {q(55)}, 7 ile 8 arasındadır. 55, 49’a daha yakın olduğu için {q(55)} de 7’ye daha yakındır.</p>
{sek('2')}

<h2>a{q('b')} biçiminde yazma</h2>
<p>Kök içinde tam kare bir çarpan varsa karekökünü alıp dışarı çıkarırsın: {q(108)} = {q('36 · 3')} = {q(3,6)}. Şekilde de alanı 108 olan karenin kenarı, 6 tane {q(3)} uzunluğundadır.</p>
{sek('3')}
<p>Tersini yaparken katsayının <strong>karesini</strong> içeri alırsın: {q(7,5)} = {q('25 · 7')} = {q(175)}.</p>

<h2>Çarpma ve bölme</h2>
<p>a ve b negatif olmamak üzere {q('a')} · {q('b')} = {q('a · b')} olur. Bölmede b sıfırdan büyük olmalıdır: {q('a')} : {q('b')} = {q('a : b')}. Katsayılar varsa onları kendi aralarında çarpar ya da bölersin.</p>
{sek('4')}

<h2>Toplama ve çıkarma</h2>
<p>Yalnız kök içleri aynı olan terimler toplanır ya da çıkarılır. Kök içleri farklı görünüyorsa önce a{q('b')} biçimine getir.</p>
{sek('5')}
<p><strong>{q(44)} + {q(99)} = {q(11,2)} + {q(11,3)} = {q(11,5)}</strong></p>

<h2>Sonucu doğal sayı yapan çarpan</h2>
<p>{q('a')} · {q('a')} = a olduğunu kullan. Örneğin {q(63)} = {q(7,3)} eder. Bunu {q(7)} ile çarparsan 3 · 7 = 21 bulursun. Aradığın çarpan tek değildir; {q(63)} de aynı işi görür.</p>

<h2>Ondalık ifadelerin karekökü</h2>
<p>Ondalık sayıyı kesir olarak yaz, sonra payın ve paydanın karekökünü al: {q('1,96')} = 14/10 = 1,4.</p>
{sek('6')}

<h2>Gerçek sayılar: rasyonel ve irrasyonel</h2>
<p>a ve b tam sayı, b sıfırdan farklı olmak üzere a/b biçiminde yazılabilen sayılar <strong>rasyoneldir</strong>. Böyle yazılamayan gerçek sayılar <strong>irrasyoneldir</strong>. İkisi birlikte gerçek sayıları oluşturur.</p>
<p>{q(6)} irrasyoneldir, çünkü 6 tam kare değildir. {q(81)} ise 9’a eşit olduğu için rasyoneldir. π sayısı da irrasyoneldir; sorularda verilen 3, 3,14 ya da 22/7 yalnızca yaklaşık değerleridir.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Karekök almayı ikiye bölmekle karıştırmak.</li>
<li>Toplamada kök içlerini toplamak.</li>
<li>Katsayıyı karesini almadan kök içine yazmak.</li>
<li>Ondalık karekökte virgülün yerini kontrol etmemek.</li>
<li>Kök işareti gören her sayıyı irrasyonel sanmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,f"{q(147)} − {q(75)} + {q(3)} işleminin sonucu kaçtır?",f"Her terimi a{q('b')} biçiminde yaz: {q(147)} = {q(3,7)} ve {q(75)} = {q(3,5)}. Katsayılarla işlem yap: 7 − 5 + 1 = 3.",q(3,3))}
{ex(2,"Alanı 500 cm² olan kare bir kartonun bir kenarı kaç santimetre ile kaç santimetre arasındadır?",f"Kenar {q(500)} cm’dir. 22² = 484 ve 23² = 529 olduğundan 484 &lt; 500 &lt; 529 olur.","22 cm ile 23 cm arasında")}
{ex(3,f"{q('2,56')} − {q('0,49')} işleminin sonucu kaçtır?",f"{q('2,56')} = 1,6 ve {q('0,49')} = 0,7 olur. Farkları 1,6 − 0,7 = 0,9’dur.","0,9")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>1’den 20’ye kadar sayıların karelerini yazıp tekrar et.</li>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>{q(25)} sayısı 5 mi, −5 mi?</h3>
<p>Kök işareti negatif olmayan değeri gösterir, yani {q(25)} = 5’tir. −5 elde etmek için −{q(25)} yazılır.</p>
<h3>{q(2)} + {q(3)} işlemi {q(5)} eder mi?</h3>
<p>Hayır. Kök içleri farklıdır; bu toplam olduğu gibi kalır.</p>
<h3>0,333… irrasyonel midir?</h3>
<p>Hayır. 1/3 biçiminde yazılabildiği için rasyoneldir.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> bir sayının karesi, asal çarpanlara ayırma, kesir ve ondalık gösterim.</p>
"""
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: alanı 2 olan 9 kare -> kenarı 3√2 ----------
o=''
o+=f'<rect x="18" y="122" width="56" height="56" fill="#4fb3c4" stroke="{KK}" stroke-width="2.5"/>'+tx(46,158,'2',24,'#fff')+kk(46,214,'',2,28,K)
o+=f'<path d="M92 150H132" stroke="{KK}" stroke-width="4"/><path d="M146 150l-17 -9v18z" fill="{KK}"/>'
for i in range(3):
    for j in range(3):
        o+=f'<rect x="{164+i*56}" y="{10+j*56}" width="56" height="56" fill="{K if (i+j)%2==0 else "#4fb3c4"}" stroke="{KK}" stroke-width="2"/>'+tx(192+i*56,46+j*56,'2',24,'#fff')
o+=f'<rect x="164" y="10" width="168" height="168" fill="none" stroke="{KK}" stroke-width="3.5"/>'
o+=f'<path d="M164 186v10H332v-10" fill="none" stroke="{KK}" stroke-width="3"/>'+kk(248,232,3,2,30,KK)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
def kk_(b,a=''):
    # kök işaretinin çizgisi √ ile birleşik
    return (f'{a}<span style="display:inline-flex;align-items:stretch;vertical-align:baseline">'
            '<span style="width:.64em;background:currentColor;clip-path:polygon(0 57%,24% 48%,44% 79%,calc(100% - 4px) 0,100% 0,100% 3px,52% 100%,41% 100%,18% 61%,4% 66%)"></span>'
            f'<span style="align-self:baseline;padding:3px 3px 0;background:linear-gradient(currentColor,currentColor) top left/100% 3px no-repeat">{b}</span></span>')
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Kareköklü İfadeler","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":kk_(18)+' = '+kk_(2,3),"tema":"lgs"}
with open('/home/claude/is/konular.lock','w') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    t=open(j,encoding='utf-8').read().rstrip();assert t.endswith(']')
    blok=lambda k:'\n'.join(' '+l for l in json.dumps(k,ensure_ascii=False,indent=1).split('\n'))
    eski=[k for k in json.loads(t) if k['ad']==AD]
    if not eski:
        open(j,'w',encoding='utf-8').write(t[:-1].rstrip()+',\n'+blok(kayit)+'\n]\n')
    elif eski[0]!=kayit:
        a=t.index('"ad": "%s"'%AD);a=t.rindex('{',0,a);a=t.rindex('\n',0,a)+1
        _,n=json.JSONDecoder().raw_decode(t,t.index('{',a))
        open(j,'w',encoding='utf-8').write(t[:a]+blok(kayit)+t[n:]+'\n')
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
