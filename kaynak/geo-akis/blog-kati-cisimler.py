"""Katı Cisimler: blog şekilleri, yazı html'i, is json'u ve kapak çizimi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-kati-cisimler.py ; python3 araclar/gorsel.py tyt-kati-cisimler
Onaylı özetin şekillerini uret.py'den okur; özet dosyalarını yeniden yazmaz."""
import os,sys,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='tyt-kati-cisimler'
BASLIK='Katı Cisimler: Küp, Prizma, Silindir, Piramit, Koni ve Küre'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('H=ozet_sayfa(')],g)
from sekil import *
OZ=g
globals().update({k:v for k,v in OZ.items() if not k.startswith('__') and k not in('g','AD','BASLIK','KOK')})

# ---------- birden çok şekilli kutular ----------
def izgara(ogeler,sutun):
    return f'<div style="display:grid;grid-template-columns:repeat({sutun},auto);gap:14px 18px;justify-items:center;align-items:end">'+''.join(
        f'<div style="text-align:center;font:700 12.5px \'DejaVu Sans\';color:#1b2a5b">{t}<br>{v}</div>' for t,v in ogeler)+'</div>'
s1=izgara([('Dikdörtgenler prizması',f1a),('Küp',f1b)],2)
s2=izgara([('Üçgen prizma',g2a),('Altıgen prizma',g2b)],2)
s3_=izgara([('Silindir',g3a),('Açınımı',g3b)],1)
s5_=izgara([('Koni',g5a),('Açınımı',g5b)],2)
s6=izgara([('Küre',g6a),('Kesit',g6b),('Yarım küre',g6c)],3)
s7=izgara([('Başlangıçta su',g7a.svg()),('Küp batınca',g7b.svg()),('Benzer koniler',g7c)],3)

# ---------- 3 yeni örnek şekli ----------
def etiket(t,p,m,c_=KOY):t.zemin(p,m,12.5).yz(p,m,c_,12.5)
# 1: tabanı eşkenar dörtgen (köşegenler 6 ve 8) olan dik prizma, h=9 -> yanal alan 180
assert 3**2+4**2==5**2 and 4*5*9==180
u=20;t=T();V,F=prizma_v([(-4,0),(0,-3),(4,0),(0,3)],9);P=cokyuz(t,V,F,u);G=orta(P)
t.ln(P[4],P[6],CA,1.6).ln(P[5],P[7],CB,1.6)
etiket(t,ara(P[4],P[6],.27),'8',CA);etiket(t,ara(P[5],P[7],.25),'6',CB)
i=max(range(4),key=lambda i:P[i][0]);dis(t,P[i],P[i+4],'9',KOY,11,12.5,.5,G);b1=t.svg()
# 2: r=7, V=392π -> h=24, l=25, yanal alan 175π
assert 7**2*24/3==392 and 7**2+24**2==25**2 and 7*25==175
t=T();koni_olcu(t,7,24,9,hs='h',rs='7',ls='l');b2=t.svg()
# 3: r=6 silindir kap, r=3 bilye -> su 1 birim yükselir
assert abs((4*3**3/3)/6**2-1)<1e-9
u=17;t=T();R,H0,HK=6,8,11;a=R*u;bb=a*K;ys=-H0*u*CF;yk=-HK*u*CF
t.yol(f'M{-a} {ys} L{-a} 0 A{a} {bb} 0 0 0 {a} 0 L{a} {ys}Z',SU,'none',0,'',.35,(-a,ys),(a,bb))
elips(t,(0,0),2.4*u,2.4*u*K,'#7f9fe0','none',0,.75)
yc=-3*u*CF;t.daire((0,yc),3*u,ACIK[1],1.8);yarim(t,(0,yc),3*u,3*u*K,False,GZ,1.2,KES);yarim(t,(0,yc),3*u,3*u*K,True,Y,1.2)
t.ln((0,yc),(3*u,yc),CA,2.2).nk((0,yc));etiket(t,(1.5*u,yc-10),'3',CA)
elips(t,(0,ys),a,bb,SU,'#3b6fd1',1.2,.3)
yarim(t,(0,0),a,bb,False,GZ,1.2,KES);yarim(t,(0,0),a,bb);t.ln((-a,0),(-a,yk)).ln((a,0),(a,yk));elips(t,(0,yk),a,bb,'none')
t.ln((0,yk),(a,yk),CB,2.2).nk((0,yk));etiket(t,(a/2,yk-9),'6',CB);b3=t.svg()

SEK=[('1',s1,'a, b, c ayrıtlı dikdörtgenler prizması ve a ayrıtlı küp; cisim köşegenleri kesikli'),
('2',s2,'h yüksekliğinde üçgen ve altıgen dik prizma'),
('3',s3_,'r yarıçaplı, h yüksekliğinde silindir ve açınımı'),
('4',g4,"Kare dik piramitte taban ayrıtı a, yükseklik h ve yanal yükseklik h'"),
('5',s5_,'Konide r, h, l uzunlukları ve açınımda dilim açısı'),
('6',s6,'Küre, merkeze d uzaklıktaki kesit ve yarım küre'),
('7',s7,'Suya batan küple yükselen su ve benzer iki koni'),
('ornek-1',b1,'Tabanı köşegenleri 6 ve 8 olan eşkenar dörtgen, yüksekliği 9 olan dik prizma'),
('ornek-2',b2,'Taban yarıçapı 7, yüksekliği h, ana doğrusu l olan dik koni'),
('ornek-3',b3,'Taban yarıçapı 6 olan silindir kapta suya tamamen batmış 3 yarıçaplı bilye')]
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
Y=f'''<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="Katı cisimler konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Katı cisim sorusunda önce tabanı tanı, sonra dik yüksekliği bul. Eksik uzunluk çoğu zaman cismin içindeki bir dik üçgenden çıkar. Bu sayfada şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Küp ve dikdörtgenler prizması</h2>
{sek('1')}
<p>Ayrıtları a, b, c olan prizmada hacim <strong>a · b · c</strong>, alan <strong>2(ab + ac + bc)</strong>, cisim köşegeni <strong>√(a² + b² + c²)</strong> olur. Küpte bunlar <strong>a³, 6a², a√3</strong> biçimini alır.</p>

<h2>Dik prizma</h2>
{sek('2')}
<p>Hacim <strong>taban alanı · h</strong>, yanal alan <strong>taban çevresi · h</strong> ile bulunur. Toplam alan için yanal alana <strong>iki taban</strong> eklenir.</p>

<h2>Silindir</h2>
{sek('3')}
<p>Hacim <strong>πr²h</strong> olur. Yan yüz açılınca bir kenarı <strong>2πr</strong>, diğeri h olan dikdörtgen çıkar. Toplam alan <strong>2πr² + 2πrh</strong> ile bulunur.</p>

<h2>Piramit</h2>
{sek('4')}
<p>Hacim <strong>taban alanı · h / 3</strong> olur. Kare dik piramitte yanal yükseklik <strong>h'² = h² + (a / 2)²</strong>, yanal alan <strong>4 · a · h' / 2</strong> ile hesaplanır.</p>

<h2>Koni</h2>
{sek('5')}
<p>Hacim <strong>πr²h / 3</strong>, yanal alan <strong>πrl</strong> olur; ana doğru <strong>l² = r² + h²</strong> ile bulunur. Açınımdaki dilimde <strong>α / 360 = r / l</strong> yazılır.</p>

<h2>Küre</h2>
{sek('6')}
<p>Hacim <strong>4πR³ / 3</strong>, yüzey alanı <strong>4πR²</strong>, yarım kürenin toplam alanı <strong>3πR²</strong> olur. Merkeze d uzaklıktaki kesitin yarıçapı <strong>r² = R² − d²</strong> ile bulunur.</p>

<h2>Sıvı ve benzer cisimler</h2>
{sek('7')}
<p>Taşma yoksa ve cisim tamamen batıyorsa suyun yükselmesi <strong>batan hacim / taban alanı</strong> kadardır. Benzerlik oranı k ise alanlar <strong>k²</strong>, hacimler <strong>k³</strong> oranında değişir.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>Piramidin hacminde yanal yüksekliği değil, <strong>dik yüksekliği</strong> kullan.</li>
<li>Koninin yanal alanında h yerine <strong>ana doğruyu</strong> yaz.</li>
<li>Yarım kürenin toplam alanına <strong>taban dairesini</strong> ekle.</li>
<li>Yarıçap iki katına çıkınca kürenin hacmi <strong>8 katına</strong> çıkar.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Tabanı köşegen uzunlukları 6 ve 8 birim olan eşkenar dörtgen, yüksekliği 9 birim olan dik prizmanın yanal alanı kaç birimkaredir?","Eşkenar dörtgenin köşegenleri birbirini dik ortalar; bir kenar 3 ve 4 dik kenarlarından 5 olur. Yanal alan 4 · 5 · 9 = 180.","180")}
{ex(2,"Taban yarıçapı 7 birim ve hacmi 392π birimküp olan dik koninin yanal alanı kaç birimkaredir?","π · 7² · h / 3 = 392π olduğundan h = 24. l² = 7² + 24², l = 25. Yanal alan π · 7 · 25 = 175π.","175π")}
{ex(3,"Taban yarıçapı 6 birim olan silindir biçimli kapta su vardır. Yarıçapı 3 birim olan demir bilye suya tamamen batıyor ve su taşmıyor. Su kaç birim yükselir?","Bilyenin hacmi 4π · 3³ / 3 = 36π. Kabın taban alanı 36π. Yükselme 36π / 36π = 1.","1")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda önce şekle bak, sonra formülü kendin yaz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Prizma ile piramit arasındaki fark nedir?</h3>
<p>Prizmanın eş ve paralel iki tabanı vardır. Piramidin tek tabanı ve bir tepe noktası vardır.</p>

<h3>Yükseklik ile yanal yükseklik aynı mı?</h3>
<p>Hayır. Yükseklik tepeden tabana inen dikmedir; yanal yükseklik yan yüzün üzerindedir.</p>

<h3>Küp de bir prizma mıdır?</h3>
<p>Evet. Küp, bütün ayrıtları eşit olan dik prizmadır.</p>

<!-- mf-ilgili -->
<h2>Katı Cisimler öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/12/cember-ve-daire-kiris-cevre-aci-teget.html">Çember ve Daire</a>: daire alanı, çevre ve dilim</li>
<li><a href="{W}/2026/12/cokgenler-kosegen-sayisi-ic-ve-dis.html">Çokgenler</a>: düzgün altıgen tabanlar</li>
<li><a href="{W}/2026/12/dortgenler-yamuk-paralelkenar-eskenar.html">Dörtgenler</a>: kare, dikdörtgen ve eşkenar dörtgen tabanlar</li>
<li><a href="{W}/2026/12/dik-ucgen-ve-pisagor-konu-ozeti-30-yeni.html">Dik Üçgen ve Pisagor</a>: yükseklik, köşegen ve ana doğru</li>
<li><a href="{W}/2026/12/ucgende-benzerlik-konu-ozeti-30-yeni.html">Üçgende Benzerlik</a>: benzer cisimler ve kesitler</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
'''
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Katı Cisimler","Geometri","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: silindirin içinde koni ----------
t=T();a,b,H=silindir(t,3,6,26);t.yol(f'M{-a} 0 L0 {-H} L{a} 0 A{a} {b} 0 0 1 {-a} 0Z','#E3ECFF','none',0,'',1)
yarim(t,(0,0),a,b,False,GZ,2,KES);yarim(t,(0,0),a,b,True,KOY,4);elips(t,(0,-H),a,b,'none',KOY,4)
t.ln((-a,0),(-a,-H),KOY,4).ln((a,0),(a,-H),KOY,4).ln((-a,0),(0,-H),CA,4).ln((a,0),(0,-H),CA,4)
t.ln((0,0),(0,-H),CC,3,'7 5').ln((0,0),(a,0),CB,3,'7 5').nk((0,0),4);t.yz((-13,-H*.42),'h',CC,24).yz((a*.5,-13),'r',CB,24)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-122 {-H-b-8:.0f} 244 {H+2*b+16:.0f}" width="420" height="300" font-family="R">{t.o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Geometri","baslik":"Katı Cisimler","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>V</i> = π<i>r</i>²<i>h</i>","tema":"turuncu"}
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
    pg.screenshot(path='/tmp/blog-kati.png',full_page=True)
    print(pg.evaluate('document.documentElement.scrollWidth'));b.close()
