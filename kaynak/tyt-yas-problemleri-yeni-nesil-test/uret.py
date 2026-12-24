"""TYT Yaş Problemleri yeni nesil test (yeşil tema). Kullanım: python3 uret.py  ->  test.html
Her cevap koşullardan kaba kuvvetle (tek çözüm) bulunur ve işaretli şıkla karşılaştırılır."""
import os
from collections import Counter
from itertools import product
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-yas-problemleri-yeni-nesil-test'
KOYU='#0f5c3a'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'

def tek(kosul,*araliklar):
    "koşulu sağlayan tek çözüm"
    c=[v for v in product(*(araliklar or [range(0,121)])) if kosul(*v)]
    assert len(c)==1,c
    return c[0] if len(c[0])>1 else c[0][0]

SORU=[];SENARYO=[]
def ekle(soru,siklar,harf,cevap,cozum,senaryo=False,tablo=''):
    n=len(SORU)+1
    assert len(siklar)==5 and siklar==sorted(set(siklar)),(n,siklar)
    assert siklar['ABCDE'.index(harf)]==cevap,(n,harf,cevap)
    SORU.append((soru,tablo,siklar,harf,cozum))
    if senaryo:SENARYO.append(n)

Y=range(0,121);C=range(1,61)

# 1
ekle('Zeynep 16 yaşındadır. Kaç yıl önce Zeynep’in yaşı, bugünkü yaşının yarısı kadardı?',[6,8,10,12,16],'B',tek(lambda t:16-t==F(16,2),range(0,17)),'16 − t = 8 → t = 8')
# 2
ekle('Kerem’in 18 yıl sonraki yaşı, bugünkü yaşının 3 katı olacaktır. Kerem bugün kaç yaşındadır?',[6,7,8,9,12],'D',tek(lambda x:x+18==3*x,C),'x + 18 = 3x → x = 9')
# 3
ekle('6 yıl önce kurulan bir müzik grubunda hâlâ aynı 5 üye çalıyor. Üyelerin yaşları toplamı bugün 112 olduğuna göre, grubun kurulduğu gün bu toplam kaçtı?',[82,88,100,106,142],'A',tek(lambda t:t+5*6==112,Y),'112 − 5 · 6 = 82',True)
# 4
t=tek(lambda t:23+t==40)
ekle('İki kuzenden biri 23, diğeri 9 yaşındadır. Büyük olan 40 yaşına geldiğinde küçük olan kaç yaşında olur?',[17,23,26,31,54],'C',9+t,'40 − 23 = 17 yıl geçer → 9 + 17 = 26')
# 5
ekle('Bir öğretmen 38, öğrencisi 14 yaşındadır. Kaç yıl önce öğretmenin yaşı öğrencisinin yaşının 4 katıydı?',[2,3,4,5,6],'E',tek(lambda t:38-t==4*(14-t),range(0,15)),'38 − t = 4(14 − t) → t = 6')
# 6
ekle('Defne’nin ailesi her doğum gününde pastaya Defne’nin yaşı kadar mum dikiyor. Defne 1 yaşından bugünkü yaşına kadar toplam 55 mum üflemiştir. Defne bugün kaç yaşındadır?',[8,9,10,11,12],'C',tek(lambda n:sum(range(1,n+1))==55,C),'1 + 2 + … + n = 55 → n(n + 1) = 110 → n = 10',True)
# 7
ekle('Bir dede 56 yaşındayken bahçesine yeni filizlenmiş bir ceviz fidanı dikiyor. Bugün dedenin yaşı, ağacın yaşının 5 katıdır. Ağaç bugün kaç yaşındadır? (Fidan dikildiğinde yaşı 0 kabul edilecek.)',[14,15,16,18,70],'A',tek(lambda a:56+a==5*a,C),'56 + a = 5a → a = 14',True)
# 8
k,b=tek(lambda k,b:k+b==27 and b==2*k-3,C,C)
ekle('İki kardeşin yaşları toplamı 27’dir. Büyüğün yaşı, küçüğün yaşının 2 katından 3 eksiktir. Büyük kardeş kaç yaşındadır?',[10,12,14,15,17],'E',b,'k + 2k − 3 = 27 → k = 10 → 2 · 10 − 3 = 17')
# 9
ekle('34 yaşındaki bir annenin çocukları 3, 6 ve 9 yaşındadır. Kaç yıl sonra annenin yaşı, üç çocuğunun yaşları toplamına eşit olur?',[6,8,10,12,16],'B',tek(lambda t:34+t==18+3*t),'34 + t = 18 + 3t → t = 8')
# 10
ekle('Bir okulda 2034 yılında açılmak üzere zaman kapsülü gömülüyor. İçindeki notta, 2019 doğumlu Nehir’in ve ondan 7 yaş büyük ağabeyinin açılışta bulunması isteniyor. Kapsülün açıldığı yıl ikisinin yaşları toplamı kaç olur?',[29,30,36,37,44],'D',(2034-2019)+(2034-2019+7),'Nehir: 2034 − 2019 = 15 → 15 + 22 = 37',True)
# 11
k,b=tek(lambda k,b:7*k==4*b and k+b==44,C,C)
ekle(f'İki kişinin yaşlarının oranı {fr(4,7)}, yaşları toplamı 44’tür. 6 yıl sonra küçük olan kaç yaşında olur?',[16,18,20,22,34],'D',k+6,'4k + 7k = 44 → k = 4 → 16 + 6 = 22')
# 12
ekle('Bir takımın sahadaki 5 oyuncusunun yaş ortalaması 21’dir. 26 yaşındaki bir oyuncu çıkıp yerine başka bir oyuncu girince ortalama 20 oluyor. Oyuna giren oyuncu kaç yaşındadır?',[19,21,22,25,27],'B',tek(lambda g:F(5*21-26+g,5)==20),'105 − 26 + g = 100 → g = 21')
# 13
a=tek(lambda a:a%2==0 and (a+4)+(a+2+4)+(a+4+4)==48,C)
ekle('Üç kardeşin yaşları ardışık çift sayılardır. 4 yıl sonra yaşları toplamı 48 olacaktır. En büyük kardeş bugün kaç yaşındadır?',[10,12,14,16,18],'C',a+4,'Bugünkü toplam 48 − 12 = 36 → ortanca 12 → en büyük 14')
# 14
y=tek(lambda y:(2029-2010)+(2029-2014)+(2029-y)==45,range(2000,2027))
tb='<table class="tb"><tr><th>Kuzen</th><td>Aras</td><td>Bora</td><td>Cem</td></tr><tr><th>Doğum yılı</th><td>2010</td><td>2014</td><td>?</td></tr></table>'
ekle('Üç kuzen, 2029 yılında yaşları toplamı 45 olduğunda birlikte bir geziye çıkmayı planlıyor. Buna göre Cem’in doğum yılı kaçtır?',[2014,2015,2016,2017,2018],'E',y,'2029’da Aras 19, Bora 15 → Cem 11 → 2029 − 11 = 2018',True,tb)
# 15
ekle('Bir baba oğluna, “Sen doğduğunda ben 29 yaşındaydım. Bugün yaşım, senin yaşının 2 katından 8 fazla.” diyor. Oğul bugün kaç yaşındadır?',[21,23,25,29,50],'A',tek(lambda s:29+s==2*s+8),'29 + s = 2s + 8 → s = 21')
# 16
k,b=tek(lambda k,b:(k-8)+(b-8)==14 and b-k==4,range(8,61),range(8,61))
ekle('İki arkadaşın 8 yıl önceki yaşları toplamı 14’tür. Yaş farkları 4 olduğuna göre büyük olan bugün kaç yaşındadır?',[17,19,20,22,26],'A',b,'Bugünkü toplam 14 + 16 = 30 → (30 + 4) : 2 = 17')
# 17
e,m=tek(lambda e,m:m==int(str(e)[::-1]) and m-e==27 and m+e==55,range(10,100),range(10,100))
ekle('Emre, iki basamaklı yaşının rakamları yer değiştirince annesinin yaşının çıktığını fark ediyor. Annesi Emre’den 27 yaş büyük ve ikisinin yaşları toplamı 55’tir. Annesi kaç yaşındadır?',[36,38,39,40,41],'E',m,'(55 + 27) : 2 = 41 (Emre 14)',True)
# 18
ekle('Üç kişilik bir ailenin yaş ortalaması 26’dır. Bir süre sonra bir bebek dünyaya geliyor ve doğduğu gün ailenin yaş ortalaması 21 oluyor. Bebek bugünden kaç yıl sonra doğmuştur?',[1,2,3,4,5],'B',tek(lambda t:F(3*26+3*t,4)==21),'(78 + 3t) : 4 = 21 → t = 2')
# 19
a,b=tek(lambda a,b:3*(a-6)==b-6 and 5*(a+6)==3*(b+6),range(7,91),range(7,91))
ekle(f'İki kişinin 6 yıl önceki yaşlarının oranı {fr(1,3)} idi. 6 yıl sonraki yaşlarının oranı {fr(3,5)} olacaktır. Bugünkü yaşları toplamı kaçtır?',[30,32,34,36,42],'D',a+b,'b − 6 = 3(a − 6), 5(a + 6) = 3(b + 6) → a = 12, b = 24')
# 20
x,yy=tek(lambda x,y:x>y and x+(x-y)==48 and y-(x-y)==6,C,C)
ekle('Bir antrenör sporcusuna, “Ben senin yaşındayken sen 6 yaşındaydın. Sen benim yaşıma geldiğinde ise ben 48 olacağım.” diyor. Antrenör bugün kaç yaşındadır?',[28,30,34,38,41],'C',x,'6, y, x, 48 eşit aralıklıdır: 3d = 42 → d = 14 → x = 48 − 14 = 34',True)
# 21
ekle('30 öğrencili bir sınıfın yaş ortalaması 15’tir. Öğretmen de hesaba katılınca yaş ortalaması 16 oluyor. Öğretmen kaç yaşındadır?',[31,40,44,45,46],'E',tek(lambda o:F(30*15+o,31)==16),'31 · 16 − 30 · 15 = 46')
# 22
ekle('Dört kuzen bugün 15, 11, 6 ve 3 yaşındadır. 8 yıl önceki bir aile pikniğine, o tarihte doğmuş olan kuzenlerin hepsi katılmıştır. Piknikteki kuzenlerin o günkü yaşları toplamı kaçtır?',[3,7,10,12,14],'C',sum(c-8 for c in(15,11,6,3) if c>=8),'6 ve 3 yaşındakiler doğmamıştı: (15 − 8) + (11 − 8) = 10',True)
# 23
k,b=tek(lambda k,b:38+8==(k+8)+(b+8) and b-k==4,C,C)
ekle('38 yaşındaki bir babanın iki çocuğu arasında 4 yaş fark vardır. 8 yıl sonra babanın yaşı, çocuklarının yaşları toplamına eşit olacaktır. Büyük çocuk bugün kaç yaşındadır?',[13,14,15,17,19],'D',b,'46 = çocuklar toplamı + 16 → toplam 30 → (30 + 4) : 2 = 17')
# 24
d=tek(lambda d:2030-d==sum(map(int,str(d))),range(2001,2031))
ekle('2000 yılından sonra doğan Gizem’in 2030 yılındaki yaşı, doğum yılının rakamları toplamına eşit olacaktır. Gizem hangi yılda doğmuştur?',[2023,2024,2025,2026,2027],'A',d,'Yıl 20ab: 30 − 10a − b = 2 + a + b → 11a + 2b = 28 → a = 2, b = 3')
# 25
x,yy=tek(lambda x,y:x>y and F(y-(x-y))==F(y,2) and x+y==35,C,C)
ekle('Bir abla kardeşine, “Ben senin yaşındayken sen bugünkü yaşının yarısı kadardın.” diyor. İkisinin yaşları toplamı 35 olduğuna göre abla kaç yaşındadır?',[20,21,22,24,25],'B',x,'x − y = y − y/2 → x = 3y/2 → y = 14, x = 21')
# 26
k=tek(lambda k:(2*k+5)+(3*k+5)+(4*k+5)==51,C)
ekle('Üç kardeşin yaşları 2, 3 ve 4 sayılarıyla doğru orantılıdır. 5 yıl sonra yaşları toplamı 51 olacaktır. En büyük kardeş 5 yıl sonra kaç yaşında olur?',[16,17,19,21,23],'D',4*k+5,'9k + 15 = 51 → k = 4 → 16 + 5 = 21')
# 27
t=tek(lambda t:t>3 and F(4*19+4*t+3,5)==23)
ekle('Dört kişilik bir ailenin fotoğrafının çekildiği gün, ailenin yaş ortalaması 19’du. Sonradan bir çocuk daha doğmuştur. O çocuk bugün 3 yaşındadır ve beş kişinin yaş ortalaması 23’tür. Fotoğraf kaç yıl önce çekilmiştir?',[5,6,7,8,9],'E',t,'4 · 19 + 4t + 3 = 5 · 23 → t = 9',True)
# 28
x,yy=tek(lambda x,y:x>y and 3*(y-(x-y))==x and x+y==40,C,C)
ekle('Büyük kardeş, küçüğün bugünkü yaşındayken küçük kardeş, büyüğün bugünkü yaşının üçte biri yaşındaydı. Bugün yaşları toplamı 40’tır. Küçük kardeş, büyüğün bugünkü yaşına geldiğinde yaşları toplamı kaç olur?',[48,52,56,60,64],'C',40+2*(x-yy),'y − (x − y) = x/3 → y = 2x/3 → x = 24, y = 16 → 32 + 24 = 56')
# 29
t=tek(lambda t:t>4 and 64+t==(6+t)+(10+t)+(t-4))
ekle('64 yaşındaki bir dedenin 6 ve 10 yaşlarında iki torunu vardır. Üçüncü torunu 4 yıl sonra doğacaktır. Bugünden kaç yıl sonra dedenin yaşı, üç torununun yaşları toplamına eşit olur?',[26,28,30,32,48],'A',t,'64 + t = (6 + t) + (10 + t) + (t − 4) → t = 26',True)
# 30
k,m=tek(lambda k,m:m==3*k+2 and m+(m+(m-k))==102,C,C)
ekle('Bir annenin yaşı, kızının yaşının 3 katından 2 fazladır. Kız, annesinin bugünkü yaşına geldiğinde ikisinin yaşları toplamı 102 olacaktır. Kız bugün kaç yaşındadır?',[10,12,14,16,38],'B',k,'Fark 2k + 2 → (3k + 2) + (5k + 4) = 102 → k = 12')

assert len(SORU)==30 and len(SENARYO)==10,SENARYO
say=Counter(z[3] for z in SORU);assert set(say.values())=={6},say
dz=''.join(z[3] for z in SORU);assert not any(c*3 in dz for c in 'ABCDE')

CSS='''
:root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--mavi-a:#1fa463;--turuncu:#1fa463;--turuncu-y:#12704a;--turuncu-z:#edf8f2;
--zemin:#fff;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f;--metin:#14291f;--ikincil:#4b6658}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}
body>.serit,.sayfa>.serit,.sayfa>.bolum,.sayfa>.bilgi,.baslik-kutusu,.anahtar{margin-right:2px}
.sayfa{height:953px;display:flex;flex-direction:column;break-after:page;overflow:hidden}
.sayfa>*{flex:none}
.sayfa>.sorular{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;column-count:auto;font-size:13.3px;line-height:19px}
.sutun{display:flex;flex-direction:column;min-width:0}.sutun:first-child{padding-right:16px;border-right:1px solid var(--kenar)}.sutun+.sutun{padding-left:16px}
.sutun>.soru{flex:1 0 auto;margin:0;padding-bottom:8px}
.soru p{margin:0 0 7px}
.siklar{grid-template-columns:repeat(5,1fr);margin-top:4px}.sik{white-space:nowrap}
.tb{border-collapse:collapse;margin:0 auto 8px;text-align:center;font-size:12.8px}
.tb th,.tb td{border:1px solid var(--kenar);padding:1px 12px;height:23px}.tb th{background:var(--mz2);color:var(--lacivert)}
.frac{font-size:.82em;line-height:1.1}
.anahtar th,.anahtar td{border-color:#9fcdb6}
.anahtar{width:calc(100% - 2px)!important}
.cozumler{font-size:12px;line-height:17px}.cozum{margin-bottom:9px}
'''
def soru(n,z):
    s,tb,sik,_,_=z
    return (f'<div class="soru"><span class="no">{n}</span><p>{s}</p>{tb}<div class="siklar">'
            +''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h,o in zip('ABCDE',sik))+'</div></div>')
def sayfa(bas,a,b,c):
    sut=lambda i,j:'<div class="sutun">'+''.join(soru(n+1,SORU[n]) for n in range(i,j))+'</div>'
    return f'<div class="sayfa">{bas}<div class="sorular">{sut(a,b)}{sut(b,c)}</div></div>'
bolum=lambda a,b:f'<div class="bolum">YAŞ PROBLEMLERİ <span class="t">(Sorular {a}–{b})</span></div>'
ILK=('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Yaş Problemleri – Yeni Nesil Test</h1>'
     '<div class="alt">Geçmiş ve gelecek&nbsp;• Toplam ve fark&nbsp;• Kat ve oran&nbsp;• Doğum yılı&nbsp;• Yaş ortalaması</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 50 dk</span></div>'
     '<div class="serit">Bu test <b>30 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. Önce <b>Yaş Problemleri Konu Özetini</b> gözden geçirmen önerilir.</div>'+bolum(1,8))
govde=sayfa(ILK,0,4,8)+sayfa(bolum(9,18),8,13,18)+sayfa(bolum(19,30),18,24,30)
n=30
tab='<table class="anahtar">'+''.join('<tr>'+''.join(f'<th>{i+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{SORU[i+j][3]}</td>' for j in range(10))+'</tr>' for i in range(0,n,10))+'</table>'
cz=''.join(f'<div class="cozum"><b>{i}.</b> {z[4]}</div>' for i,z in enumerate(SORU,1))
ust=f"<span style='color:{KOYU}'>TYT Matematik • Yaş Problemleri</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Yaş Problemleri – Yeni Nesil Test</title><style>{CSS}</style></head><body>{govde}'
   f'<div class="bolum">CEVAP ANAHTARI</div>{tab}<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cz}</div></body></html>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
print(dz,dict(say))
