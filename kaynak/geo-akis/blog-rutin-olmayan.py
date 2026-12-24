"""TYT Rutin Olmayan Problemler: blog şekilleri, yazı html'i, yazı json'u ve kapak çizimi (yeşil tema).
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-rutin-olmayan.py ; python3 araclar/gorsel.py tyt-rutin-olmayan-problemler
Örneklerin kurgusu ve sayıları özet ile testtekilerden ayrıdır."""
import os,json,re,math
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='tyt-rutin-olmayan-problemler'
BASLIK='Rutin Olmayan Problemler: Hazır Formül Yoksa Nereden Başlanır?'
assert len(BASLIK)<=65,len(BASLIK)
KOYU,ORTA,ACIK,ZEMIN,KIRMIZI='#0f5c3a','#1b8a5a','#8fd0ae','#edf8f2','#d02a2a'

# ---------- çizim yardımcıları ----------
def tx(x,y,m,boy=13,renk=KOYU): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="{boy}" font-weight="700" fill="{renk}">{m}</text>'
def cz(d,k=1.6,renk=KOYU): return f'<path d="{d}" fill="none" stroke="{renk}" stroke-width="{k}" stroke-linecap="round"/>'
def kr(x,y,w,h,d='#fff',r=3): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{d}" stroke="{KOYU}" stroke-width="1.5"/>'
def da(x,y,r,d=ORTA): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{d}" stroke="{KOYU}" stroke-width="1.2"/>'
def svg(w,h,g): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{g}</svg>'

def kesim():
    g=''.join(kr(20+i*64,28,64,20,ACIK,0) for i in range(5))
    g+=''.join(cz(f'M{20+i*64} 20V56',2.6,KIRMIZI) for i in range(1,5))
    g+=''.join(tx(52+i*64,72,str(i+1)) for i in range(5))+tx(180,13,'5 parça, 4 kesim')
    return svg(360,80,g)
def agac(x,y): return cz(f'M{x} {y}V{y-13}',2.4)+da(x,y-19,8)
def yol():
    g=tx(170,14,'Düz yol: 5 ağaç, 4 aralık')+cz('M30 58H310',2)
    g+=''.join(agac(30+i*70,58) for i in range(5))+''.join(tx(65+i*70,74,f'{i+1}. aralık',11) for i in range(4))
    g+=tx(170,108,'Kapalı çevre: 8 ağaç, 8 aralık')
    g+=f'<circle cx="170" cy="182" r="48" fill="none" stroke="{KOYU}" stroke-width="2"/>'
    g+=''.join(da(round(170+48*math.cos(i*math.pi/4),1),round(182+48*math.sin(i*math.pi/4),1),8) for i in range(8))
    return svg(340,242,g)
def kat():
    g=''
    for i,ad in enumerate(['1. kat','2. kat','3. kat','4. kat']):
        y=150-i*44;g+=cz(f'M60 {y}H200',2.4)+tx(32,y+4,ad,12)
    for i in range(3):
        y=150-i*44;g+=cz(f'M100 {y}'+f'h14v-11'*4,1.6,ORTA)+tx(245,y-18,f'{i+1}. ara',12)
    return svg(285,160,g)
def zaman():
    g=''
    for y,a,ad in ((34,3,'3 günde bir'),(84,4,'4 günde bir')):
        g+=tx(170,y-18,ad,12)+cz(f'M20 {y}H332',1.4)
        g+=''.join(da(20+g_*26,y,7,KIRMIZI if g_%12==0 else ORTA) for g_ in range(0,13,a))
    g+=''.join(tx(20+i*26,108,str(i),11) for i in range(13))+tx(170,126,'gün',11)
    return svg(352,132,g)
def dizi():
    ren=['#1b8a5a','#fff','#fff','#f2b632']
    g=''.join(da(24+i*27,30,11,ren[i%4])+tx(24+i*27,60,str(i+1),11) for i in range(12))
    for t in range(3):
        x=12+t*108;g+=cz(f'M{x+2} 14V8H{x+104}V14')+tx(x+53,74+4,f'{t+1}. tur',12)
    return svg(345,86,g)
def ucgen():
    g='';x0=10;b,h=36,31
    for n in (1,2,3):
        kose=[(x0+i*b/2,42 if i%2==0 else 42-h) for i in range(n+2)]
        for i in range(n+1): g+=cz(f'M{kose[i][0]} {kose[i][1]}L{kose[i+1][0]} {kose[i+1][1]}',3,ORTA)
        for i in range(n): g+=cz(f'M{kose[i][0]} {kose[i][1]}L{kose[i+2][0]} {kose[i+2][1]}',3,ORTA)
        w=(n+1)*b/2;g+=tx(x0+w/2,64,f'{2*n+1} çöp',12);x0+=w+52
    return svg(int(x0-40),72,g)
def akis():
    g=''
    for x,m in ((8,'?'),(148,'ara'),(288,'18')): g+=kr(x,32,54,32,ZEMIN)+tx(x+27,53,m,15)
    for x,a,b in ((62,'+ 4',"− 4"),(202,'· 2',': 2')):
        g+=cz(f'M{x+8} 40H{x+78}')+cz(f'M{x+71} 35L{x+78} 40L{x+71} 45')+tx(x+43,26,a,13)
        g+=cz(f'M{x+78} 56H{x+8}',1.6,KIRMIZI)+cz(f'M{x+15} 51L{x+8} 56L{x+15} 61',1.6,KIRMIZI)+tx(x+43,78,b,13,KIRMIZI)
    return svg(350,86,g)
def kotu():
    g=tx(170,14,'En kötü ilk 3 çekiliş: her renkten 1')
    for i,(d,ad) in enumerate((('#d9534f','kırmızı'),('#3b7dd8','mavi'),('#f2b632','sarı'))):
        x=50+i*60;g+=da(x,48,17,d)+tx(x,82,ad,11)
    g+=cz('M208 48H238')+cz('M231 43L238 48L231 53')+da(272,48,17,'#fff')+tx(272,53,'4.',13)+tx(272,82,'eş oluşur',11)
    return svg(340,90,g)
def terazi():
    g=cz('M60 40H300',3)+cz('M180 40V108',4)+f'<path d="M150 120L180 100L210 120Z" fill="{KOYU}"/>'
    for x in (60,300): g+=cz(f'M{x} 40L{x-44} 92M{x} 40L{x+44} 92',1.2)+cz(f'M{x-50} 92H{x+50}',4)
    g+=''.join(kr(x,66,24,24,ACIK) for x in (34,62))
    g+=''.join(da(268+i*16,83,7.5) for i in range(5))
    g+=tx(60,114,'2 kutu',12)+tx(300,114,'5 top',12)
    return svg(360,126,g)
def paralar():
    g=''
    for k,ad in enumerate(('sol kefe','sağ kefe','kenarda')):
        x=14+k*116;g+=kr(x,8,96,44,ZEMIN,10)+''.join(da(x+20+i*28,30,11,'#f2b632') for i in range(3))+tx(x+48,70,ad,12)
    return svg(354,78,g)

SEK=[('1',kesim(),'Bir çubuğu 5 parçaya ayırmak için 4 kesim gerekir'),
 ('2',yol(),'Düz yolda ağaç sayısı aralıktan 1 fazla, kapalı çevrede aralık sayısına eşittir'),
 ('3',kat(),'1. kattan 4. kata üç kat arası vardır'),
 ('4',zaman(),'3 ve 4 günde bir tekrar eden iki işin 12 günde bir çakışması'),
 ('5',dizi(),'4 boncukluk turu üç kez tekrar eden dizi'),
 ('6',ucgen(),'Kibrit çöpleriyle yan yana 1, 2 ve 3 üçgen: 3, 5 ve 7 çöp'),
 ('7',akis(),'İşlemleri sondan başa ters işlemlerle geri alma şeması'),
 ('8',kotu(),'Aynı renkten iki bilyeyi garantilemek için en kötü durum'),
 ('9',terazi(),'Sol kefesinde 2 kutu, sağ kefesinde 5 top olan dengedeki terazi'),
 ('10',paralar(),'9 parayı 3’erli üç gruba ayırıp ikisini tartma')]
olc={}
from playwright.sync_api import sync_playwright
CHR="/usr/bin/google-chrome"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHR);pg=b.new_page(device_scale_factor=3)
    for a,s_,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><style>svg{{display:block;margin:auto}}</style><div id="k" style="display:inline-block;padding:12px 10px;background:#fff">{s_}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*1.25)}px;height:auto;border-radius:12px" /></p>'

# ---------- denetimler: metindeki ve örneklerdeki her sayı ----------
assert 5-1==4 and len(range(1,4))==3                    # kesim, kat arası
assert (15-1)*6==84                                     # örnek 1
assert math.lcm(3,4)==12 and math.lcm(4,6)==12
assert len([d for d in range(1,51) if d%4==0 and d%6==0])==4   # örnek 2
assert 30%4==2 and ['yeşil','beyaz','beyaz','sarı'][(30-1)%4]=='beyaz'
assert [3+(n-1)*2 for n in (1,2,3)]==[3,5,7] and 3+24*2==51    # örnek 3
assert (7+4)*2==22 and 18/2-4==5
x=28;x-=x//2+2;assert x==12;x-=x//2+1;assert x==5              # örnek 4
assert 50+(8-3)*12==110                                 # örnek 5
assert 8+6+1==15 and 3+1==4                             # örnek 6
assert 3**2==9                                          # örnek 7: iki tartı 9 parayı ayırır
assert 3**1<9                                           # tek tartı yetmez
g_=1
while 6+5*(g_-1)<46: g_+=1
assert g_==9 and g_+(g_-1)==17                          # örnek 8

def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
def tablo(bas,satirlar):
    TD='style="border:1px solid #c3e4d3;padding:5px 10px"'
    return ('<table style="border-collapse:collapse;margin:10px auto">\n<tr>'+''.join(f'<th style="border:1px solid #c3e4d3;padding:5px 10px;background:#dcf1e6;color:#0c4a2f">{h}</th>' for h in bas)+'</tr>\n'
            +''.join('<tr>'+''.join(f'<td {TD}>{h}</td>' for h in s)+'</tr>\n' for s in satirlar)+'</table>')
OZU,TESTU=f'https://pdf.mustafaktoriyel.com/k/{AD}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{AD}-yeni-nesil-test/'
W='https://www.mustafaktoriyel.com'

# ---------- mf-ilgili: yalnız liste.json'da yazısı olan konular ----------
PDFLER=json.load(open(KOK+'liste.json',encoding='utf-8'))['pdfler']
def yazi_url(pid):
    y=[p['yazi'] for p in PDFLER if p['id']==pid and p.get('yazi')];assert len(y)==1,pid
    return W+y[0]
ILGILI=''.join(f'<li><a href="{yazi_url(i+"-konu-ozeti")}">{ad}</a>: {neden}</li>\n' for i,ad,neden in (
    ('tyt-bolme-ve-bolunebilme','Bölme ve Bölünebilme','tekrar eden durumlarda kalanı yorumlamak için'),
    ('tyt-ebob-ekok','EBOB ve EKOK','farklı aralıklarla tekrarlayanların çakıştığı anı bulmak için'),
    ('tyt-sayi-ve-kesir-problemleri','Sayı ve Kesir Problemleri','cümleyi işleme çevirme alışkanlığı için')))

Y=f"""<p style="text-align:center"><a href="{OZU}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="TYT rutin olmayan problemler konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Rutin olmayan problemde hangi formülü kullanacağın baştan belli değildir. İşe küçük bir durumu deneyerek başla: birkaç adımı say ya da çiz, kuralı gör, sonra büyük sayıya uygula. Aşağıda TYT için konu özeti PDF'i, 30 soruluk yeni nesil test, temel kurallar ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<h2>Kesme, aralık ve basamak</h2>
<p>Sayman gereken çoğu zaman parça değil, <strong>kesim ya da aralıktır</strong>. Düz bir çubukta kesim sayısı parça sayısından 1 eksiktir.</p>
{sek('1')}
<p>İki ucuna da ağaç dikilen düz yolda <strong>ağaç = aralık + 1</strong>, kapalı bir çevrede ise <strong>ağaç = aralık</strong> olur.</p>
{sek('2')}
<p>Merdivende de kat arası sayılır: 1. kattan n. kata <strong>n − 1</strong> kat arası çıkılır.</p>
{sek('3')}

<h2>Periyodik durumlar</h2>
<p>Farklı aralıklarla tekrar eden işler, aralıkların <strong>EKOK</strong>'u kadar süre sonra yeniden birlikte olur.</p>
{sek('4')}
<p>Tekrar eden dizide n. elemanı bulmak için n'yi tur uzunluğuna böl ve <strong>kalana</strong> bak. Kalan 0 ise eleman turun sonuncusudur.</p>
{sek('5')}
<p>Şekilde tur 4 boncuktur. 30 = 4 · 7 + 2 olduğundan 30. boncuk turun 2. boncuğuyla aynı renktedir: beyaz.</p>

<h2>Sayı ve şekil örüntüleri</h2>
<p>Her adımda artış aynıysa <strong>n. adım = ilk adım + (n − 1) · artış</strong> olur. Şekil örüntüsünde yeni adımda nelerin eklendiğine bak; ortak kenarı iki kez sayma.</p>
{sek('6')}

<h2>Tersten çözme</h2>
<p>Son durum verilmişse sondan başla. İşlemleri <strong>ters sırayla</strong> ve <strong>ters işlemle</strong> geri al. Örneğin bir sayıya 4 ekleyip sonucu 2 ile çarpınca 18 çıkıyorsa önce 2'ye böl, sonra 4 çıkar.</p>
{sek('7')}

<h2>Tablo ve kural okuma</h2>
<p>Soru yeni bir işlem, puanlama ya da tarife tanımlıyorsa kuralı aynen uygula. Sayıları harflerin yerine verilen sırayla yaz, dilimin hangi sayıdan başladığını kontrol et.</p>

<h2>En az, en çok ve garanti</h2>
<p><strong>“Kesinlikle”</strong> ya da <strong>“garanti”</strong> sözünü görünce en şanssız durumu düşün: istenen gerçekleşmeden alınabilecek en çok sayıyı bul ve 1 ekle. Üç renkten aynı renkte 2 bilye isteniyorsa ilk 3 bilye farklı gelebilir; 4. bilye eşi tamamlar.</p>
{sek('8')}

<h2>Tartma, taşıma ve geçiş</h2>
<p>Dengedeki terazinin iki kefesinden aynı cisimleri çıkarırsan denge bozulmaz. Bir cismin yerine ona denk olanları da koyabilirsin.</p>
{sek('9')}
<p>Taşıma sorusunda bölme tam çıkmazsa kalan için bir sefer daha gerekir. Geçiş sorularında aracı geri getiren kişiyi ve dönüş yolculuğunu unutma.</p>

<h2>Sık tuzaklar</h2>
{tablo(('Durum','Dikkat et'),[('Parçalara ayırma','Kesim sayısı parça sayısı değildir'),('Saatin çalma süresi','Süre vuruşlar arasındaki aralıklarda geçer'),('Kalanın 0 çıkması','Turun ilk değil, son elemanı'),('Düz yol ve kapalı çevre','“+ 1” yalnız iki ucu dikili düz yolda')])}

<h2>Çözümlü örnekler</h2>

{ex(1,"Düz bir yola, iki uçta da birer tane olacak şekilde 6 m arayla 15 direk dikilmiştir. İlk direkle son direk arası kaç metredir?","15 direk arasında 14 aralık vardır. 14 · 6 işlemi yapılır.","84 metre")}
{ex(2,"Bir saksı 4 günde bir, başka bir saksı 6 günde bir sulanıyor. İkisi bugün birlikte sulandı. Bundan sonraki 50 günde kaç kez daha birlikte sulanır?","EKOK(4, 6) = 12 olduğundan 12, 24, 36 ve 48. günlerde çakışırlar.","4 kez")}
{ex(3,"Kibrit çöpleriyle yukarıdaki düzende yan yana 25 üçgen yapmak için kaç çöp gerekir?","İlk üçgen 3 çöp, sonraki her üçgen 2 çöp ister: 3 + 24 · 2.","51 çöp")}
{ex(4,"Bir satıcı yumurtalarının önce yarısından 2 fazlasını, sonra kalanın yarısından 1 fazlasını satıyor. Geriye 5 yumurta kaldığına göre başta kaç yumurtası vardı?","Sondan başla. İkinci satıştan önce (5 + 1) · 2 = 12, ilk satıştan önce (12 + 2) · 2 = 28 yumurta vardır.","28 yumurta")}
{ex(5,"Bir kargo şirketi ilk 3 kg için 50 TL, sonraki her kilogram için 12 TL alıyor. 8 kg'lık paketin ücreti kaç TL'dir?","İlk dilimin üstünde 8 − 3 = 5 kg kalır: 50 + 5 · 12.","110 TL")}
{ex(6,"Çekmecede 4 siyah, 6 beyaz, 8 gri çorap vardır. Her renkten en az bir çorap aldığından emin olmak için bakmadan en az kaç çorap çekmelisin?","En kötü durumda en kalabalık iki rengin tamamı gelir: 8 + 6 = 14. Sıradaki çorap üçüncü renktendir.","15 çorap")}
{ex(7,"Görünüşü aynı 9 paradan biri ötekilerden hafiftir. Eşit kollu teraziyle hafif para en az kaç tartıda kesin bulunur?","Paraları 3'erli üç gruba ayır ve iki grubu tart. Denge bozulursa hafif olan kalkan kefededir, bozulmazsa kenardaki gruptadır. Bulunan gruptan iki parayı tartmak yeter. Tek tartının yalnız üç sonucu olduğu için 9 parayı ayıramaz.","2 tartı")}
{sek('10')}
{ex(8,"46 kişi, en çok 6 kişi alan tek bir kayıkla karşıya geçecek. Her dönüşte kayığı 1 kişi geri getiriyor. En az kaç geçiş gerekir?","Son gidişte 6, önceki her gidişte net 5 kişi karşıda kalır. 6 + 8 · 5 = 46 olduğundan 9 gidiş, 8 dönüş vardır.","17 geçiş")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda kuralı oku, örnekleri çözümü kapatarak çöz.</li>
<li>Takıldığın soruda küçük sayılarla dene ve bir şekil ya da liste çiz.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlışlarında soruyu yeniden oku; hangi koşulu kaçırdığını not et.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Rutin olmayan problemler için ezber gerekir mi?</h3>
<p>Birkaç kural işini kısaltır ama asıl beceri, verilen durumu küçük bir örnekle anlayıp kuralı kendin görmektir.</p>

<h3>Soruya nereden başlayacağımı bilmiyorsam ne yapmalıyım?</h3>
<p>Ne sorulduğunu bir cümleyle yaz. Sonra ilk birkaç adımı tek tek dene, tablo yap ya da sondan geriye git.</p>

<h3>Bulduğum sonucu nasıl kontrol ederim?</h3>
<p>Sonucu sorudaki koşullarda baştan yürüt. “En az” sorusunda bir eksiğiyle neden olmadığını da göster.</p>

<!-- mf-ilgili -->
<h2>Rutin Olmayan Problemler öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
{ILGILI}</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
"""
os.makedirs(KOK+'blogger/yazilar',exist_ok=True)
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Rutin Olmayan Problemler","Problemler","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: çubuk kesme ve kibrit örüntüsü ----------
o=''.join(kr(i*52,0,52,26,ACIK,0) for i in range(5))+''.join(cz(f'M{i*52} -9V35',3.5,KIRMIZI) for i in range(1,5))
kose=[(22+i*36,128 if i%2==0 else 66) for i in range(7)]
o+=''.join(cz(f'M{kose[i][0]} {kose[i][1]}L{kose[i+1][0]} {kose[i+1][1]}',5,ORTA) for i in range(6))
o+=''.join(cz(f'M{kose[i][0]} {kose[i][1]}L{kose[i+2][0]} {kose[i+2][1]}',5,ORTA) for i in range(5))
o+=''.join(da(x,y,4.5,KOYU) for x,y in kose)
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="-12 -28 284 174" width="420" height="257">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Matematik","baslik":"Rutin Olmayan Problemler","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"5 parça → 4 kesim","tema":"yesil"}
L=json.load(open(j,encoding='utf-8'))
if not any(k['ad']==AD for k in L):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük',olc,len(BASLIK))

# ---------- yerel önizleme (telefon genişliği, tek görüntü) ----------
P_=Y.replace('https://pdf.mustafaktoriyel.com/gorsel/','file://'+KOK+'gorsel/').replace(' loading="lazy"','')
P_=re.sub(r'<div class="mf-pdf" data-pdf="([^"]+)"></div>',r'<div style="border:2px dashed #9c9;border-radius:10px;padding:16px;margin:10px 0;text-align:center;color:#575;font-size:13px">PDF görüntüleyici: \1</div>',P_)
open('/tmp/blog-onizleme.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font:16px/1.55 DejaVu Sans,sans-serif;margin:0;padding:14px;color:#222"><h1 style="font-size:23px">{BASLIK}</h1>{P_}')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHR);pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    pg.goto('file:///tmp/blog-onizleme.html');pg.wait_for_load_state('load')
    pg.screenshot(path='/tmp/blog-onizleme.png',full_page=True)
    print('boyut',pg.evaluate('[document.documentElement.scrollWidth,document.documentElement.scrollHeight]'));b.close()
