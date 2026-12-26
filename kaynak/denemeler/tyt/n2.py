from lib2 import *
E=Ex(2,'Orta','#E8780F',8); q=E.q; g=dict(geo=True)
# 1 nota
def nota(x,y,t):
    s=f'<ellipse cx="{x}" cy="{y}" rx="8" ry="6" transform="rotate(-20 {x} {y})" fill="{"#fff" if t==2 else L}" stroke="{L}" stroke-width="2.2"/>'+ln(x+7.5,y-3,x+7.5,y-42,L,2.2)
    for i in range({2:0,4:0,8:1,16:2}[t]): s+=path(f'M{x+7.5} {y-42+i*11}q2 10 11 14q4 6 0 13q0-9-11-14z',L,L,1)
    return s
f=''.join(nota(60+i*110,50,t)+tx(63+i*110,82,l,14,G) for i,(t,l) in enumerate(((2,'1/2'),(4,'1/4'),(8,'1/8'),(16,'1/16'))))
f+=''.join(ln(20,118+i*11,480,118+i*11,'#999',1) for i in range(5))+ln(20,118,20,162,L,3)+ln(480,118,480,162,L,3)+''.join(nota(x,y,t) for x,y,t in((55,151,4),(110,146,8),(160,140,8),(215,151,8),(265,146,16)))+rc(320,112,140,56,TA,T,2,6)+tx(390,147,'?',24,G)
r=1-(F(1,4)+3*F(1,8)+F(1,16))
q('Rasyonel Sayılar','Şekilde dört notanın süresi verilmiştir. Bir ölçüdeki notaların sürelerinin toplamı 1 olmalıdır. Alttaki ölçünün bir kısmı silinmiştir.','Silinen kısımda yalnız 1/16’lık notalar olduğuna göre bunlar kaç tanedir?',r*16,'1/4 + 3 · 1/8 + 1/16 = 11/16. Kalan 5/16, yani 5 nota.',S(500,176,f),wrong=[3,4,6,7],expect=5)
# 2 katlama
f=rc(10,10,150,100,A)+ln(85,10,85,110,GR,1.6,'6 4')+arrow(180,60,225,60)+rc(245,10,75,100,A)+ln(245,60,320,60,GR,1.6,'6 4')+rc(248,13,75,100,'none',L,1.4)+arrow(343,60,388,60)+rc(408,35,75,50,A)+''.join(rc(408+i*2.5,35+i*2.5,75,50,'none',L,1.2) for i in(1,2,3))+tx(85,136,'başlangıç',13,'#222')+tx(284,136,'1 katlama',13,'#222')+tx(449,136,'2 katlama',13,'#222')
q('Üslü Sayılar','Kalınlığı 2⁻³ mm, bir yüzünün alanı 2¹⁰ cm² olan ince bir metal levha, her seferinde ortadan ikiye katlanıyor. Katlama sırasında arada boşluk kalmıyor.','Kalınlık 8 mm olduğunda üstte görünen yüzün alanı kaç santimetrekaredir?',2**10/2**6,'Kalınlık 2⁻³’ten 2³’e, 2⁶ katına çıkar. Alan 2¹⁰ ÷ 2⁶ = 2⁴ = 16 cm².',S(500,144,f),o=['4','8','16','32','64'],fix=True) if 0 else q('Üslü Sayılar','Kalınlığı 2⁻³ mm, bir yüzünün alanı 2¹⁰ cm² olan ince bir levha, her seferinde ortadan ikiye katlanıyor. Katlama sırasında arada boşluk kalmıyor.','Kalınlık 8 mm olduğunda üstte görünen yüzün alanı kaç santimetrekaredir?','2⁴','Kalınlık 2⁻³’ten 2³’e, 2⁶ katına çıkar. Alan 2¹⁰ ÷ 2⁶ = 2⁴ cm².',S(500,144,f),o=['2³','2⁴','2⁵','2⁶','2⁷'],fix=True)
# 3 köklü A kâğıdı
h=150; w=h/math.sqrt(2)
f=rc(20,10,w,h,A)+tx(20+w/2,90,'72√2 cm²',14)+arrow(w+40,85,w+90,85)+rc(w+110,10,w,h,A)+rc(2*w+110,10,w,h,TA,L)
s_=6*math.sqrt(2); assert abs(s_*s_*math.sqrt(2)-72*math.sqrt(2))<1e-9
q('Köklü Sayılar','Bir defter yaprağının uzun kenarı, kısa kenarının √2 katıdır ve alanı 72√2 cm²’dir. Bu yapraktan iki tanesi uzun kenarları boyunca yan yana yapıştırılıyor.','Oluşan dikdörtgenin çevresi kaç santimetredir?','24 + 24√2','√2 · a² = 72√2 → a = 6√2, uzun kenar 12. Yeni kenarlar 12√2 ve 12; çevre 24 + 24√2.',S(3*w+130,170,f),o=['24√2','24 + 12√2','12 + 24√2','24 + 24√2','48 + 24√2'],fix=True)
# 4 sayı doğrusu
X=lambda v:250+v*150
f=ln(20,50,480,50,'#222',2.2)+pg([(488,50),(476,44),(476,56)],'#222','#222',1)+''.join(ln(X(v),43,X(v),57,'#222',2)+tx(X(v),78,str(v).replace('-','−'),14,'#222') for v in(-1,0,1))+''.join(ci(X(v),50,6,T,G)+tx(X(v),30,n,17,G) for v,n in((-.7,'a'),(.5,'b'),(1.35,'c')))
E.onc('Gerçel Sayılar','a, b ve c gerçel sayılarının sayı doğrusundaki yerleri şekilde gösterilmiştir.',['a + c &gt; 1','a · c &lt; b','b² &lt; c'],[2,3],'a · c negatif, b pozitiftir. 0 &lt; b &lt; 1 için b² &lt; 1 &lt; c. a = −0,9 ve c = 1,1 olabildiğinden I kesin değildir.',ask='ifadelerinden hangileri her zaman doğrudur?',fig=S(500,90,f))
# 5 toplama
D=[['','A','B','4'],['+','3','B','A'],['','6','0','6']]
f=rc(10,6,230,166,'#fffdf5','#c9b98f',2,8)+''.join(tx(50+j*50,48+i*46+(8 if i==2 else 0),c,28,(G if c in 'AB' else L) if c else L) for i,r_ in enumerate(D) for j,c in enumerate(r_) if c)+ln(30,112,222,112,L,2.5)
v=[(a,b) for a in range(1,10) for b in range(1,10) if 100*a+10*b+4+300+10*b+a==606]; assert v==[(2,5)]
q('Basamak Kavramı','Bir öğrencinin defterindeki doğru yapılmış toplama işlemi şekilde verilmiştir. A ve B birer rakamdır.','Buna göre A · B kaçtır?',10,'Birler: 4 + A = 6 → A = 2. Onlar: 2B = 10 → B = 5. Yüzler: 1 + 2 + 3 = 6 sağlanır.',S(250,178,f),wrong=[6,8,12,14],step=2)
# 6 barkod
ds='479A35'; r_=random.Random(3); x=40; f=''
while x<400: w_=r_.choice((2,3,5,7)); f+=rc(x,10,w_,84,'#111','#111',0); x+=w_+r_.choice((2,3,5))
f=rc(24,2,390,124,'#fff',GR,1.5,6)+f+''.join(tx(70+i*60,118,c,22,G if c=='A' else L) for i,c in enumerate(ds))
v=[a for a in range(10) if (4+9+3+3*(7+a+5))%10==0]
q('Bölünebilme','Altı basamaklı bir barkodda soldan 1, 3 ve 5. rakamların toplamına, 2, 4 ve 6. rakamların toplamının 3 katı ekleniyor. Sonuç 10’a tam bölünürse barkod geçerlidir.','Şekildeki barkod geçerli olduğuna göre A kaçtır?',v[0],'(4 + 9 + 3) + 3(7 + A + 5) = 52 + 3A; 3A’nın birler basamağı 8 → A = 6.',S(438,130,f),wrong=[4,5,8,2],expect=6)
assert len(v)==1
# 7 ağaç lamba
X=lambda m:40+m*19
f=rc(20,96,500,12,'#6b7280','#6b7280')+''.join(ln(X(m),96,X(m),70,W1,4)+ci(X(m),58,15,'#8fd3a8',Y) for m in(6,12,18))+''.join(ln(X(m),96,X(m),40,'#555',3)+ln(X(m),40,X(m)+14,40,'#555',3)+ci(X(m)+16,44,5,'#ffd84d',G,1.5) for m in(8,16))+''.join(rc(X(m)-14,80,28,5,W2,W1,1.3)+ln(X(m)-10,85,X(m)-10,96,W1,2.5)+ln(X(m)+10,85,X(m)+10,96,W1,2.5) for m in(0,24))
f+=_ if 0 else ''; f+=dim(X(0),124,X(6),124,'6 m',0,18)+dim(X(8),124,X(16),124,'8 m',0,18)
tr=len([m for m in range(0,241) if m%6==0 and m%8]); 
q('EBOB – EKOK','240 metrelik bir yolun başından başlanarak sonuna kadar her 6 metrede bir ağaç, her 8 metrede bir lamba yeri işaretleniyor. İki işaretin çakıştığı yerlere ağaç ve lamba yerine bank konuyor.','Yolun başı ve sonu da işaretlendiğine göre yola kaç ağaç dikilir?',tr,'Ağaç işareti 240/6 + 1 = 41, ortak işaret 240/24 + 1 = 11. 41 − 11 = 30.',S(545,150,f),wrong=[31,40,41,29],expect=30)
# 8 puan
X=lambda v:40+v*44
f=rc(20,30,480,46,W2,W1,2,6)+''.join(ln(X(i),30,X(i),40,W1,2)+tx(X(i),96,i,13,'#222') for i in range(11))+ln(X(6),24,X(6),82,R,3)+tx(X(6),18,'hedef',13,R)+ci(X(3),54,13,M,L)+ci(X(3),54,5,'#fff',L,1.5)
v=[x for x in range(11) if 20-4*3+20-4*abs(x-6)==24]
q('Mutlak Değer','Bir masa oyununda x noktasında duran pul, 20 − 4 · |x − 6| puan kazandırıyor. Selin’in ilk pulu şekildeki gibi 3 noktasında durmuştur.','Selin’in iki pulla topladığı puan 24 olduğuna göre ikinci pul en çok hangi sayının üzerinde durmuş olabilir?',max(v),'İlk pul 8 puan, ikincisi 16 puan: |x − 6| = 1 → x = 5 veya 7.',S(520,104,f),wrong=[5,6,8,9],expect=7)
# 9 ayakkabı
f=rc(40,96,420,40,'#ffe9a8',W1,2,3)+''.join(ln(50+i*13.3,96,50+i*13.3,96+(16 if i%5==0 else 9),W1,1.4)+(tx(50+i*13.3,128,i,12,'#222') if i%5==0 else '') for i in range(31))
f+=path('M54 86C46 60 60 44 92 50C140 60 190 58 250 44C310 32 372 34 382 62C388 80 366 90 330 90C250 92 220 78 160 84C120 90 70 96 54 86Z','#f1c9a5','#b98a62',2)+''.join(ci(x,y,r,'#f1c9a5','#b98a62',1.8) for x,y,r in((386,50,11),(384,69,8),(376,83,7)))+tx(215,72,'L cm',15,L)
v=[N for N in range(20,60) if F(47,2)<=F(2*N,3)-2<=28]
q('Basit Eşitsizlikler','Bir ayakkabı mağazasında ayak uzunluğu L santimetre olan birinin ayakkabı numarası N = 3/2 · (L + 2) bağıntısıyla hesaplanıyor. Bir takımdaki oyuncuların ayak uzunlukları 23,5 cm ile 28 cm arasındadır (sınırlar dâhil).','Bu oyuncular için hesaplanan N değeri kaç farklı tam sayı olabilir?',len(v),'23,5 ≤ L ≤ 28 → 25,5 ≤ L + 2 ≤ 30 → 38,25 ≤ N ≤ 45. Tam sayılar 39, 40, …, 45: 7 tane.',S(500,142,f),wrong=[4,5,6,8],expect=7)
# 10
u=15; a,b=8,6
f=rc(20,10,a*u*1.2,a*u*1.2,A)+rc(20+a*u*1.2,10+(a-b)*u*1.2,b*u*1.2,b*u*1.2,TA,G)+dim(20,170,20+14*u*1.2,170,'14 cm',0,19)
v=[(a_,b_) for a_ in range(1,14) for b_ in range(1,a_) if a_+b_==14 and a_*a_+b_*b_==100]; assert v==[(8,6)]
q('Çarpanlara Ayırma','Büyüklükleri farklı iki kare, tabanları aynı doğru üzerinde olacak şekilde yan yana çizilmiştir. Karelerin alanları toplamı 100 cm²’dir.','Karelerin alanları farkı kaç santimetrekaredir?',28,'a + b = 14, a² + b² = 100 → ab = 48; (a − b)² = 100 − 96 = 4. Fark 14 · 2 = 28.',S(300,196,f),wrong=[14,24,36,48],step=4,expect=(a+b)*(a-b))
# 11
def tart(x,l,t):
    c={'A':(M,'#fff'),'B':(T,L),'C':(Y,'#fff')}; s=rc(x,90,150,14,'#dfe3ee',L,2,4)+rc(x+20,104,110,40,'#eef1f8',L,2,8)+rc(x+42,112,66,24,'#223','#223',1,4)+tx(x+75,130,t,15,'#7dffb0')
    for i,n in enumerate(l): s+=rc(x+16+i*62,42,54,48,*[c[n][0]],L,2,4)+tx(x+43+i*62,74,n,20,c[n][1])
    return s
q('Denklem Çözme','A, B ve C kutuları ikişer ikişer tartılmış ve tartının gösterdiği değerler şekilde verilmiştir.','En ağır kutu kaç kilogramdır?',14,'Toplanırsa 2(A + B + C) = 60 → 30. A = 9, B = 7, C = 14.',S(530,150,tart(5,'AB','16 kg')+tart(190,'BC','21 kg')+tart(375,'AC','23 kg')),wrong=[9,11,12,16],expect=30-16)
# 12
f=venn(['?','?','?','5'],('Müze','Kule'),320)
k=(37-5)//4
q('Kümeler','37 kişilik bir turda müzeye girenlerin yarısı kuleye de çıkmış, kuleye çıkanların ise 1/3’ü müzeye de girmiştir. 5 kişi ikisine de katılmamıştır.','Yalnız kuleye çıkan kaç kişi vardır?',2*k,'Ortak k ise müze 2k, kule 3k; birleşim 4k = 32 → k = 8. Yalnız kule 2k = 16.',f,wrong=[8,12,24],step=2,expect=16)
# 13
ppl=[('Asya',1,0,0),('Bora',1,1,1),('Ceren',0,1,0),('Deniz',1,0,1),('Emre',0,1,1)]
ok=[n for n,p,s_,t_ in ppl if p and (not t_ or s_)]; assert ok==['Asya','Bora']
f=table([['','p','q','r']]+[[n]+['Doğru' if v else 'Yanlış' for v in vs] for n,*vs in ppl])
q('Mantık','Bir binanın kapısı, p ∧ (r ⇒ q) önermesi doğru olduğunda açılmaktadır.<br>p: “Kart okutuldu.” &nbsp; q: “Şifre girildi.” &nbsp; r: “Saat 20.00’den sonra.”','Tabloya göre kapı kimlere açılır?','Asya ve Bora','p yanlışsa açılmaz (Ceren, Emre). Deniz’de r doğru, q yanlış: r ⇒ q yanlış.',f,o=['Yalnız Bora','Asya ve Bora','Asya ve Deniz','Bora ve Deniz','Asya, Bora, Deniz'],fix=True)
E.Q[-1]['o']=['Yalnız Bora','Asya, Bora','Asya, Deniz','Bora, Deniz','Bora, Emre']
# 14
f=''.join(arrow(x,50,x+42,50) for x in(48,200,352))+tx(30,57,'x',20)+rc(92,16,106,68,A,L,2.5,12)+tx(145,46,'f',20)+tx(145,70,'2x + 1',14,'#222')+rc(244,16,106,68,TA,G,2.5,12)+tx(297,57,'g',22,G)+tx(446,57,'6x − 2',18)
q('Fonksiyonlar','İki makineden birincisi f, ikincisi g işlemini yapıyor. Birinciden çıkan sayı doğrudan ikinciye giriyor. Birinciye giren x sayısı, ikinciden 6x − 2 olarak çıkıyor.','g makinesine tek başına 4 sayısı atılırsa hangi sayı çıkar?',7,'g(2x + 1) = 6x − 2 = 3(2x + 1) − 5 → g(x) = 3x − 5, g(4) = 7.',S(500,96,f),wrong=[5,9,10,22],expect=3*4-5)
# 15
cnt={1:2,2:3,3:1,4:2,5:0,6:1}
f=ln(30,150,390,150,L,2.5)+''.join(tx(60+(k-1)*58,172,k,14,'#222')+''.join(ci(60+(k-1)*58,134-i*27,10,T,G) for i in range(c)) for k,c in cnt.items())+tx(210,196,'Okunan kitap sayısı',13)
d=[k for k,c in cnt.items() for _ in range(c)]; n_=30-sum(d); d2=sorted(d+[n_]); assert n_==5
q('Veri Analizi','9 öğrencinin bir ayda okuduğu kitap sayıları nokta grafiğinde gösterilmiştir. Her nokta bir öğrencidir. Onuncu öğrencinin verisi eklenince aritmetik ortalama 3 olmuştur.','On öğrencinin verisinin medyanı (ortancası) kaçtır?',F(d2[4]+d2[5],2),'Toplam 25, onuncu veri 5. Sıralı veride 5. ve 6. değer 2 ve 3; medyan 2,5.',S(420,204,f),step=F(1,2),wrong=[2,3],expect=F(5,2))
# 16
def pil(x,n,t):
    w_=n*30+22; return rc(x,8,w_,96,'#fff',L,2.2,8)+''.join(rc(x+12+i*30,34,22,58,M if i%2 else T,L,1.5,3)+rc(x+18+i*30,27,10,7,'#999',L,1.2) for i in range(n))+tx(x+w_/2,130,t,15,G)
v=min((60*a+90*b,a,b) for a in range(20) for b in range(20) if 3*a+5*b==28); 
q('Sayı Problemleri','Bir markette piller yalnız 3’lü ve 5’li paketler hâlinde satılmaktadır.','Tam 28 pil almak isteyen biri en az kaç TL öder?',v[0],'3a + 5b = 28 → (1, 5) ve (6, 2). Ücretler 60 + 450 = 510 TL ve 540 TL; en azı 510.',S(420,138,pil(40,3,'60 TL')+pil(220,5,'90 TL')),step=30,wrong=[504,540,560],expect=510)
# 17
f=rc(10,92,560,12,'#6b7280','#6b7280')+rc(20,36,96,46,M,L,2,8)+''.join(rc(28+i*21,43,16,16,'#dff0fb',L,1.2,2) for i in range(4))+''.join(ci(x,84,9,'#333','#111') for x in(42,96))+tx(68,26,'? yolcu',14,G)+arrow(124,66,160,66)
for i in range(3): f+=ln(200+i*130,92,200+i*130,36,'#555',3)+rc(178+i*130,14,44,24,TA,T,2,4)+tx(200+i*130,31,f'{i+1}.',14,G)+tx(200+i*130,126,'yarısı iner',12.5,'#222')+tx(200+i*130,144,'4 kişi biner',12.5,'#222')
f+=tx(530,72,'10 yolcu',14,G)
x=10
for _ in range(3): x=(x-4)*2
q('Sayı Problemleri','Bir otobüs üç durakta duruyor. Her durakta önce otobüstekilerin yarısı iniyor, sonra 4 kişi biniyor. Üçüncü duraktan 10 yolcuyla ayrılıyor.','Otobüste ilk durağa gelmeden önce kaç yolcu vardı?',x,'Geriye doğru: (10 − 4) · 2 = 12, (12 − 4) · 2 = 16, (16 − 4) · 2 = 24.',S(580,152,f),wrong=[16,20,28,32],step=4,expect=24)
# 18
def sur(x,lev,t): return path(f'M{x} 10h80v14l-8 8v80a8 8 0 0 1-8 8h-48a8 8 0 0 1-8-8V32l-8-8z','#fff',L,2.2)+rc(x+11,116-lev,58,lev,'#bfe0f5','none',0,5)+rc(x-25,122,130,10,'#dfe3ee',L,2,3)+rc(x-5,132,90,34,'#eef1f8',L,2,6)+tx(x+40,155,t,15,G)
q('Kesir Problemleri','Ağzına kadar su dolu bir sürahi 1800 g gelmektedir. Suyun 2/5’i boşaltılınca sürahi tartıda 1200 g gelmiştir.','Suyun yarısı dolu olan aynı sürahi kaç gram gelir?',300+750,'Suyun 2/5’i 600 g → su 1500 g, sürahi 300 g. 300 + 750 = 1050 g.',S(420,172,sur(60,84,'1800 g')+sur(260,50,'1200 g')),step=50,wrong=[900,1000,1100,1150])
E.Q[-1]['ask']='Yarısına kadar su dolu olan aynı sürahi kaç gram gelir?'
# 19
X=lambda a:60+a*13
f=''
for i,(t,ah,bh) in enumerate((('Geçmiş','b','8'),('Bugün','a','b'),('Gelecek','29','a'))):
    x=20+i*170; f+=rc(x,8,150,112,[ '#fff',A,'#fff'][i],L,2,10)+tx(x+75,32,t,14)+tx(x+14,64,'Ahmet',14,'#222','start',400)+tx(x+136,64,ah,18,G,'end')+tx(x+14,98,'Berk',14,'#222','start',400)+tx(x+136,98,bh,18,M,'end')
v=[(a,b) for a in range(1,60) for b in range(1,a) if b-8==a-b==29-a]; assert v==[(22,15)]
q('Yaş Problemleri','Ahmet, Berk’in bugünkü yaşındayken Berk 8 yaşındaydı. Berk, Ahmet’in bugünkü yaşına geldiğinde ise Ahmet 29 yaşında olacaktır.','Ahmet ile Berk’in bugünkü yaşları toplamı kaçtır?',37,'Yaş farkı d ise 8, 8 + d, 8 + 2d, 8 + 3d = 29 → d = 7. Yaşlar 22 ve 15.',S(530,128,f),wrong=[30,35,44],step=2)
# 20
f=table([['','6 kişilik tarif','Evdeki malzeme'],['Un','300 g','900 g'],['Süt','400 mL','1000 mL'],['Yumurta','3 adet','8 adet']])
q('Oran – Orantı','Bir krep tarifinde 6 kişi için gereken malzemeler ve Elif’in evindeki malzemeler tabloda verilmiştir.','Elif bu tarifle en çok kaç kişilik krep yapabilir?',min(900*6//300,1000*6//400,8*6//3),'Un 18, süt 15, yumurta 16 kişiye yeter. En çok 15 kişilik yapılır.',f,wrong=[12,16,18],expect=15)
# 21
P=[('Isıtma',50,T,L),('Mutfak',30,M,'#fff'),('Aydınlatma',20,'#ffd84d',L)]; x=20; f=''
for n,p,c,tc in P: f+=rc(x,14,p*5,56,c,L,2)+tx(x+p*2.5,40,n,13,tc)+tx(x+p*2.5,60,f'%{p}',14,tc); x+=p*5
f+=tx(145,104,'%20 azaltılacak',13,G)+tx(470,104,'%10 azaltılacak',13,G)+arrow(145,90,145,74,G,2)+arrow(470,90,470,74,G,2)
q('Yüzde Problemleri','Bir evin elektrik tüketiminin dağılımı şekilde verilmiştir. Ev sahibi ısıtma ve aydınlatma için kullandığı elektriği şekildeki oranlarda azaltacak, mutfak tüketimini değiştirmeyecektir.','Evin toplam elektrik tüketimi yüzde kaç azalır?',50*F(20,100)+20*F(10,100),'50’nin %20’si 10, 20’nin %10’u 2 → toplam %12.',S(545,114,f),pre='%',wrong=[10,14,15,30],expect=12)
# 22
f=rc(20,8,400,120,R,'#a82222',3,12)+tx(220,62,'3 AL 2 ÖDE',40,'#fff')+rc(110,84,220,30,'#ffd84d','#a82222',2,6)+tx(220,105,'Etiket fiyatı değişmez',14,'#222')
q('Kâr – Zarar Problemleri','Bir mağaza, bir gömleğin etiket fiyatını alış fiyatının %80 fazlası olarak belirlemiştir. Kampanyada 3 gömlek alan müşteri, 2 gömleğin etiket fiyatını ödemektedir.','Kampanyayla satılan 3 gömlekten elde edilen kâr yüzde kaçtır?',F(360-300,300)*100,'Alış 100 ise maliyet 300, gelir 2 · 180 = 360. Kâr 60/300 = %20.',S(440,136,f),pre='%',step=5,wrong=[10,30,40],expect=20)
# 23
def sis(x,t1,t2,lv,c=OR): return path(f'M{x+22} 8h26v18q22 8 22 26v78a8 8 0 0 1-8 8h-54a8 8 0 0 1-8-8V52q0-18 22-26z','#fff',L,2.2)+rc(x+3,135-lv,64,lv,c,'none',0,5)+tx(x+35,112,t1,14)+tx(x+35,160,t2,12.5,'#222')
f=sis(30,'%80','500 mL',80)+arrow(120,80,190,80)+tx(155,66,'x mL dök',12.5,G)+sis(210,'%80','',55)+arrow(300,80,370,80)+tx(335,66,'x mL su',12.5,M)+sis(390,'%60','500 mL',80,'#ffe0b8')
q('Karışım Problemleri','Alkol oranı %80 olan 500 mL kolonyanın bir kısmı dökülüyor ve yerine dökülen miktar kadar su ekleniyor. Son durumda alkol oranı %60 oluyor.','Dökülen kolonya kaç mililitredir?',500-F(300*100,80),'Alkol 300 mL kalmalı: 0,80 · (500 − x) = 300 → x = 125.',S(490,168,f),step=25,wrong=[100,150,200],expect=125)
# 24
f=path('M190 104V52q0-34 34-34h180q34 0 34 34v52z','#b9bfca','#777',2)+rc(10,104,560,7,'#6b7280','#6b7280')+''.join(rc(x,66,46,32,c,L,2,5)+ci(x+11,101,5,'#333')+ci(x+35,101,5,'#333') for x,c in((20,A),(70,A),(120,T)))+dim(20,128,166,128,'?',0,18)+dim(190,128,438,128,'400 m',0,18)+arrow(172,82,186,82,G)
q('Hız Problemleri','Sabit hızla giden bir tren, ray kenarındaki bir direğin önünden 10 saniyede geçiyor. Aynı tren, 400 m uzunluğundaki tünele girmeye başladıktan 30 saniye sonra tünelden tamamen çıkıyor.','Trenin uzunluğu kaç metredir?',400/2,'Uzunluk 10v; 10v + 400 = 30v → v = 20 m/sn, uzunluk 200 m.',S(580,152,f),step=20,wrong=[150,160,240,250],expect=200)
# 25
f=''.join(rc(120+i*46,30,46,34,M if i<8 else '#fff','#fff',2)+tx(143+i*46,22,i+1,12,'#222') for i in range(8))+''.join(rc(120+i*46,70,46,34,T,'#fff',2) for i in range(5,8))+tx(108,52,'Ali',15,M,'end')+tx(108,92,'Berk',15,G,'end')+tx(60,22,'Gün',13,'#222')+rc(120,30,368,74,'none',L,2)
assert F(8,10)+3*F(1,15)==1
q('İşçi – Havuz Problemleri','Bir evi Ali tek başına 10 günde, Berk tek başına 15 günde boyayabilmektedir. Ev 8 günde boyanmış; ustaların çalıştığı günler çizelgede gösterilmiştir. 8000 TL’lik ücret, yapılan iş oranında paylaşılacaktır.','Berk kaç TL almalıdır?',8000*F(3,15),'Berk 3 günde işin 3/15 = 1/5’ini yapar: 8000 ÷ 5 = 1600 TL.',S(510,112,f),step=200,wrong=[2000,2400,3000],expect=1600)
# 26
c=(130,108); f=wedge(*c,95,-30,90,T)+wedge(*c,95,90,180,M)+wedge(*c,95,180,240,Y)+wedge(*c,95,240,330,'#ffd84d')+tx(174,84,'Kira',14)+tx(174,102,'120°',13)+tx(92,62,'Gıda',14,'#fff')+tx(92,80,'90°',13,'#fff')+tx(82,134,'Fatura',12,'#fff')+tx(84,150,'60°',12,'#fff')+tx(142,164,'Diğer',14)+tx(142,182,'90°',13)
q('Grafik Problemleri','Aylık geliri 36 000 TL olan bir ailenin gelirini harcama biçimi daire grafiğinde verilmiştir. Kira %25 artınca aile, aradaki farkı yalnız “diğer” harcamalarından kısarak karşılamıştır.','Yeni duruma göre çizilen grafikte “diğer” diliminin açısı kaç derece olur?',90-120*F(25,100),'Kiranın açısı 120° + 30° = 150° olur. Diğer 90° − 30° = 60°.',S(260,212,f),step=5,wrong=[45,75,80],expect=60)
# 27
X=lambda t:70+t*17; Yy=lambda v:200-v*1.9
f=axes(70,200,X(21.5),14,'Süre (dk)','Su (litre)')+''.join(ln(70,Yy(v),X(20),Yy(v),'#dfe4f5',1)+tx(62,Yy(v)+5,v,13,'#222','end') for v in(10,30,50,90))+ln(X(20),200,X(20),Yy(50),GR,1.3,'5 4')+tx(X(20),219,20,13,'#222')+ln(X(0),Yy(90),X(20),Yy(30),M,4)+ln(X(0),Yy(10),X(20),Yy(50),T,4)+tx(X(6),Yy(82)+2,'A deposu',14,M,'start')+tx(X(2),Yy(26),'B deposu',14,G,'start')
q('Grafik Problemleri','Sabit hızla boşalan A deposu ile sabit hızla dolan B deposundaki su miktarları grafikte verilmiştir.','Kaçıncı dakikada iki depodaki su miktarı eşit olur?',F(80,5),'A dakikada 3 L azalır, B 2 L artar. 90 − 3t = 10 + 2t → t = 16.',S(530,226,f),step=1,wrong=[12,15,18],expect=16)
# 28 takvim
f=rc(20,6,300,200,'#fff',L,2.2,10)+path('M20 40V16a10 10 0 0 1 10-10H310a10 10 0 0 1 10 10V40Z',R,L)+tx(170,29,'TAKVİM',16,'#fff')+''.join(tx(20+(j+.5)*300/7,60,d_,11.5,'#555') for j,d_ in enumerate(('Pt','Sa','Ça','Pe','Cu','Ct','Pz')))
for i in range(5):
    for j in range(7): f+=rc(24+j*42,66+i*27,38,23,'#f3f5fd','none',0,4)
f+=rc(24+3*42-3,66+54-3,86,56,'none',T,3.5,6)
v=[x for x in range(1,23) if 4*x+16==80]; assert v==[16]
q('Rutin Olmayan Problemler','Bir takvim yaprağında alt alta iki hafta üzerinden, şekildeki gibi 2 × 2’lik bir kare çerçeve seçiliyor. Çerçevenin içindeki dört tarihin toplamı 80’dir.','Çerçevedeki en büyük tarih kaçtır?',24,'x + (x + 1) + (x + 7) + (x + 8) = 80 → x = 16. En büyüğü 24.',S(340,212,f),wrong=[16,17,22,23,25])
# 29 araba
f=rc(20,20,300,140,'#eef1f8',L,2.5,34)+rc(90,34,34,112,'#cfe6f7',L,1.5,8)+rc(270,40,20,100,'#cfe6f7',L,1.5,6)+''.join(rc(x,y,40,32,c,L,2,8) for x,y,c in((140,40,'#fff'),(140,108,T),(210,34,'#fff'),(210,74,'#fff'),(210,114,'#fff')))+ci(133,124,11,'none',L,3)+tx(360,130,'Turuncu: sürücü',14,G,'start')+arrow(80,90,40,90)
from itertools import permutations as pm
v=sum(1 for p in pm('MBKDC') if p[0] in 'MB' and p[1]!='C')
q('Sayma','Anne, baba, iki yetişkin arkadaşları ve bir çocuk, planı verilen beş kişilik arabayla yola çıkacaktır. Arabayı yalnız anne ya da baba kullanabilmekte, çocuk ön koltuğa oturmamaktadır.','Bu beş kişi arabaya kaç farklı şekilde oturabilir?',v,'Sürücü 2, ön koltuk 3 (kalan yetişkinler), arka 3! = 6 → 36.',S(500,176,f),wrong=[24,30,48],step=12,expect=36)
# 30 galton
f=''; Pn=[(250,34)]; 
nodes={0:[250],1:[180,320],2:[110,250,390]}; ys={0:36,1:86,2:136}
for l in(0,1):
    for i,x in enumerate(nodes[l]): f+=ln(x,ys[l],nodes[l+1][i],ys[l+1],GR,9)+ln(x,ys[l],nodes[l+1][i+1],ys[l+1],GR,9)
bx=[40,180,320,460]
for i,x in enumerate(nodes[2]): f+=ln(x,136,bx[i],182,GR,9)+ln(x,136,bx[i+1],182,GR,9)
f+=ln(250,8,250,36,GR,9)+''.join(ci(x,ys[l],8,'#fff',L) for l in nodes for x in nodes[l])+''.join(path(f'M{x-30} 184v38h60v-38',TA if n!='B' else OR,L,2.4)+tx(x,211,n,18) for x,n in zip(bx,'ABCD'))+ci(250,10,8,R,L,1.5)
f='<g transform="translate(0,6)">'+f+'</g>'
q('Olasılık','Üstten bırakılan bir bilye, her ayrımda eşit olasılıkla sağa ya da sola giderek dört kutudan birine düşmektedir.','Bilyenin B kutusuna düşme olasılığı kaçtır?','3/8','Üç ayrımda 2³ = 8 eş olası yol vardır, 3’ü B’ye gider.',S(500,232,f),o=['1/8','1/4','1/3','3/8','1/2'],fix=True)
# 31 katlama
th=math.radians(55); H_=74; x0=150; E1=(x0,150); F1=(x0+H_/math.tan(th),150-H_)
def refl(p):
    dx,dy=F1[0]-E1[0],F1[1]-E1[1]; L2=dx*dx+dy*dy; t_=((p[0]-E1[0])*dx+(p[1]-E1[1])*dy)/L2; q_=(E1[0]+t_*dx,E1[1]+t_*dy); return (2*q_[0]-p[0],2*q_[1]-p[1])
R1,R2=refl((x0+215,150)),refl((x0+215,76))
f=pg([(10,76),F1,E1,(10,150)],A,L,2.4)+pg([E1,F1,R2,R1],TA,G,2.4)+ln(*E1,x0+190,150,GR,1.5,'6 4')+ln(*F1,x0+190,76,GR,1.5,'6 4')+ln(*E1,*F1,R,3)+ang(E1,0,55,30,'55°',50)+ang(E1,110,180,24,'x',38)
f=f'<svg viewBox="0 -78 360 240" width="360" height="240">{f}</svg>'
print('katlama',[round(t) for t in R1+R2])
q('Doğruda Açılar','Kenarları paralel bir kâğıt şerit, kırmızı çizgi boyunca katlanmıştır. Kesikli çizgiler şeridin katlanmadan önceki yerini göstermektedir.','Buna göre x açısı kaç derecedir?',180-110,'Katlamada açı korunur: 55° + 55° + x = 180° → x = 70°.',f,step=5,wrong=[55,60,80],expect=70,**g)
# 32
al=70 
# AB=AC, BAD=40, AD=AE ; EDC=20
b_=50; k=230; Bp=(0,0); Ap=(k/2,k/2*math.tan(math.radians(b_))); Cp=(k,0)
A_ang=80; dirAB=math.radians(180+b_); dAD=dirAB+math.radians(40); t_=Ap[1]/-math.sin(dAD); Dp=(Ap[0]+t_*math.cos(dAD),0)
dAC=math.radians(-b_); Ep=(Ap[0]+t_*math.cos(dAC),Ap[1]+t_*math.sin(dAC))
aa=lambda o,p:math.degrees(math.atan2(p[1]-o[1],p[0]-o[0])); edc=aa(Dp,Ep)-aa(Dp,Cp); print('EDC',edc)
k=1.35; T_=lambda p:(40+p[0]*k,218-p[1]*k); A1,B1,C1,D1,E1=map(T_,(Ap,Bp,Cp,Dp,Ep))
f=pg([B1,A1,C1],TA,L,2.5)+ln(*A1,*D1,L,2.3)+ln(*D1,*E1,L,2.3)+ang(A1,aa(Ap,Bp)%360,aa(Ap,Dp)%360,34,'40°',52)+ang(D1,0,edc,40,'x',56)+tx(A1[0],A1[1]-8,'A',15)+tx(B1[0]-13,B1[1]+6,'B',15)+tx(C1[0]+13,C1[1]+6,'C',15)+tx(D1[0],D1[1]+20,'D',15)+tx(E1[0]+14,E1[1],'E',15)
q('Üçgende Açılar','ABC üçgeninde |AB| = |AC| ve |AD| = |AE|’dir. D noktası [BC], E noktası [AC] üzerindedir. m(∠BAD) = 40°’dir.','Buna göre m(∠EDC) = x kaç derecedir?',round(edc),'∠ADC = β + 40 ve ∠AED = β + x. |AD| = |AE| → ∠ADE = β + x; β + 40 = β + 2x → x = 20°.',S(400,246,f),step=5,wrong=[15,30,40],expect=20,**g)
# 33 dolap
u=.72; w_,h_=70*u,240*u; t_=math.radians(24)
def rot(x,y,ox,oy): return (ox+x*math.cos(t_)+y*math.sin(t_)*1,oy-(y*math.cos(t_)-x*math.sin(t_)*-1)) 
f=ground(20,470,214)+rc(60,214-h_,w_,h_,W2,W1,2.2)+ci(60+w_-9,214-h_/2,3,L)+dim(60,214-h_-10,60+w_,214-h_-10,'70 cm',0,-8)+dim(128,214-h_,128,214,'240 cm',32,5)
O_=(330,214); co,si=math.cos(t_),math.sin(t_); P_=[O_,(O_[0]+w_*co,O_[1]-w_*si),(O_[0]+w_*co-h_*si,O_[1]-w_*si-h_*co),(O_[0]-h_*si,O_[1]-h_*co)]
f+=pg(P_,W2,W1,2.2)+ln(*P_[0],*P_[2],R,2.2,'6 4')+arrow(205,120,245,120)+ln(200,214-268*u,470,214-268*u,'#777',4)+tx(420,214-268*u-8,'tavan',13,'#555')
q('Dik Üçgen','Yüksekliği 240 cm, derinliği 70 cm olan bir dolap yere yatık olarak monte edilmiş, sonra bir kenarı üzerinde döndürülerek dik konuma getirilecektir.','Dolabın tavana takılmaması için tavan yüksekliği en az kaç santimetre olmalıdır?',math.hypot(70,240),'Dönerken en yüksek konum köşegendir: √(70² + 240²) = 250 cm.',S(480,224,f),step=5,wrong=[240,260,310],expect=250,**g)
# 34
Bq,Cq=(0,0),(200,0); # AB:AC=12:18 , BC=20
c_,b2,a_=12,18,20; xA=(c_*c_+a_*a_-b2*b2)/(2*a_); yA=math.sqrt(c_*c_-xA*xA); k=15; T_=lambda x,y:(30+x*k,30+yA*k-y*k); A1,B1,C1,D1=T_(xA,yA),T_(0,0),T_(20,0),T_(8,0)
sc=1
f=pg([B1,A1,D1],A,L,2.4)+pg([A1,D1,C1],TA,L,2.4)
an=lambda o,p:math.degrees(math.atan2(o[1]-p[1],p[0]-o[0]))%360
f+=ang(A1,an(A1,B1),an(A1,D1),28)+ang(A1,an(A1,D1),an(A1,C1),34)+tx(A1[0],A1[1]-9,'A',15)+tx(B1[0]-13,B1[1]+6,'B',15)+tx(C1[0]+13,C1[1]+6,'C',15)+tx(D1[0],D1[1]+20,'D',15)+tx((A1[0]+B1[0])/2-28,(A1[1]+B1[1])/2,'12 m',14,G)+tx((A1[0]+C1[0])/2+26,(A1[1]+C1[1])/2,'18 m',14,G)+tx((A1[0]+B1[0]+D1[0])/3,(2*B1[1]+A1[1])/3+12,'40 m²',14)
q('Üçgende Alan','ABC üçgeni biçimindeki bahçe, [AD] açıortayı boyunca bir çitle ikiye ayrılmıştır. Mavi bölümün alanı 40 m²’dir.','Bahçenin tamamının alanı kaç metrekaredir?',40+40*F(18,12),'Açıortayda alanlar 12 : 18 oranındadır. Diğer bölüm 60 m², toplam 100 m².',S(370,A1[1]*0+B1[1]+28,f),step=10,wrong=[60,80,120],expect=100,**g)
# 35
u=26; f=ground(20,450,196)+ln(60,196,60,196-6*u,'#555',5)+path(f'M60 {196-6*u}h20','none','#555',4)+ci(84,196-6*u+6,8,'#ffd84d',G)
xp=84+7*u; xs=xp+3*u
f+=person(xp,196,round(1.8*u),M)+ln(84,196-6*u+6,xs,196,T,1.8,'6 4')+ln(xp,197,xs,197,L,6)+dim(84,220,xp,220,'7 m',0,18)+dim(xp,220,xs,220,'?',0,18)+dim(36,196-6*u,36,196,'6 m',-20,5)+tx(xp-34,175,'1,8 m',13,M)
q('Üçgende Benzerlik','Yerden 6 m yükseklikteki bir sokak lambasının tam altından 7 m uzakta, boyu 1,8 m olan bir kişi durmaktadır.','Kişinin yerdeki gölgesinin uzunluğu kaç metredir?',3,'1,8/6 = s/(s + 7) → 6s = 1,8s + 12,6 → s = 3.',S(460,246,f),step=F(1,2),wrong=[2,F(21,10)],expect=F(126,42),**g)
# 36
def rg(n,p,q_,s=1):
    pts=[p,q_]; a_=math.atan2(q_[1]-p[1],q_[0]-p[0]); d=math.dist(p,q_)
    for i in range(n-2): a_+=s*2*math.pi/n; pts.append((pts[-1][0]+d*math.cos(a_),pts[-1][1]+d*math.sin(a_)))
    return pts
O_=(150,130); dd=62; pt=lambda a_:(O_[0]+dd*math.cos(math.radians(a_)),O_[1]-dd*math.sin(math.radians(a_)))
sqr=rg(4,O_,pt(180),1); hexa=rg(6,O_,pt(180),-1)
f=pg(rg(4,O_,pt(180),1 if sqr[2][1]<130 else -1),A,L,2.4); hx=rg(6,O_,pt(180),-1 if sqr[2][1]<130 else 1); f+=pg(hx,TA,G,2.4)
# kare 90..180, altıgen 180..300; boşluk -60..90
f+=ln(*O_,*pt(90),M,3)+ln(*O_,*pt(-60),M,3)
nx=rg(12,pt(90),O_,1); nx=nx if nx[2][0]>150 and abs(nx[2][0]-pt(-60)[0])<1 else rg(12,pt(90),O_,-1); print('12gen',round(nx[2][0]-pt(-60)[0],3))
z=nx[2:5]; z2=[nx[0],nx[-1],nx[-2]]
f+=path('M'+'L'.join('%.1f %.1f'%p for p in z),s=M,k=3)+path('M'+'L'.join('%.1f %.1f'%p for p in z2),s=M,k=3)+tx(230,130,'?',26,M)
f=f'<svg viewBox="20 0 320 262" width="320" height="262">{f}</svg>'
q('Çokgenler','Kenar uzunlukları eşit olan kare, düzgün altıgen ve üçüncü bir düzgün çokgen biçimindeki karolar, bir köşede hiç boşluk kalmayacak şekilde birleşiyor. Üçüncü karonun yalnız bir kısmı gösterilmiştir.','Üçüncü karo kaç kenarlıdır?',360//30,'Köşede kalan açı 360 − 90 − 120 = 150°. Dış açı 30° → 360/30 = 12 kenar.',f,wrong=[8,9,10,15],expect=12,**g)
# 37 havuz
f=path('M40 60H480V188L40 116Z','#bfe0f5',L,2.5)+ln(40,60,480,60,M,3)+dim(40,40,480,40,'25 m',0,-9)+dim(22,60,22,116,'1,2 m',0,0).replace('x="22.0"','x="22.0"')+dim(500,60,500,188,'2,8 m',30,5)
f=f.replace('>1,2 m<','><')+tx(52,96,'1,2 m',14,G,'start')
q('Dörtgenler','Dikdörtgen biçimindeki bir yüzme havuzunun yandan kesiti şekildeki gibi bir yamuktur. Havuzun eni 10 m’dir.','Bu havuzu doldurmak için kaç metreküp su gerekir?',F(12+28,20)*25*10,'Kesit alanı (1,2 + 2,8)/2 · 25 = 50 m². 50 · 10 = 500 m³.',S(570,200,f),step=50,wrong=[400,700,1000],expect=500,**g)
# 38 ışın
u=27; ox,oy=50,196; G2=lambda x,y:(ox+x*u,oy-y*u)
f=grid(ox,oy-6*u,13,6,u)+ln(ox-20,oy,ox+13*u+8,oy)+ln(ox,oy+10,ox,16)+tx(ox+13*u+18,oy+5,'x',14)+tx(ox-12,20,'y',14)+ln(*G2(0,6),*G2(8,0),T,3)+arrow(*G2(8,0),*G2(12,3),T,3)+ci(*G2(0,6),5,M)+ci(*G2(12,3),5,M)+ci(*G2(8,0),5,'#fff',G)+tx(G2(0,6)[0]+38,G2(0,6)[1]-6,'A(0, 6)',13)+tx(G2(12,3)[0]-4,G2(12,3)[1]-12,'B(12, 3)',13)+tx(G2(8,0)[0],G2(8,0)[1]+19,'K',14,G)
q('Analitik Geometri','A noktasından çıkan bir ışın, x ekseni üzerindeki K noktasından ayna gibi yansıyarak (eşit açılarla) B noktasına ulaşıyor.','K noktasının apsisi kaçtır?',8,'Benzer dik üçgenler: 6/k = 3/(12 − k) → k = 8.',S(440,222,f),step=F(1,2),wrong=[6,7,9],expect=F(6*12,9),**g)
# 39 teker
u=2.0; r_=50*u; cx,cy=150,214-r_
f=ci(cx,cy,r_,'#f3f5fd',L,4)+ci(cx,cy,r_*.72,'none',GR,1.5)+ci(cx,cy,5,L)+rc(cx+30*u,214-10*u,150,10*u,'#c9cdd6','#777',2)+ground(20,cx+30*u,214)+ln(cx,cy,cx,214,GR,1.5,'5 4')+dim(cx,232,cx+30*u,232,'30 cm',0,18)+dim(cx+30*u+165,194,cx+30*u+165,214,'10 cm',32,5)
q('Çember','Bir tekerlek, yüksekliği 10 cm olan kaldırıma şekildeki gibi dayanmıştır. Tekerleğin yere değdiği nokta ile kaldırım arasındaki yatay uzaklık 30 cm’dir.','Tekerleğin yarıçapı kaç santimetredir?',F(30*30+100,20),'r² = 30² + (r − 10)² → 20r = 1000 → r = 50.',S(430,258,f),step=5,wrong=[35,40,60],expect=50,**g)
# 40 huni
f=path('M40 30L100 180L160 30Z','#bfe0f5',L,2.4)+f'<ellipse cx="100" cy="30" rx="60" ry="13" fill="#dff0fb" stroke="{L}" stroke-width="2.4"/>'+ln(100,30,160,30,G,2)+tx(132,12,'6 cm',14,G)+dim(186,30,186,180,'15 cm',30,5)+arrow(250,110,310,110)
f+=path('M360 20V180a35 9 0 0 0 70 0V20','#fff',L,2.4)+f'<ellipse cx="395" cy="20" rx="35" ry="9" fill="#fff" stroke="{L}" stroke-width="2.4"/>'+ln(395,180,430,180,G,2)+tx(452,186,'3 cm',14,G)
q('Katı Cisimler','Taban yarıçapı 6 cm, yüksekliği 15 cm olan koni biçimindeki kap su doludur. Suyun tamamı, taban yarıçapı 3 cm olan silindir biçimindeki yeterince yüksek bir bardağa boşaltılıyor.','Bardaktaki suyun yüksekliği kaç santimetre olur?',F(36*15,27),'Koni: π · 36 · 15/3 = 180π. Silindir: 9π · h = 180π → h = 20.',S(480,196,f),wrong=[10,15,30],step=2,expect=20,**g)
if __name__=='__main__': E.build()
