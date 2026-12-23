"""İç bağlantı bloklarını ve 9. sınıf 2. yazılı güncellemesini blogger/yazilar/ dosyalarına işler."""
import json, re, hashlib
Y="blogger/yazilar/"; K="https://www.mustafaktoriyel.com"
yol={}
for l in open("/tmp/oku.txt",encoding="utf-8"):
    if l.startswith("CANLI|"):
        _,u,f,_t=[x.strip() for x in l.split("|",3)]; yol[f[:-5]]=u
AD={"tyt-temel-kavramlar":"Temel Kavramlar","tyt-sayi-basamaklari":"Sayı Basamakları","tyt-bolme-ve-bolunebilme":"Bölme ve Bölünebilme","tyt-ebob-ekok":"EBOB ve EKOK","tyt-rasyonel-sayilar":"Rasyonel Sayılar","tyt-basit-esitsizlikler":"Basit Eşitsizlikler","tyt-mutlak-deger":"Mutlak Değer","tyt-uslu-ifadeler":"Üslü Sayılar","tyt-koklu-ifadeler":"Köklü Sayılar","tyt-carpanlara-ayirma":"Çarpanlara Ayırma","tyt-oran-oranti":"Oran ve Orantı","tyt-denklem-cozme":"Denklem Çözme","tyt-kumeler":"Kümeler","tyt-mantik":"Mantık","tyt-fonksiyonlar":"Fonksiyonlar","tyt-permutasyon-kombinasyon":"Permütasyon ve Kombinasyon","tyt-olasilik":"Olasılık","tyt-veri-ve-istatistik":"Veri ve İstatistik","ayt-polinomlar":"Polinomlar","ayt-ikinci-dereceden-denklemler":"İkinci Dereceden Denklemler","ayt-parabol":"Parabol","ayt-esitsizlikler":"Eşitsizlikler","ayt-fonksiyonlarda-uygulamalar":"Fonksiyonlarda Uygulamalar","ayt-trigonometri":"Trigonometri","ayt-logaritma":"Logaritma","ayt-diziler":"Diziler","ayt-limit-ve-sureklilik":"Limit ve Süreklilik","ayt-turev":"Türev","ayt-integral":"İntegral","ayt-sayma-ve-olasilik":"Sayma ve Olasılık (AYT)","tyt-acilar":"Doğruda ve Üçgende Açılar","tyt-ucgende-alan":"Üçgende Alan","tyt-aci-kenar-bagintilari":"Açı–Kenar Bağıntıları","tyt-dik-ucgen-ve-pisagor":"Pisagor ve Dik Üçgen","tyt-aciortay":"Açıortay","tyt-kenarortay":"Kenarortay",
"9-sinif-1-donem-2-yazili":"9. Sınıf 2. Yazılı konu özeti","10-sinif-1-donem-2-yazili":"10. Sınıf 2. Yazılı konu özeti","11-sinif-1-donem-2-yazili":"11. Sınıf 2. Yazılı konu özeti","11-sinif-temel-1-donem-2-yazili":"11. Sınıf Temel Matematik 2. Yazılı konu özeti","12-sinif-1-donem-2-yazili":"12. Sınıf 2. Yazılı konu özeti","10-sinif-1-donem-1-yazili":"10. Sınıf 1. Yazılı konu özeti"}
def a(k,m=None): return f'<a href="{K}{yol[k]}">{m or AD[k]}</a>'
# konu: (önce [(k, neden)], sonra [(k, neden)])
B={
"tyt-temel-kavramlar":([],[("tyt-sayi-basamaklari","rakam ve sayı ayrımını çözümlemeye taşır"),("tyt-bolme-ve-bolunebilme","tek–çift ve ardışık sayı bilgisini kalan sorularında kullanır"),("tyt-rasyonel-sayilar","işlem önceliğini kesirlerde uygular")]),
"tyt-sayi-basamaklari":([("tyt-temel-kavramlar","rakam, sayı ve ardışık sayı tanımları burada")],[("tyt-bolme-ve-bolunebilme","basamakları bilinmeyen sayılarda bölünebilme"),("tyt-denklem-cozme","çözümlemeden çıkan denklemleri çözmek için")]),
"tyt-bolme-ve-bolunebilme":([("tyt-temel-kavramlar","tek–çift sayılar ve ardışık toplamlar"),("tyt-sayi-basamaklari","sayıyı basamaklarına ayırarak yazma")],[("tyt-ebob-ekok","ortak bölen ve kalanlı sorular bu kuralların devamı")]),
"tyt-ebob-ekok":([("tyt-bolme-ve-bolunebilme","çarpanları hızlı görmek için bölünebilme kuralları")],[("tyt-rasyonel-sayilar","payda eşitlerken EKOK kullanılır"),("tyt-denklem-cozme","sözel soruyu denkleme çevirme")]),
"tyt-rasyonel-sayilar":([("tyt-temel-kavramlar","işlem önceliği"),("tyt-ebob-ekok","payda eşitlemek için EKOK")],[("tyt-basit-esitsizlikler","kesirleri sıralamadan aralıklara geçiş"),("tyt-oran-oranti","kesirleri iki çokluğu karşılaştırmada kullanma")]),
"tyt-basit-esitsizlikler":([("tyt-rasyonel-sayilar","sayıları sıralama ve sayı doğrusu")],[("tyt-mutlak-deger","|x| &lt; a türü sorular iki eşitsizliğe dönüşür"),("ayt-esitsizlikler","AYT'de çarpım ve bölüm eşitsizlikleri, işaret tablosu")]),
"tyt-mutlak-deger":([("tyt-basit-esitsizlikler","aralık yazma ve eşitsizlikte işaret kuralı")],[("tyt-denklem-cozme","mutlak değerden çıkan iki denklemi çözme"),("ayt-fonksiyonlarda-uygulamalar","mutlak değerli fonksiyonların grafikleri")]),
"tyt-uslu-ifadeler":([("tyt-temel-kavramlar","işaret kuralları ve işlem önceliği")],[("tyt-koklu-ifadeler","kök, kesirli üs olarak yazılır"),("ayt-logaritma","üstel denklemlerin AYT'deki devamı")]),
"tyt-koklu-ifadeler":([("tyt-uslu-ifadeler","üs kuralları köklü ifadelere birebir taşınır")],[("tyt-carpanlara-ayirma","eşlenikle çarpma, iki kare farkı özdeşliğidir"),("tyt-dik-ucgen-ve-pisagor","kenar uzunlukları çoğu zaman köklü çıkar")]),
"tyt-carpanlara-ayirma":([("tyt-uslu-ifadeler","üslü terimlerle çarpma ve bölme")],[("ayt-polinomlar","polinomu çarpanlarına ayırma"),("ayt-ikinci-dereceden-denklemler","kökleri çarpanlardan bulma")]),
"tyt-oran-oranti":([("tyt-rasyonel-sayilar","sadeleştirme ve kesirlerle işlem")],[("tyt-denklem-cozme","orantıyı problem denklemine çevirme"),("tyt-veri-ve-istatistik","daire grafiğinde açı–yüzde orantısı")]),
"tyt-denklem-cozme":([("tyt-rasyonel-sayilar","kesirli denklemlerde payda eşitleme"),("tyt-oran-oranti","oranla verilen problemler")],[("tyt-basit-esitsizlikler","aynı adımlar, eşitlik yerine sıralama"),("ayt-ikinci-dereceden-denklemler","bilinmeyenin karesi olan denklemler")]),
"tyt-kumeler":([("tyt-temel-kavramlar","sayı kümeleri")],[("tyt-mantik","“ve” ile kesişim, “veya” ile birleşim aynı mantığa dayanır"),("tyt-fonksiyonlar","tanım ve değer kümesi kavramı"),("tyt-olasilik","olaylar örnek uzayın alt kümeleridir")]),
"tyt-mantik":([("tyt-kumeler","kesişim ve birleşimi bilmek bağlaçları kolaylaştırır")],[("tyt-fonksiyonlar","tanım kurma ve koşul yazma alışkanlığı")]),
"tyt-fonksiyonlar":([("tyt-kumeler","tanım, değer ve görüntü kümesi"),("tyt-denklem-cozme","f(x) = k denklemini çözme")],[("ayt-fonksiyonlarda-uygulamalar","AYT'de grafik okuma ve dönüşümler"),("ayt-parabol","ikinci dereceden fonksiyonun grafiği")]),
"tyt-permutasyon-kombinasyon":([("tyt-temel-kavramlar","ardışık sayılar ve sayma")],[("tyt-olasilik","istenen durumu ve tüm durumları saymak için"),("ayt-sayma-ve-olasilik","AYT'de tekrarlı permütasyon ve binom")]),
"tyt-olasilik":([("tyt-permutasyon-kombinasyon","durum sayısını bulma yöntemleri"),("tyt-kumeler","birleşim ve tümleyen")],[("tyt-veri-ve-istatistik","tablo ve grafikten olasılık okuma"),("ayt-sayma-ve-olasilik","koşullu ve toplam olasılık")]),
"tyt-veri-ve-istatistik":([("tyt-oran-oranti","daire grafiği ve yüzde hesabı")],[("tyt-olasilik","tablodaki veriden olasılık hesaplama")]),
"ayt-polinomlar":([("tyt-carpanlara-ayirma","özdeşlikler ve ortak çarpan parantezi"),("tyt-uslu-ifadeler","üslü terimlerle işlem")],[("ayt-ikinci-dereceden-denklemler","ikinci dereceden polinomun kökleri")]),
"ayt-ikinci-dereceden-denklemler":([("tyt-carpanlara-ayirma","kökleri en hızlı bulma yolu"),("ayt-polinomlar","kök ve çarpan ilişkisi")],[("ayt-parabol","kökler, grafiğin x eksenini kestiği noktalardır"),("ayt-esitsizlikler","işaret tablosu köklerle kurulur")]),
"ayt-parabol":([("ayt-ikinci-dereceden-denklemler","kökler ve diskriminant"),("tyt-fonksiyonlar","grafikten okuma")],[("ayt-esitsizlikler","grafiğin eksenin altında ve üstünde kaldığı aralıklar"),("ayt-turev","en büyük ve en küçük değeri türevle bulma")]),
"ayt-esitsizlikler":([("tyt-basit-esitsizlikler","aralıklar ve temel özellikler"),("ayt-ikinci-dereceden-denklemler","işaret değişimi köklerde olur")],[("ayt-turev","artan ve azalan aralıklar f′ işaret tablosuyla bulunur")]),
"ayt-fonksiyonlarda-uygulamalar":([("tyt-fonksiyonlar","fonksiyon türleri, bileşke ve ters"),("ayt-parabol","ikinci dereceden fonksiyon grafiği")],[("ayt-trigonometri","periyodik fonksiyonların grafikleri"),("ayt-limit-ve-sureklilik","parçalı fonksiyonda sağdan ve soldan yaklaşma")]),
"ayt-trigonometri":([("tyt-dik-ucgen-ve-pisagor","dik üçgende oranlar ve özel üçgenler"),("ayt-fonksiyonlarda-uygulamalar","grafik öteleme ve periyot")],[("ayt-turev","grafik yorumlamayı değişim hızıyla sürdürür")]),
"ayt-logaritma":([("tyt-uslu-ifadeler","logaritma, üs bulma işlemidir"),("ayt-fonksiyonlarda-uygulamalar","ters fonksiyon ve tanım kümesi")],[("ayt-diziler","genel terimi üslü olan diziler")]),
"ayt-diziler":([("tyt-uslu-ifadeler","geometrik dizide ortak çarpanın kuvvetleri"),("tyt-fonksiyonlar","dizi, tanım kümesi sayma sayıları olan fonksiyondur")],[("ayt-limit-ve-sureklilik","AYT analiz konularının başlangıcı")]),
"ayt-limit-ve-sureklilik":([("tyt-carpanlara-ayirma","0/0 belirsizliğinde sadeleştirme"),("ayt-fonksiyonlarda-uygulamalar","parçalı fonksiyon ve grafik okuma")],[("ayt-turev","türev bir limit olarak tanımlanır")]),
"ayt-turev":([("ayt-limit-ve-sureklilik","türevin tanımı ve süreklilik koşulu"),("ayt-parabol","teğet ve tepe noktası sorularında")],[("ayt-integral","integral, türev almanın tersidir")]),
"ayt-integral":([("ayt-turev","kuralları tersten uygulayabilmek için"),("ayt-parabol","eğri altındaki alanda grafiği çizebilmek için")],[("tyt-ucgende-alan","doğrusal grafiklerde alanı geometriyle bulmak için")]),
"ayt-sayma-ve-olasilik":([("tyt-permutasyon-kombinasyon","temel sayma kuralları"),("tyt-olasilik","örnek uzay, tümleyen ve bağımsız olaylar")],[("ayt-polinomlar","binom açılımını polinomlarla pekiştirme")]),
}
S={ # yazılılar: (başlık, [(k, neden)])
"9-sinif-1-donem-1-yazili":[("9-sinif-1-donem-2-yazili","6 Ocak 2027 ortak sınavı için çalışma planıyla birlikte"),("tyt-uslu-ifadeler","üslü gösterim ve üs kuralları"),("tyt-koklu-ifadeler","köklü ifadelerle işlemler")],
"10-sinif-1-donem-1-yazili":[("10-sinif-1-donem-2-yazili","sıradaki sınavın konuları"),("tyt-dik-ucgen-ve-pisagor","özel açılar ve dik üçgende oranlar"),("tyt-aciortay","iç ve dış açıortay teoremi"),("tyt-kenarortay","ağırlık merkezi ve 2:1 kuralı")],
"11-sinif-1-donem-1-yazili":[("11-sinif-1-donem-2-yazili","sıradaki sınavın konuları"),("tyt-veri-ve-istatistik","veri yorumlama ve grafik okuma")],
"11-sinif-temel-1-donem-1-yazili":[("11-sinif-temel-1-donem-2-yazili","sıradaki sınavın konuları"),("tyt-oran-oranti","doğru ve ters orantı")],
"10-sinif-1-donem-2-yazili":[("tyt-ebob-ekok","kalanlı ve periyodik problemler"),("tyt-bolme-ve-bolunebilme","bölünebilme kuralları ve kalan"),("tyt-fonksiyonlar","fonksiyon türleri ve grafik okuma"),("tyt-ucgende-alan","yükseklik, taban oranı ve sinüslü alan")],
"11-sinif-1-donem-2-yazili":[("ayt-trigonometri","birim çember, grafik ve denklemler"),("tyt-ucgende-alan","dörtgen alanını üçgenlere ayırarak bulma"),("tyt-veri-ve-istatistik","grafik okuma ve veri yorumlama")],
"11-sinif-temel-1-donem-2-yazili":[("tyt-oran-oranti","ters orantıyı tablo ve sözel sorularda çalışma"),("tyt-fonksiyonlar","grafikten değer okuma"),("tyt-acilar","dörtgende açı hesabının temeli")],
"12-sinif-1-donem-2-yazili":[("ayt-logaritma","üstel ve logaritmik denklemler"),("ayt-diziler","aritmetik ve geometrik dizi"),("ayt-trigonometri","toplam–fark ve iki kat açı formülleri")],
}
IS="<!-- mf-ilgili -->"
def liste(l): return "<ul>\n"+"\n".join(f"<li>{a(k)}: {n}</li>" for k,n in l)+"\n</ul>\n"
kayit=[]
def yaz(f,yeni,eski):
    open(Y+f+".html","w",encoding="utf-8").write(yeni)
    kayit.append({"yol":yol[f],"dosya":Y+f+".html","eski_sha":hashlib.sha256(eski.strip().encode()).hexdigest()})
def oku(f):
    import subprocess; return subprocess.check_output(["git","show",f"origin/main:{Y}{f}.html"]).decode()
for f,(o,s) in B.items():
    e=oku(f); assert IS not in e
    b=f"\n{IS}\n<h2>{AD[f].replace(' (AYT)','')} öncesinde ve sonrasında ne çalışmalı?</h2>\n"
    if o: b+="<p><strong>Önce bunları bil:</strong></p>\n"+liste(o)
    b+="<p><strong>Sıradaki konu:</strong></p>\n"+liste(s)
    b+=f'<p>Bütün konuları sırayla görmek için <a href="{K}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>\n'
    yaz(f,e.rstrip()+"\n"+b,e)
for f,l in S.items():
    e=oku(f); assert IS not in e
    yaz(f,e.rstrip()+f"\n\n{IS}\n<h2>{'Sıradaki sınav ve konu anlatımları' if '1-yazili' in f else 'Zorlandığın konuyu ayrıntılı çalış'}</h2>\n"+liste(l),e)
# --- 9. sınıf 2. yazılı
f="9-sinif-1-donem-2-yazili"; e=oku(f); y=e
bilgi='''<h2 id="sinav">Sınav ne zaman? 6 Ocak 2027 ortak yazılısı</h2>
<p>9. sınıf matematik 1. dönem 2. yazılısı bu yıl okulların kendi hazırladığı bir sınav değil. <strong>6 Ocak 2027 Çarşamba</strong> günü ülke genelinde ortak yapılacak ve soruları Millî Eğitim Bakanlığı hazırlayacak. Tarih, <a href="https://odsgm.meb.gov.tr/meb_iys_dosyalar/2026_09/6aa2d6b17db57454479127_Ulke_Geneli_Ortak_Yaz%C4%B1l%C4%B1_S%C4%B1nav_Takvimi.pdf" rel="noopener" target="_blank">MEB'in ortak yazılı takviminde</a> yer alıyor.</p>
<p>Bu yazı 23 Aralık 2026'da güncellendi. Konu–soru dağılımı, sınavdan önce yayımlanacak kılavuzla kesinleşecek. Aşağıdaki konular dönem boyunca işlenenleri kapsıyor; kılavuz çıkınca önceliğini ona göre ayarla.</p>

'''
c="<h2>9. Sınıf Matematik 1. Dönem 2. Yazılı Konuları</h2>"; assert y.count(c)==1; y=y.replace(c,bilgi+c)
acik='''<h2>Adım adım çözümlü 5 açık uçlu soru</h2>
<p>Bu soruları önce kâğıtta, işlem adımlarını yazarak çöz. Açık uçlu soruda yalnız sonucu yazmak yetmeyebilir; hangi denklemi neden kurduğunu da göster.</p>

<h3>Soru 1: Taksi ücreti</h3>
<p>Bir taksinin açılış ücreti 40 TL, kilometre ücreti 30 TL'dir. a) x kilometrelik yolun ücretini veren fonksiyonu yaz. b) 8 km kaç TL tutar? c) 400 TL ile en çok kaç kilometre gidilir?</p>
<p><strong>Çözüm:</strong> a) Sabit ücret 40, her kilometre 30 TL eklediği için f(x) = 30x + 40. b) f(8) = 240 + 40 = 280 TL. c) 30x + 40 ≤ 400 → 30x ≤ 360 → x ≤ 12; en çok 12 km gidilir.</p>

<h3>Soru 2: Paketleme hatası</h3>
<p>500 gramlık paket dolduran bir makine en çok 12 gram sapma yapabiliyor. a) Kabul edilen kütleleri mutlak değerle yaz. b) Aralığı bul. c) 487 gramlık paket kabul edilir mi?</p>
<p><strong>Çözüm:</strong> a) Kütle x ise |x − 500| ≤ 12. b) −12 ≤ x − 500 ≤ 12 → x ∈ [488, 512]. c) 487 &lt; 488 olduğundan kabul edilmez. Kontrol: |487 − 500| = 13 &gt; 12.</p>

<h3>Soru 3: Tablodan doğrusal fonksiyon</h3>
<p>f doğrusal bir fonksiyon, f(2) = 11 ve f(5) = 2'dir. a) f(x)'i bul. b) Artan mı, azalan mı? c) Tanım kümesi [2, 5] olursa görüntü kümesi nedir?</p>
<p><strong>Çözüm:</strong> a) Eğim (2 − 11) / (5 − 2) = −3. 11 = −3 · 2 + b → b = 17, yani f(x) = −3x + 17. b) Eğim negatif olduğundan azalandır. c) Azalan fonksiyonda en büyük değer sol uçta, en küçük değer sağ uçtadır: görüntü kümesi [2, 11].</p>

<h3>Soru 4: Mutlak değer grafiği</h3>
<p>f(x) = |x − 4| − 3 fonksiyonunun tepe noktasını, sıfırlarını, y eksenini kestiği noktayı ve negatif olduğu aralığı bul.</p>
<p><strong>Çözüm:</strong> Tepe noktası (4, −3). Sıfırlar için |x − 4| = 3 → x = 1 ve x = 7. f(0) = 4 − 3 = 1 olduğundan y eksenini (0, 1)'de keser. Grafik iki sıfırın arasında eksenin altında kalır: 1 &lt; x &lt; 7.</p>

<h3>Soru 5: Üçgen eşitsizliği</h3>
<p>Kenarları 7 cm, 12 cm ve x cm olan üçgende x tam sayıdır. x kaç farklı değer alır, çevre en az ve en çok kaç cm olur?</p>
<p><strong>Çözüm:</strong> 12 − 7 &lt; x &lt; 12 + 7 → 5 &lt; x &lt; 19. x = 6, 7, …, 18 olduğundan 13 değer vardır. Çevre en az 7 + 12 + 6 = 25 cm, en çok 7 + 12 + 18 = 37 cm olur.</p>

<h2>Sınava kadar 14 günlük çalışma planı</h2>
<p>Günde 45–60 dakika yeterli. Daha az vaktin kaldıysa ilk iki satırı hızlı tekrar edip test ve yanlış analizine geç.</p>
<table>
<tr><th>Gün</th><th>Konu</th><th>Ne yapmalı?</th></tr>
<tr><td>1–2</td><td>Aralıklar, mutlak değer, sayı kümeleri</td><td>Özeti oku, Soru 2'yi kendin çöz</td></tr>
<tr><td>3–5</td><td>Doğrusal fonksiyon ve görüntü kümesi</td><td>En az 5 grafik çiz, Soru 3'ü çöz</td></tr>
<tr><td>6–7</td><td>Dönüşümler ve mutlak değer fonksiyonu</td><td>V ve ters V grafiği çiz, Soru 4'ü çöz</td></tr>
<tr><td>8–9</td><td>Doğrusal problemler</td><td>Denklemi cümleden kur, Soru 1'i çöz</td></tr>
<tr><td>10–11</td><td>Üçgende açı ve kenar</td><td>Soru 5'i ve özetteki örnekleri çöz</td></tr>
<tr><td>12</td><td>30 soruluk test</td><td>60 dakika süre tut</td></tr>
<tr><td>13</td><td>Yanlış analizi</td><td>Yanlışların konusuna dön, soruyu yeniden çöz</td></tr>
<tr><td>14</td><td>Hafif tekrar</td><td>Yalnız kuralları oku, erken yat</td></tr>
</table>

'''
c="<h2>Nasıl çalışmalı?</h2>"; assert y.count(c)==1; y=y.replace(c,acik+c)
c="Okulundaki kapsamı öğretmeninle de kontrol et.</p>"; assert y.count(c)==1
y=y.replace(c,'''Kesin dağılım MEB kılavuzuyla belli olacak.</p>
<h3>9. sınıf matematik 2. yazılısı ne zaman?</h3>
<p>6 Ocak 2027 Çarşamba günü, ülke genelinde ortak sınav olarak yapılacak.</p>
<h3>Sorular test mi, açık uçlu mu?</h3>
<p>Soru biçimi, sayısı ve süresi sınav kılavuzunda açıklanacak. Kılavuz çıkana kadar çözümlerini adım adım yazarak çalış; bu alışkanlık testte de işine yarar.</p>''')
y=y.rstrip()+f"\n\n{IS}\n<h2>Zorlandığın konuyu ayrıntılı çalış</h2>\n"+liste([("tyt-mutlak-deger","denklem ve eşitsizlikler için ek örnekler"),("tyt-basit-esitsizlikler","aralık yazma ve işaret kuralı"),("tyt-fonksiyonlar","tanım kümesi, görüntü kümesi ve grafik"),("tyt-aci-kenar-bagintilari","üçgen eşitsizliği ve büyük açı–büyük kenar"),("tyt-acilar","iç ve dış açı soruları")])
yaz(f,y,e)
json.dump({"kuru":True,"yazilar":kayit},open("blogger/ekler/liste.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(kayit),"yazı")
