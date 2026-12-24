"""TYT Hız ve Hareket Problemleri yeni nesil test (yeşil tema). Kullanım: python3 uret.py  ->  test.html
Her cevap hesaplanıp assert ile denetlenir; doğru şık harfi hesaplanan değerden bulunur."""
import os,sys
from collections import Counter
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import soru,CSS_TEST

PID='tyt-hiz-ve-hareket-problemleri-yeni-nesil-test'
KOYU,YESIL,TURUNCU='#0f5c3a','#12894f','#b85f0e'
ms=lambda v:F(v)*F(10,36)

# ---------- şemalar ----------
def yazi(x,y,m,renk=KOYU,boy=12,capa='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{capa}" font-family="DejaVu Sans" font-size="{boy}" font-weight="700" fill="{renk}">{m}</text>'
def cizgi(x1,y1,x2,y2,renk=KOYU,k=2):return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{renk}" stroke-width="{k}" fill="none"/>'
def ok(x,y,boy,renk):
    u=8 if boy>0 else -8
    return cizgi(x,y,x+boy,y,renk,2.4)+f'<path d="M{x+boy+u} {y}L{x+boy} {y-5}V{y+5}Z" fill="{renk}"/>'
def nk(x,y,renk=KOYU):return f'<circle cx="{x}" cy="{y}" r="4.5" fill="{renk}"/>'
def olcu(a,b,y,m):
    return cizgi(a,y,b,y,KOYU,1)+cizgi(a,y-5,a,y+5,KOYU,1)+cizgi(b,y-5,b,y+5,KOYU,1)+yazi((a+b)/2,y+18,m)
def svg(h,g,w=260):return f'<svg viewBox="0 0 320 {h}" width="{w}" height="{h*w/320:.0f}">{g}</svg>'
def yol(a,b,va,vb,uzunluk,karsi=True):
    g=cizgi(30,42,290,42)+nk(30,42,YESIL)+nk(290 if karsi else 170,42,TURUNCU)
    g+=ok(30,27,44,YESIL)+(ok(290,27,-44,TURUNCU) if karsi else ok(170,27,32,TURUNCU))
    bx=290 if karsi else 170
    g+=yazi(58,15,va,YESIL)+yazi(262 if karsi else 195,15,vb,TURUNCU)+yazi(30,62,a)+yazi(bx,62,b)
    return svg(98,g+olcu(30,bx,74,uzunluk))
def tablo(bas,sat):
    return '<table class="tb"><tr>'+''.join(f'<th>{x}</th>' for x in bas)+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in s)+'</tr>' for s in sat)+'</table>'

# ---------- sorular ----------
SORU=[];SENARYO=[]
def say(v):
    v=F(v)
    return str(v.numerator) if v.denominator==1 else f'{float(v):g}'.replace('.',',')
def saat(dk):return f'{int(dk)//60:02d}.{int(dk)%60:02d}'
def ekle(metin,soru_,sik,v,cozum,sekil='',senaryo=False,bicim=say):
    n=len(SORU)+1
    assert len(sik)==5 and sik==sorted(set(sik)) and sik.count(v)==1,(n,v,sik)
    h='ABCDE'[sik.index(v)]
    SORU.append((metin,sekil,soru_,[bicim(s) for s in sik],h,cozum))
    if senaryo:SENARYO.append(n)

# 1
v=ms(27)-6;assert v==F(3,2)
ekle('Bir bisikletli saatte 27 km, bir kaykaycı ise saniyede 6 m sabit hızla ilerliyor.','Bisikletlinin hızı, kaykaycının hızından kaç m/sn fazladır?',
 [F(1),F(3,2),F(2),F(5,2),F(3)],v,'27 : 3,6 = 7,5 m/sn → 7,5 − 6 = 1,5 m/sn')
# 2
v=F(15)/F(12,60);assert v==75
ekle('Bir motosikletli 15 km’lik yolu sabit hızla 12 dakikada alıyor.','Motosikletlinin hızı kaç km/sa’tir?',
 [60,70,72,75,80],v,f'12 dk = 1/5 sa → 15 : 1/5 = 75 km/sa')
# 3
sure=F('1.8')/F('4.5')*60;v=8*60+30-5-sure;assert sure==24 and v==8*60+1
ekle('Elif, evi ile okulu arasındaki 1,8 km’lik yolu saatte 4,5 km sabit hızla yürüyor. İlk ders 08.30’da başlıyor ve Elif dersten 5 dakika önce okulda olmak istiyor.',
 'Elif evden en geç saat kaçta çıkmalıdır?',[474,477,481,486,491],v,'1,8 : 4,5 = 0,4 sa = 24 dk → 08.25 − 24 dk = 08.01',senaryo=True,bicim=saat)
# 4
v=F(351,3)-72;assert v==45
ekle('Aralarında 351 km olan iki araç aynı anda birbirine doğru yola çıkıp 3 saat sonra karşılaşıyor. Araçlardan birinin hızı 72 km/sa’tir.',
 'Diğer aracın hızı kaç km/sa’tir?',[45,48,54,57,63],v,'351 : 3 = 117 (hızlar toplamı) → 117 − 72 = 45')
# 5
top=F(210)/F(7,4);v=(top-16)/2;assert v==52 and (v+v+16)*F(7,4)==210
ekle('İki araç aynı noktadan aynı anda zıt yönlere yola çıkıyor. Birinin hızı diğerinden 16 km/sa fazladır. 1 saat 45 dakika sonra aralarındaki uzaklık 210 km oluyor.',
 'Yavaş olan aracın hızı kaç km/sa’tir?',[48,52,56,64,68],v,'210 : 7/4 = 120 → (120 − 16) : 2 = 52')
# 6
v=F(120,40)+F(3,2);assert v==F(9,2) and (v-F(3,2))*40==120
ekle('Kerem, 120 m ilerisinde 1,5 m/sn hızla yürüyen arkadaşını fark edip bisikletiyle aynı yönde harekete geçiyor ve 40 saniyede ona yetişiyor.',
 'Kerem’in bisikletinin hızı kaç m/sn’dir?',[F(4),F(9,2),F(5),F(11,2),F(6)],v,'(v − 1,5) · 40 = 120 → v − 1,5 = 3 → v = 4,5')
# 7
v=10*60+40+F(270,90)*60+20;assert v==14*60
ekle('Bir sürücü saat 10.40’ta “Ankara 270 km” tabelasının yanından geçiyor. Yolun kalanında 90 km/sa sabit hızla gidiyor ve bir kez 20 dakika mola veriyor.',
 'Sürücü Ankara’ya saat kaçta varır?',[820,840,860,880,900],v,'270 : 90 = 3 sa → 10.40 + 3 sa + 20 dk = 14.00',senaryo=True,bicim=saat)
# 8
v=F(70*6,5);assert v==84
ekle('Bir otobüs bir yolu 70 km/sa hızla 6 saatte alıyor.','Aynı yolu 1 saat daha kısa sürede alması için hızı kaç km/sa olmalıdır?',
 [75,78,80,84,90],v,'Yol: 70 · 6 = 420 → 420 : 5 = 84')
# 9
v=ms(90)*8;assert v==200
ekle('90 km/sa hızla giden bir tren, demir yolu kenarındaki bir direğin önünden 8 saniyede tamamen geçiyor.','Trenin boyu kaç metredir?',
 [200,240,280,320,720],v,'90 : 3,6 = 25 m/sn → 25 · 8 = 200 m')
# 10
v=F(60,18-3);assert v==4
ekle('Durgun suda hızı 18 km/sa olan bir motor, akıntı hızı 3 km/sa olan bir nehirde akıntıya karşı ilerliyor.','Motor 60 km’lik yolu kaç saatte alır?',
 [F(5,2),F(3),F(16,5),F(7,2),F(4)],v,'Karşı yönde hız: 18 − 3 = 15 → 60 : 15 = 4 sa')
# 11
v=F(70*6-4*65,2);assert v==80 and F(4*65+2*v,6)==70
ekle('Bir kamyon 4 saat 65 km/sa hızla, sonra 2 saat başka bir sabit hızla gidiyor. Ortalama hızı 70 km/sa oluyor.',
 'İkinci bölümdeki hızı kaç km/sa’tir?',[72,75,80,85,90],v,'Toplam yol: 70 · 6 = 420 → 420 − 4 · 65 = 160 → 160 : 2 = 80')
# 12
d=1200;t=F(d,70+80);v=3*t;assert t==8 and v==24
ekle('Çevresi 1200 m olan dairesel bir parkurda Ali ve Veli aynı noktadan aynı anda zıt yönlere yürümeye başlıyor. Ali dakikada 70 m, Veli dakikada 80 m yol alıyor.',
 'İkisi kaç dakika sonra üçüncü kez karşılaşır?',[8,12,16,20,24],v,'Her buluşma: 1200 : (70 + 80) = 8 dk → 3 · 8 = 24')
# 13
a=F(60)/F(3,2);b=F(60)/(1+F(3,2));v=a-b;assert v==16
ekle('Bir havalimanındaki 60 m’lik yürüyen bant 1 m/sn hızla ilerliyor. Deniz’in yürüme hızı 1,5 m/sn’dir. Deniz bandın yanındaki zeminde yürümek yerine bandın üstünde, hareket yönünde yürüyor.',
 'Deniz 60 m’yi kaç saniye daha kısa sürede alır?',[12,16,20,24,36],v,'Zemin: 60 : 1,5 = 40 sn, bant: 60 : 2,5 = 24 sn → 16 sn',senaryo=True)
# 14
fark=F(80,4);v=(F(560,4)+fark)/2;assert v==80 and 4*(v+(140-v))==560 and 4*(v-(140-v))==80
ekle('Aralarında 560 km olan iki araç aynı anda birbirine doğru yola çıkıp 4 saat sonra karşılaşıyor. Karşılaştıklarında hızlı olan, yavaş olandan 80 km fazla yol almıştır.',
 'Hızlı aracın hızı kaç km/sa’tir?',[60,70,75,80,90],v,'v₁ + v₂ = 140, v₁ − v₂ = 80 : 4 = 20 → v₁ = 80')
# 15
hiz=F(180,9);v=hiz*35-180;assert hiz==20 and v==520
ekle('Sabit hızla giden 180 m uzunluğundaki bir tren, demir yolu kenarındaki bir direğin önünden 9 saniyede, bir köprüden ise 35 saniyede tamamen geçiyor.',
 'Köprünün uzunluğu kaç metredir?',[480,520,700,880,2340],v,'Hız: 180 : 9 = 20 m/sn → 20 · 35 = 700 m → 700 − 180 = 520 m')
# 16
dur=[('A',9*60,0),('B',10*60+30,105),('C',11*60+15,165),('D',13*60+15,315)]
h=[F((y[2]-x[2])*60,y[1]-x[1]) for x,y in zip(dur,dur[1:])];assert h==[70,80,75]
v=max(h)
ekle('Bir otobüsün duraklardan geçiş saati ve o ana kadar aldığı yol aşağıdaki tabloda verilmiştir. Otobüs iki durak arasında sabit hızla gitmiş, duraklarda beklememiştir.',
 'Otobüsün en hızlı gittiği bölümdeki hızı kaç km/sa’tir?',[70,75,80,90,105],v,'A–B: 105 : 1,5 = 70, B–C: 60 : 3/4 = 80, C–D: 150 : 2 = 75 → 80',
 tablo(['Durak','Saat','Alınan yol'],[[n,saat(t),f'{y} km'] for n,t,y in dur]),True)
# 17
x=F(F(30,60),F(1,60)-F(1,80))
assert x==120 and x/60*60-20==x/80*60+10
ekle('Bir sürücü gideceği yere 60 km/sa hızla giderse randevusuna 20 dakika geç, 80 km/sa hızla giderse 10 dakika erken varıyor.','Gidilecek yol kaç km’dir?',
 [120,140,150,160,180],x,'Süre oranı 4k : 3k, fark k = 30 dk → 4k = 2 sa → 60 · 2 = 120 km')
# 18
t=2*60+30;v=(8-5)*t;assert v==450 and 8*t-5*t==v
ekle('İki bisikletli dairesel bir pistte aynı noktadan aynı anda aynı yöne 8 m/sn ve 5 m/sn sabit hızlarla yola çıkıyor. Hızlı olan, diğerine ilk kez 2 dakika 30 saniye sonra yetişiyor.',
 'Pistin çevresi kaç metredir?',[150,300,390,450,750],v,'2 dk 30 sn = 150 sn → (8 − 5) · 150 = 450 m')
# 19
kurye=F(30,40)*60;v=F(30)/F(int(kurye)-15,60);assert kurye==45 and v==60
ekle('Bir kurye depodan 40 km/sa hızla 30 km uzaktaki adrese doğru yola çıkıyor. Unutulan bir evrak için 15 dakika sonra aynı yoldan ikinci bir kurye gönderiliyor.',
 'İkinci kuryenin ilkine en geç adreste yetişebilmesi için hızı en az kaç km/sa olmalıdır?',[50,55,60,70,80],v,'İlk kurye: 30 : 40 = 45 dk; ikinciye 30 dk kalır → 30 : 1/2 = 60',senaryo=True)
# 20
v=F(100)/(F(300,75)-F(200,100));assert v==50
ekle('Bir araç 300 km’lik yolun ilk 200 km’sini 100 km/sa hızla gidiyor. Bütün yolda ortalama hızının 75 km/sa olmasını istiyor.',
 'Kalan yolu kaç km/sa hızla gitmelidir?',[30,35,40,45,50],v,'Toplam süre: 300 : 75 = 4 sa; ilk bölüm 2 sa → 100 : 2 = 50')
# 21
v=F(330-2*75)/(4-2-F(1,2));assert v==120
ekle('Zeynep’in 330 km uzaktaki sınav merkezine 4 saatte varması gerekiyor. İlk 2 saatte 75 km/sa hızla gidiyor, sonra 30 dakika mola veriyor.',
 'Tam zamanında varmak için kalan yolu kaç km/sa hızla gitmelidir?',[90,100,105,110,120],v,'Kalan yol: 330 − 150 = 180, kalan süre: 1,5 sa → 180 : 1,5 = 120',senaryo=True)
# 22
v=F(80*120,2*120-80);assert v==60 and F(2*120*v,120+v)==80
ekle('Bir araç A’dan B’ye 120 km/sa hızla gidip hemen aynı yoldan sabit bir hızla geri dönüyor. Gidiş-dönüşte ortalama hızı 80 km/sa oluyor.',
 'Aracın dönüş hızı kaç km/sa’tir?',[40,50,60,70,75],v,'Yol d olsun: 2d : 80 = d : 120 + d : v → 1 : v = 1/60 → v = 60')
# 23
h1=F(30*2,3-2);v=3*h1;assert h1==60 and v==2*(h1+30)==180
ekle('Bir araç A’dan B’ye 3 saatte gidiyor. Dönüşte hızını 30 km/sa artırarak aynı yolu 2 saatte alıyor.','A ile B arası kaç km’dir?',
 [180,195,210,240,270],v,'3v = 2(v + 30) → v = 60 → 3 · 60 = 180')
# 24
xt=F(410-3*70,100);v=11*60-xt*60;assert v==9*60
ekle('Aralarında 410 km olan A ve B kentlerinden iki araç birbirine doğru gidiyor. A’dan çıkan 08.00’de yola koyulup 70 km/sa, B’den çıkan ise daha sonra yola koyulup 100 km/sa hızla gidiyor. İki araç saat 11.00’de karşılaşıyor.',
 'B’den çıkan araç saat kaçta yola koyulmuştur?',[500,510,520,530,540],v,'A’dan çıkan: 3 · 70 = 210 km; kalan 200 km → 200 : 100 = 2 sa → 09.00',
 yol('A','B','70 km/sa','100 km/sa','410 km'),True,saat)
# 25
tek=F(4*(5+3),5-3);v=3*(tek+4);assert tek==16 and v==5*(tek-4)==60
ekle('Bir tekne, akıntı hızı 4 km/sa olan nehirde iki iskele arasını akıntı yönünde 3 saatte, akıntıya karşı 5 saatte alıyor.','İki iskele arası kaç km’dir?',
 [48,54,60,72,80],v,'3(v + 4) = 5(v − 4) → v = 16 → 3 · 20 = 60')
# 26
v=F(30+45,95-70);assert v==3
ekle('Aynı yönde giden iki araçtan arkadakinin hızı 95 km/sa, öndekinin hızı 70 km/sa’tir. Aralarında 30 km vardır.',
 'Kaç saat sonra arkadaki araç, diğerinin 45 km önüne geçer?',[F(6,5),F(9,5),F(5,2),F(3),F(7,2)],v,'Kapatılacak ve açılacak toplam: 30 + 45 = 75 → 75 : 25 = 3 sa',
 yol('arkadaki','öndeki','95 km/sa','70 km/sa','30 km',False))
# 27
hiz=F(440-200,32-20);v=hiz*20-200;assert hiz==20 and v==200 and hiz*32-440==200
ekle('Sabit hızla giden bir tren, 200 m’lik bir köprüyü 20 saniyede, 440 m’lik bir tüneli ise 32 saniyede tamamen geçiyor.',
 'Trenin boyu kaç metredir?',[200,220,240,260,280],v,'12 sn’de 240 m fazla yol → 20 m/sn → 20 · 20 − 200 = 200 m',senaryo=True)
# 28
v1=F(480,70+50);v=F(480+120,70+50);assert v1==4 and v==5 and 480-3*120==120
ekle('Aralarında 480 km olan iki araç aynı anda 70 km/sa ve 50 km/sa hızla birbirine doğru yola çıkıyor ve karşılaştıktan sonra da aynı hızla yollarına devam ediyor.',
 'Yola çıkışlarından kaç saat sonra aralarındaki uzaklık ikinci kez 120 km olur?',[F(3),F(4),F(9,2),F(5),F(6)],v,'İkinci kez: karşılaşıp 120 km uzaklaşmışlardır → (480 + 120) : 120 = 5 sa')
# 29
top=F(600,40);fk=F(600,200);v=(top+fk)/2;assert v==9 and (v+(v-fk))*40==600 and fk*200==600
ekle('600 m’lik dairesel pistte iki bisikletli aynı noktadan aynı anda zıt yönlere hareket edince ilk kez 40 saniyede karşılaşıyor. Aynı noktadan aynı anda aynı yöne hareket edince hızlı olan diğerine ilk kez 200 saniyede yetişiyor. Hızları iki denemede de aynıdır.',
 'Hızlı bisikletlinin hızı kaç m/sn’dir?',[5,6,7,8,9],v,'v₁ + v₂ = 600 : 40 = 15, v₁ − v₂ = 600 : 200 = 3 → v₁ = 9',senaryo=True)
# 30
a=F(450,90);b=F(450,60);t=b+F(450-90*(b-a),90+60)
assert a==5 and b==F(15,2) and t==9 and 450-(90*t-450)==60*(t-b)==90
v=60*(t-b);assert v==90 and 450-(90*t-450)==v
ekle('A ile B arası 450 km’dir. A’dan bir otomobil 90 km/sa hızla, B’den bir minibüs 60 km/sa hızla aynı anda birbirine doğru yola çıkıyor. Her araç karşı kente varır varmaz, hızını değiştirmeden geri dönüyor.',
 'Otomobil ile minibüs ikinci kez karşılaştıklarında A’dan kaç km uzaktadır?',[90,150,180,225,270],v,
 'Minibüs 450 : 60 = 7,5 sa’te A’dan döner; otomobil o an B’den 225 km dönmüş, A’ya 225 km uzaktadır → 225 : 150 = 1,5 sa → 60 · 1,5 = 90 km',senaryo=True)

# ---------- sayfa ----------
assert len(SORU)==30 and len(SENARYO)==10,SENARYO
SAY=Counter(z[4] for z in SORU);print(''.join(z[4] for z in SORU),dict(SAY))
assert all(SAY[h]==6 for h in 'ABCDE'),SAY
KIRLAR=()
s=''.join(('<div style="break-after:column"></div>' if i in KIRLAR else '')+soru(i,*z[:4]) for i,z in enumerate(SORU,1))
tb='<table class="anahtar">'+''.join('<tr>'+''.join(f'<th>{i+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{SORU[i+j][4]}</td>' for j in range(10))+'</tr>' for i in range(0,30,10))+'</table>'
cz=''.join(f'<div class="cozum"><b>{i}.</b> {z[5]}</div>' for i,z in enumerate(SORU,1))
CSS=''':root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--turuncu:#1fa463;--turuncu-z:#edf8f2;--zemin:#fff;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}.sorular{column-rule-color:#c3e4d3}
.anahtar th,.anahtar td{border-color:#8cc4a8}.sik{white-space:nowrap}.soru svg{max-width:100%;height:auto;margin:2px auto 3px}.soru{padding-bottom:6px;margin:0}.soru p{margin:0 0 3px}.soru .no{margin-bottom:3px}.sorular{line-height:1.33}
.tb{margin:4px auto 7px;border-collapse:collapse;font-size:12px}.tb th{background:var(--mz2);color:var(--lacivert);padding:2px 14px;border:1px solid var(--kenar)}.tb td{border:1px solid var(--kenar);padding:2px 14px;text-align:center}'''
ust=f"<span style='color:{KOYU}'>TYT Matematik • Hız ve Hareket Problemleri</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust}">'
 f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
 f'<title>Hız ve Hareket Problemleri – Yeni Nesil Test</title><style>{CSS_TEST}{CSS}</style></head><body>'
 '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Hız ve Hareket Problemleri</h1>'
 '<div class="alt">Yeni Nesil Test&nbsp;• Yol–hız–zaman&nbsp;• Karşılaşma&nbsp;• Yetişme&nbsp;• Ters orantı&nbsp;• Ortalama hız&nbsp;• Dairesel pist&nbsp;• Tren ve akıntı</div></div></div>'
 '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 50 dk</span></div>'
 '<div class="serit">Bu test <b>30 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. Önce <b>Hız ve Hareket Problemleri Konu Özetini</b> gözden geçirmen önerilir.</div>'
 '<div class="bolum">HIZ VE HAREKET PROBLEMLERİ <span class="t">(Sorular 1–30)</span></div>'
 f'<div class="sorular">{s}</div><div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tb}<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cz}</div></body></html>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
