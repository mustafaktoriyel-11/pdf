import os as _os;_K=_os.environ.get('MF_KOK') or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'../../..'))+'/'
exec(open(_K+'kaynak/geo-akis/ornek-benzerlik/2-ozet-tamami.py',encoding='utf-8').read())
import sys,json,base64
KOK=_K;AD='tyt-ucgende-benzerlik'
# yeni ornek sekilleri
T=tri(12,14,16,12.5,34,0);A,B,C=T;D,E=bol(T,9/12);assert abs(math.dist(D,E)/12.5-12)<1e-9
b1=svg(0,-150,264,170,ucg(T,9/12,lambda A,B,C,D,E:lb(A,D,'9',CC,-12)+lb(D,B,'3',CC,-12)+lb(D,E,'12',CA,12)+lb(B,C,'x',CA,-12),renk=(CC,KOY,CA)))
X=kel(4,5,6,2.5,11.5,132,-96);assert abs(math.dist(X[1],X[4])/11.5-14)<1e-9
b2=svg(0,-156,240,176,kc(X,(['6',None,'x'],['15',None,None]),r=14))
T=tri(6,7,8,22,36,0);A,B,C=T;D,E=bol(T,1/3)
b3=svg(0,-136,246,154,f'<polygon points="{" ".join("%.1f %.1f"%p for p in(D,E,C,B))}" fill="#fde0c2"/>'+ucg(T,1/3,lambda A,B,C,D,E:lb(A,D,'2',CC,-12)+lb(D,B,'4',CC,-12)+tx((B[0]+C[0])/2,-26,'48',KOY,14)+tx(cen((A,D,E))[0],cen((A,D,E))[1]+1,'x',KOY,13),renk=(CC,KOY,KOY)))
SEK=[('1',f1,'Benzer ABC ve DEF üçgenleri: 4, 5, 6 ve 8, 10, 12'),('2',f2,'Açı açı benzerliği: küçük üçgen büyüğün köşesine oturur'),('3',f3,'K.A.K. benzerliği: 4, 6 ve 6, 9 kenarları arasında eşit açı'),('4',f4,'K.K.K. benzerliği: 10, 12, 14 ve 15, 18, 21'),('5',f5,'Temel orantı: DE paralel BC'),('6',f6,'Kelebek benzerliği: AB paralel DE'),('7',f7,'Kenarı 2 kat olan üçgene 4 küçük üçgen sığar'),
('ornek-1',b1,'DE paralel BC, |AD| = 9, |DB| = 3, |DE| = 12, |BC| = x'),('ornek-2',b2,'Kelebek: |AB| = 6, |DE| = 15, |AC| = x'),('ornek-3',b3,'DE paralel BC, |AD| = 2, |DB| = 4, alttaki parçanın alanı 48')]
olc={}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(device_scale_factor=3)
    for a,s_,_ in SEK:
        pg.set_content(f'<body style="margin:0;background:#fff"><div id="k" style="display:inline-block;padding:12px 16px;background:#fff">{s_}</div></body>')
        e=pg.query_selector('#k');bb=e.bounding_box();olc[a]=(round(bb['width']),round(bb['height']));e.screenshot(path=f'{KOK}gorsel/{AD}-{a}.png')
    b.close()
def sek(a):
    alt=[x[2] for x in SEK if x[0]==a][0];w,h=olc[a]
    return f'<p style="text-align:center"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}-{a}.png" alt="{alt}" width="{w*3}" height="{h*3}" loading="lazy" style="width:100%;max-width:{round(w*1.35)}px;height:auto;border-radius:12px" /></p>'
O,Te=f'https://pdf.mustafaktoriyel.com/k/{AD}-konu-ozeti/',f'https://pdf.mustafaktoriyel.com/k/{AD}-yeni-nesil-test/'
def ex(n,s_,c_,r_):return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s_}</p>\n{sek(f"ornek-{n}")}\n<p><strong>Çözüm:</strong> {c_}</p>\n<p><strong>Sonuç:</strong> {r_}</p>\n'
Y=f'''<p style="text-align:center"><a href="{O}"><img src="https://pdf.mustafaktoriyel.com/gorsel/{AD}.jpg" alt="Üçgende benzerlik konu özeti ve 30 yeni nesil soru" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Üçgende benzerlik, gölge boyundan nehir genişliğine kadar doğrudan ölçemediğin uzunlukları bulmanı sağlar. Bu sayfada şekil ağırlıklı konu özeti PDF'i, 30 soruluk yeni nesil test ve çözümlü örnekler var.</p>

<div class="mf-pdf" data-pdf="{AD}-konu-ozeti"></div>
<div class="mf-pdf" data-pdf="{AD}-yeni-nesil-test"></div>

<p>Şekilleri okurken tek kural yeter: <strong>aynı sayıda yayı olan açılar eşittir, karşılarındaki kenarlar eşleşir.</strong> Eşleşen kenarlar aynı renktedir.</p>

<h2>Benzerlik oranı nedir?</h2>
{sek('1')}
<p>Açıları eşit, karşılıklı kenarları aynı oranda olan üçgenler benzerdir ve ABC ~ DEF yazılır. Şekilde 4/8 = 5/10 = 6/12 = 1/2 olduğundan benzerlik oranı k = 1/2'dir. Harf sırası önemlidir: A ile D, B ile E, C ile F eşleşir.</p>

<h2>Açı – Açı (A.A.) benzerliği</h2>
{sek('2')}
<p>İki üçgenin ikişer açısı eşitse üçgenler benzerdir. Açılar toplamı 180° olduğu için üçüncü açı da kendiliğinden eşit çıkar. Soruların çoğu bu yolla çözülür; önce ortak açıya, ters açılara ve paralel doğrulara bak.</p>

<h2>Kenar – Açı – Kenar (K.A.K.) benzerliği</h2>
{sek('3')}
<p>İki kenarın oranı aynı ve bu kenarların <strong>arasındaki</strong> açı eşitse üçgenler benzerdir. Şekilde 4/6 = 6/9 = 2/3'tür. Eşit açı arada değilse benzerlik kesin değildir.</p>

<h2>Kenar – Kenar – Kenar (K.K.K.) benzerliği</h2>
{sek('4')}
<p>Üç kenarın oranı da aynıysa açı bilmene gerek kalmaz: 10/15 = 12/18 = 14/21 = 2/3. Kenarları küçükten büyüğe sıralayıp karşılaştırmak işini kolaylaştırır. Yalnız iki oranın eşit olması yetmez.</p>

<h2>Temel orantı</h2>
{sek('5')}
<p>DE ∥ BC ise kenarlar aynı oranda bölünür: 8/4 = 10/5. Tabanlar işin içine girince üst parça <strong>kenarın tamamına</strong> oranlanır: 8/12 = 10/15 = 12/18. Paralel üç doğruyu kesen iki doğruda da parçalar orantılıdır.</p>

<h2>Kelebek benzerliği</h2>
{sek('6')}
<p>AB ∥ DE ise ortadaki ters açılar ve iç ters açılar eşittir, iki üçgen benzer olur. Kollar çapraz eşleşir: |AC| ile |CE|, |BC| ile |CD|. Buna göre 4/8 = 5/10 = 6/12 yazılır.</p>

<h2>Çevre ve alan oranı</h2>
{sek('7')}
<p>Benzerlik oranı k ise çevrelerin oranı da k, alanların oranı <strong>k²</strong> olur. Kenarı 2 katına çıkan üçgenin içine 4 küçük üçgen sığar; alan 2 değil 4 katına çıkar. Alan oranı verilip kenar sorulursa karekök alınır.</p>

<h2>Çözümlü örnekler</h2>

{ex(1,"DE ∥ BC, |AD| = 9 cm, |DB| = 3 cm ve |DE| = 12 cm ise |BC| = x kaç santimetredir?","Tabanlar oranlanacağı için üst parça kenarın tamamına bölünür. |AB| = 9 + 3 = 12 cm olduğundan 9/12 = 12/x ve x = 16 bulunur. 9/3 oranını kullanmak bu sorudaki en yaygın hatadır.","16 cm")}
{ex(2,"AB ∥ DE, |AB| = 6 cm, |DE| = 15 cm ve |AE| = 14 cm ise |AC| = x kaç santimetredir?","Kelebekte |AC| : |CE| = |AB| : |DE| = 6 : 15 = 2 : 5 olur. |AE| toplam 2 + 5 = 7 parçadır, bir parça 14/7 = 2 cm'dir. Buna göre x = 2 · 2 = 4 bulunur.","4 cm")}
{ex(3,"DE ∥ BC, |AD| = 2 cm ve |DB| = 4 cm'dir. Boyalı dörtgenin alanı 48 cm² ise ADE üçgeninin alanı x kaç santimetrekaredir?","Benzerlik oranı 2/6 = 1/3, alan oranı 1/9'dur. ADE'nin alanı x ise ABC'nin alanı 9x, boyalı bölge 9x − x = 8x olur. 8x = 48 eşitliğinden x = 6 bulunur.","6 cm²")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her şekilde önce eşit açıları bul, sonra karşılarındaki kenarları eşleştir. Oranı en son kur.</li>
<li>Yukarıdaki üç örneği şeklini kendin çizerek çöz, ardından çözümle karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz. Takıldığın soruda üçgenleri ayrı ayrı yan yana çiz.</li>
<li>Yanlışlarını testin sonundaki kısa çözümlerle kontrol et ve özetteki "Sık hata" bölümüne dön.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Benzerlik ile eşlik arasındaki fark nedir?</h3>
<p>Benzer üçgenlerin açıları eşit, kenarları orantılıdır. Oran 1 ise kenarlar da eşit olur ve üçgenler eştir. Yani her eş üçgen çifti benzerdir, ama her benzer çift eş değildir.</p>

<h3>Hangi kenarın hangisiyle eşleştiğini nasıl anlarım?</h3>
<p>Eşit açıların karşısındaki kenarlar eşleşir. Üçgenlerden biri dönmüş ya da ters çevrilmişse onu aynı yöne bakacak biçimde yeniden çiz.</p>

<h3>Temel orantıda ne zaman parça, ne zaman tüm kenar kullanılır?</h3>
<p>Yalnız yan kenarların parçaları soruluyorsa üst/alt oranı kullanılabilir. DE ve BC tabanları işin içindeyse üst parça kenarın tamamına oranlanır.</p>

<h3>Alan oranı neden k'nin karesidir?</h3>
<p>Alan, taban ile yüksekliğin çarpımının yarısıdır. Benzer üçgenlerde ikisi de k oranında değiştiği için çarpımları k · k = k² oranında değişir.</p>

<p>Önceki konu olan <a href="https://www.mustafaktoriyel.com/2026/12/ucgende-alan-konu-ozeti-30-soru.html">Üçgende Alan yazısına</a>, <a href="{O}">Üçgende Benzerlik konu özetine</a>, <a href="{Te}">test sayfasına</a> ve <a href="https://pdf.mustafaktoriyel.com/?s=TYT">tüm TYT PDF'lerine</a> göz atabilirsin.</p>
'''
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":"Üçgende Benzerlik Konu Özeti & 30 Yeni Nesil Soru","labels":["Üçgende Benzerlik","Geometri","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)
# kapak
def cz(T,ad,r):
    A,B,C=T;G=cen(T);o=f'<path d="M{A[0]:.1f} {A[1]:.1f} L{B[0]:.1f} {B[1]:.1f} L{C[0]:.1f} {C[1]:.1f} Z" fill="#FFF3E6" stroke="#FF8A1F" stroke-width="3.5" stroke-linejoin="round"/>'
    for i,(v,p,q) in enumerate(((A,B,C),(B,A,C),(C,A,B))):
        a,b=[math.atan2(z[1]-v[1],z[0]-v[0]) for z in(p,q)];s_=1 if (b-a+math.pi)%(2*math.pi)-math.pi>0 else 0
        for k in range((3,2,1)[i]):
            R_=r-5*k;P,Q=[(v[0]+R_*math.cos(t),v[1]+R_*math.sin(t)) for t in(a,b)];o+=f'<path d="M{P[0]:.1f} {P[1]:.1f} A{R_} {R_} 0 0 {s_} {Q[0]:.1f} {Q[1]:.1f}" fill="none" stroke="#1B2147" stroke-width="2.2"/>'
    for v,h,(dx,dy) in zip(T,ad,((0,-12),(-15,20),(15,20))):o+=f'<text x="{v[0]+dx:.1f}" y="{v[1]+dy:.1f}" font-size="22" font-weight="700" fill="#A84F05" text-anchor="middle" font-style="italic">{h}</text>'
    return o
t=lambda x,k:[(x+45*k,265-118*k),(x,265),(x+108*k,265)]
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w').write('<svg viewBox="0 0 420 312" width="420" height="312" font-family="R">'+cz(t(34,1),'ABC',25)+cz(t(196,1.8),'DEF',34)+'</svg>')
j=KOK+'kaynak/gorsel/konular.json';L=[k for k in json.load(open(j,encoding='utf-8')) if k['ad']!=AD]
L.append({"ad":AD,"etiket":"TYT Geometri","baslik":"Üçgende Benzerlik","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"<i>AB</i>/<i>DE</i> = <i>AC</i>/<i>DF</i> = <i>BC</i>/<i>EF</i>","tema":"turuncu"})
json.dump(L,open(j,'w',encoding='utf-8'),ensure_ascii=False,indent=1);open(j,'a').write('\n')
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük')
