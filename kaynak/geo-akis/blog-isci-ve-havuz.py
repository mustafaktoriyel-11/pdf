"""İşçi ve Havuz Problemleri: blog şekilleri, yazı html'i, is json'u, kapak çizimi ve telefon önizlemesi.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-isci-ve-havuz.py ; python3 araclar/gorsel.py tyt-isci-ve-havuz-problemleri
Havuz şeması ve grafik onaylı özetin uret.py'sinden okunur; özet dosyaları yeniden yazılmaz."""
import os,json,re
from fractions import Fraction as F
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='tyt-isci-ve-havuz-problemleri'
BASLIK='İşçi ve Havuz Problemleri: Birlikte Çalışma, Musluk ve 30 Soru'
assert len(BASLIK)<=65
oz=KOK+f'kaynak/{AD}-konu-ozeti/uret.py'
src=open(oz,encoding='utf-8').read()
g={'__file__':oz};exec(src[:src.index('H=(f')],g)
KOYU,YESIL,ORTA,ACIK,KIR='#0f5c3a','#12894f','#7cc7a2','#cdebdc','#d02a2a'

def svg(w,h,o):return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="DejaVu Sans" font-size="11" fill="{KOYU}">{o}</svg>'
def t(x,y,s,a='middle',k=700,r=KOYU,b=11):return f'<text x="{x}" y="{y}" text-anchor="{a}" font-weight="{k}" fill="{r}" font-size="{b}">{s}</text>'
def kare(x,y,w,h,f,s=KOYU):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{s}" stroke-width="1"/>'

# 1: 12 birimlik iş; Ayşe 2, Burak 1 birim/gün
assert F(12,6)==2 and F(12,12)==1 and 12/F(2+1)==4
o=t(160,14,'İş = 12 birim')
for i in range(12):
    o+=kare(10+i*25,24,25,32,YESIL if i%3<2 else ACIK)
for d in range(4):
    x=10+d*75;o+=f'<path d="M{x+3} 63v6h69v-6" fill="none" stroke="{KOYU}"/>'+t(x+37.5,84,f'{d+1}. gün')
o+=kare(62,96,12,12,YESIL)+t(80,106,'Ayşe: 2 birim','start',400)+kare(184,96,12,12,ACIK)+t(202,106,'Burak: 1 birim','start',400)
s1=svg(320,116,o)
# 2: usta 12, çırak 24 gün; usta 3 gün yalnız, sonra birlikte
assert 3*2+6*(2+1)==24
o=t(160,14,'İş = 24 birim')+kare(10,26,75,36,YESIL)+kare(85,26,225,36,ACIK)
o+=t(47.5,49,'6 birim',r='#fff')+t(197.5,49,'18 birim')
o+=t(47.5,79,'3 gün')+t(197.5,79,'6 gün')+t(47.5,95,'yalnız usta',k=400)+t(197.5,95,'usta + çırak',k=400)
s2=svg(320,104,o)
# 3: sırayla çalışma, iş 14 birim
top,L=0,[]
for i in range(7):
    k=3 if i%2==0 else 1;m=min(k,14-top);top+=m;L.append((('A' if i%2==0 else 'B'),m,k,top))
assert top==14 and L[-1][1:3]==(2,3) and [x[3] for x in L]==[3,4,7,8,11,12,14]
o=t(10,32,'Gün','start')+t(10,58,'Kim','start')+t(10,84,'Yaptığı','start')+t(10,110,'Toplam','start')
for i,(kim,m,k,tp) in enumerate(L):
    x=66+i*36;o+=kare(x,16,36,104,'#fff' if i%2 else '#eef8f2','#9fd0b8')
    o+=t(x+18,32,i+1)+t(x+18,58,kim,r=YESIL if kim=='A' else KOYU)+t(x+18,84,f'+{m}',k=400)+t(x+18,110,tp)
s3=svg(324,126,o)
s4=g['havuz']();s5=g['grafik']()

# ---------- çözümlü örnekler (özet ve testten farklı kurgular) ----------
assert 1/(F(1,21)+F(1,28))==12
assert F(1,2)/F(1,20)==10 and F(1,2)/(F(1,20)+F(1,30))==6
net=F(1,6)+F(1,12)-F(1,8);assert net==F(1,8) and (1-2*net)/(F(1,6)+F(1,12))==3
# metindeki diğer sayılar
assert 1/(F(1,12)+F(1,24))==8 and 6*4==24 and F(1,1)/F(3,2)==F(2,3)

SEK=[('1',s1,'12 birimlik işte Ayşe günde 2, Burak günde 1 birim yapıyor; iş 4 günde bitiyor'),
('2',s2,'Usta 3 gün yalnız 6 birim yapıyor, kalan 18 birimi çırakla birlikte 6 günde bitiriyor'),
('3',s3,'A günde 3, B günde 1 birim yaparak sırayla çalışınca 14 birimlik işin gün gün tablosu'),
('4',s4,'Üstten dolduran musluk, yarı yükseklikte ve tabanda boşaltma musluğu olan havuz'),
('5',s5,'Zaman–doluluk grafiği: hızlı dolum, yavaş dolum, sabit seviye ve boşalma')]
olc={}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(device_scale_factor=3)
    for a,s_,_ in SEK:
        pg.set_content(f'<meta charset="utf-8"><body style="margin:0;background:#fff"><style>svg{{display:block}}</style><div id="k" style="display:inline-block;padding:12px 10px;background:#fff">{s_}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*1.45)}px;height:auto;border-radius:12px" /></p>'
OZU,TESTU=f'https://pdf.mustafaktoriyel.com/k/{AD}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{AD}-yeni-nesil-test/'
W='https://www.mustafaktoriyel.com'
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
TD='style="border:1px solid #c3e4d3;padding:6px 10px;text-align:center"'
def tablo(b_,sat):
    return ('<table style="border-collapse:collapse;margin:0 auto 16px;width:100%;max-width:520px"><tr>'+''.join(f'<th {TD}>{a}</th>' for a in b_)+'</tr>'
            +''.join('<tr>'+''.join(f'<td {TD}>{a}</td>' for a in s)+'</tr>' for s in sat)+'</table>')
Y=f'''<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="İşçi ve havuz problemleri konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>İşçi ve havuz sorularının hepsinde aynı şeyi sorarsın: <strong>1 günde (ya da 1 saatte) işin ne kadarı yapılıyor?</strong> Bunu bulduğunda gerisi toplama, çıkarma ve bölmedir. Bu sayfada konu özeti PDF'i, 30 soruluk yeni nesil test, kısa anlatım ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>İş ve zaman</h2>
<p>Sabit hızla çalışan biri bir işi <strong>t günde</strong> bitiriyorsa 1 günde işin <strong>1/t</strong>'sini, k günde <strong>k/t</strong>'sini yapar.</p>
<p>Kesirle uğraşmak istemiyorsan işe, sürelerin EKOK'u kadar birim ver. Ayşe bir işi 6, Burak 12 günde bitiriyorsa iş 12 birim olsun. Ayşe günde 2, Burak günde 1 birim yapar.</p>

<h2>Birlikte çalışma</h2>
<p>Birlikte çalışılırken süreler değil, <strong>bir günde yapılan işler</strong> toplanır. Ayşe ile Burak bir günde 3 birim yaptığı için 12 birimlik iş 4 günde biter.</p>
{sek('1')}
<p>A tek başına a günde, B tek başına b günde, ikisi birlikte x günde bitiriyorsa <strong>1/a + 1/b = 1/x</strong> olur. Üçüncü bir kişi varsa 1/c de eklenir. Birinin süresi isteniyorsa birlikte yapılan işten diğerininkini çıkar.</p>

<h2>Sonradan katılma, ayrılma ve kalan iş</h2>
<p>Ekip değişiyorsa süreci <strong>parçalara böl</strong>. Örneğin bir usta işi 12 günde, çırağı 24 günde yapsın. Usta 3 gün yalnız çalışır, sonra çırak da katılır.</p>
{sek('2')}
<p>İlk bölümde 6 birim yapılır. Kalan 18 birimi ikisi günde 3 birimle 6 günde bitirir; iş toplam <strong>9 günde</strong> tamamlanır. Soru "toplam kaç gün" diyorsa iki bölümü de say.</p>

<h2>Sırayla ve dönüşümlü çalışma</h2>
<p>Gün aşırı çalışmada birlikte çalışma formülü <strong>kullanılmaz</strong>. Tekrar eden turu bul, kaç tam tur sığdığına bak, kalan işi sıradaki kişiye ver. Aşağıda iş 14 birim; A günde 3, B günde 1 birim yapıyor ve A başlıyor.</p>
{sek('3')}
<p>7. gün sıra A'dadır ve yalnız 2 birim kalmıştır. A'ya günün 2/3'ü yeter; süre <strong>20/3 gün</strong> olur, iş 7. günde biter.</p>

<h2>Çalışma hızı oranı</h2>
<p>Aynı iş için <strong>hız ile süre ters orantılıdır</strong>. Önce cümleyi hız oranı olarak yaz, sonra oranı ters çevirip süreye geç.</p>
{tablo(['İfade','Hız (A : B)','Süre (A : B)'],[['A, B\'nin 2 katı hızda','2 : 1','1 : 2'],['A, B\'den %50 daha hızlı','3 : 2','2 : 3'],['A, B\'den %25 daha hızlı','5 : 4','4 : 5'],['A, B\'den %50 daha yavaş','1 : 2','2 : 1']])}

<h2>İşçi, gün ve saat</h2>
<p>İşçilerin <strong>verimi eşit ve sabitse</strong> toplam emek işçi × gün × saat çarpımıdır. Bu çarpım yapılan işle doğru orantılıdır:</p>
<p style="text-align:center"><strong>(işçi₁ · gün₁ · saat₁) / iş₁ = (işçi₂ · gün₂ · saat₂) / iş₂</strong></p>
<p>İş aynıysa çarpımları doğrudan eşitle. Örneğin işçi sayısı 2 katına çıkarsa, günlük saat aynı kaldığında süre yarıya iner.</p>

<h2>Havuz problemleri</h2>
<p>Havuz sorusu işçi sorusunun aynısıdır. Dolduran musluk işi yapar (+), boşaltan musluk geri alır (−). Akış hızları sabitse 1 saatteki net dolum, dolduranların payından boşaltanların payını çıkararak bulunur.</p>
{sek('4')}
<p>Yan yüzdeki bir boşaltma musluğu, <strong>su onun seviyesine gelmeden akıtmaz</strong>. Böyle bir soruda hesabı alt bölüm ve üst bölüm diye ikiye ayır.</p>

<h2>Zaman–doluluk grafiği</h2>
{sek('5')}
<p>Grafikte çizgi ne kadar dikse doluluk o kadar hızlı değişir. I. bölümde hızlı, II. bölümde yavaş dolum vardır. III. bölümde seviye sabittir: giren su çıkana eşittir ya da bütün musluklar kapalıdır. IV. bölümde havuz boşalır.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>Süreleri toplama; <strong>birim zamanda yapılan işleri</strong> topla.</li>
<li>Yapılan iş ile kalan işi karıştırma; kalanı <strong>1'den çıkararak</strong> bul.</li>
<li>Dakika ile saati aynı birime çevir: 1 saat 30 dakika <strong>1,5 saattir</strong>.</li>
<li>Usta ile çırağın verimi farklıysa işçi sayılarını doğrudan toplama.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Nihan bir halıyı tek başına 21 saatte, Oya 28 saatte dokuyor. İkisi de sabit hızla birlikte çalışırsa halı kaç saatte biter?","Halı 84 birim olsun. Nihan saatte 4, Oya saatte 3 birim dokur. Birlikte saatte 7 birim yaparlar: 84 ÷ 7 = 12.","12 saat")}
{ex(2,"Bir arıtma işini A ekibi 20 günde, B ekibi 30 günde yapıyor. A ekibi işin yarısını tek başına yapıyor, kalan yarıyı iki ekip birlikte bitiriyor. Hızlar sabitse iş toplam kaç gün sürer?","İş 60 birim olsun: A günde 3, B günde 2 birim yapar. İlk 30 birimi A, 10 günde bitirir. Kalan 30 birim günde 5 birimle 6 günde biter.","10 + 6 = 16 gün")}
{ex(3,"Boş bir havuzu A musluğu 6 saatte, B musluğu 12 saatte dolduruyor; tabandaki C musluğu dolu havuzu 8 saatte boşaltıyor. Üçü birlikte açılıyor, 2 saat sonra yalnız C kapatılıyor. Akış hızları sabitse havuz toplam kaç saatte dolar?","Havuz 24 birim olsun: A saatte 4, B saatte 2, C saatte −3 birim. İlk 2 saatte 2 · 3 = 6 birim dolar. Kalan 18 birim saatte 6 birimle 3 saatte dolar.","2 + 3 = 5 saat")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuyu oku, örnekleri çözümü kapatarak yeniden çöz.</li>
<li>Her soruda önce işe birim ver ve herkesin 1 günde kaç birim yaptığını yaz.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerle kontrol et, özetteki "Sık hata" bölümlerine dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>İşe kaç birim vermeliyim?</h3>
<p>Verilen sürelerin ortak katlarından herhangi biri olur. En küçüğünü (EKOK) seçersen sayılar küçük kalır.</p>

<h3>x = a · b / (a + b) formülü ne zaman kullanılır?</h3>
<p>Yalnız iki kişi (ya da iki dolduran musluk) baştan sona birlikte çalışıyorsa. Üç kişide, boşaltan muslukta ya da sırayla çalışmada kullanma.</p>

<h3>Birlikte bitirme süresi neden daha kısa çıkar?</h3>
<p>Birim zamanda daha çok iş yapılır. Herkes işe katkı veriyorsa sonuç, en hızlı olanın tek başına süresinden kısa olmalıdır.</p>

<!-- mf-ilgili -->
<h2>İşçi ve havuz problemlerinden önce ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/11/denklem-cozme-konu-ozeti-ve-30-yeni.html">Denklem Çözme</a>: bilinmeyen süreyi bulmak için</li>
<li><a href="{W}/2026/12/sayi-ve-kesir-problemleri-cumleyi.html">Sayı ve Kesir Problemleri</a>: cümleyi denkleme çevirme</li>
<li><a href="{W}/2026/11/rasyonel-saylar-konu-ozeti-30-yeni.html">Rasyonel Sayılar</a>: kesirleri toplama ve çıkarma</li>
<li><a href="{W}/2026/11/oran-orant-konu-ozeti-30-yeni-nesil-soru.html">Oran Orantı</a>: hız ile süre, işçi ile gün ilişkisi</li>
<li><a href="{W}/2026/10/ebob-ve-ekok-konu-ozeti-ve-30-yeni.html">EBOB ve EKOK</a>: işe birim verme</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
'''
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["İşçi ve Havuz Problemleri","Matematik","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: iki musluk, bir boşaltma, havuz ----------
o=(f'<rect x="92" y="138" width="236" height="130" fill="{ACIK}"/><path d="M92 138q29 -10 59 0t59 0t59 0t59 0" fill="{ACIK}" stroke="{YESIL}" stroke-width="3"/>'
   f'<path d="M92 82V268H328V82" fill="none" stroke="{KOYU}" stroke-width="7" stroke-linejoin="round"/>'
   f'<path d="M20 36H128V60" fill="none" stroke="{YESIL}" stroke-width="18"/><path d="M400 36H292V60" fill="none" stroke="{YESIL}" stroke-width="18"/>'
   f'<path d="M128 72V128M292 72V128" stroke="{YESIL}" stroke-width="5" stroke-dasharray="11 8"/>'
   f'<path d="M328 246H384V272" fill="none" stroke="{KIR}" stroke-width="16"/><path d="M384 282V304" stroke="{KIR}" stroke-width="5" stroke-dasharray="8 6"/>'
   +t(72,66,'+',r=YESIL,b=34)+t(348,66,'+',r=YESIL,b=34)+t(360,232,'−',r=KIR,b=34))
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 420 312" width="420" height="312" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Matematik","baslik":"İşçi ve Havuz Problemleri","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"1/<i>a</i> + 1/<i>b</i> = 1/<i>x</i>","tema":"yesil"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- yerel önizleme (telefon genişliği) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #7cc7a2;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#0f5c3a;font-size:13px">PDF görüntüleyici: \1</div>',P_)
os.makedirs('/tmp/onizleme-calisma',exist_ok=True)
open('/tmp/onizleme-calisma/blog.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    pg.goto('file:///tmp/onizleme-calisma/blog.html');pg.wait_for_load_state('load')
    pg.screenshot(path='/tmp/blog-onizleme.png',full_page=True)
    print('genislik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
