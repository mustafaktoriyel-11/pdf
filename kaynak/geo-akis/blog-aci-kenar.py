"""Açı–Kenar Bağıntıları: blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-aci-kenar.py ; python3 araclar/gorsel.py tyt-aci-kenar-bagintilari
Onaylı özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math,base64
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='tyt-aci-kenar-bagintilari'
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('H=ozet_sayfa(')],g)
from sekil import *
T3,aciT,ayaz,dis,dortgen,dciz,kutuk,var_mi=(g[k] for k in('T3','aciT','ayaz','dis','dortgen','dciz','kutuk','var_mi'))

# ---------- 3 yeni örnek şekli ----------
T=aciT(72,63,45,150);A,B,C=T;assert math.dist(B,C)>max(math.dist(A,B),math.dist(A,C))
b1=kutuk(250,T,ciz(T,'ABC',aci=(0,0,0),kr=[KOY]*3,w=2.6)+arc(A,B,C,17,CA)+arc(B,A,C,17,CB)+arc(C,A,B,22,CC)+ayaz(A,B,C,'72°',30,KOY,12)+ayaz(B,A,C,'63°',32,KOY,12)+ayaz(C,A,B,'?',34,KOY,13),22,20)
v=[x for x in range(1,60) if var_mi(6,14,x)];assert (v[0],v[-1],len(v))==(9,19,11)
T=T3(6,14,12,13)
b2=kutuk(250,T,ciz(T,'',['x','14','6'],aci=(0,0,0),kr=[KOY]*3,w=2.6,z=13),24,22)
v=[x for x in range(1,60) if var_mi(8,13,x) and var_mi(6,5,x)];assert v==[6,7,8,9,10]
u=15;Q=dortgen(8.5,8,13,6,5,u);A,B,C,D=Q
o=''.join(ln(p,q,KOY,2.6) for p,q in((A,B),(A,D),(C,B),(C,D),(B,D)))
G1,G2=cen((A,B,D)),cen((C,B,D))
o+=dis(A,B,G1,'8',KOY,13)+dis(A,D,G1,'13',KOY,13)+dis(C,B,G2,'6',KOY,13)+dis(C,D,G2,'5',KOY,13)+tx((B[0]+D[0])/2,-10,'x',KOY,13)+ko(A,'A',0,-12)+ko(B,'B',-12,0)+ko(C,'C',0,13)+ko(D,'D',12,0)
b3=kutuk(270,Q,o,22,22)

SEK=[('1',g['f1'],'A açısı 80, B açısı 60, C açısı 40 derece olan üçgende a, b ve c kenarları'),
('2',g['f2'],'6 ve 4 birimlik iki çubuk: üçüncü kenar 2 ile 10 arasında'),
('3',g['f3'],'Kenarları 5, 8 ve x olan üçgen ve sayı doğrusunda 3 ile 13 arası'),
('4',g['f4'],'Kenarları 3 ve 4 olan dar, dik ve geniş açılı üç üçgen'),
('5',g['f5'],'BD kenarını paylaşan iki üçgen ve x için aralıkların kesişimi'),
('6',g['f6'],'Açıları verilen iki üçgende en uzun kenardan en kısaya sıralama'),
('7',g['f7'],'ABC üçgeninin içindeki P noktasının köşelere birleştirilmesi'),
('ornek-1',b1,'A açısı 72, B açısı 63 derece olan ABC üçgeni'),
('ornek-2',b2,'İki kenarı 6 ve 14, üçüncü kenarı x olan üçgen'),
('ornek-3',b3,'BD kenarı ortak iki üçgen: AB 8, AD 13, CB 6, CD 5')]
olc={}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(device_scale_factor=3)
    for a,s_,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:12px 16px;background:#fff">{s_}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*(1.35 if w<400 else 1.6))}px;height:auto;border-radius:12px" /></p>'
O,Te=f'https://pdf.mustafaktoriyel.com/k/{AD}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{AD}-yeni-nesil-test/'
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n{sek(f"ornek-{n}")}\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
Y=f'''<p style="text-align:center"><a href="{O}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="Açı–kenar bağıntıları konu özeti ve 30 yeni nesil soru" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Açı–kenar bağıntıları, ölçmeden hangi kenarın uzun olduğunu ve bilinmeyen bir kenarın hangi değerleri alabileceğini söyler. Bu sayfada şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Büyük açı – büyük kenar</h2>
{sek('1')}
<p><strong>A &gt; B &gt; C ise a &gt; b &gt; c.</strong> Her kenarı karşısındaki açıyla oku.</p>

<h2>Üçgen eşitsizliği</h2>
{sek('2')}
<p><strong>|b − c| &lt; a &lt; b + c.</strong> Uçlarda üçgen düz çizgiye döner, bu yüzden eşitlik alınmaz.</p>

<h2>Kenarın tam sayı değerleri</h2>
{sek('3')}
<p>5 ve 8 verilirse <strong>3 &lt; x &lt; 13</strong> olur. En küçük tam sayı 4, en büyük 12, toplam 9 değer vardır.</p>

<h2>Dar ve geniş açı</h2>
{sek('4')}
<p>a, A açısının karşısındaki kenar olsun. a² &lt; b² + c² ise A dar, a² = b² + c² ise dik, a² &gt; b² + c² ise geniştir.</p>

<h2>Ortak kenarlı iki üçgen</h2>
{sek('5')}
<p>Ortak kenar için iki üçgende ayrı ayrı aralık yaz, sonra <strong>ortak kısmı</strong> al.</p>

<h2>En uzun, en kısa kenar</h2>
{sek('6')}
<p>Önce her üçgeni kendi içinde sırala, sonra iki sıralamayı ortak kenarla bağla. Şekilde <strong>CD &gt; BC &gt; BD &gt; AD &gt; AB</strong> olur.</p>

<h2>Üçgenin içindeki nokta</h2>
{sek('7')}
<p>P üçgenin <strong>içindeyse</strong>:</p>
<ul>
<li>Çevre / 2 &lt; |PA| + |PB| + |PC| &lt; Çevre</li>
<li>|BC| &lt; |PB| + |PC| &lt; |AB| + |AC|</li>
</ul>

<h2>Sık tuzaklar</h2>
<ul>
<li>Kenarlar 4 ve 9 ise x en çok 13 değil, <strong>12</strong> olabilir (x tam sayı).</li>
<li>2, 3, 5 üçgen olmaz; çünkü 2 + 3, 5'ten büyük değildir.</li>
<li>Şekle bakıp "aynı uzunlukta" deme; açıları karşılaştır.</li>
<li>"Tam sayı" denmemişse x sonsuz farklı değer alır.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"ABC üçgeninde m(A) = 72° ve m(B) = 63° ise en uzun kenar hangisidir?","m(C) = 180° − 72° − 63° = 45°. En büyük açı A olduğundan en uzun kenar A'nın karşısındaki [BC]'dir.","[BC]")}
{ex(2,"İki kenarı 6 cm ve 14 cm olan üçgenin üçüncü kenarı x cm'dir. x kaç farklı tam sayı olabilir?","14 − 6 &lt; x &lt; 14 + 6, yani 8 &lt; x &lt; 20. Tam sayılar 9, 10, …, 19 olur; 19 − 9 + 1 = 11.","11")}
{ex(3,"|AB| = 8, |AD| = 13, |CB| = 6 ve |CD| = 5 birimdir. |BD| = x kaç farklı tam sayı olabilir?","Üstteki üçgende 5 &lt; x &lt; 21, alttakinde 1 &lt; x &lt; 11 olur. Ortak aralık 5 &lt; x &lt; 11'dir: 6, 7, 8, 9, 10.","5")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda önce şekle bak, sonra eşitsizliği kendin yaz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Üçgen eşitsizliğinde eşitlik olabilir mi?</h3>
<p>Olmaz. Eşitlikte üç köşe aynı doğru üzerine gelir ve üçgen oluşmaz.</p>

<h3>Açı verilmemişse şekle bakıp karar verebilir miyim?</h3>
<p>Hayır. Verilen uzunluk ve açıları kullan; şeklin görünüşü kanıt değildir.</p>

<h3>İçteki nokta kuralı her P noktasında geçerli mi?</h3>
<p>Hayır. Yukarıdaki iki eşitsizlik P üçgenin içindeyken kullanılır.</p>

<p>Önceki konu olan <a href="https://www.mustafaktoriyel.com/2026/12/ucgende-benzerlik-konu-ozeti-30-yeni.html">Üçgende Benzerlik yazısına</a>, <a href="{O}">Açı–Kenar Bağıntıları konu özetine</a>, <a href="{Te}">test sayfasına</a> ve <a href="https://pdf.mustafaktoriyel.com/?s=TYT">tüm TYT PDF'lerine</a> göz atabilirsin.</p>
'''
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":"Açı–Kenar Bağıntıları Konu Özeti & 30 Yeni Nesil Soru","adres_basligi":"Açi–Kenar Bağintilari Konu Özeti & 30 Yeni Nesil Soru","labels":["Açı-Kenar Bağıntıları","Geometri","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: büyük açı büyük kenarı görür ----------
T=aciT(80,62,38,330,45,45);A,B,C=T;G=cen(T)
o=f'<polygon points="{" ".join("%.1f %.1f"%p for p in T)}" fill="#FFF3E6"/>'
for i,(v,p,q) in enumerate(((A,B,C),(B,A,C),(C,A,B))):o+=arc(v,p,q,(34,40,52)[i],(CA,CB,CC)[i])
for i,(p,q) in enumerate(((B,C),(A,C),(A,B))):o+=ln(p,q,(CA,CB,CC)[i],6)
def yazi(x,y,s,c_,z=26):return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" font-weight="700" font-style="italic" fill="{c_}" text-anchor="middle">{s}</text>'
o+=yazi(A[0],A[1]-13,'A',CA)+yazi(B[0]-18,B[1]+12,'B',CB)+yazi(C[0]+18,C[1]+12,'C',CC)
o+=yazi((B[0]+C[0])/2,B[1]+34,'a',CA,30)
for p,q,s,c_,d in((A,C,'b',CB,1),(A,B,'c',CC,-1)):
    m=ara(p,q,.5);dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);n=(dy/L,-dx/L)
    if (n[0]*(m[0]-G[0])+n[1]*(m[1]-G[1]))<0:n=(-n[0],-n[1])
    o+=yazi(m[0]+n[0]*22,m[1]+n[1]*22+9,s,c_,30)
ys=[p[1] for p in T];xs=[p[0] for p in T]
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="{min(xs)-42:.0f} {min(ys)-40:.0f} {max(xs)-min(xs)+84:.0f} {max(ys)-min(ys)+84:.0f}" width="420" height="300" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Geometri","baslik":"Açı–Kenar Bağıntıları","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>A</i> &gt; <i>B</i> &gt; <i>C</i> &nbsp;→&nbsp; <i>a</i> &gt; <i>b</i> &gt; <i>c</i>","tema":"turuncu"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- yerel önizleme ----------
P=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #c9a;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#855">PDF görüntüleyici burada: \1</div>',P)
open('/tmp/blog.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><body style="font:16px/1.55 DejaVu Sans,sans-serif;max-width:720px;margin:0 auto;padding:20px;color:#222"><h1 style="font-size:26px">Açı–Kenar Bağıntıları Konu Özeti &amp; 30 Yeni Nesil Soru</h1>{P}')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':760,'height':900})
    pg.goto('file:///tmp/blog.html');pg.wait_for_load_state('load');pg.screenshot(path='/tmp/blog.png',full_page=True);b.close()
