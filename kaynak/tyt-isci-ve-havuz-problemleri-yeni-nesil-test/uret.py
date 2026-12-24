"""TYT İşçi ve Havuz Problemleri yeni nesil test üreticisi (yeşil tema). Kullanım: python3 uret.py  ->  test.html
Her cevap kesirli aritmetikle hesaplanır ve işaretlenen şıkla assert edilir; sayısal şıklar sıralıdır."""
import os,sys,re
from collections import Counter
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import soru
PID='tyt-isci-ve-havuz-problemleri-yeni-nesil-test'
KONU='İşçi ve Havuz Problemleri'
KOYU,YESIL,ACIK,KIRMIZI='#0f5c3a','#12894f','#cdebdc','#d02a2a'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'

def deger(s):
    "sik metni -> siralama/karsilastirma degeri (saat: dakika, sure: dakika, kesir, ondalik)"
    m=re.fullmatch(r'(\d\d)\.(\d\d)',s)
    if m:return F(int(m[1])*60+int(m[2]))
    m=re.fullmatch(r'(\d+) sa(?: (\d+) dk)?',s)
    if m:return F(int(m[1])*60+int(m[2] or 0))
    return F(s.replace(',','.'))

SORU=[];SENARYO=[]
def ekle(metin,soru_,sik,dogru,cozum,v,sekil='',senaryo=False):
    n=len(SORU)+1;d=[deger(s) for s in sik]
    assert len(sik)==5 and d==sorted(d) and len(set(d))==5,(n,sik)
    assert [h for h,x in zip('ABCDE',d) if x==v]==[dogru],(n,v,dogru,sik)
    goster=[fr(*s.split('/')) if '/' in s else s for s in sik]
    SORU.append((metin,sekil,soru_,goster,dogru,cozum,sik))
    if senaryo:SENARYO.append(n)
S=lambda a:[str(x) for x in a]
def tablo(bas_,satirlar):
    return ('<table class="tb"><tr>'+''.join(f'<th>{a}</th>' for a in bas_)+'</tr>'
            +''.join('<tr>'+''.join(f'<td>{a}</td>' for a in s)+'</tr>' for s in satirlar)+'</table>')

# 1
once,sonra=F(1,1+3),F(3,3+1)
ekle('Sabit hızla çalışan bir yazıcı bir baskı işine başlıyor. Baskının bir aşamasında basılan sayfalar, kalan sayfaların '+fr(1,3)+'’ü kadardır. Bu andan 14 dakika sonra ise kalan sayfalar, basılanların '+fr(1,3)+'’ü kadardır.',
 'Baskının tamamı kaç dakika sürer?',S([18,21,28,32,42]),'C',
 f'Basılan kısım {fr(1,4)}’ten {fr(3,4)}’e çıkar: işin yarısı 14 dk → tamamı 28 dk.',14/(sonra-once))
# 2
temiz=F(18+14,50)
ekle('Bir robot süpürge bir salonun tamamını sabit hızla 50 dakikada temizliyor. Süpürge 18 dakika çalışıp şarja dönüyor, şarjdan sonra kaldığı yerden 14 dakika daha temizlik yapıyor.',
 'Temizlenmeyen alanın temizlenen alana oranı kaçtır?',['9/25','9/16','16/25','16/9','25/9'],'B',
 f'32 dk’lık yer temiz, 18 dk’lık yer kaldı: {fr(18,32)} = {fr(9,16)}.',(1-temiz)/temiz)
# 3
sure_=1/(F(1,24)+F(1,40));fark=(F(120,24)-F(120,40))*sure_
ekle('Deniz 120 davetiyeyi tek başına 24 dakikada, Ege ise 40 dakikada zarflayabiliyor. İkisi bu 120 davetiyeyi aynı anda, kendi sabit hızlarıyla zarflamaya başlıyor ve iş bitince duruyor.',
 'Deniz, Ege’den kaç davetiye fazla zarflamış olur?',S([12,15,24,30,45]),'D',
 'Deniz dakikada 5, Ege 3 davetiye: 120 ÷ 8 = 15 dk. Fark 15 · 2 = 30.',fark)
# 4
ekle('Bir musluk boş bir su deposunu 9 saatte dolduruyor. Deponun '+fr(1,3)+'’ü doluyken bu musluk açılıyor. Musluğun akış hızı sabittir.',
 'Depo kaç saatte tamamen dolar?',S([3,4,6,12,27]),'C',
 f'Kalan {fr(2,3)} → 9 · {fr(2,3)} = 6 saat.',9*(1-F(1,3)))
# 5
pay=F(1,3);ikinci=8/(1-pay)
ekle('Sabit hızla çalışan iki terzi bir siparişi birlikte dikmeye başlıyor ve 8 günde bitiriyor. İş bittiğinde birinci terzinin siparişin '+fr(1,3)+'’ünü diktiği görülüyor.',
 'İkinci terzi bu siparişin tamamını tek başına kaç günde diker?',S([10,12,16,18,24]),'B',
 f'İkinci terzi 8 günde {fr(2,3)}’ünü diker → tamamı 8 · {fr(3,2)} = 12 gün.',ikinci)
# 6 senaryo
top,dk=0,0
while top<1800:
    top+=45+(0 if 10<=dk<20 else 30);dk+=1
assert top==1800
ekle('Deneme sınavı için 1800 sayfa basılacaktır. Dakikada 30 sayfa basan eski makine ile dakikada 45 sayfa basan yeni makine saat 09.00’da birlikte çalışmaya başlıyor. Eski makine 09.10’da arızalanıp duruyor, 10 dakikada onarılıp yeniden çalışıyor. Yeni makine hiç durmuyor.',
 'Baskı saat kaçta biter?',['09.24','09.28','09.30','09.32','09.40'],'B',
 '09.10’a kadar 750, 09.20’ye kadar 450 sayfa daha: 1200. Kalan 600 ÷ 75 = 8 dk → 09.28.',9*60+dk,senaryo=True)
# 7
ekle('Verimleri eşit ve sabit olan 12 işçi bir duvarı 20 günde örebiliyor. Aynı duvarın 15 günde bitmesi isteniyor.',
 'İşe baştan kaç işçi daha alınmalıdır?',S([1,2,3,4,8]),'D',
 '12 · 20 = n · 15 → n = 16; 16 − 12 = 4 işçi.',F(12*20,15)-12)
# 8
x,y=5*4,10*3
ekle('Bir ustanın bir işin '+fr(1,4)+'’ini yapması 5 gün, bir kalfanın aynı işin '+fr(1,3)+'’ünü yapması 10 gün sürüyor. İkisinin de hızı sabittir.',
 'Usta ile kalfa birlikte bu işin tamamını kaç günde yapar?',S([12,15,18,24,25]),'A',
 f'Usta 20 günde, kalfa 30 günde bitirir: {fr(1,20)} + {fr(1,30)} = {fr(1,12)}.',1/(F(1,x)+F(1,y)))
# 9 senaryo
a,b=F(12,3),F(30,5)
ekle('Bir atölyede Aslı ve Burcu sandalye boyuyor. Tabloda, her birinin tek başına çalıştığı bir denemenin sonucu verilmiştir. İkisi de hep aynı hızla çalışmaktadır.',
 'Aslı ve Burcu birlikte çalışarak 150 sandalyeyi kaç saatte boyar?',S([5,10,12,15,18]),'D',
 'Saatte 4 + 6 = 10 sandalye → 150 ÷ 10 = 15 saat.',150/(a+b),
 tablo(['','Çalıştığı süre','Boyadığı sandalye'],[['Aslı','3 saat','12'],['Burcu','5 saat','30']]),True)
# 10
ekle('Kerem’in bir işi yapma hızı Onur’un hızının 4 katıdır. Onur bu işi tek başına 40 saatte bitiriyor. İkisinin de hızı sabittir.',
 'İkisi birlikte bu işi kaç saatte bitirir?',S([8,10,20,32,50]),'A',
 'Onur saatte 1, Kerem 4 birim; iş 40 birim → 40 ÷ 5 = 8 saat.',F(40,4+1))
# 11
ekle('Bir arşivi Aylin tek başına 10 saatte, Barış tek başına 15 saatte düzenliyor. Aylin, Barış ve Ceren birlikte çalışınca aynı arşiv 5 saatte düzenleniyor. Üçünün de çalışma hızı sabittir.',
 'Ceren bu arşivi tek başına kaç saatte düzenler?',S([30,35,40,45,60]),'A',
 f'{fr(1,5)} − {fr(1,10)} − {fr(1,15)} = {fr(1,30)} → 30 saat.',1/(F(1,5)-F(1,10)-F(1,15)))
# 12 senaryo
ekle('Bir tablet kapalıyken şarj aletiyle %0’dan %100’e 100 dakikada doluyor. Şarja takılı değilken video oynattığında ise şarjı %100’den %0’a 300 dakikada iniyor. Dolma ve harcama hızları sabittir ve ikisi aynı anda olduğunda da değişmez. Ece, şarjı %20 iken tableti şarja takıp video izlemeye başlıyor.',
 'Tabletin şarjı kaç dakika sonra %100 olur?',S([100,120,150,160,180]),'B',
 f'Net: {fr(1,100)} − {fr(1,300)} = {fr(1,150)}. Dolacak {fr(4,5)} → 150 · {fr(4,5)} = 120 dk.',F(4,5)/(F(1,100)-F(1,300)),senaryo=True)
# 13
assert F(18-9,18)+F(18,36)==1
ekle('Cem bir işi 18 günde, Duru 36 günde tek başına yapabiliyor. İkisi işe birlikte başlıyor. Cem, iş bitmeden 9 gün önce ayrılıyor ve kalan işi Duru tamamlıyor. İkisinin de hızı sabittir.',
 'İş toplam kaç günde biter?',S([15,16,18,20,24]),'C',
 'İş 36 birim, t gün: 2(t − 9) + t = 36 → t = 18.',F(36+2*9,3))
# 14
ekle('Boş bir sarnıcı doldurma borusu tek başına 6 saatte dolduruyor. Tabandaki boşaltma borusu da açık bırakılınca boş sarnıç 10 saatte doluyor. Boruların akış hızları sabittir.',
 'Boşaltma borusu dolu sarnıcı tek başına kaç saatte boşaltır?',S([9,12,15,16,25]),'C',
 f'{fr(1,6)} − {fr(1,10)} = {fr(1,15)} → 15 saat.',1/(F(1,6)-F(1,10)))
# 15 senaryo
kalan=3300-10*(75-15)
ekle('Bir bodrumda 3300 litre su birikmiştir ve çatlaktan dakikada 15 litre su girmeye devam etmektedir. İtfaiye, dakikada 75 litre su çeken bir pompa çalıştırıyor. 10 dakika sonra aynı güçte ikinci bir pompa da devreye giriyor.',
 'İlk pompa çalışmaya başladıktan kaç dakika sonra bodrumda su kalmaz?',S([20,22,30,40,55]),'C',
 'İlk 10 dk: 10 · (75 − 15) = 600 L azalır. Kalan 2700 ÷ (150 − 15) = 20 dk → toplam 30 dk.',10+F(kalan,150-15),senaryo=True)
# 16
top,gun,firat=0,F(0),0
while top<60:
    gun+=1;gunluk=5+(3 if gun%3==0 else 0);oran=min(F(1),F(60-top,gunluk))
    top+=gunluk*oran;firat+=(3 if gun%3==0 else 0)*oran
ekle('Ece bir işi tek başına 12 günde, Fırat 20 günde bitirebiliyor. İşte Ece her gün çalışıyor; Fırat ise yalnız 3., 6., 9. … günlerde ona katılıyor. İkisinin de hızı sabittir ve iş bitince çalışma duruyor.',
 'İşin kaçta kaçını Fırat yapmış olur?',['1/10','3/20','1/5','1/4','3/8'],'B',
 f'İş 60 birim: Ece 5, Fırat 3. Her 3 günde 18 birim; 9 günde 54. Kalan 6’yı Ece tek başına yapar. Fırat 9 birim → {fr(3,20)}.',firat/60)
# 17 senaryo
hiz=F(1200,5*6*8)
ekle('Bir fabrikada özdeş 5 makine günde 6 saat çalışarak 8 günde 1200 parça üretiyor. Ardından 2000 parçalık yeni bir sipariş geliyor. Makinelerden biri bakıma alınıyor; kalan 4 makine günde 10 saat çalıştırılıyor. Makinelerin hızı sabittir.',
 'Sipariş kaç günde hazırlanır?',S([5,6,8,9,10]),'E',
 '1 makine 1 saatte 1200 ÷ 240 = 5 parça. Günde 4 · 10 · 5 = 200 → 10 gün.',2000/(4*10*hiz),senaryo=True)
# 18
ekle('Verimleri eşit ve sabit olan 10 işçi bir işi 24 günde bitirecek biçimde çalışmaya başlıyor. 6 gün sonra ekibe aynı verimde 5 işçi daha katılıyor.',
 'İş, planlanandan kaç gün önce biter?',S([4,5,6,8,12]),'C',
 'Kalan emek 10 · 18 = 180 = 15 · g → g = 12. Toplam 18 gün, 6 gün erken.',24-(6+F(10*18,15)))
# 19 senaryo: grafik
def grafik():
    X=lambda t:46+t*21;Y=lambda v:150-v*.46
    s=f'<svg viewBox="0 0 300 178" width="290" height="172" font-family="DejaVu Sans" font-size="10.5" fill="{KOYU}">'
    for t,v in((4,80),(10,260)):s+=f'<path d="M46 {Y(v):.0f}H{X(t)}V150" fill="none" stroke="#9cc7b3" stroke-dasharray="3 3"/><text x="41" y="{Y(v)+4:.0f}" text-anchor="end">{v}</text><text x="{X(t)}" y="163" text-anchor="middle">{t}</text>'
    s+=f'<path d="M46 14V150H290" fill="none" stroke="{KOYU}" stroke-width="1.3"/><path d="M46 150L{X(4)} {Y(80):.1f}L{X(10)} {Y(260):.1f}" fill="none" stroke="{YESIL}" stroke-width="2.6"/>'
    s+=f'<text x="41" y="154" text-anchor="end">0</text><text x="52" y="16" font-weight="700">su (litre)</text><text x="290" y="175" text-anchor="end" font-weight="700">zaman (dakika)</text>'
    return s+'</svg>'
rA=F(80,4);rB=F(260-80,6)-rA
ekle('Boş bir depoya önce yalnız A musluğundan su akıtılıyor, bir süre sonra B musluğu da açılıyor. Muslukların hızları sabittir. Depodaki su miktarı grafikte gösterilmiştir.',
 'B musluğu 240 litrelik boş bir depoyu tek başına kaç dakikada doldurur?',S([8,12,18,20,24]),'E',
 'A: 80 ÷ 4 = 20 L/dk. A + B: 180 ÷ 6 = 30 L/dk → B: 10 L/dk → 24 dk.',240/rB,grafik(),True)
# 20
t=F(60-14*3,1)
ekle('Gül bir işi 20 günde, Hale 30 günde tek başına yapabiliyor. İşe Gül yalnız başlıyor, birkaç gün sonra Hale de katılıyor ve iş, Gül’ün başladığı günden itibaren toplam 14 günde bitiyor. İkisinin de hızı sabittir.',
 'Gül işte kaç gün yalnız çalışmıştır?',S([4,5,6,8,9]),'B',
 'İş 60 birim: Gül 14 · 3 = 42. Kalan 18 birimi Hale 9 günde yapar → Gül yalnız 14 − 9 = 5 gün.',14-t/2)
# 21
k=F(1,20)/(1+F(5,4));kalan21=1-F(8,20)
ekle('Bir ustanın çalışma hızı kalfasının hızından %25 fazladır. İkisi birlikte bir işi 20 günde bitirebiliyor. İşe birlikte başlıyorlar, 8 gün sonra usta ayrılıyor. İkisinin de hızı sabittir.',
 'Kalfa kalan işi kaç günde bitirir?',S([15,21,24,27,35]),'D',
 'Kalfa günde 4, usta 5 birim; iş 9 · 20 = 180 birim. Kalan 12 · 9 = 108 → 108 ÷ 4 = 27 gün.',kalan21/k)
# 22 senaryo
def paket(hedef):
    top=0
    for dk in range(1,1000):
        top+=1+(2 if (dk-1)%60<50 else 0)
        if top>=hedef:assert top==hedef;return F(dk)
ekle('Bir kargo deposunda Sude çalışırken dakikada 2, Tolga dakikada 1 paket hazırlıyor. İkisi aynı anda başlıyor. Sude her 50 dakikalık çalışmanın ardından 10 dakika mola veriyor; Tolga ise ara vermeden çalışıyor.',
 '700 paket başlangıçtan kaç dakika sonra hazır olur?',S([200,210,230,240,260]),'E',
 'Her saat 100 + 60 = 160 paket. 4 saatte 640; kalan 60 paket ÷ 3 = 20 dk → 260 dk.',paket(700),senaryo=True)
# 23 senaryo
t=F(2-1,1)/(F(2,4)-F(1,6))
assert 1-t/6==2*(1-t/4)
ekle('Elektrik kesilince aynı boyda iki mum aynı anda yakılıyor. Kalın mum 6 saatte, ince mum 4 saatte tamamen yanıp bitiyor. Her mum sabit hızla kısalıyor.',
 'Kaç saat sonra kalın mumun boyu, ince mumun boyunun 2 katı olur?',['1','1,5','2','2,4','3'],'E',
 f'1 − {fr("t",6)} = 2 · (1 − {fr("t",4)}) → t = 3 saat.',t,senaryo=True)
# 24
top,gun=F(0),0
while top<30:
    top+=[2,2,3][gun%3];gun+=1
ekle('İlkay bir işi 15 günde, Mert 10 günde tek başına yapabiliyor. Bu işte önce İlkay 2 gün, sonra Mert 1 gün çalışıyor ve bu düzen iş bitene kadar tekrar ediyor. İkisinin de hızı sabittir.',
 'İş kaç günde biter?',S([13,14,15,16,18]),'A',
 'İş 30 birim: İlkay 2, Mert 3. Her 3 günde 7 birim; 12 günde 28. Kalan 2’yi İlkay 1 günde yapar → 13 gün.',F(gun))
# 25 senaryo
ek_=F(8*(15-5)*6,(11-5)*8)-8
ekle('Verimleri eşit ve sabit olan 8 işçi, günde 6 saat çalışarak bir bahçenin zeytinlerini 15 günde toplayacaktır. 5 gün bu düzenle çalışılıyor. Yağmur beklendiği için işin toplam 11 günde bitmesi gerekiyor; bunun üzerine günlük çalışma 8 saate çıkarılıyor ve ekibe yeni işçiler katılıyor.',
 'Ekibe en az kaç işçi katılmalıdır?',S([1,2,3,4,6]),'B',
 'Kalan emek 8 · 10 · 6 = 480 işçi-saat. Kalan 6 gün · 8 saat = 48 → 10 işçi gerekir: 2 yeni işçi.',ek_,senaryo=True)
# 26
tum=(F(1,12)+F(1,15)+F(1,20))/2
ekle('Sabit hızla çalışan Ali, Banu ve Can’dan Ali ile Banu bir işi birlikte 12 günde, Banu ile Can 15 günde, Ali ile Can 20 günde bitirebiliyor.',
 'Ali bu işi tek başına kaç günde bitirir?',S([10,20,24,30,36]),'D',
 f'Üç ikili toplanır: 2(A + B + C) = {fr(1,5)} → toplam {fr(1,10)}. A = {fr(1,10)} − {fr(1,15)} = {fr(1,30)}.',1/(tum-F(1,15)))
# 27
su=F(3*5+3*(5+4),60);son=(1-su)/F(5+4-3,60)
ekle('Boş bir havuzu A musluğu 12 saatte, B musluğu 15 saatte dolduruyor; C musluğu dolu havuzu 20 saatte boşaltıyor. Önce yalnız A açılıyor, 3 saat sonra B, ondan 3 saat sonra da C açılıyor. Açılan musluklar kapatılmıyor ve hızları sabittir.',
 'Havuz, A musluğu açıldıktan kaç saat sonra dolar?',S([5,6,7,8,9]),'E',
 'Havuz 60 birim: A 5, B 4, C −3. İlk 6 saatte 15 + 27 = 42. Kalan 18 ÷ 6 = 3 saat → toplam 9.',6+son)
# 28 senaryo: tablo
dG=F(600,6);net1=F(500-200,2);net2=F(1100-500,2);rA=net1+dG;rB=net2-net1
v=13*60+(2000-1100)/(rA+rB)*60
ekle('2000 litrelik bir depoda saat 09.00’da giriş musluğu A ve gider musluğu açıktır. Saat 11.00’de ikinci giriş musluğu B de açılıyor. Saat 13.00’te gider musluğu kapatılıyor. Gider musluğu, tek başına 600 litre suyu 6 saatte boşaltmaktadır. Tüm muslukların hızları sabittir.',
 'Depo saat kaçta tamamen dolar?',['14.30','15.00','15.15','16.00','17.30'],'C',
 'Gider 100 L/sa; A = 150 + 100 = 250; B = 300 − 150 = 150 L/sa. 13.00’ten sonra 900 ÷ 400 = 2 sa 15 dk → 15.15.',v,
 tablo(['Saat','09.00','11.00','13.00'],[['Depodaki su (L)','200','500','1100']]),True)
# 29
b=(2*1-1)/F(2*8-4);a=(1-8*b)/3
assert 6*a+4*b==1
ekle('Sabit hızla çalışan Pelin ve Rüya için şu iki plan da bir işi tam olarak bitirmektedir: Pelin 3 gün, Rüya 8 gün çalışırsa; Pelin 6 gün, Rüya 4 gün çalışırsa.',
 'Pelin bu işi tek başına kaç günde bitirir?',S([9,10,12,15,18]),'A',
 f'Pelin günde p, Rüya r kadar iş yapsın: 3p + 8r = 1 ve 6p + 4r = 1 → r = {fr(1,12)}, p = {fr(1,9)} → 9 gün.',1/a)
# 30
x=F(20-14,20-10)
ekle('Bir musluk, deliksiz boş bir dik prizma depoyu 10 saatte dolduruyor. Deponun yan yüzünde bir delik açılıyor. Su deliğin üstüne çıktıktan sonra, musluktan akan suyun yarısı kadarı delikten sürekli dışarı akıyor. Bu durumda boş depo 14 saatte doluyor.',
 'Delik, tabandan depo yüksekliğinin kaçta kaçı kadar yukarıdadır?',['1/5','2/5','1/2','3/5','4/5'],'D',
 f'Oran h olsun: deliğin altı 10h, üstü hız yarıya indiği için 20(1 − h) saat. 10h + 20(1 − h) = 14 → h = {fr(3,5)}.',x)

# ---------- sayfa ----------
assert len(SORU)==30 and len(SENARYO)==10,(len(SORU),SENARYO)
KIRLAR=()
CSS='''
:root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--mavi-a:#1fa463;--turuncu:#1fa463;--turuncu-y:#12704a;--turuncu-z:#edf8f2;
--zemin:#fff;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f;--metin:#14291f;--ikincil:#4b6658}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
.sorular{column-rule-color:#c3e4d3}
.baslik-kutusu .alt{text-wrap:balance}
.sorular{font-size:12.5px;line-height:1.34}.soru{margin:0;padding-bottom:12px}.soru p{margin:0 0 4px}
.siklar{margin-top:4px;gap:3px 0;grid-template-columns:repeat(5,1fr)}.siklar.uc{grid-template-columns:repeat(3,1fr)}.sik{white-space:nowrap}
.soru svg{display:block;margin:4px auto 6px}
.tb{border-collapse:collapse;margin:3px auto 8px;font-size:12px;text-align:center}
.tb th{background:var(--mz2);color:var(--lacivert)}.tb th,.tb td{border:1px solid #9fd0b8;padding:0 10px;height:21px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc4aa}
.frac{font-size:.86em;line-height:1.15}
'''
def govde(i,z):
    h=soru(i,*z[:4])
    if max(len(o) for o in z[6])>6:h=h.replace('<div class="siklar">','<div class="siklar uc">')
    return ('<div style="break-after:column"></div>' if i in KIRLAR else '')+h
s=''.join(govde(i,z) for i,z in enumerate(SORU,1))
tb='<table class="anahtar">'+''.join('<tr>'+''.join(f'<th>{i+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{SORU[i+j][4]}</td>' for j in range(10))+'</tr>' for i in range(0,30,10))+'</table>'
cz=''.join(f'<div class="cozum"><b>{i}.</b> <b>({z[4]})</b> {z[5]}</div>' for i,z in enumerate(SORU,1))
BOLUM='İŞÇİ VE HAVUZ PROBLEMLERİ'
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • {KONU}</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>{KONU} – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
   f'<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>{KONU}</h1>'
   '<div class="alt">Yeni Nesil Test&nbsp;• İş&nbsp;ve&nbsp;zaman&nbsp;• Birlikte&nbsp;çalışma&nbsp;• Sıralı&nbsp;çalışma&nbsp;• Havuz&nbsp;problemleri</div></div></div>'
   '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 50 dk</span></div>'
   f'<div class="serit">Bu test <b>30 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. Önce <b>{KONU} Konu Özetini</b> gözden geçirmen önerilir.</div>'
   f'<div class="bolum">{BOLUM} <span class="t">(Sorular 1–30)</span></div><div class="sorular">{s}</div>'
   f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tb}<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cz}</div></body></html>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU))
