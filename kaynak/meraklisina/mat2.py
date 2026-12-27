from mlib import *
AD='Determinant'; G='Doğrusal Cebir'
O=Ozet(AD,'2 × 2 ve alan • Sarrus kuralı • Satıra göre açılım<br>Özellikler • Üçgenin alanı')
p=Pl(210,140,(-.3,5.4),(-.3,4.5)); X,Y=p.X,p.Y; p.b=pg([(X(a),Y(b_)) for a,b_ in((0,0),(3,1),(5,4),(2,3))],'#f7dfe5','none',0)+p.b+ok(X(0),Y(0),X(3),Y(1),K,3)+ok(X(0),Y(0),X(2),Y(3),TR,3)+ln(X(3),Y(1),X(5),Y(4),'#c9a5af',1.6,'5 4')+ln(X(2),Y(3),X(5),Y(4),'#c9a5af',1.6,'5 4'); p.l(3,1,'(3, 1)',12,16,K,13).l(2,3,'(2, 3)',-10,-7,TR,13).l(2.5,2,'alan 7',0,5,K,15)
O.sayfa('2 × 2 Determinant ve Alan','Köşegenlerin çarpımlarının farkı',p.yaz(300,520).replace('</svg>',sm(304,40,[[3,1],[2,3]],38,34,K,hl=[(0,0),(1,1)],sz=18,det=True)+yz(392,80,'= 3 · 3 − 1 · 2',D,15)+yz(304,136,'= 7 = paralelkenarın alanı',TR,14.5)+'</svg>'),[f'{Dt([["a","b"],["c","d"]])} = a · d − b · c'],1,
('Hesapla',f'{Dt([[5,-2],[3,4]])} kaçtır?',[('5 · 4 − (−2) · 3','ad − bc'),(chk('26',Mx([[5,-2],[3,4]]).det()),'20 + 6')]),
('Bilinmeyen',f'{Dt([["x",3],[2,"x − 1"]])} = 0 ise x kaçtır?',[('x(x − 1) − 6 = 0','ad − bc'),('(x − 3)(x + 2) = 0','çarpanla'),('x = 3 ya da x = −2','iki kök')]),
'Satırlar iki kenar oku olsun: determinant, bu iki okun kurduğu paralelkenarın alanıdır (işaretli).',
'ad + bc yazmak ya da b · c’nin işaretini kaçırmak.',
ss((f'{Dt([[7,2],[3,1]])} kaçtır?','1',1),(f'{Dt([["k",4],[2,3]])} = 10 ise k kaçtır?','6',6),('Kenarları (4, 0) ve (1, 3) okları olan paralelkenarın alanı kaçtır?','12',12)))
S3=Mx([[1,2,3],[0,4,1],[2,1,5]]); assert S3.det()==(20+4+0)-(24+1+0)==-1
rows=[[1,2,3,1,2],[0,4,1,0,4],[2,1,5,2,1]]; w,h=46,38; x0,y0=40,30; b=''
for j in range(3): b+=ln(x0+j*w+12,y0+8,x0+(j+2)*w+w-12,y0+3*h-8,'#9fc5a8',9)
for j in range(2,5): b+=ln(x0+j*w+w-12,y0+8,x0+(j-2)*w+12,y0+3*h-8,'#efb3c0',9)
b=f'<g opacity=".55">{b}</g>'
for i,r in enumerate(rows):
    for j,v in enumerate(r): b+=tx(x0+j*w+w/2,y0+i*h+h/2+6,str(v),18,K if j<3 else '#a07a84')
b+=ln(x0,y0-2,x0,y0+3*h+2,K,2.2)+ln(x0+3*w,y0-2,x0+3*w,y0+3*h+2,K,2.2)+yz(300,54,'yeşil: 1·4·5 + 2·1·2 + 3·0·1 = 24','#1c6b34',14)+yz(300,84,'pembe: 3·4·2 + 1·1·1 + 2·0·5 = 25',A,14)+yz(300,118,'determinant = 24 − 25 = −1',D,15)
O.sayfa('3 × 3 Determinant: Sarrus Kuralı','İlk iki sütunu sağa yaz, köşegenleri çarp',svg((24,16,590,140),b,520),[],1,
('Uygula',f'{Dt([[2,1,0],[1,3,2],[0,1,1]])} kaçtır?',[('6 + 0 + 0 = 6','aşağı köşegenler'),('0 + 4 + 1 = 5','yukarı köşegenler'),(chk('1',Mx([[2,1,0],[1,3,2],[0,1,1]]).det()),'fark')]),
('Üçgensel',f'{Dt([[2,7,5],[0,3,9],[0,0,4]])} kaçtır?',[('2 · 3 · 4 = 24','köşegen çarpımı'),('Öbür çarpımların hepsinde 0 var.','')]),
'Altı çarpımın her birinde her satırdan ve her sütundan tam bir öge bulunur.',
'Sarrus kuralını 4 × 4 determinantta kullanmak. Bu kural yalnız 3 × 3 için geçerlidir.',
ss((f'{Dt([[1,0,2],[3,1,0],[0,2,1]])} kaçtır?','13',Mx([[1,0,2],[3,1,0],[0,2,1]]).det()),(f'{Dt([[5,0,0],[2,2,0],[9,8,1]])} kaçtır?','10',10),(f'{Dt([[1,1,1],[1,2,3],[1,4,9]])} kaçtır?','2',Mx([[1,1,1],[1,2,3],[1,4,9]]).det())))
b=sm(40,26,[['+','−','+'],['−','+','−'],['+','−','+']],42,38,TR,sz=22,det=True)+tx(103,164,'işaret tablosu',13.5,D)+sm(240,26,[[3,0,0],[5,1,2],[4,6,7]],42,38,K,hl=[(0,0),(0,1),(0,2)],sz=18,det=True)+ln(244,45,362,45,A,1.8,'5 4')+ln(261,30,261,138,A,1.8,'5 4')+yz(392,60,'1. satırda iki 0 var:',D,14)+yz(392,86,'3 · (1 · 7 − 2 · 6)',K,15)+yz(392,114,'= 3 · (−5) = −15',TR,15)
assert Mx([[3,0,0],[5,1,2],[4,6,7]]).det()==-15
D4=Mx([[2,0,0,0],[1,3,0,0],[4,1,1,2],[5,0,1,4]]); assert D4.det()==12
O.sayfa('Satıra ya da Sütuna Göre Açılım','En çok 0 olan satırı ya da sütunu seç',svg((24,12,560,160),b,500),[],1,
('Sütuna göre',f'{Dt([[1,2,4],[0,3,0],[2,5,6]])} kaçtır?',[('+3 · (1 · 6 − 4 · 2)','2. satıra göre aç'),(chk('−6',Mx([[1,2,4],[0,3,0],[2,5,6]]).det()),'3 · (−2)')]),
('4 × 4',f'{Dt(D4)} kaçtır?',[(f'2 · {Dt(D4[1:,1:])}','1. satıra göre'),(f'2 · 3 · {Dt([[1,2],[1,4]])}','yine 1. satıra göre'),('6 · (4 − 2) = 12','2 × 2’ye indi')]),
'Hangi satır ya da sütun seçilirse seçilsin sonuç aynıdır. 0’ların olduğu yerde işlem azalır.',
'İşaret tablosunu unutmak. Satır + sütun numarası tekse çarpım eksiyle alınır.',
ss((f'{Dt([[0,2,0],[1,5,3],[4,7,6]])} kaçtır?','12',Mx([[0,2,0],[1,5,3],[4,7,6]]).det()),(f'{Dt([[4,1,2],[0,0,5],[3,2,1]])} kaçtır?','−25',Mx([[4,1,2],[0,0,5],[3,2,1]]).det()),(f'{Dt([[1,9,8,7],[0,2,6,5],[0,0,3,4],[0,0,0,5]])} kaçtır?','30',30)))
b=''
for i,(h1,a1,b1) in enumerate((('iki satır yer değiştirir','işaret değişir','det → −det'),('bir satır k ile çarpılır','k dışarı çıkar','det → k · det'),('bir satırın katı eklenir','değişmez','det → det'),('iki satır orantılıdır','sıfırdır','det = 0'))): b+=rc(8+i*146,8,138,96,'#fcf1f3',K,1.8,10)+tx(77+i*146,30,h1,10.4,D)+tx(77+i*146,58,a1,13,TR)+tx(77+i*146,86,b1,14,K)
O.sayfa('Determinantın Özellikleri','Önce sadeleştir, sonra hesapla',svg((2,2,590,108),b,540),['det(A · B) = det A · det B','det(kA) = k³ · det A','det A⁻¹ = {1|det A}'],3,
('Çarpım kuralı','A ve B, 3 × 3; det A = 2, det B = 5 ise det(2A · B) kaçtır?',[('det(2A) = 2³ · 2 = 16','üç satırdan 2 çıkar'),('16 · 5 = 80','çarpım kuralı')]),
('Orantılı satır',f'{Dt([[1,2,3],[4,5,6],[2,4,6]])} kaçtır?',[('3. satır = 2 · 1. satır','fark et'),('0','hesap gerekmez')]),
'kA’da her satır k ile çarpılır. 3 × 3 matriste k üç kez dışarı çıkar: k³.',
'det(A + B) = det A + det B yazmak. Bu eşitlik genelde doğru değildir.',
ss(('A, 2 × 2 ve det A = 3 ise det(4A) kaçtır?','48',48),('det A = 5 ise det(A²) kaçtır?','25',25),('A, 3 × 3 ve det A = 4 ise det(2A⁻¹) kaçtır?','2',2)))
ar=lambda a,b_,c:abs(R(1,2)*Mx([[*a,1],[*b_,1],[*c,1]]).det()); assert ar((1,1),(5,2),(3,5))==7
p=Pl(210,150,(-.3,5.9),(-.3,5.6)); X,Y=p.X,p.Y; p.b+=pg([(X(a),Y(b_)) for a,b_ in((1,1),(5,2),(3,5))],'#fcf1f3',K,2.6); p.l(1,1,'A(1, 1)',-4,18,D,13).l(5,2,'B(5, 2)',6,18,D,13).l(3,5,'C(3, 5)',0,-8,D,13)
O.sayfa('Uygulama: Üçgenin Alanı','Köşe koordinatlarını satırlara, son sütuna 1 yaz',p.yaz(300,520).replace('</svg>',yz(300,56,'AB = (4, 1)',K,14.5)+yz(300,82,'AC = (2, 4)',K,14.5)+yz(300,112,'alan = (4 · 4 − 1 · 2) ÷ 2 = 7',TR,14)+'</svg>'),[f'Alan = {{1|2}} · |{Dt([["x₁","y₁","1"],["x₂","y₂","1"],["x₃","y₃","1"]])}|'.replace('· |','· mutlak ').replace('</span>|','</span>')],1,
('Alan','A(0, 0), B(6, 2), C(2, 4) üçgeninin alanı kaçtır?',[(f'{Dt([[6,2],[2,4]])} = 20','A orijinde: B ve C yeter'),(chk('10',ar((0,0),(6,2),(2,4))),'yarısını al')]),
('Doğrusal mı?','(1, 2), (3, 5), (5, 8) noktaları aynı doğru üzerinde midir?',[(f'{Dt([[2,3],[4,6]])}','farklar: (2, 3), (4, 6)'),('12 − 12 = 0','alan 0'),('Evet','üçgen oluşmaz')]),
'Üçgen, iki kenarının kurduğu paralelkenarın yarısıdır. Bu yüzden determinantın yarısı alınır.',
'Sonuç eksi çıkınca alanı eksi yazmak. Alan için mutlak değer alınır.',
ss(('(0, 0), (5, 0), (0, 4) köşeli üçgenin alanı kaçtır?','10',10),('(1, 0), (4, 1), (2, 6) köşeli üçgenin alanı kaçtır?','{17|2}',ar((1,0),(4,1),(2,6))),('(1, 1), (2, 3), (4, k) noktaları doğrusal ise k kaçtır?','7',7)))
# ---- test
t=TestM(AD,'<span>2 × 2 ve 3 × 3 determinant • Açılım •</span><span>Özellikler • Alan</span>',103)
def dq(rows,pool,coz): t.q(f'{Dt(rows)} determinantının değeri kaçtır?',say(Mx(rows).det()),Mx(rows).det(),pool,coz)
dq([[6,-1],[4,2]],['4','8','12','14','18'],'6 · 2 − (−1) · 4 = 12 + 4 = 16.')
t.q(f'{Dt([["x",4],[3,2]])} = 6 olduğuna göre x kaçtır?','9',9,['3','6','7','8','12'],'2x − 12 = 6 → x = 9.')
t.q(f'{Dt([["x + 1",2],[4,"x − 1"]])} = 0 denkleminin köklerinin çarpımı kaçtır?','−9',-9,['−8','−7','−3','0','9'],'x² − 1 − 8 = 0 → x² = 9. Kökler 3 ve −3.')
dq([[1,2,1],[0,3,2],[2,1,1]],['−3','−1','0','1','5'],'Aşağı köşegenler 3 + 8 + 0 = 11, yukarı köşegenler 6 + 2 + 0 = 8. Fark 3.')
dq([[2,0,1],[3,1,4],[0,5,2]],['−51','−36','−17','−11','21'],'Aşağı: 4 + 0 + 15 = 19, yukarı: 0 + 40 + 0 = 40. Fark −21.')
dq([[4,9,7],[0,2,8],[0,0,5]],['11','20','36','45','80'],'Üçgensel: 4 · 2 · 5 = 40.')
dq([[0,3,0],[2,8,1],[5,7,4]],['−24','−3','3','9','24'],'1. satıra göre: −3 · (2 · 4 − 1 · 5) = −9.')
t.q(f'{Dt([[1,2,3],[4,5,6],[7,8,"k"]])} = 0 olduğuna göre k kaçtır?','9',9,['0','3','6','10','12'],'k = 9 iken 1. ve 3. satırların toplamı 2. satırın 2 katıdır, determinant 0 olur.'); assert Mx([[1,2,3],[4,5,6],[7,8,9]]).det()==0
dq([[1,0,0,2],[0,3,0,0],[5,0,2,0],[0,0,0,4]],['0','12','16','36','48'],'4. satıra göre: 4 · (1 · 3 · 2) = 24.')
t.q('A, 3 × 3 türünde bir matris ve det A = 5 olduğuna göre det(2A) kaçtır?','40',40,['10','20','30','80','25'],'Her satırdan 2 çıkar: 2³ · 5 = 40.')
t.q('A ve B aynı türde kare matrisler, det A = 6 ve det(A · B) = 9 olduğuna göre det B kaçtır?','{3|2}',R(3,2),['{2|3}','3','6','15','54'],'det A · det B = 9 → det B = {9|6} = {3|2}.')
t.q('A, 2 × 2 türünde bir matris ve det A = 3 olduğuna göre det(6A⁻¹) kaçtır?','12',12,['2','6','18','36','108'],'6² · {1|3} = 12.')
t.q(f'{Dt([["a","b"],["c","d"]])} = 4 olduğuna göre {Dt([["3a","3b"],["c + 2a","d + 2b"]])} kaçtır?','12',12,['4','8','24','36','20'],'2. satıra 1. satırın katını eklemek sonucu değiştirmez; 1. satırdan 3 çıkar: 3 · 4 = 12.')
t.q(f'{Dt([["a","b","c"],["d","e","f"],["g","h","i"]])} = 7 olduğuna göre {Dt([["d","e","f"],["a","b","c"],["g","h","i"]])} kaçtır?','−7',-7,['−14','−1','0','7','14'],'İki satır yer değiştirmiş, işaret değişir.')
t.qs('A ve B aynı türde kare matrisler olmak üzere aşağıdakilerden hangisi <b>her zaman doğru değildir</b>?','det(A + B) = det A + det B',['det(A · B) = det A · det B','det(A · B) = det(B · A)',f'det(A{us("T")}) = det A','det(A²) = (det A)²'],'A = B = I (2 × 2) alınırsa det(2I) = 4, det I + det I = 2 olur.')
p=Pl(210,130,(-.3,7),(-.3,4.7)); X,Y=p.X,p.Y; p.b+=pg([(X(a),Y(b_)) for a,b_ in((0,0),(5,1),(6,4),(1,3))],'#fcf1f3',K,2.6); p.l(0,0,'O',-9,16,'#444').l(5,1,'(5, 1)',14,17,D,13).l(6,4,'',0,0).l(1,3,'(1, 3)',-2,-8,D,13)
t.q('Şekildeki paralelkenarın bir köşesi orijin, ona komşu köşeleri (5, 1) ve (1, 3) noktalarıdır.','14',14,['7','12','15','16','28'],f'{Dt([[5,1],[1,3]])} = 15 − 1 = 14.',p.yaz(10,230),'Paralelkenarın alanı kaç birimkaredir?')
t.q('Köşeleri A(1, 2), B(4, 3) ve C(2, 6) olan üçgenin alanı kaç birimkaredir?','{11|2}',ar((1,2),(4,3),(2,6)),['{7|2}','5','6','{13|2}','11'],f'AB = (3, 1), AC = (1, 4). {{1|2}} · (12 − 1) = {{11|2}}.')
t.q('A(1, 3), B(2, 5) ve C(5, k) noktaları aynı doğru üzerinde olduğuna göre k kaçtır?','11',11,['7','8','9','10','12'],'AB = (1, 2), AC = (4, k − 3). k − 3 − 8 = 0 → k = 11.')
t.q('Köşeleri O(0, 0), A(4, 1) ve B(2, m) olan üçgenin alanı 9 birimkaredir. m &gt; 0 olduğuna göre m kaçtır?','5',5,['4','{9|2}','6','8','10'],'{1|2} · |4m − 2| = 9 → 4m − 2 = 18, m = 5.')
t.q(f'A = {M([[2,1],[1,2]])} olmak üzere det(A − x · I) = 0 denkleminin köklerinin toplamı kaçtır?','4',4,['1','2','3','5','−4'],'(2 − x)² − 1 = 0 → x = 1 ya da x = 3. Bu sayılara A’nın özdeğerleri denir. Toplam 4.')
cikti(O,t,'determinant',AD,G)
