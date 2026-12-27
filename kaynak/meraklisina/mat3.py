from mlib import *
AD='Doğrusal Denklem Sistemleri'; G='Doğrusal Cebir'
def coz(A,b): return list(Mx(A).LUsolve(Mx(b)))
def sis(*l): return '<span style="display:inline-grid;vertical-align:middle;border-left:1.6px solid;border-radius:.5em 0 0 .5em;padding:1px .5em;line-height:1.45;margin:0 2px">'+''.join(f'<span>{z}</span>' for z in l)+'</span>'
O=Ozet(AD,'Çözüm sayısı • Gauss yok etme yöntemi • Ters matrisle çözüm<br>Cramer kuralı • Parametreli sistemler')
b=''
for i,(h1,l1,l2,al) in enumerate((('tek çözüm',(0,.9,3.4,-.6),(0,-.4,3.4,1.1),'doğrular kesişir'),('çözüm yok',(0,.9,3.4,.1),(0,.1,3.4,-.7),'doğrular paralel'),('sonsuz çözüm',(0,1,3.4,-.5),(0,1,3.4,-.5),'doğrular çakışık'))):
    x0=20+i*184; Y=lambda v:92-v*42; b+=rc(x0,8,170,146,'#fff','#efc6d0',1.6,10)
    f=lambda l,c,k:ln(x0+14+l[0]*42,Y(l[1]),x0+14+l[2]*42,Y(l[3]),c,k)
    b+=f(l1,K,3 if i<2 else 6)+f(l2,TR,2.4)+tx(x0+85,28,h1,14.5,K)+tx(x0+85,144,al,13,D)
    if i==0: t_=1.3/3; b+=ci(x0+14+42*3.4*t_*1,Y(.9-1.5*t_),4.5,D,D)
O.sayfa('Kaç Çözüm Var?','İki bilinmeyenli her denklem bir doğrudur',svg((10,2,560,158),b,480),['{a₁|a₂} ≠ {b₁|b₂}: tek','{a₁|a₂} = {b₁|b₂} ≠ {c₁|c₂}: yok','{a₁|a₂} = {b₁|b₂} = {c₁|c₂}: sonsuz'],3,
('Karşılaştır',f'{sis("2x + 3y = 5","4x + 6y = 7")} sisteminin kaç çözümü vardır?',[('{2|4} = {3|6} ≠ {5|7}','oranlara bak'),('Çözüm yok','doğrular paralel')]),
('Parametre',f'{sis("kx + 2y = 4","3x + 6y = 12")} sisteminin sonsuz çözümü varsa k kaçtır?',[('{k|3} = {2|6} = {4|12}','üç oran eşit'),('k = 1','çakışık doğrular')]),
'Oranlar eşitse doğruların eğimleri aynıdır: ya hiç kesişmezler ya da üst üste gelirler.',
'Yalnız katsayı oranlarına bakıp sabit terimi unutmak. “Yok” ile “sonsuz”u o ayırır.',
ss((f'{sis("x + y = 7","x − y = 3")} ise x · y kaçtır?','10',10),(f'{sis("2x − y = 1","6x − 3y = k")} sisteminin sonsuz çözümü varsa k kaçtır?','3',3),(f'{sis("x + 2y = 3","4x + ky = 5")} sisteminin çözümü yoksa k kaçtır?','8',8)))
assert coz([[1,1,1],[2,3,1],[1,-1,2]],[6,11,5])==[1,2,3]
b=sm(20,34,[[1,1,1,6],[2,3,1,11],[1,-1,2,5]],38,34,sz=16,hl=[(1,0),(2,0)])+ln(134,30,134,140,TR,1.6)+ok(184,86,222,86,TR)+sm(236,34,[[1,1,1,6],[0,1,-1,-1],[0,-2,1,-1]],38,34,sz=16,hl=[(2,1)])+ln(350,30,350,140,TR,1.6)+ok(400,86,438,86,TR)+sm(452,34,[[1,1,1,6],[0,1,-1,-1],[0,0,-1,-3]],38,34,sz=16)+ln(566,30,566,140,TR,1.6)
b+=tx(203,158,'S₂ − 2S₁, S₃ − S₁',12.5,TR)+tx(419,158,'S₃ + 2S₂',12.5,TR)+tx(528,22,'merdiven biçimi',12.5,D)
O.sayfa('Gauss Yok Etme Yöntemi','Köşegenin altını sıfırla, sondan başa çöz',svg((6,8,614,158),b,540),[],1,
('Merdivenden çöz','Son tablodan x, y, z nedir?',[('−z = −3 → z = 3','3. satır'),('y − z = −1 → y = 2','2. satır'),('x + y + z = 6 → x = 1','1. satır')]),
('Serbest hamleler','Hangi satır işlemleri çözümü değiştirmez?',[('iki satırı yer değiştirmek',''),('satırı 0’dan farklı sayıyla çarpmak',''),('bir satıra başka satırın katını eklemek','')]),
'Satır işlemleri, denklemleri taraf tarafa toplamak ve sayıyla çarpmaktır. Çözüm kümesi aynı kalır.',
'Satır işlemini sabit terime uygulamamak. İşlem satırın tamamına yapılır.',
ss((f'{sis("x + y + z = 6","y + z = 5","2z = 4")} ise y kaçtır?','3',3),(f'{sis("x + y = 5","y + z = 7","x + z = 6")} ise x + y + z kaçtır?','9',9),(f'{sis("x + 2y + z = 8","x + y + z = 6","x + y + 2z = 9")} ise x kaçtır?','1',coz([[1,2,1],[1,1,1],[1,1,2]],[8,6,9])[0])))
A=Mx([[3,2],[4,3]]); assert A.inv()==Mx([[3,-2],[-4,3]]) and A.inv()*Mx([7,10])==Mx([1,2])
b=yz(20,50,'3x + 2y = 7',K,16)+yz(20,80,'4x + 3y = 10',K,16)+ok(150,64,196,64,TR)+sm(212,34,[[3,2],[4,3]],36,32,sz=17)+tx(300,72,'·',22,D)+sm(314,34,[['x'],['y']],32,32,TR,sz=17)+tx(366,72,'=',18,D)+sm(384,34,[[7],[10]],36,32,sz=17)+tx(248,126,'A',15,D)+tx(330,126,'X',15,TR)+tx(402,126,'B',15,D)
O.sayfa('Matris Biçimi ve Ters Matrisle Çözüm','A · X = B ise X = A⁻¹ · B',svg((10,18,440,118),b,440),[],1,
('Çöz','Şekildeki sistemin çözümü nedir?',[(f'A⁻¹ = {M(A.inv())}','ad − bc = 1'),(f'{M(A.inv())} · {M([[7],[10]])}','soldan çarp'),('x = 1, y = 2','sonuç')]),
('Yeni sabitler','Aynı A ile sağ taraf 5 ve 7 olursa çözüm nedir?',[(f'{M(A.inv())} · {M([[5],[7]])}','A⁻¹ yeniden kullanılır'),('x = 1, y = 1','sonuç')]),
'A⁻¹ bir kez bulununca sağ taraf değişse de yeniden işlem yapmak gerekmez; tek bir çarpım yeter.',
'det A = 0 iken bu yolu denemek. O zaman A⁻¹ yoktur; sistemin ya çözümü yoktur ya da sonsuz çözümü vardır.',
ss((f'{sis("2x + y = 8","5x + 3y = 21")} ise x kaçtır?','3',coz([[2,1],[5,3]],[8,21])[0]),(f'{sis("x + 2y = 1","2x + 5y = 4")} ise x + y kaçtır?','−1',sum(coz([[1,2],[2,5]],[1,4]))),(f'A⁻¹ = {M([[1,2],[0,1]])} ve A · X = {M([[3],[4]])} ise X’in ögeleri toplamı kaçtır?','15',15)))
assert A.inv()*Mx([5,7])==Mx([1,1])
C=[[2,5],[3,-1]]; assert coz(C,[1,10])==[3,-1]
b=yz(16,54,'2x + 5y = 1',K,15.5)+yz(16,82,'3x − y = 10',K,15.5)
for i,(ad,r,hl,v) in enumerate((('D',C,(),-17),('Dx',[[1,5],[10,-1]],[(0,0),(1,0)],-51),('Dy',[[2,1],[3,10]],[(0,1),(1,1)],17))):
    x0=166+i*134; assert Mx(r).det()==v; b+=tx(x0-22,72,ad+' =',14.5,TR)+sm(x0,36,r,38,32,sz=16,hl=hl,det=True,bg='#fff0c9')+tx(x0+38,124,'= '+str(v).replace('-','−'),15,D)
O.sayfa('Cramer Kuralı','Aranan bilinmeyenin sütununa sabitleri yaz',svg((8,20,530,116),b,490),['x = {Dx|D}','y = {Dy|D}'],2,
('Şekildeki sistem','x ve y kaçtır?',[('x = {−51|−17} = 3','Dx ÷ D'),('y = {17|−17} = −1','Dy ÷ D'),('2 · 3 + 5 · (−1) = 1','denetle')]),
('Yalnız y',f'{sis("x + y + z = 6","2x − z = −1","x + 3z = 10")} ise y kaçtır?',[(f'D = {Dt([[1,1,1],[2,0,-1],[1,0,3]])} = −7','katsayılar'),(f'Dy = {Dt([[1,6,1],[2,-1,-1],[1,10,3]])} = −14','2. sütuna sabitler'),('y = 2','Dy ÷ D')]),
'D paydadadır. D ≠ 0 ise tek çözüm vardır; bu, A⁻¹’in var olmasıyla aynı koşuldur.',
'Sabitleri yanlış sütuna yazmak. x için 1. sütun, y için 2. sütun değişir.',
ss((f'{sis("4x + 3y = 11","x − 2y = 0")} ise x kaçtır?','2',coz([[4,3],[1,-2]],[11,0])[0]),('D = 6, Dx = 18, Dy = −12 ise x + y kaçtır?','1',1),(f'{sis("5x + 2y = 3","7x + 3y = 5")} ise y kaçtır?','4',coz([[5,2],[7,3]],[3,5])[1])))
assert Mx([[1,1,1],[2,0,-1],[1,0,3]]).det()==-7 and Mx([[1,6,1],[2,-1,-1],[1,10,3]]).det()==-14 and coz([[1,1,1],[2,0,-1],[1,0,3]],[6,-1,10])==[1,2,3]
b=rc(200,8,170,38,'#fcf1f3',K,1.8,10)+tx(285,33,'det A kaç?',15,K)+ok(230,48,140,82,TR)+ok(340,48,420,82,TR)+tx(150,62,'≠ 0',14,TR)+tx(420,62,'= 0',14,TR)+rc(40,86,180,40,'#fff3dc','#e6c07a',1.6,10)+tx(130,111,'tek çözüm',14.5,D)+rc(300,86,270,40,'#fff3dc','#e6c07a',1.6,10)+tx(435,111,'çözüm yok ya da sonsuz çözüm',14,D)
O.sayfa('Parametreli ve Homojen Sistemler','Sağ taraf hep 0 ise x = y = 0 her zaman çözümdür',svg((30,2,550,130),b,450),[],1,
('Homojen',f'{sis("kx + 4y = 0","x + ky = 0")} sisteminin sıfırdan farklı çözümü varsa k hangi değerleri alabilir?',[('k² − 4 = 0','det = 0 olmalı'),('k = 2 ya da k = −2','iki değer')]),
('Karışım','%10 ve %40 tuzlu sulardan %20’lik 30 litre karışım için kaçar litre gerekir?',[(sis('x + y = 30','0,1x + 0,4y = 6'),'litre ve tuz'),('0,3y = 3 → y = 10','yok et'),('x = 20 L, y = 10 L','sonuç')]),
'det A ≠ 0 ise homojen sistemin tek çözümü sıfırdır. Başka çözüm istiyorsak det A = 0 olmalıdır.',
'det A = 0 görünce hemen “çözüm yok” demek. Homojen sistemde o zaman sonsuz çözüm vardır.',
ss((f'{sis("2x + 3y = 0","4x + ky = 0")} sisteminin sıfırdan farklı çözümü varsa k kaçtır?','6',6),(f'{sis("x + ky = 1","kx + 9y = 3")} sisteminin sonsuz çözümü varsa k kaçtır?','3',3),('Bir çiftlikte tavuk ve koyunların 30 başı, 84 ayağı var. Koyun sayısı kaçtır?','12',12)))
# ---- test
t=TestM(AD,'<span>Çözüm sayısı • Gauss • Ters matris •</span><span>Cramer kuralı • Parametreli sistemler</span>',113)
def cz(l,A,b,istek,g,ans,pool,coz_): v=coz(A,b); t.q(f'{sis(*l)} sistemine göre {istek} kaçtır?',ans,g(*v),pool,coz_)
cz(('3x + y = 11','x − y = 1'),[[3,1],[1,-1]],[11,1],'x · y',lambda a,b:a*b,'6',['2','3','5','8','12'],'Taraf tarafa topla: 4x = 12, x = 3, y = 2.')
t.q(f'{sis("3x + ky = 5","6x + 10y = 7")} sisteminin çözümü olmadığına göre k kaçtır?','5',5,['2','3','4','6','10'],'{3|6} = {k|10} ≠ {5|7} → k = 5.')
t.q(f'{sis("ax + 3y = 6","4x + 6y = b")} sisteminin sonsuz çözümü olduğuna göre a + b kaçtır?','14',14,['8','10','12','16','20'],'{a|4} = {3|6} = {6|b} → a = 2, b = 12.')
t.q(f'{sis("(k + 1)x + 2y = 3","3x + ky = 1")} sisteminin tek çözümü olduğuna göre k’nin alamayacağı değerlerin çarpımı kaçtır?','−6',-6,['−5','−3','−2','6','−1'],'k(k + 1) − 6 = 0 → k = 2, k = −3. Çarpım −6.')
cz(('x + y + z = 9','y + z = 7','y − z = 1'),[[1,1,1],[0,1,1],[0,1,-1]],[9,7,1],'x · y · z',lambda a,b,c:a*b*c,'24',['12','18','20','30','36'],'x = 2. y + z = 7, y − z = 1 → y = 4, z = 3.')
cz(('x + y + z = 6','2x + y − z = 1','x − y + 2z = 5'),[[1,1,1],[2,1,-1],[1,-1,2]],[6,1,5],'z',lambda a,b,c:c,'3',['1','2','4','5','0'],'2. − 2 · 1.: −y − 3z = −11. 3. − 1.: −2y + z = −1. Buradan z = 3, y = 2, x = 1.')
cz(('x + y = 8','y + z = 11','x + z = 9'),[[1,1,0],[0,1,1],[1,0,1]],[8,11,9],'x + y + z',lambda a,b,c:a+b+c,'14',['12','13','15','18','28'],'Üçünü topla: 2(x + y + z) = 28.')
A=Mx([[1,2],[3,7]]); t.qm(f'{sis("x + 2y = 4","3x + 7y = 13")} sisteminin ters matrisle çözümünde X = A⁻¹ · B yazılıyor. A⁻¹ aşağıdakilerden hangisidir?',A.inv(),[A,[[7,2],[3,1]],[[1,-2],[-3,7]],[[-7,2],[3,-1]]],'ad − bc = 7 − 6 = 1. a ile d yer, b ile c işaret değiştirir.')
t.q(f'A⁻¹ = {M([[2,-1],[-3,2]])} ve A · {M([["x"],["y"]])} = {M([[4],[5]])} olduğuna göre x + y kaçtır?','1',1,['−2','−1','3','5','9'],'x = 8 − 5 = 3, y = −12 + 10 = −2.')
t.q(f'{sis("3x − 2y = 7","5x + 4y = 8")} sistemi Cramer kuralıyla çözülürken x = {{Dx|D}} yazılıyor. Dx kaçtır?','44',Mx([[7,-2],[8,4]]).det(),['12','22','28','−11','36'],f'Dx = {Dt([[7,-2],[8,4]])} = 28 + 16 = 44.')
t.q(f'{sis("x + 2y − z = 3","2x + y + z = 6","x − y + 3z = 5")} sisteminde D katsayılar determinantı kaçtır?','−3'.replace('−3',say(Mx([[1,2,-1],[2,1,1],[1,-1,3]]).det())),Mx([[1,2,-1],[2,1,1],[1,-1,3]]).det(),['−9','−6','0','6','9'],'Sarrus: (3 + 2 + 2) − (−1 − 1 + 12) = 7 − 10 = −3.')
t.q(f'{sis("kx + 3y = 0","12x + ky = 0")} sisteminin (0, 0)’dan başka çözümü olduğuna göre k’nin pozitif değeri kaçtır?','6',6,['3','4','8','9','12'],'k² − 36 = 0 → k = 6.')
t.q(f'{sis("x + y + z = 2","x + 2y + 3z = 5","x + 3y + kz = 9")} sisteminin çözümü olmadığına göre k kaçtır?','5',5,['3','4','6','7','8'],'2. − 1.: y + 2z = 3. 3. − 1.: 2y + (k − 1)z = 7. k − 1 = 4 iken sol taraf 2 katı olur ama 6 ≠ 7. k = 5.')
p=Pl(200,146,(-.6,6),(-.6,5.7)); p.f(lambda v:5-v,.2,5.4).f(lambda v:v/2+.5,-.6,5.6,TR).n(3,2,D).l(3,2,'A',0,-10,D,14).l(5,0,'5',2,18,'#444').l(0,5,'5',-11,8,'#444').l(5.6,3.3,'x − 2y = −1',-8,-10,TR,13).l(4.6,.4,'x + y = 5',22,-14,K,13,'start')
t.q('Şekilde x + y = 5 ve x − 2y = −1 doğruları A noktasında kesişmektedir.','6',6,['3','4','5','8','{25|4}'],'Taraf tarafa çıkar: 3y = 6, y = 2, x = 3. A(3, 2), çarpım 6.',p.yaz(50,240),'A noktasının koordinatları çarpımı kaçtır?')
t.q('%20 ve %50 şekerli iki şuruptan %30’luk 60 mL karışım hazırlanıyor. %50’lik şuruptan kaç mL kullanılır?','20',20,['10','15','24','30','40'],'x + y = 60, 0,2x + 0,5y = 18 → 0,3y = 6, y = 20.')
t.q('3 kalem ve 2 defter 130 TL, 1 kalem ve 4 defter 160 TL’dir. 1 kalem ve 1 defter kaç TL’dir?','55',55,['45','50','60','65','72,5'],'3x + 2y = 130, x + 4y = 160 → 10y = 350, y = 35, x = 20. Toplam 55.')
t.q('y = ax² + bx + c parabolü (0, 1), (1, 4) ve (−1, 2) noktalarından geçtiğine göre a kaçtır?','2',2,['1','{3|2}','3','4','−1'],'c = 1; a + b = 3, a − b = 1 → a = 2, b = 1.')
t.q('x · C₃H₈ + y · O₂ → z · CO₂ + 4 · H₂O tepkimesi denkleştirildiğinde x + y + z kaçtır?','9',9,['6','7','8','10','13'],'H: 8x = 8 → x = 1. C: z = 3x = 3. O: 2y = 2z + 4 = 10 → y = 5. Toplam 9.')
t.qs(f'{sis("x + y + z = 3","2x + 2y + 2z = 6","x − y = 0")} sistemi için aşağıdakilerden hangisi doğrudur?','Sonsuz çözümü vardır.',['Çözümü yoktur.','Tek çözümü (1, 1, 1)’dir.','Tam iki çözümü vardır.','Katsayılar determinantı 2’dir.'],'2. denklem 1.’nin 2 katıdır, yeni bilgi vermez. y = x, z = 3 − 2x: her x için bir çözüm.')
b=ci(60,80,16,'#fcf1f3',K,2)+ci(170,30,16,'#fcf1f3',K,2)+ci(170,130,16,'#fcf1f3',K,2)+ok(4,80,42,80,D)+ok(76,72,154,38,TR)+ok(76,88,154,122,TR)+ok(170,48,170,112,TR)+ok(188,30,232,30,D)+ok(188,130,232,130,D)+tx(18,70,'100',13,D)+tx(108,44,'x',15,TR)+tx(108,126,'y',15,TR)+tx(184,86,'z',15,TR,'start')+tx(214,20,'60',13,D)+tx(214,150,'40',13,D)
t.q('Şekilde bir kavşak ağındaki yollardan saatte geçen araç sayıları verilmiştir. Her kavşağa giren araç sayısı çıkana eşittir ve y = 25’tir.','15',15,['10','20','25','35','75'],'x + y = 100 → x = 75. Üst kavşak: x = z + 60 → z = 15. Alt kavşak: 25 + 15 = 40.',svg((-6,6,250,152),b,225),'z kaçtır?')
cikti(O,t,'dogrusal-denklem-sistemleri',AD,G)
