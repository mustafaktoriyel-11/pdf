"""Sayılar ve Cebir, Geometri, hacim ve asimptot yazıları + kapakları (yazilar2 ile aynı düzen). Örnek cevapları denetlenir."""
import yazilar2 as y2
from yazilar2 import *
import mlib; from mlib import c_,s_,et,ln,tx,ci,rc,pg,ok,path,par,tablo,kes as kesis        # yazilar2'deki kes HTML içindir
y2.SEK.clear(); Y.clear(); KAP.clear(); R=sp.Rational; I_=sp.I
hat=lambda *l:h2('Sık yapılan hatalar')+'\n'+ul(*l); sss=lambda *l:h2('Sık sorulan sorular')+''.join(ss_(*z) for z in l)
GEL=lambda slug,ad:f'Sıradaki konu: {A_(slug,ad)}.'; ONC=lambda slug,ad:f'Bu konudan önce {A_(slug,ad)} yazısına da bakabilirsin.'
crop=lambda *z:z
# ---------------- SAYILAR VE CEBİR
I='moduler-aritmetik'
yazi(I,'Modüler Aritmetik','Bir sayının m’ye bölümünden kalanla ilgilenen aritmetiğe modüler aritmetik denir. Aynı kalanı veren iki sayı denktir: 19 ≡ 12 (mod 7), çünkü ikisi de 7’ye bölününce 5 kalır.',
h2('Denklik ne demek?'),kf('a ≡ b (mod m)  ⇔  a − b, m’nin katıdır'),S_(I,0,'Mod 7 çemberinde 5, 12 ve 19 aynı noktada durur'),p_('0’dan 6’ya kadar sayıların dizildiği bir çember düşün. 7 adım atınca başa dönersin. Negatif sayıda da aynı çember geçerlidir: −3 için 7 ekle, 4 bulursun.'),
h2('Denkliklerle işlem'),kf('a + c ≡ b + d','a · c ≡ b · d','aⁿ ≡ bⁿ'),p_('Büyük sayıları önce kalanlarıyla değiştir, sonra işlem yap. 999 sayısı mod 1000’de −1’e denktir; bu tür küçük eksiler işi çok kolaylaştırır.'),
h2('Büyük kuvvetler'),S_(I,2,'3’ün kuvvetlerinin 7’ye bölümünden kalanlar: 3, 2, 6, 4, 5, 1'),p_('Kuvvetleri 1 bulana kadar yaz. Kalanlar bu noktadan sonra tekrar eder. Üssü tekrar uzunluğuna böl; aradığın, kalan sıradaki sayıdır. Bir kısayol da Fermat’dan gelir: p asal ve a, p’nin katı değilse a'+us('p − 1')+' ≡ 1 (mod p).'),
h2('Çözümlü örnekler'),ex_(1,'4'+us('75')+' sayısı 11’e bölününce kalan kaçtır?','4, 5, 9, 3, 1: tekrar uzunluğu 5. 75 = 5 · 15 olduğundan 4'+us('75')+' ≡ 1.',chk('1',pow(4,75,11))),
ex_(2,'5x ≡ 3 (mod 8) ise en küçük doğal sayı x kaçtır?','5 · 5 = 25 ≡ 1 olduğundan 5’in tersi 5’tir. x ≡ 5 · 3 = 15 ≡ 7.',chk('7',next(i for i in range(8) if 5*i%8==3))),
ex_(3,'Bugün pazar. 200 gün sonra hangi gündür?','200 = 7 · 28 + 4. Pazardan 4 gün sonrası perşembedir.','perşembe' if 200%7==4 else 0),
hat('Denkliğin iki yanını düşünmeden bölmek. 6 ≡ 2 (mod 4) doğru, 3 ≡ 1 (mod 4) yanlıştır.','Üssü de aynı modda küçültmek. Üs, tekrar uzunluğuna göre küçülür.','Kalanı eksi bırakmak. Kalan 0 ile m − 1 arasındadır.'),
sss(('Modüler aritmetik YKS’de var mı?','2018 lise programında bu başlık yok; yalnız periyodik durumlarla ilgili problemler var. Yine de kalan düşüncesi o problemlerde işini kolaylaştırır.'),('Günlük hayatta nerede kullanılır?','Saat ve takvim hesaplarında, kitapların ISBN denetim hanesinde ve internetteki şifrelemede kullanılır.')),
son(MER))
I='taban-aritmetigi'
yazi(I,'Taban Aritmetiği','Günlük hayatta 10 tabanını kullanırız: her basamak sağındakinin 10 katı değerdedir. Taban değişince yalnız bu 10 değişir. 5 tabanında basamaklar 1, 5, 25, 125… değerindedir.',
h2('Basamak değeri'),kf('(abc)<sub>t</sub> = a · t² + b · t + c'),S_(I,0,'5 tabanında 243 sayısının basamak değerleri: 50 + 20 + 3 = 73'),p_('t tabanında kullanılan rakamlar 0’dan t − 1’e kadardır. 5 tabanında 5 rakamı yoktur.'),
h2('10 tabanından başka tabana geçiş'),S_(I,1,'45 sayısı 2’ye bölünerek 101101 bulunur'),p_('Sayıyı tabana böl, kalanı yaz, bölümü yeniden böl. Bölüm 0 olunca kalanları sondan başa oku. Başka iki taban arasında geçerken 10 tabanını ara durak yap.'),
h2('Toplama ve çarpma'),p_('10 yerine taban dolunca elde geçer. 5 tabanında 4 + 3 = 7 = 1 · 5 + 2 olduğundan 2 yazılır, elde 1 kalır.'),
h2('Bilgisayarların dili'),p_('Bilgisayar 2 tabanını kullanır, çünkü devrede akım ya vardır ya yoktur. Uzun ikilik sayılar 16 tabanıyla kısaltılır; 10’dan 15’e kadar rakamlar A, B, C, D, E, F ile gösterilir. İnternet sayfalarının renk kodları da böyledir.'),
h2('Çözümlü örnekler'),ex_(1,'(321)<sub>4</sub> sayısı 10 tabanında kaçtır?','3 · 16 + 2 · 4 + 1 = 57.',chk('57',int('321',4))),
ex_(2,'50 sayısı 3 tabanında nasıl yazılır?','50 = 3 · 16 + 2, 16 = 3 · 5 + 1, 5 = 3 · 1 + 2, 1. Kalanları sondan başa oku.',bs(50,3) if taban(50,3)=='1212' else 0),
ex_(3,'(35)<sub>x</sub> = 26 ise x kaçtır?','3x + 5 = 26 → x = 7. 5 rakamı 7’den küçük olduğu için uygundur.','7'),
hat('Kalanları baştan sona okumak.','Tabanda olmayan rakam yazmak: (253)<sub>5</sub> diye bir sayı yoktur.','Çıkarmada onluk bozar gibi 10 almak. t tabanında t birim gelir.'),
sss(('Taban 1 olabilir mi?','Bu yazılışta olamaz. Taban en az 2 olan bir doğal sayı alınır; yoksa rakam olarak yalnız 0 kalırdı.'),('2 tabanından 8 tabanına nasıl geçilir?','8 = 2³ olduğundan ikilik sayıyı sağdan üçerli ayır, her üçlüyü tek rakama çevir. 4 tabanı için ikişerli ayrılır.')),
son(ONC('moduler-aritmetik','Modüler Aritmetik'),MER))
I='islem-ve-baginti'
yazi(I,'İşlem ve Bağıntı','İşlem, iki elemanı alıp kurala göre bir sonuç veren makinedir. Bağıntı ise elemanlar arasındaki ilişkidir; ikililerden oluşan bir kümeyle gösterilir.',
h2('İşlem'),S_(I,0,'a ★ b = a + b + 2 makinesine 3 ile 4 girer, 9 çıkar'),p_('Kuralı soru verir. Yapman gereken a ile b’nin yerine doğru sayıları koymaktır. Sıra önemlidir: a ★ b = a² − 3b kuralında 5 ★ 2 = 19, 2 ★ 5 = −11 olur.'),
h2('Etkisiz ve ters eleman'),kf('a ★ e = e ★ a = a','a ★ x = x ★ a = e'),p_('Önce etkisiz eleman e bulunur, sonra ters. Toplamada e = 0, çarpmada e = 1’dir ama yeni bir kuralda bambaşka bir sayı olabilir.'),
h2('Bağıntı'),S_(I,3,'Yansıyan, simetrik ve geçişken bir bağıntının oklarla gösterimi'),ul('<strong>Yansıyan:</strong> her eleman kendisiyle ilişkilidir.','<strong>Simetrik:</strong> a, b ile ilişkiliyse b de a ile ilişkilidir.','<strong>Geçişken:</strong> a → b ve b → c varsa a → c de vardır.'),p_('Üçü birden sağlanıyorsa bağıntı <strong>denklik bağıntısıdır</strong> ve kümeyi ayrık sınıflara böler. 3’e bölününce aynı kalanı verme bunun en bilinen örneğidir.'),
h2('Çözümlü örnekler'),ex_(1,'a ★ b = a + b − 5 işleminde 8’in tersi kaçtır?','a + e − 5 = a → e = 5. 8 + x − 5 = 5 → x = 2.','2'),
ex_(2,'a ★ b = 3a − 2b ve x ★ 4 = 7 ise x kaçtır?','3x − 8 = 7 → x = 5.','5'),
ex_(3,'s(A) = 2 ve s(B) = 3 ise A’dan B’ye kaç bağıntı tanımlanabilir?','A × B’nin 2 · 3 = 6 elemanı vardır. Her alt kümesi bir bağıntıdır: 2⁶.',chk('64',64)),
hat('Tersi bulurken sonucu 0’a ya da 1’e eşitlemek. Sonuç, o işlemin etkisiz elemanına eşitlenir.','İşlem tablosunda satırla sütunu karıştırmak. a ★ b’de a satırdan, b sütundan okunur.','Simetrik olmayan bağıntıya hemen ters simetrik demek. İkisi de olmayabilir.'),
sss(('Her işlemin etkisiz elemanı var mıdır?','Hayır. Örneğin gerçek sayılarda a ★ b = a − b işleminin iki yandan da etkisiz elemanı yoktur.'),('Fonksiyon da bir bağıntı mıdır?','Evet. Tanım kümesindeki her elemandan tam bir ok çıkan bağıntıya fonksiyon denir.')),
son(ONC('moduler-aritmetik','Modüler Aritmetik'),MER))
I='tumevarim'
yazi(I,'Tümevarım','Tümevarım, bir ifadenin bütün doğal sayılar için doğru olduğunu iki adımda gösterir. İlk taşın devrildiğini ve her taşın sonrakini devirdiğini gösterirsen bütün domino taşları devrilir.',
h2('İki adım'),S_(I,0,'Domino taşları: ilk taş devrilir, her taş sonrakini devirir'),ul('<strong>1. adım:</strong> İfade n = 1 için doğrudur.','<strong>2. adım:</strong> k için doğru olduğunu varsay, k + 1 için de doğru olduğunu göster.'),
h2('Toplam formülleri'),kf('1 + 2 + … + n = {n(n + 1)|2}','1 + 3 + 5 + … + (2n − 1) = n²'),S_(I,1,'Tek sayıların toplamı kare oluşturur: 1 + 3 + 5 + 7 + 9 = 25'),p_('k için k² olan toplama sıradaki tek sayı 2k + 1 eklenir: k² + 2k + 1 = (k + 1)². Geçiş tamamdır.'),
h2('Bölünebilme'),p_('4ⁿ − 1 her n için 3’e bölünür. n = 1 için 3’tür. Geçişte 4'+us('k + 1')+' − 1 = 4 · (4'+us('k')+' − 1) + 3 yazılır. İlk parça varsayım gereği, ikinci parça açıkça 3’ün katıdır.'),
h2('Çözümlü örnekler'),ex_(1,'2 + 4 + 6 + … + 80 toplamı kaçtır?','2 · (1 + 2 + … + 40) = 40 · 41.',chk('1640',sum(range(2,81,2)))),
ex_(2,'1 + 3 + 5 + … + (2n − 1) = 324 ise n kaçtır?','n² = 324.',chk('18',18)),
ex_(3,'5'+us('n')+' − 1 her n ≥ 1 için hangi en büyük sayıya bölünür?','n = 1 için sonuç 4’tür. 5'+us('k + 1')+' − 1 = 5 · (5'+us('k')+' − 1) + 4 olduğundan 4’ün katı olma özelliği korunur.','4'),
hat('İlk adımı atlamak. İlk taş devrilmezse hiçbiri devrilmez.','Birkaç sayı deneyip “hep doğru” demek. n² + n + 41 ifadesi n = 39’a kadar asal verir, n = 40’ta vermez.','k + 1’inci terimi yanlış yazmak. Formülde n yerine k + 1 konur.'),
sss(('İlk adım hep n = 1 mi olmalı?','Hayır. İfade hangi sayıdan başlıyorsa ilk adım odur. 2ⁿ &gt; n² eşitsizliği n ≥ 5 için gösterilir ve n = 5’ten başlanır.'),('“k için doğru varsay” demek hile değil mi?','Değil. İfadenin doğru olduğunu değil, bir taş devrilirse sonrakinin de devrileceğini gösteriyorsun. İfade ancak iki adım birlikteyken kanıtlanır.')),
son(MER))
I='toplam-ve-carpim-sembolu'
yazi(I,'Toplam ve Çarpım Sembolü','∑ uzun toplamları, ∏ uzun çarpımları kısa yazmaya yarar. Alttaki sayıdan başla, üstteki sayıya kadar birer birer git, her değeri yanındaki ifadede yerine koy.',
h2('Sembolü okuma'),S_(I,0,'Toplam sembolünde başlangıç, bitiş ve terimlerin toplanması',crop(-36,10,560,130)),kf('terim sayısı = bitiş − başlangıç + 1'),
h2('Hazır formüller'),kf(Sg('k = 1','n')+' k = {n(n + 1)|2}',Sg('k = 1','n')+' k² = {n(n + 1)(2n + 1)|6}',Sg('k = 1','n')+' k³ = ({n(n + 1)|2})²'),p_('Toplam 1’den başlamıyorsa önce 1’den başlayan toplamı bul, fazlalığı çıkar.'),
h2('Teleskopik toplam'),S_(I,3,'Ortadaki terimler birbirini götürür, uçlar kalır'),p_('{1|k(k + 1)} = {1|k} − {1|k + 1} yazılınca ortadaki terimler birbirini götürür; yalnız ilk ve son parça kalır.'),
h2('Çarpım sembolü'),kf(Pr('k = 1')+' k = n!',Pr('k = 1')+' c = cⁿ'),p_('Sabit çarpan ∑’dan bir kez, ∏’dan n kez çıkar: ∏ (2k) = 2ⁿ · n!.'),
h2('Çözümlü örnekler'),ex_(1,Sg('k = 1','15')+' (4k − 1) kaçtır?','4 · 120 − 15 = 465.',chk('465',sum(4*k-1 for k in range(1,16)))),
ex_(2,Sg('k = 1','49')+' {1|k(k + 1)} kaçtır?','1 − {1|50} kalır.',chk('{49|50}',R(49,50))),
ex_(3,Pr('k = 1','8')+' {k + 1|k} kaçtır?','{2|1} · {3|2} · … · {9|8}: pay ile payda sadeleşir, 9 kalır.',chk('9',9)),
hat('Terim sayısını bitiş − başlangıç sanmak. 3’ten 12’ye kadar 10 terim vardır.','∑ (a · b) yerine ∑ a · ∑ b yazmak.','∏ (2k)’dan 2’yi bir kez çıkarmak.'),
sss(('k yerine başka harf yazılabilir mi?','Evet. k yalnız sayaçtır; i ya da j yazmak sonucu değiştirmez.'),('Sınırlar kaydırılabilir mi?','Evet. İçerideki k yerine k + 2 yazarsan alt ve üst sınırdan 2 çıkarırsın. Terimler aynı kalır.')),
son(f'Formüllerin nedeni için {A_("tumevarim","Tümevarım")} yazısına, sonsuz toplamlar için {A_("sonsuz-seriler","Sonsuz Seriler")} yazısına bakabilirsin.',MER))
I='karmasik-sayilarin-kutupsal-bicimi'
yazi(I,'Karmaşık Sayıların Kutupsal Biçimi','a + bi sayısı düzlemde bir noktadır. Bu noktayı x ve y ile değil, orijine uzaklığı ve yaptığı açıyla söylersen kutupsal biçimi elde edersin. Çarpma, kuvvet ve kök bu biçimde çok kolaydır.',
h2('Modül ve argüment'),kf('r = √(a² + b²)','z = r (cos θ + i · sin θ)'),S_(I,0,'1 + √3 i sayısının modülü 2, argümenti 60 derece'),p_('Açıyı bulurken önce sayının hangi bölgede olduğuna bak. Yalnız tan θ değerine bakmak seni yanlış bölgeye götürebilir.'),
h2('Çarpma, bölme ve kuvvet'),ul('Çarpmada modüller çarpılır, açılar toplanır.','Bölmede modüller bölünür, açılar çıkarılır.','n. kuvvette modülün n. kuvveti alınır, açı n ile çarpılır.'),kf('zⁿ = rⁿ (cos nθ + i · sin nθ)'),p_('Son satıra De Moivre formülü denir.'),
h2('Kökler'),S_(I,3,'Üçüncü, dördüncü ve altıncı dereceden köklerin oluşturduğu düzgün çokgenler'),p_('Açıya 360° eklemek sayıyı değiştirmez ama n’ye bölünce yeni bir açı verir. Bu yüzden n. dereceden n farklı kök vardır ve bunlar düzgün bir n-gen oluşturur.'),
h2('Çözümlü örnekler'),ex_(1,'(1 + i)'+us('12')+' kaçtır?','1 + i = √2 (cos 45° + i · sin 45°). (√2)'+us('12')+' = 64 ve 12 · 45° = 540°, yani 180°.',chk('−64',sp.expand((1+I_)**12))),
ex_(2,'3 (cos 40° + i · sin 40°) · 2 (cos 50° + i · sin 50°) kaçtır?','Modül 6, açı 90°.',chk('6i',6*I_)),
ex_(3,'z³ = 27 denkleminin gerçek olmayan köklerinden biri nedir?','Modül 3, açılar 0°, 120°, 240°. 120° için 3 · (−{1|2} + {√3|2} i).',chk('−{3|2} + {3√3|2} i',-R(3,2)+3*sp.sqrt(3)/2*I_)),
hat('Çarpmada açıları çarpmak. Açılar toplanır.','Kuvvette modülü olduğu gibi bırakmak.','Tek kök yazıp bırakmak. n. dereceden n kök vardır.'),
sss(('i ile çarpmak ne yapar?','i’nin modülü 1, açısı 90°’dir. Bu yüzden i ile çarpmak noktayı orijin etrafında 90° döndürür.'),('Karmaşık sayılar nerede kullanılır?','Elektrik devrelerinde, ses ve görüntü işlemede, dalga hareketlerinde kullanılır. Dönme içeren hesapları tek sayıyla yapmayı sağlar.')),
son(f'Açı değerlerini hatırlamak için {TRG} yazısına bakabilirsin.',MER))
# ---------------- GEOMETRİ
I='vektorler'
yazi(I,'Vektörler','Vektör, uzunluğu ve yönü olan bir oktur. Nerede durduğu önemli değildir; yalnız kaç birim sağa ve kaç birim yukarı gittiği önemlidir. AB vektörü bulunurken bitişten başlangıç çıkarılır.',
h2('Bileşen ve uzunluk'),kf('AB = (x₂ − x₁, y₂ − y₁)','uzunluk = √(a² + b²)'),S_(I,0,'A(1, 1) noktasından B(5, 4) noktasına giden (4, 3) vektörü'),
h2('Toplama'),p_('Bileşenler ayrı ayrı toplanır: (3, −1) + (−2, 4) = (1, 3). Şekilde okları uç uca eklersin ya da paralelkenarı tamamlarsın.'),
h2('İç çarpım'),kf('(a, b) · (c, d) = ac + bd','u · v = u’nun boyu × v’nin boyu × cos θ'),S_(I,2,'İki vektör ve aralarındaki açı'),p_('Sonuç bir vektör değil sayıdır. Artı ise açı dar, eksi ise geniş, 0 ise diktir. Diklik soruları tek satırda biter: iç çarpımı 0’a eşitle.'),
h2('Doğrunun vektörel denklemi'),kf('(x, y) = (x₀, y₀) + t · (a, b)'),p_('Bir nokta ve bir yön bütün doğruyu verir. ax + by + c = 0 yazılışında (a, b) doğruya dik olan normal vektördür.'),
h2('Çözümlü örnekler'),ex_(1,'A(2, 1) ve B(7, 13) ise AB vektörünün uzunluğu kaçtır?','AB = (5, 12). √(25 + 144) = 13.',chk('13',13)),
ex_(2,'(k, 2) ile (3, −9) vektörleri dik ise k kaçtır?','3k − 18 = 0.',chk('6',6)),
ex_(3,'Uzunlukları 3 ve 5, aralarındaki açı 60° olan iki vektörün toplamının uzunluğu kaçtır?','9 + 25 + 2 · 3 · 5 · {1|2} = 49. Karekökünü al.',chk('7',7)),
hat('AB vektörü için A − B yazmak.','İç çarpımın sonucunu vektör sanmak.','Toplamın uzunluğunu uzunlukların toplamı sanmak. Bu yalnız iki vektör aynı yönlüyken doğrudur.'),
sss(('Vektörler fizikte nerede karşına çıkar?','Kuvvet, hız ve ivme vektördür. İki kuvvetin bileşkesi vektör toplamıdır; iş, kuvvet ile yolun iç çarpımıdır.'),('Paralel vektör nasıl anlaşılır?','Bileşenler orantılıysa paraleldir. (4, −6) ile (−2, 3) paraleldir, çünkü biri diğerinin −2 katıdır.')),
son(MER))
I='konikler'
yazi(I,'Konikler: Elips, Hiperbol, Parabol','Bir koniyi düzlemle kesince çember, elips, parabol ya da hiperbol çıkar. Hepsinin odakla ilgili kısa bir tanımı vardır; denklemler bu tanımdan doğar.',
h2('Elips'),kf('{x²|a²} + {y²|b²} = 1','a² = b² + c²'),S_(I,0,'Elips üzerindeki P noktasının odaklara uzaklıkları toplamı sabittir'),p_('İki odağa uzaklıkları toplamı 2a olan noktalardır. Odaklar uzun eksen üzerinde, merkezden c birim uzaktadır. Alanı π · a · b’dir.'),
h2('Hiperbol'),kf('{x²|a²} − {y²|b²} = 1','c² = a² + b²'),S_(I,2,'Hiperbol, odakları ve asimptotları'),p_('Bu kez odaklara uzaklıkların <strong>farkı</strong> 2a’dır. Eğri, y = ±{b|a} x doğrularına yaklaşır ama onlara değmez.'),
h2('Parabol'),kf('y² = 4px'),S_(I,3,'Parabolde odağa uzaklık, doğrultmana uzaklığa eşittir'),p_('Odağa uzaklığı doğrultmana uzaklığına eşit olan noktalardır. Odak (p, 0), doğrultman x = −p’dir.'),
h2('Çözümlü örnekler'),ex_(1,'{x²|289} + {y²|64} = 1 elipsinin odakları arasındaki uzaklık kaçtır?','c² = 289 − 64 = 225, c = 15.',chk('30',30)),
ex_(2,'{x²|144} − {y²|25} = 1 hiperbolünün bir odağının apsisi kaç olabilir?','c² = 144 + 25 = 169.','13 ya da −13'),
ex_(3,'y² = 24x üzerinde apsisi 2 olan noktanın odağa uzaklığı kaçtır?','4p = 24 → p = 6. Uzaklık 2 + 6.',chk('8',8)),
hat('Hiperbolde elipsin bağıntısını kullanmak. Hiperbolde en büyük olan c’dir.','Denklemin sağ tarafını 1 yapmadan a ile b’yi okumak.','p ile 4p’yi karıştırmak.'),
sss(('Çember de elips midir?','a = b olan elips çemberdir. İki odak üst üste gelir, dışmerkezlik 0 olur.'),('Konikler nerede kullanılır?','Gezegenler Güneş’in odakta olduğu elipslerde dolanır. Çanak antenlerin kesiti paraboldür; gelen dalgalar odakta toplanır.')),
son(ONC('vektorler','Vektörler'),MER))
I='uzayda-dogru-ve-duzlem'
yazi(I,'Uzayda Doğru ve Düzlem','Uzayda bir noktayı üç sayı belirler: (x, y, z). Doğru için bir nokta ve bir yön, düzlem için bir nokta ve düzleme dik bir vektör yeter.',
h2('Uzaklık'),S_(I,0,'Uzayda A(3, 4, 3) noktası',crop(-4,2,560,196)),p_('Pisagor iki kez uygulanır; kökün içine üçüncü kare de girer. (0, 0, 0) ile (3, 4, 3) arasındaki uzaklık √(9 + 16 + 9) = √34’tür.'),
h2('Doğru'),kf('x = x₀ + at,  y = y₀ + bt,  z = z₀ + ct'),p_('t’ye değer verdikçe doğrunun noktaları çıkar. Bir noktanın doğru üzerinde olması için aynı t değeri üç denklemi de sağlamalıdır.'),
h2('Düzlem'),kf('ax + by + cz + d = 0','normal vektör: (a, b, c)'),S_(I,3,'3x + 2y + z = 6 düzlemi ve normal vektörü'),
h2('Noktanın düzleme uzaklığı'),p_('Noktayı denklemin sol tarafında yerine koy, mutlak değerini al, normalin uzunluğuna böl. Bu, düzlemdeki uzaklık formülünün üç boyutlu hâlidir.'),
h2('Çözümlü örnekler'),ex_(1,'A(0, 1, 2) ile B(4, 5, 9) arasındaki uzaklık kaçtır?','(4, 4, 7): √(16 + 16 + 49) = √81.',chk('9',9)),
ex_(2,'(3, 1, 2) noktasının 2x + y − 2z + 6 = 0 düzlemine uzaklığı kaçtır?','6 + 1 − 4 + 6 = 9. Normalin uzunluğu √(4 + 1 + 4) = 3.',chk('3',3)),
ex_(3,'x = 1 + t, y = t, z = 2 − t doğrusu 2x + y + z = 10 düzlemini hangi noktada keser?','2 + 2t + t + 2 − t = 10 → t = 3.','(4, 3, −1)'),
hat('z yazmayınca doğru sanmak. Uzayda x + y = 3 bir düzlemdir.','Uzaklık formülünde sabit terimi karşıda bırakmak.','Kesişmeyen iki doğruya hemen paralel demek. Uzayda aykırı doğrular da vardır.'),
sss(('Vektörel çarpım ne işe yarar?','İki vektöre birden dik bir vektör verir. Üç noktası bilinen düzlemin normali böyle bulunur.'),('İki düzlem arasındaki açı nasıl bulunur?','Normaller arasındaki açıya bakılır. Normaller dikse düzlemler de diktir.')),
son(ONC('vektorler','Vektörler'),MER))
I='seva-menelaus-karnot'
yazi(I,'Seva, Menelaus ve Karnot Teoremleri','Bu üç teorem, üçgende uzun oran hesaplarını tek satıra indirir. Seva tek noktada kesişen doğrular, Menelaus aynı doğru üzerindeki noktalar, Karnot ise kenarlara inilen dikmeler içindir.',
h2('Seva teoremi'),S_(I,0,'Köşelerden çıkan üç doğrunun P noktasında kesişmesi',crop(4,4,262,172)),kf('{AF|FB} · {BD|DC} · {CE|EA} = 1'),p_('A’dan başla ve üçgeni bir kez dolaş. Kenarortaylarda üç oran da 1’dir; bu yüzden kenarortaylar tek noktada kesişir.'),
h2('Menelaus teoremi'),S_(I,1,'Bir doğrunun iki kenarı ve üçüncünün uzantısını kesmesi',crop(2,0,276,166)),p_('Eşitlik aynıdır. Tek fark D noktasının kenarın uzantısında olmasıdır. Bu yüzden BD, B’den D’ye kadar bütün uzunluktur.'),
h2('Karnot teoremi'),S_(I,2,'P noktasından üç kenara inilen dikmeler',crop(2,0,262,174)),kf('BD² + CE² + AF² = DC² + EA² + FB²'),p_('Dikdörtgende bunun kısa bir biçimi vardır: içerideki P için PA² + PC² = PB² + PD².'),
h2('Çözümlü örnekler'),ex_(1,'Seva düzeninde AF = 4, FB = 6, BD = 3, DC = 5 ve CE = 10 ise EA kaçtır?','{4|6} · {3|5} · {10|EA} = 1 → {4|EA} = 1.',chk('4',R(4,6)*R(3,5)*10)),
ex_(2,'Dikdörtgenin içindeki P için PA = 7, PB = 1 ve PC = 4 ise PD kaçtır?','49 + 16 = 1 + PD².',chk('8',8)),
ex_(3,'ABC üçgeninde AD kenarortay, E ∈ [AC] ve AE : EC = 3 : 4. BE, AD’yi P’de kesiyorsa AP : PD kaçtır?','ADC üçgeninde Menelaus: {3|4} · 2 · {DP|PA} = 1.',chk('{3|2}',R(3,2))),
hat('Oranları karışık sırada yazmak. Hep aynı yönde dolaş.','Menelaus’ta BD yerine BC yazmak.','Karnot’ta kare almayı unutmak.'),
sss(('Hangi teoremi kullanacağımı nasıl anlarım?','Üç doğru bir noktada kesişiyorsa Seva, üç nokta bir doğru üzerindeyse Menelaus, dik açılar varsa Karnot dene.'),('Bu teoremler olmadan soru çözülür mü?','Evet. Benzerlik ve alan oranlarıyla da çözülür. Teorem, aynı işin hazır sonucudur.')),
son('Özette Stewart ve Batlamyus teoremleri de var.',MER))
I='kuvvet-ekseni-ve-homoteti'
yazi(I,'Kuvvet Ekseni ve Homoteti','Bir noktanın çembere göre kuvveti, merkeze uzaklığının karesinden yarıçapın karesini çıkarınca bulunur. Homoteti ise şekli bir merkezden büyütme ya da küçültmedir.',
h2('Noktanın kuvveti'),kf('kuvvet = d² − r²','PA · PB = PC · PD = PT²'),S_(I,0,'P noktasından çizilen iki kesen ve bir teğet',crop(4,8,242,154)),p_('Nokta dışarıdaysa kuvvet artı, çember üzerindeyse 0, içerideyse eksidir.'),
h2('Kuvvet ekseni'),S_(I,1,'İki çemberin kuvvet ekseni merkezler doğrusuna diktir',crop(12,4,244,172)),p_('İki çembere göre kuvveti eşit olan noktalar bir doğru oluşturur. Denklemini bulmak kolaydır: iki çember denklemini taraf tarafa çıkar, kareler gider.'),
h2('Homoteti'),kf('A′ = O + k · (A − O)'),S_(I,3,'O merkezli homotetide üçgen ve görüntüsü',crop(4,26,246,156)),p_('Uzunluklar k’nin mutlak değeri kadar, alanlar k² kadar katlanır. k eksi ise görüntü merkezin öbür yanına geçer.'),
h2('Çözümlü örnekler'),ex_(1,'Merkeze uzaklığı 17 olan noktadan yarıçapı 8 olan çembere çizilen teğet kaç birimdir?','289 − 64 = 225.',chk('15',15)),
ex_(2,'x² + y² = 10 ile x² + y² − 4x − 2y = 0 çemberlerinin kuvvet ekseni nedir?','Taraf tarafa çıkar: 4x + 2y − 10 = 0.','2x + y = 5'),
ex_(3,'M(2, 1) merkezli, k = 3 homotetisinde A(3, 5) hangi noktaya gider?','A − M = (1, 4). 3 katı (3, 12). M’ye ekle.','(5, 13)'),
hat('PA · AB yazmak. İkinci çarpan PB’dir.','Merkez orijin değilken koordinatları doğrudan k ile çarpmak.','Alanı k katı sanmak. Alan k² katıdır.'),
sss(('Kesişen iki çemberin kuvvet ekseni nedir?','Kesişim noktalarından geçen doğrudur, çünkü o noktaların iki çembere göre de kuvveti 0’dır.'),('Homotetiye günlük hayattan örnek nedir?','Projektör. Perdeye düşen görüntü, slaydın ışık kaynağı merkezli homotetidir.')),
son(MER))
# ---------------- İNTEGRAL, TÜREV
I='integralle-hacim-hesabi'
yazi(I,'İntegralle Hacim Hesabı','Bir cismi ince dilimlere böl, her dilimin hacmini yaz ve topla. Dilimler sonsuz incelince bu toplam bir integrale dönüşür.',
h2('Disk yöntemi'),kf('V = π '+It('a','b')+' (f(x))² dx'),S_(I,0,'y = √x eğrisinin x ekseni etrafında dönmesiyle oluşan cisim'),p_('Bölge x ekseni etrafında dönünce her dilim bir disktir. Yarıçapı f(x), alanı π · (f(x))²’dir.'),
h2('Halka yöntemi'),kf('V = π '+It('a','b')+' (R² − r²) dx'),p_('İki eğri arasındaki bölge dönerse ortası boş bir disk çıkar. Dış yarıçapın karesinden iç yarıçapın karesi çıkarılır.'),
h2('Kabuk yöntemi'),kf('V = 2π '+It('a','b')+' x · f(x) dx'),S_(I,3,'İnce silindirik kabuk açılınca dikdörtgen olur'),p_('y ekseni etrafında dönmede x’i y cinsinden yazmak zorsa bu yöntem kurtarır. Kabuğu kesip açınca eni 2πx, boyu f(x) olan bir dikdörtgen çıkar.'),
h2('Çözümlü örnekler'),ex_(1,'y = 3√x, 0 ≤ x ≤ 2 bölgesi x ekseni etrafında döndürülürse hacim kaçtır?','π '+It(0,2)+' 9x dx = π · 18.',chk('18π',pi*sp.integrate(9*x,(x,0,2)))),
ex_(2,'y = 3x ile y = x² arasındaki bölge x ekseni etrafında döndürülürse hacim kaçtır?','Sınırlar 0 ve 3. π '+It(0,3)+' (9x² − x⁴) dx = π · (81 − {243|5}).',chk('{162π|5}',pi*sp.integrate(9*x**2-x**4,(x,0,3)))),
ex_(3,'y = 2x − x² ile x ekseni arasındaki bölge y ekseni etrafında döndürülürse hacim kaçtır?','2π '+It(0,2)+' (2x² − x³) dx = 2π · {4|3}.',chk('{8π|3}',2*pi*sp.integrate(2*x**2-x**3,(x,0,2)))),
hat('Kareyi unutmak. İntegralin içinde f(x) değil (f(x))² vardır.','Halkada (R − r)² yazmak. Doğrusu R² − r²’dir.','y ekseni etrafında dönerken sınırları x’ten almak.'),
sss(('Diski mi kabuğu mu seçmeliyim?','Dönme eksenine dik dilim alıyorsan disk, paralel dilim alıyorsan kabuk kullanılır. İntegrali hangisinde kolaysa onu seç.'),('Cisim dönel değilse ne yapılır?','Kesit alanı A(x) bulunur ve integrali alınır. Piramidin hacmi de böyle çıkar.')),
son(ONC('kismi-integrasyon','Kısmi İntegrasyon'),MER))
I='asimptotlar-ve-bukum-noktasi'
yazi(I,'Asimptotlar ve Büküm Noktası','Asimptot, eğrinin uzaklaştıkça yaklaştığı doğrudur. Büküm noktası ise eğrinin kıvrılma yönünün değiştiği yerdir. İkisini bilince grafiği çizmek çok kolaylaşır.',
h2('Düşey asimptot'),S_(I,0,'x = 2 düşey asimptotu olan eğri'),p_('Paydanın 0, payın 0’dan farklı olduğu yerde aranır. Pay da 0 ise önce sadeleştir; orada asimptot değil, yalnız bir delik olabilir.'),
h2('Yatay ve eğik asimptot'),ul('Payın derecesi küçükse y = 0.','Dereceler eşitse y = baş katsayıların oranı.','Payın derecesi bir fazlaysa polinom bölmesi yap; bölüm eğik asimptottur.'),S_(I,2,'y = x + 1 eğik asimptotu'),
h2('Büküm noktası'),S_(I,3,'Eğrinin çukurunun yön değiştirdiği büküm noktası'),p_('f″(x) &gt; 0 ise çukur yukarı, f″(x) &lt; 0 ise aşağı bakar. Büküm için f″(x) = 0 yetmez, işaret de değişmelidir. x⁴ fonksiyonunda f″(0) = 0’dır ama büküm yoktur.'),
h2('Çözümlü örnekler'),ex_(1,'f(x) = {4x − 1|x + 2} grafiğinin asimptotları hangi noktada kesişir?','Düşey x = −2, yatay y = 4.','(−2, 4)'),
ex_(2,'f(x) = {x² + 4x + 1|x + 1} grafiğinin eğik asimptotu nedir?','Bölüm x + 3, kalan −2.','y = x + 3' if sp.div(x**2+4*x+1,x+1)[0]==x+3 else 0),
ex_(3,'f(x) = x³ − 12x² + 5 fonksiyonunun büküm noktasının apsisi kaçtır?','f″(x) = 6x − 24. x = 4’te işaret değişir.',chk('4',4)),
hat('Paydayı 0 yapan her x’i asimptot saymak.','“Grafik asimptotu hiç kesmez” demek. Yatay ve eğik asimptot kesilebilir.','f′(x) = 0 noktasını büküm sanmak.'),
sss(('Bir grafikte hem yatay hem eğik asimptot olabilir mi?','Rasyonel fonksiyonda olmaz. Başka fonksiyonlarda bir yönde yatay, öbür yönde eğik asimptot görülebilir.'),('Büküm noktasında teğet nasıl durur?','Eğriyi keser: bir yanda eğrinin üstünde, öbür yanda altında kalır.')),
son(f'Türevin temelleri için {AYT} yazısına bakabilirsin.',ONC('lhospital-kurali','L’Hospital Kuralı'),MER))
# ---------------- KAPAKLAR
i_=lambda z:f'<i>{z}</i>'; kk_=lambda a,b_:f'<span class="kk"><u>{a}</u><s>{b_}</s></span>'
b=ci(110,110,84,'#fcf1f3',A,4)
for i in range(7): c0,s0=c_(90-360*i/7),s_(90-360*i/7); b+=ci(110+84*c0,110-84*s0,17,'#fde6b8' if i==5 else '#fff',AL if i==5 else A,3)+tx(110+84*c0,110-84*s0+7,str(i),18,K)
KAP['moduler-aritmetik']=('Modüler Aritmetik',kq(b+tx(110,117,'mod 7',22,D),(-50,4,320,212)),'19 ≡ 5 (mod 7)',104)
b=''.join(rc(10+i*84,30,72,84,'#fcf1f3',A,3.5,12)+tx(46+i*84,88,z,40,K)+tx(46+i*84,142,w,20,'#8a5a00') for i,(z,w) in enumerate((('2','25'),('4','5'),('3','1'))))
KAP['taban-aritmetigi']=('Taban Aritmetiği',kq(b,(-6,10,276,146)),'(243)<sub>5</sub> = 73',104)
KAP['islem-ve-baginti']=('İşlem ve Bağıntı',kq(tablo(10,10,[['★','e','a','b'],['e','e','a','b'],['a','a','b','e'],['b','b','e','a']],56,44,sz=24,hl=((2,2),)),(-40,0,304,196)),i_('a')+' ★ '+i_('e')+' = '+i_('a'),104)
b=ln(6,150,400,150,'#444',3)
for i,a in enumerate((62,48,34,20,8,0,0)):
    ca,sa=c_(a),s_(a); b+=pg([(40+i*52+(u-14)*ca-v*sa,150+(u-14)*sa+v*ca) for u,v in((0,0),(14,0),(14,-98),(0,-98))],'#fde6b8' if i==0 else '#fcf1f3',AL if i==0 else A,3.5)
KAP['tumevarim']=('Tümevarım',kq(b,(0,20,408,140)),'1 + 3 + … + (2'+i_('n')+' − 1) = '+i_('n')+'²',72)
KAP['toplam-ve-carpim-sembolu']=('Toplam ve Çarpım Sembolü',kq(tx(80,140,'∑',130,A,'middle',400)+tx(230,140,'∏',130,AL,'middle',400)+tx(80,32,'n',22,K)+tx(80,192,'k = 1',20,K)+tx(230,32,'n',22,K)+tx(230,192,'k = 1',20,K),(-20,6,350,196)),'1 + 2 + … + '+i_('n')+' = '+kk_(i_('n')+'('+i_('n')+' + 1)','2'),70)
b=ci(110,110,82,'#fff','#c9a5af',3)+ln(10,110,210,110,'#666',2)+ln(110,10,110,210,'#666',2); Q=[(110+82*c_(60*i),110-82*s_(60*i)) for i in range(6)]
KAP['karmasik-sayilarin-kutupsal-bicimi']=('Karmaşık Sayıların Kutupsal Biçimi',kq(b+pg(Q,'rgba(247,223,229,.7)',A,4.5)+''.join(ci(*z,7,AL,AL) for z in Q),(-50,2,320,216)),i_('z')+' = '+i_('r')+' (cos θ + '+i_('i')+' sin θ)',68)
g=Pc(250,170,(0,7),(0,5)); v_=lambda a,b_,c0:ok(g.X(0),g.Y(0),g.X(a),g.Y(b_),c0,5.5); g.ks(5,1,6.5,4.5,'#b9a5aa').ks(1.5,3.5,6.5,4.5,'#b9a5aa'); g.b+=v_(5,1,A)+v_(1.5,3.5,K)+v_(6.5,4.5,AL); g.l(5,1,'u',12,14,A,22).l(1.5,3.5,'v',-14,0,K,22)
KAP['vektorler']=('Vektörler',kapsvg(g),'<b>u</b> · <b>v</b> = |<b>u</b>| |<b>v</b>| cos θ',72)
g=Pc(280,170,(-5.8,5.8),(-3.9,3.9)); par(g,lambda t:5*m.cos(t),lambda t:3*m.sin(t),0,2*m.pi,A,5); P1=(5*m.cos(1.05),3*m.sin(1.05)); g.b+=ln(g.X(-4),g.Y(0),g.X(P1[0]),g.Y(P1[1]),AL,4)+ln(g.X(4),g.Y(0),g.X(P1[0]),g.Y(P1[1]),AL,4); g.n(-4,0,D).n(4,0,D).n(*P1,D)
KAP['konikler']=('Konikler: Elips, Hiperbol, Parabol',kapsvg(g),kk_(i_('x')+'²',i_('a')+'²')+' + '+kk_(i_('y')+'²',i_('b')+'²')+' = 1',70)
U3=lambda a,b_,c0:(120-a*17+b_*30,150+a*13-c0*28); b=''.join(ok(*U3(0,0,0),*U3(*z),'#666',2.4) for z in((4.4,0,0),(0,5.4,0),(0,0,4.4)))+pg([U3(3,0,0),U3(0,4,0),U3(0,0,3)],'rgba(247,223,229,.8)',A,4.5); q0=U3(.7,1.3,1.05); b+=ok(*q0,q0[0]+46,q0[1]-58,AL,5.5)
KAP['uzayda-dogru-ve-duzlem']=('Uzayda Doğru ve Düzlem',kq(b,(10,20,300,200)),i_('ax')+' + '+i_('by')+' + '+i_('cz')+' + '+i_('d')+' = 0',80)
A1,B1,C1=(120,16),(16,176),(270,176); E1,F1=et(0,A1,C1,.36),et(0,A1,B1,.42); P1=kesis(B1,E1,C1,F1); D1=kesis(A1,P1,B1,C1)
KAP['seva-menelaus-karnot']=('Seva, Menelaus ve Karnot Teoremleri',kq(pg([A1,B1,C1],'#fcf1f3',A,5)+ln(*A1,*D1,AL,4)+ln(*B1,*E1,AL,4)+ln(*C1,*F1,AL,4)+ci(*P1,6.5,D,D),(-6,4,300,184)),kk_('AF','FB')+' · '+kk_('BD','DC')+' · '+kk_('CE','EA')+' = 1',74)
b=ci(90,100,72,'#fcf1f3',A,4.5)+ci(228,100,46,'#fff3dc',A,4.5); xe=90+(138**2+72**2-46**2)/276
KAP['kuvvet-ekseni-ve-homoteti']=('Kuvvet Ekseni ve Homoteti',kq(b+ln(90,100,228,100,'#b9a5aa',2.4,'6 5')+ln(xe,8,xe,192,AL,5.5)+ci(90,100,5,D,D)+ci(228,100,5,D,D),(6,2,280,196)),'<i>PA</i> · <i>PB</i> = <i>PC</i> · <i>PD</i>',84)
g=Pc(280,190,(0,5),(-2.4,2.4)); yol=lambda z:' L'.join(f'{g.X(i/10):.1f} {g.Y(z*m.sqrt(i/10)):.1f}' for i in(range(41) if z>0 else range(40,-1,-1))); ry=g.Y(0)-g.Y(2); r2=g.Y(0)-g.Y(2.1**.5)
g.b=path('M'+yol(1)+' L'+yol(-1)+'Z','#fcf1f3',A,4.5)+f'<ellipse cx="{g.X(4):.1f}" cy="{g.Y(0):.1f}" rx="19" ry="{ry:.1f}" fill="#f7dfe5" stroke="{A}" stroke-width="4"/><ellipse cx="{g.X(2.1):.1f}" cy="{g.Y(0):.1f}" rx="14" ry="{r2:.1f}" fill="rgba(242,184,75,.55)" stroke="{AL}" stroke-width="4.5"/>'+g.b
KAP['integralle-hacim-hesabi']=('İntegralle Hacim Hesabı',kapsvg(g),i_('V')+' = π ∫ '+i_('f')+'(<i>x</i>)² <i>dx</i>',92)
g=Pc(280,190,(-4.6,5.4),(-5,8)); h_=lambda v:v+1+1.6/(v-1); g.f(h_,-4.6,.72,A,4.5).f(h_,1.3,5.4,A,4.5).ks(-4.6,-3.6,5.4,6.4,AL).ks(1,-5,1,8,AL)
KAP['asimptotlar-ve-bukum-noktasi']=('Asimptotlar ve Büküm Noktası',kapsvg(g),i_('f')+'(<i>x</i>) → ∞ &nbsp;&nbsp; '+i_('f')+'″(<i>x</i>) = 0',76)
if __name__=='__main__': src=open('yazilar2.py',encoding='utf-8').read(); src=src[src.index("if __name__=='__main__':"):]; exec(src)
