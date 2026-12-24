"""TYT Rutin Olmayan Problemler yeni nesil test üreticisi (yeşil tema). Kullanım: python3 uret.py  ->  test.html
Her cevap bağımsız hesaplanır (benzetim ya da kaba kuvvet); "en az / en çok" sorularında en iyilik de aranır."""
import os, math
from collections import Counter
from functools import lru_cache
from itertools import permutations, combinations, product
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-rutin-olmayan-problemler-yeni-nesil-test'
KOYU='#0f5c3a'

def tek(kosul,ust=2000):
    c=[x for x in range(ust) if kosul(x)];assert len(c)==1,c[:5];return c[0]
SORU=[];SENARYO=[]
def ekle(metin,v,sik,harf,cozum,senaryo=False,ek_='',birim='',sirali=True):
    n=len(SORU)+1
    assert len(sik)==5 and len(set(sik))==5 and (not sirali or sik==sorted(sik)),n
    assert v in sik and 'ABCDE'[sik.index(v)]==harf,(n,v,harf)
    SORU.append((metin,ek_,[f'{s}{birim}' for s in sik],harf,cozum))
    if senaryo:SENARYO.append(n)

def svg(w,h,g): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{g}</svg>'
def yazi(x,y,m,boy=11): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="{boy}" font-weight="700" fill="{KOYU}">{m}</text>'
def tablo(baslik,satirlar):
    return '<table class="tb"><tr>'+''.join(f'<th>{h}</th>' for h in baslik)+'</tr>'+''.join('<tr>'+''.join(f'<td>{h}</td>' for h in s)+'</tr>' for s in satirlar)+'</table>'
def noktalar():
    g='';x0=10
    for n in (1,2,3):
        k=n+2;a=14
        for i in range(k):
            for j in range(k):
                if i in(0,k-1) or j in(0,k-1): g+=f'<circle cx="{x0+i*a+4}" cy="{(5-k)*a+6+j*a}" r="4.2" fill="#1b8a5a"/>'
        g+=yazi(x0+(k-1)*a/2+4,86,f'{n}. şekil');x0+=(k-1)*a+40
    return svg(250,90,g)
def halkalar():
    g=''.join(f'<circle cx="{40+i*32}" cy="24" r="18" fill="none" stroke="#1b8a5a" stroke-width="4"/>' for i in range(3))
    g+=yazi(160,29,'• • •',13)
    return svg(200,48,g)
def karolar():
    g='';x0=4;a=15
    for n in (1,2,3):
        for i in range(n+2):
            for j in range(3):
                su=j==1 and 0<i<n+1
                g+=f'<rect x="{x0+i*a}" y="{4+j*a}" width="{a}" height="{a}" fill="{"#bfe0f5" if su else "#8fd0ae"}" stroke="{KOYU}" stroke-width="1"/>'
        g+=yazi(x0+(n+2)*a/2,64,f'n = {n}');x0+=(n+2)*a+18
    return svg(228,68,g)

# 1
v=sum([30]*8)-5*len(range(1,8))
ekle('Her biri 30 cm olan 8 ip parçası uç uca düğümlenerek tek bir ip yapılıyor. Her düğümde ipin toplam boyu 5 cm kısaldığına göre oluşan ip kaç cm’dir?',v,[200,205,210,215,240],'B','8 parça → 7 düğüm: 8 · 30 − 7 · 5 = 205')
# 2
def asansor(k):return k+4-7+5
v=tek(lambda k:asansor(k)==9,50)
ekle('Bir asansör bulunduğu kattan önce 4 kat yukarı çıkıyor, sonra 7 kat aşağı iniyor, sonra da 5 kat yukarı çıkıp 9. katta duruyor. Asansör başlangıçta kaçıncı kattaydı?',v,[3,4,5,7,11],'D','Sondan başla: 9 − 5 + 7 − 4 = 7')
# 3
gun=['Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi','Pazar']
g=2
for _ in range(100):g=(g+1)%7
ekle('Bugün günlerden Çarşamba ise 100 gün sonra hangi gün olur?',gun[g],['Cuma','Cumartesi','Pazar','Pazartesi','Salı'],'A','100 = 7 · 14 + 2; Çarşambadan 2 gün sonrası Cuma',sirali=False)
# 4
v=tek(lambda k:3*k+50==k+650)
ekle('Eşit kollu bir terazinin sol kefesinde 3 özdeş kavanoz ile 50 gramlık bir ağırlık, sağ kefesinde 1 kavanoz ile 650 gramlık ağırlık vardır. Terazi dengede olduğuna göre bir kavanoz kaç gramdır?',v,[200,220,250,280,300],'E','İki kefeden 1 kavanoz ve 50 g çıkar: 2 kavanoz = 600 g → 300 g')
# 5
t=[3]
while len(t)<25:t.append(t[-1]+4)
ekle('3, 7, 11, 15, … biçiminde aynı kuralla devam eden sayı dizisinin 25. terimi kaçtır?',t[-1],[95,99,103,107,111],'B','Artış 4: 3 + 24 · 4 = 99')
# 6
def ucret(n):return sum(3 if s<=20 else 2 if s<=50 else 1 for s in range(1,n+1))
v=tek(lambda n:ucret(n)==150)
ekle('Bir okulun yıl sonu dergisini çoğaltan Ece, fotokopicinin tablodaki fiyat listesine bakıyor. Her sayfa bulunduğu dilimin fiyatıyla hesaplanıyor. Ece toplam 150 TL ödediğine göre kaç sayfa çektirmiştir?',v,[70,72,75,78,80],'E','İlk 20 sayfa 60 TL, sonraki 30 sayfa 60 TL; kalan 30 TL → 30 sayfa. Toplam 80',True,tablo(['Sayfalar','Sayfa fiyatı'],[['1 – 20. sayfalar','3 TL'],['21 – 50. sayfalar','2 TL'],['51. sayfa ve sonrası','1 TL']]))
# 7
v=1+12*3   # her aydan en çok 3 kişi
assert math.ceil((v-1)/12)==3 and math.ceil(v/12)==4
ekle('Bir toplulukta kesinlikle en az 4 kişinin doğum günü aynı ayda olsun isteniyor. Bunun için toplulukta en az kaç kişi bulunmalıdır?',v,[25,36,37,48,49],'C','En kötü durum: her ayda 3 kişi → 36; 36 + 1 = 37')
# 8
@lru_cache(None)
def enaz(n,k):  # n bilet k kişiye: en büyük payın en küçük değeri
    if k==1:return n
    return min(max(i,enaz(n-i,k-1)) for i in range(n+1))
ekle('40 bilet 7 arkadaşa dağıtılacaktır. En çok bilet alan kişi <b>en az</b> kaç bilet almış olur?',enaz(40,7),[5,6,7,33,34],'B','40 = 7 · 5 + 5; herkese 5 verilirse 5 bilet artar, en çok alan en az 6 alır')
# 9
o=lambda a,b:3*a+b
v=tek(lambda x:o(x,6)==o(4,x),100)
ekle('a ◆ b = 3a + b işlemi tanımlanıyor. x ◆ 6 = 4 ◆ x eşitliğini sağlayan x sayısı kaçtır?',v,[0,1,2,3,4],'D','3x + 6 = 12 + x → 2x = 6 → x = 3')
# 10
isik=['Y']*45+['S']*5+['K']*40
t=600;v=0
while isik[(t+v)%len(isik)]!='Y':v+=1
assert isik[600%90]=='K'
ekle('Bir kavşaktaki trafik lambası sırasıyla 45 saniye yeşil, 5 saniye sarı, 40 saniye kırmızı yanıyor ve bu düzen hiç durmadan tekrar ediyor. Lamba saat 08.00’de yeşil yanmaya başlamıştır. Saat 08.10’da kavşağa gelen bir sürücü yeşil ışık için kaç saniye bekler?',v,[10,20,30,40,50],'C','Tur 90 sn; 600 = 90 · 6 + 60. Turun 60. saniyesi kırmızıdadır, yeşile 90 − 60 = 30 sn var',True)
# 11
v=next(t for t in range(1,100) if (32*t)%56==0)
ekle('32 dişli küçük çark ile 56 dişli büyük çark birbirini döndürüyor. Birbirine değen iki diş boyayla işaretleniyor. Bu iki diş ilk kez yeniden yan yana geldiğinde küçük çark kaç tur atmış olur?',v,[7,8,14,28,56],'A','EKOK(32, 56) = 224 diş; küçük çark 224 : 32 = 7 tur')
# 12
def say(n):
    k=n+2;return len({(i,j) for i in range(k) for j in range(k) if i in(0,k-1) or j in(0,k-1)})
assert [say(1),say(2),say(3)]==[8,12,16]
ekle('Noktalarla aşağıdaki kare çerçeveler aynı kuralla oluşturuluyor. 15. şekilde kaç nokta vardır?',say(15),[64,68,72,196,289],'A','8, 12, 16, …: artış 4 → 8 + 14 · 4 = 64',False,noktalar())
# 13
v=tek(lambda g:2**g*4==2**20,40)
ekle('Bir göle bırakılan nilüferin kapladığı alan her gün bir önceki günün 2 katına çıkıyor. Nilüfer, gölün yüzeyini 20. günün sonunda tamamen kaplıyor. Gözlem yapan Arda, gölün dörtte birinin kaplandığı günü merak ediyor. Bu kaçıncı günün sonudur?',v,[5,10,15,18,19],'D','Sondan başla: 20. gün tamamı, 19. gün yarısı, 18. gün dörtte biri',True)
# 14
p=0.03,0.11
def parca(kes):
    nok={f for c in kes for f in (c,0.5-c,0.5+c,1-c)}
    return len(nok)+1
ekle('Bir ip ortadan ikiye katlanıyor, sonra katlı hâliyle bir kez daha ortadan ikiye katlanıyor. Katlanmış ip, katlanma yerlerine ve uçlara denk gelmeyen iki farklı yerden, dört katı birden kesilecek biçimde makasla kesiliyor. İp toplam kaç parçaya ayrılır?',parca(p),[8,9,10,11,12],'B','4 kat ip 2 yerden kesilince ipte 4 · 2 = 8 kesim olur → 9 parça')
# 15
c=[(d,y) for d in range(21) for y in range(21) if d+y+3==20 and 8*d-3*y==92];assert len(c)==1;v=c[0][0]
ekle('20 soruluk bir bilgi yarışmasında puanlama tablodaki gibidir. Mert’in takımı 3 soruyu boş bırakmış ve yarışmayı 92 puanla bitirmiştir. Takım kaç soruyu doğru cevaplamıştır?',v,[9,10,11,12,13],'E','17 soru cevaplanmış. Hepsi doğru olsa 136 puan; her yanlış 11 puan eksiltir: 44 : 11 = 4 yanlış → 13 doğru',True,tablo(['Cevap','Puan'],[['Doğru','+8'],['Yanlış','−3'],['Boş','0']]))
# 16
@lru_cache(None)
def tur(k):
    if not any(k):return 0
    var=[i for i in range(len(k)) if k[i]]
    sec=list(combinations(var,2)) or [(var[0],)]
    return 1+min(tur(tuple(sorted(k[i]-(i in s) for i in range(len(k))))) for s in sec)
v=2*tur((2,)*7)
ekle('Bir ızgarada aynı anda en çok 2 dilim ekmek kızartılabiliyor. Her dilimin iki yüzü de kızaracaktır ve bir yüzün kızarması 2 dakika sürmektedir. 7 dilim ekmek en az kaç dakikada kızartılır?',v,[12,13,14,15,16],'C','14 yüz var, her seferde 2 yüz → 7 sefer · 2 = 14 dakika (dilimler sırayla çevrilir)')
# 17
d=[4,1,7,3,9];v=sum(d[i%5] for i in range(63))
ekle('4, 1, 7, 3, 9, 4, 1, 7, 3, 9, … biçiminde aynı sırayla tekrar eden dizinin ilk 63 teriminin toplamı kaçtır?',v,[296,300,304,308,312],'B','Bir tur 5 terim, toplamı 24. 63 = 5 · 12 + 3 → 12 · 24 + (4 + 1 + 7) = 300')
# 18
def anahtar(n):
    perms=list(permutations(range(n)))
    @lru_cache(None)
    def f(S):  # S: hâlâ mümkün eşleşmeler (bit kümesi)
        if S&(S-1)==0:return 0
        best=99
        # simetri: aynı bölünme büyüklüğünü veren denemeleri bir kez incele
        gor=set()
        for m in M:
            e=S&m;h=S&~m
            if not e or not h or e in gor:continue
            gor.add(e)
            if 1+f(h)>=best:continue
            best=min(best,1+max(f(h),f(e)))
        return best
    M=[sum(1<<t for t,p in enumerate(perms) if p[i]==j) for i in range(n) for j in range(n)]
    return f((1<<len(perms))-1)
assert [anahtar(n) for n in (2,3,4)]==[1,3,6]
def anahtar_kural(n):
    # her denemede rakip "uymadı" diyebildiği sürece öyle der: k anahtar için k-1 deneme
    return sum(k-1 for k in range(1,n+1))
assert all(anahtar(n)==anahtar_kural(n) for n in (2,3,4,5))
ekle('Bir okul görevlisinin elinde 6 kilitli dolap ve bu dolapların 6 anahtarı vardır; ancak hangi anahtarın hangi dolaba ait olduğunu bilmiyor. Bir deneme, bir anahtarı bir kilitte denemektir. En şanssız durumda bile bütün anahtarların yerini kesin olarak belirlemek için en az kaç deneme yeterlidir?',anahtar_kural(6),[15,16,18,21,36],'A','İlk anahtar için en çok 5 deneme (uymazsa sonuncusudur), sonra 4, 3, 2, 1 → 15',True)
# 19
def zincir(n,dis=5,kal=0.5):
    ic=dis-2*kal;sol=0.0;ilk=sol
    for _ in range(n-1):sol+=ic   # her halka bir öncekinin iç kenarına asılır
    return round(sol+dis-ilk)
ekle('Dış çapı 5 cm, halka kalınlığı 0,5 cm olan 12 özdeş halka, şekildeki gibi iç içe geçirilip gergin bir zincir yapılıyor. Zincirin uçtan uca uzunluğu kaç cm’dir?',zincir(12),[44,46,48,49,60],'D','İlk halka 5 cm; sonraki her halka 5 − 2 · 0,5 = 4 cm ekler → 5 + 11 · 4 = 49',False,halkalar())
# 20
def karo(n):return sum(not(j==1 and 0<i<n+1) for i in range(n+2) for j in range(3))
v=tek(lambda n:n>0 and karo(n)==80)
ekle('Bir bahçe düzenlemesinde, tek sıra hâlindeki n tane kare su karosunun çevresi şekildeki gibi yeşil karolarla kuşatılıyor. Ustanın elindeki 80 yeşil karonun tamamı kullanılırsa sıraya kaç su karosu dizilmiş olur?',v,[34,36,37,40,74],'C','n = 1, 2, 3 için 8, 10, 12 karo: 8 + (n − 1) · 2 = 80 → n = 37',True,karolar())
# 21
@lru_cache(None)
def icilen(dolu,bos):  # içilebilecek en çok şişe (her sıra denenir)
    s=[0]
    if dolu:s.append(1+icilen(dolu-1,bos+1))
    if bos>=4:s.append(icilen(dolu+1,bos-4))
    return max(s)
v=icilen(25,0);assert v==33
ekle('Bir büfe, 4 boş meyve suyu şişesi getirene 1 dolu şişe veriyor. Bu büfeden 25 şişe meyve suyu satın alan Emre, boşalan şişeleri de değiştirerek <b>en çok</b> kaç şişe meyve suyu içebilir?',v,[29,30,31,32,33],'E','25 boş → 6 şişe (1 boş artar); 7 boş → 1 şişe (3 boş artar); 4 boş → 1 şişe. 25 + 6 + 1 + 1 = 33',True)
# 22
b=1
for _ in range(75):b=b*3%10
ekle('3 sayısının kendisiyle art arda çarpılmasıyla elde edilen 3, 9, 27, 81, 243, … dizisinde 75. sayının birler basamağı kaçtır?',b,[1,3,7,8,9],'C','Birler basamağı 3, 9, 7, 1 diye 4’lü tekrar eder. 75 = 4 · 18 + 3 → 3. sırada 7')
assert b==pow(3,75,10)
# 23
v=next(n for n in range(1,200) if 300+20*n<45*n)
ekle('Spor salonuna yazılacak olan Selin iki seçenekten birini seçecektir. Selin, yıl içinde salona en az kaç kez giderse üyelikli seçenek daha ucuza gelir?',v,[10,11,12,13,14],'D','Her girişte 45 − 20 = 25 TL kazanç. 12 girişte 300 TL ile eşitlenir; 13. girişten itibaren ucuz',True,tablo(['Seçenek','Kayıt ücreti','Her giriş'],[['Üyelikli','300 TL','20 TL'],['Üyeliksiz','—','45 TL']]))
# 24
u=lambda a,b:2*a-b if a>=b else a+b
s=[x for x in range(1,1000) if u(x,5)==9];assert s==[4,7]
ekle('Pozitif tam sayılarda a ▲ b işlemi “a ≥ b ise 2a − b, a &lt; b ise a + b” kuralıyla tanımlanıyor. x ▲ 5 = 9 eşitliğini sağlayan x pozitif tam sayılarının toplamı kaçtır?',sum(s),[7,11,14,16,18],'B','x ≥ 5: 2x − 5 = 9 → x = 7. x &lt; 5: x + 5 = 9 → x = 4. Toplam 11')
# 25
def mak(x):return x//2 if x%2==0 else x+5
s=[x for x in range(1,5000) if mak(mak(mak(x)))==8];assert s==[1,12,22,27,64]
ekle('Bir sayı makinesi, içine atılan pozitif tam sayı çiftse ikiye bölüyor, tekse 5 ekliyor. Bir sayı bu makineden art arda 3 kez geçirilince 8 elde ediliyor. Başlangıçtaki pozitif tam sayı kaç farklı değer alabilir?',len(s),[5,6,7,8,9],'A','Sondan geriye: 8 ← 16, 3; bunlar ← 32, 11, 6; bunlar ← 64, 27, 22, 12, 1 → 5 değer')
# 26
def salyangoz():
    h=0;g=0
    while True:
        g+=1;h+=5
        if h>=20:return g
        h-=3
ekle('20 metre derinliğindeki bir kuyunun dibindeki salyangoz her gündüz 5 metre tırmanıyor, her gece 3 metre geri kayıyor. Kuyunun ağzına ulaşınca bir daha kaymıyor. Salyangoz kaçıncı günün gündüzünde kuyudan çıkar?',salyangoz(),[5,6,7,8,9],'E','Her tam günde 2 m ilerler. 8 gün sonunda 16 m’dedir; 9. gündüz 5 m tırmanıp çıkar',True)
# 27
def guvenli(k):  # toplamı 31 olmayan k kart seçilebilir mi (çiftlerden en çok birer kart)
    ciftler=[(a,31-a) for a in range(1,16)]
    assert sorted(x for c in ciftler for x in c)==list(range(1,31))
    return k<=len(ciftler)
v=next(k for k in range(1,31) if not guvenli(k))
ekle('1’den 30’a kadar numaralanmış 30 kart bir torbaya atılıyor. Numaraları toplamı 31 olan iki kartın kesinlikle çekilmiş olması için torbadan bakmadan en az kaç kart çekilmelidir?',v,[2,13,14,15,16],'E','(1, 30), (2, 29), …, (15, 16): 15 çift. En kötü durumda her çiftten bir kart gelir; 16. kart bir çifti tamamlar')
# 28
ucretler={b*900+k*500:(b,k) for b in range(12) for k in range(12) if 45*b+20*k>=130}
v=min(ucretler);assert v==2700 and ucretler[v]==(3,0)
ekle('130 kişilik bir gezi kafilesi, tablodaki iki araç türünden kiralayacaktır. Her türden istenen sayıda araç tutulabiliyor ve araçların tam dolması gerekmiyor. Herkesin yolculuk edebilmesi için <b>en az</b> kaç TL kira ödenir?',v,[2700,2800,2900,3200,3500],'A','Büyük araç sayısı 3, 2, 1, 0 iken gereken küçük araç 0, 2, 5, 7 → 2700, 2800, 3400, 3500 TL. En azı 2700 TL',True,tablo(['Araç','Kişi sayısı','Kira'],[['Büyük','45','900 TL'],['Küçük','20','500 TL']]))
# 29
def odenir(p):
    t={0}
    for x in p:t|={a+x for a in t}
    return all(a in t for a in range(1,50))
v=next(k for k in range(1,60) if any(odenir(p) for p in __import__('itertools').combinations_with_replacement((1,5,10,20),k)))
assert odenir((1,1,1,1,5,10,10,20))
ekle('Bir kermeste kasaya bakan Zeynep, 1 TL’den 49 TL’ye kadar <b>her</b> tam sayı tutarı, üstünü almadan ödeyebilecek biçimde yanında 1, 5, 10 ve 20 TL’lik para bulundurmak istiyor. Zeynep’in yanında en az kaç tane para olmalıdır?',v,[6,7,8,9,10],'C','4 TL için dört tane 1 TL gerekir. Kalanlar: 5, 10, 10, 20 → toplam 8 para (7 para yetmez)',True)
# 30
def oyun(a,b,c):
    p=[a,b,c]
    for k in range(3):
        for i in range(3):
            if i!=k:
                m=p[i];p[i]+=m;p[k]-=m
        if min(p)<0:return None
    return p
s=[(a,b,120-a-b) for a in range(121) for b in range(121-a) if oyun(a,b,120-a-b)==[40,40,40]]
assert s==[(65,35,20)]
ekle('Ali, Berk ve Can kartlarıyla bir oyun oynuyor. Her turu kaybeden, diğer iki oyuncunun her birine o anda sahip oldukları kart sayısı kadar kart veriyor. İlk turu Ali, ikinci turu Berk, üçüncü turu Can kaybediyor ve sonunda her birinin 40 kartı oluyor. Ali oyuna kaç kartla başlamıştır?',s[0][0],[20,35,40,65,70],'D','Sondan başla (A, B, C): 40, 40, 40 ← 20, 20, 80 ← 10, 70, 40 ← 65, 35, 20',True)
assert len(SORU)==30 and len(SENARYO)==12,SENARYO
harf=''.join(z[3] for z in SORU);say=Counter(harf)
assert set(say.values())=={6} and not any(h*3 in harf for h in 'ABCDE'),(say,harf)
print(say,harf)

CSS='''
:root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--mavi-a:#1fa463;--turuncu:#1fa463;--turuncu-y:#12704a;--turuncu-z:#edf8f2;
--zemin:#fff;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f;--metin:#14291f;--ikincil:#4b6658}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
.serit{font-size:12px;line-height:17px;margin-bottom:8px}
.sorular{column-rule-color:var(--kenar);font-size:12.8px;line-height:1.4}
.soru{margin:0;padding-bottom:14px}.soru p{margin:0 0 4px}
.siklar{grid-template-columns:repeat(5,1fr);margin-top:5px}.sik{white-space:nowrap}.siklar.gunler{display:flex;flex-wrap:wrap;gap:2px 14px}
.tb+.siklar{font-size:12px}
.tb{margin:5px auto 7px;border-collapse:collapse;font-size:12.5px}
.tb td,.tb th{border:1px solid var(--kenar);padding:2px 14px;text-align:center}
.tb th{background:var(--mz2)}.tb td:first-child{text-align:left}
.soru svg{display:block;margin:4px auto 2px;max-width:100%}
.anahtar{width:calc(100% - 2px)}.anahtar th,.anahtar td{border-color:#8cbfa6}
.cozumler{font-size:11.6px;line-height:17px}.cozum{margin-bottom:6px}
'''
KIRLAR=()
s=''.join(('<div style="break-after:column"></div>' if i in KIRLAR else '')
  +f'<div class="soru"><span class="no">{i}</span><p>{m}</p>{e}<div class="siklar{" gunler" if "Cuma" in sik else ""}">'+''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h,o in zip('ABCDE',sik))+'</div></div>'
  for i,(m,e,sik,_,_) in enumerate(SORU,1))
tb='<table class="anahtar">'+''.join('<tr>'+''.join(f'<th>{i+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{SORU[i+j][3]}</td>' for j in range(10))+'</tr>' for i in (0,10,20))+'</table>'
cz=''.join(f'<div class="cozum"><b>{i}.</b> {z[4]}</div>' for i,z in enumerate(SORU,1))
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Rutin Olmayan Problemler</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Rutin Olmayan Problemler – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
   '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Rutin Olmayan Problemler</h1>'
   '<div class="alt">Kesme ve aralık&nbsp;• Periyodik durumlar&nbsp;• Örüntüler&nbsp;• Tersten çözme&nbsp;• Tablo okuma&nbsp;• En az, en çok&nbsp;• Tartma ve taşıma</div></div></div>'
   '<div class="bilgi"><span>Adı Soyadı:</span><span>Sınıf:</span><span>No:</span><span>Süre: 50 dk</span></div>'
   '<div class="serit">Bu test <b>30 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. Önce <b>Rutin Olmayan Problemler Konu Özetini</b> gözden geçirmen önerilir.</div>'
   '<div class="bolum">RUTİN OLMAYAN PROBLEMLER <span class="t">(Sorular 1–30)</span></div>'
   f'<div class="sorular">{s}</div><div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tb}<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cz}</div></body></html>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
