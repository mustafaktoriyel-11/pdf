from mlib import *
AD='Matrisler'; G='Doğrusal Cebir'
O=Ozet(AD,'Toplama ve transpoz • Matris çarpımı • Kuvvetler<br>Ters matris • Döndürme')
b=sm(150,34,[[2,-1,4],[0,3,5]],46,38,hl=[(1,0),(1,1),(1,2)],sz=18)+tx(130,58,'1. satır',13,D,'end')+tx(130,96,'2. satır',13,TR,'end')+''.join(tx(173+46*i,24,f'{i+1}. sütun' if i==0 else f'{i+1}.',12.5,D) for i in range(3))+tx(330,58,'2 satır, 3 sütun: 2 × 3 matris',14,K,'start')+tx(330,86,'2. satır, 1. sütundaki öge 0',14,TR,'start')
A=Mx([[1,2],[3,0]]); B=Mx([[4,-1],[2,5]])
O.sayfa('Matris Nedir? Toplama ve Transpoz','Sayıları satır ve sütunlara diz',svg((60,6,520,112),b,490),['toplama: aynı yerdeki ögeler toplanır',f'A{us("T")}: satırlar sütun olur'],2,
('Topla ve çarp',f'A = {M(A)}, B = {M(B)} ise 2A + B nedir?',[(f'{M(2*A)} + {M(B)}','A’yı 2 ile çarp'),(M(2*A+B),'yer yer topla')]),
('Transpoz',f'A = {M([[1,2,3],[4,5,6]])} ise A{us("T")} nedir?',[(M(Mx([[1,2,3],[4,5,6]]).T),'1. satır 1. sütun oldu'),('2 × 3 → 3 × 2','boyut da döner')]),
'Matris bir tablodur. Aynı düzendeki iki tablo toplanırken karşılıklı hücreler toplanır.',
'Boyutları farklı matrisleri toplamak. 2 × 3 ile 3 × 2 matris toplanamaz.',
ss((f'{M([[5,1],[0,2]])} − {M([[2,4],[-1,2]])} farkının ögelerinin toplamı kaçtır?','1',sum(Mx([[5,1],[0,2]])-Mx([[2,4],[-1,2]]))),(f'{M([["a",3],[1,"b"]])} + {M([[2,0],[4,1]])} = {M([[7,3],[5,6]])} ise a + b kaçtır?','10',10),('A, 4 × 2 matris ise transpozunun kaç satırı vardır?','2',2)))
A=Mx([[1,2],[3,4]]); B=Mx([[5,6],[7,8]])
b=sm(40,30,A.tolist(),40,36,hl=[(0,0),(0,1)],sz=18)+tx(140,72,'·',24,D)+sm(160,30,B.tolist(),40,36,hl=[(0,0),(1,0)],sz=18)+tx(262,72,'=',20,D)+sm(286,30,(A*B).tolist(),46,36,hl=[(0,0)],sz=18,bg='#fff0c9')+tx(420,58,'1 · 5 + 2 · 7 = 19',16,TR,'start')+tx(420,84,'satır ile sütunu çarp, topla',13,D,'start')
O.sayfa('Matris Çarpımı','Soldakinin satırı × sağdakinin sütunu',svg((24,16,600,98),b,520),['(m × n) · (n × p) = m × p'],1,
('Adım adım',f'{M([[2,1],[0,3]])} · {M([[1,4],[2,5]])} çarpımı nedir?',[('2 · 1 + 1 · 2 = 4, 2 · 4 + 1 · 5 = 13','1. satır'),('0 · 1 + 3 · 2 = 6, 0 · 4 + 3 · 5 = 15','2. satır'),(M(Mx([[2,1],[0,3]])*Mx([[1,4],[2,5]])),'sonuç')]),
('Alışveriş',f'Fiyatlar {M([[10,25]])} TL (kalem, defter). 3 kalem ve 2 defter kaç TL eder?',[(f'{M([[10,25]])} · {M([[3],[2]])}','1 × 2 ve 2 × 1'),('10 · 3 + 25 · 2 = 80','1 × 1 sonuç')]),
'Alışveriş toplamı bir çarpımdır: her fiyat kendi adediyle çarpılır, sonuçlar toplanır.',
'Aynı yerdeki ögeleri çarpmak. Ayrıca A · B ile B · A çoğu zaman farklıdır.',
ss((f'{M([[1,2]])} · {M([[3],[4]])} kaçtır?','11',11),('A, 2 × 3 ve B, 3 × 4 matris ise A · B’nin kaç ögesi vardır?','8',8),(f'{M([[1,0],[2,1]])} · {M([[3,1],[1,2]])} çarpımının 2. satır, 1. sütun ögesi kaçtır?','7',(Mx([[1,0],[2,1]])*Mx([[3,1],[1,2]]))[1,0])))
N=Mx([[1,1],[0,1]]); assert N**5==Mx([[1,5],[0,1]]) and Mx([[1,2],[0,1]])**10==Mx([[1,20],[0,1]]) and Mx([[0,1],[-1,0]])**2==-sp.eye(2)
b=''
for i in range(4): b+=sm(40+i*140,30,(N**(i+1)).tolist(),36,32,hl=[(0,1)],sz=17,bg='#fff0c9')+tx(76+i*140,20,ts('A',str(i+1)) if i else 'A',15,D)+(tx(144+i*140,68,'→',18,TR) if i<3 else '')
O.sayfa('Birim Matris ve Kuvvetler','Birkaç kuvveti hesapla, örüntüyü gör',svg((24,2,520,100),b,480),[f'I = {M([[1,0],[0,1]])}','A · I = I · A = A'],2,
('Örüntü',f'A = {M([[1,2],[0,1]])} ise A{us("10")} nedir?',[(f'A² = {M([[1,4],[0,1]])}','2 artıyor'),(f'A{us("n")} = {M([[1,"2n"],[0,1]])}','örüntü'),(M([[1,20],[0,1]]),'n = 10')]),
('Dönen kuvvet',f'A = {M([[0,1],[-1,0]])} ise A{us("6")} nedir?',[('A² = −I','hesapla'),('A⁴ = I','karesini al'),('A⁶ = A⁴ · A² = −I','sonuç')]),
'Birim matris sayılardaki 1 gibidir. Kuvvetlerden biri ±I olunca büyük üsler kolayca küçülür.',
'(A + B)² = A² + 2AB + B² yazmak. AB ile BA farklı olabilir: doğrusu A² + AB + BA + B²’dir.',
ss((f'A = {M([[1,0],[3,1]])} ise A{us("4")}’ün 2. satır, 1. sütun ögesi kaçtır?','12',(Mx([[1,0],[3,1]])**4)[1,0]),(f'A = {M([[2,0],[0,3]])} ise A³’ün ögeleri toplamı kaçtır?','35',35),('A² = I ise A⁹ aşağıdakilerden hangisidir: I mı, A mı?','A',None)))
A=Mx([[2,1],[5,3]]); assert A.inv()==Mx([[3,-1],[-5,2]])
b=sm(40,34,[['a','b'],['c','d']],42,38,hl=[(0,0),(1,1)],sz=19)+ok(140,72,206,72,TR,3)+tx(173,60,'tersi',13,TR)+tx(226,66,'1',16,D)+ln(222-10,72,222+46,72,D,1.6)+tx(240,90,'ad − bc',14,D)+tx(233,66,'',1)+sm(284,34,[['d','−b'],['−c','a']],46,38,hl=[(0,0),(1,1)],sz=19)+tx(400,60,'a ile d yer değiştirir,',13.5,D,'start')+tx(400,82,'b ile c işaret değiştirir.',13.5,D,'start')
b=b.replace(tx(226,66,'1',16,D),tx(240,66,'1',16,D))
O.sayfa('Ters Matris','A · A⁻¹ = I &nbsp;•&nbsp; ad − bc ≠ 0 olmalı',svg((24,20,560,104),b,500),[],1,
('Tersini bul',f'A = {M(A)} ise A⁻¹ nedir?',[('ad − bc = 6 − 5 = 1','önce bu sayı'),(M(A.inv()),'yer ve işaret değiştir'),('A · A⁻¹ = I','çarpıp denetle')]),
('Matris denklemi',f'{M(A)} · X = {M([[4],[11]])} ise X nedir?',[(f'X = {M(A.inv())} · {M([[4],[11]])}','soldan A⁻¹ ile çarp'),(M(A.inv()*Mx([4,11])),'sonuç')]),
'A · A⁻¹ = I olduğundan A⁻¹, A’nın yaptığını geri alır. ad − bc = 0 ise geri dönüş yoktur.',
'Tersi yanlış taraftan çarpmak. A · X = B ise X = A⁻¹ · B’dir, B · A⁻¹ değildir.',
ss((f'{M([[3,2],[4,3]])} matrisinin tersinin ögeleri toplamı kaçtır?','0',sum(Mx([[3,2],[4,3]]).inv())),(f'{M([["k",2],[6,4]])} matrisinin tersi yoksa k kaçtır?','3',3),(f'{M([[1,1],[0,2]])} matrisinin tersinin 2. satır, 2. sütun ögesi kaçtır?','{1|2}',R(1,2))))
p=Pl(200,150,(-1.8,3.6),(-.4,3.6)); b0=''
p.b+=ok(p.X(0),p.Y(0),p.X(3),p.Y(1),K,3)+ok(p.X(0),p.Y(0),p.X(-1),p.Y(3),TR,3); p.l(3,1,'(3, 1)',10,18,K,13.5,'middle').l(-1,3,'(−1, 3)',-6,-8,TR,13.5)
import math as m_
a0=m_.degrees(m_.atan2(1*p.H/4,3*p.W/5.4)); p.b+=yay(p.X(0),p.Y(0),30,m_.degrees(m_.atan2(p.Y(0)-p.Y(1),p.X(3)-p.X(0))),m_.degrees(m_.atan2(p.Y(0)-p.Y(3),p.X(-1)-p.X(0))),D,1.8)
r90=Mx([[0,-1],[1,0]]); assert r90*Mx([3,1])==Mx([-1,3])
O.sayfa('Döndürme Matrisi','Bilgisayar oyunlarında dönüşler matris çarpımıyla yapılır',p.yaz(250,460).replace('</svg>',yz(290,60,'90° döndürme:',D,14)+sm(300,72,[[0,-1],[1,0]],36,30,TR,sz=17)+yz(290,158,'(3, 1) → (−1, 3)',K,14)+'</svg>'),[f'θ kadar döndürme: {M([["cos θ","−sin θ"],["sin θ","cos θ"]])}'],1,
('Noktayı döndür','(4, 2) noktası orijin etrafında 90° dönünce hangi noktaya gelir?',[(f'{M(r90)} · {M([[4],[2]])}','matrisle çarp'),(f'{M([[-2],[4]])} → (−2, 4)','görüntü')]),
('Art arda','30° ve 60° döndürmelerin matrislerini çarpınca ne bulunur?',[('30° + 60° = 90°','dönüşler eklenir'),(M(r90),'90° döndürme matrisi')]),
'Matrisin 1. sütunu (1, 0)’ın, 2. sütunu (0, 1)’in gittiği yerdir. Gerisi bu ikisinden kurulur.',
'Eksi işaretini yanlış yere koymak. Saat yönünün tersine dönüşte −sin θ sağ üsttedir.',
ss(('(1, 5) noktası orijin etrafında 90° dönünce ordinatı kaç olur?','1',1),('60° döndürme matrisinin ögeleri toplamı kaçtır?','1',1),('90° döndürme matrisinin karesi kaç derecelik döndürmedir?','180',180)))
# ---- test
t=TestM(AD,'<span>Toplama • Çarpma • Kuvvet •</span><span>Ters matris • Döndürme</span>',91)
A=Mx([[2,-1],[3,4]]); B=Mx([[1,5],[-2,0]])
t.qm(f'A = {M(A)} ve B = {M(B)} olduğuna göre 3A − B aşağıdakilerden hangisidir?',3*A-B,[3*A+B,A-B,3*(A-B),[[5,-8],[7,12]]],f'3A = {M(3*A)}. B’yi yer yer çıkar.')
t.q(f'{M([["x + 1",3],[2,"y"]])} = {M([[5,3],[2,"x − 1"]])} olduğuna göre x + y kaçtır?','7',7,['4','5','6','8','9'],'x + 1 = 5 → x = 4. y = x − 1 = 3. Toplam 7.')
C=Mx([[1,2,0],[3,-1,4]])
t.q(f'A = {M(C)} olmak üzere A{us("T")} matrisinin 3. satırındaki ögelerin toplamı kaçtır?','4',sum(C.T[2,:]),['−1','2','3','6','0'],f'A{us("T")}’nin 3. satırı A’nın 3. sütunudur: 0 + 4 = 4.')
A=Mx([[1,2],[0,3]]); B=Mx([[4,1],[2,-1]])
t.qm(f'A = {M(A)} ve B = {M(B)} olduğuna göre A · B aşağıdakilerden hangisidir?',A*B,[B*A,[[4,2],[0,-3]],[[8,-1],[6,3]],[[6,-1],[6,-3]]],'1. satır: 4 + 4 = 8, 1 − 2 = −1. 2. satır: 6, −3.')
t.q('A, 3 × 2 ve A · B, 3 × 5 türünde matrislerdir. B matrisinin kaç ögesi vardır?','10',10,['6','8','12','15','30'],'(3 × 2) · (2 × 5) = 3 × 5. B, 2 × 5 türündedir: 10 öge.')
t.q(f'{M([[1,"a"]])} · {M([[3,1],[2,4]])} = {M([[9,13]])} olduğuna göre a kaçtır?','3',3,['1','2','4','5','6'],'3 + 2a = 9 → a = 3. Denetim: 1 + 4 · 3 = 13.')
A=Mx([[1,3],[0,1]]); t.q(f'A = {M(A)} olduğuna göre A{us("20")} matrisinin ögeleri toplamı kaçtır?','62',sum(A**20),['23','60','64','122','20'],f'A{us("n")} = {M([[1,"3n"],[0,1]])}. n = 20: 1 + 60 + 0 + 1 = 62.')
A=Mx([[0,-1],[1,0]]); t.qm(f'A = {M(A)} olduğuna göre A{us("2027")} aşağıdakilerden hangisidir?',A**2027,[A,sp.eye(2),-sp.eye(2),[[0,1],[1,0]]],f'A² = −I, A⁴ = I. 2027 = 4 · 506 + 3 olduğundan A{us("2027")} = A³ = −A.')
A=Mx([[2,1],[1,1]]); t.q(f'A = {M(A)} ve A² = p · A + q · I olduğuna göre p + q kaçtır?','2',2,['−1','1','3','4','5'],f'A² = {M(A**2)}. Sağ üst: 3 = p. Sol üst: 5 = 2p + q → q = −1. Toplam 2.'); assert A**2==3*A-sp.eye(2)
A=Mx([[4,3],[5,4]]); t.qm(f'{M(A)} matrisinin tersi aşağıdakilerden hangisidir?',A.inv(),[[[4,3],[5,4]],[[-4,3],[5,-4]],[[4,-5],[-3,4]],[[4,-3],[5,4]]],'ad − bc = 16 − 15 = 1. a ile d yer değiştirir, b ile c işaret değiştirir.')
t.q(f'{M([["k + 1",2],[3,"k"]])} matrisinin tersi olmadığına göre k’nin alabileceği değerlerin toplamı kaçtır?','−1',-1,['−6','−5','1','5','6'],'k(k + 1) − 6 = 0 → k² + k − 6 = 0. Kökler 2 ve −3, toplam −1.')
A=Mx([[1,2],[1,3]]); X=A.inv()*Mx([5,7]); t.q(f'{M(A)} · {M([["x"],["y"]])} = {M([[5],[7]])} olduğuna göre x · y kaçtır?','2',X[0]*X[1],['1','3','4','6','12'],f'Tersi {M(A.inv())}. x = 15 − 14 = 1, y = −5 + 7 = 2.')
P1=Mx([[3,2],[1,1]]); B1=Mx([[1,0],[2,5]]); t.q(f'A = {M(P1)} ve B = {M(B1)} olduğuna göre A · X = B eşitliğini sağlayan X matrisinin 1. satır, 1. sütun ögesi kaçtır?','−3',(P1.inv()*B1)[0,0],['−5','−1','1','3','5'],f'A⁻¹ = {M(P1.inv())}. 1 · 1 + (−2) · 2 = −3.')
A=Mx([[1,1],[0,2]]); B=Mx([[2,0],[1,1]]); t.qm(f'A = {M(A)} ve B = {M(B)} olduğuna göre A · B − B · A aşağıdakilerden hangisidir?',A*B-B*A,[sp.zeros(2),B*A-A*B,A*B,B*A],f'AB = {M(A*B)}, BA = {M(B*A)}.')
t.q('A bir kare matris ve A² = 2A + 3I olduğuna göre A⁻¹ aşağıdakilerden hangisidir?'.replace('aşağıdakilerden hangisidir?','için A⁻¹ = m · A + n · I eşitliğinde m + n kaçtır?').replace('olduğuna göre A⁻¹ için','olduğuna göre'),'−{1|3}',-R(1,3),['−1','{1|3}','{2|3}','1','−{2|3}'],'A · (A − 2I) = 3I → A⁻¹ = {1|3}A − {2|3}I. m + n = −{1|3}.')
p=Pl(200,130,(-4.6,3.2),(-.4,4.6)); p.b+=ok(p.X(0),p.Y(0),p.X(2),p.Y(4),K,3)+ok(p.X(0),p.Y(0),p.X(-4),p.Y(2),TR,3); p.l(2,4,'A(2, 4)',8,2,K,13,'start').l(-4,2,'B',-10,-2,TR,14).l(0,0,'O',11,16,'#444')
t.q('A(2, 4) noktası orijin etrafında, saat yönünün tersine 90° döndürülünce B noktası elde ediliyor.','−2',-2,['−6','−4','2','6','4'],f'{M(r90)} · {M([[2],[4]])} = {M([[-4],[2]])}. B(−4, 2), toplam −2.',p.yaz(30,225),'B noktasının koordinatları toplamı kaçtır?')
t.qm('Orijin etrafında 180° döndürmenin matrisi aşağıdakilerden hangisidir?',-sp.eye(2),[sp.eye(2),r90,[[0,1],[1,0]],[[-1,0],[0,1]]],'cos 180° = −1, sin 180° = 0.')
t.q(f'Bir kırtasiyenin iki gündeki satışı {M([[4,1],[2,3]])} matrisidir (satırlar gün, sütunlar kalem ve defter). Kalem 20, defter 50 TL olduğuna göre iki günün toplam geliri kaç TL’dir?','320',320,['130','190','280','300','350'],f'{M([[4,1],[2,3]])} · {M([[20],[50]])} = {M([[130],[190]])}. Toplam 320.')
t.q(f'Bir şehirde her yıl merkezde oturanların %10’u çevreye, çevredekilerin %20’si merkeze taşınıyor. Geçiş matrisi {M([["0,9","0,2"],["0,1","0,8"]])}’dir. Bu yıl merkezde 100 bin, çevrede 50 bin kişi varsa seneye merkezde kaç bin kişi olur?','100',100,['90','95','105','110','120'],'0,9 · 100 + 0,2 · 50 = 90 + 10 = 100. Bu dağılım dengededir, değişmez.')
F=Mx([[1,1],[1,0]]); t.q(f'A = {M(F)} matrisinin kuvvetlerinde Fibonacci sayıları çıkar. A{us("8")} matrisinin sol üst ögesi kaçtır?','34',(F**8)[0,0],['13','21','55','8','89'],f'A² = {M(F**2)}, A⁴ = {M(F**4)}. A⁸’in sol üstü 25 + 9 = 34.')
cikti(O,t,'matrisler',AD,G)
