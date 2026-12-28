"""10. Sınıf 1. Dönem 2. Yazılı konu özeti (yeni düzen). Şekiller sekiller.py'den."""
import os,math
D0=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D0,'sekiller.py'),encoding='utf-8').read())
exec(open(os.path.join(D0,'../9-sinif-2-yazili-yeni/duzen.py'),encoding='utf-8').read())
exec(open(os.path.join(D0,'../yazili-akis/olcu.py'),encoding='utf-8').read())
P=[]
def S(*a):P.append(sayfa_(len(P)+1,*a))
bs=lambda n:sum(1 for d in range(1,n+1) if n%d==0)
assert bs(72)==12 and bs(200)==12 and len([d for d in range(1,61) if 60%d==0 and d%2==0])==8
S('Asal Çarpanlar ve Bölen Sayısı','n = aˣ · bʸ ise pozitif bölen sayısı (x + 1)(y + 1)',f1,
 tahta('90’ın bölen sayısı',('90 = 2¹ · 3² · 5¹','asal çarpanlar'),('2 · 3 · 2','üsleri 1 artır, çarp'),('12 bölen','')),
 tahta('150’nin kaç böleni çift?',('150 = 2 · 3 · 5²','tümü: 2·2·3 = 12'),('tek: 2 · 3 = 6','2’yi alma'),('12 − 6 = 6 çift','')),
 'Her asal için üs 0’dan x’e kadar seçilir: x + 1 seçenek.','Üsleri değil, üslerin 1 fazlasını çarp.',
 sira(('72’nin kaç pozitif böleni var?','12'),('200’ün kaç pozitif böleni var?','12'),('60’ın kaç böleni çifttir?','8')))
assert math.gcd(72,120)==24 and math.lcm(9,12,15)==180 and math.gcd(48,60)==12 and 48//12+60//12==9
S('EBOB ve EKOK','EBOB: eşit parçalara ayırma &nbsp;•&nbsp; EKOK: yine birlikte olma &nbsp;•&nbsp; a · b = EBOB · EKOK',f2,
 tahta('EBOB(84, 126)',('84 = 2² · 3 · 7',''),('126 = 2 · 3² · 7',''),('2 · 3 · 7 = 42','ortakların küçük üssü')),
 tahta('EKOK(8, 12, 14)',('8 = 2³, 12 = 2² · 3',''),('14 = 2 · 7',''),('2³ · 3 · 7 = 168','hepsinin büyük üssü')),
 'EBOB iki sayıda da bulunan çarpanları, EKOK ikisini de kapsayan çarpanları toplar.','a · b = EBOB · EKOK yalnız iki sayı için geçerlidir.',
 sira(('EBOB(72, 120) = ?','24'),('9, 12 ve 15 dakikada bir çalan üç zil kaç dakikada bir birlikte çalar?','180'),('48 m ve 60 m’lik iki ip en uzun eşit parçalara kesiliyor. Kaç parça olur?','9')))
assert [a for a in range(10) if (4000+100*a+32)%9==0]==[0,9] and 85%7==1 and [n for n in range(1,99) if n%4==3 and n%5==4][0]==19
S('Bölünebilme ve Kalan','3’e ve 8’e bölünen sayı 24’e de bölünür (3 ile 8 aralarında asal).',f3,
 tahta('5a47, 3’e bölünüyor; a?',('5 + a + 4 + 7 = 16 + a','rakam toplamı'),('a ∈ {2, 5, 8}','toplam 3’ün katı')),
 tahta('6’ya bölümünden 5, 8’e bölümünden 7 kalan en küçük N',('N + 1, 6’ya ve 8’e bölünür','kalanlar 1 eksik'),('N + 1 = 24','EKOK(6, 8)'),('N = 23','')),
 'Kuraldaki rakam toplamı ya da son rakamlar, sayıyla aynı kalanı verir.','4’e ve 6’ya bölünen sayı 24’e bölünmek zorunda değildir: EKOK = 12.',
 sira(('4a32 sayısı 9’a bölünüyorsa a kaç olabilir?','0 ve 9'),('85’in 7’ye bölümünden kalan?','1'),('4’e bölümünden 3, 5’e bölümünden 4 kalan en küçük doğal sayı?','19')))
def ok(A,B,o_,w=170,h=106):return svg(-3,-3,w+8,h+6,oksema(A,B,o_,w,h,0,0,None,(),('A','B'),z=14,rx=30))
S('Fonksiyon Olma Şartı','A’daki her elemandan tam bir ok çıkar. Grafikte her dikey doğru en çok bir noktada keser.',f4,
 tahta('f(x) = x² − 3x, A = {0, 1, 2, 3}',('f(0) = f(3) = 0',''),('f(1) = f(2) = −2',''),('f(A) = {−2, 0}','görüntü kümesi')),
 tahta('fonksiyon mu?',('a’dan iki ok çıkıyor','a → 1 ve a → 2'),('değil',''),sek=o42),
 'Bir girdinin iki farklı çıktısı olsaydı f(a) tek bir sayı olmazdı.','İki girdinin aynı çıktıya gitmesi yasak değildir.',
 sira(('Fonksiyon mu?','Evet'),('Fonksiyon mu?','Hayır'),('Görüntü kümesi nedir?','{1, 2}'),
  sekiller=(ok('abc','12',((0,0),(1,0),(2,1))),ok('abc','12',((0,0),(1,1))),ok('abc','123',((0,0),(1,1),(2,1))))))
def gk(f,a,b,kir=(),uc=()):
    g=KD(-3,3,-2 if not uc else -1.3,4.6,22,14 if not uc else 16)
    ek=''.join(g.kes(x,y,x,0)+g.kes(x,y,0,y)+g.yaz(x,0,sayiyaz(x),XR,0,11,12)+g.yaz(0,y,sayiyaz(y),YR,-9,0,12) for x,y in uc if x and y)+''.join(g.nk(x,y) for x,y in uc)
    return g.svg(g.taban()+g.ciz(f,a,b,YR,2.8,'',kir)+ek)
S('Bire Bir ve Örten','Bire bir: farklı girdiler farklı çıktı verir. Örten: B’de açıkta eleman kalmaz.',f5,
 tahta('f(x) = x⁴ bire bir mi?',('f(−1) = f(1) = 1','aynı çıktı'),('bire bir değil',''),sek=o51),
 tahta('f örten ise B = ?',('görüntü = [−1, 3]','grafikten oku'),('B = [−1, 3]',''),sek=o52),
 'Yatay doğru grafiği iki kez keserse iki farklı x aynı değeri vermiştir.','Bire bir için dikey değil, yatay doğruyla bakılır.',
 sira(('Bire bir mi?','Hayır'),('Bire bir mi?','Evet'),('Görüntü kümesi nedir?','[0, 4]'),
  sekiller=(gk(lambda x:x*x,-2,2),gk(lambda x:x+1,-2.5,2.5),gk(lambda x:x*x,0,2,(),((0,0),(2,4))))))
S('Tek ve Çift Fonksiyon','Çift: f(−x) = f(x), y eksenine göre simetrik. &nbsp;Tek: f(−x) = −f(x), orijine göre simetrik.',f6,
 tahta('f(x) = x⁵ − x',('f(−x) = −x⁵ + x','x yerine −x'),('= −f(x)',''),('tek','')),
 tahta('f(x) = x⁴ − 3',('f(−x) = x⁴ − 3','x yerine −x'),('= f(x)',''),('çift','')),
 'Çift kuvvet eksi işaretini yok eder, tek kuvvet dışarı çıkarır.','x² + x ne tektir ne çift: f(1) = 2, f(−1) = 0.',
 sira(('f(x) = x³ + 2x tek mi, çift mi?','tek'),('f çift ve f(3) = 7 ise f(−3) = ?','7'),('f tek ve f(2) = 5 ise f(−2) + f(0) = ?','−5')))
Rs=parca([(-3,0),(-1,3),(2,-1),(4,2)])
g=KD(-4,5,-2,4,22,17)
sg=g.svg(g.taban()+g.ciz(Rs,-3,4,YR,2.8,'',(-1,2))+''.join(g.nk(*p) for p in((-3,0),(-1,3),(2,-1),(4,2)))+''.join(g.yaz(x,0,sayiyaz(x),XR,0,-11 if x==2 else 12,11) for x in(-3,-1,2,4))+g.kes(-1,0,-1,3)+g.kes(2,0,2,-1)+g.kes(4,0,4,2)+g.kes(0,3,-1,3)+g.kes(0,-1,2,-1)+g.kes(0,2,4,2)+''.join(g.yaz(0,y,sayiyaz(y),YR,11 if y>0 else -9,0 if y>0 else 5,11) for y in(-1,2,3)))
S('Grafikten Okuma','Tanım x ekseninden, görüntü y ekseninden okunur. Boş nokta dâhil değildir.',f7,
 tahta('f(x) = 2 kaç çözüm?',('y = 2 doğrusunu çiz',''),('x = −2; 1,5; 3','3 çözüm'),sek=o71),
 tahta('hangi aralıkta sabit?',('2 ≤ t ≤ 5','yükseklik 40 m'),('bire bir değil','düz kısım var'),sek=o72),
 'Grafiğin her noktası (x, f(x)) çiftidir; soruyu doğru eksenden sormak yeter.','Boş noktadaki x değeri tanım kümesine ve sıfırlara girmez.',
 sira(('Görüntü kümesi?','[−1, 3]'),('Hangi aralıkta azalan?','[−1, 2]'),('En büyük değer kaç?','3'),sek=f'<div class="sekil">{sg}</div>'))
def alan_(a,h,ea,eh):
    T=[(a*.35,-h),(0,0),(a,0)]
    return kutuk(T,cok(T,'none',K,2.4)+ln(T[0],(T[0][0],0),YR,2,'5 3')+da((T[0][0],0),T[0],T[2],8)+et(a/2,14,ea,XR,13)+et(T[0][0]+6,-h*.4,eh,YR,13,'start'),12,12,8,22)
T=[(52,-70),(0,0),(150,0)];Dd=(90,0)
bd=kutuk(T,cok(T,'none',K,2.4)+ln(T[0],Dd,K,2)+kose(T,'ABC',11)+et(90,13,'D',K,12)+et(45,13,'2k',CV,12)+et(120,13,'3k',XR,12),14,14,16,20)
assert 10*6/2==30 and 2*35/10==7 and 45*2/5==18
S('Üçgende Alan',f'Alan = {fr("taban · yükseklik",2)} &nbsp;•&nbsp; Yükseklikleri eşit üçgenlerin alanları tabanlarıyla orantılıdır.',f8,
 tahta('A(ABC) = 84; |BD| : |DC| = 3 : 4',('yükseklik ortak','alanlar 3 : 4'),('A(ABD) = 84 · 3/7 = 36',''),sek=o81),
 tahta('kareli zeminde alan',('12 − (2 + 2 + 3)','dikdörtgen − köşeler'),('= 5 br²',''),sek=o82),
 'Tepe noktası tabana paralel kayınca yükseklik, dolayısıyla alan değişmez.','Taban %25 artıp yükseklik %40 azalırsa alan %25 azalır (1,25 · 0,6).',
 sira(('Alan kaç?','30'),('Alan 35 ise h kaç?','7'),('A(ABC) = 45 ise A(ABD) = ?','18'),sekiller=(alan_(110,66,'10','6'),alan_(110,66,'10','h'),bd)))
def us(b,c,d,eb,ec,ea,u):
    a=math.sqrt(b*b+c*c-2*b*c*math.cos(math.radians(d)));T=tri(c,b,a,u,0,0);A,B,C=T;G=mer(T)
    return kutuk(T,cok(T,'none',K,2.4)+kose(T,'ABC',11)+yay(A,B,C,14,CV)+aciyaz(A,B,C,f'{d}°',28,CV,12)+kenar(A,B,G,ec,K,11,12)+kenar(A,C,G,eb,K,11,12)+kenar(B,C,G,ea,XR,12,13),22,22,16,22)
def us2(b,c,d,eb,ec,ea):
    k=17;T=[(0,0),(c*k,0),(b*k*math.cos(math.radians(d)),-b*k*math.sin(math.radians(d)))]
    return sekil_(T,'ABC',acilar=[(0,f'{d}°')],kenarlar=[(0,1,ec),(0,2,eb)]+([(1,2,ea,XR)] if ea else []),dolgu='none')
assert abs(.5*6*8*.5-12)<1e-9 and 9+64-24==49 and abs(9+64-2*3*8*.5-49)<1e-9
S('Sinüs, Kosinüs ve Alan',f'a² = b² + c² − 2bc·cos A &nbsp;•&nbsp; Alan = {fr(1,2)}bc·sin A &nbsp;•&nbsp; {fr("a","sin A")} = {fr("b","sin B")} = {fr("c","sin C")}',f9,
 tahta('b = ?',(f'{fr(8,"sin 45°")} = {fr("b","sin 30°")}','sinüs teoremi'),('b = 4√2',''),sek=o91),
 tahta('a = ? Alan = ?',('a² = 49 + 64 + 56','cos 120° = −1/2'),('a = 13',''),('Alan = 14√3','½·7·8·√3/2'),sek=o92),
 'Kosinüs teoremi Pisagor’un dik olmayan açı için düzeltilmiş hâlidir.','cos 120° = +1/2 değil, −1/2’dir.',
 sira(('Alan kaç?','12'),('a kaç?','7'),('sin A = 1/2, sin B = 1/4 ve a = 10 ise b = ?','5'),sekiller=(us2(6,8,30,'6','8',''),us2(3,8,60,'3','8','a'),'')))
def tb(r):
    return '<table class="tbl">'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in s)+'</tr>' for s in r)+'</table>'
assert 18/60==.3 and 10/40==.25
S('Çapraz Tablo ve Yorum',f'oran = {fr("hücre","sütun toplamı")} &nbsp;•&nbsp; Kişi sayısını değil, oranı karşılaştır.',f10,
 tahta('ilişki var mı?',('9. sınıf: 30/50 = %60','servis kullanan'),('10. sınıf: 10/40 = %25',''),('fark büyük','ilişki olabilir')),
 tahta('anket kime yapılmalı?',('gönüllüler','yanlı'),('tek sınıf','yanlı'),('her sınıftan rastgele','temsilî')),
 'Gruplar farklı büyüklükte olduğunda sayılar yanıltır, oranlar karşılaştırılabilir.','İlişki, neden demek değildir; neden için deney gerekir.',
 sira(('Kız öğrencilerin yüzde kaçı kulüpte?','%30'),('Erkek öğrencilerin yüzde kaçı kulüpte?','%25'),('Toplam kaç öğrenci kulüpte?','28'),
  sek='<div class="sekil">'+tb((('','Kız','Erkek'),('kulüpte','18','10'),('değil','42','30'),('toplam','60','40')))+'</div>'))
CSS+='.tbl{border-collapse:collapse;font-size:13px}.tbl td{border:1px solid #b9c0e6;padding:4px 18px;text-align:center}'
yaz_(os.path.join(D0,'konu-ozeti.html'),10,'Matematik','10-sinif-matematik-1-donem-2-yazili','Asal çarpan • EBOB–EKOK • Bölünebilme • Fonksiyon • Grafik okuma • Üçgende alan • Sinüs–kosinüs • Çapraz tablo',P)
print('tamam')
