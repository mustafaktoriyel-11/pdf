"""python3 ortaokul.py  -> 5-8. sınıfın bütün sorularını odak deposundan (/tmp/odak) KOPYALAR, sorular/ ve konular/ dosyalarını kurar.
Her soru tam bir sayfaya girer; girmeyen ya da iki kez giren olursa durur. Yayındaki sayfanın dosyasına dokunmaz."""
import json,re,os,sys
from ortak import K,KOK
Y='https://www.mustafaktoriyel.com/2026/12/'
def SR(n): return json.load(open(f'/tmp/odak/veri/izinde/sorular-{n}.json',encoding='utf-8'))['sorular']
def tur5(q):
    t=q['s']+' '.join(q['o'])+q['a']
    return 'yuzde' if re.search(r'yüzde|%',t,re.I) else 'ondalik' if re.search(r'ondalık|\d\{?,\}?\d',t,re.I) else 'kesir'
def tur8(q):
    i=int(q['id'][2:])
    if 310<=i<=331 or 360<=i<=365 or 400<=i<=405 or i in(524,525): return 'denklem'
    if re.search('eğim',q['s']+' '.join(q['o'])+q['a'],re.I): return 'egim'
    return 'koordinat' if 332<=i<=359 or 406<=i<=413 or i in(438,526,527) else 'grafik'
A5=dict(g=('5-sinif-geometrik-sekiller-isindan','geometrik şekiller'),d=('5-sinif-dogal-sayilar-milyarlardan','doğal sayılar'),c=('5-sinif-cevre-ve-alan-etrafini-mi-icini','çevre ve alan'),k=('5-sinif-kesirler-ve-yuzde-ondalik','kesirler ve yüzde'),v=('5-sinif-istatistik-anket-sorusundan','istatistik'),b=('5-sinif-cebirsel-dusunme-teraziden','cebirsel düşünme'),o=('5-sinif-veriden-olasiliga-imkansizdan','olasılık'))
A6=dict(s=('6-sinif-carpanlar-ve-katlar','çarpanlar ve katlar'),o=('6-sinif-deneysel-olasilik-goreli-siklik','deneysel olasılık'),k=('6-sinif-kesirler-ve-ondalik-gosterim','kesirler ve ondalık gösterim'),v=('6-sinif-istatistik-ortalama-ortanca-ve','istatistik'),g=('6-sinif-geometrik-sekiller-paralel','geometrik şekiller'),b=('6-sinif-cebirsel-ifadeler-harflerden','cebirsel ifadeler'),n=('6-sinif-alan-ve-cemberin-uzunlugu-kes','alan ve çember'))
A7=dict(s=('7-sinif-tam-ve-rasyonel-sayilar','tam ve rasyonel sayılar'),p=('7-sinif-dikdortgenler-prizmasi-gorunum','dikdörtgenler prizması'),v=('7-sinif-istatistik-arastirma-sorusundan','istatistik'),y=('7-sinif-yansima-orta-dikme-ve-aciortay','yansıma ve açıortay'),u=('7-sinif-ucgende-kenarortay-aciortay-ve','kenarortay, açıortay ve yükseklik'),r=('7-sinif-oran-ve-dogru-oranti-birim','oran ve orantı'),o=('7-sinif-olasilik-ornek-uzaydan-ayrik','olasılık'),b=('7-sinif-cebir-benzer-terimden','cebirsel düşünme'),d=('7-sinif-dairenin-yamugun-ve-eskenar','daire ve dörtgen alanları'))
A8=dict(c=('lgs-carpanlar-ve-katlar-ebob-mu-ekok-mu','çarpanlar ve katlar'),u=('lgs-uslu-ifadeler-negatif-usten','üslü ifadeler'),k=('lgs-karekoklu-ifadeler-tam-kareden','kareköklü ifadeler'),v=('lgs-veri-analizi-sutun-cizgi-ve-daire','veri analizi'),o=('lgs-olasilik-olasi-durumlari-say','olasılık'),b=('lgs-cebirsel-ifadeler-ozdeslikler-ve','cebirsel ifadeler'),d=('lgs-dogrusal-denklemler-denklemden','doğrusal denklemler'),e=('lgs-esitsizlikler-isaretin-yonu-ne','eşitsizlikler'),t=('lgs-ucgenler-ucgen-esitsizliginden','üçgenler'),m=('lgs-eslik-ve-benzerlik-karsilikli','eşlik ve benzerlik'),n=('lgs-donusum-geometrisi-oteleme-ve','dönüşüm geometrisi'),g=('lgs-geometrik-cisimler-acinimdan','geometrik cisimler'))
A={5:A5,6:A6,7:A7,8:A8}
kesir=[r'$\dfrac{a}{b}$ kesrinde payda bütünün kaç eş parçaya ayrıldığını, pay kaç parça alındığını gösterir.',r'Pay ile payda aynı sayıyla çarpılır ya da bölünürse denk kesir elde edilir: $\dfrac{2}{3}=\dfrac{4}{6}$.',r'Tam sayılı kesri bileşik kesre çevirirken tam kısım ile payda çarpılır, pay eklenir: $2\dfrac{1}{3}=\dfrac{7}{3}$.']
sirala=['Paydalar eşitse payı büyük olan kesir büyüktür.','Paylar eşitse paydası küçük olan kesir büyüktür.','Pay da payda da farklıysa kesirleri genişletip paydaları eşitle, sonra payları karşılaştır.',r'Bir kesri önce $\dfrac{1}{2}$ ya da $1$ ile karşılaştırmak işi kısaltır.']
ozdes=[r'$(a+b)^2=a^2+2ab+b^2$',r'$(a-b)^2=a^2-2ab+b^2$',r'$a^2-b^2=(a-b)(a+b)$','Çarpanlara ayırırken önce ortak çarpan parantezine almayı dene.']
# ad, konular (ya da konu:tür), ana sayı/parça, Görünen ad, ADRES parçası, anlatım anahtarı, hatırlatma
P=[
('5-temel-cizimler','5.3.1 5.3.2','Temel Geometrik Çizimler','Temel Cizimler','g',['Doğru iki yönde de sınırsız uzar. Işının bir başlangıç noktası vardır, doğru parçasının iki ucu bellidir.','Aynı düzlemde hiç kesişmeyen iki doğru paraleldir.',r'Dik kesişen iki doğru arasında $90^\circ$’lik açı oluşur.']),
('5-acilar','5.3.3 5.3.4','Açılar','Acilar','g',[r'Dar açı $90^\circ$’den küçük, dik açı $90^\circ$, geniş açı $90^\circ$ ile $180^\circ$ arasındadır. Doğru açı $180^\circ$’dir.',r'Tümler iki açının toplamı $90^\circ$, bütünler iki açının toplamı $180^\circ$’dir.','İki doğru kesişince oluşan ters açılar eşittir.']),
('5-cokgenler','5.3.5 5.3.6','Çokgenler','Cokgenler','g',['Bir çokgenin kenar, köşe ve iç açı sayıları eşittir.','Üçgenler kenarlarına göre çeşitkenar, ikizkenar ve eşkenar; açılarına göre dar, dik ve geniş açılı diye adlandırılır.','Karenin dört kenarı eşit, dört açısı diktir. Dikdörtgenin karşılıklı kenarları eşit, dört açısı diktir.']),
('5-cember','5.3.7','Çember','Cember','g',['Çemberin üzerindeki bütün noktalar merkeze eşit uzaklıktadır. Bu uzaklık yarıçaptır.','Çap merkezden geçer ve yarıçapın iki katıdır.','Pergelin açıklığı çizilen çemberin yarıçapını verir.']),
('5-dogal-sayilar','5.1.1 5.1.2','Doğal Sayılar','Dogal Sayilar','d',['Sayıyı okurken sağdan başlayarak üçer üçer bölüklere ayır: birler, binler, milyonlar, milyarlar.','Basamak değeri, rakam ile bulunduğu basamağın çarpımıdır.','Problemde önce verilenleri ve isteneni yaz, sonucu tahminle kontrol et.']),
('5-cevre-ve-alan','5.4.1 5.4.2 5.4.3 5.4.4','Çevre ve Alan','Cevre ve Alan','c',['Dikdörtgenin çevresi, kısa ve uzun kenar toplamının iki katıdır.','Dikdörtgenin alanı, kısa kenar ile uzun kenarın çarpımıdır.','Çevresi aynı olan dikdörtgenlerin alanları farklı olabilir. Alanı aynı olanların çevreleri de farklı olabilir.']),
('5-kesirler-1','5.1.3:kesir 1/2','Kesirler 1','Kesirler','k',kesir),
('5-kesirler-2','5.1.3:kesir 2/2','Kesirler 2','Kesirler 2','k',kesir),
('5-ondalik-gosterim','5.1.3:ondalik 5.1.4:ondalik','Ondalık Gösterim','Ondalik Gosterim','k',[r'Paydası $10$, $100$ ya da $1000$ olan kesirler ondalık gösterimle yazılır: $\dfrac{37}{100}=0{,}37$.','Ondalık gösterimleri karşılaştırırken önce tam kısımlara, sonra sırayla onda birler ve yüzde birler basamağına bak.','Ondalık kısmın sonuna sıfır eklemek sayının değerini değiştirmez: $0{,}5=0{,}50$.']),
('5-yuzdeler','5.1.3:yuzde','Yüzdeler','Yuzdeler','k',[r'Yüzde, paydası $100$ olan kesirdir: $\%25=\dfrac{25}{100}$.',r'Kesri yüzdeye çevirmek için paydasını $100$ yap: $\dfrac{3}{5}=\dfrac{60}{100}=\%60$.',r'Bütünün tamamı $\%100$, yarısı $\%50$, çeyreği $\%25$’tir.']),
('5-kesir-siralama-1','5.1.4:kesir 1/2','Kesirleri Karşılaştırma ve Sıralama 1','Kesirleri Siralama','k',sirala),
('5-kesir-siralama-2','5.1.4:kesir 2/2','Kesirleri Karşılaştırma ve Sıralama 2','Kesirleri Siralama 2','k',sirala),
('5-kesir-ondalik-yuzde','5.1.4:yuzde','Kesir, Ondalık ve Yüzde Karşılaştırma','Kesir Ondalik Yuzde','k',['Farklı gösterimleri karşılaştırmadan önce hepsini aynı gösterime çevir.',r'$\dfrac{1}{4}=0{,}25=\%25$, $\dfrac{1}{2}=0{,}5=\%50$, $\dfrac{3}{4}=0{,}75=\%75$',r'Ondalık gösterimi yüzdeye çevirirken $100$ ile çarp: $0{,}4=\%40$.']),
('5-istatistik','5.5.1 5.5.2','Veri ve Sütun Grafiği','Veri ve Sutun Grafigi','v',['Araştırma sorusunun birden çok farklı cevabı olabilmelidir.','Sıklık, bir cevabın kaç kez verildiğini gösterir.','Sütun grafiğinde önce başlığı, eksenleri ve eksendeki aralığı oku.']),
('5-islem-onceligi','5.2.1 5.2.2','Eşitlik ve İşlem Önceliği','Islem Onceligi','b',['Eşitliğin iki yanına aynı işlem yapılırsa eşitlik bozulmaz.','Önce parantez içi, sonra çarpma ve bölme, en son toplama ve çıkarma yapılır. Aynı öncelikte soldan sağa gidilir.','Çarpmanın toplama üzerine dağılması: $4·(10+3)=4·10+4·3$.']),
('5-oruntuler','5.2.3 5.2.4','Örüntüler ve Algoritma','Oruntuler','b',['Örüntüde art arda gelen iki adım arasındaki değişimi bul, kuralı birkaç adımda dene.','Şekil örüntüsünde her adımda kaç parça eklendiğini say.','Algoritmada adımları verilen sırayla uygula, her adımın sonucunu yaz.']),
('5-olasilik','5.6.1 5.6.2','Olasılık','Olasilik','o',['Hiç gerçekleşmeyecek olay imkânsız, mutlaka gerçekleşecek olay kesindir.','Gerçekleşme ve gerçekleşmeme şansı aynıysa olay eşit olasılıklıdır.','Sayısı çok olan sonuç, az olana göre daha olasıdır.']),
('6-bolunebilme','6.1.1 6.1.2','Çarpanlar, Katlar ve Bölünebilme','Bolunebilme','s',['Bir sayının çarpanları sonludur, katları ise bitmez.','Son rakam çiftse $2$, $0$ ya da $5$ ise $5$, $0$ ise $10$ ile bölünür. Son iki basamak $4$’ün katıysa sayı $4$ ile bölünür.','Rakamlar toplamı $3$’ün katıysa $3$, $9$’un katıysa $9$ ile bölünür. $6$ için hem $2$ hem $3$ ile bölünme gerekir.']),
('6-asal-sayilar','6.1.3 6.1.4','Asal Sayılar ve Ortak Katlar','Asal Sayilar','s',['Asal sayının yalnız iki çarpanı vardır: $1$ ve kendisi. $1$ asal değildir, $2$ tek çift asal sayıdır.','Ortak bölen iki sayıyı da böler. Ortak kat iki sayının da katıdır.','$1$’den başka ortak böleni olmayan iki sayı aralarında asaldır.']),
('6-deneysel-olasilik','6.3.1 6.3.3','Deneysel Olasılık','Deneysel Olasilik','o',['Deneyin her sonucuna çıktı denir.','Deneysel olasılık, olayın gerçekleşme sayısının tekrar sayısına bölümüdür.','Aynı deney yeniden yapılınca sonuç değişebilir. Tekrar sayısı arttıkça göreli sıklıktaki dalgalanma genellikle azalır.']),
('6-goreli-siklik','6.3.2','Göreli Sıklık','Goreli Siklik','o',['Göreli sıklık, olayın sayısının toplam tekrar sayısına bölümüdür.','Göreli sıklık kesir, ondalık ya da yüzde olarak yazılabilir.','Bütün çıktıların göreli sıklıkları toplamı $1$’dir.']),
('6-kesirlerle-islemler','6.4.1','Kesirlerle Dört İşlem','Kesirlerle Dort Islem','k',['Toplama ve çıkarmada önce paydaları eşitle.',r'Çarpmada paylar çarpılıp paya, paydalar çarpılıp paydaya yazılır: $\dfrac{2}{3}·\dfrac{4}{5}=\dfrac{8}{15}$.','Bölmede birinci kesir aynen kalır, ikincisi ters çevrilip çarpılır.']),
('6-ondalik-gosterim','6.4.2 6.4.3','Ondalık Gösterim ve Bölme','Ondalik Gosterim','k',['Virgülün sağındaki basamaklar sırayla onda birler, yüzde birler ve binde birlerdir.',r'Kesir bir bölmedir: $\dfrac{3}{8}=3÷8=0{,}375$.','Bölme bitiyorsa gösterim sonlu, bir rakam ya da grup hep tekrar ediyorsa devirlidir.']),
('6-uzunluk-olcme','6.4.4','Uzunluk Ölçme','Uzunluk Olcme','k',['$1$ km $=1000$ m, $1$ m $=10$ dm $=100$ cm $=1000$ mm','Büyük birimden küçüğe geçerken çarp, küçükten büyüğe geçerken böl.','Uzunlukları toplamadan ya da karşılaştırmadan önce aynı birime çevir.']),
('6-veri-toplama','6.2.1 6.2.2','Veri Toplama ve Grafik','Veri Toplama ve Grafik','v',['Kategorik veri grup adıdır, kesikli nicel veri sayılarak elde edilir.','Araştırma sorusu veriyle yanıtlanabilmeli ve cevaplar kişiden kişiye değişebilmelidir.','Nokta grafiğinde her nokta bir veriyi gösterir.']),
('6-ortalama-ortanca','6.2.3 6.2.4 6.2.5','Ortalama, Ortanca ve Tepe Değer','Ortalama Ortanca Tepe Deger','v',['Aritmetik ortalama, verilerin toplamının veri sayısına bölümüdür.','Ortanca için veriyi sırala. Veri sayısı çiftse ortadaki iki sayının ortalamasını al.','Tepe değer en çok tekrar eden veridir.','Kök-yaprak gösteriminde $3|5$ yazımı genellikle $35$ sayısını anlatır; anahtara mutlaka bak.']),
('6-paralel-dogrular','6.6.1','Paralel Doğrular ve Kesen','Paralel Dogrular','g',['Paralel iki doğruyu bir kesen keserse yöndeş açılar eşittir.','İç ters açılar paralellerin arasında, dış ters açılar dışında ve kesenin farklı yanlarındadır. İkisi de kendi içinde eşittir.',r'Kesenin aynı yanındaki iki iç açının toplamı $180^\circ$’dir.']),
('6-ucgenin-acilari','6.6.2','Üçgenin Açıları','Ucgenin Acilari','g',[r'Üçgenin iç açıları toplamı $180^\circ$, dış açıları toplamı $360^\circ$’dir.','Bir dış açı, kendisine komşu olmayan iki iç açının toplamına eşittir.','İkizkenar üçgende eşit kenarların karşısındaki açılar eşittir.']),
('6-ozel-dortgenler','6.6.3','Özel Dörtgenler','Ozel Dortgenler','g',['Paralelkenarın karşılıklı kenarları paralel ve eşit, karşılıklı açıları eşittir.','Eşkenar dörtgenin dört kenarı, dikdörtgenin dört açısı eşittir. Kare ikisinin de özelliklerini taşır.',r'Paralelkenarda ardışık iki açının toplamı $180^\circ$’dir.']),
('6-kosegen-ozellikleri','6.6.4','Dörtgenlerde Köşegen ve Açı','Dortgenlerde Kosegen','g',['Paralelkenarda köşegenler birbirini ortalar.','Köşegenler ayrıca eşitse dörtgen dikdörtgen, dikse eşkenar dörtgendir. İkisi birden sağlanırsa karedir.',r'Dörtgenin iç açıları toplamı $360^\circ$’dir.']),
('6-degisken','6.5.1','Değişken ve Bilinmeyen Nicelikler','Degisken','b',['Değişken bir nesnenin adı değil, sayıyı ya da miktarı gösteren harftir.','“$3$ katının $5$ fazlası” $3x+5$, “$5$ fazlasının $3$ katı” $3(x+5)$ diye yazılır.','İfadenin değerini bulmak için harfin yerine sayıyı yazıp işlem önceliğine uy.']),
('6-oruntuler','6.5.2','Örüntüler','Oruntuler','b',['Sabit artan örüntüde artış miktarı $n$’nin katsayısıdır.','Kuralı yazdıktan sonra ilk iki adımda dene.',r'$n$ kenarlı çokgenin iç açıları toplamı $(n-2)·180^\circ$’dir.']),
('6-cebirsel-ifadeler','6.5.3 6.5.4','Cebirsel İfadeler ve Algoritma','Cebirsel Ifadeler','b',['$4x+7$ ifadesinde terimler $4x$ ve $7$, katsayı $4$, sabit terim $7$’dir.','Aynı değişkenli terimlerin katsayıları toplanır ya da çıkarılır: $2a+3a=5a$.','Algoritmada her adımın sonucunu cebirsel ifade olarak yaz.']),
('6-olcme-birimleri','6.7.1','Uzunluk ve Alan Birimleri','Alan Birimleri','n',['Uzunlukta komşu iki birim arasında $10$ kat, alanda $100$ kat vardır.','$1$ m$^2$ $=100$ dm$^2$ $=10\\,000$ cm$^2$','$1$ km$^2$ $=1\\,000\\,000$ m$^2$']),
('6-ucgen-paralelkenar-alan','6.7.2','Paralelkenar ve Üçgenin Alanı','Paralelkenar ve Ucgen Alani','n',['Paralelkenarın alanı, taban ile o tabana ait yüksekliğin çarpımıdır.','Üçgenin alanı, taban ile yüksekliğin çarpımının yarısıdır.','Yükseklik her zaman seçtiğin tabana diktir.']),
('6-cember','6.7.3 6.7.4','Çemberin Uzunluğu','Cemberin Uzunlugu','n',[r'Çemberin uzunluğunun çapına oranı $\pi$ sayısıdır.',r'Çemberin uzunluğu $2·\pi·r$’dir.',r'Merkez açının $360^\circ$’ye oranı, gördüğü yayın çembere oranına eşittir.']),
('7-rasyonel-sayilar','7.1.1 7.1.3','Tam ve Rasyonel Sayılar','Rasyonel Sayilar','s',['Mutlak değer, sayının sıfıra uzaklığıdır ve negatif olamaz.','Sayı doğrusunda sağdaki sayı daha büyüktür.','Negatif iki sayıdan mutlak değeri büyük olan daha küçüktür.']),
('7-devirli-ondalik','7.1.2','Sonlu ve Devirli Ondalık Gösterim','Devirli Ondalik','s',['Payı paydaya bölünce kalan $0$ olursa ondalık gösterim sonludur.','Sadeleşmiş kesrin paydasında $2$ ve $5$’ten başka asal çarpan varsa gösterim devirlidir.','Devreden rakamların üstüne çizgi konur.']),
('7-rasyonel-islemler','7.1.4','Rasyonel Sayılarla İşlemler','Rasyonel Sayilarla Islemler','s',['Aynı işaretli iki sayının çarpımı ve bölümü pozitif, ters işaretlilerinki negatiftir.','Toplama ve çıkarmada önce paydaları eşitle.','Bölmede ikinci sayıyı ters çevirip çarp.','Önce parantez, sonra çarpma ve bölme, en son toplama ve çıkarma yapılır.']),
('7-cisimlerin-gorunumu','7.2.1','Cisimlerin Görünümleri','Cisimlerin Gorunumleri','p',['Önden ve arkadan görünümler birbirinin sağ-sol tersidir.','Üstten görünümde her sütun, yüksekliği ne olursa olsun bir kare görünür.','Önden bakınca her sütunda yalnız en yüksek kule görülür.']),
('7-prizma-yuzey-alani','7.2.2','Dikdörtgenler Prizmasının Yüzey Alanı','Prizma Yuzey Alani','p',['Dikdörtgenler prizmasının $6$ yüzü vardır, karşılıklı yüzler eştir.','Yüzey alanı $2·(ab+bc+ac)$’dir.','Ayrıtı $a$ olan küpün yüzey alanı $6a^2$’dir.']),
('7-prizma-hacmi','7.2.3 7.2.4','Dikdörtgenler Prizmasının Hacmi','Prizmanin Hacmi','p',['Hacim, taban alanı ile yüksekliğin çarpımıdır: $V=a·b·c$.','Birim küple dolu prizmada bir kattaki küp sayısı kat sayısıyla çarpılır.','Ayrıtı $a$ olan küpün hacmi $a^3$’tür.']),
('7-hacim-birimleri','7.2.5 7.2.6','Hacim Birimleri ve Problemler','Hacim Birimleri','p',['Komşu iki hacim birimi arasında $1000$ kat vardır.','$1$ dm$^3$ $=1$ L, $1$ cm$^3$ $=1$ mL, $1$ m$^3$ $=1000$ L','Problemde önce bütün ölçüleri aynı birime çevir.']),
('7-veri-analizi','7.3.1 7.3.2','Veri Analizi','Veri Analizi','v',['Zaman içindeki değişim çizgi grafiğiyle gösterilir.','Ortalama uçtaki değerlerden etkilenir, ortanca daha az etkilenir.','Açıklık, en büyük ile en küçük verinin farkıdır.','Grafikte eksenin sıfırdan başlayıp başlamadığını kontrol et.']),
('7-yansima','7.4.1','Yansıma','Yansima','y',['Şekil ile yansıması eştir.','Karşılıklı noktalar simetri doğrusuna eşit uzaklıktadır.','Karşılıklı noktaları birleştiren doğru parçası simetri doğrusuna diktir.']),
('7-orta-dikme-aciortay','7.4.2','Orta Dikme ve Açıortay','Orta Dikme ve Aciortay','y',['Orta dikme, doğru parçasını dik olarak iki eş parçaya böler.','Orta dikme üzerindeki her nokta uçlara eşit uzaklıktadır.','Açıortay üzerindeki her nokta açının kollarına eşit uzaklıktadır.']),
('7-ucgende-yardimci-elemanlar','7.5.1 7.5.2','Kenarortay, Açıortay ve Yükseklik','Kenarortay Aciortay Yukseklik','u',['Kenarortay köşeyi karşı kenarın orta noktasına birleştirir.','Açıortay köşedeki açıyı iki eş açıya böler.','Yükseklik köşeden karşı kenara ya da uzantısına dik iner.','İkizkenar üçgende tepeden çizilen üçü çakışır.']),
('7-oran','7.6.1 7.6.2','Oran ve Orantı','Oran ve Oranti','r',['Oran iki çokluğun bölme yoluyla karşılaştırılmasıdır.',r'Denk oranlar orantı oluşturur. $\dfrac{a}{b}=\dfrac{c}{d}$ ise $a·d=b·c$ olur.','Birim oran, ikinci çokluğun $1$ birimine düşen miktardır.']),
('7-dogru-oranti','7.6.3','Doğru Orantı Problemleri','Dogru Oranti','r',['Doğru orantıda çokluklardan biri kaç katına çıkarsa öbürü de o kadar katına çıkar.',r'Doğru orantılı $x$ ve $y$ için $\dfrac{y}{x}$ sabittir.','Doğru orantının grafiği başlangıç noktasından geçer.']),
('7-cebirsel-ifadeler','7.7.1','Cebirsel İfadelerle İşlemler','Cebirsel Ifadeler','b',['Yalnız benzer terimler toplanır ya da çıkarılır.','Parantezin önündeki sayı içerideki her terimle çarpılır.','Parantezin önünde eksi varsa içerideki her terimin işareti değişir.']),
('7-denklemler','7.7.2','Denklem ve Eşitsizlik Problemleri','Denklem ve Esitsizlik','b',['Denklemin iki yanına aynı işlemi uygula, bilinmeyeni yalnız bırak.','Bulduğun değeri denklemde yerine yazıp kontrol et.','Eşitsizliğin iki yanı negatif bir sayıyla çarpılır ya da bölünürse işaret yön değiştirir.']),
('7-ispat-algoritma','7.7.3 7.7.4','Sayılarla İspat ve Algoritma','Ispat ve Algoritma','b',['Çift sayılar $2n$, tek sayılar $2n+1$ biçiminde yazılır ($n$ tam sayı).','Bir iddiayı çürütmek için tek bir aykırı örnek yeter, kanıtlamak için örnek vermek yetmez.','Algoritmada adımları sırayla uygula ve değişkenin her adımdaki değerini yaz.']),
('7-dairenin-alani','7.8.1 7.8.2','Daire ve Daire Diliminin Alanı','Dairenin Alani','d',[r'Dairenin alanı $\pi·r^2$’dir.',r'Merkez açısı $\alpha$ olan daire diliminin alanı $\dfrac{\alpha}{360}·\pi·r^2$’dir.','Soruda çap verilmişse önce yarısını al.']),
('7-yamuk-eskenar-dortgen','7.8.3 7.8.4','Yamuk ve Eşkenar Dörtgenin Alanı','Yamuk Eskenar Dortgen Alani','d',[r'Yamuğun alanı $\dfrac{(a+c)·h}{2}$’dir. $a$ ve $c$ paralel kenarlar, $h$ yüksekliktir.',r'Eşkenar dörtgenin alanı, köşegen uzunlukları çarpımının yarısıdır: $\dfrac{e·f}{2}$.','Eşkenar dörtgenin alanı, kenar ile o kenara ait yüksekliğin çarpımıyla da bulunur.']),
('7-olasilik','7.9.1 7.9.2 7.9.3','Olasılık','Olasilik','o',['Çıktılar eşit olasılıklıysa olasılık, istenen çıktı sayısının bütün çıktı sayısına bölümüdür.','Bir olayın olasılığı ile tümleyeninin olasılığı toplamı $1$’dir.','Ortak çıktısı olmayan olaylar ayrıktır.']),
('8-carpanlar-ve-katlar','8.1.1','Çarpanlar ve Katlar','Carpanlar ve Katlar','c',['EBOB için ortak asal çarpanların en küçük üslüleri çarpılır.','EKOK için bütün asal çarpanların en büyük üslüleri çarpılır.','Bütünü eş parçalara ayırma sorularında genellikle EBOB, yeniden buluşma ve küçük parçalardan bütün kurma sorularında EKOK kullanılır.','Aralarında asal iki sayının EBOB’u $1$, EKOK’u çarpımlarıdır.']),
('8-uslu-ifadeler','8.2.1','Üslü İfadeler','Uslu Ifadeler','u',[r'$a^m·a^n=a^{m+n}$ ve $(a^m)^n=a^{m·n}$',r'$a\neq0$ ise $a^0=1$ ve $a^{-n}=\dfrac{1}{a^n}$','Negatif tabanın çift kuvveti pozitif, tek kuvveti negatiftir.',r'Bilimsel gösterim $a·10^n$ biçimindedir, $1\le a<10$ ve $n$ tam sayıdır.']),
('8-karekoklu-ifadeler','8.3.1','Kareköklü İfadeler','Karekoklu Ifadeler','k',[r'$a\ge0$ ve $b\ge0$ ise $\sqrt{a}·\sqrt{b}=\sqrt{a·b}$',r'Kök dışına çıkarma: $\sqrt{12}=\sqrt{4·3}=2\sqrt{3}$','Toplama ve çıkarma yalnız kök içleri aynıyken yapılır.','Tam kare olmayan sayının karekökünü iki tam kare arasında ara.']),
('8-veri-analizi','8.4.1','Veri Analizi','Veri Analizi','v',[r'Daire grafiğinde bütün $360^\circ$’dir. Dilim açısı, parçanın bütüne oranıyla $360$’ın çarpımıdır.','Zaman içindeki değişim için çizgi grafiği uygundur.','Grafiği yorumlamadan önce eksenlere ve birime bak.']),
('8-olasilik','8.5.1','Olasılık','Olasilik','o',['Olasılık, istenen durum sayısının olası bütün durum sayısına bölümüdür.','Olasılık $0$ ile $1$ arasındadır. İmkânsız olayınki $0$, kesin olayınki $1$’dir.','Bu bölme yalnız çıktılar eşit olasılıklıyken yapılır.']),
('8-ozdeslikler-1','8.6.1 1/2','Cebirsel İfadeler ve Özdeşlikler 1','Ozdeslikler','b',ozdes),
('8-ozdeslikler-2','8.6.1 2/2','Cebirsel İfadeler ve Özdeşlikler 2','Ozdeslikler 2','b',ozdes),
('8-denklemler','8.7.1:denklem','Birinci Dereceden Denklemler','Denklemler','d',['Kesirli denklemde iki yanı paydaların ortak katıyla çarp.','Bilinmeyenleri bir yana, sayıları öbür yana topla.','Bulduğun değeri denklemde yerine yazıp kontrol et.']),
('8-koordinat-sistemi','8.7.1:koordinat','Koordinat Sistemi ve Doğrusal İlişki','Koordinat Sistemi','d',['Sıralı ikilide önce $x$, sonra $y$ yazılır.','Bir noktanın $x$ eksenine uzaklığı $y$’nin, $y$ eksenine uzaklığı $x$’in mutlak değeridir.','$x$ eşit miktarda artarken $y$ de hep aynı miktarda değişiyorsa ilişki doğrusaldır.']),
('8-dogru-grafikleri','8.7.1:grafik','Doğrusal Denklemlerin Grafiği','Dogru Grafikleri','d',['Doğrunun $x$ eksenini kestiği noktayı bulmak için $y=0$, $y$ eksenini kestiği noktayı bulmak için $x=0$ yaz.','Bir nokta doğrunun üzerindeyse koordinatları denklemi sağlar.','$y=mx$ doğrusu başlangıç noktasından geçer.']),
('8-egim','8.7.1:egim','Eğim','Egim','d',['Eğim, dikey uzunluğun yatay uzunluğa oranıdır.','$y=mx+n$ doğrusunun eğimi $m$’dir.','Soldan sağa yükselen doğrunun eğimi pozitif, alçalanınki negatiftir.','$x$ eksenine paralel doğrunun eğimi $0$’dır.']),
('8-esitsizlikler','8.8.1','Eşitsizlikler','Esitsizlikler','e',['İki yana aynı sayı eklenir ya da çıkarılırsa işaretin yönü değişmez.','İki yan negatif bir sayıyla çarpılır ya da bölünürse işaret yön değiştirir.',r'Sayı doğrusunda $<$ ve $>$ için içi boş, $\le$ ve $\ge$ için dolu nokta kullanılır.']),
('8-ucgenler','8.9.1','Üçgenler','Ucgenler','t',['Bir kenar, öbür iki kenarın toplamından küçük, farkından büyüktür.','Büyük açının karşısında büyük kenar bulunur.','Dik üçgende dik kenarların kareleri toplamı hipotenüsün karesine eşittir: $a^2+b^2=c^2$.']),
('8-eslik-benzerlik','8.10.1','Eşlik ve Benzerlik','Eslik ve Benzerlik','m',['Eş şekillerin karşılıklı açıları ve kenarları eşittir.','Benzer şekillerin karşılıklı açıları eşit, karşılıklı kenarları orantılıdır.','Benzerlik oranını yazarken kenarları aynı sırayla eşleştir.']),
('8-donusum-geometrisi','8.11.1','Dönüşüm Geometrisi','Donusum Geometrisi','n',['Ötelemede şeklin boyutu ve duruşu değişmez, yalnız yeri değişir.','$x$ eksenine göre yansımada $y$’nin, $y$ eksenine göre yansımada $x$’in işareti değişir.','Art arda dönüşümlerde sırayı bozma.']),
('8-geometrik-cisimler','8.12.1','Geometrik Cisimler','Geometrik Cisimler','g',['Dik prizmanın hacmi taban alanı ile yüksekliğin çarpımıdır.',r'Dik dairesel silindirin hacmi $\pi r^2h$, yanal alanı $2\pi rh$’dir.','Silindirin açınımında yan yüz, bir kenarı taban çevresine eşit olan dikdörtgendir.']),
]
# 6. sınıf programı EBOB/EKOK kavramına girmez ve iki sayıyla sınırlıdır
CIK={'6-0016':'üç sayının ortak katı, 6. sınıf programında yok','6-0231':'üç sayının ortak katı, 6. sınıf programında yok','6-0519':'üç sayının ortak böleni, 6. sınıf programında yok','6-0494':'üç sayının ortak böleni, 6. sınıf programında yok'}
DEG={
'6-0013':[('s','en büyük ortak böleni (OBEB)','ortak bölenlerinin en büyüğü')],'6-0015':[('a','OBEB alınır','ortak bölenlerin en büyüğü alınır')],
'6-0092':[('s','en küçük ortak katı','ortak katlarının en küçüğü')],'6-0093':[('s','en büyük ortak böleni','ortak bölenlerinin en büyüğü')],
'6-0095':[('a','en küçük ortak katı','ilk ortak katı')],'6-0096':[('a','en büyük ortak bölen','ortak bölenlerin en büyüğü')],'6-0097':[('a','en küçük ortak katı','ilk ortak katı')],'6-0098':[('a','en küçük ortak katı','ilk ortak katı')],
'6-0099':[('a','en büyük ortak böleni $12$ m','ortak bölenlerinin en büyüğü olan $12$ m')],'6-0100':[('a','en küçük ortak katı','ilk ortak katı')],'6-0226':[('a','en küçük ortak kat olan','ilk ortak kat olan')],
'6-0227':[('a',"en büyük ortak böleni $36$ m'dir","ortak bölenlerinin en büyüğü olan $36$ m'dir")],'6-0229':[('a','en küçük ortak katı','ilk ortak katı')],'6-0230':[('a','en küçük ortak katları','ilk ortak katları')],'6-0232':[('a','en küçük ortak katı','ilk ortak katı')],
'6-0313':[('s','en büyük ortak böleni','ortak bölenlerinin en büyüğü'),('a','en büyük ortak bölen','ortak bölenlerin en büyüğü')],'6-0395':[('a','en küçük ortak katı','ilk ortak katı')],'6-0501':[('a','en küçük ortak katı','ilk ortak katı')],
'6-0509':[('a','en büyük ortak böleni',"ortak bölenlerinin en büyüğü")],'6-0528':[('s','en küçük ortak katı','ortak katlarının en küçüğü'),('a','en küçük ortak kat','ilk ortak kat')],'6-0621':[('a','en küçük ortak katı','ilk ortak katı')],
'6-0637':[('s','en büyük ortak böleni','ortak bölenlerinin en büyüğü'),('a','en büyük ortak bölen','ortak bölenlerin en büyüğü')],'6-0728':[('a','en büyük ortak böleni','ortak bölenlerinin en büyüğü')],'6-0787':[('a','en büyük ortak böleni','ortak bölenlerinin en büyüğü')],
'6-0831':[('a','en büyük ortak böleni','ortak bölenlerinin en büyüğü')],'6-0844':[('s','en büyük ortak böleni','ortak bölenlerinin en büyüğü'),('a','en büyük ortak bölen','ortak bölenlerin en büyüğü')],
}
def testler(L):
    m=max(1,round(len(L)/10+.2)); m+= -(-len(L)//m)>10; T=[]
    for i in range(m):
        g=L[i*len(L)//m:(i+1)*len(L)//m]; o=sum(q['zorluk'] for q in g)/len(g); s=[q for q in g if 'sekil' in q]; d=[q for q in g if 'sekil' not in q]; r=[]
        while s or d: r.append((s if s and len(s)*len(g)>=len(d)*len(g) else d or s).pop(0))
        T.append(('Kolay' if o<1.5 else 'Zor' if o>2.5 else 'Orta',' '.join(q['id'] for q in r)))
    return T
def kur():
    H={n:SR(n) for n in(5,6,7,8)}; kul={}; top=0
    for sira,(ad,sec,isim,adr,an,hat) in enumerate(P):
        n=int(ad[0]); sec=sec.split(); b=(1,1)
        if '/' in sec[-1]: b=tuple(map(int,sec.pop().split('/')))
        L=[]
        for k in sec:
            k,_,t=k.partition(':'); L+=[q for q in H[n] if q['konu']==k and (not t or (tur5 if n==5 else tur8)(q)==t)]
        L=sorted(L,key=lambda q:(q['zorluk'],q['id']))[b[0]-1::b[1]]
        for q in L:
            if q['id'] in kul: sys.exit(f"{q['id']} iki sayfada: {kul[q['id']]}, {ad}")
            kul[q['id']]=ad
        cik={q['id']:CIK[q['id']] for q in L if q['id'] in CIK}; duz={}
        for q in L:
            for a,e,y in DEG.get(q['id'],()):
                v=duz.setdefault(q['id'],{}).get(a,q[a]); assert v.count(e)==1,(q['id'],e); duz[q['id']][a]=v.replace(e,y)
        G=[q for q in L if q['id'] not in cik]; T=testler(G); top+=len(G)
        if len(T)>7: sys.exit(f'{ad}: {len(G)} soru, 70 sınırını aşıyor')
        if os.path.exists(f'{KOK}/blogger/yazilar/'+ad.replace('-','-sinif-',1)+'-sorulari.html'): continue
        json.dump([{a:q[a] for a in('id','konu','zorluk','s','o','c','a','sekil') if a in q} for q in L],open(f'{K}/sorular/{ad}.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
        kucuk=isim.replace('İ','i').replace('I','ı').lower(); u,at=A[n][an]
        kartad=kucuk[0].replace('i','İ').replace('ı','I').upper()+kucuk[1:]
        open(f'{K}/konular/{ad}.py','w',encoding='utf-8').write(f'''KONU={sec[0].split(':')[0]!r}; SINIF={n}; SIRA={sira}; TARIH='2026/12'
BASLIK={f"{n}. Sınıf {'LGS ' if n==8 else ''}{isim} Soruları ve Çözümleri"!r}
ADRES={f"{n} Sinif {adr} Sorulari"!r}
ETIKET={[f'{n}. Sınıf']+(['LGS'] if n==8 else [])+['Soru Bankası']!r}
KART=({f'{kartad}: {len(G)} soru'!r},'{len(T)} test, kolaydan zora, çözümlü')
KONU_ADI={kucuk!r}
YAZILI=''
ANLATIM=({Y+u+'.html'!r},{at+' konu anlatımına'!r})
TESTLER={T!r}
CIKAR={cik!r}
EK=[]
DUZELT={duz!r}
SEKIL={{}}
HATIRLATMA_SEKIL=''
HATIRLATMA={hat!r}
''')
    ek={q['id'] for n in H for q in H[n]}-set(kul)
    if ek: sys.exit(f'sayfaya girmeyen {len(ek)} soru: {sorted(ek)[:20]}')
    if len({p[0] for p in P})!=len(P) or len({p[0][0]+p[3] for p in P})!=len(P): sys.exit('aynı ad ya da adres')
    print(len(P),'sayfa,',top,'soru,',len(CIK),'çıkarılan')
if __name__=='__main__': kur()
