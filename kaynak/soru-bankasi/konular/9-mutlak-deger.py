from cizim import grafik as G
KONU='9.2.2'; SINIF=9; TARIH='2026/12'
BASLIK='9. Sınıf Mutlak Değer Soruları ve Çözümleri'
ADRES='9 Sinif Mutlak Deger Sorulari'          # Türkçe harfsiz; adres bundan oluşur
ETIKET=['9. Sınıf','Mutlak Değer','Soru Bankası']
KART=('Mutlak değer: 40 soru','4 test, kolaydan zora, çözümlü')   # sınıf sayfasındaki kart
KONU_ADI='mutlak değer'
YAZILI='Bu konu <a href="https://www.mustafaktoriyel.com/2026/12/9-sinif-matematik-1-donem-2-yazili-konu-ozeti-pdf.html">1. dönem 2. yazılının</a> da kapsamında.'
ANLATIM=('https://www.mustafaktoriyel.com/2026/11/mutlak-deger-konu-ozeti-30-yeni-nesil.html','mutlak değer konu anlatımına')
TESTLER=[('Kolay','9-0037 9-0038 9-0346 9-0124 9-0122 9-0237 9-0480 9-0235 9-0236 9-0123'),
 ('Orta','9-0040 9-0039 9-0041 9-0044 9-0364 9-0127 9-0238 9-0043 9-0118 9-0712'),
 ('Orta','9-0242 9-0348 9-0241 9-0347 9-0125 9-0239 9-0376 9-0593 9-0240 9-0492'),
 ('Zor','9-0215 9-0244 9-0243 9-0126 9-0349 9-0129 9-y001 9-0128 9-0042 9-0045')]
CIKAR={'9-0605':'döngü ve algoritma bilgisi istiyor, 2. yazılı kapsamı dışında'}
EK=[{'id':'9-y001','s':"Sayı doğrusunda $3$ sayısına uzaklığı, $-5$ sayısına uzaklığının $3$ katı olan gerçek sayıların toplamı kaçtır?",
 'o':['$-9$','$-3$','$-12$','$-6$','$12$'],'c':2,
 'a':"Sayıya $x$ diyelim: $|x-3|=3|x+5|$. $x-3=3(x+5)$ ise $x=-9$; $x-3=-3(x+5)$ ise $x=-3$ olur. Kontrol: $-9$ için uzaklıklar $12$ ve $4$, $-3$ için $6$ ve $2$. Toplam $-9+(-3)=-12$."}]
# 24 Aralık: iki doğru şık vardı (A ve D); kök düzeltildi, modülde de düzeltilmeli
DUZELT={'9-0127':{'s':'$f(x)=|4-2x|-3$ fonksiyonunun azalan olduğu en geniş aralık aşağıdakilerden hangisidir?'}}
SEKIL={
'9-0123':G((-5,3),(-4,2),[('f1',[(-5,0),(-2,-3),(3,2)])],[(-2,-3,'(-2, -3)',0,20,'middle'),(0,-1,'(0, -1)',9,6,'start')],izgara=False,tikx=[],tiky=[],alt='Tepe noktası (−2, −3) olan, y eksenini (0, −1) noktasında kesen V biçimli grafik'),
'9-0235':G((-3,7),(-4,3),[('f1',[(-2,1),(2,-3),(6,1)])],alt='Tepe noktası (2, −3) olan, kolları yukarı bakan V biçimli grafik'),
'9-0237':G((-4,6),(-1,5),[('f1',[(-3,0),(1,4),(5,0)])],alt='Tepe noktası (1, 4) olan, kolları aşağı bakan ters V biçimli grafik'),
'9-0346':G((-3,7),(-2,5),[('f1',[(-3,-2),(2,3),(7,-2)])],alt='Tepe noktası (2, 3) olan, kolları aşağı bakan ters V biçimli grafik'),
'9-0041':G((-1,6),(-1,5),[('f1',[(-1,4),(2,1),(6,5)])],[(2,1,'(2, 1)',0,20,'middle'),(0,3,'(0, 3)',10,4,'start')],izgara=False,tikx=[],tiky=[],alt='Tepe noktası (2, 1) olan, y eksenini (0, 3) noktasında kesen V biçimli grafik'),
'9-0126':G((-2,7),(-3,5),[('f1',[(-.5,5),(3,-2),(6.5,5)])],[(3,-2,'(3, -2)',0,20,'middle'),(0,4,'(0, 4)',10,5,'start')],izgara=False,tikx=[],tiky=[],alt='Tepe noktası (3, −2) olan, y eksenini (0, 4) noktasında kesen V biçimli grafik'),
'9-0238':G((-4,4),(-3,4),[('f1',[(-4,4),(0,0),(4,4)]),('f2',[(-4,1),(-1,-2),(4,3)])],[(-1,-2,'A',0,20,'middle')],yazi=[(-1.9,3.5,'y = |x|','c1'),(3.55,1.55,'g','c2')],alt='Tepesi (0, 0) olan y=|x| grafiği ile tepesi A(−1, −2) olan g grafiği'),
'9-0239':G((-4,2),(-4,2),[('f1',[(-3.5,2),(-1,-3),(1.5,2)])],ux=34,alt='Tepe noktası (−1, −3) olan, (−3, 1) ve (1, 1) noktalarından geçen V biçimli grafik'),
'9-0240':G((-2,4),(-6,6),[('f1',[(-1,-6),(3,6)])],ux=36,uy=19,tiky=[-6,-3,3,6],alt='(0, −3), (1, 0) ve (3, 6) noktalarından geçen doğru'),
'9-0242':G((-4,6),(-3,6),[('f1',[(-3,6),(1,-2),(5,6)])],ux=28,alt='Tepe noktası (1, −2) olan, (0, 0) ve (2, 0) noktalarından geçen V biçimli grafik'),
'9-0376':G((-2,6),(-1,5),[('f1',[(-2,5),(2,1),(6,5)])],[(2,1,'',0,0,'middle')],alt='Tepe noktası (2, 1) olan, kolları yukarı bakan V biçimli grafik'),
'9-0128':G((-1,7),(-4,3),[('f1',[(-.5,3),(3,-4),(6.5,3)]),('f2',[(-1,-2),(3,2),(7,-2)])],[(1,0,'A',-10,-9,'middle'),(5,0,'B',11,-9,'middle')],izgara=False,tikx=[],tiky=[],yazi=[(5.7,2.5,'f','c1'),(7,-1.2,'g','c2')],alt='f ve g grafikleri x ekseni üzerindeki A ve B noktalarında kesişiyor'),
'9-0244':G((-3,9),(-1,7),[],[(-2,6,'A',0,-10,'middle'),(8,6,'B',0,-10,'middle')],kesik=[(-2,6,8,6),(-2,0,-2,6),(8,0,8,6)],tikx=[-2,8],tiky=[6],alt='Aynı yükseklikteki A(−2, 6) ve B(8, 6) noktaları'),
'9-0349':G((-2,8),(-1,10),[('f1',[(-2,9),(3,4),(8,9)])],[(3,4,'',0,0,'middle'),(0,7,'',0,0,'middle')],ux=24,izgara=False,tikx=[3],tiky=[7],kesik=[(3,0,3,4)],alt='Tepe noktasının apsisi 3 olan, y eksenini 7 noktasında kesen V biçimli grafik'),
'9-0236':'<table class="mfs-t"><tr><th>x</th><td>−2</td><td>−1</td><td>0</td></tr><tr><th>m(x)</th><td>−2</td><td>−3</td><td>−2</td></tr></table>',
}
HATIRLATMA_SEKIL=G((-1,6),(-1,5),[('f1',[(-1,5),(2.5,1.5),(6,5)])],[(2.5,1.5,'tepe (a, b)',0,21,'middle')],izgara=False,tikx=[],tiky=[],kesik=[(2.5,1.5,2.5,5)],yazi=[(3.45,4.75,'x = a','')],alt='f(x)=|x−a|+b grafiği: tepe noktası (a, b), simetri ekseni x=a')
HATIRLATMA=['$f(x)=|x-a|+b$ grafiğinin tepe noktası $(a,b)$, simetri ekseni $x=a$ doğrusudur.','Mutlak değerin önünde eksi varsa kollar aşağı bakar.','$|x|=5$ ise $x=5$ ya da $x=-5$ olur.','$|x|\\le 5$ ise $-5\\le x\\le 5$ olur.']
