from mlib import *
AD='İşlem ve Bağıntı'; G='Sayılar ve Cebir'; S='★'
O=Ozet(AD,'İşlem tanımı • İşlemin özellikleri • İşlem tablosu<br>Bağıntı ve özellikleri • Denklik sınıfları')
b=rc(20,30,70,44,'#fcf1f3',K,2,10)+tx(55,59,'3',20,K)+rc(20,92,70,44,'#fcf1f3',K,2,10)+tx(55,121,'4',20,K)+ok(94,54,166,76,TR)+ok(94,114,166,92,TR)+rc(172,50,170,68,'#fff3dc','#e6b65a',2,14)+tx(257,80,'a ★ b = a + b + 2',15.5,K)+tx(257,104,'3 + 4 + 2',14,TR)+ok(348,84,400,84,TR)+rc(408,62,70,44,'#fcf1f3',K,2,10)+tx(443,91,'9',20,TR)
O.sayfa('İşlem Nedir?','İki sayı girer, kurala göre bir sayı çıkar',svg((12,22,476,122),b,430),['a ★ b: kuralı soru verir'],1,
('Yerine koy','a ★ b = a² − 3b ise 5 ★ 2 kaçtır?',[('a = 5, b = 2','sıraya dikkat'),('25 − 6 = '+chk('19',19),'kuralı uygula')]),
('İç içe','a ★ b = a + b + 2 ise (2 ★ 3) ★ 1 kaçtır?',[('2 ★ 3 = 7','önce parantez'),('7 ★ 1 = '+chk('10',10),'sonra dıştaki')]),
'Toplama da bir işlemdir: (3, 4) ikilisini 7’ye götürür. ★ yalnızca kuralı farklı bir makinedir.',
'a ile b’nin yerini karıştırmak. a² − 3b kuralında 5 ★ 2 = 19, 2 ★ 5 = −11’dir.',
ss(('a ★ b = 2a + b ise 3 ★ 4 kaçtır?','10',10),('a ★ b = a · b − a ise 4 ★ (2 ★ 3) kaçtır?','12',4*(2*3-2)-4),('a ★ b = 3a − b ve x ★ 2 = 10 ise x kaçtır?','4',4)))
b=''
for i,(h,f_) in enumerate((('değişme','a ★ b = b ★ a'),('birleşme','(a ★ b) ★ c = a ★ (b ★ c)'),('etkisiz eleman e','a ★ e = e ★ a = a'),('a’nın tersi x','a ★ x = x ★ a = e'))): b+=rc(10+(i%2)*270,8+(i//2)*66,258,56,'#fcf1f3',K,1.8,10)+tx(139+(i%2)*270,30+(i//2)*66,h,13.5,TR)+tx(139+(i%2)*270,52+(i//2)*66,f_,14.5,K)
O.sayfa('İşlemin Özellikleri','Önce etkisiz elemanı bul, sonra tersi',svg((2,2,544,136),b,480),[],1,
('Etkisiz ve ters','a ★ b = a + b − 3 işleminde 5’in tersi kaçtır?',[('a + e − 3 = a → e = 3','etkisiz eleman'),('5 + x − 3 = 3','5 ★ x = e'),('x = 1','ters')]),
('Değişmeli mi?','a ★ b = a + 2b işlemi değişmeli midir?',[('1 ★ 2 = 5, 2 ★ 1 = 4','bir örnek dene'),('Değil','tek ters örnek yeter')]),
'Toplamada etkisiz eleman 0, çarpmada 1’dir. Yeni kuralda bu görevi başka bir sayı üstlenebilir.',
'Tersi bulurken sonucu 0’a ya da 1’e eşitlemek. Sonuç o işlemin etkisiz elemanına eşitlenir.',
ss(('a ★ b = a + b + 4 işleminin etkisiz elemanı kaçtır?','−4',-4),('a ★ b = a + b + 4 işleminde 1’in tersi kaçtır?','−9',-9),('a ★ b = a + b + ab işleminin etkisiz elemanı kaçtır?','0',0)))
E4=['e','a','b','c']; tbl=[[E4[(i+j)%4] for j in range(4)] for i in range(4)]
b=tablo(30,14,[['★']+E4]+[[E4[i]]+tbl[i] for i in range(4)],40,31,hl=((3,2),))+yz(260,44,'b ★ a: b satırı, a sütunu → c',K,15)+yz(260,74,'e satırı başlığın aynısı: e etkisiz',D,14)+yz(260,102,'Köşegene göre simetrik: değişmeli',D,14)+yz(260,132,'a ★ c = e: a ile c birbirinin tersi',TR,14)
O.sayfa('Tabloyla Verilen İşlem','Satır soldaki eleman, sütun sağdaki eleman',svg((22,8,520,168),b,470),[],1,
('Oku','Tabloya göre (a ★ b) ★ c kaçtır?',[('a ★ b = c','a satırı, b sütunu'),('c ★ c = b','c satırı, c sütunu')]),
('Denklem','Tabloya göre b ★ x = a ise x nedir?',[('b satırında a’yı ara','e, a, b, c sütunları'),('x = c','a, c sütununda')]),
'Etkisiz elemanın satırı ve sütunu, tablonun başlığını olduğu gibi tekrarlar.',
'Satırla sütunu karıştırmak. Tablo simetrik değilse sonuç değişir.',
ss(('Tabloya göre a ★ a nedir?','b',None),('Tabloya göre b’nin tersi nedir?','b',None),('Tabloya göre a ★ a ★ a ★ a nedir?','e',None)))
P={'1':(70,60),'2':(190,60),'3':(130,150)}
def ilmik(p_): x0,y0=p_; return path(f'M{x0-9} {y0-14}C{x0-32} {y0-48} {x0+32} {y0-48} {x0+10} {y0-16}',s=TR,k=2.2)+pg([(x0+9,y0-14),(x0+10,y0-26),(x0+20,y0-20)],TR,TR,1)
b=''.join(ilmik(P[z]) if z!='3' else path(f'M{P[z][0]-9} {P[z][1]+14}C{P[z][0]-32} {P[z][1]+48} {P[z][0]+32} {P[z][1]+48} {P[z][0]+10} {P[z][1]+16}',s=TR,k=2.2)+pg([(P[z][0]+9,P[z][1]+14),(P[z][0]+10,P[z][1]+26),(P[z][0]+20,P[z][1]+20)],TR,TR,1) for z in P)+ok(86,53,172,53,K)+ok(174,67,88,67,K)+''.join(ci(*P[z],15,'#fcf1f3',K,2.2)+tx(P[z][0],P[z][1]+6,z,16,K) for z in P)
b+=yz(250,50,'β = {(1,1), (2,2), (3,3), (1,2), (2,1)}',K,14)+yz(250,84,'Her noktada halka: yansıyan',TR,14)+yz(250,110,'Her okun dönüşü var: simetrik',TR,14)+yz(250,136,'Ok zinciri kapanıyor: geçişken',TR,14)
O.sayfa('Bağıntı ve Özellikleri','Bağıntı, A × B’nin herhangi bir alt kümesidir',svg((40,14,520,188),b,470),[f's(A) = m, s(B) = n ise A’dan B’ye 2{us("m · n")} bağıntı vardır'],1,
('Say','s(A) = 3, s(B) = 2 ise A’dan B’ye kaç bağıntı tanımlanabilir?',[('s(A × B) = 6','ikili sayısı'),('2⁶ = '+chk('64',64),'alt küme sayısı')]),
('Özellikler','A = {1, 2, 3}’te β = {(1, 1), (2, 2), (1, 2)} yansıyan mıdır?'.replace('{','&#123;').replace('}','&#125;'),[('(3, 3) yok','3’ün halkası eksik'),('Yansıyan değil','bütün elemanlara bak')]),
'(a, b) ikilisi a’dan b’ye bir oktur. Yansıma halka, simetri dönüş oku, geçişme kestirme yoldur.',
'Simetrik olmayan bağıntıya hemen ters simetrik demek. İkisi de olmayabilir.',
ss(('s(A) = 4 ise A’da kaç bağıntı tanımlanabilir?',f'2{us("16")}',None),('s(A) = 3 ise A’da kaç yansıyan bağıntı tanımlanabilir?','64',2**6),('β = &#123;(1, 2), (2, 3)&#125; bağıntısının geçişken olması için hangi ikili eklenmelidir?','(1, 3)',None)))
b=''
for i,(l,h) in enumerate((('0, 3, 6, 9, …','kalan 0'),('1, 4, 7, 10, …','kalan 1'),('2, 5, 8, 11, …','kalan 2'))): b+=rc(16+i*184,14,172,70,['#fcf1f3','#fff3dc','#f7dfe5'][i],K,1.8,12)+tx(102+i*184,42,l,16,K)+tx(102+i*184,68,h,13.5,TR)
b+=tx(286,108,'Her doğal sayı tam olarak bir kutudadır',14,D)
O.sayfa('Denklik Bağıntısı ve Sıralama','Yansıyan + simetrik + geçişken = denklik',svg((8,8,560,108),b,500),['denklik: “aynı türden olma”','sıralama: yansıyan, ters simetrik, geçişken'],2,
('Denklik sınıfı','a ile b’nin 3’e bölümünden kalan aynıysa a β b olsun. 20’nin sınıfı hangisidir?',[('20 = 3 · 6 + 2','kalan 2'),('2, 5, 8, …, 20, …','2’nin sınıfı')]),
('Sıralama','“a, b’yi böler” bağıntısı doğal sayılarda (0 hariç) denklik midir?',[('2, 6’yı böler','ama 6, 2’yi bölmez'),('Denklik değil','simetrik değil: sıralama')]),
'Denklik bağıntısı kümeyi ortak elemanı olmayan sınıflara ayırır. Sınıftaki herkes birbirine denktir.',
'“Yakın olma” gibi ilişkileri denklik sanmak. a, b’ye; b, c’ye yakınsa a, c’ye yakın olmayabilir: geçişken değildir.',
ss(('Mod 5 denkliği doğal sayıları kaç sınıfa ayırır?','5',5),('Mod 4 denkliğinde 1 ile 30 arasında (uçlar dahil) 2’nin sınıfında kaç sayı vardır?','8',sum(i%4==2 for i in range(1,31))),('“Aynı ayda doğmuş olma” bir sınıfı en çok kaç denklik sınıfına ayırır?','12',12)))
t=TestM(AD,'<span>İşlem • Etkisiz ve ters eleman •</span><span>İşlem tablosu • Bağıntı • Denklik</span>',139); k=t.q
k('a ★ b = 2a − 3b olduğuna göre 4 ★ (−1) kaçtır?','11',11,['5','7','8','10','14'],'2 · 4 − 3 · (−1) = 11.')
k('a ★ b = a² + b ve a ∘ b = a − 2b olduğuna göre (3 ★ 1) ∘ 2 kaçtır?','6',6,['2','4','8','10','14'],'3 ★ 1 = 10, 10 ∘ 2 = 10 − 4 = 6.')
k('a ★ b = ab + a + b olduğuna göre 2 ★ x = 14 eşitliğini sağlayan x kaçtır?','4',4,['2','3','5','6','12'],'2x + 2 + x = 14 → x = 4.')
k('a, b’den büyükse a ★ b = a − b; değilse a ★ b = b² olarak tanımlanıyor. (7 ★ 4) ★ 5 kaçtır?','25',25,['2','3','9','16','36'],'7 ★ 4 = 3. 3, 5’ten büyük olmadığından 3 ★ 5 = 25.')
k('a ★ b = a + b − 7 işleminin etkisiz elemanı kaçtır?','7',7,['−7','0','1','{7|2}','14'],'a + e − 7 = a → e = 7.')
k('a ★ b = a + b − 7 işleminde 10’un tersi kaçtır?','4',4,['−10','−3','3','7','11'],'10 + x − 7 = 7 → x = 4.')
k('a ★ b = a + b + 2ab işleminde etkisiz eleman 0’dır. 1’in tersi kaçtır?','−{1|3}',-R(1,3),['−3','−1','−{1|2}','{1|3}','1'],'1 + x + 2x = 0 → x = −{1|3}.')
k('a ★ b = a + b + 2ab işleminde hangi sayının tersi yoktur?','−{1|2}',-R(1,2),['−2','−1','0','{1|2}','1'],'x(1 + 2a) = −a. 1 + 2a = 0 ise çözüm yoktur.')
t.qs('Gerçek sayılarda tanımlı aşağıdaki işlemlerden hangisi değişmelidir?','a ★ b = a + b + ab',['a ★ b = a − b','a ★ b = 2a + b','a ★ b = a² + b','a ★ b = a · (b + 1)'],'a ile b yer değiştirince yalnız a + b + ab aynı kalır.')
T5=[['★','1','2','3','4']]+[[str(i)]+[str(i*j%5) for j in range(1,5)] for i in range(1,5)]
fg=svg((4,4,192,152),tablo(10,10,T5,36,28),175)
t.q('A = &#123;1, 2, 3, 4&#125; kümesinde ★ işlemi tabloyla verilmiştir.','4',(2*3%5*4)%5 and 4,['0','1','2','3','5'],'2 ★ 3 = 1, 1 ★ 4 = 4.',fg,'(2 ★ 3) ★ 4 kaçtır?')
t.q('Yukarıdaki sorunun tablosunda işlem, çarpımın 5’e bölümünden kalandır. Buna göre 3 ★ x = 2 eşitliğini sağlayan x kaçtır?'.replace('Yukarıdaki sorunun tablosunda işlem, çarpımın','A = &#123;1, 2, 3, 4&#125; kümesinde a ★ b, a · b çarpımının').replace('5’e bölümünden kalandır','5’e bölümünden kalan olarak tanımlanıyor'),'4',4,['0','1','2','3','5'],'3 · 4 = 12 ve 12’nin 5’e bölümünden kalan 2.')
k('Aynı işlemde (a · b’nin 5’e bölümünden kalan) 2’nin tersi kaçtır?'.replace('Aynı işlemde (a · b’nin 5’e bölümünden kalan)','&#123;1, 2, 3, 4&#125; kümesinde a ★ b, a · b’nin 5’e bölümünden kalandır.'),'3',3,['0','1','2','4','5'],'Etkisiz eleman 1. 2 · 3 = 6 → kalan 1.')
k('s(A) = 2 ve s(B) = 4 olduğuna göre A’dan B’ye tanımlanabilecek bağıntı sayısı kaçtır?','256',256,['8','16','64','128','512'],'2⁸ = 256.')
k('s(A) = 3 olduğuna göre A’da tanımlanabilecek simetrik bağıntı sayısı kaçtır?','64',2**6,['8','16','32','128','512'],'3 köşegen ikilisi ve 3 çift serbestçe seçilir: 2⁶ = 64.')
k('A = &#123;1, 2, 3, 4&#125; kümesinde β = &#123;(1, 1), (2, 2), (1, 3), (3, 1)&#125; bağıntısının yansıyan olması için en az kaç ikili eklenmelidir?','2',2,['0','1','3','4','5'],'(3, 3) ve (4, 4) eksiktir.')
k('A = &#123;1, 2, 3, 4, 5, 6&#125; kümesinde “a + b = 7” ile tanımlanan bağıntının kaç elemanı vardır?','6',6,['3','4','5','7','12'],'(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1).')
t.qs('Tam sayılarda aşağıdaki bağıntılardan hangisi denklik bağıntısıdır?','a − b çift sayıdır.',['a, b’den küçüktür.','a + b tek sayıdır.','a, b’yi tam böler.','a ile b arasındaki fark en çok 1’dir.'],'Yansıyan (0 çift), simetrik ve geçişkendir. Sınıfları tek ve çift sayılardır.')
k('1’den 50’ye kadar olan doğal sayılarda, 7’ye bölümünden kalanı aynı olanlar denk sayılıyor. 3’ün denklik sınıfında kaç sayı vardır?','7',sum(i%7==3 for i in range(1,51)),['5','6','8','9','10'],'3, 10, 17, 24, 31, 38, 45.')
k('Gerçek sayılarda a ★ b, a ile b’nin aritmetik ortalaması olsun. (x ★ 4) ★ 10 = 8 olduğuna göre x kaçtır?','8',8,['2','4','6','10','12'],'x ★ 4 = 6 olmalı: {x + 4|2} = 6 → x = 8.')
k('Bir oyunda iki kart a ve b birleşince a ★ b = a + b + 1 puanlık kart çıkıyor. 1, 2, 3 ve 4 puanlık dört kart tek karta inene kadar birleştirilirse son kart kaç puan olur?','13',13,['10','11','12','14','24'],'Her birleştirme 1 puan ekler, 3 birleştirme yapılır: 10 + 3 = 13. İşlem birleşmeli ve değişmeli olduğundan sıra önemsizdir.')
cikti(O,t,'islem-ve-baginti',AD,G)
