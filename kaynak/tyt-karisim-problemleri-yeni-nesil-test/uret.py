"""TYT Karışım Problemleri yeni nesil test üreticisi (yeşil tema). Kullanım: python3 uret.py  ->  test.html
Her cevap soru koşullarından kesirli hesapla ayrıca bulunur ve şıkla karşılaştırılır."""
import os
from collections import Counter
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-karisim-problemleri-yeni-nesil-test'
KOYU='#0f5c3a'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
ek=lambda a,b,e:f'<span style="white-space:nowrap">{fr(a,b)}{e}</span>'
nw=lambda m:f'<span style="white-space:nowrap">{m}</span>'
y=lambda n:F(n,100)                       # yüzde

def tek(kosul,aday=range(1,20001)):
    c=[x for x in aday if kosul(x)];assert len(c)==1,c[:5];return c[0]
SORU=[];SENARYO=[]
def ekle(metin,v,sik,harf,cozum,senaryo=False,ek_='',yaz=str):
    n=len(SORU)+1
    assert len(sik)==5 and len(set(sik))==5 and list(sik)==sorted(sik),n
    assert v in sik and 'ABCDE'[sik.index(v)]==harf,(n,v,harf)
    SORU.append((metin,ek_,[yaz(s) for s in sik],harf,cozum))
    if senaryo:SENARYO.append(n)
yuzde=lambda s:'%'+f'{float(s):g}'.replace('.',',')
oran=lambda s:f'{F(s).numerator} : {F(s).denominator}'
kesir=lambda s:fr(F(s).numerator,F(s).denominator)

# 1
v=tek(lambda p:p+4*p==100,range(101))
ekle('Bir şerbette su kütlesi, şeker kütlesinin 4 katıdır. Bu şerbetin şeker yüzdesi kaçtır?',v,[10,16,20,25,40],'C','Şeker 1 pay, su 4 pay: 1 : 5 = %20',yaz=yuzde)
# 2
v=tek(lambda T:y(30)*T+F(T,5)+250==T)
ekle(f'Un, şeker ve kakaodan oluşan bir karışımın %30’u şeker, {ek(1,5,"’i")} kakao, kalan 250 gramı undur. Karışımın tamamı kaç gramdır?',v,[500,550,600,650,700],'A','Un oranı %100 − %30 − %20 = %50; 250 · 2 = 500 g')
# 3
v=tek(lambda T:y(65)*T-y(35)*T==120)
ekle('%35’i meyve özü, kalanı su olan bir içecekte su, meyve özünden 120 mL fazladır. İçecek kaç mL’dir?',v,[280,320,360,400,440],'D','%65 − %35 = %30 → 0,30T = 120 → T = 400 mL')
# 4
v=(y(18)+y(45)+0)/3*100
ekle('%18’lik şekerli su, %45’lik şekerli su ve saf sudan eşit kütlelerde alınıp karıştırılıyor. Yeni karışımın şeker yüzdesi kaçtır?',v,[18,21,24,27,30],'B','Her birinden 100 g: (18 + 45 + 0) : 300 = %21',yaz=yuzde)
# 5
v=20*F(3,5)+30*F(1,5)
ekle('Kırmızı : beyaz oranı 3 : 2 olan 20 litre boya ile kırmızı : beyaz oranı 1 : 4 olan 30 litre boya birleştiriliyor. Yeni boyada kaç litre kırmızı boya vardır?',v,[10,12,14,16,18],'E',f'20 · {fr(3,5)} + 30 · {fr(1,5)} = 12 + 6 = 18 litre')
# 6
v=tek(lambda b:200*F(b,2)+300*b==500*y(20)*100,range(101))
ekle('İki tuzlu sudan birincisinin tuz yüzdesi, ikincisinin yarısıdır. Birinciden 200 gram, ikinciden 300 gram alınıp karıştırılınca %20’lik tuzlu su elde ediliyor. İkinci tuzlu suyun tuz yüzdesi kaçtır?',v,[20,22,24,25,30],'D','İkinci %2p, birinci %p: 200p + 600p = 500 · 20 → p = 12,5 → 2p = 25',yaz=yuzde)
# 7
v=tek(lambda u:F(5*u+3*(u+80),8)==285,range(1,1000))
ekle('Bir kahveci iki çeşit çekirdeği kütlece 5 : 3 oranında karıştırıyor. Fazla kullanılan çekirdek ucuz olandır. İki çekirdeğin kilogram fiyatları arasında 80 TL fark vardır. Harmanın kilogramı 285 TL’ye geliyor. Ucuz çekirdeğin kilogramı kaç TL’dir?',v,[245,255,265,275,315],'B','8 kg harman: 5u + 3(u + 80) = 8 · 285 → 8u = 2040 → u = 255',True)
# 8
v=tek(lambda m:m*F(24-14,24)==20*F(24-18,24),range(1,100))
ekle('20 gramlık 18 ayar bir altın parçasıyla 14 ayar bir altın parçasındaki altın dışı metal miktarları eşittir. 14 ayar parça kaç gramdır?',v,[12,14,15,16,18],'A',f'20 · {fr(6,24)} = 5 g; m · {fr(10,24)} = 5 → m = 12')
# 9
v=F(1500*(1+7),200)
ekle('Bir okul kermesinde içecek, 1 ölçü meyve konsantresine 7 ölçü su katılarak hazırlanıyor. 1,5 litre konsantrenin tamamı kullanılırsa 200 mL’lik kaç bardak tamamen doldurulabilir?',v,[48,54,60,66,72],'C','Karışım 1,5 · 8 = 12 L = 12000 mL; 12000 : 200 = 60',True)
# 10
v=tek(lambda p:(40-8)*y(p)+8==40*y(52),range(101))
ekle('40 litrelik alkollü karışımdan 8 litre alınıp yerine 8 litre saf alkol konunca alkol oranı %52 oluyor. Başlangıçtaki alkol yüzdesi kaçtır?',v,[24,28,32,36,40],'E','Son alkol 40 · 0,52 = 20,8 L; eklenmeden önce 32 L’de 12,8 L vardı → 12,8 : 32 = %40',yaz=yuzde)
# 11
v=y(20)/(1+3*y(20))*100
ekle('Tuz oranı %20 olan bir tuzlu suya, içindeki tuzun kütlesinin 3 katı kadar su ekleniyor. Yeni tuz yüzdesi kaçtır?',v,[10,F(25,2),14,15,16],'B','100 g’da 20 g tuz; 60 g su eklenir → 20 : 160 = %12,5',yaz=yuzde)
# 12
v=tek(lambda x:40*y(60)-x*y(60)+x*y(20)==40*y(45),range(41))
ekle('Alkol oranı %60 olan 40 litre karışımdan bir miktar alınıp yerine aynı miktarda %20’lik alkollü su konuyor. Alkol oranı %45 olduğuna göre alınan miktar kaç litredir?',v,[9,10,12,15,18],'D','24 − 0,6x + 0,2x = 18 → 0,4x = 6 → x = 15')
# 13
v=(400*y(15)+40)/(400-40+40)*100
ekle('%15’lik 400 gram tuzlu sudan 40 gram su buharlaştırılıp karışıma 40 gram tuz ekleniyor. Son durumda tuz yüzdesi kaçtır?',v,[25,27,28,30,32],'A','Tuz 60 + 40 = 100 g, toplam yine 400 g → %25',yaz=yuzde)
# 14
kalan=1-F(1,3);v=kalan*y(30)/(kalan+F(1,6))*100
ekle(f'Şeker oranı %30 olan bir şerbetin {ek(1,3,"’ü")} dökülüyor. Sonra dökülen miktarın yarısı kadar su ekleniyor. Son durumda şeker yüzdesi kaçtır?',v,[18,20,24,27,28],'C','Şerbet 60 g olsun: 40 g kalır (12 g şeker), 10 g su eklenir → 12 : 50 = %24',yaz=yuzde)
# 15
b_sut,b_su=F(3),F(9);g=3/(b_sut+b_su);v=(12-3+g*b_sut)/(g*b_su)
ekle('Bir güğümde 12 litre süt, diğerinde 9 litre su vardır. Süt güğümünden 3 litre alınıp su güğümüne dökülüyor ve iyice karıştırılıyor. Sonra bu karışımdan 3 litre alınıp süt güğümüne dökülüyor. İlk güğümde süt : su oranı kaç olur?',v,[F(3),F(7,2),F(11,3),F(4),F(13,3)],'E',f'İkinci güğümde {nw("süt : su = 1 : 3")}. Geri dönen 3 L’de {nw(fr(3,4)+" L süt")}, {nw(fr(9,4)+" L su")} vardır → {nw(fr(39,4)+" : "+fr(9,4)+" = 13 : 3")}',True,yaz=oran)
# 16
v=tek(lambda su:2000*y(15)+(3000-su)*y(60)==5000*y(30),range(3001))
ekle('5 litrelik bir cam suyu deposunda alkol oranı %15 olan 2 litre sıvı vardır. Depo, %60’lık alkol konsantresi ve saf su eklenerek tamamen dolduruluyor. Son karışımın alkol oranı %30 olduğuna göre kaç mL su eklenmiştir?',v,[1000,1200,1500,1800,2000],'A','Eklenen 3 L; gereken alkol 1,5 − 0,3 = 1,2 L → konsantre 1,2 : 0,6 = 2 L, su 1 L = 1000 mL',True)
# 17
v=F(2*600+3*500+5*200,10)*F(400,1000)
ekle('Bir kuruyemişçi fındık, badem ve kuru üzümü kütlece 2 : 3 : 5 oranında karıştırıyor. Kilogramları sırasıyla 600 TL, 500 TL ve 200 TL olduğuna göre bu karışımdan hazırlanan 400 gramlık paket kaç TL’dir?',v,[132,136,142,148,156],'D','10 kg: 1200 + 1500 + 1000 = 3700 TL → kg’ı 370 TL; 0,4 · 370 = 148 TL',True)
# 18
v=(F(1,2)-F(1,3))/(F(3,4)-F(1,2))
ekle('Bakır : çinko oranı birinci alaşımda 3 : 1, ikincisinde 1 : 2’dir. Bakır ve çinkonun eşit olduğu bir alaşım için birinci ve ikinci alaşımdan kütlece hangi oranda alınmalıdır?',v,[F(1,2),F(2,3),F(1),F(3,2),F(2)],'B',f'{fr(3,4)}a + {fr(1,3)}b = {fr(1,2)}(a + b) → {fr("a",4)} = {fr("b",6)} → a : b = 2 : 3',yaz=oran)
# 19
tbl=('<table class="tb"><tr><th>Şişe</th><th>Miktar</th><th>Alkol oranı</th></tr>'
     '<tr><td>K</td><td>4 L</td><td>%50</td></tr><tr><td>L</td><td>6 L</td><td>%20</td></tr><tr><td>M</td><td>15 L</td><td>%10</td></tr></table>')
v=tek(lambda m:4*y(50)+6*y(20)+m*y(10)==(10+m)*y(20),range(16))
ekle('Bir atölyedeki üç şişenin bilgileri tabloda verilmiştir. K ve L şişelerinin tamamı bir kaba boşaltılıyor. Kaptaki alkol oranının %20 olması için M şişesinden kaç litre eklenmelidir?',v,[4,6,8,10,12],'E','Alkol 2 + 1,2 = 3,2 L; 3,2 + 0,1m = 0,2(10 + m) → m = 12',True,tbl)
# 20
v=tek(lambda k:k*y(41)+(100-k)*y(1)==100*y(5),range(101))
ekle('Yağ oranı %5 olan 100 litre süt makineden geçirilerek %41 yağlı krema ile %1 yağlı süte ayrılıyor. Hiç kayıp olmadığına göre kaç litre krema elde edilir?',v,[6,8,10,12,14],'C','0,41k + 0,01(100 − k) = 5 → 0,40k = 4 → k = 10',True)
# 21
c=[(a,b) for a in range(101) for b in range(101) if a+b==52 and a+3*b==128];assert c==[(14,38)];v=c[0][1]
ekle('İki farklı şekerli sudan eşit kütlelerde alınırsa %26’lık, birinciden ve ikinciden kütlece 1 : 3 oranında alınırsa %32’lik karışım elde ediliyor. İkinci şekerli suyun şeker yüzdesi kaçtır?',v,[32,34,36,38,40],'D','a + b = 52 ve a + 3b = 128 → 2b = 76 → b = 38',yaz=yuzde)
# 22
v=(1-y(10))/(1-y(82))*40
ekle('Kütlece %82’si su olan yaş üzüm kurutulunca su oranı %10’a iniyor. Yaş üzümün kilogramı 40 TL olduğuna göre 1 kg kuru üzüm elde etmek için kaç TL’lik yaş üzüm gerekir?',v,[160,200,220,240,280],'B','1 kg kuru üzümde 0,9 kg kuru madde var; yaş üzüm 0,9 : 0,18 = 5 kg → 200 TL',True)
# 23
x=tek(lambda x:40==y(16)*(200+x));v=F(40+x,200+x)*100
ekle('İki kabın her birinde %20’lik 200 gram şekerli su vardır. Birinci kaba bir miktar su eklenince şeker oranı %16 oluyor. İkinci kaba aynı kütlede şeker eklenirse şeker yüzdesi kaç olur?',v,[28,30,32,34,36],'E','40 = 0,16(200 + x) → x = 50; (40 + 50) : 250 = %36',yaz=yuzde)
# 24
v=tek(lambda x:60*y(20)+x==(60+2*x)*y(30),range(1,200))
ekle('%20’lik 60 gram tuzlu suya eşit kütlelerde tuz ve su ekleniyor. Karışım %30’luk olduğuna göre kaç gram tuz eklenmiştir?',v,[15,18,20,24,30],'A','12 + x = 0,30(60 + 2x) → 0,4x = 6 → x = 15')
# 25
v=tek(lambda g:200*y(3)==y(4)*(200-5*g),range(1,40))
ekle('Açıkta bırakılan bir deney havuzunda %3 tuzlu 200 kg su vardır. Havuzdan her gün 5 kg su buharlaşıyor ve havuza hiçbir ekleme yapılmıyor. Kaçıncı günün sonunda tuz oranı %4 olur?',v,[6,8,10,12,15],'C',f'Tuz 6 kg; {nw("6 : 0,04 = 150 kg")} su kalmalı. {nw("(200 − 150) : 5 = 10. gün")}',True)
# 26
pay=F(20,50);v=((1-pay)*y(60)+pay*y(20))*100
ekle('X alaşımının %60’ı bakır, %40’ı çinko; Y alaşımının %20’si bakır, %30’u çinko, %50’si kalaydır. İkisinden yapılan yeni alaşımın %20’si kalay olduğuna göre bakır yüzdesi kaçtır?',v,[40,44,46,48,52],'B','Kalay yalnız Y’den: 50y = 20(x + y) → x : y = 3 : 2. Bakır: (3 · 60 + 2 · 20) : 5 = %44',yaz=yuzde)
# 27
kalan_a=(80-20)*y(60)
v=tek(lambda x:kalan_a+x==(80+x)*y(60),range(1,200))
ekle('Alkol oranı %60 olan 80 litrelik karışımdan 20 litre alınıp yerine su konuyor. Alkol oranını yeniden %60 yapmak için kaç litre saf alkol eklenmelidir?',v,[12,18,20,24,30],'E','Alkol 48 − 12 = 36 L. 36 + x = 0,60(80 + x) → 0,4x = 12 → x = 30')
# 28
m,t=F(4),F(5);assert m*F(1,2)==t*F(2,5);v=(m*F(1,2)+t*F(3,5))/(m+t)
ekle('Bir ressamın mor boyasında kırmızı : mavi = 1 : 1, turuncu boyasında kırmızı : sarı = 3 : 2’dir. Bu iki boya, mavi ve sarı miktarları eşit olacak biçimde karıştırılıyor. Yeni boyanın kaçta kaçı kırmızıdır?',v,[F(9,20),F(1,2),F(6,11),F(5,9),F(3,5)],'D',f'{fr("m",2)} = {fr("2t",5)} → m = 4k, t = 5k. Kırmızı 2k + 3k = 5k; toplam 9k → {fr(5,9)}',True,yaz=kesir)
# 29
v=max(a+b for a in range(13) for b in range(21) if a+b and F(50*a+10*b,a+b)==30)
ekle('Bir atölyede %50’lik 12 litre ve %10’luk 20 litre kolonya vardır. Yalnız bu iki kolonya karıştırılarak %30’luk en çok kaç litre kolonya hazırlanabilir?',v,[24,26,28,30,32],'A','50a + 10b = 30(a + b) → a = b. a en çok 12 → 24 litre',True)
# 30
v=tek(lambda x:F((6000-x)*20+x*70,6000)==F((4000-x)*70+x*20,4000),range(1,4000))
ekle('A kabında %20’lik 6 kg, B kabında %70’lik 4 kg tuzlu su vardır. Her kaptan aynı anda eşit kütlede tuzlu su alınıp diğer kaba aktarılıyor. İki kabın tuz oranı eşitlendiğine göre her kaptan kaç gram alınmıştır?',v,[2000,2200,2400,2600,2800],'C',f'Ortak oran {nw("(6 · 20 + 4 · 70) : 10 = %40")}. A için: {nw("20(6 − x) + 70x = 240")} → {nw("x = 2,4 kg = 2400 g")}')
assert len(SORU)==30 and len(SENARYO)==11,SENARYO
harf=''.join(z[3] for z in SORU);say=Counter(harf)
assert set(say.values())=={6} and not any(h*3 in harf for h in 'ABCDE'),(say,harf)
print(say,harf)

CSS='''
:root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--mavi-a:#1fa463;--turuncu:#1fa463;--turuncu-y:#12704a;--turuncu-z:#edf8f2;
--zemin:#fff;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f;--metin:#14291f;--ikincil:#4b6658}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
.serit{font-size:12px;line-height:17px;margin-bottom:8px}
.sorular{column-rule-color:var(--kenar);font-size:13.2px;line-height:1.45}
.soru{margin:0;padding-bottom:30px}.soru p{margin:0 0 4px}
.siklar{grid-template-columns:repeat(5,1fr);margin-top:7px}.sik{white-space:nowrap}
.tb+.siklar{font-size:12px}
.siklar.sikisik{display:flex;justify-content:space-between;font-size:12.4px}
.tb{margin:5px auto 7px;border-collapse:collapse;font-size:12.5px}
.tb td,.tb th{border:1px solid var(--kenar);padding:2px 14px;text-align:center}
.tb th{background:var(--mz2)}.tb td:first-child{text-align:left}
.frac{font-size:.86em;line-height:1.15}
.anahtar{width:calc(100% - 2px)}.anahtar th,.anahtar td{border-color:#8cbfa6}
.cozumler{font-size:11.6px;line-height:17px}.cozum{margin-bottom:6px}
'''
KIRLAR=()
s=''.join(('<div style="break-after:column"></div>' if i in KIRLAR else '')
  +f'<div class="soru"><span class="no">{i}</span><p>{m}</p>{e}<div class="siklar{" sikisik" if i in (11,16,30) else ""}">'+''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h,o in zip('ABCDE',sik))+'</div></div>'
  for i,(m,e,sik,_,_) in enumerate(SORU,1))
tb='<table class="anahtar">'+''.join('<tr>'+''.join(f'<th>{i+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{SORU[i+j][3]}</td>' for j in range(10))+'</tr>' for i in (0,10,20))+'</table>'
cz=''.join(f'<div class="cozum"><b>{i}.</b> {z[4]}</div>' for i,z in enumerate(SORU,1))
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Karışım Problemleri</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Karışım Problemleri – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
   '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Karışım Problemleri</h1>'
   '<div class="alt">Yüzde ve oran&nbsp;• Birleştirme&nbsp;• Ekleme ve eksiltme&nbsp;• Alıp&nbsp;yerine&nbsp;koyma&nbsp;• Fiyat ve alaşım</div></div></div>'
   '<div class="bilgi"><span>Adı Soyadı:</span><span>Sınıf:</span><span>No:</span><span>Süre: 50 dk</span></div>'
   '<div class="serit">Bu test <b>30 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. Önce <b>Karışım Problemleri Konu Özetini</b> gözden geçirmen önerilir.</div>'
   '<div class="bolum">KARIŞIM PROBLEMLERİ <span class="t">(Sorular 1–30)</span></div>'
   f'<div class="sorular">{s}</div><div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tb}<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cz}</div></body></html>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
