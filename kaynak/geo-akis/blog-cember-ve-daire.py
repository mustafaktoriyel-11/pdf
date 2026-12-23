"""Çember ve Daire: blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-cember-ve-daire.py ; python3 araclar/gorsel.py tyt-cember-ve-daire
Onaylı özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='tyt-cember-ve-daire'
BASLIK='Çember ve Daire: Kiriş, Çevre Açı, Teğet, Alan ve 30 Soru'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('H=ozet_sayfa(')],g)
from sekil import *
OZ=g
globals().update({k:v for k,v in OZ.items() if not k.startswith('__') and k not in('g','AD','BASLIK','KOK')})

# ---------- birden çok şekilli kutular ----------
def svgler(h):return re.findall(r'<svg.*?</svg>',h,re.S)
def izgara(ogeler,sutun):
    return f'<div style="display:grid;grid-template-columns:repeat({sutun},auto);gap:10px 18px;justify-items:center;align-items:end">'+''.join(
        f'<div style="text-align:center;font:700 12.5px \'DejaVu Sans\';color:#1b2a5b">{t}<br>{v}</div>' for t,v in ogeler)+'</div>'
f2b=izgara(list(zip(('Merkez ve çevre açı','Çapı gören açı'),svgler(OZ['f2']))),2)
s3=svgler(OZ['top3']);assert len(s3)==4
f3b=izgara(list(zip(('Teğet – kiriş açı','İç açı','Dış açı','Kirişler dörtgeni'),s3)),2)
s5=svgler(OZ['top5']);assert len(s5)==3
f5b=izgara(list(zip(('İki kiriş','İki kesen','Teğet ve kesen'),s5)),1)
f6b=izgara(list(zip(('Yay uzunluğu','Tekerleğin bir turu'),svgler(OZ['f6']))),1)
s7=svgler(OZ['top7']);assert len(s7)==3
f7b=izgara(list(zip(('Daire dilimi','Halka','Daire parçası'),s7)),1)

# ---------- 3 yeni örnek şekli ----------
# 1: r=17, |AB|=30 -> merkeze uzaklık 8
u=3.6;R=17*u;d=8*u;A,B=(-15*u,d),(15*u,d);H=(0,d)
assert abs(dist(O,B)-R)<1e-6 and 17**2-15**2==8**2
o=cem(R)+ln(A,B,CA,2.2)+ln(O,H,CB,1.8)+ln(O,B,Y,1.6)+da(H,O,B,7)+nk(O)+tx(-10,-4,'O',KOY,11.5,'Serif')+hf(A,'A',208)+hf(B,'B',-28)+tx(H[0],d+13,'H',KOY,11.5,'Serif')
o+=tx(-9,d/2,'x',CB,14)+yn(O,B,'17',10,.5)
o+=ln(A,(A[0],R+14),GR,.9,'3 3')+ln(B,(B[0],R+14),GR,.9,'3 3')+dim((A[0],R+14),(B[0],R+14),'30',-11,12)
b1=cb(230,R,o,10,34)
# 2: merkez açı 3x-10, çevre açı x+15 -> x=40
x_=40;assert 3*x_-10==2*(x_+15)
R=92;A,B,C_=pt(R,215),pt(R,325),pt(R,95)
assert abs(aciz(O,A,B)-(3*x_-10))<1e-6 and abs(aciz(C_,A,B)-(x_+15))<1e-6
o=cem(R)+aci(O,A,B,'(3x − 10)°',29,CB,12,z=11)+aci(C_,A,B,'(x + 15)°',70,CC,19,z=11)+ln(O,A,Y,1.6)+ln(O,B,Y,1.6)+ln(C_,A,Y,1.6)+ln(C_,B,Y,1.6)+nk(O)+tx(11,-3,'O',KOY,11.5,'Serif')+hf(A,'A',215)+hf(B,'B',325)+hf(C_,'C',95)
b2=cb(230,R,o,16,8)
# 3: r=12, 150 derecelik dilim -> 60π
assert 12**2*150/360==60
R=68;A,B=pt(R,15),pt(R,165)
o=cem(R)+dilim(R,15,165,ACIK[0])+yay(R,15,165,Y,2.2)+ln(O,A,Y,2)+ln(O,B,Y,2)+aci(O,A,B,'150°',31,CC,15,z=12)+nk(O)+yn(O,A,'12',-10,.6,z=12)+tx(0,12,'O',KOY,11.5,'Serif')+hf(A,'A',15)+hf(B,'B',165)
b3=cb(230,R,o,8,8)

SEK=[('1',OZ['f1'],'O merkezli çemberde eşit AB ve CD kirişleri, merkezden inen d uzunluğundaki dikme ve r yarıçapı'),
('2',f2b,'Aynı yayı gören merkez açı 2α ve çevre açılar α; çapı gören dik açı'),
('3',f3b,'Teğet-kiriş açı, iç açı, dış açı ve kirişler dörtgeni'),
('4',OZ['f4'],'Dış noktadan çizilen iki eşit teğet ve teğetler dörtgeni'),
('5',f5b,'Çemberde iki kiriş, iki kesen, teğet ve kesen uzunlukları'),
('6',f6b,'l uzunluğundaki yay ve bir turda 2πr yol alan tekerlek'),
('7',f7b,'Daire dilimi, halka ve daire parçası'),
('ornek-1',b1,'Yarıçapı 17 olan O merkezli çemberde 30 birimlik AB kirişine x uzunluğunda dikme'),
('ornek-2',b2,'Merkez açısı 3x − 10, aynı yayı gören çevre açısı x + 15 derece olan çember'),
('ornek-3',b3,'Yarıçapı 12, merkez açısı 150 derece olan daire dilimi')]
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
OZU,TESTU=f'https://pdf.mustafaktoriyel.com/k/{AD}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{AD}-yeni-nesil-test/'
W='https://www.mustafaktoriyel.com'
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n{sek(f"ornek-{n}")}\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
Y=f'''<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="Çember ve daire konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Çember sorusunda ilk iş merkezi işaretleyip yarıçapı çizmektir. Sonra açıyı gördüğü yaya, uzunluğu da bir dik üçgene bağla. Bu sayfada şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Kiriş ve merkez</h2>
{sek('1')}
<p>Merkezden kirişe inen dikme kirişi <strong>ortalar</strong>. Kirişin yarısı k, merkeze uzaklığı d ise <strong>r² = d² + k²</strong> olur. Eşit kirişler merkeze eşit uzaklıktadır; en uzun kiriş <strong>çaptır</strong>.</p>

<h2>Merkez açı ve çevre açı</h2>
{sek('2')}
<p>Merkez açının ölçüsü gördüğü yaya eşittir, çevre açı ise <strong>yayın yarısıdır</strong>. Aynı yayı gören çevre açılar eşit, çapı gören çevre açı <strong>90°</strong> olur.</p>

<h2>Teğet–kiriş, iç ve dış açı</h2>
{sek('3')}
<p>Teğet–kiriş açı gördüğü yayın yarısıdır. İç açı <strong>(x + y) / 2</strong>, dış açı <strong>(x − y) / 2</strong> ile bulunur. Kirişler dörtgeninde karşı açıların toplamı <strong>180°</strong> olur.</p>

<h2>Teğet özellikleri</h2>
{sek('4')}
<p>Yarıçap, teğete <strong>değme noktasında diktir</strong>. Dışarıdaki bir noktadan çizilen iki teğet parçası eşittir. Teğetler dörtgeninde <strong>a + c = b + d</strong> yazılır; yarı çevre u ise alan <strong>u · r</strong> olur.</p>

<h2>Çemberde uzunluk</h2>
{sek('5')}
<p>İki kirişte ve iki kesende <strong>|PA| · |PB| = |PC| · |PD|</strong> bağıntısı kullanılır. Teğet ve kesende <strong>|PT|² = |PA| · |PB|</strong> olur. Her uzunluğu P noktasından başlat.</p>

<h2>Çevre ve yay uzunluğu</h2>
{sek('6')}
<p>Çemberin çevresi <strong>2πr</strong>, α derecelik yayın uzunluğu <strong>2πr · α / 360</strong> olur. Tekerlek bir turda çevresi kadar yol alır.</p>

<h2>Daire, dilim ve halka alanı</h2>
{sek('7')}
<p>Dairenin alanı <strong>πr²</strong>, dilimin alanı <strong>πr² · α / 360 = l · r / 2</strong> olur. Halkanın alanı <strong>π (R² − r²)</strong> ile, daire parçasının alanı ise <strong>dilimden üçgeni çıkararak</strong> bulunur.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>Çevre açıyı yaya eşit alma; <strong>yarısını</strong> al.</li>
<li>Kesende yalnız dış parçayı değil, <strong>P'den uzak noktaya kadar olan uzunluğu</strong> da kullan.</li>
<li>Dilimin çevresine <strong>iki yarıçapı</strong> eklemeyi unutma.</li>
<li>Soruda çap mı yarıçap mı verildiğine bak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Yarıçapı 17 birim olan O merkezli çemberde |AB| = 30 birimlik kirişe O noktasından [OH] dikmesi çiziliyor. |OH| = x kaç birimdir?","Dikme kirişi ortaladığı için |HB| = 15 olur. x² + 15² = 17², buradan x² = 64.","8")}
{ex(2,"O merkezli çemberde AB yayını gören merkez açı (3x − 10)°, aynı yayı gören ACB çevre açısı (x + 15)° ise x kaçtır?","Merkez açı çevre açının iki katıdır: 3x − 10 = 2(x + 15). Buradan x = 40.","40")}
{ex(3,"Yarıçapı 12 birim ve merkez açısı 150° olan daire diliminin alanı kaç birimkaredir?","π · 12² · 150 / 360 = π · 144 · 5 / 12 = 60π.","60π")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda önce şekle bak, sonra formülü kendin yaz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Çember ile daire arasındaki fark nedir?</h3>
<p>Çember yalnız eğri çizgidir. Daire, çemberle birlikte içinde kalan bölgedir; alanı olan dairedir.</p>

<h3>Kiriş ile çap aynı şey mi?</h3>
<p>Her çap bir kiriştir ama her kiriş çap değildir. Çap, merkezden geçen kiriştir.</p>

<h3>Her dörtgenin çevrel çemberi var mıdır?</h3>
<p>Hayır. Bunun için karşılıklı açıların toplamı 180° olmalıdır.</p>

<!-- mf-ilgili -->
<h2>Çember ve Daire öncesinde ve sonrasında ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/12/dortgenler-yamuk-paralelkenar-eskenar.html">Dörtgenler</a>: bir önceki konu, kirişler ve teğetler dörtgeninin temeli</li>
<li><a href="{W}/2026/12/dik-ucgen-ve-pisagor-konu-ozeti-30-yeni.html">Dik Üçgen ve Pisagor</a>: kiriş ve teğet uzunlukları</li>
<li><a href="{W}/2026/12/ozel-ucgenler-konu-ozeti-30-yeni-nesil.html">Özel Üçgenler</a>: yarıçaplarla oluşan ikizkenar üçgenler</li>
<li><a href="{W}/2026/12/ucgende-benzerlik-konu-ozeti-30-yeni.html">Üçgende Benzerlik</a>: kiriş ve kesen bağıntıları</li>
</ul>
<p><strong>Sıradaki konu:</strong> Katı Cisimler.</p>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
'''
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Çember ve Daire","Geometri","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: aynı yayı gören merkez ve çevre açı ----------
R=78;A,B,C_=pt(R,220),pt(R,320),pt(R,100)
o=cem(R,f='#FFF4E8',k=KOY,w=5)+yay(R,220,320,CC,9)+cok([(0,0),A,B],'#E3ECFF','none',0)+ln((0,0),A,CA,4)+ln((0,0),B,CA,4)+ln(C_,A,KOY,3.5)+ln(C_,B,KOY,3.5)
o+=arc((0,0),A,B,20,CA)+arc(C_,A,B,30,CC)+tx(0,35,'2α',CA,19)+tx(*ara(C_,(0,R*.9),.34),'α',CC,22)+f'<circle cx="0" cy="0" r="5" fill="{KOY}"/>'
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-121 -87 242 174" width="420" height="300" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Geometri","baslik":"Çember ve Daire","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>A</i> = π<i>r</i>²","tema":"turuncu"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- yerel önizleme (telefon genişliği) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #c9a;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#855;font-size:13px">PDF görüntüleyici: \1</div>',P_)
os.makedirs('/tmp/onizleme-calisma',exist_ok=True)
open('/tmp/onizleme-calisma/blog.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    pg.goto('file:///tmp/onizleme-calisma/blog.html');pg.wait_for_load_state('load')
    pg.screenshot(path='/tmp/onizleme.png',full_page=True)
    print(pg.evaluate('document.documentElement.scrollWidth'));b.close()
