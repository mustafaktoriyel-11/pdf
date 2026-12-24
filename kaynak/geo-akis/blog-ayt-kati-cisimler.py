"""AYT Katı Cisimler: blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-ayt-kati-cisimler.py ; python3 araclar/gorsel.py ayt-kati-cisimler
Özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='ayt-kati-cisimler'
BASLIK='AYT Katı Cisimler: Kesit, Dönel Cisim ve İç-Dış Küre'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('H=ozet_sayfa(')],g)
from sekil import *
OZ=g
globals().update({k:v for k,v in OZ.items() if not k.startswith('__') and k not in('g','AD','BASLIK','KOK')})

# ---------- birden çok şekilli kutular ----------
def svgler(h):return re.findall(r'<svg.*?</svg>',h,re.S)
def izgara(adlar,parcalar,sutun=2):
    assert len(adlar)==len(parcalar)
    return f'<div style="display:grid;grid-template-columns:repeat({sutun},auto);gap:16px 22px;justify-items:center;align-items:end">'+''.join(
        f'<div style="display:flex;flex-direction:column;align-items:center;text-align:center;font:700 12.5px/1.5 \'DejaVu Sans\';color:#1b2a5b{";grid-column:1/-1" if i==len(adlar)-1 and len(adlar)%sutun==1 else ""}">{v}<div style="margin-top:4px">{t}</div></div>' for i,(t,v) in enumerate(zip(adlar,parcalar)))+'</div>'
def panolar(G,n):
    "özet panellerinden (pan) şekil + ad + formül"
    assert len(G)==n
    ad=[re.search(r'<div class="pa">(.*?)</div>',p,re.S).group(1)+''.join('<br>'+x for x in re.findall(r'<div class="pf">(.*?)</div>',p,re.S)) for p in G]
    sek_=[p[len('<div class="pn">'):p.index('<div class="pa">')] for p in G]
    return izgara(ad,sek_)
F=[panolar(OZ[f'g{i}'],n) for i,n in zip(range(1,8),(3,3,2,2,4,3,3))]

# ---------- 3 yeni örnek şekli (yalnız verilenler çizilir) ----------
# 1: küpte karşı iki köşe + iki ayrıt ortasından geçen eşkenar dörtgen kesit
q=[(-3,-3,3),(3,0,3),(3,3,-3),(-3,0,-3)]
eq(alan(q),18*S(6))
for i in range(4):eq(dist(q[i],q[(i+1)%4]),3*S(5))
t=T();u=27;V,Fy=kup(6);P=[pr(v,u) for v in V];Q=[pr(p,u) for p in q];t.cok(Q,DOLU,CC,2.2)
cokyuz(t,V,Fy,u,dol=False,w=1.6)
for x in Q:t.nk(x,3)
kdis(t,P,3,2,'6',orta(P));b1=t.svg()
# 2: eksenden 2 birim uzakta 3 x 4 dikdörtgen
t=T();k=26;t.cok([(2*k,0),(5*k,0),(5*k,-4*k),(2*k,-4*k)],DOLU,CC,2);eksen(t,0,-4*k-34,12)
t.ln((0,-2*k),(2*k,-2*k),GZ,1.2,KES);yazi(t,(k,-2*k),'2',0,-11)
yazi(t,(3.5*k,-4*k),'3',0,-12);yazi(t,(5*k,-2*k),'4',12,0);b2=t.svg();eq((5**2-2**2)*4,84)
# 3: küre içine yerleştirilmiş koni (r = 3, h = 9)
R,r,h=5,3,9;k=24;eq(r*r+(h-R)**2,R*R)
t=T();t.daire((0,0),R*k,'none',2);y0=(h-R)*k;a_=r*k;tep=(0,-R*k)
yarim(t,(0,y0),a_,a_*.2,False,GZ,1.2,KES);yarim(t,(0,y0),a_,a_*.2,True,Y,1.8)
t.ln(tep,(-a_,y0)).ln(tep,(a_,y0)).ln(tep,(0,y0),CC,1.6,KES).ln((0,y0),(a_,y0),CB,1.6,KES).nk((0,y0))
yazi(t,(a_/2,y0),'3',0,-11);yazi(t,(0,0),'9',-11,0);b3=t.svg()

SEK=[('1',F[0],'Küpte köşegen düzlemi, üç komşu köşeden geçen üçgen ve altı ayrıt ortasından geçen altıgen kesit'),
('2',F[1],'Küpte cisim köşegeninin tabanla yaptığı açı ve bir köşenin köşegene ve düzleme uzaklığı'),
('3',F[2],'Düzgün dörtyüzlü ve düzgün sekizyüzlü'),
('4',F[3],'Kesik piramit ve kesik koni'),
('5',F[4],'Dik üçgen, yarım daire ve dik yamuğun döndürülmesiyle oluşan cisimler'),
('6',F[5],'Küpte iç ve dış küre, düzgün dörtyüzlüde iç ve dış küre yarıçapları'),
('7',F[6],'Koninin iç küresi, koni içinde silindir ve silindir içinde küre'),
('ornek-1',b1,'Ayrıtı 6 olan küpte eşkenar dörtgen biçimli kesit'),
('ornek-2',b2,'d doğrusundan 2 birim uzakta, 3 ve 4 kenarlı dikdörtgen'),
('ornek-3',b3,'Küre içinde taban yarıçapı 3, yüksekliği 9 olan koni')]
CSS='svg{display:block;margin:auto}.okc{color:#b85a1c;font-size:19px}'
olc={}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(device_scale_factor=3)
    for a,s_,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>{CSS}</style><div id="k" style="display:inline-block;padding:12px 16px;background:#fff">{s_}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*(1.35 if w<400 else 1.6))}px;height:auto;border-radius:12px" /></p>'
OZU,TESTU=f'https://pdf.mustafaktoriyel.com/k/{AD}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{AD}-yeni-nesil-test/'
W='https://www.mustafaktoriyel.com'
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n{sek(f"ornek-{n}")}\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
Y_=f"""<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="AYT katı cisimler konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>AYT'de uzay geometri sorusu çoğu zaman bir düzlem sorusuna dönüşür: kesiti çiz, dik üçgeni ayır, uzunluğu oradan çek. Aşağıda şekillerle ilerleyen konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Küpün kesitleri</h2>
{sek('1')}
<p>Kesit sorusunda önce düzlemin hangi ayrıtlardan geçtiğini işaretle, sonra oluşan çokgenin kenarlarını Pisagor ile bul. a ayrıtlı küpte köşegen düzlemi <strong>a²√2</strong>, üç komşu köşenin üçgeni <strong>a²√3 / 2</strong>, altı ayrıt ortasının düzgün altıgeni <strong>3√3a² / 4</strong> alanlıdır.</p>

<h2>Uzayda uzaklık ve açı</h2>
{sek('2')}
<p>Cisim köşegeni tabanla açısını <strong>taban köşegeni</strong> üzerinden yapar; küpte <strong>tan θ = 1 / √2</strong> olur. Bir köşenin cisim köşegenine uzaklığı <strong>a√6 / 3</strong>, üç komşu köşesinden geçen düzleme uzaklığı <strong>a√3 / 3</strong> değerindedir.</p>

<h2>Düzgün dörtyüzlü ve sekizyüzlü</h2>
{sek('3')}
<p>Ayrıtı a olan düzgün dörtyüzlüde yükseklik <strong>a√6 / 3</strong>, hacim <strong>a³√2 / 12</strong>, alan <strong>a²√3</strong> olur. Düzgün sekizyüzlü iki kare piramittir: hacmi <strong>a³√2 / 3</strong>, alanı <strong>2a²√3</strong>.</p>

<h2>Kesik piramit ve kesik koni</h2>
{sek('4')}
<p>Kesik piramitte hacim <strong>h(A₁ + A₂ + √(A₁A₂)) / 3</strong> ile bulunur. Kesik konide <strong>V = πh(R² + Rr + r²) / 3</strong>, yanal alan <strong>π(R + r)l</strong> olur. Ana doğru <strong>l² = h² + (R − r)²</strong> eşitliğinden gelir.</p>

<h2>Dönel cisimler</h2>
{sek('5')}
<p>Döndürme sorusunda her köşenin <strong>eksene dik uzaklığı</strong> bir daire yarıçapıdır. Dik üçgen dik kenarı çevresinde koni, hipotenüsü çevresinde tabanları ortak iki koni verir. Yarım daire küreye, dik yamuk kesik koniye dönüşür.</p>

<h2>İç küre ve dış küre</h2>
{sek('6')}
<p>İç küre yüzlere, dış küre köşelere değer. Küpte <strong>r = a / 2</strong> ve <strong>R = a√3 / 2</strong>, dikdörtgenler prizmasında R cisim köşegeninin yarısıdır. Düzgün dörtyüzlüde <strong>r = a√6 / 12</strong>, <strong>R = a√6 / 4</strong> alınır.</p>

<h2>Küre, koni ve silindir</h2>
{sek('7')}
<p>Eksenden geçen kesiti çizince cisimler üçgen, dikdörtgen ve daireye iner. Koninin iç küresinde <strong>r = R·h / (R + l)</strong>, koni içindeki silindirde <strong>x / R = (H − y) / H</strong> yazılır. Küre, onu tam saran silindirin hacminin <strong>2 / 3</strong>'ü kadardır.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>Küpün düzgün altıgen kesitinde kenar a / 2 değil, <strong>a√2 / 2</strong> uzunluğundadır.</li>
<li>Eğik bir kenar etrafında dönmede yarıçap, o kenara inilen <strong>dikmedir</strong>.</li>
<li>Kesik koninin hacminde l'yi değil <strong>h</strong>'yi kullan.</li>
<li>İç küre ile dış küre yarıçapını <strong>karıştırma</strong>.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Ayrıtı 6 birim olan küp, karşılıklı iki köşesinden ve iki ayrıtının orta noktasından geçen düzlemle şekildeki gibi kesiliyor. Kesit alanı kaç birimkaredir?","Kesitin dört kenarı da 3√5 olduğundan şekil eşkenar dörtgendir. Köşegenlerden biri cisim köşegeni 6√3, diğeri 6√2 uzunluğundadır. Alan 6√3 · 6√2 / 2 = 18√6.","18√6")}
{ex(2,"Kenarları 3 ve 4 birim olan dikdörtgen, 4 birimlik kenarına paralel ve ondan 2 birim uzaktaki d doğrusu etrafında 360° döndürülüyor. Oluşan cismin hacmi kaç birimküptür?","İçi boş bir silindir oluşur: dış yarıçap 2 + 3 = 5, iç yarıçap 2. V = π · (5² − 2²) · 4 = 84π.","84π")}
{ex(3,"Taban yarıçapı 3 birim, yüksekliği 9 birim olan dik koninin tepesi ve taban çemberi bir küre üzerindedir. Kürenin yüzey alanı kaç birimkaredir?","Kürenin yarıçapı R olsun. Merkez eksen üzerindedir ve tabana uzaklığı 9 − R olur. R² = (9 − R)² + 3² eşitliğinden R = 5. Alan 4π · 5² = 100π.","100π")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Her kutuda cismi kendin çiz, soruda geçen kesiti ayrı bir düzlem şekli olarak yanına al.</li>
<li>Örnekleri önce çözüme bakmadan dene.</li>
<li>Testi 50 dakikada bitirmeye çalış, takıldığın soruyu işaretleyip geç.</li>
<li>Yanlış yaptığın sorunun kutusuna dönüp "Sık hata" şeklini incele.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>AYT katı cisimlerde trigonometri gerekir mi?</h3>
<p>Açı sorularında tanjant, sinüs ve kosinüs kullanılabilir. Bir dik üçgendeki oranları bilmek çoğu soru için yeterlidir.</p>

<h3>Cisim köşegeni ile yüz köşegeni nasıl ayrılır?</h3>
<p>Yüz köşegeni tek bir yüzün üzerinde kalır. Cisim köşegeni cismin içinden geçip aynı yüzde olmayan iki köşeyi birleştirir.</p>

<h3>Her cismin iç küresi ve dış küresi var mıdır?</h3>
<p>Hayır. Örneğin ayrıtları farklı bir dikdörtgenler prizmasının dış küresi vardır ama bütün yüzlerine değen bir iç küresi yoktur.</p>

<!-- mf-ilgili -->
<h2>AYT Katı Cisimler öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/12/kati-cisimler-kup-prizma-silindir.html">TYT Katı Cisimler</a>: prizma, silindir, piramit, koni ve kürede hacim ve alan</li>
<li><a href="{W}/2026/12/dik-ucgen-ve-pisagor-konu-ozeti-30-yeni.html">Dik Üçgen ve Pisagor</a>: köşegen, yükseklik ve ana doğru</li>
<li><a href="{W}/2026/12/ucgende-benzerlik-konu-ozeti-30-yeni.html">Üçgende Benzerlik</a>: koni içindeki silindir ve kesik cisimler</li>
<li><a href="{W}/2026/12/cember-ve-daire-kiris-cevre-aci-teget.html">Çember ve Daire</a>: kiriş, teğet ve daire alanı</li>
<li><a href="{W}/2026/10/trigonometri-konu-ozeti-90-yeni-nesil.html">Trigonometri</a>: açı bulurken tanjant ve kosinüs</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
"""
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y_)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Katı Cisimler","Geometri","AYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: koni içinde küre ----------
R,h=62,150;l=math.hypot(R,h);r=R*h/(R+l);a=R;b=R*.26
o=cok([(0,-h),(-R,0),(R,0)],'#fde0c2','none',0)
o+=f'<path d="M{-a} 0 A{a} {b} 0 0 0 {a} 0Z" fill="#fde0c2"/><path d="M{-a} 0 A{a} {b} 0 0 1 {a} 0" fill="none" stroke="#8a8178" stroke-width="2.5" stroke-dasharray="6 5"/>'
o+=f'<circle cx="0" cy="{-r:.1f}" r="{r:.1f}" fill="#dfe7ff" stroke="{CA}" stroke-width="3.5"/><path d="M{-r:.1f} {-r:.1f} A{r:.1f} {r*.26:.1f} 0 0 0 {r:.1f} {-r:.1f}" fill="none" stroke="{CA}" stroke-width="2.5"/>'
o+=ln((0,-h),(-R,0),CC,4.5)+ln((0,-h),(R,0),CC,4.5)+f'<path d="M{-a} 0 A{a} {b} 0 0 0 {a} 0" fill="none" stroke="{CC}" stroke-width="4.5"/>'
o+=ln((0,-r),(r,-r),CB,3)+f'<circle cx="0" cy="{-r:.1f}" r="4" fill="{KOY}"/>'+tx(r/2,-r-11,'r',CB,17,'Serif')
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-100 -160 200 186" width="420" height="300" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"AYT Geometri","baslik":"Katı Cisimler","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>r</i> = <i>R</i><i>h</i> / (<i>R</i> + <i>l</i>)","tema":"turuncu"}
L=json.load(open(KOK+'kaynak/gorsel/konular.json',encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y_).split()),'sözcük',olc)

# ---------- yerel önizleme (telefon genişliği) ----------
P_=Y_.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #c9a;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#855;font-size:13px">PDF görüntüleyici: \1</div>',P_)
os.makedirs('/tmp/blog-onizleme',exist_ok=True)
open('/tmp/blog-onizleme/ayt-kati.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    pg.goto('file:///tmp/blog-onizleme/ayt-kati.html');pg.wait_for_load_state('load')
    pg.screenshot(path=f'/tmp/blog-onizleme/{AD}.png',full_page=True)
    print(pg.evaluate('document.documentElement.scrollWidth'));b.close()
