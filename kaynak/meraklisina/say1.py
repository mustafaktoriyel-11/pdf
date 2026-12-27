from mlib import *
AD='Modüler Aritmetik'; G='Sayılar ve Cebir'
O=Ozet(AD,'Denklik ve kalan • İşlemler • Büyük kuvvetler<br>Denklemler • Takvim ve kalan soruları')
def cember(cx,cy,r,l,hl=(),z=14): return ci(cx,cy,r,'#fcf1f3',K,2.4)+''.join((ci(cx+r*c_(90-360*i/len(l)),cy-r*s_(90-360*i/len(l)),13,'#fff0c9' if i in hl else '#fff',TR if i in hl else K,1.8)+tx(cx+r*c_(90-360*i/len(l)),cy-r*s_(90-360*i/len(l))+5,str(v),z,TR if i in hl else K)) for i,v in enumerate(l))
b=cember(110,96,72,[0,1,2,3,4,5,6],(5,))+tx(110,92,'mod 7',15,D)+tx(110,112,'5 → 12 → 19',11.5,TR)+yz(240,54,'19, 7’ye bölününce kalan 5',K,15)+yz(240,82,'12, 7’ye bölününce kalan 5',K,15)+yz(240,114,'19 ≡ 12 ≡ 5 (mod 7)',TR,16)+yz(240,140,'aynı noktada dururlar',D,13.5)
O.sayfa('Denklik Nedir?','Aynı kalanı veren sayılar birbirine denktir',svg((16,6,500,184),b,440),['a ≡ b (mod m): a − b, m’nin katıdır'],1,
('Kalanı bul','47 ≡ x (mod 5) ise en küçük doğal sayı x kaçtır?',[('47 = 5 · 9 + 2','böl'),('x = '+chk('2',47%5),'kalan')]),
('Negatif sayı','−3 ≡ x (mod 7) ise en küçük doğal sayı x kaçtır?',[('−3 + 7 = 4','7 ekle'),('x = '+chk('4',-3%7),'0 ile 6 arasında')]),
'Çemberde 7 adım atınca başa dönülür. Bu yüzden 7’nin katı kadar farkı olan sayılar aynı noktaya düşer.',
'Negatif sayıda kalanı eksi bırakmak. Kalan 0 ile m − 1 arasında olmalıdır.',
ss(('100 ≡ x (mod 7) ise en küçük doğal sayı x kaçtır?','2',100%7),('−5 ≡ x (mod 8) ise en küçük doğal sayı x kaçtır?','3',-5%8),('x ≡ 3 (mod 5) olan iki basamaklı en küçük x sayısı kaçtır?','13',13)))
b=''
for i,(a,c1,z) in enumerate((('37','≡ 2','37'),('52','≡ 2','52'))): b+=rc(20+i*130,14,110,60,'#fcf1f3',K,1.8,10)+tx(75+i*130,40,a,19,K)+tx(75+i*130,62,c1+' (mod 5)',12.5,TR)
b+=tx(140,50,'·',24,D)+ok(262,44,312,44,TR)+rc(324,14,210,60,'#fff3dc','#e6b65a',1.8,10)+tx(429,40,'2 · 2 = 4',18,K)+tx(429,62,'37 · 52 = 1924 ≡ 4',12.5,TR)
O.sayfa('Denkliklerle İşlem','Önce küçült, sonra işlem yap',svg((12,8,530,74),b,500),['a + c ≡ b + d','a · c ≡ b · d','aⁿ ≡ bⁿ'],3,
('Çarp','14 · 15 · 16 sayısı 13’e bölününce kalan kaçtır?',[('1 · 2 · 3','14 ≡ 1, 15 ≡ 2, 16 ≡ 3'),(chk('6',14*15*16%13),'kalan')]),
('Eksiyle kolaylaştır','999 · 998 sayısı 1000’e bölününce kalan kaçtır?',[('(−1) · (−2)','999 ≡ −1, 998 ≡ −2'),(chk('2',999*998%1000),'kalan')]),
'a = mk + r ve b = mt + s ise a · b = m · (…) + r · s olur. Kalanı yalnız r · s belirler.',
'Denkliği sadeleştirmek: 6 ≡ 2 (mod 4) doğrudur ama 3 ≡ 1 (mod 4) yanlıştır.',
ss(('23 + 48 · 7 sayısı 6’ya bölününce kalan kaçtır?','5',(23+48*7)%6),('2026 + 2027 toplamı 9’a bölününce kalan kaçtır?','3',(2026+2027)%9),('a ≡ 4 (mod 7) ise a² + 1 sayısı 7’ye bölününce kalan kaçtır?','3',17%7)))
b=''
for i in range(6): v=pow(3,i+1,7); b+=rc(14+i*92,24,78,58,'#fcf1f3' if i<5 else '#fff0c9',K if i<5 else TR,1.8,10)+tx(53+i*92,48,ts('3',str(i+1)),15,D)+tx(53+i*92,72,str(v),18,TR if i==5 else K)+(ok(93+i*92,54,105+i*92,54,TR,2) if i<5 else '')
b+=tx(290,108,'mod 7: 3, 2, 6, 4, 5, 1 ve başa döner; tekrar uzunluğu 6',13.5,TR)
O.sayfa('Büyük Kuvvetler','1’i bulana kadar kuvvet al, üssü tekrar uzunluğuna böl',svg((6,18,556,98),b,510),[f'p asal ve a, p’nin katı değilse a{us("p − 1")} ≡ 1 (mod p)'],1,
('Kalan',f'3{us("100")} sayısı 7’ye bölününce kalan kaçtır?',[('100 = 6 · 16 + 4','üssü 6’ya böl'),('3⁴ ≡ '+chk('4',pow(3,100,7)),'şekilden oku')]),
('Birler basamağı',f'7{us("2027")} sayısının birler basamağı kaçtır?',[('7, 9, 3, 1','mod 10’da tekrar: 4'),('2027 = 4 · 506 + 3','üssü 4’e böl'),(chk('3',pow(7,2027,10)),'3. sıradaki')]),
'Kalanlar sonlu sayıdadır; kuvvetler er geç tekrara girer. 1 bulununca dizi baştan başlar.',
'Üssü de aynı modda küçültmek. Üs, modun değil tekrar uzunluğunun kalanıyla değiştirilir.',
ss((f'2{us("50")} sayısı 7’ye bölününce kalan kaçtır?','4',pow(2,50,7)),(f'5{us("20")} sayısı 3’e bölününce kalan kaçtır?','1',pow(5,20,3)),(f'2{us("2026")} sayısının birler basamağı kaçtır?','4',pow(2,2026,10))))
b=tablo(30,16,[['x']+list(range(7)),['3x']+[3*i%7 for i in range(7)]],52,34,hl=((1,7),(0,7)))+yz(470,40,'3x ≡ 4 (mod 7)',K,15.5)+yz(470,66,'x ≡ 6',TR,16)
O.sayfa('Denklem Çözme','Bölmek yok; tersiyle çarp',svg((22,8,590,84),b,520),['a · a⁻¹ ≡ 1 (mod m)'],1,
('Tersiyle','3x ≡ 4 (mod 7) denkleminin çözümü nedir?',[('3 · 5 = 15 ≡ 1','3’ün tersi 5'),('x ≡ 5 · 4 = 20 ≡ 6','iki tarafı 5 ile çarp')]),
('Tersi yoksa','4x ≡ 6 (mod 10) denkleminin 10’dan küçük çözümleri nelerdir?',[('2x ≡ 3 (mod 5)','hepsini 2’ye böl'),('x ≡ 4 (mod 5)','2’nin tersi 3'),('x = 4 ya da x = 9','iki çözüm')]),
'a ile m aralarında asalsa a’nın tersi vardır. Ortak bölen varsa çözüm hiç olmayabilir ya da birden çok olur.',
'İki tarafı bölerken modu olduğu gibi bırakmak. Ortak bölen mod ile de sadeleşir.',
ss(('2x ≡ 5 (mod 9) ise en küçük doğal sayı x kaçtır?','7',7),('5x ≡ 1 (mod 11) ise en küçük doğal sayı x kaçtır?','9',9),('x² ≡ 1 (mod 8) denkleminin 8’den küçük kaç doğal sayı çözümü vardır?','4',sum(i*i%8==1 for i in range(8)))))
assert 2*7%9==5 and 5*9%11==1 and [x for x in range(10) if 4*x%10==6]==[4,9] and 23%3==2 and 23%5==3 and 23%7==2 and not[n for n in range(23) if n%3==2 and n%5==3 and n%7==2]
b=cember(110,100,74,['Pt','Sa','Ça','Pe','Cu','Ct','Pz'],(1,3),12)+tx(110,105,'mod 7',15,D)+yz(240,60,'Bugün salı. 100 gün sonra?',K,15)+yz(240,88,'100 ≡ 2 (mod 7)',K,15)+yz(240,120,'salı + 2 = perşembe',TR,16)
O.sayfa('Takvim ve Kalan Soruları','Tekrar eden her şey bir mod işlemidir',svg((14,8,470,186),b,420),[],1,
('Kalanlardan sayı','3’e bölününce 2, 5’e bölününce 3, 7’ye bölününce 2 kalanı veren en küçük doğal sayı kaçtır?',[('3 ve 7 → 2, 23, 44, …','ikisinde de kalan 2'),('23 = 5 · 4 + 3','5’i dene'),('23','sonuç')]),
('Eksik biri','4’e bölününce 3, 5’e bölününce 4 kalan en küçük doğal sayı kaçtır?',[('x + 1, 4’ün ve 5’in katı','1 ekle'),('x + 1 = 20','EKOK'),('x = 19','sonuç')]),
'İlk soru çok eski bir Çin matematik kitabında geçer. Bu yüzden yönteme Çin kalan teoremi denir.',
'Gün hesabında bugünü de saymak. 7 gün sonra yine aynı gündür.',
ss(('Saat şimdi 10. 12’lik saatte 50 saat sonra saat kaçı gösterir?','12',12),('Bugün cuma. 365 gün sonra hangi gündür?','cumartesi',None),('6’ya bölününce 5, 8’e bölününce 7 kalan en küçük doğal sayı kaçtır?','23',23)))
t=TestM(AD,'<span>Kalan ve denklik • Kuvvetler •</span><span>Denklemler • Takvim ve kalan soruları</span>',131)
k=lambda m,ans,dog,pool,coz,*a:t.q(m,ans,dog,pool,coz,*a)
k('247 sayısı 11’e bölününce kalan kaçtır?','5',247%11,['2','3','4','6','7'],'247 = 11 · 22 + 5.')
k('−17 ≡ x (mod 6) olduğuna göre en küçük doğal sayı x kaçtır?','1',-17%6,['0','2','3','4','5'],'−17 + 18 = 1.')
k('x ≡ 4 (mod 9) koşulunu sağlayan iki basamaklı kaç doğal sayı vardır?','10',sum(i%9==4 for i in range(10,100)),['8','9','11','12','7'],'13, 22, 31, …, 94: (94 − 13) ÷ 9 + 1 = 10.')
k('53 · 47 + 29 işleminin sonucu 9’a bölününce kalan kaçtır?','0',(53*47+29)%9,['1','2','4','5','7'],'53 ≡ 8, 47 ≡ 2, 29 ≡ 2: 16 + 2 = 18 ≡ 0.')
k('a ≡ 3 (mod 8) ve b ≡ 6 (mod 8) olduğuna göre 2a + b² sayısı 8’e bölününce kalan kaçtır?','2',(6+36)%8,['0','1','4','6','7'],'2 · 3 + 36 = 42 ≡ 2.')
k('1! + 2! + 3! + … + 30! toplamı 12’ye bölününce kalan kaçtır?','9',(1+2+6)%12,['0','1','3','6','8'],'4! = 24 ve sonrakiler 12’nin katıdır. 1 + 2 + 6 = 9.')
k(f'2{us("100")} sayısı 5’e bölününce kalan kaçtır?','1',pow(2,100,5),['0','2','3','4','5'][:4]+['5'],'2⁴ = 16 ≡ 1 ve 100 = 4 · 25.')
k(f'3{us("2027")} sayısının birler basamağı kaçtır?','7',pow(3,2027,10),['0','1','3','5','9'],'3, 9, 7, 1 tekrarlar. 2027 ≡ 3 (mod 4) → 7.')
k(f'5{us("41")} + 6{us("41")} toplamı 11’e bölününce kalan kaçtır?','0',(pow(5,41,11)+pow(6,41,11))%11,['1','2','5','6','10'],'6 ≡ −5 ve 41 tek olduğundan 6⁴¹ ≡ −5⁴¹. Toplam 0.')
k(f'7{us("30")} sayısının son iki basamağının oluşturduğu sayı kaçtır?','49',pow(7,30,100),['1','7','43','51','93'],'7⁴ = 2401 ≡ 1 (mod 100). 30 ≡ 2 (mod 4) → 7² = 49.')
k('4x ≡ 3 (mod 11) olduğuna göre en küçük doğal sayı x kaçtır?','9',next(i for i in range(11) if 4*i%11==3),['3','4','6','7','10'],'4’ün tersi 3 (12 ≡ 1). x ≡ 9.')
k('6x ≡ 9 (mod 15) denkleminin 15’ten küçük doğal sayı çözümlerinin toplamı kaçtır?','27',sum(i for i in range(15) if 6*i%15==9),['4','9','13','18','23'],'2x ≡ 3 (mod 5) → x ≡ 4 (mod 5): 4, 9, 14. Toplam 27.')
k('x² ≡ 4 (mod 15) denkleminin 15’ten küçük kaç doğal sayı çözümü vardır?','4',sum(i*i%15==4 for i in range(15)),['1','2','3','5','6'],'2, 7, 8, 13: karelerinin 15’e bölümünden kalan 4’tür.')
k('Bir okulda nöbet 5 günde bir tutuluyor. İlk nöbetini pazartesi tutan öğretmen, 20. nöbetini haftanın kaçıncı gününde tutar? (Pazartesi 1. gün, hafta sonu dahil)','5',(19*5)%7+1,['1','2','3','4','6'],'19 · 5 = 95 gün sonra. 95 ≡ 4 (mod 7): pazartesi + 4 = cuma, 5. gün.')
k('Bugün çarşamba olduğuna göre 1000 gün sonra haftanın kaçıncı günüdür? (Pazartesi 1. gün)','2',(3-1+1000)%7+1,['1','3','4','5','6'],'1000 ≡ 6 (mod 7). Çarşamba + 6 = salı, 2. gün.')
k('5’e bölününce 4, 6’ya bölününce 5, 8’e bölününce 7 kalanını veren en küçük doğal sayı kaçtır?','119',next(i for i in range(999) if i%5==4 and i%6==5 and i%8==7),['59','79','109','121','239'],'1 eklenince 5, 6 ve 8’in katı olur: EKOK 120, sayı 119.')
k('3’e bölününce 1, 7’ye bölününce 3 kalanını veren 100’den küçük en büyük doğal sayı kaçtır?','94',max(i for i in range(100) if i%3==1 and i%7==3),['73','87','91','97','80'],'10, 31, 52, 73, 94: her adımda 21 artar.')
fg=cember(110,96,74,list(range(12)),(0,),12)+tx(110,102,'7 nokta',14,TR)
k('Şekildeki 12 noktalı çemberde 0’da duran bir pire, her sıçrayışta saat yönünde 7 nokta ilerliyor.','8',next(n for n in range(1,99) if 7*n%12==8),['4','5','7','9','11'],'7n ≡ 8 (mod 12). 7’nin tersi 7 (49 ≡ 1): n ≡ 56 ≡ 8.',svg((14,4,192,186),fg,165),'Pire 8 numaralı noktaya ilk kez kaçıncı sıçrayışta konar?')
isb=[9,7,8,6,0,5,3,7,5,0,0,1]; kn=(-sum(d*(3 if i%2 else 1) for i,d in enumerate(isb)))%10
k(f'Kitapların 13 haneli ISBN numarasında 1., 3., 5., … haneler 1 ile, 2., 4., 6., … haneler 3 ile çarpılıp toplandığında sonuç 10’un katı olur. İlk 12 hanesi 978605375001 olan kitabın son hanesi kaçtır?',str(kn),kn,[str(i) for i in range(10) if i!=kn and abs(i-kn)<=3][:5],f'Toplam {sum(d*(3 if i%2 else 1) for i,d in enumerate(isb))}. Son hane {kn} olunca 10’un katı olur.')
k('Her n doğal sayısı için n⁵ − n sayısı aşağıdakilerden hangisine her zaman tam bölünür?','30',30,['12','25','40','60','45'],'2’ye, 3’e ve 5’e göre kalan hep 0’dır (n⁵ ≡ n). 2⁵ − 2 = 30 olduğundan daha büyüğü olamaz.')
assert all((n**5-n)%30==0 for n in range(60)) and all(any((n**5-n)%m for n in range(60)) for m in(12,25,40,60,45))
cikti(O,t,'moduler-aritmetik',AD,G)
