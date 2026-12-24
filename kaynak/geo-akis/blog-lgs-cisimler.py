"""8. Sınıf LGS Geometrik Cisimler: blog şekilleri, yazı html'i, yazı json'u, kapak çizimi ve yerel önizleme (yayımlamaz).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-lgs-cisimler.py ; python3 araclar/gorsel.py lgs-cisimler"""
import os,sys,json,re,fcntl
from playwright.sync_api import sync_playwright
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
sys.path.insert(0,KOK+'kaynak/lgs-cisimler-konu-ozeti');sys.dont_write_bytecode=True
from sekil import *
AD='lgs-cisimler'
ONIZ='/home/claude/is/yazi/cisimler/'
os.makedirs(ONIZ,exist_ok=True)
BASLIK='LGS Geometrik Cisimler: Açınımdan Silindirin Hacmine'
assert len(BASLIK)<=65

# ---------- sayısal denetim ----------
assert 2*3*4**2+120==216 and 5**2+12**2==13**2 and 3*4**2*(7-5)==96

# ---------- şekiller ----------
def cizimler():
    # 1 üç tür cisim
    s=S()
    cokyuzlu(s,prizma_v(cokgen(6,42,0),90),0,0,1,8,22);s.yazi(0,38,'prizma',14)
    silindir(s,105,0,38,90);s.yazi(105,38,'silindir',14)
    cokyuzlu(s,piramit_v(4,46,96),205,-4,1,24,22);s.yazi(205,38,'piramit',14)
    koni(s,305,0,38,96);s.yazi(305,38,'koni',14)
    yield s,'Altıgen dik prizma, dik silindir, kare dik piramit ve dik koni'
    # 2 üçgen prizma açınımı (kenarları 3, 4, 5 birim; yükseklik 5)
    s=S();b=24;x=0
    for w,d in ((3,ON),(4,YAN),(5,ON)):
        dikd(s,x,0,w*b,5*b,d);s.yazi(x+w*b/2,5*b/2+6,str(w),17);x+=w*b
    # tabanlar: 4'lük yüzün üst ve alt kenarına, 3-4-5 dik üçgen
    x0,x1=3*b,7*b
    s.cok([(x0,0),(x1,0),(x0,-3*b)],TABAN);s.cok([(x0,5*b),(x1,5*b),(x0,8*b)],TABAN)
    s.yazi(x0+28,-20,'taban',13,A);s.yazi(x0+28,5*b+32,'taban',13,A)
    yield s,'Kenarları 3, 4 ve 5 birim olan dik üçgen tabanlı prizmanın açınımı: üç dikdörtgen ve iki üçgen'
    # 3 silindir açınımı
    s=S();w=silindir_acinim(s,0,0,34,90)
    s.yazi(w/2,50,'yanal yüz',15);s.yazi(w/2-42,-12,'2πr',17,A,'end');s.cz((0,0),(w,0),A,3)
    s.cz((w/2,-34),(w/2+34,-34),A,2);s.yazi(w/2+17,-40,'r',16,A)
    s.olcu((w+12,0),(w+12,90));s.yazi(w+20,51,'h',17,KK,'start')
    yield s,'Dik silindirin açınımı: kenarları 2πr ve h olan dikdörtgen ile iki daire'
    # 4 üçgen piramit açınımı
    s=S();B,U=piramit_acinim(s,0,0,3,110,75);s.yazi(0,5,'taban',15,A)
    yield s,'Eşkenar üçgen tabanlı dik piramidin açınımı: bir taban ve üç eş ikizkenar üçgen'
    # 5 koni açınımı, r=3 a=9
    s=S();koni_acinim(s,0,0,40,120)
    s.yazi(0,104,'yay = 2πr',14,A);s.yazi(-58,26,'a = 9',15,KK,'end');s.cz((0,160),(40,160),A,2);s.daire((0,160),2.5,A,A);s.yazi(8,150,'r = 3',12,A)
    yield s,'Ana doğrusu 9, taban yarıçapı 3 olan koninin açınımı: yay uzunluğu taban çevresine eşit daire dilimi ve daire'

SEK=[(str(i+1),s.svg(pay=8),alt) for i,(s,alt) in enumerate(cizimler())]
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
S_='https://pdf.mustafaktoriyel.com'
OZ,TS=f'{AD}-konu-ozeti',f'{AD}-yeni-nesil-test'
def ex(n,soru,coz,son):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {soru}</p>\n<p><strong>Çözüm:</strong> {coz}</p>\n<p><strong>Sonuç:</strong> {son}</p>\n'
Y=f"""<p style="text-align:center"><a href="{S_}/k/{OZ}/"><img src="{S_}/gorsel/{AD}.jpg" alt="8. sınıf LGS geometrik cisimler konu özeti ve yeni nesil test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Geometrik cisimleri ezberlemenin en kolay yolu, onları açıp düzleme sermektir. Bir kutuyu ya da konserve etiketini kestiğinde hangi parçaların çıktığını görürsen eleman sayıları da formüller de yerine oturur. Aşağıda konuyu bu gözle anlatıyorum; sonunda üç çözümlü örnek var. İstersen önce konu özetini aç, sonra 20 soruluk testle kendini dene.</p>

<div class="mf-pdf" data-pdf="{OZ}"><a href="{S_}/k/{OZ}/">Geometrik Cisimler – Konu Özeti (PDF)</a></div>
<div class="mf-pdf" data-pdf="{TS}"><a href="{S_}/k/{TS}/">Geometrik Cisimler – Yeni Nesil Test (PDF)</a></div>

<h2>Hangi cisimleri öğreneceksin?</h2>
<p>8. sınıfta dört cisim var: dik prizma, dik dairesel silindir, dik piramit ve dik koni. Prizma ile silindirin iki tabanı vardır. Piramit ile koninin ise tek tabanı ve bir tepe noktası bulunur.</p>
{sek('1')}

<h2>Prizmanın elemanları ve açınımı</h2>
<p>Dik prizmada iki eş ve paralel çokgen taban, dikdörtgen biçiminde yan yüzler bulunur. Tabanı n kenarlı bir prizmada <strong>n + 2 yüz, 3n ayrıt ve 2n köşe</strong> vardır.</p>
<p>Açınımda yan yüzler yan yana dizilince tek bir dikdörtgen oluşur. Bu dikdörtgenin bir kenarı taban çevresi, öbür kenarı prizmanın yüksekliğidir.</p>
{sek('2')}

<h2>Silindirin açınımı, yüzey alanı ve hacmi</h2>
<p>Silindirin yanal yüzünü düz bir çizgi boyunca kesip açarsan dikdörtgen elde edersin. Dikdörtgenin dairelere sarılan kenarı, taban çevresi olan <strong>2πr</strong> kadardır.</p>
{sek('3')}
<ul>
<li><strong>Yüzey alanı:</strong> iki daire ve bir dikdörtgen toplanır: A = 2πr² + 2πr · h</li>
<li><strong>Hacim:</strong> prizmadaki gibi taban alanı ile yükseklik çarpılır: V = πr² · h</li>
</ul>
<p>Soruda çap verildiyse işleme başlamadan önce ikiye bölüp yarıçapı bul.</p>

<h2>Piramidin elemanları ve açınımı</h2>
<p>Piramidin tabanı bir çokgendir ve yan yüzleri tepede birleşen üçgenlerdir. Tabanı n kenarlıysa <strong>n + 1 yüz, 2n ayrıt ve n + 1 köşe</strong> olur. Düzgün tabanlı dik piramitte yan yüzler eş ikizkenar üçgenlerdir.</p>
{sek('4')}
<p>8. sınıfta piramit için alan ve hacim hesabı yoktur; elemanlarını, açınımını ve nasıl inşa edildiğini bilmen yeterli.</p>

<h2>Koninin açınımı</h2>
<p>Koni açılınca bir daire dilimi ile bir daire çıkar. Dilimin yarıçapı koninin ana doğrusu (a), yay uzunluğu ise taban çevresidir. Yani dilimin yayı, taban çemberine tam olarak sarılır: <strong>yay uzunluğu = 2πr</strong>.</p>
{sek('5')}
<p>Koni için de alan ve hacim sorulmaz.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li>Prizmanın yüzlerini sayarken iki tabanı unutmak.</li>
<li>Silindir formülünde yarıçap yerine çapı yazmak.</li>
<li>Açınımdaki dikdörtgenin uzun kenarını çap sanmak.</li>
<li>Koni diliminin yarıçapını cismin yüksekliğiyle karıştırmak.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Taban yarıçapı 4 cm olan kapalı silindirin yanal alanı 120 cm²’dir. Yüzey alanı kaç cm²’dir? (π = 3)","İki tabanın alanı 2 · 3 · 4² = 96 cm² eder. Yanal alana eklersin: 96 + 120.","216 cm²")}
{ex(2,"Yüksekliği 12 cm, taban yarıçapı 5 cm olan dik koni açılınca oluşan daire diliminin yarıçapı kaç cm’dir?","Dilimin yarıçapı ana doğrudur. Yükseklik, yarıçap ve ana doğru dik üçgen oluşturur: a² = 5² + 12² = 169.","13 cm")}
{ex(3,"Taban yarıçapı 4 cm olan silindir bardakta 5 cm yüksekliğinde su var. İçine bir taş tamamen batırılınca su taşmadan 7 cm’ye yükseliyor. Taşın hacmi kaç cm³’tür? (π = 3)","Taşın hacmi yükselen su kadardır: 3 · 4² · (7 − 5).","96 cm³")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Evdeki bir ilaç kutusunu ya da kâğıt havlu rulosunu kesip açınımını incele.</li>
<li>Konu özetindeki “Sen dene” sorularını kâğıtta çöz.</li>
<li>20 soruluk testi 30 dakika süre tutarak çöz.</li>
<li>Yanlışlarını kısa çözümlerden kontrol et ve özette ilgili kutuya dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>
<h3>Küp bir prizma mıdır?</h3>
<p>Evet. Küp, bütün yüzleri kare olan bir dik prizmadır.</p>
<h3>Silindir prizma sayılır mı?</h3>
<p>Hayır, çünkü tabanı çokgen değil dairedir. Yine de hacmi aynı mantıkla, taban alanı ile yükseklik çarpılarak bulunur.</p>
<h3>Bir cismin tek bir açınımı mı vardır?</h3>
<p>Hayır. Aynı cismi farklı ayrıtlardan keserek farklı açınımlar elde edebilirsin. Ama her dizilim katlanınca o cismi vermez.</p>

<!-- mf-ilgili -->
<h2>Bu konudan önce neyi bilmelisin?</h2>
<p><strong>Önce bunları bil:</strong> çokgenlerin adları, dikdörtgenin ve dairenin alanı, çemberin çevresi, Pisagor bağıntısı.</p>
"""
Y=Y.replace(' · ','&nbsp;·&nbsp;')
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["8. Sınıf","LGS"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: silindir, koni, kare piramit ----------
s=S()
silindir(s,70,190,56,130)
koni(s,185,190,48,150)
cokyuzlu(s,piramit_v(4,58,110),292,178,1,24,24)
s.cz((70,60),(126,60),A,3);s.daire((70,60),4,A,A)
ic=''.join(s.g)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 360 232" width="420" height="271">{ic}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"8. Sınıf · LGS","baslik":"Geometrik Cisimler","alt":"<b>Konu Özeti</b> + 20 Yeni Nesil Soru","formul":"<i>V</i> = π<i>r</i><sup>2</sup> · <i>h</i>","tema":"lgs"}
with open('/home/claude/is/konular.lock','a') as kilit:
    fcntl.flock(kilit,fcntl.LOCK_EX)
    L=json.load(open(j,encoding='utf-8'))
    if not any(k['ad']==AD for k in L):
        t=open(j,encoding='utf-8').read().rstrip();assert t.endswith(']')
        open(j,'w',encoding='utf-8').write(t[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
    json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc)

# ---------- önizleme (400 px) ----------
P=Y.replace(S_+'/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P=re.sub(r'<div class="mf-pdf" data-pdf="[^"]+"><a[^>]*>(.*?)</a></div>',r'<div style="border:2px dashed #007A91;border-radius:10px;padding:14px;margin:10px 0;text-align:center;color:#00525F;font-size:13px">PDF görüntüleyici: \1</div>',P)
open(ONIZ+'onizleme.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px;line-height:1.3">{BASLIK}</h1>{P}</body>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={'width':400,'height':860},device_scale_factor=1.5)
    pg.goto('file://'+ONIZ+'onizleme.html');pg.wait_for_load_state('load')
    pg.screenshot(path=ONIZ+'onizleme.png',full_page=True)
    print('genişlik',pg.evaluate('document.documentElement.scrollWidth'));b.close()
