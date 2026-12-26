from lib2 import *
E=Ex(3,'Zor','#C62F2F',21); q=E.q; g=dict(geo=True)
# 1 şerit
f=''
for i,(a,l) in enumerate(((1,'başlangıç'),(F(1,2),'1. adım: 1/2’si kesildi'),(F(1,3),'2. adım: 1/3’ü kesildi'),(F(1,4),'3. adım: 1/4’ü kesildi'))):
    w=330*float(a); y=8+i*36; f+=rc(20,y,w,24,OR,G,2,3)+(rc(20+w,y,w/i if i else 0,24,'none',GR,1.3,3) if i else '')+tx(370,y+17,l,13,'#222','start')
n=[n for n in range(1,60) if F(360,n+1)==30][0]
q('Rasyonel Sayılar','360 cm uzunluğundaki bir şeridin sağ ucundan her adımda bir parça kesilip atılıyor. n. adımda, elde kalan şeridin 1/(n + 1)’i kesiliyor. İlk üç adım şekilde gösterilmiştir.','Kaçıncı adımın sonunda şeridin uzunluğu 30 cm olur?',n,'Kalan: 1/2 · 2/3 · 3/4 · … · n/(n + 1) = 1/(n + 1). 360/(n + 1) = 30 → n = 11.',S(560,152,f),wrong=[8,10,12,13],expect=11)
# 2 halı
def sier(x,y,s,d):
    if d==0: return f'<rect x="{x:.1f}" y="{y:.1f}" width="{s-1.4:.1f}" height="{s-1.4:.1f}" fill="{M}"/>'
    return ''.join(sier(x+i*s/3,y+j*s/3,s/3,d-1) for i in range(3) for j in range(3) if (i,j)!=(1,1))
f=''.join(rc(20+i*165,8,130,130,'#fff',L,2)+sier(20+i*165,8,130,i)+tx(85+i*165,160,l,13,'#222') for i,l in enumerate(('başlangıç','1. adım','2. adım')))
assert 8**6==2**18
q('Üslü Sayılar','Kenarı 3⁸ cm olan mavi kare 9 eş kareye bölünüp ortadaki kare çıkarılıyor. Her adımda, kalan mavi karelerin tümüne aynı işlem uygulanıyor.','Mavi kare sayısı 2¹⁸ olduğunda, bu karelerden birinin alanı kaç santimetrekaredir?','3⁴','n. adımda 8ⁿ = 2³ⁿ kare vardır → n = 6. Kenar 3⁸ ÷ 3⁶ = 3², alan 3⁴.',S(490,168,f),o=['3²','3³','3⁴','3⁶','3⁸'],fix=True)
# 3 sarmal
k=46; O=(235,135); p=(O[0]+k,O[1]); f=''; ang0=0
pts=[(O[0]+k,O[1])]; th=0
cols=['#e6eaff','#fff1e3']
for n in range(1,8):
    r_=math.sqrt(n)*k; a=(O[0]+r_*math.cos(th),O[1]-r_*math.sin(th)); th2=th+math.atan(1/math.sqrt(n)); r2=math.sqrt(n+1)*k; b=(O[0]+r2*math.cos(th2),O[1]-r2*math.sin(th2))
    f+=pg([O,a,b],cols[n%2],L,1.8)+rt(a,O,b,8)+tx((a[0]+b[0])/2+12*math.cos((th+th2)/2),(a[1]+b[1])/2-12*math.sin((th+th2)/2)+4,'1',12,G)
    if n<8: lab=globals().setdefault('lab_',[]); mx,my=O[0]+(b[0]-O[0])*.66,O[1]+(b[1]-O[1])*.66; lab.append(rc(mx-11,my-8,22,16,'#fff','none',0,4)+tx(mx,my+4,f'√{n+1}',11,M))
    th=th2
f+=''.join(lab_)+tx(O[0]+k/2,O[1]+16,'1',12,G)
v=[math.isqrt(n+1) for n in range(1,51) if math.isqrt(n+1)**2==n+1]
q('Köklü Sayılar','İlk üçgeni dik kenarları 1 cm olan ikizkenar dik üçgendir. Sonraki her dik üçgenin bir dik kenarı önceki üçgenin hipotenüsü, diğer dik kenarı 1 cm’dir. Bu şekilde 50 üçgen çiziliyor.','Uzunluğu santimetre cinsinden tam sayı olan hipotenüslerin uzunlukları toplamı kaçtır?',sum(v),'n. hipotenüs √(n + 1). n ≤ 50 için 4, 9, 16, 25, 36, 49 → 2 + 3 + … + 7 = 27.',f'<svg viewBox="90 26 210 164" width="210" height="164">{f}</svg>',wrong=[20,28,35],step=2,expect=27)
# 4
X=lambda v:250+v*52
f=ln(20,50,480,50,'#222',2.2)+pg([(488,50),(476,44),(476,56)],'#222','#222',1)+''.join(ci(X(v),50,6,T,G)+tx(X(v),30,n,17,G) for v,n in((-1.7,'a'),(3.4,'b')))+ln(X(0),42,X(0),58,'#222',2)+tx(X(0),78,'0',14,'#222')
E.onc('Gerçel Sayılar','a ve b gerçel sayıları sayı doğrusunda işaretlenmiştir. a’nın 0’a uzaklığı, b’nin 0’a uzaklığından küçüktür. c = a + b sayısı da aynı doğruda işaretlenecektir.',['c, 0 ile b arasındadır.','b − c = |a|','c &gt; |a|'],[1,2],'|a| &lt; b → 0 &lt; a + b &lt; b. b − c = −a = |a|. a = −3, b = 4 için c = 1 &lt; 3; III kesin değildir.',fig=S(500,88,f))
# 5 hesap makinesi
f=rc(20,4,150,210,'#2b3350',L,2,14)+rc(34,18,122,38,'#cfe3cf','#111',1.5,4)
for i,c in enumerate('789456123'): x,y=34+i%3*42,68+i//3*46; f+=rc(x,y,38,38,T if c in '38' else '#f3f5fd','#111',1.2,7)+tx(x+19,y+26,c,18)
f+=tx(210,84,'3 tuşu → 8 yazıyor',15,G,'start')+tx(210,116,'8 tuşu → 3 yazıyor',15,G,'start')
sw={'3':'8','8':'3'}; v=[n for n in range(100,1000) if int(''.join(sw.get(c,c) for c in str(n)))-n==495]
q('Basamak Kavramı','Bir hesap makinesinin iki tuşu karışmıştır; diğer tuşlar doğru çalışmaktadır. Mert üç basamaklı bir sayının tuşlarına bastığında ekranda, girmek istediği sayıdan 495 fazla olan sayıyı görmüştür.','Mert’in girmek istediği sayı kaç farklı değer alabilir?',len(v),'Yüzler 3 → 8 (+500), birler 8 → 3 (−5) olmalı. Onlar 3 ve 8 dışında 8 değer alır.',S(400,218,f),wrong=[1,2,9,10],expect=8)
# 6
v=[(a,b) for a in range(10) for b in range(10) if a!=b and (5020+100*a+b)%36==0]
q('Bölünebilme','Bir depodaki beş bin küsur kolinin sayısı dört basamaklı 5A2B sayısıdır. Koliler, her palette 36 koli olacak şekilde paletlere yerleştirildiğinde hiç koli artmamıştır. A ve B farklı rakamlardır.','Depoda en çok kaç palet olabilir?',max((5020+100*a+b)//36 for a,b in v),'4’e bölünme: B = 0, 4, 8. 9’a bölünme: 7 + A + B. (2, 0), (7, 4), (3, 8). En büyüğü 5724 = 36 · 159.',
 S(480,150,''.join(rc(60+j*150,126,110,8,W2,W1,1.4)+''.join(rc(60+j*150+c*27.5,99-r_*27,27.5,27,OR,W1,1.4)+ln(60+j*150+c*27.5+9,99-r_*27+8,60+j*150+c*27.5+18,99-r_*27+8,W1,1.3) for c in range(4) for r_ in range(3))+''.join(rc(62+j*150+c*49,134,8,8,W1,W1,1) for c in range(3)) for j in range(2))+tx(400,90,'…',30)),wrong=[140,145,148,157],step=5,expect=5724/36)
E.Q[-1]['text']='Bir depodaki koli sayısı, dört basamaklı 5A2B sayısıdır. Koliler, her palette 36 koli olacak şekilde yerleştirildiğinde hiç koli artmıyor. A ve B farklı rakamlardır.'
# 7 köşegen
u=30; f=''
for i in range(5):
    for j in range(3):
        c=any(0<i+t<0 for t in()) ; 
        # köşegen y = 3x/5 (alttan)
        lo_,hi_=F(3*i,5),F(3*(i+1),5); f+=rc(40+i*u,14+(2-j)*u,u,u,TA if max(lo_,j)<min(hi_,j+1) else '#fff',L,1.6)
f+=ln(40,14+3*u,40+5*u,14,R,3)+tx(230,50,'5 × 3 karoda köşegen',14,'#222','start')+tx(230,74,'7 karodan geçer.',14,'#222','start')
cr=sum(1 for i in range(20) for j in range(12) if max(F(12*i,20),j)<min(F(12*(i+1),20),j+1))
q('EBOB – EKOK','Bir zemin eş kare karolarla kaplanıyor ve zeminin köşegeni boyunca düz bir çizgi çekiliyor. Şekildeki örnekte çizgi, 5 × 3 karoluk zeminde 7 karonun içinden geçmektedir.','Çizgi, 20 × 12 karoluk bir zeminde kaç karonun içinden geçer?',cr,'EBOB(20, 12) = 4: zemin, köşegen boyunca 4 tane 5 × 3’lük bölüme ayrılır. 4 · 7 = 28.',S(440,122,f),wrong=[24,30,31,32],expect=28)
# 8 evler
X=lambda k:30+k*29
f=rc(16,84,510,12,'#6b7280','#6b7280')
for n,k in(('A',1),('B',4),('C',9),('D',16)): f+=pg([(X(k)-17,54),(X(k),36),(X(k)+17,54)],R,L,1.6)+rc(X(k)-13,54,26,30,TA,L,1.6)+tx(X(k),75,n,14)+tx(X(k),116,f'{k}. km',13,G)
m=[sum(abs(x-h) for h in(1,4,9,16)) for x in range(0,18)]
q('Mutlak Değer','Bir yol üzerindeki dört köyün yerleri şekilde verilmiştir. Yolun x. kilometresine bir sağlık ocağı kurulacaktır. Ocağın köylere uzaklıkları toplamı |x&nbsp;−&nbsp;1| + |x&nbsp;−&nbsp;4| + |x&nbsp;−&nbsp;9| + |x&nbsp;−&nbsp;16| ile hesaplanmaktadır.','Bu toplamın en küçük olduğu kaç farklı x tam sayısı vardır?',m.count(min(m)),'Toplam 4 ≤ x ≤ 9 iken en küçüktür (15 + 5 = 20). 4, 5, 6, 7, 8, 9 → 6 değer.',S(540,124,f),wrong=[1,4,5,8],expect=6)
# 9 tartı
def tar(x,n,t):
    s=rc(x,96,170,12,'#dfe3ee',L,2,4)+rc(x+30,108,110,38,'#eef1f8',L,2,8)+rc(x+52,115,66,24,'#223','#223',1,4)+tx(x+85,133,t,16,'#7dffb0')
    return s+''.join(rc(x+85-n*25+i*50,50,46,46,OR,W1,1.8,2)+ln(x+85-n*25+i*50+16,62,x+85-n*25+i*50+30,62,W1,1.5) for i in range(n))
rnd=lambda z:math.floor(z+F(1,2)); v=set()
for i in range(6500,7500):
    z=F(i,1000)
    if rnd(3*z)==20: v.add(rnd(10*z))
q('Basit Eşitsizlikler','Bir tartı, kütleyi en yakın tam kilograma yuvarlayarak gösteriyor; buçuklu değerleri yukarı yuvarlıyor. Eş kütleli kutulardan biri ve üçü tartıldığında şekildeki değerler okunmuştur.','Bu kutulardan 10 tanesi birlikte tartılırsa tartı kaç farklı değer gösterebilir?',len(v),'6,5 ≤ k &lt; 7,5 ve 19,5 ≤ 3k &lt; 20,5 → 6,5 ≤ k &lt; 6,83… 65 ≤ 10k &lt; 68,3… → 65, 66, 67, 68.',S(460,152,tar(20,1,'7 kg')+tar(250,3,'20 kg')),wrong=[1,3,5,10],expect=4)
# 10 küp köşe
a=5;b=3;u=24; dx,dy=.5*u,.33*u
def cube(x,y,s,c1,c2,c3): return rc(x,y-s*u,s*u,s*u,c1,L,2)+pg([(x,y-s*u),(x+s*dx,y-s*u-s*dy),(x+s*u+s*dx,y-s*u-s*dy),(x+s*u,y-s*u)],c2,L,2)+pg([(x+s*u,y),(x+s*u+s*dx,y-s*dy),(x+s*u+s*dx,y-s*u-s*dy),(x+s*u,y-s*u)],c3,L,2)
x,y=30,176; P=lambda i,j,k:(x+i*u+k*dx,y-j*u-k*dy)
f=pg([P(0,0,0),P(5,0,0),P(5,2,0),P(2,2,0),P(2,5,0),P(0,5,0)],A,L,2)+pg([P(5,0,0),P(5,0,5),P(5,5,5),P(5,5,3),P(5,2,3),P(5,2,0)],'#cdd6ff',L,2)+pg([P(0,5,0),P(2,5,0),P(2,5,3),P(5,5,3),P(5,5,5),P(0,5,5)],'#f3f5ff',L,2)
f+=pg([P(2,2,0),P(5,2,0),P(5,2,3),P(2,2,3)],TA,G,1.8)+pg([P(2,2,0),P(2,2,3),P(2,5,3),P(2,5,0)],'#ffdcb8',G,1.8)+pg([P(2,2,3),P(5,2,3),P(5,5,3),P(2,5,3)],OR,G,1.8)+cube(300,176,3,TA,'#ffe7cf','#ffdcb8')+dim(30,196,150,196,'a',0,18)+dim(300,196,372,196,'b',0,18)
v=[(a_,b_) for a_ in range(1,40) for b_ in range(1,a_) if a_-b_==2 and a_**3-b_**3==98]; assert v==[(5,3)]
q('Çarpanlara Ayırma','Ayrıtı a cm olan tahta bir küpün köşesinden, ayrıtı b cm olan bir küp kesilip çıkarılıyor. Kalan parçanın hacmi 98 cm³ ve a − b = 2’dir.','Kalan parçanın yüzey alanı kaç santimetrekaredir?',6*a*a,'a³ − b³ = (a − b)(a² + ab + b²) → a² + ab + b² = 49 → a = 5, b = 3. Köşeden kesince yüzey alanı değişmez: 6 · 25 = 150.',S(420,218,f),step=18,wrong=[96,132,204],expect=150)
# 11 bilye
f=table([['','Ece','Can','Naz'],['1. elden sonra','ikiye katlayan yok','2 katı','2 katı'],['Son durum','24','24','24']])
s=[24,24,24]
for i in(2,1,0):
    o=[x/2 for x in s]; o[i]=s[i]+sum(o[j] for j in range(3) if j!=i); s=o
f=''
for i,(n,c) in enumerate((('Ece',M),('Can',T),('Naz',Y))):
    x=90+i*180; f+=person(x,92,64,c)+rc(x-36,100,72,34,'#fff',L,2,6)+tx(x,123,'24',17)+tx(x,152,n,14,'#222')
q('Denklem Çözme','Ece, Can ve Naz bilye oynuyor. Kaybeden, diğer iki oyuncunun her birine o anda elinde bulunan kadar bilye veriyor. İlk oyunu Ece, ikincisini Can, üçüncüsünü Naz kaybediyor. Üç oyunun sonunda her birinin 24 bilyesi oluyor.','Ece’nin başlangıçta kaç bilyesi vardı?',int(s[0]),'Toplam hep 72. Geriye doğru: (24, 24, 24) ← (12, 12, 48) ← (6, 42, 24) ← (39, 21, 12).',S(540,160,f),step=3,wrong=[21,33,42],expect=39)
# 12 lamba
on=lambda n:(n%2==0)^(n%3==0)^(n%5==0); v=sum(on(n) for n in range(1,61))
f=''
for i,(t,c) in enumerate((('2’nin katları',M),('3’ün katları',T),('5’in katları',Y))): f+=ci(40+i*175,24,14,c,L)+tx(62+i*175,29,t,14,'#222','start')
for n in range(1,16): f+=ci(30+(n-1)*35,76,13,'#ffd84d' if on(n) else '#e3e6f0',L,1.6)+tx(30+(n-1)*35,81,n,11.5,'#222')
f+=tx(552,82,'…',20)
q('Kümeler','1’den 60’a kadar numaralı ve hepsi kapalı 60 lambalık bir panoda üç düğme vardır. Her düğme, üzerinde yazan sayıların numaralı olduğu lambaların durumunu değiştirir: kapalıysa açar, açıksa kapatır. Şekilde, üç düğmeye de birer kez basıldıktan sonraki ilk 15 lamba görülmektedir.','Üç düğmeye birer kez basılınca panoda kaç lamba açık olur?',v,f'Yalnız bir kümede ya da üçünde birden olanlar açıktır. 30 + 20 + 12 − 2(10 + 6 + 4) + 4 · 2 = {v}.',S(570,96,f),step=2,wrong=[24,28,32,44],expect=30)
E.Q[-1]['text']=E.Q[-1]['text'].replace('üzerinde yazan sayıların numaralı olduğu lambaların','üzerinde yazan sayının katı olan numaralı lambaların')
# 13 Wason
f=''.join(rc(30+i*120,8,84,112,c,L,2.4,10)+tx(72+i*120,78,t,38,'#fff' if c==M else L) for i,(t,c) in enumerate((('A',M),('K',M),('4',TA),('7',TA))))
q('Mantık','Dört kartın her birinin bir yüzünde harf, diğer yüzünde rakam vardır. “Bir kartın bir yüzünde sesli harf varsa diğer yüzünde çift rakam vardır.” önermesinin bu dört kart için doğru olup olmadığı araştırılacaktır.','Kesin karar verebilmek için hangi kartların ters çevrilmesi gerekli ve yeterlidir?','A ve 7','p ⇒ q yalnız p doğru, q yanlışken bozulur. Sesli harf (A) ve çift olmayan rakam (7) kontrol edilmelidir.',S(480,128,f),o=['Yalnız A','A ve 4','A ve K','4 ve 7'])
# 14
u=26; ox,oy=40,196; G2=lambda x,y:(ox+x*u,oy-y*u)
f=grid(ox,oy-7*u,11,7,u)+ln(ox,oy,ox+11*u+6,oy)+ln(ox,oy,ox,6)+tx(ox+11*u+16,oy+5,'x',14)+tx(ox-14,14,'y',14)+path('M%d %dL%d %dL%d %d'%(*G2(0,6),*G2(6,0),*G2(10,4)),s=T,k=3.5)+''.join(ci(*G2(*p),5,'#fff',T,3) for p in((0,6),(6,0),(10,4)))+''.join(tx(ox+i*u,oy+18,i,12,'#222') for i in(6,10))+''.join(tx(ox-10,oy-i*u+5,i,12,'#222','end') for i in(4,6))+tx(G2(9,3)[0]+12,G2(9,3)[1]+16,'f',18,G)
fn=lambda x:abs(x-6); v=[x for x in (F(i,2) for i in range(0,21)) if fn(fn(x))==4]
q('Fonksiyonlar','[0, 10] aralığında tanımlı f fonksiyonunun grafiği iki doğru parçasından oluşmaktadır.','f(f(x)) = 4 eşitliğini sağlayan x değerlerinin toplamı kaçtır?',sum(v),'f(t) = 4 → t = 2 veya 10. f(x) = 10 olamaz; f(x) = 2 → x = 4 veya 8. Toplam 12.',S(350,222,f),wrong=[4,8,10,14],step=2,expect=12)
# 15
f=''.join(rc(30+i*54,56,46,46,OR if i==4 else A,L,2,6)+tx(53+i*54,86,'?' if i==4 else '',20)+tx(53+i*54,122,f'{i+1}.',12,'#555') for i in range(9))
f+=dim(30,40,30+5*54-8,40,'ortalama 12',0,-9,M)+dim(30+4*54,142,30+9*54-8,142,'ortalama 17',0,19)
q('Veri Analizi','Bir fırının 9 gün boyunca sattığı pasta sayılarının aritmetik ortalaması 14’tür. İlk 5 günün ve son 5 günün ortalamaları şekilde verilmiştir.','5. gün satılan pasta sayısı kaçtır?',60+85-126,'5 · 12 + 5 · 17 = 145, dokuz günün toplamı 126. Fark, iki kez sayılan 5. gündür: 19.',S(530,168,f),wrong=[14,15,17,21],expect=19)
# 16
f=rc(16,30,540,60,'#f3f5fd',L,2.2)+''.join(rc(18+i*27,34,25,52,'#ffdcb8',G,1.5) for i in range(3))+''.join(rc(18+81+i*48.6,34,46.6,52,A,M,1.5) for i in range(3))+tx(330,68,'…',28)+dim(16,108,556,108,'100 m',0,19)+tx(58,20,'5 m',14,G)+tx(172,20,'9 m',14,M)
v=[(a,b) for a in range(1,21) for b in range(1,12) if 5*a+9*b==100]
q('Sayı Problemleri','100 m uzunluğundaki bir koridor, uzunlukları 5 m ve 9 m olan halılarla uç uca, boşluk kalmadan ve halılar kesilmeden kaplanacaktır. İki tür halıdan da en az birer tane kullanılacaktır.','Bu iş için en az kaç halı gerekir?',min(a+b for a,b in v),'5a + 9b = 100 → b, 5’in katı: (11, 5) ve (2, 10). En az 2 + 10 = 12 halı.',S(572,134,f),wrong=[11,13,14,16],expect=12)
# 17 kuyruk
f=''.join(person(40+i*38,84,46,(M if i==2 else T if i==9 else '#b9c0d8')) for i in range(13) if i not in(6,))+tx(40+6*38,64,'…',22)+tx(116,30,'Ali',14,M)+tx(40+9*38,30,'Ece',14,G)+ground(16,520,85)+tx(40,114,'baş',13,'#222')+tx(40+12*38,114,'son',13,'#222')
q('Sayı Problemleri','Bir bilet kuyruğunda Ali baştan 9., Ece sondan 14. sıradadır ve Ali, Ece’den öndedir. İkisi yer değiştirince Ali baştan 20. sırada olmuştur.','Ece son durumda sondan kaçıncı sıradadır?',(20+14-1)-9+1,'Ece’nin ilk yeri baştan 20., sondan 14. → kuyruk 33 kişi. Baştan 9. yer sondan 33 − 9 + 1 = 25.’dir.',S(535,122,f),wrong=[22,23,24,26],expect=25)
# 18
def bar_(x,l,n): return path(f'M{x} 20v84a6 6 0 0 0 6 6h44a6 6 0 0 0 6-6V20','#fff',L,2.2)+(rc(x+3,107-l,50,l,'#8fc3e0','none',0,4) if l else '')+tx(x+28,130,n,14)
f=''; st=[(80,0),(40,40),(54,26),(40,40)]
for i,(p,r_) in enumerate(st):
    f+=bar_(20+i*150,p if i<3 else 0,'A')+bar_(84+i*150,r_ if i<3 else 0,'B')
    if i==3: f+=tx(48+i*150,74,'?',24,G)+tx(112+i*150,74,'?',24,G)
for i,t in enumerate(('A → B','B → A','A → B')): f+=arrow(144+i*150,64,166+i*150,64,G,2)+tx(155+i*150,16,t,11.5,G)+tx(155+i*150,50,('1/2','1/3','1/4')[i],14,G)
A_,B_=F(1),F(0); d_=A_/2; A_-=d_;B_+=d_; d_=B_/3; B_-=d_;A_+=d_; d_=A_/4;A_-=d_;B_+=d_
q('Kesir Problemleri','A bardağı dolu, B bardağı boştur. Önce A’daki suyun 1/2’si B’ye, sonra B’deki suyun 1/3’ü A’ya, en son A’daki suyun 1/4’ü B’ye aktarılıyor.','Son durumda B bardağında 240 mL su olduğuna göre başlangıçta A bardağında kaç mililitre su vardı?',240/B_,'A: 1 → 1/2 → 2/3 → 1/2. B’de de 1/2 kalır: 240 · 2 = 480 mL.',S(610,138,f),step=60,wrong=[360,400,600],expect=480)
# 19
v=[y for y in range(1920,2026) if 2025-y==sum(map(int,str(y)))]; assert v==[1998,2016]
q('Yaş Problemleri','2025 yılında Kerem ile kuzeni Mina bir şey fark ediyor: İkisinin de o yıl doldurduğu yaş, kendi doğum yılının rakamları toplamına eşittir. Mina 2000’den önce, Kerem 2000’den sonra doğmuştur.','2025 yılında ikisinin doldurduğu yaşların toplamı kaçtır?',sum(2025-y for y in v),'20ab: 25 − (10a + b) = 2 + a + b → 11a + 2b = 23 → 2016 (9 yaş). 19ab: 125 − 10a − b = 10 + a + b → 11a + 2b = 115 → 1998 (27 yaş). Toplam 36.',
 S(470,120,''.join(rc(20+i*230,8,200,100,'#fff',L,2.2,10)+person(60+i*230,92,62,c)+tx(100+i*230,44,n,16,L,'start')+tx(100+i*230,72,y_,17,G,'start') for i,(n,y_,c) in enumerate((('Mina','19 _ _',T),('Kerem','20 _ _',M))))),wrong=[27,33,38,45],step=3,expect=36)
# 20 bisiklet
def disli(x,y,r_,n,c,t):
    return ''.join(ci(x+r_*math.cos(2*math.pi*i/n),y+r_*math.sin(2*math.pi*i/n),3.2,c,c,1) for i in range(n))+ci(x,y,r_,'#fff',c,3)+tx(x,y+5,t,14,c)
f=disli(110,80,58,48,M,'48 diş')+disli(330,80,30,24,G,'24 diş')+disli(330,80,19,16,G,'').replace('#fff','#fff1e3')+ln(110,22,330,50,'#777',2)+ln(110,138,330,110,'#777',2)+ci(330,80,72,'none',GR,3)+tx(440,64,'1. vites: 16 diş',14,G,'start')+tx(440,90,'2. vites: 24 diş',14,G,'start')+tx(440,116,'tekerlek çevresi: 2 m',14,'#222','start')+tx(110,168,'pedal dişlisi',13,'#222')+tx(330,172,'arka dişli',13,'#222')
f=f.replace(tx(330,85,'24 diş',14,G),'')
v=[a for a in range(351) if 6*a+4*(350-a)==1800]
q('Oran – Orantı','Bir bisikletin 48 dişli pedal dişlisi, zincirle arka dişliye bağlıdır; arka dişli döndükçe arka tekerlek de aynı sayıda döner. Mete yolun ilk bölümünü 1., kalanını 2. viteste giderek 1800 m yolu pedalı toplam 350 kez çevirerek almıştır.','Mete 1. viteste kaç metre yol gitmiştir?',v[0]*6,'1. viteste bir pedal turu 48/16 · 2 = 6 m, 2. viteste 4 m. 6a + 4(350 − a) = 1800 → a = 200 → 1200 m.',S(615,180,f),step=150,wrong=[600,900,1000],expect=1200)
# 21 seçim
f=rc(20,34,540,46,'#fff',L,2.4)+rc(20,34,540*.6*.45,46,M,L,2)+rc(20+540*.6*.45,34,540*.6*.55,46,T,L,2)+tx(20+540*.135,63,'A: %45',14,'#fff')+tx(20+540*.435,63,'B: %55',14)+tx(20+540*.8,63,'?',20,G)+dim(20,20,344,20,'',0,0)+tx(182,14,'sayılan oylar: %60',13,'#222')+tx(452,14,'sayılmayan: %40',13,'#222')
q('Yüzde Problemleri','İki adayın yarıştığı bir seçimde oyların %60’ı sayılmıştır. Sayılan oylarda A adayı %45, B adayı %55 oy almıştır. Geçersiz oy yoktur.','A adayının, tüm oylar sayıldığında B ile en azından eşit oy alabilmesi için kalan oyların en az yüzde kaçını alması gerekir?',F(50-27,40)*100,'A şimdiye kadar tüm oyların 0,60 · 45 = %27’sini aldı. Kalan %23, sayılmayan %40’ın 23/40 = %57,5’idir.',S(580,90,f),pre='%',step=F(5,2),wrong=[55,60,65],expect=57.5)
# 22
def pk(x,h,gr,t,c): return pg([(x,150-h),(x+10,140-h),(x+90,140-h),(x+100,150-h),(x+100,150),(x,150)],c,L,2.4)+rc(x+12,162-h,76,34,'#fff',L,1.6,4)+tx(x+50,184-h,gr,15)+tx(x+50,174,t,14,G)
f=pk(60,120,'500 g','200 TL','#dff3e8')+arrow(185,95,235,95)+pk(260,96,'400 g','200 TL','#dff3e8')+arrow(385,95,435,95)+pk(460,96,'400 g','%10 indirim','#ffe0b8')
q('Kâr – Zarar Problemleri','Bir firma 500 g’lık fındık paketinin fiyatını değiştirmeden içindeki miktarı 400 g’a düşürmüştür. Bir süre sonra yeni paketin fiyatında %10 indirim yapmıştır.','İndirimden sonra fındığın gram fiyatı, ilk duruma göre yüzde kaç artmıştır?',(F(180,400)/F(200,500)-1)*100,'Gram fiyatı 200/500 = 0,40 TL’den 180/400 = 0,45 TL’ye çıkmıştır: 0,05/0,40 = %12,5.',S(600,182,f),pre='%',step=F(5,2),wrong=[10,15,25],expect=12.5)
# 23
def kap(x,w,h,l,t,c): return rc(x,130-h,w,h,'#fff',L,2.2,8)+rc(x+3,130-h*.82,w-6,h*.82-3,c,'none',0,5)+tx(x+w/2,130-h*.35,l,16)+tx(x+w/2,152,t,12.5,'#222')
x_=(F(1,2)*1+F(1,3)*2+F(1,6)*3)/6/2; assert x_==F(5,36)
f=kap(20,70,50,'1/2','1 birim','#f3a6b8')+kap(120,70,80,'1/3','2 birim','#f7c6d0')+kap(220,70,110,'1/6','3 birim','#fbe3e8')+arrow(310,80,370,80)+kap(395,120,120,'?','sürahi','#f9d3db')
q('Karışım Problemleri','Hacimleri 1, 2 ve 3 birim olan üç şişe şerbet doludur. Her şişedeki şurup oranı şekilde verilmiştir. Şerbetler bir sürahide karıştırılıyor, karışımın yarısı içiliyor ve sürahi içilen miktar kadar suyla tamamlanıyor.','Son durumda sürahideki karışımın kaçta kaçı şuruptur?','5/36','Şurup: 1/2 + 2/3 + 1/2 = 5/3 birim; oran (5/3)/6 = 5/18. Yarısı suyla değişince 5/36.',S(535,160,f),o=['1/9','5/36','1/6','2/9','5/18'],fix=True)
# 24
X=lambda k:40+k*3.55
f=rc(20,76,540,12,'#6b7280','#6b7280')+tx(X(0),62,'A',16)+tx(X(140),62,'B',16)+ln(X(60),40,X(60),88,M,2.5)+ln(X(100),40,X(100),88,G,2.5)+tx(X(60),32,'1. karşılaşma',13,M)+tx(X(100),32,'2. karşılaşma',13,G)+dim(X(0),106,X(60),106,'60 km',0,19,M)+dim(X(100),106,X(140),106,'40 km',0,19)
q('Hız Problemleri','İki araç A ve B kentlerinden aynı anda, birbirlerine doğru sabit hızlarla yola çıkıyor. İlk karşılaşmadan sonra yollarına devam ediyor, vardıkları kentten hiç beklemeden geri dönüyor ve ikinci kez karşılaşıyorlar.','A ile B arası kaç kilometredir?',3*60-40,'İkinci karşılaşmaya kadar araçlar toplam 3 yol alır; A’dan çıkan 3 · 60 = 180 km gider. Bu, yol + 40 km’dir → 140.',S(580,132,f),step=10,wrong=[120,160,180],expect=140)
f_=f
# 25
f=path('M150 40V200H330V40',s=L,k=3)+rc(152,120,176,79,'#bfe0f5','none',0)+ln(152,120,328,120,'#6fb2d8',2)+path('M90 26h76v22',s='#777',k=9)+path('M166 50v66',s='#8fc3e0',k=5)+rc(326,112,14,14,'#fff',L,2)+path('M340 122q26 6 30 74',s='#8fc3e0',k=5)+dim(130,120,130,200,'yarısı',-34,5)+tx(400,118,'delik',14,G,'start')+tx(68,18,'musluk',14,'#222','start')
q('İşçi – Havuz Problemleri','Bir deponun tam ortası yüksekliğinde bir delik vardır. Musluk, delik kapalıyken boş depoyu 6 saatte doldurmaktadır. Musluk kapalıyken delik, dolu deponun üst yarısını 6 saatte boşaltmaktadır.','Delik açıkken musluk boş depoyu kaç saatte doldurur?',3+1/(F(1,3)-F(1,6)),'Alt yarı 3 saatte dolar. Üst yarıda saatte 1/3 − 1/6 = 1/6 dolar → 6 saat. Toplam 9.',S(470,212,f),wrong=[8,10,12],step=1,expect=9)
# 26 kademeli kap
f=rc(60,140,130,50,'#fff',L,2.6)+rc(98,40,54,100,'#fff',L,2.6)+rc(99,139,52,3,'#fff','none',0)+rc(62,152,126,37,'#bfe0f5','none',0)+path('M90 14h36v18',s='#777',k=8)+tx(125,212,'taban: 90 cm²',13,G)
X=lambda t:300+t*22; Yy=lambda h:190-h*5
f+=axes(300,190,X(11),20,'dk','Su yüksekliği (cm)')+ln(300,Yy(10),X(6),Yy(10),GR,1.3,'5 4')+ln(X(6),190,X(6),Yy(10),GR,1.3,'5 4')+ln(300,Yy(30),X(10),Yy(30),GR,1.3,'5 4')+ln(X(10),190,X(10),Yy(30),GR,1.3,'5 4')+path(f'M300 190L{X(6)} {Yy(10)}L{X(10)} {Yy(30)}',s=T,k=4)+tx(292,Yy(10)+5,10,13,'#222','end')+tx(292,Yy(30)+5,30,13,'#222','end')+tx(X(6),209,6,13,'#222')+tx(X(10),209,10,13,'#222')
q('Grafik Problemleri','İki dik prizmanın üst üste birleştirilmesiyle yapılan boş kaba sabit hızla su dolduruluyor. Kaptaki su yüksekliğinin zamana göre değişimi grafikte verilmiştir. Alt prizmanın taban alanı 90 cm²’dir.','Üst prizmanın taban alanı kaç santimetrekaredir?',F(900,6)*4/20,'Alt prizma 900 cm³, dakikada 150 cm³ su akar. Üst prizma 4 · 150 = 600 cm³, yüksekliği 20 cm → 30 cm².',S(590,220,f),step=5,wrong=[25,45,60],expect=30)
# 27 mum
X=lambda t:70+t*30; Yy=lambda h:200-h*5.6
f=axes(70,200,X(12.7),14,'Süre (saat)','Boy (cm)')+ln(X(0),Yy(30),X(6),200,M,4)+ln(X(0),Yy(24),X(12),200,T,4)+tx(62,Yy(30)+5,30,13,'#222','end')+tx(62,Yy(24)+5,24,13,'#222','end')+tx(X(6),219,6,13,'#222')+tx(X(12),219,12,13,'#222')+tx(X(1.2),Yy(29),'1. mum',14,M,'start')+tx(X(6),Yy(15),'2. mum',14,G,'start')
v=[F(i,4) for i in range(24) if 2*(30-5*F(i,4))==24-2*F(i,4)]
q('Grafik Problemleri','Aynı anda yakılan iki mumun boylarının zamana göre değişimi grafikte verilmiştir.','Yakıldıktan kaç saat sonra 1. mumun boyu, 2. mumun boyunun yarısı olur?',v[0],'30 − 5t = (24 − 2t)/2 → 30 − 5t = 12 − t → t = 4,5.',S(545,226,f),step=F(1,2),wrong=[4,5,3],expect=4.5)
# 28 robot
u=26; x,y=80,150; f=grid(28,20,11,7,u); pt=[(x,y)]
for d_,l in(((0,-1),1),((1,0),2),((0,1),3),((-1,0),4)): x,y=x+d_[0]*l*u,y+d_[1]*l*u; pt.append((x,y))
f=grid(pt[0][0]-4*u,pt[0][1]-3*u,9,6,u)
for a_,b2 in zip(pt,pt[1:]): f+=arrow(*a_,*b2,T,3.5)
f+=ci(*pt[0],7,R,L)+tx(pt[0][0]-2,pt[0][1]+24,'O',15)+tx(pt[1][0]-18,pt[1][1]+14,'1 m',12,G)+tx(pt[1][0]+u,pt[1][1]-8,'2 m',12,G)+tx(pt[2][0]+18,pt[2][1]+48,'3 m',12,G)+tx(pt[3][0]-2*u,pt[3][1]+18,'4 m',12,G)
f=f'<svg viewBox="{pt[0][0]-4*u-6} {pt[0][1]-3*u-4} 250 168" width="250" height="168">{f}</svg>'
px=py=0; dr=[(0,1),(1,0),(0,-1),(-1,0)]
for i in range(8): px+=dr[i%4][0]*(i+1); py+=dr[i%4][1]*(i+1)
assert (px,py)==(-4,-4)
q('Rutin Olmayan Problemler','O noktasından kuzeye doğru yola çıkan bir robot önce 1 m gidip sağa dönüyor, sonra 2 m gidip sağa dönüyor. Her seferinde bir öncekinden 1 m fazla gidip sağa dönerek devam ediyor. İlk dört hareketi şekildedir.','Robot 8. hareketini bitirdiğinde O noktasından kaç metre uzaktadır?','4√2','Kuzey – güney: 1 − 3 + 5 − 7 = −4. Doğu – batı: 2 − 4 + 6 − 8 = −4. Uzaklık √(16 + 16) = 4√2.',f,o=['2√2','4','4√2','8','8√2'],fix=True)
# 29 yol
u=56; f=''.join(ln(60,30+j*u*.86,60+4*u,30+j*u*.86,GR,7) for j in range(4))+''.join(ln(60+i*u,30,60+i*u,30+3*u*.86,GR,7) for i in range(5))
P_=lambda i,j:(60+i*u,30+(3-j)*u*.86)
f+=ci(*P_(2,1),13,R,'#fff',2)+tx(P_(2,1)[0],P_(2,1)[1]+5,'×',18,'#fff')+ci(*P_(0,0),12,M,'#fff',2)+ci(*P_(4,3),12,Y,'#fff',2)+tx(P_(0,0)[0]-34,P_(0,0)[1]+5,'Ev',14,M)+tx(P_(4,3)[0]+18,P_(4,3)[1]+5,'Sinema',14,Y,'start')+arrow(400,150,460,150)+arrow(400,150,400,100)+tx(474,155,'doğu',13,'#222','start')+tx(400,90,'kuzey',13,'#222')
def yol(i,j): return 0 if (i,j)==(2,1) or i<0 or j<0 else 1 if (i,j)==(0,0) else yol(i-1,j)+yol(i,j-1)
q('Sayma','Cadde ve sokakları birbirine dik olan bir semtte kırmızı ile gösterilen kavşak yol çalışması nedeniyle kapalıdır. Derya evinden sinemaya yalnız doğuya ve kuzeye ilerleyerek gidecektir.','Derya sinemaya kaç farklı yoldan gidebilir?',yol(4,3),'Tüm yollar 7!/(4!·3!) = 35. Kapalı kavşaktan geçenler 3 · 6 = 18. 35 − 18 = 17.',S(530,196,f),wrong=[16,18,20,35],expect=17)
# 30
def cark(x,vals,n,c):
    s=''.join(wedge(x,84,66,90+i*120-120,90+i*120,[c,'#fff','#ffffff'][0] if i%2==0 else '#fff',L) for i in range(3))
    for i,v_ in enumerate(vals): a_=math.radians(30+i*120); s+=tx(x+38*math.cos(a_),84-38*math.sin(a_)+7,v_,20)
    return s+ci(x,84,5,L)+pg([(x-8,6),(x+8,6),(x,22)],R,L,1.2)+tx(x,174,n,14)
Ak,Bk=(2,4,9),(1,6,8)
pr=F(sum(a_>b2 for a_ in Ak for b2 in Bk),9)
q('Olasılık','Her biri üç eş dilime ayrılmış iki çarktan mavi olanı Arda, turuncu olanı Bilge birer kez çeviriyor. Okun gösterdiği sayısı büyük olan oyunu kazanıyor.','Oyunu Arda’nın kazanma olasılığı kaçtır?',str(pr),'9 eş olası durum: Arda 2 ile 1, 4 ile 1, 9 ile 3 durumda kazanır → 5/9.',S(420,182,cark(110,Ak,'Arda','#cdd6ff')+cark(310,Bk,'Bilge','#ffdcb8')),o=['1/3','4/9','1/2','5/9','2/3'],fix=True)
# 31 lamba
B0=(150,200); l1,l2=110,120; a1=60; a2=180-40
P1=(B0[0]+l1*math.cos(math.radians(a1)),B0[1]-l1*math.sin(math.radians(a1))); P2=(P1[0]+l2*math.cos(math.radians(a2)),P1[1]-l2*math.sin(math.radians(a2)))
f=ground(40,360,200)+ln(*B0,*P1,L,6)+ln(*P1,*P2,L,6)+ln(*P2,P2[0]+150,P2[1],G,9)+ci(*B0,7,'#fff',L,3)+ci(*P1,7,'#fff',L,3)+ci(*P2,7,'#fff',L,3)+ang(B0,0,60,30,'3x',46)+ang(P1,140,240,26,'100°',48)+ang(P2,-40,0,44,'2x',62)
f=f'<svg viewBox="30 0 340 216" width="340" height="216">{f}</svg>'
q('Doğruda Açılar','Yandan görünen masa lambasının başlığı masaya paraleldir. Lambanın kollarının masayla, birbirleriyle ve başlıkla yaptığı açılar şekilde verilmiştir.','Alt kolun masayla yaptığı açı kaç derecedir?',60,'100° açının köşesinden masaya paralel çizilir: 3x + 2x = 100 → x = 20, 3x = 60°.',f,step=5,wrong=[40,45,75],expect=3*20,**g)
# 32 dönme
Bv,Cv=70,30; k=1; c_=150; 
A0=(150,0); hA=c_*math.sin(math.radians(70)); A_=(60+c_*math.cos(math.radians(70)),30); Bb=(60,30+hA); Cc=(A_[0]+hA/math.tan(math.radians(30)),30+hA)
def ro(p,o,deg): t_=math.radians(deg); x,y=p[0]-o[0],o[1]-p[1]; return (o[0]+x*math.cos(t_)-y*math.sin(t_),o[1]-(x*math.sin(t_)+y*math.cos(t_)))
B2,C2=ro(Bb,A_,40),ro(Cc,A_,40); 
def inter(p,q_,r_,s_):
    d=(q_[0]-p[0])*(s_[1]-r_[1])-(q_[1]-p[1])*(s_[0]-r_[0]); t_=((r_[0]-p[0])*(s_[1]-r_[1])-(r_[1]-p[1])*(s_[0]-r_[0]))/d; return (p[0]+t_*(q_[0]-p[0]),p[1]+t_*(q_[1]-p[1]))
D_=inter(A_,Cc,B2,C2); assert abs(B2[1]-Bb[1])<.01
an=lambda o,p:math.degrees(math.atan2(o[1]-p[1],p[0]-o[0]))%360
print('dönme',an(D_,B2),an(D_,Cc),an(D_,Cc)-an(D_,B2))
sh=60-min(0,C2[1]) if C2[1]<20 else 0
f=pg([A_,Bb,Cc],TA,G,2.4)+pg([A_,B2,C2],'rgba(30,63,216,.12)',M,2.4)+tx(A_[0]-14,A_[1]-4,'A',15)+tx(Bb[0]-13,Bb[1]+8,'B',15)+tx(Cc[0]+14,Cc[1]+8,'C',15)+tx(B2[0],B2[1]+20,'B′',15,M)+tx(C2[0]+16,C2[1]+4,'C′',15,M)+tx(D_[0]+2,D_[1]-14,'D',15)+ang(A_,an(A_,Bb),an(A_,B2),34,'40°',50)+ang(Cc,180-30,180,46,'30°',66)+ang(D_,an(D_,B2),an(D_,Cc),18,'x',32)
y0=min(C2[1],A_[1])-22; f=f'<svg viewBox="30 {y0:.0f} 400 {Bb[1]+28-y0:.0f}" width="400" height="{Bb[1]+28-y0:.0f}">{f}</svg>'
q('Üçgende Açılar','ABC üçgeni, A köşesi etrafında 40° döndürülünce AB′C′ üçgeni elde ediliyor. B′ noktası [BC] kenarının üzerindedir. [AC] ile [B′C′] kenarları D noktasında kesişmektedir. m(∠ACB) = 30°’dir.','Buna göre m(∠B′DC) = x kaç derecedir?',110,'|AB| = |AB′| → ∠B = ∠AB′B = 70° ve ∠AB′C′ = 70°. ∠DB′C = 180 − 140 = 40°. x = 180 − 40 − 30 = 110°.',f,step=5,wrong=[100,120,140],expect=round(an(D_,Cc)-an(D_,B2)),**g)
# 33 karınca
u=22; x,y=40,176; w_,h_,dp=15*u,2*u,6*u; dx,dy=dp*.55,dp*.4
f=pg([(x,y-h_),(x+dx,y-h_-dy),(x+w_+dx,y-h_-dy),(x+w_,y-h_)],TA,L,2.4)+rc(x,y-h_,w_,h_,A,L,2.4)+pg([(x+w_,y),(x+w_+dx,y-dy),(x+w_+dx,y-h_-dy),(x+w_,y-h_)],'#cdd6ff',L,2.4)+ci(x,y,6,R,L)+ci(x+w_+dx,y-h_-dy,6,R,L)+tx(x-14,y+16,'A',15)+tx(x+w_+dx+14,y-h_-dy-4,'B',15)+dim(x,y+16,x+w_,y+16,'15 cm',0,19)+dim(x-16,y-h_,x-16,y-6,'',0,0)+tx(x+30,y-16,'2 cm',13,G)+tx(x+w_+dx*.5+30,y-dy*.5+16,'6 cm',14,G)
f=f.replace(dim(x-16,y-h_,x-16,y-6,'',0,0),'')
mn=min(math.hypot(15,8),math.hypot(6,17),math.hypot(2,21))
q('Dik Üçgen','Bir karınca, dikdörtgenler prizması biçimindeki kutunun A köşesinden B köşesine kutunun yüzeyinde yürüyerek gidecektir. Kutunun ayrıtları 15 cm, 6 cm ve 2 cm’dir.','Karıncanın alabileceği en kısa yol kaç santimetredir?',mn,'Ön ve üst yüz açılırsa dik kenarlar 15 ve 2 + 6 = 8 → √(225 + 64) = 17. Diğer açılımlar √325 ve √445 ile daha uzundur.',S(500,216,f),wrong=[15,18,19,21,23],expect=17,**g)
# 34
A_,B_,C_=(150,20),(40,200),(390,200); lerp=lambda p,r_,t_:(p[0]+(r_[0]-p[0])*t_,p[1]+(r_[1]-p[1])*t_)
D_=lerp(A_,B_,2/3); E_=lerp(A_,C_,.5); F_=inter(B_,E_,C_,D_)
sh=lambda P_:abs(sum(P_[i][0]*P_[(i+1)%len(P_)][1]-P_[(i+1)%len(P_)][0]*P_[i][1] for i in range(len(P_))))/2
rat=sh([A_,D_,F_,E_])/sh([A_,B_,C_])
f=pg([A_,B_,C_],'#fff',L,2.4)+pg([A_,D_,F_,E_],OR,G,2)+ln(*B_,*E_,L,2.2)+ln(*C_,*D_,L,2.2)+pg([A_,B_,C_],'none',L,2.4)+tx(150,13,'A',15)+tx(28,208,'B',15)+tx(403,208,'C',15)+tx(D_[0]-15,D_[1]+4,'D',15)+tx(E_[0]+14,E_[1]-2,'E',15)+tx(F_[0],F_[1]+24,'F',15)+ln((A_[0]+E_[0])/2-5,(A_[1]+E_[1])/2+6,(A_[0]+E_[0])/2+5,(A_[1]+E_[1])/2-6,R,2.5)+ln((C_[0]+E_[0])/2-5,(C_[1]+E_[1])/2+6,(C_[0]+E_[0])/2+5,(C_[1]+E_[1])/2-6,R,2.5)
q('Üçgende Alan','ABC üçgeni biçimindeki parkta |AD| = 2|DB| ve |AE| = |EC|’dir. [BE] ve [CD] yolları F noktasında kesişmektedir. Parkın alanı 60 dönümdür.','Turuncu ADFE bölgesinin alanı kaç dönümdür?',round(rat*60,6),'S(DBF) = a → S(ADF) = 2a; S(AFE) = S(EFC) = b. ABE: 3a + b = 30, ADC: 2a + 2b = 40 → a = 5, b = 15. 2a + b = 25.',S(420,214,f),wrong=[20,24,28,30],expect=25,**g)
# 35
u=8.4; x,y=30,196; f=pg([(x,y),(x+30*u,y),(x+11*u,y-20*u)],TA,G,2.4)+rc(x+11*u*12/20,y-12*u,12*u,12*u,A,L,2.4)+dim(x,y+16,x+30*u,y+16,'30 cm',0,19)+dim(x+30*u+26,y-20*u,x+30*u+26,y,'20 cm',32,5)
q('Üçgende Benzerlik','Tabanı 30 cm, bu tabana ait yüksekliği 20 cm olan üçgen biçimindeki kartondan, bir kenarı taban üzerinde ve iki köşesi diğer kenarlar üzerinde olan bir kare kesilip alınıyor.','Geriye kalan turuncu parçaların alanları toplamı kaç santimetrekaredir?',300-144,'Kenar k: k/30 = (20 − k)/20 → k = 12. 300 − 144 = 156 cm².',S(370,236,f),step=12,wrong=[144,150,175],expect=300-F(600,50)**2,**g)
# 36 beşgen halka
def rg(n,p,q_,s=1):
    pts=[p,q_]; a_=math.atan2(q_[1]-p[1],q_[0]-p[0]); d=math.dist(p,q_)
    for i in range(n-2): a_+=s*2*math.pi/n; pts.append((pts[-1][0]+d*math.cos(a_),pts[-1][1]+d*math.sin(a_)))
    return pts
R_=78; cc=(150,130); dec=[(cc[0]+R_*math.cos(math.radians(36*i+18)),cc[1]-R_*math.sin(math.radians(36*i+18))) for i in range(10)]
f=''
for i in range(1,5):
    p=rg(5,dec[i],dec[i+1],1); p=p if math.dist(p[3],cc)>R_ else rg(5,dec[i],dec[i+1],-1); f+=pg(p,[TA,A][i%2],L,2.4)
pts_=rg(5,dec[1],dec[2],1)
f=f'<svg viewBox="-10 -14 300 204" width="300" height="204">{f}{tx(150,112,"…",26)}</svg>'
q('Çokgenler','Eş düzgün beşgen karolar, komşu ikisi birer kenarını paylaşacak ve halkanın iç tarafında her karonun tam bir kenarı kalacak şekilde yan yana dizilerek kapalı bir halka oluşturuluyor. Halkanın bir bölümü şekildedir.','Halkada kaç karo vardır?',360//(180-(360-216)),'İç çokgenin bir açısı 360 − 2 · 108 = 144°, dış açısı 36°. 360/36 = 10 karo.',f,wrong=[5,8,9,12],expect=10,**g)
# 37
s_=130; x,y=40,20; c=(x+s_/2,y+s_/2); t_=math.radians(-25); e=lambda a_,b2:(c[0]+a_*math.cos(t_)-b2*math.sin(t_),c[1]+a_*math.sin(t_)+b2*math.cos(t_))
f=rc(x,y,s_,s_,A,L,2.4)+pg([c,e(s_,0),e(s_,s_),e(0,s_)],'rgba(255,138,31,.35)',G,2.4)+ci(*c,4,L)+tx(c[0]-12,c[1]-6,'O',14)+dim(x,y-10,x+s_,y-10,' ',0,14)+tx(x+s_/2,y+16,'12 cm',13,G)
f=f'<svg viewBox="20 0 270 236" width="270" height="236">{f}</svg>'
q('Dörtgenler','Kenarları 12 cm olan iki eş kare kartondan turuncu olanın bir köşesi, mavi karenin ağırlık merkezi (köşegenlerinin kesişimi) olan O noktasına iğnelenmiştir. Turuncu kare O etrafında rastgele döndürülmüştür.','İki kartonun masada kapladığı toplam alan kaç santimetrekaredir?',2*144-36,'O’dan geçen dik kollar mavi kareyi dönme açısından bağımsız olarak dörtte birinde keser: 144/4 = 36. 288 − 36 = 252.',f,step=12,wrong=[216,264,270],expect=252,**g)
# 38
u=26; ox,oy=40,190; G2=lambda x,y:(ox+x*u,oy-y*u)
f=grid(ox,oy-6*u,9,6,u)+ln(ox-16,oy,ox+9*u+8,oy)+ln(ox,oy+12,ox,18)+pg([G2(0,6),G2(2,0),G2(8,2)],'rgba(255,138,31,.2)',G,2.2)+''.join(ci(*G2(*p),5.5,M,L) for p in((0,6),(8,2)))+ci(*G2(2,0),5.5,R,L)+tx(G2(0,6)[0]+34,G2(0,6)[1]-6,'A(0, 6)',13)+tx(G2(8,2)[0]+4,G2(8,2)[1]-12,'B(8, 2)',13)+tx(G2(2,0)[0],oy+19,'P',14,R)+tx(ox+9*u+18,oy+5,'x',14)+tx(ox-12,22,'y',14)
p=[(0,6),(2,0),(8,2)]; assert math.dist(p[0],p[1])==math.dist(p[1],p[2])
q('Analitik Geometri','Koordinat düzleminde A ve B köylerine eşit uzaklıkta olan bir istasyon, x ekseniyle gösterilen demir yolu üzerindeki P noktasına kurulacaktır.','Buna göre PAB üçgeninin alanı kaç birimkaredir?',sh(p),'P(p, 0): p² + 36 = (p − 8)² + 4 → p = 2. |PA| = |PB| = √40 ve açı P dik: alan 40/2 = 20.',S(300,216,f),wrong=[16,18,24,28],step=2,expect=20,**g)
# 39 kemer
r_=46; c=[(110,150),(202,150),(156,150-92*math.sqrt(3)/2)]
f=''; hull=[]
f+=path(f'M{c[0][0]} {c[0][1]+r_}L{c[1][0]} {c[1][1]+r_}A{r_} {r_} 0 0 0 {c[1][0]+r_*math.cos(math.pi/6):.1f} {c[1][1]-r_/2:.1f}L{c[2][0]+r_*math.cos(math.pi/6):.1f} {c[2][1]-r_/2:.1f}A{r_} {r_} 0 0 0 {c[2][0]-r_*math.cos(math.pi/6):.1f} {c[2][1]-r_/2:.1f}L{c[0][0]-r_*math.cos(math.pi/6):.1f} {c[0][1]-r_/2:.1f}A{r_} {r_} 0 0 0 {c[0][0]} {c[0][1]+r_}Z',TA,T,6)+''.join(ci(*p,r_-3,A,L,2.4)+ci(*p,3,L) for p in c)+ln(*c[1],c[1][0]+r_-3,c[1][1],G,2)+tx(c[1][0]+22,c[1][1]-7,'5 cm',12,G)
f=f'<svg viewBox="50 14 212 192" width="212" height="192">{f}</svg>'
q('Çember','Yarıçapları 5 cm olan üç boru, ikişer ikişer birbirine değecek şekilde yan yana konmuş ve etraflarına gergin bir kemer sarılmıştır. Şekil, boruların önden görünüşüdür.','Kemerin uzunluğu kaç santimetredir? (π = 3 alınız.)',3*10+2*3*5,'Düz bölümler 3 · 10 = 30 cm. Yaylar toplam bir tam çember: 2 · 3 · 5 = 30 cm. Toplam 60.',f,step=5,wrong=[45,75,90],expect=60,**g)
# 40 eğik bardak
f=path('M40 30V190a40 11 0 0 0 80 0V30','#bfe0f5',L,2.4)+f'<ellipse cx="80" cy="30" rx="40" ry="11" fill="#dff0fb" stroke="{L}" stroke-width="2.4"/>'+dim(144,30,144,190,'16 cm',32,5)+ln(80,190,120,190,G,2)+tx(98,184,'5 cm',12,G)+arrow(205,110,250,110)
al=math.atan(80/160); co,si=math.cos(al),math.sin(al)
# sağa eğik: su yüzeyi yatay, ağız kenarı R ile taban köşesi Q aynı yükseklikte
def tilt(px,py): # px:-40..40, py:0..160 (tabandan)
    a_=math.radians(90-math.degrees(al)); return (330+px*math.cos(a_)+py*math.sin(a_),170+px*math.sin(a_)-py*math.cos(a_))
BL,BR,TL,TR=tilt(-40,0),tilt(40,0),tilt(-40,160),tilt(40,160)
f+=pg([BL,BR,TR],'#bfe0f5','none',0)+ln(*BL,*BR,L,2.6)+ln(*BR,*TR,L,2.6)+ln(*BL,*TL,L,2.6)+ln(*BL,*TR,'#3b8fc0',2.4)+ln(*TL,*TR,GR,1.6,'5 4')+path(f'M{TR[0]} {TR[1]}q14 6 16 50',s='#8fc3e0',k=5)
print('eğik',BL,TR)
q('Katı Cisimler','Taban yarıçapı 5 cm, yüksekliği 16 cm olan silindir biçimindeki bardak ağzına kadar su doludur. Bardak yavaşça eğilerek su yüzeyi, tabanın kenarına ilk kez değene kadar su dökülüyor.','Bardaktan kaç santimetreküp su dökülmüştür? (π = 3 alınız.)',3*25*16/2,'Su yüzeyi silindiri iki eş parçaya ayırır; yarısı dökülür: 3 · 25 · 16/2 = 600 cm³.',S(530,214,f),step=100,wrong=[400,800,900],expect=600,**g)
if __name__=='__main__': E.build()
