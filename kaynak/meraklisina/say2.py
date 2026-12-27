from mlib import *
AD='Taban Aritmetiği'; G='Sayılar ve Cebir'
O=Ozet(AD,'Basamak değeri • Tabanlar arası geçiş • İşlemler<br>Taban denklemleri • Bilgisayarların dili')
v5=lambda s,b:int(s,b)
b=''
for i,(d_,p_,z) in enumerate((('2','25','50'),('4','5','20'),('3','1','3'))): b+=rc(24+i*86,30,74,48,'#fcf1f3',K,2,10)+tx(61+i*86,62,d_,22,K)+tx(61+i*86,22,p_+('’lik' if p_!='1' else '’lik'),13,TR)+tx(61+i*86,100,f'{d_} · {p_} = {z}',13,D)
b+=yz(300,50,'5 tabanında 243',K,16)+yz(300,80,'50 + 20 + 3 = 73',TR,17)
O.sayfa('Basamak Değeri','Her basamak, sağındakinin taban katı kadar değerlidir',svg((14,8,470,102),b,440),['(abc)<sub>t</sub> = a · t² + b · t + c','rakamlar &lt; t'],2,
('Beşlik',f'{bs(73,5)} kaçtır?',[('2 · 25 + 4 · 5 + 3 · 1','basamak değerleri'),(chk('73',v5('243',5)),'topla')]),
('İkilik',f'{bs(11,2)} kaçtır?',[('8 + 0 + 2 + 1','1, 2, 4, 8'),(chk('11',v5('1011',2)),'topla')]),
'10 tabanında 243 = 2 · 100 + 4 · 10 + 3’tür. Tabanı değiştirince yalnız 10’un yerini başka sayı alır.',
f'Tabanda bulunmayan rakam kullanmak. 5 tabanında 5, 6, 7… rakamları yoktur: (253)<sub>5</sub> yazılamaz.',
ss((f'{bs(38,3)} kaçtır?','38',v5(taban(38,3),3)),('(102)<sub>4</sub> kaçtır?','18',v5('102',4)),('(3a4)<sub>6</sub> sayısında a en çok kaç olabilir?','5',5)))
b=''
for i,(q_,r_) in enumerate(((45,1),(22,0),(11,1),(5,1),(2,0),(1,1))): b+=rc(20+i*78,24,64,34,'#fcf1f3',K,1.8,8)+tx(52+i*78,47,str(q_),17,K)+rc(20+i*78,70,64,34,'#fff0c9',TR,1.8,8)+tx(52+i*78,93,str(r_),17,TR)+(ok(85+i*78,41,97+i*78,41,D,2) if i<5 else '')
b+=yz(500,46,'2’ye böl',D,14)+yz(500,92,'kalanlar',TR,14)+ok(470,124,30,124,TR)+tx(250,146,'sondan başa oku: 101101',15,TR)
O.sayfa('Onluktan Başka Tabana Geçiş','Tabana böl, kalanları sondan başa oku',svg((12,16,560,138),b,500),[],1,
('İkilik tabana','45 sayısını 2 tabanında yaz.',[('45 → 22 → 11 → 5 → 2 → 1','2’ye böle böle'),('kalanlar: 1, 0, 1, 1, 0, 1','sondan başa oku'),(bs(45,2),'sonuç')]),
('Arada durak',f'{bs(23,4)} sayısını 3 tabanında yaz.',[('16 + 4 + 3 = 23','önce 10 tabanına'),('23 = 2 · 9 + 1 · 3 + 2','sonra 3 tabanına'),(bs(23,3),'sonuç')]),
'İlk kalan birler basamağıdır, çünkü tabana bölününce geriye yalnız o kalır.',
'Kalanları baştan sona okumak. En son kalan en büyük basamaktır.',
ss((f'100 sayısı 5 tabanında nasıl yazılır?',bs(100,5),None),(f'31 sayısı 2 tabanında kaç basamaklıdır?','5',len(taban(31,2))),(f'{bs(20,3)} sayısı 4 tabanında nasıl yazılır?',bs(20,4),None)))
assert taban(20,3)=='202' and taban(20,4)=='110' and taban(23,4)=='113' and taban(23,3)=='212' and v5('34',5)+v5('23',5)==v5('112',5) and v5('12',3)*v5('21',3)==v5('1022',3)
b=tx(150,34,'3 4',22,K)+tx(150,62,'2 3',22,K)+tx(112,62,'+',20,K)+ln(100,74,186,74,K,2)+tx(143,100,'1 1 2',22,TR)+tx(130,14,'1',12,TR)+yz(220,34,'4 + 3 = 7 = 1 · 5 + 2 → 2 yaz, elde 1',D,14)+yz(220,62,'1 + 3 + 2 = 6 = 1 · 5 + 1 → 1 yaz, elde 1',D,14)+yz(220,98,'(34)₅ + (23)₅ = (112)₅',TR,16)
O.sayfa('Tabanlarda İşlem','10 yerine taban dolunca elde geçer',svg((90,0,450,110),b,470),[],1,
('Topla',f'(34)<sub>5</sub> + (23)<sub>5</sub> kaçtır?',[('4 + 3 = 7','2 yaz, elde 1'),('1 + 3 + 2 = 6','1 yaz, elde 1'),('(112)<sub>5</sub>','19 + 13 = 32 ile denetle')]),
('Çarp','(12)<sub>3</sub> · (21)<sub>3</sub> kaçtır?',[('5 · 7 = 35','10 tabanında yap'),('35 = 27 + 2 · 3 + 2','3 tabanına çevir'),('(1022)<sub>3</sub>','sonuç')]),
'Onlukta 10 birim bir onluk eder. t tabanında t birim bir üst basamağı doldurur.',
'Çıkarmada onluk bozar gibi 10 almak. t tabanında bir üst basamaktan t birim gelir.',
ss(('(101)<sub>2</sub> + (11)<sub>2</sub> toplamı 2 tabanında kaçtır?',bs(8,2),None),('(42)<sub>6</sub> − (15)<sub>6</sub> farkı 6 tabanında kaçtır?',bs(26-11,6),None),('(13)<sub>4</sub> · (3)<sub>4</sub> çarpımı 4 tabanında kaçtır?',bs(21,4),None)))
b=''
for i,g_ in enumerate(('110','101','011')): b+=rc(24+i*112,18,98,38,'#fcf1f3',K,1.8,9)+tx(73+i*112,44,' '.join(g_),18,K)+ok(73+i*112,60,73+i*112,86,TR)+rc(44+i*112,90,58,36,'#fff0c9',TR,1.8,9)+tx(73+i*112,115,str(int(g_,2)),19,TR)
b+=yz(380,44,'2 tabanı: üçerli ayır',D,14.5)+yz(380,114,'8 tabanı: 653',TR,16)
O.sayfa('Taban Denklemleri ve Kısa Yollar','Bilinmeyen tabansa basamakları aç, denklemi çöz',svg((14,10,540,126),b,490),[],1,
('Tabanı bul','(23)<sub>x</sub> = 17 ise x kaçtır?',[('2x + 3 = 17','basamakları aç'),('x = 7','3 &lt; 7 olduğu için uygun')]),
('Rakamı bul','(1a2)<sub>5</sub> = 42 ise a kaçtır?',[('25 + 5a + 2 = 42','basamakları aç'),('a = 3','0 ile 4 arasında')]),
'8 = 2³ olduğundan ikilik sayının her üç basamağı sekizlikte tek basamak eder. 4 = 2² için ikişer ayrılır.',
'Çözümün tabana uyduğunu denetlememek. Taban, sayıdaki bütün rakamlardan büyük olmalıdır.',
ss(('(121)<sub>x</sub> = 36 ise x kaçtır?','5',5),('(34)<sub>x</sub> = (103)<sub>4</sub> ise x kaçtır?','5',5),(f'(110111)<sub>2</sub> sayısı 8 tabanında kaçtır?',bs(int('110111',2),8),None)))
assert v5('103',4)==19 and 3*5+4==19 and int('110101011',2)==v5('653',8)
b=''
for i,(n_,c1,h1) in enumerate((('A6','#7A1230','bordo'),('F2','#F2B84B','altın'))): b+=rc(24+i*150,18,130,56,('#7A1230','#F2B84B')[i],'none',0,10)+tx(89+i*150,52,('#7A1230','#F2B84B')[i],16,('#fff','#4A0E1C')[i])
b+=yz(330,40,'7A = 7 · 16 + 10 = 122',K,15)+yz(330,66,'kırmızı miktarı: 122 / 255',TR,14)+tx(164,98,'Sitenin renkleri de 16 tabanında yazılır',13.5,D)
assert int('7A',16)==122
O.sayfa('Bilgisayarların Dili','2 tabanı: 0 ve 1 &nbsp;•&nbsp; 16 tabanı: 0–9 ve A–F',svg((14,10,530,96),b,480),['A = 10, B = 11, C = 12, D = 13, E = 14, F = 15'],1,
('Renk kodu','(F2)<sub>16</sub> kaçtır?',[('15 · 16 + 2','F = 15'),(chk('242',0xF2),'0 ile 255 arasında')]),
('Kesirli sayı','(0,11)<sub>2</sub> kaçtır?',[('{1|2} + {1|4}','virgülden sonra 1/2, 1/4, …'),(chk('{3|4}',R(3,4)),'0,75')]),
'Devrede akım ya vardır ya yoktur. Bu iki durum 1 ve 0 ile yazılır; 8 basamağa bir bayt denir.',
'(10)<sub>16</sub> sayısını on okumak. Bu sayı 16’dır.',
ss(('(1F)<sub>16</sub> kaçtır?','31',31),('8 basamaklı en büyük ikilik sayı kaçtır?','255',255),('(0,101)<sub>2</sub> kaçtır?','{5|8}',R(5,8))))
t=TestM(AD,'<span>Basamak değeri • Taban değiştirme •</span><span>İşlemler • Denklemler • İkilik ve on altılık</span>',137)
k=t.q; tb=lambda m,n_,b,yan,coz: t.qs(m,bs(n_,b),[bs(z,b) for z in yan],coz)
k('(234)<sub>5</sub> sayısının 10 tabanındaki değeri kaçtır?','69',v5('234',5),['59','64','74','79','117'],'2 · 25 + 3 · 5 + 4 = 69.')
k('(110101)<sub>2</sub> sayısının 10 tabanındaki değeri kaçtır?','53',v5('110101',2),['43','45','49','51','55'],'32 + 16 + 4 + 1 = 53.')
tb('87 sayısının 4 tabanındaki yazılışı aşağıdakilerden hangisidir?',87,4,[85,91,103,79],'87 = 1 · 64 + 1 · 16 + 1 · 4 + 3.')
tb('(142)<sub>5</sub> sayısının 3 tabanındaki yazılışı aşağıdakilerden hangisidir?',47,3,[45,50,38,53],'25 + 20 + 2 = 47 = 27 + 2 · 9 + 0 · 3 + 2.'); assert v5('142',5)==47
k('(5a3)<sub>7</sub> sayısında a yerine yazılabilecek rakamların toplamı kaçtır?','21',21,['10','15','28','36','6'],'a, 0’dan 6’ya kadar olabilir: 0 + 1 + … + 6 = 21.')
k('(2a1)<sub>4</sub> ve (b3)<sub>5</sub> doğru yazılmış sayılardır. a + b en çok kaçtır?','7',7,['5','6','8','9','10'],'a ≤ 3 ve b ≤ 4: en çok 7.')
tb('(243)<sub>5</sub> + (134)<sub>5</sub> toplamı aşağıdakilerden hangisidir?',v5('432',5),5,[v5('422',5),v5('332',5),v5('431',5),v5('1002',5)],'3 + 4 = 7 → 2, elde 1. 1 + 4 + 3 = 8 → 3, elde 1. 1 + 2 + 1 = 4.')
tb('(1101)<sub>2</sub> · (11)<sub>2</sub> çarpımı aşağıdakilerden hangisidir?',39,2,[37,35,45,47],'13 · 3 = 39 = 32 + 4 + 2 + 1.')
tb('(501)<sub>6</sub> − (234)<sub>6</sub> farkı aşağıdakilerden hangisidir?',v5('501',6)-v5('234',6),6,[v5('223',6)+6,v5('223',6)-6,v5('223',6)+36,v5('223',6)-1],'181 − 94 = 87 = 2 · 36 + 2 · 6 + 3.'); assert v5('501',6)-v5('234',6)==87==v5('223',6)
k('(45)<sub>x</sub> = 33 olduğuna göre x kaçtır?','7',7,['5','6','8','9','11'],'4x + 5 = 33 → x = 7. 5 &lt; 7 olduğundan uygundur.')
k('(132)<sub>x</sub> = 42 olduğuna göre x kaçtır?','5',5,['4','6','7','8','9'],'x² + 3x + 2 = 42 → x² + 3x − 40 = 0 → x = 5.')
k('(41)<sub>x</sub> = (131)<sub>4</sub> olduğuna göre x kaçtır?','7',7,['5','6','8','9','11'],'(131)₄ = 16 + 12 + 1 = 29. 4x + 1 = 29 → x = 7.')
k('(a2)<sub>6</sub> + (2a)<sub>6</sub> = (110)<sub>6</sub> olduğuna göre a kaçtır?','4',4,['1','2','3','5','0'],'6a + 2 + 12 + a = 42 → 7a = 28 → a = 4.')
assert 6*4+2+12+4==v5('110',6)
t.qs('(10111001)<sub>2</sub> sayısının 4 tabanındaki yazılışı aşağıdakilerden hangisidir?','(2321)<sub>4</sub>',['(2311)<sub>4</sub>','(2231)<sub>4</sub>','(1321)<sub>4</sub>','(2331)<sub>4</sub>'],'İkişer ayır: 10 | 11 | 10 | 01 → 2, 3, 2, 1.'); assert int('10111001',2)==v5('2321',4)
t.qs('(275)<sub>8</sub> sayısının 2 tabanındaki yazılışı aşağıdakilerden hangisidir?','(10111101)<sub>2</sub>',['(10110101)<sub>2</sub>','(11011101)<sub>2</sub>','(10111011)<sub>2</sub>','(10101111)<sub>2</sub>'],'2 → 010, 7 → 111, 5 → 101.'); assert int('10111101',2)==v5('275',8)
k('(3B)<sub>16</sub> sayısının 10 tabanındaki değeri kaçtır?','59',0x3B,['41','48','57','61','311'],'3 · 16 + 11 = 59.')
k('7 tabanında üç basamaklı kaç doğal sayı yazılabilir?','294',6*49,['210','216','252','342','343'],'İlk basamak 6, diğerleri 7’şer seçenek: 6 · 7 · 7 = 294.')
k('2 tabanında yazıldığında 7 basamaklı olan kaç doğal sayı vardır?','64',64,['32','63','100','127','128'],'64’ten 127’ye kadar: 64 sayı.')
b=''.join(rc(16+i*34,20,28,40,'#F2B84B' if z=='1' else '#e9e4e6',K,1.8,14) for i,z in enumerate('100110'))+tx(116,82,'yanan: 1,  sönük: 0',13,D)
k('Bir saat, dakikayı altı lambayla ikilik tabanda gösteriyor.','38',0b100110,['25','34','36','42','44'],'(100110)₂ = 32 + 4 + 2 = 38.',svg((8,12,216,78),b,200),'Şekildeki lambalar hangi dakikayı gösterir?')
k('1, 2, 4, 8, 16, 32 gramlık birer ağırlıkla eşit kollu terazide 45 gram tartılacak. Ağırlıklar yalnız bir kefeye konduğuna göre kaç ağırlık kullanılır?','4',bin(45).count('1'),['2','3','5','6','1'],'45 = 32 + 8 + 4 + 1: 45’in ikilik yazılışında dört tane 1 vardır.')
cikti(O,t,'taban-aritmetigi',AD,G)
