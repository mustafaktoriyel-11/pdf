from mlib import *
AD='Toplam ve Çarpım Sembolü'; G='Sayılar ve Cebir'
T_=lambda a,b='n':Sg(a,b); n=sp.symbols('n'); St=lambda f,a,b:sum(f(i) for i in range(a,b+1))
def Pt(f,a,b):
    r=sp.Integer(1)
    for i in range(a,b+1): r*=f(i)
    return sp.nsimplify(r)
O=Ozet(AD,'Sembolü okuma • Özellikler • Hazır formüller<br>Teleskopik toplam • Çarpım sembolü ve iç içe toplamlar')
b=tx(120,96,'∑',76,K,'middle',400)+tx(120,32,'5',19,TR)+tx(120,132,'k = 2',19,TR)+tx(200,84,'(3k + 1)',24,K)+ok(66,30,104,28,D,2)+tx(60,35,'bitiş',13.5,D,'end')+ok(56,126,88,126,D,2)+tx(50,131,'başlangıç',13.5,D,'end')+yz(280,50,'k = 2 için 7,  k = 3 için 10',K,15)+yz(280,76,'k = 4 için 13,  k = 5 için 16',K,15)+yz(280,108,'7 + 10 + 13 + 16 = 46',TR,17)
assert St(lambda k:3*k+1,2,5)==46
O.sayfa('Sembolü Okuma','k’ya sırayla değer ver, sonuçları topla',svg((-36,10,580,130),b,510),['terim sayısı = bitiş − başlangıç + 1'],1,
('Aç ve topla',T_('k = 1','4')+' k² kaçtır?',[('1 + 4 + 9 + 16','k = 1, 2, 3, 4'),(chk('30',30),'topla')]),
('Sembolle yaz','5 + 8 + 11 + … + 62 toplamını sembolle yaz.',[('3k + 2','üçer artıyor, k = 1 için 5'),('3k + 2 = 62 → k = 20','son terim'),(T_('k = 1','20')+' (3k + 2)','sonuç')]),
'∑ Yunan alfabesinin “S” sesli büyük harfi sigmadır; toplam sözcüğünün Latincesi “summa”dan gelir.',
'Terim sayısını bitiş − başlangıç sanmak. 2’den 5’e kadar 4 terim vardır.',
ss((T_('k = 1','5')+' (2k − 1) kaçtır?','25',25),(T_('k = 3','12')+' 7 kaçtır?','70',70),(T_('k = 0','3')+f' 2{us("k")} kaçtır?','15',15)))
b=''
for i,(l,r_) in enumerate((('∑ (a + b)','∑ a + ∑ b'),('∑ c · a','c · ∑ a'),('∑ c  (n terim)','n · c'))): b+=rc(10+i*186,10,176,66,'#fcf1f3',K,1.8,10)+tx(98+i*186,36,l,16,K)+tx(98+i*186,64,'= '+r_,16,TR)
O.sayfa('Özellikler','Topla, ayır, sabiti dışarı al',svg((4,4,562,78),b,510),[],1,
('Parçala',T_('k = 1','10')+' (2k + 3) kaçtır?',[('2 · '+T_('k = 1','10')+' k + 10 · 3','ayır, sabiti al'),('2 · 55 + 30 = '+chk('140',St(lambda k:2*k+3,1,10)),'topla')]),
('Baştan eksik',T_('k = 6','20')+' k kaçtır?',[(T_('k = 1','20')+' k − '+T_('k = 1','5')+' k','tamamla, çıkar'),('210 − 15 = '+chk('195',St(lambda k:k,6,20)),'sonuç')]),
'Toplamada sıra ve gruplama önemli değildir; sabit çarpan da ortak paranteze alınabilir.',
'∑ (a · b) = ∑ a · ∑ b yazmak. 1 · 1 + 2 · 2 = 5 ama (1 + 2) · (1 + 2) = 9’dur.',
ss((T_('k = 1','20')+' (3k − 1) kaçtır?','610',St(lambda k:3*k-1,1,20)),(T_('k = 1','8')+' a'+'<sub>k</sub> = 12 ise '+T_('k = 1','8')+' (2a<sub>k</sub> + 5) kaçtır?','64',64),(T_('k = 11','30')+' k kaçtır?','410',St(lambda k:k,11,30))))
b=''
sz=22
for i in range(5):
    for j in range(6): b+=rc(24+j*sz,14+i*sz,sz,sz,'#f7dfe5' if j<=i else '#fff3dc',K,1.1)
b+=yz(180,38,'2 · (1 + 2 + 3 + 4 + 5) = 5 · 6',K,16)+yz(180,66,'İki eş basamak bir dikdörtgen eder.',D,14)+yz(180,98,'1 + 2 + … + n = n(n + 1) ÷ 2',TR,16)
O.sayfa('Hazır Formüller','k, k² ve k³ için formülü kullan',svg((16,8,470,122),b,430),[T_('k = 1')+' k = {n(n + 1)|2}',T_('k = 1')+' k² = {n(n + 1)(2n + 1)|6}',T_('k = 1')+' k³ = ({n(n + 1)|2})²'],3,
('Kareler',T_('k = 1','12')+' k² kaçtır?',[('{12 · 13 · 25|6}','n = 12'),(chk('650',650),'sadeleştir')]),
('Açarak',T_('k = 1','10')+' k(k + 1) kaçtır?',[('∑ k² + ∑ k','çarpımı aç'),('385 + 55 = '+chk('440',St(lambda k:k*(k+1),1,10)),'formüller')]),
'Kare toplamının formülü tümevarımla gösterilir; küp toplamı ise hep 1 + 2 + … + n sayısının karesidir.',
'Alt sınır 1 değilken formülü doğrudan kullanmak. Önce 1’den başlayan toplamı yaz, fazlasını çıkar.',
ss((T_('k = 1','15')+' k² kaçtır?','1240',1240),(T_('k = 1','6')+' k³ kaçtır?','441',441),(T_('k = 1','9')+' (k − 1)(k + 1) kaçtır?','276',St(lambda k:k*k-1,1,9))))
b=''
for i,(p_,q_) in enumerate((('1','1/2'),('1/2','1/3'),('1/3','1/4'),('1/4','1/5'))): b+=rc(16+i*138,16,122,42,'#fcf1f3',K,1.6,9)+tx(46+i*138,43,p_,16,TR if i==0 else '#999')+tx(77+i*138,43,'−',16,D)+tx(110+i*138,43,q_,16,TR if i==3 else '#999')
b+=ln(100,66,170,66,'#999',1.4)+ln(238,66,308,66,'#999',1.4)+ln(376,66,446,66,'#999',1.4)+tx(290,92,'ortadakiler gider: 1 − 1/5 = 4/5',15.5,TR)
O.sayfa('Teleskopik Toplam ve İndis Kaydırma','Terimi, ardışık iki şeyin farkı olarak yaz',svg((8,8,560,92),b,500),[T_('k = 1')+' (a<sub>k</sub> − a<sub>k+1</sub>) = a<sub>1</sub> − a<sub>n+1</sub>'],1,
('Kesirli',T_('k = 1','99')+' {1|k(k + 1)} kaçtır?',[('{1|k} − {1|k + 1}','kesri ayır'),('1 − {1|100} = '+chk('{99|100}',R(99,100)),'uçlar kalır')]),
('Kaydır',T_('k = 4','23')+' (k − 3)² kaçtır?',[('j = k − 3','j: 1’den 20’ye'),(T_('j = 1','20')+' j² = '+chk('2870',2870),'formül')]),
'Kaydırmada içerideki ifade ile sınırlar aynı miktarda, ters yönde değişir. Terimler aynı kalır.',
'Farkı 2 olan çarpanlarda {1|2} çarpanını unutmak: {1|k(k + 2)} = {1|2} · ({1|k} − {1|k + 2}).',
ss((T_('k = 1','24')+' (√(k + 1) − √k) kaçtır?','4',4),(T_('k = 1','10')+' {1|(2k − 1)(2k + 1)} kaçtır?','{10|21}',R(10,21)),(T_('k = 3','12')+' (k − 2) kaçtır?','55',55)))
b=tablo(24,14,[['i\\j','1','2','3','4']]+[[str(i)]+[str(i*j) for j in range(1,5)] for i in range(1,4)],52,30)+yz(310,42,'Tablodaki bütün sayıların toplamı:',D,14)+yz(310,70,'(1 + 2 + 3) · (1 + 2 + 3 + 4)',K,16)+yz(310,98,'= 6 · 10 = 60',TR,17)
O.sayfa('Çarpım Sembolü ve İç İçe Toplam','∏ da aynı okunur, bu kez terimler çarpılır',svg((16,8,600,130),b,510),[Pr('k = 1')+' k = n!',Pr('k = 1')+f' c = c{us("n")}'],2,
('Sadeleşen çarpım',Pr('k = 1','20')+' (1 + {1|k}) kaçtır?',[('{2|1} · {3|2} · {4|3} · … · {21|20}','payda eşitle'),(chk('21',Pt(lambda k:1+R(1,k),1,20)),'pay ile payda gider')]),
('İç içe',T_('i = 1','3')+T_('j = 1','4')+' (i · j) kaçtır?',[(T_('i = 1','3')+' 10i','önce içteki toplam'),('10 · 6 = '+chk('60',60),'sonra dıştaki')]),
'i’nin çarpanı içteki toplam için sabittir, dışarı alınır. Kalan toplam satır satır aynıdır.',
f'∏ (2k) = 2 · ∏ k yazmak. Her çarpanda bir 2 vardır: ∏ (2k) = 2{us("n")} · n!.',
ss((Pr('k = 1','5')+' 2k kaçtır?','3840',3840),(Pr('k = 2','10')+' (1 − {1|k}) kaçtır?','{1|10}',R(1,10)),(T_('i = 1','4')+T_('j = 1','3')+' (i + j) kaçtır?','54',sum(i+j for i in range(1,5) for j in range(1,4)))))
t=TestM(AD,'<span>Sembolü okuma • Özellikler • Formüller •</span><span>Teleskopik toplam • Çarpım sembolü</span>',151); k=t.q; s_K=lambda a,b_,m,f,pool,coz: k(T_('k = '+a,b_)+f' {m} toplamının sonucu kaçtır?',say(sp.nsimplify(St(f,int(a.replace("−","-")),int(b_)))),sp.nsimplify(St(f,int(a.replace("−","-")),int(b_))),pool,coz)
s_K('1','6','(4k − 3)',lambda k:4*k-3,['60','63','69','72','81'],'1 + 5 + 9 + 13 + 17 + 21 = 66.')
s_K('−2','3','k²',lambda k:k*k,['14','15','18','20','23'],'4 + 1 + 0 + 1 + 4 + 9 = 19.')
s_K('5','24','3',lambda k:3,['57','59','63','72','54'],'24 − 5 + 1 = 20 terim: 20 · 3 = 60.')
s_K('1','30','(2k + 1)',lambda k:2*k+1,['900','930','961','990','1020'],'2 · 465 + 30 = 960.')
s_K('1','20','k²',lambda k:k*k,['2470','2660','2840','2890','3080'],'{20 · 21 · 41|6} = 2870.')
s_K('1','10','k³',lambda k:k**3,['2025','2500','3000','3080','4356'],'55² = 3025.')
s_K('11','20','k²',lambda k:k*k,['2385','2470','2500','2585','2870'],'2870 − 385 = 2485.')
s_K('1','10','k(k − 1)',lambda k:k*(k-1),['275','300','340','385','440'],'385 − 55 = 330.')
k('7 + 11 + 15 + … + 87 toplamı '+T_('k = 1')+' (4k + a) biçiminde yazılıyor. n + a kaçtır?','24',24,['20','21','22','23','27'],'k = 1 için 7: a = 3. 4n + 3 = 87 → n = 21. Toplam 24.')
k(T_('k = 1','12')+' a<sub>k</sub> = 20 ve '+T_('k = 1','12')+' b<sub>k</sub> = 7 olduğuna göre '+T_('k = 1','12')+' (3a<sub>k</sub> − 2b<sub>k</sub> + 1) kaçtır?','58',58,['46','47','56','60','70'],'60 − 14 + 12 = 58.')
k(T_('k = 1','n')+' (2k + 1) = 120 olduğuna göre n kaçtır?','10',10,['8','9','11','12','15'],'n(n + 1) + n = n² + 2n = 120 → n = 10.')
s_K('1','19','{1|k(k + 1)}',lambda k:R(1,k*(k+1)),['{1|20}','{18|19}','{20|21}','1','{9|10}'],'1 − {1|20} = {19|20}.')
s_K('1','8','{1|k(k + 2)}',lambda k:R(1,k*(k+2)),['{4|5}','{2|3}','{7|12}','{11|15}','{3|4}'],'{1|2} · (1 + {1|2} − {1|9} − {1|10}) = {1|2} · {58|45} = {29|45}.')
k(T_('k = 1','35')+' (√(k + 1) − √k) toplamının sonucu kaçtır?','5',5,['4','6','7','35','√35'],'Uçlar kalır: √36 − 1 = 5.')
lg='log<sub>2</sub>'; k(T_('k = 1','31')+f' {lg} (1 + {{1|k}}) toplamının sonucu kaçtır?','5',5,['4','6','8','16','31'],'Logaritmalar toplamı çarpımın logaritmasıdır: çarpım 32, log₂ 32 = 5.')
k(Pr('k = 1','6')+' {k + 2|k} çarpımının sonucu kaçtır?','28',Pt(lambda k:R(k+2,k),1,6),['7','14','21','36','56'],'{3 · 4 · 5 · 6 · 7 · 8|1 · 2 · 3 · 4 · 5 · 6} = {7 · 8|2} = 28.')
k(Pr('k = 2','20')+' (1 − {1|k²}) çarpımının sonucu kaçtır?','{21|40}',Pt(lambda k:1-R(1,k*k),2,20),['{1|20}','{19|40}','{1|2}','{20|21}','{21|20}'],'{(k − 1)(k + 1)|k²} yaz: {1|20} · {21|2} = {21|40}.')
k(T_('i = 1','5')+T_('j = 1','4')+' (i · j) toplamının sonucu kaçtır?','150',150,['60','100','120','180','200'],'(1 + … + 5) · (1 + … + 4) = 15 · 10.')
b=''
for i in range(4): b+=''.join(rc(30+j*26+i*13,20+(3-i)*26,24,24,['#f7dfe5','#fff3dc'][i%2],K,1.4,3) for j in range(4-i))
k('Şekildeki gibi en altta 4 kutu olan yığının benzeri, en altta 25 kutu olacak biçimde kuruluyor.','325',325,['300','312','350','600','650'],T_('k = 1','25')+' k = {25 · 26|2} = 325.',svg((22,12,124,118),b,120),'Yığında kaç kutu olur?')
k('Bir satranç tahtasında (8 × 8) kenarı 1, 2, …, 8 birim olan toplam kaç kare vardır?','204',204,['64','128','180','216','285'],'Kenarı 8’den 1’e: 1² + 2² + … + 8² = {8 · 9 · 17|6} = 204.')
cikti(O,t,'toplam-ve-carpim-sembolu',AD,G)
