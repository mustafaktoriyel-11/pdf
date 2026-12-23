"""Çokgenler: blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-cokgenler.py ; python3 araclar/gorsel.py tyt-cokgenler
Onaylı özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='tyt-cokgenler'
BASLIK='Çokgenler: Köşegen Sayısı, İç ve Dış Açılar ve 30 Soru'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('H=ozet_sayfa(')],g)
from sekil import *
reg,poly,mer,kutuk,cok_kose,dil,acyaz,dis_reg,icaci,yon,tumu=(g[k] for k in('reg','poly','mer','kutuk','kosegen','dil','acyaz','dis_reg','icaci','yon','tum'))

# ---------- 3 yeni örnek şekli ----------
P=reg(12,36);i=max(range(12),key=lambda i:(-P[i][1],P[i][0]))
assert 12-3==9 and 12*9//2==54
b1=kutuk(250,P,cok(P)+cok_kose(P,i,CA,1.6)+nk(P[i]),10,10)
ac=[110,130,105,140,115,120];assert sum(ac)==(6-2)*180
P=poly(ac,[74,62,70,58]);o=cok(P)
for i,s_ in enumerate(['110°','130°','105°','140°','115°','x']):
    o+=dil(P[i],P[i-1],P[(i+1)%6],12,CC if s_=='x' else CB)+acyaz(P,i,s_,29 if s_!='x' else 24,11 if s_!='x' else 14)
b2=kutuk(250,P,o,8,8)
a=62;A,B=(0,-a),(0,0)
P8=dis_reg(A,B,8,(50,0));P5=dis_reg(A,B,5,(-50,0));p,q=P8[2],P5[2]
u,v=yon(B,p,1),yon(B,q,1);assert abs(math.degrees(math.acos((u[0]-B[0])*(v[0]-B[0])+(u[1]-B[1])*(v[1]-B[1])))-117)<1e-6 and 360-135-108==117
o=cok(P8)+cok(P5)+dil(B,p,q,17)
m=yon((0,0),((u[0]+v[0])/2-B[0],(u[1]+v[1])/2-B[1]),29);o+=tx(B[0]+m[0],B[1]+m[1],'x',KOY,15)
o+=ko(A,'A',-11,4)+ko(B,'B',-11,-4)
b3=kutuk(270,P8+P5,o,18,20)

SEK=[('1',g['f1'],'Yedigende bir köşeden çizilen 4 köşegen ve oluşan 5 üçgen'),
('2',g['f2'],'Altıgenin bir köşeden çizilen köşegenlerle 4 üçgene ayrılması'),
('3',g['f3'],'Beşgenin kenarları uzatılarak gösterilen a, b, c, d, e dış açıları'),
('4',g['f4'],'Düzgün dokuzgende 40 derecelik merkez ve dış açı, 140 derecelik iç açı'),
('5',g['f5'],'Düzgün beşgende köşegenler ve düzgün sekizgende uzatılan kenarlar'),
('6',g['f6'],'6 eşkenar üçgene ayrılmış düzgün altıgen ve 2a, a kök 3 köşegenleri'),
('7',g['f7'],'Ortak kenarlı kare ve düzgün altıgen, 150 derecelik açı ve ikizkenar üçgen'),
('ornek-1',b1,'Düzgün onikigende bir köşeden çizilen köşegenler'),
('ornek-2',b2,'Beş iç açısı verilen, altıncı açısı x olan altıgen'),
('ornek-3',b3,'AB kenarı ortak düzgün sekizgen ve düzgün beşgen arasındaki x açısı')]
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
W='https://www.mustafaktoriyel.com'
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n{sek(f"ornek-{n}")}\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
Y=f'''<p style="text-align:center"><a href="{O}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="Çokgenler konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Çokgen sorularının çoğu tek bir hamleyle açılır: şekli üçgenlere ayırmak. Bu sayfada şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var. Anlatılanlar dışbükey çokgenler içindir.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Köşegen sayısı</h2>
{sek('1')}
<p>n kenarlı çokgende bir köşeden <strong>n − 3</strong> köşegen çıkar ve <strong>n − 2</strong> üçgen oluşur. Toplam köşegen sayısı <strong>n(n − 3) / 2</strong> olur.</p>

<h2>İç açılar toplamı</h2>
{sek('2')}
<p><strong>(n − 2) · 180°.</strong> Altıgende 4 üçgen vardır: 4 · 180° = 720°.</p>

<h2>Dış açılar toplamı</h2>
{sek('3')}
<p>Kenar sayısı ne olursa olsun toplam <strong>360°</strong> olur. Her köşede iç açı + dış açı = 180°.</p>

<h2>Düzgün çokgen</h2>
{sek('4')}
<p>Dış açı ve merkez açı <strong>360° / n</strong>, iç açı <strong>180° − 360° / n</strong> olur. Şekildeki dokuzgende bu değerler 40° ve 140°'dir.</p>

<h2>Düzgün beşgen ve sekizgen</h2>
{sek('5')}
<p>Beşgenin iç açısı <strong>108°</strong>; köşegenler çizilince 36°-72°-72° üçgeni görünür. Sekizgenin iç açısı <strong>135°</strong>; kenarlar uzatılınca köşelerde dik kenarı a√2/2 olan ikizkenar dik üçgenler oluşur.</p>

<h2>Düzgün altıgen</h2>
{sek('6')}
<p>Merkezi köşelere birleştir: kenarı a olan 6 eşkenar üçgen elde edersin. Uzun köşegen <strong>2a</strong>, kısa köşegen <strong>a√3</strong>, alan <strong>3√3a² / 2</strong> olur.</p>

<h2>Yan yana çokgenler</h2>
{sek('7')}
<p>Ortak kenar, eşit uzunlukları bir çokgenden ötekine taşır. İkizkenar üçgeni bul ve bir noktadaki açıların toplamının <strong>360°</strong> olduğunu kullan.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>n(n − 3) sonucunu <strong>2'ye bölmeyi</strong> unutma.</li>
<li>360° / n iç açı değil, <strong>dış açıdır</strong>.</li>
<li>Dış açılar toplamı kenar sayısıyla <strong>büyümez</strong>.</li>
<li>Düzgün altıgende kısa köşegen 2a değil, <strong>a√3</strong> olur.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Düzgün onikigenin toplam kaç köşegeni vardır?","Bir köşeden 12 − 3 = 9 köşegen çıkar. Toplam 12 · 9 / 2 = 54.","54")}
{ex(2,"Bir altıgenin beş iç açısı 110°, 130°, 105°, 140° ve 115°'dir. Altıncı açı x kaç derecedir?","İç açılar toplamı 4 · 180° = 720°. Verilenlerin toplamı 600° olduğundan x = 720° − 600° = 120°.","120°")}
{ex(3,"Düzgün sekizgen ile düzgün beşgen [AB] kenarında bitişiktir. B köşesindeki x açısı kaç derecedir?","Sekizgenin iç açısı 135°, beşgeninki 108°'dir. x = 360° − 135° − 108° = 117°.","117°")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda önce şekle bak, sonra formülü kendin yaz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Kenarları eşit olan her çokgen düzgün müdür?</h3>
<p>Hayır. Düzgün çokgende hem kenarlar hem açılar eşit olmalıdır.</p>

<h3>Kenar sayısını iç açıdan nasıl bulurum?</h3>
<p>Düzgün çokgende önce dış açıyı bul (180° − iç açı), sonra 360°'yi dış açıya böl.</p>

<h3>Formülleri ezberlemek şart mı?</h3>
<p>Bir köşeden köşegen çizip üçgenleri sayarsan iç açılar toplamını her zaman yeniden bulabilirsin.</p>

<!-- mf-ilgili -->
<h2>Çokgenler öncesinde ve sonrasında ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/11/aclar-konu-ozeti-60-yeni-nesil-soru.html">Açılar</a>: bir noktadaki ve üçgendeki açı toplamları</li>
<li><a href="{W}/2026/12/ozel-ucgenler-konu-ozeti-30-yeni-nesil.html">Özel Üçgenler</a>: a√3 ve a√2/2 uzunlukları buradan gelir</li>
<li><a href="{W}/2026/12/acikenar-bagintilari-konu-ozeti-30-yeni.html">Açı – Kenar Bağıntıları</a>: bir önceki konu</li>
</ul>
<p><strong>Sıradaki konu:</strong> Dörtgenler.</p>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
'''
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Çokgenler","Geometri","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: altıgen = 4 üçgen ----------
P=reg(6,108);i0=2;o=''
for k,r in enumerate(('#FFE3C7','#E3ECFF','#DEF3E7','#FDF0C2')):
    t=(P[i0],P[(i0+k+1)%6],P[(i0+k+2)%6]);o+=cok(t,r,'none',0)
o+=cok(P,'none',KOY,6)+cok_kose(P,i0,CA,4)
for k in range(4):
    t=(P[i0],P[(i0+k+1)%6],P[(i0+k+2)%6])
    l=[math.dist(t[1],t[2]),math.dist(t[0],t[2]),math.dist(t[0],t[1])]
    m=[sum(w*v[j] for w,v in zip(l,t))/sum(l) for j in(0,1)];o+=tx(m[0],m[1],'180°',CC,21)
o+=f'<circle cx="{P[i0][0]:.1f}" cy="{P[i0][1]:.1f}" r="8" fill="{KOY}"/>'
xs=[p[0] for p in P];ys=[p[1] for p in P]
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="{min(xs)-18:.0f} {min(ys)-14:.0f} {max(xs)-min(xs)+36:.0f} {max(ys)-min(ys)+28:.0f}" width="420" height="300" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Geometri","baslik":"Çokgenler","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"(<i>n</i> − 2) · 180°","tema":"turuncu"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- yerel önizleme (telefon genişliği) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #c9a;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#855;font-size:13px">PDF görüntüleyici: \1</div>',P_)
os.makedirs('/tmp/onizleme',exist_ok=True)
open('/tmp/onizleme/blog.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    pg.goto('file:///tmp/onizleme/blog.html');pg.wait_for_load_state('load')
    H_=pg.evaluate('document.documentElement.scrollHeight');n=math.ceil(H_/1400)
    for i in range(n):pg.screenshot(path=f'/tmp/onizleme/blog-{i+1}.png',full_page=True,clip={'x':0,'y':i*H_/n,'width':390,'height':H_/n})
    print(n,'parça',pg.evaluate('document.documentElement.scrollWidth'));b.close()
