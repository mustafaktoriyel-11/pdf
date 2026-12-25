"""Sınıf sayfaları (9-12). Çalıştır: python3 kaynak/sinif-sayfalari/uret.py -> blogger/sayfalar/<n>-sinif.html
Yeni konu yazısı çıkınca ilgili temaya ekle."""
S='https://www.mustafaktoriyel.com'; Y=S+'/2026/'; YB=S+'/'
K=dict(uslu=('10/uslu-ifadeler-konu-ozeti-yeni-nesil-30','Üslü sayılar'),koklu=('10/koklu-saylar-konu-ozeti-30-yeni-nesil','Köklü sayılar'),kume=('11/kumeler-konu-ozeti-30-yeni-nesil-soru','Kümeler'),
fonk=('11/fonksiyonlar-konu-ozeti-60-yeni-nesil','Fonksiyonlar'),mutlak=('11/mutlak-deger-konu-ozeti-30-yeni-nesil','Mutlak değer'),esit=('11/basit-esitsizlikler-konu-ozeti-30-yeni','Basit eşitsizlikler'),denk=('11/denklem-cozme-konu-ozeti-ve-30-yeni','Denklem çözme'),
aci=('11/aclar-konu-ozeti-60-yeni-nesil-soru','Doğruda ve üçgende açılar'),ackn=('12/acikenar-bagintilari-konu-ozeti-30-yeni','Açı–kenar bağıntıları'),benz=('12/ucgende-benzerlik-konu-ozeti-30-yeni','Üçgende benzerlik'),pis=('12/dik-ucgen-ve-pisagor-konu-ozeti-30-yeni','Dik üçgen ve Pisagor'),
mant=('11/mantk-konu-ozeti-30-yeni-nesil-soru','Mantık'),veri=('11/veri-ve-istatistik-konu-ozeti-30-yeni','Veri ve istatistik'),olas=('11/olaslk-konu-ozeti-30-yeni-nesil-soru','Olasılık'),
trig=('10/trigonometri-konu-ozeti-90-yeni-nesil','Trigonometri'),aort=('12/acortay-konu-ozeti-30-yeni-nesil-soru','Açıortay'),kort=('12/kenarortay-konu-ozeti-30-yeni-nesil-soru','Kenarortay'),alan=('12/ucgende-alan-konu-ozeti-30-soru','Üçgende alan'),
bol=('10/bolme-ve-bolunebilme-konu-ozeti-yeni','Bölme ve bölünebilme'),ebob=('10/ebob-ve-ekok-konu-ozeti-ve-30-yeni','EBOB ve EKOK'),para=('11/parabol-konu-ozeti-30-yeni-nesil-soru','Parabol'),perm=('11/permutasyon-kombinasyon-konu-ozeti-60','Permütasyon ve kombinasyon'),
aolas=('11/sayma-ve-olaslk-konu-ozeti-30-yeni','Sayma ve olasılık (AYT)'),log=('11/logaritma-konu-ozeti-60-yeni-nesil-soru','Logaritma ve üstel fonksiyon'),fuyg=('11/fonksiyonlarda-uygulamalar-konu-ozeti','Fonksiyonlarda uygulamalar'),
dizi=('11/diziler-konu-ozeti-60-yeni-nesil-soru','Diziler'),lim=('11/limit-ve-sureklilik-konu-ozeti-60-yeni','Limit ve süreklilik'),turev=('11/turev-konu-ozeti-90-yeni-nesil-soru','Türev'),integ=('11/integral-konu-ozeti-90-yeni-nesil-soru','İntegral'))
P=lambda n:f'12/{n}-sinif-matematik-1-donem-2-yazili-konu-ozeti-pdf'
# Soru bankası kartları kendiliğinden: kaynak/soru-bankasi/konular/*.py içinden, yazısı üretilmiş olanlar, konu sırasıyla
import glob,os,runpy,sys,re
KOK=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(KOK); sys.path.insert(0,KOK+'/kaynak/soru-bankasi'); BANKA={}
for f in glob.glob('kaynak/soru-bankasi/konular/*.py'):
    c=runpy.run_path(f); ad=os.path.basename(f)[:-3]
    if os.path.exists('blogger/yazilar/'+ad.replace('-','-sinif-',1)+'-sorulari.html'): BANKA.setdefault(c['SINIF'],[]).append(([c.get('SIRA',0)]+[int(x) for x in c['KONU'].split('.')],ad,(c['TARIH']+'/'+c['ADRES'].lower().replace(' ','-'),ad)+tuple(c['KART'])))
BANKA={n:[x[2] for x in sorted(l)] for n,l in BANKA.items()}
# Yazı kartlarındaki görsel: yazı adresi -> kitap kapağı (gom.js okur)
import json
open('kitaplik/kapaklar.json','w',encoding='utf-8').write(json.dumps({f'/{x[0]}.html':x[1] for l in BANKA.values() for x in l},separators=(',',':'),sort_keys=True))
# Soru bankası kitaplığı: görünüm kitaplik/ klasöründen (pdf.mustafaktoriyel.com), sayfada yalnız bağlantılar durur
KT='https://pdf.mustafaktoriyel.com/kitaplik/'; KV='1'
def kitaplik(n):
    o=f'<link rel="stylesheet" href="{KT}kitaplik.css?v={KV}">\n<div class="mf-kitaplik"><div class="kt-raf">\n'
    for u,ad,b,a in BANKA[n]:
        t,q=re.match(r'(.*): (\d+) soru',b).groups()
        assert os.path.exists(f'kitaplik/k/{ad}.webp') and os.path.exists(f'kitaplik/s/{ad}.webp'),ad+': kitap resmi yok, kaynak/kitaplik/resim.py'
        o+=f'<div class="kt-hucre"><a class="kk" href="{YB}{u}.html" data-k="{ad}" data-t="{t}" data-n="{q}"><img alt="{t}: {q} soru" src="{KT}k/{ad}.webp" width="108" height="156"></a></div>\n'
    return o+f'</div></div>\n<script src="{KT}kitaplik.js?v={KV}"></script>\n'
SAYFA={
9:dict(giris='9. sınıf matematik konuları, yazılı özetleri ve çözümlü testler bu sayfada. Yazılıya çalışıyorsan özetle başla, eksik konun varsa aşağıdaki konu listesinden devam et.',
 yazili=[(P(9),'1. dönem 2. yazılı','6 Ocak 2027 Çarşamba, ülke genelinde ortak sınav',30),('10/9-snf-matematik-1-yazl-konu-ozeti-pdf','1. dönem 1. yazılı','Üslü ve köklü ifadeler, aralıklar, özdeşlikler',30)],
 not_='Bu yazılar TYT’ye de hazırladığı için sonlarındaki bazı sorular 9. sınıf düzeyinin üstünde olabilir. Takılırsan önce yazılı özetindeki örnekleri çöz.',
 konu=[('Sayılar','Üslü ve köklü gösterimler, gerçek sayı aralıkları, küme sembolleri ve sayı kümelerinin özellikleri.','uslu koklu kume'),
 ('Nicelikler ve Değişimler','Doğrusal fonksiyonlar, mutlak değer fonksiyonları, bunlarla kurulan denklem ve eşitsizlik problemleri.','fonk mutlak esit denk'),
 ('Geometrik Şekiller','Üçgenin iç ve dış açıları, açı ile karşısındaki kenar arasındaki ilişki, üçgen eşitsizliği.','aci ackn'),
 ('Eşlik ve Benzerlik','Geometrik dönüşümler, üçgenlerde eşlik ve benzerlik, Tales, Öklid ve Pisagor teoremleri.','benz pis'),
 ('Algoritma ve Bilişim','Adım adım problem çözme; “ve”, “veya”, “ise” gibi mantık bağlaçları ve niceleyiciler.','mant'),
 ('İstatistiksel Araştırma Süreci','Veri toplama, dağılımı grafikle gösterme, ortalama ve yayılım ölçüleriyle yorum yapma.','veri'),
 ('Veriden Olasılığa','Deney sonuçlarına bakarak olasılık tahmin etme ve teorik olasılıkla karşılaştırma.','olas')],
 basla='Üslü ve köklü sayılarda takılıyorsan önce onları bitir. Sonra doğrusal fonksiyona geç, çünkü mutlak değer grafiği ve denklem problemleri onun üzerine kurulur.'),
10:dict(giris='10. sınıf matematik konuları ve yazılı özetleri bu sayfada. Yazılıya çalışıyorsan özetle başla, eksik konun varsa aşağıdaki konu listesinden devam et.',
 yazili=[(P(10),'1. dönem 2. yazılı','Bölenler, EBOB ve EKOK, kalan, fonksiyonlar, üçgende alan',30),('10/10-snf-matematik-1-yazl-konu-ozeti-pdf','1. dönem 1. yazılı','Trigonometrik oranlar, açıortay, kenarortay, sinüs ve kosinüs teoremleri',30)],
 not_='Bu yazılar YKS’ye de hazırladığı için bazı sorular 10. sınıf düzeyinin üstünde olabilir. Takılırsan önce yazılı özetindeki örnekleri çöz.',
 konu=[('Geometrik Şekiller','Dik üçgende trigonometrik oranlar, açıortay, kenarortay ve yükseklik, üçgenin alanı, sinüs ve kosinüs teoremleri.','trig aort kort alan'),
 ('İstatistiksel Araştırma Süreci','İki kategorik değişkenli veriyi tabloya dökme ve değişkenler arasındaki ilişkiyi yorumlama.','veri'),
 ('Sayılar','Asal çarpanlar, bölen sayısı, EBOB ve EKOK, bölümden kalanlar.','bol ebob'),
 ('Nicelikler ve Değişimler','Fonksiyon olma şartı, karesel, karekök ve rasyonel fonksiyonlar, ters fonksiyon.','fonk para'),
 ('Sayma, Algoritma ve Bilişim','Sayma stratejileri ve işlemleri adım adım algoritmaya dökme.','perm'),
 ('Analitik İnceleme','İki nokta arası uzaklık, doğru parçasını bölen nokta, doğrunun denklemi.',''),
 ('Veriden Olasılığa','Koşullu olasılık ve Bayes teoremi.','olas aolas')],
 basla='Trigonometrik oranları ve EBOB–EKOK’u sağlam öğren. İkinci dönemdeki fonksiyonlar için de 9. sınıftaki doğrusal fonksiyonu tekrar et; eğim ve grafik okuma orada başlar.'),
11:dict(giris='11. sınıf matematik konuları ve yazılı özetleri bu sayfada. Matematik ile Temel Matematik derslerinin yazılıları farklıdır; aşağıdan kendi dersini seç.',
 yazili=[(P(11),'1. dönem 2. yazılı','Matematik: çokgenler, dörtgenler, trigonometrik fonksiyonlar',30),('12/blog-post','1. dönem 2. yazılı (Temel)','Temel Matematik: ters orantı, en az ve en çok problemleri, özel dörtgenler',10),
 ('10/10-snf-matematik-1-yazl-konu-ozeti-pdf_01733716820','1. dönem 1. yazılı','Matematik: serpme diyagramı, korelasyon, dörtgenler',30),('10/11-snf-matematik-1-donem-1-yazl-hazrlk','1. dönem 1. yazılı (Temel)','Temel Matematik: doğru orantı, eğim, parçalı fonksiyonlar',10)],
 not_='Bu yazılar YKS’ye hazırladığı için bazı sorular okul yazılısından zor olabilir. Takılırsan önce yazılı özetindeki örnekleri çöz.',
 konu=[('İstatistiksel Araştırma Süreci','İki nicel değişkenli veri, serpme diyagramı ve korelasyon katsayısı.','veri'),
 ('Dörtgenler ve çokgenler','Dörtgenlerin ve özel dörtgenlerin özellikleri, dışbükey çokgenlerde açı ve köşegen.',''),
 ('Trigonometrik fonksiyonlar','Birim çember, trigonometrik fonksiyonların grafikleri ve trigonometrik denklemler.','trig'),
 ('Üstel ve logaritmik fonksiyonlar','Üstel fonksiyon, logaritmanın tanımı ve özellikleri, üstel ve logaritmik denklemler.','log'),
 ('Bileşke fonksiyon ve fonksiyonlarda işlemler','İki fonksiyonu art arda uygulama, toplama, çıkarma, çarpma ve bölme.','fonk fuyg')],
 basla='Trigonometride takılıyorsan 10. sınıftaki dik üçgen oranlarına ve özel açılara dön, birim çember onların devamıdır. Üslü sayı kuralları da logaritmanın temelidir.'),
12:dict(giris='12. sınıf matematik konuları ve yazılı özeti bu sayfada. Okul konularının çoğu AYT’de de çıkar, bu yüzden yazılıya çalışırken sınava da hazırlanmış olursun.',
 yazili=[(P(12),'1. dönem 2. yazılı','Logaritma, diziler, toplam–fark formülleri, trigonometrik denklemler',30)],
 not_='Yazıların sonundaki testler AYT düzeyindedir.',
 konu=[('Üstel ve Logaritmik Fonksiyonlar','Üstel fonksiyon, logaritma, üstel ve logaritmik denklem ve eşitsizlikler.','log'),
 ('Diziler','Genel terim, aritmetik dizi ve geometrik dizi.','dizi'),
 ('Trigonometri','Toplam–fark ve iki kat açı formülleri, trigonometrik denklemler.','trig'),
 ('Dönüşümler','Analitik düzlemde öteleme, dönme ve yansıma.',''),
 ('Türev','Limit ve süreklilik, anlık değişim oranı, türev kuralları ve türevin uygulamaları.','lim turev'),
 ('İntegral','Belirsiz integral, belirli integral ve alan hesabı.','integ'),
 ('Analitik Geometri','Çemberin denklemi ve doğru ile çemberin birbirine göre durumu.','')],
 basla='Türeve gelmeden fonksiyonları ve limiti, integrale gelmeden türevi bitir; bu üç konu birbirinin üzerine kurulur. TYT ve AYT konularının tamamı için <a href="'+S+'/p/yks.html">YKS sayfasına</a> geç.'),
}
CSS=open(__file__.replace('uret.py','stil.css'),encoding='utf-8').read()
import re
for n,d in SAYFA.items():
    o=f'<p>{d["giris"]}</p>\n<!-- mf-sinif-sayfasi -->\n<style>\n{CSS}</style>\n<div class="mf-s9">\n<h2>Yazılıya hazırlan</h2>\n<div class="mf-s9-y">\n'
    for i,(u,b,a,q) in enumerate(d['yazili']):
        o+=f'<a class="mf-s9-k{" mf-s9-a" if i==0 else ""}" href="{Y}{u}.html"><b>{b}</b><span>{a}</span><u>Özeti ve {q} soruluk testi aç</u></a>\n'
    o+='</div>\n'
    if n in BANKA:
        o+='<h2>Soru bankası</h2>\n<p>Bir kitap seç: şıkka dokun, sonucu hemen gör, takılırsan çözümü aç.</p>\n'+kitaplik(n)
    o+=f'<h2>{n}. sınıf matematik konuları</h2>\n<p>Konular okuldaki işleniş sırasıyla. Altlarındaki düğmeler sitedeki konu anlatımlarına gider. {d["not_"]}</p>\n'
    for i,(a,b,l) in enumerate(d['konu'],1):
        li=''.join(f'<li><a href="{Y}{K[k][0]}.html">{K[k][1]}</a></li>' for k in l.split())
        o+=f'<div class="mf-s9-t"><h3>{i}. {a}</h3><p>{b}</p>'+(f'<ul>{li}</ul>' if li else '')+'</div>\n'
    o+=f'''<h2>Nereden başlamalısın?</h2>
<p>{d["basla"]}</p>
<p>Her konuda aynı yolu izle: özeti oku, çözümlü örneği kapatıp kendin çöz, testi süre tutarak bitir, yanlış yaptığın soruyu ertesi gün yeniden çöz. Çalışma düzeni için <a href="{S}/p/nasil-calismaliyim.html">Nasıl çalışmalıyım?</a> sayfasına bak.</p>
<p>Birebir çalışmak istersen <a href="{S}/p/mustafa-gokdemir.html">özel ders sayfasına</a> bakabilirsin.</p>
</div>
'''
    open(f'blogger/sayfalar/{n}-sinif.html','w',encoding='utf-8').write(o)
    print(n,len(o),len(re.findall('href=',o)))
# 5-8: el yapımı sayfaya yalnız "Soru bankası" bölümü eklenir (işaretler arası), gerisine dokunulmaz
for n in (5,6,7,8):
    if n not in BANKA: continue
    f=f'blogger/sayfalar/{n}-sinif-matematik.html'; t=open(f,encoding='utf-8').read(); t=re.sub(r'<!--SB-->.*?<!--/SB-->\n','',t,flags=re.S)
    o='<!--SB--><h2>Soru bankası</h2>\n<p>Bir kitap seç: şıkka dokun, sonucu hemen gör, takılırsan çözümü aç.</p>\n'+kitaplik(n)+'<!--/SB-->\n'
    y='<h2>Nasıl çalışmalısın?</h2>'; assert t.count(y)==1,f
    open(f,'w',encoding='utf-8').write(t.replace(y,o+y)); print(n,len(BANKA[n]),'kart')
