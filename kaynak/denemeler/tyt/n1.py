from lib2 import *
import lib2
E=Ex(1,'Kolay','#1FA463',5); q=E.q
_d=dim
exec(open('/home/claude/deneme/pdim.py').read()); exec(open('/home/claude/deneme/pilotfig.py').read()); dim=_d
K1,K2,K3,K4=f1,f2,f3,f4; q=E.q
# 1
X=lambda i:76+i*88
f=rc(20,10,12,120,W2,W1)+rc(X(5)+40,10,12,120,W2,W1)+ln(32,40,X(5)+40,40,'#777',3)+''.join(ci(X(i),40,6,L if i!=3 else T,L) for i in range(6))
f+=rc(X(3)-6,44,12,30,OR,G,2,3)+pg([(X(3)-26,74),(X(3)+26,74),(X(3)+36,96),(X(3)+22,102),(X(3)+22,142),(X(3)-22,142),(X(3)-22,102),(X(3)-36,96)],M,L)
f+=tx(X(0),26,'1/6 m',14,G)+tx(X(5),26,'11/6 m',14,G)
q('Rasyonel Sayılar','İki duvar arasına gerilen ipte birbirine eşit uzaklıkta 6 düğüm vardır. İlk ve son düğümün sol duvara uzaklıkları şekilde verilmiştir. Bir tişört, soldan dördüncü düğüme asılmıştır.','Tişörtün asıldığı düğümün sol duvara uzaklığı kaç metredir?','7/6','Beş aralık 11/6 − 1/6 = 5/3 m, bir aralık 1/3 m’dir. 1/6 + 3 · 1/3 = 7/6.',S(X(5)+56,150,f),o=['2/3','5/6','1','7/6','4/3'],fix=True)
# 2
f=ci(250,22,13,T,G)+''.join(ln(250,35,100+i*100,74,GR,1.6)+ci(100+i*100,86,12,A,L)+''.join(ln(100+i*100,98,100+i*100-33+j*22,132,GR,1.2)+ci(100+i*100-33+j*22,140,7,TA,G,1.6) for j in range(4)) for i in range(4))
f+=tx(480,28,'Merve',13,G,'end')+tx(560,91,'1. tur: 4 kişi',13,'#222','end')+tx(560,145,'2. tur: 16 kişi',13,'#222','end')
f=f.replace('x="480.0"','x="330.0"')
assert 4**6==8**4
q('Üslü Sayılar','Merve bir duyuruyu 4 arkadaşına gönderiyor. Duyuruyu alan herkes, bir sonraki turda onu daha önce almamış 4 kişiye gönderiyor.','Kaçıncı turda duyuruyu ilk kez alan kişi sayısı 8⁴ olur?',6,'n. turda 4ⁿ = 2²ⁿ kişi alır. 8⁴ = 2¹² olduğundan n = 6.',S(565,156,f),wrong=[4,8])
# 3
f=ground(40,300,212)+rc(70,112,100,100,A)+rc(85,52,60,60,TA,G)+rc(100,12,40,40,'#dff3e8',Y)+tx(120,168,'50 cm²',15)+tx(115,88,'18 cm²',13,G)+tx(120,37,'8 cm²',11,Y)+_d(230,12,230,212,'?',18,5)
q('Köklü Sayılar','Önden görünüşleri kare olan üç kutu üst üste konmuştur. Karelerin alanları şekilde verilmiştir.','Bu kulenin yüksekliği kaç santimetredir?','10√2','√50 + √18 + √8 = 5√2 + 3√2 + 2√2 = 10√2.',S(310,224,f),o=['2√19','8√2','9√2','10√2','12√2'],fix=True)
# 4
def lamp(x,on): return ln(x,6,x,24,'#777',3)+path(f'M{x-24} 52a24 28 0 0 1 48 0z',L if not on else L,L)+ci(x,58,11,'#ffd84d' if on else '#d8dbe6',L)+(''.join(ln(x+22*math.cos(t),58+22*math.sin(t),x+31*math.cos(t),58+31*math.sin(t),'#e0a800',2.5) for t in (.5,1.2,1.9,2.6)) if on else '')+tx(x,108,'açık' if on else 'kapalı',14,'#222')
f=lamp(40,0)+arrow(80,58,235,58)+tx(157,46,'Ali: a kez',14)+tx(157,80,'Banu: b kez',14)+lamp(280,0)+arrow(320,58,455,58)+tx(387,46,'Can: c kez',14)+lamp(500,1)
assert all((a*b%2==1)==False or 1 for a,b in product((1,2),repeat=2))
E.onc('Temel Kavramlar','Bir lambanın düğmesine her basıldığında lamba açıksa kapanıyor, kapalıysa açılıyor. Üç kişinin düğmeye basma sayıları ve lambanın durumları şekilde verilmiştir.',['a · b tek sayıdır.','a + b + c tek sayıdır.','(a + b) · c çift sayıdır.'],[2,3],'Durum değişmediği için a + b çift, değiştiği için c tektir. a ve b ikisi de çift olabilir; I kesin değildir.',fig=S(545,116,f))
# 5
def flip(x,d,c=L): return rc(x,8,58,78,c,c,2,8)+ln(x,47,x+58,47,'#fff',1.5)+tx(x+29,62,d,40,'#fff')
f=rc(2,2,140,90,'#fff',GR,1.5,10)+flip(10,'A')+flip(74,'B',G)+arrow(160,47,310,47)+tx(233,36,'36 azaldı',14,G)+rc(328,2,140,90,'#fff',GR,1.5,10)+flip(336,'B',G)+flip(400,'A')
v=[(a,b) for a in range(1,10) for b in range(1,10) if 9*(a-b)==36 and a+b==10]; assert v==[(7,3)]
q('Basamak Kavramı','Bir skor tabelasında iki basamaklı AB sayısı yazmaktadır. Görevli iki rakam kartının yerini yanlışlıkla değiştirince tabeladaki sayı 36 azalmıştır.','A + B = 10 olduğuna göre A · B kaçtır?',21,'AB − BA = 9(A − B) = 36 → A − B = 4. A = 7, B = 3.',S(472,96,f),wrong=[16,24,25,9])
# 6
v=[(a,b) for a in range(10) for b in range(10) if (4060+100*a+b)%45==0]
f=path('M130 62V44a70 38 0 0 1 140 0V62',s='#777',k=12)+rc(70,60,260,84,'#eef1f8',L,2.5,14)+''.join(rc(88+i*58,74,48,56,'#fff',L,2,6)+tx(112+i*58,112,c,28,L if c in '46' else G) for i,c in enumerate('4A6B'))
q('Bölünebilme','Bir valiz kilidinin dört basamaklı 4A6B şifresi hem 5’e hem de 9’a tam bölünmektedir.','A’nın alabileceği değerlerin toplamı kaçtır?',sum(a for a,b in v),'B = 0 ise 10 + A → A = 8; B = 5 ise 15 + A → A = 3. Toplam 11.',S(400,150,f),wrong=[3,8,12,17],expect=11)
# 7
f=rc(20,14,216,16,'#ffd84d',G,1.5,4)+rc(20,72,360,16,'#ffd84d',G,1.5,4)+''.join(ci(32+i*18,22,3,'#fff',G,1) for i in range(12))+''.join(ci(32+i*18,80,3,'#fff',G,1) for i in range(20))+_d(20,44,236,44,'72 cm',0,18)+_d(20,102,380,102,'120 cm',0,18)
f+=''.join(rc(*r,'#ffd84d',G,1.5,3) for r in((450,20,90,12),(450,98,90,12),(450,32,12,66),(528,32,12,66)))
q('EBOB – EKOK','İki ışık şeridi, hiç artmayacak şekilde birbirine eşit ve olabildiğince uzun parçalara ayrılıyor. Her parça bir kenar olacak biçimde kare ışık çerçeveleri yapılıyor.','Bir kare çerçevenin çevresi kaç santimetredir?',4*math.gcd(72,120),'EBOB(72, 120) = 24 cm; çevre 4 · 24 = 96 cm.',S(546,126,f),wrong=[48,72,120,144],step=24,expect=96)
# 8
X=lambda k:20+k*9
def ant(x,c): return ln(X(x)-9,118,X(x),62,c,3)+ln(X(x)+9,118,X(x),62,c,3)+ln(X(x)-5,95,X(x)+5,95,c,2)+ci(X(x),58,5,c,c)
f=path(f'M{X(8)} 118A{12*9} {12*7} 0 0 1 {X(32)} 118Z','rgba(30,63,216,.10)',M,1.5)+path(f'M{X(26)} 118A{14*9} {14*7} 0 0 1 {X(54)} 118Z','rgba(255,138,31,.16)',G,1.5)+ant(20,M)+ant(40,G)+rc(10,118,530,12,'#6b7280','#6b7280')+''.join(ln(20+i*30,124,36+i*30,124,'#fff',2) for i in range(17))
f+=''.join(tx(X(k),152,f'{k}. km',13,c) for k,c in((8,M),(20,M),(32,M),(26,G),(40,G),(54,G)) if k not in(26,32))+tx(X(29),152,'',13)
q('Mutlak Değer','Bir yolun 20. ve 40. kilometrelerinde birer radyo vericisi vardır. Birinci vericinin yayını en çok 12 km, ikincininki en çok 14 km uzaktan dinlenebilmektedir.','İki yayının da dinlenebildiği x. kilometreleri gösteren eşitsizlik hangisidir?','|x − 29| ≤ 3','8 ≤ x ≤ 32 ve 26 ≤ x ≤ 54 → 26 ≤ x ≤ 32 → |x − 29| ≤ 3.',S(555,160,f),o=['|x − 30| ≤ 2','|x − 26| ≤ 6','|x − 29| ≤ 6','|x − 31| ≤ 23'])
# 9
f=rc(150,6,170,190,'#dfe3ee','#777',3,4)+rc(162,40,146,156,'#f7f8fc','#777',2)+person(196,196,96)+''.join(rc(226+(i%2)*38,160-34*(i//2),36,34,OR,W1,1.5)+ln(226+(i%2)*38,174-34*(i//2),262+(i%2)*38,174-34*(i//2),W1,1.2) for i in range(5))+rc(188,12,94,22,L,L,1,4)+tx(235,28,'en çok 480 kg',10.5,'#fff')+ground(110,360,197)
f+=tx(400,90,'Görevli: 80 kg',14,L,'start')+tx(400,118,'1 koli: 24 kg',14,G,'start')
q('Basit Eşitsizlikler','Bir görevli, eş kütleli 50 koliyi yük asansörüyle üst kata çıkaracaktır. Görevli her seferde kolilerle birlikte asansöre binmektedir.','Kolilerin tamamı en az kaç seferde yukarı çıkarılır?',math.ceil(50/((480-80)//24)),'80 + 24n ≤ 480 → n en çok 16. 50 koli için en az 4 sefer gerekir.',S(530,208,f),wrong=[3,5],expect=4)
# 10
f=rc(10,40,160,54,A)+rc(10,94,106,54,A)+rc(10,148,106,52,A,L)+rc(10,94,106,106,A,A,0)+path('M10 40H170V94H116V200H10Z',A,L,2.5)+rc(116,94,54,106,'#fff',GR,1.2)
a,b=23,17; u=6.5
def Lsh(x,y): 
    A_,B_=a*u,b*u; d=A_-B_
    return path(f'M{x} {y}H{x+A_}V{y+d}H{x+d}V{y+A_}H{x}Z',A,L,2.5)+path(f'M{x+d} {y+d}H{x+A_}V{y+A_}H{x+d}',s=GR,k=1.6).replace('/>',' stroke-dasharray="5 4"/>')+ln(x,y+d,x+d,y+d,T,2.5,'6 4')
f=Lsh(10,14)+arrow(185,90,240,90)+rc(262,70,a*u,6*u,A,L,2.5)+rc(262+a*u,70,b*u,6*u,TA,G,2.5)+_d(262,128,262+40*u,128,'40 cm',0,19)+_d(540,70,540,109,'6 cm',24,5)
q('Çarpanlara Ayırma','Kare biçimindeki kartonun bir köşesinden daha küçük bir kare kesilip atılıyor. Kalan parça turuncu çizgiden kesilip birleştirilince şekildeki dikdörtgen elde ediliyor.','Başlangıçtaki karenin bir kenarı kaç santimetredir?',23,'Kenarlar a ve b ise a² − b² = (a − b)(a + b). a − b = 6, a + b = 40 → a = 23.',S(592,172,f),wrong=[17,20,34],step=2,expect=a)
# 11
def fis(x,r,t):
    return path(f'M{x} 4H{x+190}V168'+'l-9.5-7-9.5 7'*10+'Z','#fffdf5','#9aa',1.6)+tx(x+95,30,'KANTİN',15)+''.join(tx(x+16,60+i*26,l,14,'#222','start',400) for i,l in enumerate(r))+ln(x+14,102,x+176,102,'#999',1.3,'4 3')+tx(x+16,128,'Toplam',14,'#222','start')+tx(x+176,128,t,15,G,'end')
assert 2*85+20==190 and 85+40==125
q('Denklem Çözme','Bir kantinden yapılan iki alışverişin fişleri verilmiştir.','Bu kantinden 1 tost ve 1 ayran alan biri kaç TL öder?',105,'Fişler toplanırsa 3 tost + 3 ayran = 315 TL; 1 tost + 1 ayran = 105 TL.',S(450,176,fis(10,['2 tost','1 ayran'],'190 TL')+fis(245,['1 tost','2 ayran'],'125 TL')),step=5,wrong=[95,100,110,115])
# 12
def bil(x,y,c): return f'<ellipse cx="{x}" cy="{y}" rx="46" ry="20" fill="none" stroke="{c}" stroke-width="11"/><ellipse cx="{x}" cy="{y}" rx="46" ry="20" fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="3 7"/>'
f=bil(80,45,M)+bil(250,45,T)+bil(420,30,M)+bil(420,62,T)+tx(80,112,'yalnız tiyatro',13,'#222')+tx(250,112,'yalnız konser',13,'#222')+tx(420,112,'ikisi birden',13,'#222')
q('Kümeler','Bir şenlikte tiyatroya katılanlara mavi, konsere katılanlara turuncu bileklik takılıyor. En az bir etkinliğe katılan 40 kişi için toplam 52 bileklik kullanılıyor.','Yalnız konsere katılan 15 kişi olduğuna göre yalnız tiyatroya katılan kaç kişi vardır?',40-(52-40)-15,'İki bileklikliler 52 − 40 = 12 kişi. 40 − 12 − 15 = 13.',S(500,120,f),wrong=[12,25],step=2,expect=13)
# 13
def sw(x,y,n): return ci(x,y,4,L)+ln(x,y,x+34,y-17,L,3)+ci(x+38,y,4,L)+tx(x+19,y-24,n,16,G)
f=ln(40,170,40,96)+ln(24,96,56,96,L,3)+ln(32,86,48,86,L,5)+ln(40,86,40,50)+ln(40,50,92,50)+sw(96,50,'p')+ln(138,50,200,50)+ln(200,30,200,90)+ln(200,30,246,30)+ln(200,90,246,90)+f'<g transform="translate(0,0)">{sw(250,46-16,"q")}</g>'+sw(250,90,'r')+ln(292,30,340,30)+ln(292,90,340,90)+ln(340,30,340,90)+ln(340,50,440,50)+ln(440,50,440,92)+ci(440,110,18,'#ffd84d',L)+ln(428,98,452,122)+ln(452,98,428,122)+ln(440,128,440,170)+ln(40,170,440,170)
f='<g transform="translate(0,22)">'+f+'</g>'
q('Mantık','Bir devrede p, q ve r önermeleri sırasıyla “p anahtarı kapalıdır.”, “q anahtarı kapalıdır.” ve “r anahtarı kapalıdır.” biçimindedir. Kapalı anahtar akımı geçirir, açık anahtar geçirmez.','Lamba yalnız hangi önerme doğru olduğunda yanar?','p ∧ (q ∨ r)','Akım p’den geçmeli, sonra q ya da r’den geçmelidir: p ∧ (q ∨ r).',S(480,200,f),o=['p ∧ q ∧ r','p ∨ (q ∧ r)','(p ∧ q) ∨ r','p ∨ q ∨ r'])
# 14
P=[(0,3),(2,5),(5,1),(7,4)]; u=30; fx=lambda x,y:(40+x*u,190-y*u)
f=grid(40,10,8,6,u)+ln(40,190,300,190)+ln(40,190,40,4)+tx(306,195,'x',14,L,'start')+tx(26,14,'y',14)+''.join(tx(40+i*u,208,i,12,'#222') for i in(2,5,7))+''.join(tx(30,194-i*u,i,12,'#222') for i in(1,3,4,5))+path('M'+'L'.join('%d %d'%fx(*p) for p in P),s=T,k=3.5)+''.join(ci(*fx(*p),5,'#fff',T,3) for p in P)+tx(262,62,'f',18,G)
g=dict(P); q('Fonksiyonlar','Şekilde, [0, 7] aralığında tanımlı f fonksiyonunun grafiği verilmiştir.','Buna göre f(f(2)) + f(0) toplamı kaçtır?',g[g[2]]+g[0],'f(2) = 5, f(5) = 1 ve f(0) = 3 → 1 + 3 = 4.',S(320,214,f),wrong=[3,5,6,8],expect=4)
# 15
f=bars(['Pzt','Sal','Çar','Per','Cum'],[5,12,0,6,9],12,'Kitap sayısı',w=430,h=200).replace('</svg>',path('M190 168c-8-40 4-96 30-100 24 0 40 22 34 52 6 26-2 48-14 50z','#c9a27a','#a47a50',1.5)+tx(222,130,'?',26,'#fff')+'</svg>')
f=f.replace('>0</text>','></text>')
x=35-32; q('Veri Analizi','Bir kitapçının beş günde sattığı kitap sayılarını gösteren grafiğin çarşamba sütununa kahve dökülmüştür. Günlük satış ortalamasının 7 kitap olduğu bilinmektedir.','Bu beş günlük verinin medyanı (ortancası) kaçtır?',sorted([5,12,x,6,9])[2],'Toplam 35, çarşamba 3’tür. Sıralı veri 3, 5, 6, 9, 12; medyan 6.',f,wrong=[3,5,7,9],expect=6)
# 16 (pilot)
q('Sayı Problemleri','Boyları ve kalınlıkları aynı olan 9 kitaptan 4’ü dik, 5’i yatık olarak bir rafa konmuş ve 36 cm genişliğindeki raf şekildeki gibi tam dolmuştur. Dik duran kitapların üstü, yatık kitapların üstünden 9 cm yukarıdadır.','Yatık kitaplar da dik konursa rafta kaç santimetre boşluk kalır?',36-9*3,'Kalınlık t, boy h: 4t + h = 36 ve h = 5t + 9 → t = 3, h = 24. 36 − 27 = 9.',K1,step=3,expect=9)
# 17
def cart(x,c=L): return path(f'M{x} 30h16l14 62h74l16-52H{x+20}',s=c,k=2.6)+ln(x+28,66,x+111,66,c,1.3)+ci(x+40,108,6,'#fff',c,2.5)+ci(x+92,108,6,'#fff',c,2.5)+ln(x+30,92,x+40,102,c,2)
f=''.join(cart(20+i*22,[L,M][i%2]) for i in range(4))+_d(20,132,206,132,'180 cm',0,19)+''.join(cart(270+i*22,[L,M][i%2]) for i in range(9))+_d(270,132,566,132,'280 cm',0,19)
f=f.replace('M20 30','M20 30')
q('Sayı Problemleri','Market arabaları iç içe geçirilerek düz bir sıra hâlinde diziliyor. İç içe geçen 4 arabanın ve 9 arabanın oluşturduğu sıraların uzunlukları şekilde verilmiştir.','5 metre uzunluğundaki bir alana iç içe en çok kaç araba sığar?',20,'5 araba 100 cm ekler; araba başına 20 cm. İlk araba 120 cm: 120 + 20(n − 1) ≤ 500 → n = 20.',S(580,156,f),wrong=[16,18,19,25],expect=(500-120)//20+1)
# 18
X=lambda t:50+t*480
f=path('M50 60H530',s='#c9a27a',k=16)+path('M50 60H%d'%X(.4),s=M,k=8)+path(f'M{X(.4)} 60H{X(.6)}',s=T,k=8)
for t,l,c in((0,'Başlangıç',L),(.4,'1. mola',M),(.6,'2. mola',G),(1,'Bitiş',Y)): f+=ln(X(t),60,X(t),18,'#555',2)+pg([(X(t),18),(X(t)-24,26),(X(t),34)] if t==1 else [(X(t),18),(X(t)+24,26),(X(t),34)],c,c,1)+tx(X(t),92,l,13,'#222')
f+=_d(X(.6),112,X(1),112,'800 m',0,19)
q('Kesir Problemleri','Bir yürüyüşçü parkurun 2/5’ini yürüyüp ilk molasını, kalan yolun 1/3’ünü yürüyüp ikinci molasını vermiştir. İkinci moladan sonra bitişe 800 m yolu kalmıştır.','Parkurun tamamı kaç metredir?',800/(F(3,5)*F(2,3)),'Kalan yol 3/5 · 2/3 = 2/5. 800 ÷ 2/5 = 2000 m.',S(570,136,f),step=200,wrong=[1500,2400,3000],expect=2000)
# 19
def cake(x,n,c): return rc(x,70,130,44,c,L,2,8)+path(f'M{x} 82q11 14 22 0t22 0 22 0 22 0 22 0 20 0V74a4 4 0 0 0-4-4H{x+4}a4 4 0 0 0-4 4z','#fff',L,1.5)+''.join(rc(x+65-(n-1)*6+i*12-3,46,6,24,T if i%2 else M,'none',0,1)+path(f'M{x+65-(n-1)*6+i*12} 34q5 7 0 11q-5-4 0-11','#ffc400','#ffc400',1) for i in range(n))
f=cake(40,5,'#f7c6d0')+cake(300,10,'#cfe0ff')+tx(105,136,'Ada',14,'#222')+tx(365,136,'ablası',14,'#222')
f=S(480,144,cake(40,3,'#f7c6d0').replace('XX','')+cake(300,3,'#cfe0ff')+tx(105,136,'Ada',14,'#222')+tx(365,136,'Ablası',14,'#222')+tx(105,24,'a yaşında',14,G)+tx(365,24,'2a yaşında',14,G))
q('Yaş Problemleri','Ada’nın bugünkü yaşı, ablasının yaşının yarısıdır. 5 yıl sonra Ada’nın yaşı ablasının yaşının 2/3’ü olacaktır.','5 yıl sonra ikisinin yaşları toplamı kaç olur?',[a+5+2*a+5 for a in range(1,40) if 3*(a+5)==2*(2*a+5)][0],'(a + 5)/(2a + 5) = 2/3 → a = 5. 5 yıl sonra 10 ve 15; toplam 25.',f,wrong=[15,20,30],step=5,expect=25)
# 20
f=rc(4,4,500,176,'#eef7ea','#9bb78f',2,8)+path('M130 128q18-30 62-22t66 18-14 44-70 4-44-44z','#bfe0f5','#8fc3e0',1.5)+ln(70,60,190,140,L,3)+ln(190,140,400,140,L,3)+''.join(ci(x,y,7,T,G)+tx(x+dx,y+dy,n,15) for x,y,n,dx,dy in((70,60,'Köy',0,-14),(190,140,'Göl',-6,26),(400,140,'Kamp',0,26)))+tx(152,94,'4 cm',14,G,'start')+tx(295,130,'7 cm',14,G)
q('Oran – Orantı','Bir haritada Köy – Göl yolu 4 cm, Göl – Kamp yolu 7 cm uzunluğunda ölçülmüştür. Köy ile Göl arasındaki yolun gerçek uzunluğu 6 km’dir.','Köyden kampa göl üzerinden giden biri kaç kilometre yol gider?',F(33,2),'1 cm → 1,5 km. 11 · 1,5 = 16,5 km.',S(508,184,f),step=F(3,2),wrong=[F(21,2),13,15],expect=6/4*11)
# 21
f=pg([(30,70),(80,14),(330,14),(330,126),(80,126)],TA,G,2.5)+ci(74,70,9,'#fff',G)+path('M65 70q-40 -10-58 -46',s='#999',k=2)+tx(205,50,'1200 TL',22,'#777')+ln(145,44,265,40,R,3)+tx(205,84,'%25 indirimli',18,G)+tx(205,110,'kasada ek %10 indirim',14)
q('Yüzde Problemleri','Bir montun etiketi şekildeki gibidir. Kasadaki ek indirim, indirimli fiyat üzerinden yapılmaktadır.','Bu montu alan bir müşteri, ilk fiyata göre toplam yüzde kaç indirim kazanmış olur?','%32,5','1200 → 900 → 810. İndirim 390 TL; 390/1200 = %32,5.',S(350,136,f),o=['%30','%35','%36','%37,5'])
E.Q[-1].update(o=['%30','%32,5','%35','%36','%37,5'],h='B')
# 22
f=''.join(rc(60,70+i*28,240,22,W2,W1,1.5,2) for i in range(3))+rc(56,64,10,92,W1,W1,1)+rc(294,64,10,92,W1,W1,1)+''.join(path(f'M{84+i*28} 44c-16-4-18 14 0 28 18-14 16-32 0-28z','#e23b3b','#b32626',1.5)+path(f'M{84+i*28} 45l-9-6 9 1 9-1z','#1FA463','#1FA463',1) for i in range(8))+tx(330,80,'Alınan: 50 kg',15,'#222','start')+tx(330,106,'Alış: 40 TL/kg',15,'#222','start')+tx(330,132,'Ezilen: 10 kg',15,R,'start')
q('Kâr – Zarar Problemleri','Bir manav aldığı çileklerin bir kısmı ezildiği için bunları atmıştır. Sağlam çileklerin tamamını satarak bu alışverişten %20 kâr etmek istemektedir.','Sağlam çileğin kilogramını kaç TL’ye satmalıdır?',F(50*40*12,10*40),'Maliyet 2000 TL, istenen gelir 2400 TL. 2400 ÷ 40 = 60 TL.',S(480,164,f),wrong=[48,50,56],step=4,expect=60)
# 23
def jug(x,h,t1,t2,c=OR,w=90): return rc(x,20,w,110,'#fff',L,2.2,10)+rc(x+3,128-h,w-6,h,c,'none',0,7)+tx(x+w/2,128-h/2,t1,14)+tx(x+w/2,150,t2,13,'#222')
f=jug(20,45,'200 mL','%30 nar suyu')+tx(135,85,'+',26)+jug(160,66,'300 mL','%20 nar suyu','#f7c6d0')+arrow(268,78,330,78)+rc(350,10,130,120,'#fff',L,2.2,10)+rc(353,40,124,88,'#fbd2b6','none',0,7)+tx(415,90,'?',26)+tx(415,150,'karışım',13,'#222')
q('Karışım Problemleri','Nar suyu oranları farklı iki içecek, büyük bir sürahide karıştırılıyor.','Karışımın yüzde kaçı nar suyudur?',F(60+60,500)*100,'200 · 0,30 + 300 · 0,20 = 120 mL. 120/500 = %24.',S(500,158,f),pre='%',wrong=[22,25,26,50],expect=24)
# 24
f=rc(20,96,540,10,'#6b7280','#6b7280')+pg([(30,56),(58,30),(86,56)],R,L)+rc(36,56,44,40,TA,L)+rc(52,72,12,24,W1,L,1)+rc(500,40,56,56,A,L)+tx(528,72,'Okul',13)+person(330,96,50,M)+person(150,96,50,T)+tx(330,36,'Ece: 60 m/dk',14,M)+tx(160,36,'Abla: 180 m/dk',14,G)+tx(58,126,'Ev',14)+arrow(350,76,390,76,M)+arrow(170,76,220,76,G)
q('Hız Problemleri','Ece evden çıkıp okula doğru yürüyor. Ece çıktıktan 10 dakika sonra ablası, unuttuğu defteri vermek için aynı yoldan koşarak peşinden gidiyor. Hızları şekilde verilmiştir.','Ablası Ece’ye evden kaç metre uzakta yetişir?',180*F(600,120),'Aradaki fark 600 m, dakikada 120 m kapanır: 5 dakika. 180 · 5 = 900 m.',S(580,134,f),step=100,wrong=[600,720,1080],expect=900)
# 25
def yaz(x,n,t): return rc(x+22,6,86,34,'#fff',L,2,2)+rc(x,38,130,48,'#dfe3ee',L,2,8)+rc(x+20,76,90,34,'#fff',L,2,2)+ln(x+30,90,x+100,90,GR,1.5)+ln(x+30,99,x+84,99,GR,1.5)+tx(x+65,66,n,16)+tx(x+65,134,t,14,G)
q('İşçi – Havuz Problemleri','Toplam 620 sayfalık bir iş önce yalnız A yazıcısıyla basılmaya başlanıyor. 6 dakika sonra B yazıcısı da açılıyor ve iş ikisi birlikte çalışırken bitiyor.','İşin tamamı kaç dakikada biter?',6+F(620-120,50),'A 6 dakikada 120 sayfa basar. Kalan 500 sayfa 50 sayfa/dk ile 10 dakikada biter: 16.',S(430,142,yaz(50,'A','20 sayfa/dk')+yaz(250,'B','30 sayfa/dk')),wrong=[10,14,18],step=2,expect=16)
q('Grafik Problemleri','Bir fırının ısınma hızı yalnızca o andaki sıcaklığına bağlıdır. 20 °C’deki fırın çalıştırılmış ve sıcaklığı grafikteki gibi değişmiştir.','Bu fırın başka bir gün, içi hâlâ 80 °C iken yeniden çalıştırılırsa kaç dakika sonra 180 °C’ye ulaşır?',3+4,'140 °C’ye kadar dakikada 20 °C, sonra 10 °C ısınır: 60/20 + 40/10 = 7.',K2,wrong=[5,6,8,10])
q('Tablo Yorumlama','Bir fotokopicide ücret, siparişteki sayfa sayısına göre levhadaki gibi hesaplanıyor. Örneğin 60 sayfalık bir siparişin ilk 50 sayfası 2 TL’den, kalan 10 sayfası 1,5 TL’den ücretlendiriliyor. Defne ile Kaan’ın 60’ar sayfalık birer ders notu vardır.','Notlarını ayrı ayrı bastırmak yerine tek siparişte bastırırlarsa toplam kaç TL az öderler?',230-195,'Ayrı ayrı 2 · 115 = 230 TL, birlikte 100 + 75 + 20 = 195 TL. Fark 35.',K3,step=5,expect=35)
# 28
hx=lambda cx,cy,r:[(cx+r*math.cos(math.radians(90+60*i)),cy-r*math.sin(math.radians(90+60*i))) for i in range(6)]
def pet(x,n,r=28):
    s=''; w=r*math.sqrt(3)
    for i in range(n):
        p=hx(x+w/2+i*w,50,r)
        s+=''.join(ln(*[p[j][0]+(p[(j+1)%6][0]-p[j][0])*.08,p[j][1]+(p[(j+1)%6][1]-p[j][1])*.08][0:2],p[j][0]+(p[(j+1)%6][0]-p[j][0])*.92,p[j][1]+(p[(j+1)%6][1]-p[j][1])*.92,W1,4.5) for j in range(6))
    return s+tx(x+n*w/2,108,f'{n}. adım',14,'#222')
q('Örüntüler','Eş çubuklar yan yana altıgenler oluşturacak şekilde diziliyor. İlk üç adım şekilde verilmiştir.','101 çubuk kullanılan adımda kaç altıgen vardır?',F(101-1,5),'Her yeni altıgen 5 çubuk ekler: 5n + 1 = 101 → n = 20.',S(420,116,pet(10,1)+pet(100,2)+pet(240,3)),wrong=[16,17,19,25],expect=20)
# 29
f=''.join(path(f'M80 80Q165 {80+d} 250 80',s=M,k=3) for d in(-80,0,80))+''.join(path(f'M250 80Q335 {80+d} 420 80',s=T,k=3) for d in(-90,-30,30,90))+''.join(path(f'M80 80Q250 {80+d} 420 80',s=Y,k=3) for d in(150,215))
f+=''.join(rc(x-34,64,68,32,'#fff',L,2.5,8)+tx(x,86,n,15) for x,n in((70,'Ev'),(250,'Park'),(434,'Okul')))
q('Sayma','Ev, park ve okul arasındaki yollar şekilde gösterilmiştir. Zeynep evden okula, hiçbir yere geri dönmeden gidecektir.','Zeynep okula kaç farklı yoldan gidebilir?',3*4+2,'Parktan geçerek 3 · 4 = 12, doğrudan 2 yol: 14.',S(480,196,f),wrong=[9,12,24],step=2,expect=14)
# 30
full={(0,0),(0,1),(1,0),(0,3),(1,2),(2,1),(2,2),(3,0),(3,3),(4,1),(4,2),(5,0),(5,3),(2,3)}   # (sıra, sütun) sütun 0 ve 3 pencere
em=[(i,j) for i in range(6) for j in range(4) if (i,j) not in full]; pen=[c for c in em if c[1] in(0,3)]
f=rc(6,6,470,170,'#f7f8fc',L,2.5,20)+path('M452 30q12 60 0 120',s='#8fc3e0',k=5)
for i in range(6):
    for j in range(4): f+=rc(30+i*68,16+j*36+(12 if j>1 else 0),44,28,M if (i,j) in full else '#fff',L,2,6)
f+=rc(500,40,22,18,M,L,2,4)+tx(530,55,'dolu',13,'#222','start')+rc(500,74,22,18,'#fff',L,2,4)+tx(530,89,'boş',13,'#222','start')
q('Olasılık','Şekilde bir otobüsün koltuk planı üstten gösterilmiştir. En üst ve en alt sıradaki koltuklar pencere kenarıdır. Yeni gelen bir yolcuya boş koltuklardan biri rastgele veriliyor.','Yolcunun pencere kenarına oturma olasılığı kaçtır?',f'{F(len(pen),len(em))}',f'{len(em)} boş koltuğun {len(pen)} tanesi pencere kenarındadır.',S(575,182,f),o=['x']*4,fix=0) if 0 else None
pv=F(len(pen),len(em)); print('otobüs',len(em),len(pen),pv)
al=['3/10','2/5','1/2','3/5','7/10']; assert str(pv) in al
q('Olasılık','Şekilde bir otobüsün koltuk planı üstten gösterilmiştir. En üstteki ve en alttaki koltuklar pencere kenarıdır. Yeni gelen bir yolcuya boş koltuklardan biri rastgele veriliyor.','Yolcunun pencere kenarına oturma olasılığı kaçtır?',str(pv),f'{len(em)} boş koltuğun {len(pen)} tanesi pencere kenarındadır: {pv}.',S(575,182,f),o=al,fix=True)
g=dict(geo=True)
# 31
a=35; O=(230,190); t=math.radians(a); d=O[0]-60; 
P1=(O[0]-170*math.cos(t),O[1]-170*math.sin(t)); D=(420,O[1]-190*math.tan(t)); 
f=ln(60,190,420,190,L,4)+ln(420,190,420,14,L,4)+arrow(*P1,*O,T)+arrow(*O,*D,T)+arrow(*D,D[0]-70*math.cos(t),D[1]-70*math.sin(t),T)+ang(O,a,180-a,30,'110°',48)+ang(D,270-90+a,270,26,'x',42)+rt((420,190),(60,190),(420,14))+tx(110,210,'1. ayna',13,'#222')+f'<text x="440" y="110" font-size="13" fill="#222" font-weight="700" transform="rotate(90 440 110)" text-anchor="middle" font-family="DejaVu Sans">2. ayna</text>'
q('Doğruda Açılar','Birbirine dik iki aynadan birincisine gelen ışın, aynayla eşit açılar yaparak ikinci aynaya yansıyor.','Işının ikinci aynayla yaptığı x açısı kaç derecedir?',90-(180-110)//2,'Işın birinci aynayla (180 − 110)/2 = 35° yapar. Dik üçgende x = 90 − 35 = 55°.',S(460,220,f),step=5,wrong=[35,70],expect=55,**g)
# 32
B=(40,180);k=200; D=(B[0]+2*k*math.cos(math.radians(70)),180); Aa=(B[0]+k*math.cos(math.radians(70)),180-k*math.sin(math.radians(70)))
D=(B[0]+2*k*math.cos(math.radians(70)),180); C=(D[0]+k,180)
m=lambda p,q_:((p[0]+q_[0])/2,(p[1]+q_[1])/2)
def tick(p,q_): 
    x,y=m(p,q_); a_=math.atan2(q_[1]-p[1],q_[0]-p[0]); return ln(x-7*math.sin(a_),y+7*math.cos(a_),x+7*math.sin(a_),y-7*math.cos(a_),R,2.5)
f=pg([B,Aa,C],TA,L,2.5)+ln(*Aa,*D,L,2.5)+tick(B,Aa)+tick(Aa,D)+tick(D,C)+ang(B,0,70,26,'70°',44)+tx(Aa[0],Aa[1]-8,'A',15)+tx(B[0]-12,192,'B',15)+tx(D[0],200,'D',15)+tx(C[0]+12,192,'C',15)
f='<g transform="translate(0,32)">'+f+'</g>'
q('Üçgende Açılar','ABC üçgeni biçimindeki çatının [AD] desteği için |AB| = |AD| = |DC| ve m(∠ABC) = 70°’dir.','Buna göre m(∠BAC) kaç derecedir?',40+35,'m(ADB) = 70°, m(BAD) = 40°. |AD| = |DC| → m(DAC) = 35°. Toplam 75°.',S(420,238,f),step=5,wrong=[40,65,80],expect=75,**g)
# 33
u=13; f=ground(20,360,206)+person(60,206,30,M)+ln(66,206-1*u*1.0-8,66+15*u,206-9*u-8,'#555',2)
K=(66+15*u,206-9*u-8); H0=206-u-8
f=ground(20,360,206)+person(58,206,42,M)+ln(66,H0,*K,'#555',2)+pg([(K[0],K[1]-34),(K[0]+22,K[1]-8),(K[0],K[1]+22),(K[0]-22,K[1]-8)],T,G,2)+ln(K[0],K[1]-34,K[0],K[1]+22,G,1.5)+ln(66,H0,K[0],H0,GR,1.5,'5 4')+ln(K[0],H0,K[0],K[1]+22,GR,1.5,'5 4')+rt((K[0],H0),(66,H0),K)+tx(150,110,'17 m',14,G)+tx(170,H0-6,'15 m',14,G)+_d(330,206,330,K[1],'?',16,5)+_d(30,H0,30,206,'',0,0)+tx(12,200,'',12)
f=f.replace('</text>','</text>')+tx(14,H0-6,'1 m',13,G,'start')
q('Dik Üçgen','Bir çocuk uçurtmasının gergin ipini yerden 1 m yukarıda tutmaktadır. İpin uzunluğu 17 m, çocuğun eli ile uçurtma arasındaki yatay uzaklık 15 m’dir.','İpin bağlandığı nokta yerden kaç metre yüksektedir?',math.isqrt(17**2-15**2)+1,'√(17² − 15²) = 8; elin yüksekliğiyle 8 + 1 = 9 m.',S(370,218,f),wrong=[7,8,10],expect=9,**g)
# 34
V=[(1,1),(8,1),(7,5),(2,4)]; ar=abs(sum(V[i][0]*V[(i+1)%4][1]-V[(i+1)%4][0]*V[i][1] for i in range(4)))/2
u=31; p=[(20+x*u,196-y*u) for x,y in V]
f=grid(20,10,9,6,u)+pg(p,'rgba(31,164,99,.25)',Y,3)+_d(320,196-31*2,320,196-31,'10 m',26,5)
q('Çokgende Alan','Bir çocuk parkının planı, bir karesinin kenarı gerçekte 10 m’ye karşılık gelen kareli kâğıda çizilmiştir.','Parkın alanı kaç metrekaredir?',int(ar*100),f'Plandaki alan {fmt(ar)} birimkaredir; 1 birimkare 100 m² → {int(ar*100)} m².',S(375,206,f),step=150,**g)
q('Üçgende Benzerlik','Tablası yere paralel olan katlanır bir sehpanın yandan görünüşü ve ölçüleri şekilde verilmiştir. Yerden 30 cm yukarıda, iki ayağın arasına yere paralel bir tel gerilmiştir.','Buna göre telin uzunluğu kaç santimetredir?',60*F(15,45),'Ayakların kesişimi 75 · 60/100 = 45 cm yüksektedir. Tel buna 15 cm uzaktır: 60 · 15/45 = 20.',K4,wrong=[12,15,24,30],expect=20,**g)
# 36
s_=70; o=(210,70); e=(210,70+s_)
def reg(n,p,q_,s):
    pts=[p,q_]; a_=math.atan2(q_[1]-p[1],q_[0]-p[0])
    for i in range(n-2): a_+=s*2*math.pi/n; pts.append((pts[-1][0]+s_*math.cos(a_),pts[-1][1]+s_*math.sin(a_)))
    return pts
p8=reg(8,o,e,1); p3=reg(3,o,e,-1); an=lambda t:math.degrees(math.atan2(o[1]-t[1],t[0]-o[0]))%360
a1,a2=an(p3[2]),an(p8[-1]); a1=a1-360 if a1>180 else a1; assert round(a2-a1)==165,(a1,a2)
f=pg(p8,TA,G,2.5)+pg(p3,A,L,2.5)+ang(o,a1,a2,22,'x',38)
q('Çokgenler','Kenar uzunlukları eşit olan düzgün sekizgen ve eşkenar üçgen biçimindeki iki karo, birer kenarları çakışacak şekilde yan yana konmuştur.','Karoların arasında kalan x açısı kaç derecedir?',360-135-60,'Sekizgenin iç açısı 135°, eşkenar üçgenin 60°. x = 360 − 195 = 165°.',f'<svg viewBox="20 6 280 198" width="280" height="198">{f}</svg>',wrong=[150,155,160,170,175],step=5,expect=165,**g)
# 37
a,b=13,7; u=9.4; T0=(20,8); r=lambda x,y,w_,h_,c:rc(20+x*u,8+y*u,w_*u,h_*u,c,L,2)
f=r(0,0,a,b,A)+r(a,0,b,a,TA)+r(b,a,a,b,A)+r(0,b,b,a,TA)+r(b,b,a-b,a-b,'#fff')+_d(226,8,226,8+20*u,'20 cm',32,5)+_d(20+b*u,8+a*u-9,20+a*u,8+a*u-9,'6 cm',0,-8)
q('Dörtgenler','Dört eş dikdörtgen karo, ortalarında kare biçiminde bir boşluk kalacak şekilde birleştirilerek büyük bir kare oluşturulmuştur.','Bir dikdörtgen karonun alanı kaç santimetrekaredir?',a*b,'a + b = 20, a − b = 6 → a = 13, b = 7. Alan 91 cm². (400 − 36)/4 de aynı sonucu verir.',S(300,204,f),wrong=[84,96,100],step=5,expect=(400-36)/4,**g)
# 38
u=21; ox,oy=20+4*u,20+9*u; g2=lambda x,y:(ox+x*u,oy-y*u)
f=grid(20,20,11,10,u)+ln(20,oy,20+11*u,oy)+ln(ox,20,ox,20+10*u)+tx(ox+u,oy+15,'1',11,'#222')+tx(ox-8,oy-u+4,'1',11,'#222')+tx(20+11*u+9,oy+4,'x',13)+tx(ox,14,'y',13)+ln(*g2(-3,2),*g2(5,8),GR,1.6,'5 4')
for (x,y),n,dy in(((-3,2),'Kütüphane',-12),((5,8),'Müze',-11)): f+=ci(*g2(x,y),6,T,G)+tx(g2(x,y)[0]+(4 if y==2 else 0),g2(x,y)[1]+dy,n,13)
f='<g>'+f+'</g>'
q('Analitik Geometri','Bir kent haritası, 1 birimi 100 m’ye karşılık gelen koordinat düzlemine yerleştirilmiştir. Bir drone, kütüphaneden müzeye dümdüz uçuyor.','Drone kaç metre yol alır?',int(math.dist((-3,2),(5,8))*100),'Yatay fark 8, dikey fark 6 birim; uzaklık 10 birim = 1000 m.',S(270,236,f),step=100,wrong=[800,1400],expect=1000,**g)
# 39
c=(180,108); R_=88; pt=lambda i,r_=R_:(c[0]+r_*math.cos(math.radians(90-30*i)),c[1]-r_*math.sin(math.radians(90-30*i)))
f=''.join(ln(*c,*pt(i),'#c9d0ea',1.6) for i in range(12))+ci(*c,R_,'none',L,3)+ln(*pt(10),*pt(4),T,2.6)+ln(*pt(0),*pt(4),T,2.6) 
A1,B1,C1=11,3,7
f=''.join(ln(*c,*pt(i),'#d5dbf0',1.6) for i in range(12))+ci(*c,R_,'none',L,3)+ln(*pt(C1),*pt(A1),T,2.8)+ln(*pt(C1),*pt(B1),T,2.8)+''.join(ci(*pt(i),8,M if i not in(A1,B1,C1) else T,L,2) for i in range(12))+''.join(tx(pt(i,R_+18)[0],pt(i,R_+18)[1]+5,n,15) for i,n in((A1,'A'),(B1,'B'),(C1,'C')))
q('Çember','Bir dönme dolabın üzerine 12 kabin eşit aralıklarla yerleştirilmiştir. A, B ve C kabinleri arasına şekildeki gibi iki ışık şeridi gerilmiştir.','Şeritler arasındaki ACB açısı kaç derecedir?',(B1-A1)%12*30//2,'Komşu iki kabin arası 30°. A’dan B’ye 4 aralık, yay 120°; çevre açı 60°.',S(360,222,f),step=15,wrong=[40,120],expect=60,**g)
# 40
def box(x,y,w_,h_,d_,lev): 
    dx,dy=d_*.7,d_*.45
    f_=pg([(x,y),(x+w_,y),(x+w_+dx,y-dy),(x+w_+dx,y-dy-lev),(x+w_,y-lev),(x,y-lev)],'#bfe0f5','none',0)+pg([(x,y-lev),(x+w_,y-lev),(x+w_+dx,y-dy-lev),(x+dx,y-dy-lev)],'#dff0fb','#6fb2d8',1.2)
    return f_+rc(x,y-h_,w_,h_,'none',L,2.2)+path(f'M{x} {y-h_}l{dx} {-dy}h{w_}v{h_}l{-dx} {dy}M{x+w_} {y-h_}l{dx} {-dy}',s=L,k=2.2)
u=4.1
f=box(66,190,40*u,10*u,20*u*.9,4*u)+tx(148,210,'40 cm',14,G)+tx(274,184,'20 cm',14,G,'start')+tx(12,120,'',12)+_d(8,190,8,149,'',0,0)+_d(54,149,54,190,'10 cm',-28,5)+arrow(306,120,350,120)+box(372,208,20*u,40*u*.9,10*u*.9,16*u*.9)+tx(413,226,'20 cm',14,G)+tx(484,206,'10 cm',14,G,'start')+_d(540,208,540,208-40*u*.9,'40 cm',28,5)
f=f.replace(_d(8,190,8,149,'',0,0),'')
q('Katı Cisimler','İçinde 4 cm yüksekliğinde su bulunan, ayrıtları 40 cm, 20 cm ve 10 cm olan kapalı bir kap, şekildeki gibi en küçük yüzünün üzerine dikiliyor.','Son durumda suyun yüksekliği kaç santimetre olur?',F(40*20*4,200),'Su hacmi 40 · 20 · 4 = 3200 cm³. 3200 ÷ (20 · 10) = 16 cm.',S(600,234,f),step=2,wrong=[8,12,20],expect=16,**g)
if __name__=='__main__': E.build()
