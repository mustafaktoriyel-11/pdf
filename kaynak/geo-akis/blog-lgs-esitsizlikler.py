"""8. Sınıf LGS Eşitsizlikler: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-esitsizlikler.py ; python3 araclar/gorsel.py lgs-esitsizlikler"""
import os,json,re,fcntl
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='lgs-esitsizlikler'
ONIZ='/home/claude/is/yazi/esitsizlikler/'
os.makedirs(ONIZ,exist_ok=True)


BASLIK='LGS Eşitsizlikler: İşaretin Yönü Ne Zaman Değişir?'
assert len(BASLIK)<=65
K,KK,A,KOY='#007A91','#00525F','#d4eef2','#1d2b30'
AMB='#a86400'

# ---------- sayısal ifadelerin denetimi ----------
N=[F(i,6) for i in range(-600,601)]
def ayni(f,g):
    assert [f(x) for x in N]==[g(x) for x in N] and 0<sum(map(f,N))<len(N)
ayni(lambda x:-5*x+2<17,lambda x:x>-3)
ayni(lambda x:7*x-9<=33,lambda x:x<=6)
ayni(lambda x:3-2*x<=11,lambda x:x>=-4)
assert max(h for h in range(999) if F(h,6)+10<=45)==210 and max(x for x in range(-99,99) if not 3-2*x<=11)==-5
assert min(x for x in range(-99,99) if x>=F(-5,2))==-2
assert 1<6 and 1+3<6+3 and 1-2<6-2 and 1<3 and 1*2<3*2 and 1*-2>3*-2

def tx(x,y,m,b=17,r=KK,h='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{h}" font-size="{b}" font-weight="700" fill="{r}">{m}</text>'
def kut(x,y,w,h,f=A,s=K,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
def ln(x1,y1,x2,y2,r=KK,w=1.6):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{r}" stroke-width="{w}"/>'
def sv(h,g):return f'<svg viewBox="0 0 360 {h}" width="360" height="{h}" font-family="DejaVu Sans">{g}</svg>'


# ---------- şekiller ----------
def eks(y,a,b,x0=30,x1=330):
    X=lambda v:x0+(v-a)*(x1-x0)/(b-a)
    g=ln(x0-18,y,x1+18,y,KOY,1.6)+f'<path d="M{x1+26} {y}l-9 -5v10z" fill="{KOY}"/>'
    for v in range(a,b+1):
        g+=ln(X(v),y-5,X(v),y+5,KOY,1.3)+tx(X(v),y+23,str(v).replace('-','−'),14,KOY)
    return g,X
def nok(x,y,dolu,r=K):return f'<circle cx="{x}" cy="{y}" r="7" fill="{r if dolu else "#fff"}" stroke="{r}" stroke-width="3"/>'
def isin(y,a,b,n,dolu,sag):
    g,X=eks(y,a,b)
    son=342 if sag else 18
    u=son+(9 if sag else -9)
    g+=ln(X(n),y,son,y,K,6)+f'<path d="M{u} {y}l{-10 if sag else 10} -8v16z" fill="{K}"/>'+nok(X(n),y,dolu)
    return g

# 1 sözden sembole
g=''
for i,(s_,i_) in enumerate([('en az, en düşük','≥'),('en çok, en fazla','≤'),('…den fazla, …den büyük','&gt;'),('…den az, …den küçük','&lt;')]):
    y=8+i*50
    g+=kut(8,y,268,40,'#fff')+tx(24,y+26,s_,15,KK,'start')+kut(290,y,62,40)+tx(321,y+29,i_,25,K)
f1=sv(206,g)
# 2 sayı doğrusu
g=tx(180,20,'x ≤ 2',19)+isin(48,-3,5,2,True,False)+tx(180,110,'x &gt; −4',19)+isin(138,-6,2,-4,False,True)
f2=sv(172,g)
# 3 toplama / çıkarma
g=''
for y,d_,ad in ((34,0,'1 &lt; 6'),(116,3,'3 ekle: 4 &lt; 9'),(198,-2,'2 çıkar: −1 &lt; 4')):
    e,X=eks(y+14,-2,9,26,334)
    g+=tx(180,y-10,ad,17)+e+nok(X(1+d_),y+14,True)+nok(X(6+d_),y+14,True,AMB)
f3=sv(244,g)
# 4 çarpma: pozitif ve negatif
def satir(y,m,sol,isa,sag,not_,r):
    return (tx(52,y+27,m,19,r)+kut(96,y,76,40)+tx(134,y+27,sol,20)+tx(208,y+29,isa,27,r)+kut(244,y,76,40)+tx(282,y+27,sag,20)
            +tx(208,y+58,not_,13,r))
g=tx(134,20,'küçük',13,K)+tx(282,20,'büyük',13,K)
g+=satir(28,'','1','&lt;','3','başlangıç',KK)+satir(100,'· 2','2','&lt;','6','yön aynı',K)+satir(172,'· (−2)','−2','&gt;','−6','yön değişti',AMB)
f4=sv(240,g)
# 5 adım adım çözüm
g=''
for i,m in enumerate(['−5x + 2 &lt; 17','−5x &lt; 15','x &gt; −3']):
    y=8+i*84
    g+=kut(80,y,200,44,A if i==2 else '#fff')+tx(180,y+29,m,21)
    if i<2:g+=tx(180,y+66,['iki taraftan 2 çıkar','−5’e böl, yönü çevir'][i],13,AMB if i==1 else K)
f5=sv(232,g)
# 6 tam sayı
e,X=eks(52,-4,3)
g=e+ln(X(-2.5),52,342,52,K,6)+f'<path d="M351 52l-10 -8v16z" fill="{K}"/>'+nok(X(-2.5),52,True)+tx(X(-2.5),30,'−2,5',14,K)
g+=f'<circle cx="{X(-2)}" cy="52" r="8" fill="{AMB}"/>'+tx(180,100,'x ≥ −2,5 için en küçük tam sayı: −2',14,AMB)
f6=sv(110,g)

SEK=[('1',f1,'En az, en çok, fazla ve az ifadelerinin eşitsizlik sembolleri'),
('2',f2,'x küçük eşit 2 ve x büyük eksi 4 eşitsizliklerinin sayı doğrusunda gösterimi'),
('3',f3,'1 ve 6 sayılarına 3 eklenince ve ikisinden 2 çıkarılınca sıralamanın korunması'),
('4',f4,'1 küçük 3 eşitsizliğinin 2 ile ve eksi 2 ile çarpılması'),
('5',f5,'Eksi 5x artı 2 küçük 17 eşitsizliğinin iki adımda çözümü'),
('6',f6,'x büyük eşit eksi 2,5 eşitsizliğinde en küçük tam sayı')]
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
Y=f"""<p style="text-align:center"><a href="{S}/k/{OZ}/"><img src="{S}/gorsel/{AD}.jpg" alt="8. sınıf LGS eşitsizlikler konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Denklemde tek bir değer ararsın; eşitsizlikte ise çoğu zaman sonsuz sayıda cevap vardır. Aşağıda eşitsizlik yazmayı, sayı doğrusunda göstermeyi ve çözmeyi adım adım anlatıyorum. Sonunda üç çözümlü örnek var. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S}/k/{OZ}/">Eşitsizlikler – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S}/k/{TS}/">Eşitsizlikler – Yeni Nesil Test (PDF)</a></div>

<h2>Sözden sembole geçmek</h2>
<p>İki ifade &lt;, &gt;, ≤ ya da ≥ ile karşılaştırılıyorsa bu bir <strong>eşitsizliktir</strong>. Problemde önce sınırı anlatan sözü bul.</p>
{sek('1')}
<p>“En az” ve “en çok” sınır değerini de kapsar. “Fazla” ve “az” kapsamaz. Bir otoparkta en çok 80 araç durabiliyorsa araç sayısı için <strong>a ≤ 80</strong> yazarsın.</p>

<h2>Sayı doğrusunda gösterme</h2>
<p>Sınır sayısına bir daire çiz. Sayı çözüme dahilse (≤, ≥) daireyi doldur, dahil değilse (&lt;, &gt;) boş bırak. Sonra eşitsizliği sağlayan tarafı boya.</p>
{sek('2')}

<h2>Toplama ve çıkarma yönü bozmaz</h2>
<p>İki tarafa aynı sayıyı eklediğinde her iki sayı da sayı doğrusunda aynı yöne, aynı miktarda kayar. Bu yüzden soldaki yine solda kalır.</p>
{sek('3')}

<h2>Çarpma ve bölmede işarete bak</h2>
<p>Pozitif bir sayıyla çarpar ya da bölersen yön aynı kalır. <strong>Negatif bir sayıyla çarpar ya da bölersen yön değişir</strong>, çünkü sayılar sıfırın öbür tarafına geçer ve sıralamaları tersine döner.</p>
{sek('4')}
<p>Burada belirleyici olan, çarptığın ya da böldüğün sayının işaretidir. Eşitsizliğin bir tarafında negatif sayı bulunması tek başına yönü değiştirmez.</p>

<h2>İki işlemli eşitsizlik çözme</h2>
<p>Amaç bilinmeyeni yalnız bırakmaktır. Önce toplanan ya da çıkarılan sayıyı yok et, sonra bilinmeyenin katsayısıyla ilgilen.</p>
{sek('5')}
<p>Sonucu denemek kolaydır. x = 0 sayısı x &gt; −3 kümesindedir; −5 · 0 + 2 = 2 olur ve 2 &lt; 17 doğrudur.</p>

<h2>Tam sayı isteniyorsa</h2>
<p>Önce eşitsizliği çöz, sonra sayı doğrusunda sınıra en yakın uygun tam sayıyı seç. Sınır kesirli ya da ondalık olabilir.</p>
{sek('6')}

<h2>Sık yapılan hatalar</h2>
<ul>
<li>“En az” sözünü &gt; ile yazıp sınır değerini dışarıda bırakmak.</li>
<li>Negatif sayıya bölerken yönü değiştirmeyi unutmak.</li>
<li>Pozitif sayıya bölerken, sonuç negatif diye yönü değiştirmek.</li>
<li>Boş daire ile dolu daireyi karıştırmak.</li>
<li>Kişi, sayfa ya da kutu sayısı istenirken ondalık cevap vermek.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"7x − 9 ≤ 33 eşitsizliğini çöz.","İki tarafa 9 ekle: 7x ≤ 42. İki tarafı 7’ye böl. 7 pozitif olduğu için yön aynı kalır.","x ≤ 6")}
{ex(2,"6 arkadaş yemek hesabını eşit bölüşecek, ayrıca her biri kendi 10 TL’lik içeceğini ödeyecek. Kişi başı ödeme 45 TL’yi geçmemeli. Yemek hesabı en çok kaç TL olabilir?","Yemek hesabına h dersen h/6 + 10 ≤ 45 olur. İki taraftan 10 çıkar: h/6 ≤ 35. İki tarafı 6 ile çarp: h ≤ 210.","210 TL")}
{ex(3,"3 − 2x ≤ 11 eşitsizliğini <strong>sağlamayan</strong> en büyük x tam sayısı kaçtır?","İki taraftan 3 çıkar: −2x ≤ 8. İki tarafı −2’ye böl ve yönü çevir: x ≥ −4. Sağlamayan tam sayılar −4’ten küçük olanlardır.","−5")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Konu özetinde her kutuyu oku, “Sen dene” sorularını kâğıtta çöz.</li>
<li>Yukarıdaki örnekleri çözümü kapatarak yeniden çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Eşitsizliğin yönü ne zaman değişir?</h3>
<p>İki tarafı negatif bir sayıyla çarptığında ya da böldüğünde değişir. Toplama, çıkarma ve pozitif sayıyla çarpma, bölme yönü değiştirmez.</p>
<h3>x &lt; 4 ile 4 &gt; x aynı şey mi?</h3>
<p>Evet. İkisi de x sayısının 4’ten küçük olduğunu söyler. Taraflar yer değiştirince işaretin ucu yine x’e bakar.</p>
<h3>Cevabımı nasıl kontrol ederim?</h3>
<p>Bulduğun kümeden bir sayı seçip ilk eşitsizlikte yerine yaz; doğru çıkmalı. Kümenin dışından bir sayı ise yanlış çıkmalı.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> tam sayılarla dört işlem, sayı doğrusu, cebirsel ifade yazma ve birinci dereceden denklem çözme.</p>
"""
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: −2x < 6 → x > −3 ----------
o=tx(175,46,'−2x &lt; 6',42,KK)
o+=f'<path d="M175 62v40" stroke="{AMB}" stroke-width="4" fill="none"/><path d="M175 114l-10 -15h20z" fill="{AMB}"/>'+tx(190,93,': (−2)',22,AMB,'start')
o+=tx(175,156,'x &gt; −3',42,K)
e,X=eks(196,-5,1,28,314)
o+=e+ln(X(-3),196,330,196,K,9)+f'<path d="M346 196l-17 -12v24z" fill="{K}"/>'+f'<circle cx="{X(-3)}" cy="196" r="11" fill="#fff" stroke="{K}" stroke-width="5"/>'
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 350 248" width="420" height="298" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Eşitsizlikler","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"<i>a</i> &lt; <i>b</i> ⇒ −<i>a</i> &gt; −<i>b</i>","tema":"lgs"}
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
