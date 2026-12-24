"""TYT Yüzde, Kâr ve Zarar Problemleri yeni nesil test (yeşil tema, 30 soru + çözüm). Kullanım: python3 uret.py  ->  test.html
Her cevap soru verisinden Fraction ile hesaplanır ve şıkla karşılaştırılır."""
import os,re
from collections import Counter
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-yuzde-kar-ve-zarar-problemleri-yeni-nesil-test'
KOYU='#0f5c3a'
def y(a):return F(str(a))/100                    # yüzde a
def sayi(s):return F(s.replace('%','').replace(' TL','').replace(' ','').replace(',','.'))
def bicim(v):
    if v>=10000:return f'{int(v):,}'.replace(',',' ')
    return str(int(v)) if v==int(v) else str(float(v)).replace('.',',')

SORU=[];SENARYO=[]
def ekle(soru,sik,dogru,cozum,v,senaryo=False,ek=''):
    n=len(SORU)+1
    assert len(sik)==5 and len(set(sik))==5,n
    if isinstance(v,str):                        # sözel şık
        d=[h for h,o in zip('ABCDE',sik) if o==v]
    else:
        ds=[sayi(o) for o in sik];assert ds==sorted(ds),(n,'sıralı değil')
        d=[h for h,o in zip('ABCDE',ds) if o==v]
        assert bicim(v) in cozum,(n,'çözümde cevap yok',bicim(v))
    assert d==[dogru],(n,d,dogru,v)
    SORU.append((soru,sik,dogru,cozum,ek))
    if senaryo:SENARYO.append(n)
def tablo(bas_,satirlar):
    return ('<table class="tb"><tr>'+''.join(f'<th>{h}</th>' for h in bas_)+'</tr>'
            +''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in satirlar)+'</table>')
def yuzdeler(*a):return [f'%{x}' for x in a]
def tl(*a):return [f'{x} TL' for x in a]

# 1
ekle('240 sayısının %15’i ile 80 sayısının %40’ının toplamı kaçtır?',
 ['60','68','72','76','84'],'B','36 + 32 = 68',240*y(15)+80*y(40))
# 2
x=140*y(25)/y(35);assert x*y(35)==140*y(25)
ekle('Bir sayının %35’i, 140 sayısının %25’ine eşittir. Bu sayı kaçtır?',
 ['49','80','90','100','140'],'D','140 · 0,25 = 35 ve x · 0,35 = 35 → x = 100',x)
# 3
ekle('Bir kitaplıktaki 180 kitabın 81’i romandır. Roman olmayan kitaplar, tüm kitapların yüzde kaçıdır?',
 yuzdeler(40,45,55,65,81),'C','180 − 81 = 99 → 99 / 180 · 100 = 55',F(180-81,180)*100)
# 4
ilk=F(54)/y(12);assert ilk*(1+y(12))-ilk==54
ekle('Bir kulaklığın fiyatına %12 zam yapılınca fiyatı 54 TL artıyor. Kulaklığın zamlı fiyatı kaç TL’dir?',
 tl(396,450,462,486,504),'E','0,12x = 54 → x = 450 → 450 + 54 = 504',ilk+54)
# 5
ekle('Derya’nın telefonunda %80 şarj vardır. Derya’nın izlediği video, telefondaki mevcut şarjın %35’ini harcıyor. Video bitince telefonda yüzde kaç şarj kalır?',
 yuzdeler(52,55,59,65,72),'A','80 · 0,65 = 52',80*(1-y(35)),True)
# 6
ekle('Bir koşucu aynı parkuru eskiden 40 dakikada, şimdi 34 dakikada koşuyor. Koşu süresi yüzde kaç kısalmıştır?',
 yuzdeler(6,12,15,18,20),'C','Fark 6, ilk değer 40 → 6 / 40 · 100 = 15',F(40-34,40)*100)
# 7
ekle('Bir kırtasiyeci tanesini 16 TL’ye aldığı defterlerin 3 tanesini 60 TL’ye satıyor. Kâr yüzde kaçtır?',
 yuzdeler(20,25,30,40,60),'B','Bir defter 20 TL’ye satılır: 4 / 16 · 100 = 25',(F(60,3)-16)/16*100)
# 8
top=180+140;assert top>=300
ekle('Bir mağazada 300 TL ve üzeri alışverişlerde toplam tutara %10 indirim yapılıyor. Elif 180 TL’lik bir gömlek ile 140 TL’lik bir şapkayı birlikte alırsa kasada kaç TL öder?',
 tl(270,280,288,300,320),'C','320 ≥ 300 → 320 · 0,90 = 288',top*(1-y(10)),True)
# 9
al=F(84)/y(30);assert al*(1+y(30))-al==84
ekle('Bir satıcı bir vazoyu %30 kârla satınca 84 TL kâr ediyor. Vazonun satış fiyatı kaç TL’dir?',
 tl(280,336,350,364,392),'D','Alış: 84 / 0,30 = 280 → satış: 280 + 84 = 364',al+84)
# 10
al=F(450)/(1-y(10));assert al*(1-y(10))==450
ekle('Bir bavul 450 TL’ye satılırsa %10 zarar ediliyor. %20 kâr edilmesi için bavul kaç TL’ye satılmalıdır?',
 tl(540,560,585,600,630),'D','Alış: 450 / 0,90 = 500 → 500 · 1,20 = 600',al*(1+y(20)))
# 11
siz=F(36)/y(10);assert siz*(1+y(10))-siz==36
ekle('KDV oranı %10 olsun. Bir lokanta fişindeki KDV tutarı 36 TL ise KDV dahil hesap kaç TL’dir?',
 tl(396,400,420,432,450),'A','KDV’siz tutar: 36 / 0,10 = 360 → 360 + 36 = 396',siz+36)
# 12
f=[800*(1-y(25)),850*(1-y(20))*(1-y(10)),760*(1-y(20))];assert f==[600,612,608]
ekle('Aynı model bir montun üç mağazadaki fiyatı ve kampanyası tabloda verilmiştir. En pahalıya gelen mağaza ile en ucuza gelen mağaza arasında kaç TL fark vardır?',
 tl(8,12,15,18,20),'B','K: 600, L: 850 · 0,80 · 0,90 = 612, M: 608 → 612 − 600 = 12',max(f)-min(f),True,
 ek=tablo(['Mağaza','Etiket','Kampanya'],[['K','800 TL','%25 indirim'],['L','850 TL','%20 indirim, kasada ayrıca %10'],['M','760 TL','%20 indirim']]))
# 13
a=(1+y(10))**2;assert a==F(121,100)
ekle('Bir karenin çevresi %10 artırılırsa alanı yüzde kaç artar?',
 yuzdeler(10,11,20,21,40),'D','Kenar da %10 artar: 1,10 · 1,10 = 1,21 → %21 artar',(a-1)*100)
# 14
a=(1+y(25))*(1-y(12))
ekle('Bir tiyatroda bilet fiyatı %25 artırılınca satılan bilet sayısı %12 azalıyor. Bilet satışından elde edilen toplam gelir nasıl değişir?',
 ['%7 artar','%10 artar','%12 artar','%13 artar','%15 artar'],'B','1,25 · 0,88 = 1,10 → %10 artar',f'%{bicim((a-1)*100)} artar')
# 15
ekle('Peşin fiyatı 2400 TL olan bir bisiklet, taksitle alınırsa toplamda peşin fiyatının %15 fazlasına geliyor. Arda bisikleti 6 eşit taksitle alırsa bir taksit kaç TL olur?',
 tl(400,415,435,440,460),'E','2400 · 1,15 = 2760 → 2760 / 6 = 460',2400*(1+y(15))/6,True)
# 16
s=F(8);al=s*(1-y('37.5'));assert al==5
ekle('Bir esnaf bir malı, kârı satış fiyatının %37,5’i olacak biçimde satıyor. Bu esnafın kârı alış fiyatının yüzde kaçıdır?',
 yuzdeler('27,5','37,5','45','60','62,5'),'D','Satış 8x ise kâr 3x, alış 5x → 3x / 5x = %60',(s-al)/al*100)
# 17
bedel=F(90000)/(y(2)+y(3));assert bedel*y(2)+bedel*y(3)==90000
ekle('Bir emlakçı, sattığı evin satış bedeli üzerinden satıcıdan %2, alıcıdan %3 komisyon alıyor. Emlakçı bu satıştan toplam 90 000 TL komisyon aldığına göre satıcı kendi %2 komisyonunu ödedikten sonra kendisine kaç TL kalır?',
 tl('1 710 000','1 746 000','1 764 000','1 782 000','1 854 000'),'C','0,05x = 90 000 → x = 1 800 000 → 1 800 000 · 0,98 = 1 764 000',bedel*(1-y(2)),True)
# 18
saglam=int(200*(1-y(10)));assert saglam==180
mal=200*20;sat=120*30+(saglam-120)*15
ekle('Bir züccaciyeci tanesi 20 TL’den 200 bardak alıyor. Bardakların %10’u kırık çıkıyor. Sağlam bardakların 120 tanesini 30 TL’den, kalanların tanesini 15 TL’den satan züccaciyeci yüzde kaç kâr eder?',
 yuzdeler('10','12,5','15','18,75','25'),'B','Maliyet 4000, satış 120 · 30 + 60 · 15 = 4500 → 500 / 4000 = %12,5',F(sat-mal,mal)*100,True)
# 19
e=F(90+30)/(y(40)-y(20));al=e*(1-y(20))-90;assert al-e*(1-y(40))==30
ekle('Bir koltuk etiket fiyatından %20 indirimle satılırsa 90 TL kâr, %40 indirimle satılırsa 30 TL zarar ediliyor. Koltuğun alış fiyatı kaç TL’dir?',
 tl(330,360,390,420,450),'C','İki satış farkı: 0,20e = 120 → e = 600; alış: 480 − 90 = 390',al)
# 20
v=y(60)*(1-y(25))+y(40)*(1-y(40))
ekle('Bir kurstaki öğrencilerin %60’ı kız, kalanı erkektir. Kızların %25’i, erkeklerin %40’ı servis kullanıyor. Kurstaki öğrencilerin yüzde kaçı servis <u>kullanmıyor</u>?',
 yuzdeler(31,35,65,69,72),'D','100 kişide 60 · 0,75 + 40 · 0,60 = 45 + 24 = 69',v*100)
# 21
ilk_=100-30-25-10-15;son=ilk_-30*y(20);assert (ilk_,son)==(20,14)
ekle('Ece’nin aylık gelirinin dağılımı tabloda verilmiştir. Gelir değişmeden kira %20 zamlanıyor; mutfak, ulaşım ve diğer harcamaların tutarı aynı kalıyor. Ece’nin <u>birikimi</u> yüzde kaç azalır?',
 yuzdeler(6,14,20,25,30),'E','Gelir 100x: kira 30x → 36x, birikim 20x → 14x; 6x / 20x = %30',(ilk_-son)/ilk_*100,True,
 ek=tablo(['Kira','Mutfak','Ulaşım','Diğer','Birikim'],[['%30','%25','%10','%15','Kalan']]))
# 22
a=(1044-900*(1+y(10)))/(y(20)-y(10));assert a*(1+y(20))+(900-a)*(1+y(10))==1044
ekle('Bir satıcı iki ürünü toplam 900 TL’ye alıyor. Birini %20, diğerini %10 kârla satıyor ve eline toplam 1044 TL geçiyor. %20 kârla sattığı ürünün alış fiyatı kaç TL’dir?',
 tl(360,450,480,540,600),'D','1,20x + 1,10(900 − x) = 1044 → 0,10x = 54 → x = 540',a)
# 23
ikinci=3*(60+60*(1-y(50)));ucal=(6-6//3)*60;assert (ikinci,ucal)==(270,240)
ekle('Tanesi 60 TL olan bir şampuan için A marketinde “her iki üründen ikincisi %50 indirimli”, B marketinde “3 al 2 öde” kampanyası vardır. 6 şampuan alacak olan Mert, B marketini seçerse A marketine göre kaç TL az öder?',
 tl(30,45,60,75,90),'A','A: 3 · (60 + 30) = 270, B: 4 · 60 = 240 → 270 − 240 = 30',ikinci-ucal,True)
# 24
m=(1+y(20))/(1+y(60))
ekle('Kahvenin kilogram fiyatı %60 artıyor. Kahveye ayırdığı parayı yalnızca %20 artırabilen Selin, aldığı kahve miktarını yüzde kaç azaltmalıdır?',
 yuzdeler(20,25,30,40,50),'B','Miktar = para / fiyat: 1,20 / 1,60 = 0,75 → %25 azalmalı',(1-m)*100)
# 25
s=(340*(1+y(25))+17)/(1-y(15));assert s*(1-y(15))-17-340==340*y(25)
ekle('İnternetten satış yapan Kaan, bir çantayı 340 TL’ye alıyor. Her satışta satış fiyatının %15’i site komisyonu olarak kesiliyor, ayrıca 17 TL kargo ücretini Kaan ödüyor. Kaan’ın alış fiyatı üzerinden %25 kâr etmesi için çantanın satış fiyatı kaç TL olmalıdır?',
 tl(442,489,505,510,520),'E','Kaan’a kalmalı: 340 · 1,25 = 425 → 0,85s − 17 = 425 → s = 520',s,True)
# 26
ekle('Bir satıcı kalemlerin satış fiyatını alış fiyatının %50 fazlası olarak belirliyor ve “4 kalem alana 1 kalem hediye” kampanyası yapıyor. Kampanyadan yararlanarak 5 kalem alan bir müşteriden satıcı yüzde kaç kâr eder?',
 yuzdeler(20,25,30,40,50),'A','Alış tanesi 100x: maliyet 500x, gelir 4 · 150x = 600x → %20',F(4*150-500,500)*100)
# 27
e_=F(80,500);yn=F(72,400)
ekle('500 gramı 80 TL’ye satılan bir peynirin yeni paketi 400 gramdır ve 72 TL’ye satılmaktadır. Peynirin kilogram fiyatı yüzde kaç artmıştır?',
 yuzdeler('8','10','12,5','20','25'),'C','Kilosu 160 TL → 180 TL; 20 / 160 = %12,5',(yn-e_)/e_*100,True)
# 28
v=(1-1/(1+y(25)))*100;assert 125*(1-v/100)==100
ekle('Bir mağaza ürünlerini alış fiyatının %25 fazlasıyla etiketliyor. Zarar etmemek için etiket fiyatı üzerinden en fazla yüzde kaç indirim yapabilir?',
 yuzdeler(15,20,25,30,40),'B','Alış 100x, etiket 125x: en fazla 25x indirim → 25 / 125 = %20',v)
# 29
a=F(990)/(1+y(10))/(1+y(25))/(1+y(20));assert a*(1+y(20))*(1+y(25))*(1+y(10))==990
ekle('Bir toptancı bir ürünü %20 kârla bakkala satıyor. Bakkal ürüne %25 kâr ekliyor, bu fiyata da KDV uygulanıyor. KDV oranı %10 olsun. Müşteri KDV dahil 990 TL ödediğine göre toptancının alış fiyatı kaç TL’dir?',
 tl(540,600,660,720,750),'B','990 / 1,10 = 900 → 900 / 1,25 = 720 → 720 / 1,20 = 600',a)
# 30
mal=200*6+300;hedef=mal*(1+y(40));kal=(hedef-150*12)/50;assert 150*12+50*kal-mal==mal*y(40)
ekle('Bir okul kermesinde bardağı 6 TL’ye mal olan 200 bardak limonata hazırlanıyor, stant için de 300 TL ödeniyor. İlk 150 bardağın tanesi 12 TL’den satılıyor. Tüm limonata satıldığında toplam gider üzerinden %40 kâr edilmesi için kalan bardaklar 12 TL’den yüzde kaç indirimle satılmalıdır?',
 yuzdeler(20,25,30,40,50),'E','Gider 1500, hedef 2100; kalan 50 bardak: 300 / 50 = 6 TL → %50',(12-kal)/12*100,True)

assert len(SORU)==30 and len(SENARYO)==11,(len(SORU),SENARYO)
print(Counter(z[2] for z in SORU),''.join(z[2] for z in SORU))

CSS='''
:root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--mavi-a:#1fa463;--turuncu:#1fa463;--turuncu-y:#12704a;--turuncu-z:#edf8f2;
--zemin:#fff;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f;--metin:#14291f;--ikincil:#4b6658}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
.sorular{column-rule:1px solid var(--kenar);font-size:13.2px;line-height:1.42}
.soru{margin:0;padding-bottom:19px}.soru p{margin:0 0 5px}
.siklar{margin-top:5px;gap:3px 0;display:flex;justify-content:space-between}.siklar.uc{display:grid;grid-template-columns:repeat(3,1fr)}.sik{white-space:nowrap;font-size:12.2px}.sik b{margin-right:-1px}.siklar{column-gap:5px}
.tb{width:calc(100% - 2px);border-collapse:collapse;margin:2px 0 7px;font-size:12px;line-height:16px;text-align:center}
.tb th{background:var(--mz2);color:var(--lacivert);padding:2px 4px;border:1px solid var(--kenar)}
.tb td{padding:2px 4px;border:1px solid var(--kenar)}
.anahtar{width:calc(100% - 2px)}.anahtar th,.anahtar td{border-color:#8fc4aa}
.cozumler{column-rule:1px solid var(--kenar);font-size:12.2px;line-height:17px}.cozum{margin:0 0 8px}
'''
def soru_html(n,z):
    soru,sik,_,_,ek=z
    cls='siklar uc' if max(len(o) for o in sik)>7 else 'siklar'
    return (f'<div class="soru"><span class="no">{n}</span><p>{soru}</p>{ek}<div class="{cls}">'
            +''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h,o in zip('ABCDE',sik))+'</div></div>')
KIRLAR=(27,)
sorular=''.join(('<div style="break-after:column"></div>' if i in KIRLAR else '')+soru_html(i,z) for i,z in enumerate(SORU,1))
anahtar='<table class="anahtar">'+''.join('<tr>'+''.join(f'<th>{i+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{SORU[i+j][2]}</td>' for j in range(10))+'</tr>' for i in range(0,30,10))+'</table>'
cozum=''.join(f'<div class="cozum"><b>{i}.</b> {z[3]}</div>' for i,z in enumerate(SORU,1))
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Yüzde, Kâr ve Zarar Problemleri</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Yüzde, Kâr ve Zarar Problemleri – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
   '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Yüzde, Kâr ve Zarar Problemleri</h1>'
   '<div class="alt">Yeni Nesil Test&nbsp;• Yüzde hesabı&nbsp;• Kâr ve zarar&nbsp;• İndirim, fire, KDV</div></div></div>'
   '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 50 dk</span></div>'
   '<div class="serit">Bu test <b>30 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. Önce <b>Yüzde, Kâr ve Zarar Problemleri Konu Özetini</b> gözden geçirmen önerilir.</div>'
   '<div class="bolum">YÜZDE, KÂR VE ZARAR PROBLEMLERİ <span class="t">(Sorular 1–30)</span></div>'
   f'<div class="sorular">{sorular}</div><div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{anahtar}'
   f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozum}</div></body></html>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
