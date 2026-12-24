"""TYT Sayı ve Kesir Problemleri yeni nesil test üreticisi (yeşil tema). Kullanım: python3 uret.py  ->  test.html
Her cevap koşullar tek tek denenerek bulunur (tek çözüm), beş şık sınanır."""
import os
from collections import Counter
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-sayi-ve-kesir-problemleri-yeni-nesil-test'
KOYU='#0f5c3a'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
ek=lambda a,b,e:f'<span style="white-space:nowrap">{fr(a,b)}{e}</span>'

def tek(kosul,ust=20000):
    c=[x for x in range(1,ust) if kosul(x)];assert len(c)==1,c[:5];return c[0]
SORU=[];SENARYO=[]
def ekle(metin,v,sik,harf,cozum,senaryo=False,ek_='',birim=''):
    n=len(SORU)+1
    assert len(sik)==5 and sik==sorted(set(sik)),n
    assert v in sik and 'ABCDE'[sik.index(v)]==harf,(n,v,harf)
    SORU.append((metin,ek_,[f'{s}{birim}' for s in sik],harf,cozum))
    if senaryo:SENARYO.append(n)

# 1
v=7*tek(lambda x:F(x,7)==6)
ekle('Deniz, bir sayıyı 7 ile çarpacağı yerde yanlışlıkla 7’ye bölüyor ve 6 buluyor. Doğru işlemin sonucu kaçtır?',v,[252,273,294,315,336],'C','x : 7 = 6 → x = 42; doğru sonuç 42 · 7 = 294')
# 2
v=tek(lambda x:F(x+3,2)+F(x-2,3)==10)
ekle('Bir sayının 3 fazlasının yarısı ile 2 eksiğinin üçte birinin toplamı 10’dur. Bu sayı kaçtır?',v,[3,5,7,9,11],'E','3(x + 3) + 2(x − 2) = 60 → 5x = 55 → x = 11')
# 3
v=tek(lambda n:n%8==0 and F(5,8)*n-F(3,8)*n==8)
ekle(f'Bir sınıftaki öğrencilerin {ek(3,8,"’i")} gözlüklüdür. Gözlüksüz öğrenciler gözlüklülerden 8 fazladır. Sınıf mevcudu kaçtır?',v,[24,32,40,48,56],'B','Mevcut 8x: 5x − 3x = 8 → x = 4 → 32')
# 4
v=tek(lambda x:F(2,3)*F(3,4)*x-F(x,5)==18)
ekle(f'Bir sayının {ek(2,3,"’ünün")} {ek(3,4,"’ü")} ile aynı sayının {ek(1,5,"’i")} arasındaki fark 18’dir. Bu sayı kaçtır?',v,[45,60,75,90,105],'B',f'x/2 − x/5 = 18 → 3x/10 = 18 → x = 60')
# 5
a=tek(lambda a:a+(a+4)==46);v=sum(range(a,a+5))
ekle('Ardışık beş tam sayının en küçüğü ile en büyüğünün toplamı 46’dır. Bu beş sayının toplamı kaçtır?',v,[105,110,115,120,125],'C','x + (x + 4) = 46 → x = 21; toplam 21 + … + 25 = 115')
# 6
v=tek(lambda k:3*(k+9)+5*k==171)
ekle('Bir defter, bir kalemden 9 TL pahalıdır. 3 defter ile 5 kaleme toplam 171 TL ödeniyor. Bir kalem kaç TL’dir?',v,[12,14,16,18,20],'D','3(k + 9) + 5k = 171 → 8k = 144 → k = 18')
# 7
v=tek(lambda u:u<=74 and (74-u)+9==(u-9)+4,75)
ekle('İki raflı bir kitaplıkta toplam 74 kitap vardır. Üst raftan alt rafa 9 kitap taşınınca alt raftaki kitaplar, üst raftakilerden 4 fazla oluyor. Başlangıçta üst rafta kaç kitap vardır?',v,[42,44,46,48,50],'B','Son durumda üst y, alt y + 4: 2y + 4 = 74 → y = 35; başta 35 + 9 = 44')
# 8
v=tek(lambda L:L-F(L,6)-F(2*L,5)==260)
ekle(f'Bir iskele direğinin {ek(1,6,"’sı")} kuma gömülü, {ek(2,5,"’i")} suyun içindedir. Direğin su üstünde kalan bölümü 260 cm olduğuna göre direğin tamamı kaç cm’dir?',v,[420,480,540,600,660],'D','Boy 30x: 30x − 5x − 12x = 13x = 260 → x = 20 → 600 cm',True)
# 9
x=tek(lambda x:F(x+5,x+7+5)==F(2,3));v=x+(x+7)
ekle(f'Paydası payından 7 büyük olan bir kesrin payına ve paydasına 5 eklenince kesrin değeri {fr(2,3)} oluyor. İlk kesrin payı ile paydasının toplamı kaçtır?',v,[25,27,29,31,33],'A',f'Pay x, payda x + 7: 3(x + 5) = 2(x + 12) → x = 9 → 9 + 16 = 25')
# 10
t=tek(lambda t:90*t+60*3*t==8100);v=4*t
ekle('Bir tiyatroda tam bilet 90 TL, öğrenci bileti 60 TL’dir. Bir oyunda satılan öğrenci bileti sayısı, tam bilet sayısının 3 katıdır ve toplam 8100 TL gelir elde ediliyor. Kaç bilet satılmıştır?',v,[80,90,100,110,120],'E','Tam x, öğrenci 3x: 90x + 180x = 8100 → x = 30 → 4x = 120',True)
# 11
a=tek(lambda a:a%2==0 and a+6==2*a-8);v=4*a+12
ekle('Ardışık dört çift sayının en büyüğü, en küçüğünün 2 katından 8 eksiktir. Bu dört sayının toplamı kaçtır?',v,[52,56,60,64,68],'E','x + 6 = 2x − 8 → x = 14; 14 + 16 + 18 + 20 = 68')
# 12
v=tek(lambda T:F(3,7)*T-F(5,8)*F(4,7)*T==12)
ekle(f'Bir fırında ekmeklerin {ek(3,7,"’si")} sabah, kalanın {ek(5,8,"’i")} öğleden sonra satılıyor. Öğleden sonra satılan ekmek, sabah satılandan 12 tane az olduğuna göre başlangıçta kaç ekmek vardır?',v,[112,140,168,196,224],'C','Ekmek 14x: sabah 6x, öğleden sonra 5x → x = 12 → 168')
# 13
n=tek(lambda n:n>2 and 60*n==75*(n-2));v=60*n
ekle('Bir grup arkadaş, bir hediyenin parasını eşit olarak paylaşacaktır. Kişi başına 60 TL düşecekken 2 kişi vazgeçiyor ve kalanların her biri 15 TL fazla ödüyor. Hediye kaç TL’dir?',v,[540,600,660,720,780],'B','60n = 75(n − 2) → n = 10 → 600 TL',True)
# 14
c=tek(lambda c:c-18>0 and c+6==3*((c-12)-6),500);v=c
ekle('Can, Efe’ye 6 kart verirse kart sayıları eşit oluyor. Efe, Can’a 6 kart verirse Can’ın kart sayısı Efe’ninkinin 3 katı oluyor. Can’ın kaç kartı vardır?',v,[18,21,24,27,30],'E','Efe x, Can x + 12: x + 18 = 3(x − 6) → x = 18 → Can 30')
# 15
v=tek(lambda V:F(5,6)*V*F(3,5)==150)
ekle(f'Bir deponun {ek(5,6,"’sı")} su ile doludur. Depodaki suyun {ek(2,5,"’i")} kullanılınca depoda 150 litre su kalıyor. Depo kaç litre su alır?',v,[300,330,360,390,420],'A',f'Depo 6x: su 5x, kalan 3x = 150 → x = 50 → 300 L')
# 16
v=tek(lambda n:n%12==0 and n//2+n//3+n//4==65)
ekle('Bir kampta her 2 kişiye bir fener, her 3 kişiye bir su bidonu, her 4 kişiye bir ocak veriliyor. Gruplar tam oluşuyor ve toplam 65 eşya dağıtılıyor. Kampta kaç kişi vardır?',v,[48,54,60,66,72],'C','Kişi 12x: 6x + 4x + 3x = 65 → x = 5 → 12 · 5 = 60',True)
# 17
a=tek(lambda a:a%7==0 and (a+7)+(a+14)==3*a+7);v=3*a+21
ekle('7’nin katı olan ardışık üç pozitif tam sayıdan büyük ikisinin toplamı, en küçüğünün 3 katından 7 fazladır. Bu üç sayının toplamı kaçtır?',v,[42,63,84,105,126],'B','2x + 21 = 3x + 7 → x = 14; 14 + 21 + 28 = 63')
# 18
k=tek(lambda k:k+(k+8)+2*(k+8)==120);v=2*(k+8)
ekle('120 bilye üç kardeş arasında paylaştırılıyor. Ortanca kardeş küçük kardeşten 8 fazla, büyük kardeş ise ortanca kardeşin 2 katı bilye alıyor. Büyük kardeş kaç bilye alıyor?',v,[40,48,56,64,72],'D','x + (x + 8) + 2(x + 8) = 120 → x = 24 → büyük 64')
# 19
def satis(n):
    for _ in range(3):
        if n%2:return -1
        n=n//2-2
    return n
v=tek(lambda n:satis(n)==3)
assert F(v,2)-2==24 and F(v,4)-3==10 and F(v,8)-F(7,2)==3
ekle('Bir satıcıya gelen her müşteri, o anda bulunan yumurtaların yarısından 2 fazlasını alıyor. Üçüncü müşteriden sonra satıcıda 3 yumurta kalıyor. Başlangıçta kaç yumurta vardır?',v,[44,48,52,56,60],'C',f'Başta x yumurta. Kalan sırayla {fr("x",2)} − 2, {fr("x",4)} − 3, {fr("x",8)} − {fr(7,2)}; {fr("x",8)} − {fr(7,2)} = 3 → x = 52',True)
# 20
v=tek(lambda L:F(L,3)+F(L,4)==70)
ekle(f'Boyları eşit iki ipten birinin {ek(2,3,"’ü")}, diğerinin {ek(3,4,"’ü")} kullanılıyor. Artan iki parçanın uzunlukları toplamı 70 cm olduğuna göre iplerden birinin ilk boyu kaç cm’dir?',v,[72,84,96,108,120],'E',f'Boy 12x: artan 4x + 3x = 70 → x = 10 → 120 cm')
# 21
b=tek(lambda b:250+F(b,2)==F(5,8)*(250+b));v=250+b
ekle(f'Boş ağırlığı 250 gram olan bir kavanoz bal ile doludur. Balın yarısı yenince kavanozun toplam ağırlığı, dolu hâlinin {ek(5,8,"’i")} oluyor. Kavanozun dolu hâli kaç gramdır?',v,[750,800,900,1000,1200],'D',f'Bal b: 250 + b/2 = {fr(5,8)}(250 + b) → b = 750 → 1000 g',True)
# 22
y=tek(lambda y:30-2*y>=0 and 5*(30-2*y)-2*y==90,16);v=30-2*y
ekle('30 soruluk bir yarışmada her doğru cevap 5 puan kazandırıyor, her yanlış cevap 2 puan kaybettiriyor, boş bırakılan soru puanı değiştirmiyor. Yanlış sayısı boş sayısına eşit olan Ada 90 puan alıyor. Ada kaç soruyu doğru cevaplamıştır?',v,[20,21,22,23,24],'A','Yanlış = boş = x: 5(30 − 2x) − 2x = 90 → x = 5 → doğru 20',True)
# 23
a=tek(lambda a:4*a+16==80);v=a+8
ekle('Her satırında bir haftanın yazıldığı aylık takvimde yan yana günler 1, alt alta günler 7 fark eder. 2 satır ve 2 sütundan oluşan kare biçimindeki dört günün tarihleri toplamı 80’dir. Bu dört tarihin en büyüğü kaçtır?',v,[17,18,23,24,25],'D','x, x + 1, x + 7, x + 8: 4x + 16 = 80 → x = 16 → 24')
# 24
e=96//3;A_,B_,C_=e+5,e+8-5,e-8;assert A_+B_+C_==96 and A_-5==B_+5-8==C_+8;v=B_
ekle('A, B ve C kutularında toplam 96 kalem vardır. A’dan B’ye 5 kalem, sonra B’den C’ye 8 kalem aktarılınca üç kutudaki kalem sayıları eşit oluyor. Başlangıçta B kutusunda kaç kalem vardır?',v,[29,32,35,37,40],'C','Son durumda her kutuda 32; B: x + 5 − 8 = 32 → x = 35')
# 25
M=tek(lambda M:F(M,4)-F(M,8)==6000,50000);v=int(M*(1-F(3,10)-F(1,4)-F(1,8)))
tbl=('<table class="tb"><tr><th>Harcama</th><th>Gelirdeki payı</th></tr>'+''.join(f'<tr><td>{a}</td><td>{fr(*b)}</td></tr>' for a,b in(('Kira',(3,10)),('Mutfak',(1,4)),('Faturalar',(1,8))))+'</table>')
assert M==48000 and v==15600
ekle('Bir ailenin aylık gelirinden yaptığı harcamaların payları tabloda verilmiştir. Gelirin geri kalanı biriktiriliyor. Mutfak harcaması faturalardan 6000 TL fazla olduğuna göre bir ayda kaç TL biriktiriliyor?',v,[15600,16200,16800,17400,18000],'A','Gelir 40x: mutfak − fatura = 5x = 6000 → x = 1200; birikim 13x = 15600',True,tbl)
# 26
k=tek(lambda k:k%2==0 and 8*k+20==10*(k//2)+8*(k//2));v=8*k+20
ekle('Bir pastanede kurabiyeler kutulara 8’er konunca 20 kurabiye artıyor. Kutuların yarısına 10’ar, diğer yarısına 8’er kurabiye konunca hiç kurabiye artmıyor ve kutuların tamamı belirtilen sayıda kurabiyeyle doluyor. Kaç kurabiye vardır?',v,[180,200,220,240,260],'A','Kutu 2x: 16x + 20 = 10x + 8x → x = 10 → 180')
# 27
a=tek(lambda a:a<130 and F(3,4)*a*F(1,3)==F(2,5)*(130-a),130);v=130-a
ekle(f'Hacimleri toplamı 130 litre olan A ve B kaplarından B boş, A ise {ek(3,4,"’ü")} doludur. A’daki suyun {ek(1,3,"’ü")} B’ye boşaltılınca B kabının {ek(2,5,"’i")} doluyor. B kabının hacmi kaç litredir?',v,[40,50,60,70,80],'B',f'A = a, B = b: a/4 = 2b/5 → a = 8x, b = 5x → 13x = 130 → b = 50')
# 28
x=tek(lambda x:5*x+10*2*x+20*(x+3)==420);v=x+2*x+(x+3)
ekle('Bir kasada yalnız 5, 10 ve 20 TL’lik banknotlar vardır. 10 TL’liklerin sayısı 5 TL’liklerin 2 katı, 20 TL’liklerin sayısı ise 5 TL’liklerden 3 fazladır. Kasada toplam 420 TL olduğuna göre kaç banknot vardır?',v,[23,26,29,32,35],'E','5x + 20x + 20(x + 3) = 420 → x = 8 → 8 + 16 + 11 = 35',True)
# 29
def son(a):
    b=1200-a;a2=F(3,4)*a;b2=b+F(a,4);return (a2+b2/3,b2*F(2,3))
v=tek(lambda a:son(a)==(600,600),1201)
ekle(f'Ayşe, parasının {ek(1,4,"’ünü")} Bora’ya veriyor. Sonra Bora, elindeki paranın {ek(1,3,"’ünü")} Ayşe’ye veriyor. Son durumda ikisinin de 600 TL’si olduğuna göre Ayşe’nin başta kaç TL’si vardır?',v,[400,450,500,600,800],'A',f'Bora’nın {fr(2,3)}’ü 600 → 900; o an Ayşe’de 300 = {fr(3,4)}’ü → 400 TL',True)
# 30
def kurs(a):
    oynamayan_e=5*a-2*a+3
    if oynamayan_e%3:return None
    e=oynamayan_e//3*4
    return 5*a+e if 2*a+e//4==19 else None
a=tek(lambda a:kurs(a) is not None);v=kurs(a)
ekle(f'Bir kursta kızların {ek(2,5,"’i")} ile erkeklerin {ek(1,4,"’ü")} satranç oynuyor ve satranç oynayanlar 19 kişidir. Satranç oynamayan erkekler, oynamayan kızlardan 3 fazladır. Kursta kaç kişi vardır?',v,[46,50,54,58,62],'D','Kız 5x: oynamayan kız 3x, erkek 3x + 3 → erkek 4x + 4; 2x + (x + 1) = 19 → x = 6 → 30 + 28 = 58',True)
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
.tb{margin:5px auto 7px;border-collapse:collapse;font-size:12.5px}
.tb td,.tb th{border:1px solid var(--kenar);padding:2px 14px;text-align:center}
.tb th{background:var(--mz2)}.tb td:first-child{text-align:left}
.frac{font-size:.86em;line-height:1.15}
.anahtar{width:calc(100% - 2px)}.anahtar th,.anahtar td{border-color:#8cbfa6}
.cozumler{font-size:11.6px;line-height:17px}.cozum{margin-bottom:6px}
'''
KIRLAR=()
s=''.join(('<div style="break-after:column"></div>' if i in KIRLAR else '')
  +f'<div class="soru"><span class="no">{i}</span><p>{m}</p>{e}<div class="siklar">'+''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h,o in zip('ABCDE',sik))+'</div></div>'
  for i,(m,e,sik,_,_) in enumerate(SORU,1))
tb='<table class="anahtar">'+''.join('<tr>'+''.join(f'<th>{i+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{SORU[i+j][3]}</td>' for j in range(10))+'</tr>' for i in (0,10,20))+'</table>'
cz=''.join(f'<div class="cozum"><b>{i}.</b> {z[4]}</div>' for i,z in enumerate(SORU,1))
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Sayı ve Kesir Problemleri</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Sayı ve Kesir Problemleri – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
   '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Sayı ve Kesir Problemleri</h1>'
   '<div class="alt">Denklem kurma&nbsp;• Ardışık sayılar&nbsp;• Paylaştırma&nbsp;• Adet ve değer&nbsp;• Alıp verme&nbsp;• Kesir problemleri</div></div></div>'
   '<div class="bilgi"><span>Adı Soyadı:</span><span>Sınıf:</span><span>No:</span><span>Süre: 50 dk</span></div>'
   '<div class="serit">Bu test <b>30 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. Önce <b>Sayı ve Kesir Problemleri Konu Özetini</b> gözden geçirmen önerilir.</div>'
   '<div class="bolum">SAYI VE KESİR PROBLEMLERİ <span class="t">(Sorular 1–30)</span></div>'
   f'<div class="sorular">{s}</div><div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tb}<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cz}</div></body></html>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
