"""11. Sınıf Temel Matematik 1. Dönem 2. Yazılı konu özeti (yeni düzen). Şekiller sekiller.py'den."""
import os,math
D0=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D0,'sekiller.py'),encoding='utf-8').read())
exec(open(os.path.join(D0,'../9-sinif-2-yazili-yeni/duzen.py'),encoding='utf-8').read())
exec(open(os.path.join(D0,'../yazili-akis/olcu.py'),encoding='utf-8').read())
TY=[]
def Sy(*a):TY.append(sayfa_(len(TY)+1,*a))
def sk(pts,et_=(),ek=''):
    o=cok(pts,'#f7f8ff',K,2)+ek+''.join(et(p[0],p[1],s,CV,13) for p,s in et_)
    a=list(pts)+[p for p,_ in et_]
    x0=min(p[0] for p in a)-16;y0=min(p[1] for p in a)-12;w=max(p[0] for p in a)+16-x0;h=max(p[1] for p in a)+12-y0
    return svg(x0,y0,w,h,o)
def tbl(a,b):
    return '<table class="tbl"><tr><td>x</td>'+''.join(f'<td>{v}</td>' for v in a)+'</tr><tr><td>y</td>'+''.join(f'<td>{v}</td>' for v in b)+'</tr></table>'
def tb_(a,b):return f'<div class="sekil">{tbl(a,b)}</div>'
def grf(b,pt):
    g=KD(0,9,0,7,22,18);x,y=pt;assert x*y==b
    return g.svg(g.taban()+hip(g,b,b/6.6,8.6)+g.kes(x,y,x,0,XR)+g.kes(x,y,0,y,YR)+g.nk(x,y,K,True,4.5)+yaziy(g,x,0,str(x),XR,0,12)+yaziy(g,0,y,str(y),YR,-11),20,18,6,20)
# 1
assert 8/2*5==20 and 15/3*6==30
Sy('Doğru Orantı','y / x = a (sabit) &nbsp;•&nbsp; f(x) = ax: grafik orijinden geçen doğrudur.',f1,
 tahta('f(4) = 12 ise f(7) = ?',('a = 12 / 4 = 3','oran sabit'),('f(x) = 3x',''),('f(7) = 21',''),sek=o11),
 tahta('tabloda ? kaç?',('8/2 = 12/3 = 4','oran hep 4'),('? = 4·5 = 20',''),sek=o12),
 'x kaç katına çıkarsa y de o kadar katına çıkar.','Her doğru doğru orantı değildir; orijinden geçmelidir.',
 sira(('? kaç?','20'),('f(x) = ax ve f(3) = 15 ise f(6) = ?','30'),('Grafikteki doğru (2, 8) ve orijinden geçiyor. a = ?','4'),
  sekiller=(tbl((2,5),(8,'?')),'','')))
# 2
assert 36/4==9 and 6*10/15==4 and 2*30/5==12
Sy('Ters Orantı','x · y = b (sabit) &nbsp;•&nbsp; y = b / x: x 2 katına çıkınca y yarıya iner.',f2,
 tahta('tabloda ? kaç?',('3·24 = 72','çarpım sabit'),('9 · ? = 72',''),('? = 8',''),sek=o21),
 tahta('120 km yol',('t = 120 / v','yol = hız · süre'),('t = 120 / 80',''),('t = 1,5 saat',''),sek=o22),
 'Çarpım sabit olduğu için biri büyürken diğeri aynı oranda küçülür.','Biri 2 artınca diğeri 2 azalmaz; biri 2 katına çıkınca diğeri yarıya iner.',
 sira(('x · y = 36 ve x = 4 ise y = ?','9'),('6 işçinin 10 günde bitirdiği işi 15 işçi kaç günde bitirir?','4'),('Ters orantılı tabloda ? kaç?','12'),
  sekiller=('','',tbl((2,5),(30,'?')))))
# 3
assert 12/-2==-6 and 8/8==1
Sy('g(x) = b/x ve Grafiği','b = x · y &nbsp;•&nbsp; x ≠ 0 &nbsp;•&nbsp; x > 0’da: b > 0 ise azalan, b &lt; 0 ise artan.',f3,
 tahta('g(x) = b/x, g(6) = ?',('b = 2·3 = 6','A(2, 3)'),('g(x) = 6/x',''),('g(6) = 1',''),sek=o31),
 tahta('g(x) = −6/x, x > 0',('g(1) = −6, g(2) = −3',''),('g(6) = −1',''),('artan, IV. bölge',''),sek=o32),
 'x sıfıra yaklaşınca b/x çok büyür, x büyüdükçe sıfıra yaklaşır; eksenlere değmez.','g(0) = 0 değildir; x = 0’da g tanımsızdır.',
 sira(('g(x) = b/x, (3, 4) noktasından geçiyor. b = ?','12'),('g(x) = 12/x ise g(−2) = ?','−6'),('Grafiği verilen g(x) = b/x için g(8) = ?','1'),
  sekiller=('','',grf(8,(2,4)))))
# 4
assert 2*2==4/2*2 and 3*2==12/2 and 12/1>3
Sy('Kesişim ve Eşitsizlik','Kesişim: f(x) = g(x) &nbsp;•&nbsp; g(x) > f(x): g’nin grafiği üstte.',f4,
 tahta('2x = 18/x, x > 0',('2x² = 18','içler dışlar'),('x = 3, y = 6',''),('(3, 6)','kesişim'),sek=o41),
 tahta('18/x > 2x ne zaman?',('kesişim x = 3',''),('g, solda üstte',''),('0 &lt; x &lt; 3',''),sek=o42),
 'Kesişimde iki fonksiyon eşittir; üstte olan yalnız orada yer değiştirir.','18/x > 2x için x > 3 değil, 0 &lt; x &lt; 3’tür.',
 sira(('x = 4/x, x > 0 ise x = ?','2'),('f(x) = 3x ile g(x) = 12/x hangi pozitif x’te kesişir?','2'),('x > 0 iken 12/x > 3x hangi aralıkta?','(0, 2)')))
# 5
assert min(x for x in range(1,99) if 72/x<=8)==9 and max(x for x in range(1,99) if 90/x>=6)==15 and min(x for x in range(1,99) if 40/x<=6)==7
Sy('En Az / En Çok Problemleri','Pay sabitse büyüklük b/x olur. x > 0 iken iki tarafı x ile çarpınca yön değişmez.',f5,
 tahta('60 TL ile en az 5 adet',('60/x ≥ 5','x: birim fiyat'),('60 ≥ 5x',''),('en çok 12 TL',''),sek=o51),
 tahta('50/x ≤ 8, kaç kişi?',('50 ≤ 8x',''),('x ≥ 6,25','kişi tam sayı'),('en az 7',''),sek=o52),
 '“En çok” ≤, “en az” ≥ demektir; önce hangisinin istendiğini yaz.','“En çok 6 gün” 48/x ≥ 6 değil, 48/x ≤ 6’dır.',
 sira(('72 birimlik iş en çok 8 günde bitecek. 72/x ≤ 8, en az kaç kişi?','9'),('90 TL ile en az 6 defter alınacak. Bir defter en çok kaç TL?','15'),('40/x ≤ 6 ise en küçük tam sayı x?','7')))
# 6
assert 360-(90+80+120)==70 and 360/18*7==140 and 360-(100+80+70)==110
q=[(0,90),(130,90),(115,12),(30,0)]
Sy('Dörtgende Açılar','İç açılar toplamı 360° &nbsp;•&nbsp; Dış açılar toplamı 360°',f6,
 tahta('? kaç derece?',('70° + 95° + 110° = 275°',''),('360° − 275° = 85°',''),sek=o61),
 tahta('açılar 1 : 2 : 3 : 4',('10k = 360°',''),('k = 36°',''),('36°, 72°, 108°, 144°',''),sek=o62),
 'Bir köşegen dörtgeni iki üçgene ayırır: 2 · 180° = 360°.','360° dörtgen içindir; üçgende toplam 180°’dir.',
 sira(('x kaç derece?','70°'),('Açıları 2 : 3 : 6 : 7 olan dörtgenin en büyük açısı?','140°'),('Üç dış açı 100°, 80°, 70°. Dördüncüsü?','110°'),
  sekiller=(sekil_(acgen((90,80,120,70),(150,60)),'ABCD',acilar=[(0,'90°'),(1,'80°'),(2,'120°'),(3,'x')]),'','')))
# 7
ym=[(0,70),(150,70),(115,0),(35,0)];_t=80*math.tan(math.radians(25));E50=[(0,_t),(80,2*_t),(160,_t),(80,0)]
Sy('Özel Dörtgenler','kare ⊂ dikdörtgen ⊂ paralelkenar &nbsp;•&nbsp; kare ⊂ eşkenar dörtgen ⊂ paralelkenar',f7,
 tahta('köşegenler nasıl?',('paralelkenar','ortalar'),('dikdörtgen','ortalar, eşit'),('eşkenar dörtgen','ortalar, dik'),sek=o71),
 tahta('ikizkenar yamuk',('taban açıları eşit: 70°',''),('180° − 70° = 110°',''),sek=o72),
 'İçteki şekil dıştakinin bütün özelliklerini taşır.','Her kare dikdörtgendir ama her dikdörtgen kare değildir.',
 sira(('Köşegenleri hem dik hem eşit olup birbirini ortalayan dörtgen?','Kare'),('İkizkenar yamukta x kaç derece?','115°'),('Eşkenar dörtgende x kaç derece?','130°'),
  sekiller=('',sekil_(yam_(150,85,32.5*math.tan(math.radians(65))),'ABCD',acilar=[(0,'65°'),(3,'x')],esitler=[(0,3,1),(1,2,1)]),sekil_(E50,'ABCD',acilar=[(0,'50°'),(1,'x')],esitler=[(0,1,1),(1,2,1),(2,3,1),(3,0,1)]))))
# 8
assert 12*5==60 and 10*14/2==70 and (6+10)/2*5==40
pk_=[(0,60),(130,60),(160,0),(30,0)];E14=[(0,40),(56,80),(112,40),(56,0)];ya=[(0,60),(150,60),(115,0),(25,0)]
Sy('Dörtgende Açı ve Alan','Paralelkenar: a·h &nbsp;•&nbsp; dikdörtgen: a·b &nbsp;•&nbsp; eşkenar dörtgen: d₁·d₂/2 &nbsp;•&nbsp; yamuk: (a + c)·h/2',f8,
 tahta('paralelkenar, x = ?',('x + x + 50° = 180°','komşu açılar'),('65° ve 115°',''),sek=o81),
 tahta('eşkenar: d₁ = 30, d₂ = 16',('√(8² + 15²) = 17','kenar'),('çevre 68',''),('alan 240',''),sek=o82),
 'Paralelkenardan bir dik üçgen kesip öbür yana ekleyince tabanı a, yüksekliği h olan dikdörtgen çıkar.','Paralelkenarın alanında yan kenar değil, yükseklik kullanılır.',
 sira(('Alan kaç?','60'),('Eşkenar dörtgenin alanı kaç?','70'),('Yamuğun alanı kaç?','40'),
  sekiller=(sekil_(par_(144,60/math.sin(math.radians(63)),63),'ABCD',kenarlar=[(0,1,'12')],parca=[yuks(par_(144,60/math.sin(math.radians(63)),63),'5',YR,14)]),sekil_(E14,ek=ln(E14[0],E14[2],XR,1.6)+ln(E14[1],E14[3],YR,1.6)+da((56,40),E14[2],E14[3],7),esitler=[(0,1,1),(1,2,1),(2,3,1),(3,0,1)],parca=[olcu(E14[0],E14[2],'14',50,XR),olcu(E14[1],E14[3],'10',-67,YR)]),
   sekil_(yam_(130,78,65,20),'ABCD',kenarlar=[(2,3,'6'),(0,1,'10')],parca=[yuks(yam_(130,78,65,20),'5',YR,14)]))))
CSS+='.tbl{border-collapse:collapse;font-size:13px}.pg.ilk .sekil.buyuk svg{max-height:135px}.tbl td{border:1px solid #b9c0e6;padding:4px 14px;text-align:center}'
for i in (0,6):TY[i]=TY[i].replace('class="sekil"','class="sekil buyuk"',1)
yaz_(os.path.join(D0,'konu-ozeti.html'),11,'Temel Matematik','11-sinif-temel-matematik-1-donem-2-yazili','Doğru orantı • Ters orantı • b/x grafiği • Kesişim ve eşitsizlik • En az / en çok • Dörtgenler • Açı ve alan',TY)
print('tamam')
