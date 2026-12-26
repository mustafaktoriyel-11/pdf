"""TYT Rutin Olmayan Problemler konu özeti (yeni düzen: sayfa başına bir konu). Kullanım: python3 uret.py -> konu-ozeti.html"""
import os
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-rutin-olmayan-problemler-konu-ozeti'
KIRMIZI,YESIL,KOYU='#d02a2a','#12894f','#0f5c3a'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
ek=lambda a,b,e:f'<span style="white-space:nowrap">{fr(a,b)}{e}</span>'
YOK,VAR=f'<b style="color:{KIRMIZI}">✗</b>',f'<b style="color:{YESIL}">✓</b>'

def ornek(no,soru,cozum,cevap):
    return f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p><div class="y">{"<br>".join(cozum)}<div class="cv">{cevap}</div></div></div>'
def hata(durum,yanlis,dogru):
    return f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}</div><div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>'
def kutu(no,ad,ust,o1,o2,h_):
    return f'<div class="kutu"><div class="bas">{no}. {ad}</div><div class="ic">{ust}<div class="iki">{o1}{o2}</div>{h_}</div></div>'

def yazi(x,y,m,boy=13,renk=KOYU,kalin=700):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="{boy}" font-weight="{kalin}" fill="{renk}">{m}</text>'
def svg(w,h,g): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{g}</svg>'
def cizgi(d,k=1.4,renk=KOYU): return f'<path d="{d}" fill="none" stroke="{renk}" stroke-width="{k}"/>'
def kare(x,y,w,h,dolgu='#fff'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{dolgu}" stroke="{KOYU}" stroke-width="1.4"/>'
def tablo(satirlar,baslik=None):
    b='<tr>'+''.join(f'<th>{h}</th>' for h in baslik)+'</tr>' if baslik else ''
    return '<table class="tb">'+b+''.join('<tr>'+''.join(f'<td>{h}</td>' for h in s)+'</tr>' for s in satirlar)+'</table>'
def ust(kural,*p): return f'<div class="ust"><div class="kural">{kural}</div>{"".join(p)}</div>'



# ===== yeni düzen: sayfa başına bir konu (kaynak/DEVIR-OZET-YENILEME.md) =====
import sys, itertools, re
from fractions import Fraction as Q
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
import ayt_ozet as A
import ozet_yeni as YN
RENK = {'#0f5c3a': '#0b1a7a', '#1b8a5a': '#1e3fd8', '#8fd0ae': '#aebcf5', '#edf8f2': '#eef1ff', '#d4efe1': '#dfe5ff',
        '#cdebdc': '#dfe5ff', '#cfd8d3': '#d5d9ea', '#9cc7b3': '#a9b5e8', '#12894f': '#1e3fd8'}
def boya(s):
    for a, b in RENK.items():
        s = s.replace(a, b)
    return s.replace('<b style="color:#1e3fd8">✓', '<b style="color:#12894f">✓')
KUTU = {}
def ornek(no, soru, cozum, cevap):
    return (f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p><div class="y">'
            + ''.join(f'<div>{c}</div>' for c in cozum) + f'<div class="cv">{cevap}</div></div></div>')
def hata(durum, yanlis, dogru):
    return (durum, yanlis, dogru)
def _kaydet(no, ad, kural, ust, o1, o2, h):
    KUTU[no] = (ad, kural, ust, o1, o2, h)
    return ''

def kutu(no, ad, ust, o1, o2, h):
    return _kaydet(no, ad, '', ust, o1, o2, h)
def ust(kural, *p):
    return f'<div class="kural">{kural}</div>' + ''.join(p)
# ---------- 1. Kesme, aralık, basamak ----------
def cubuk():
    g=kare(20,26,320,18,'#8fd0ae')
    for i in range(1,4): g+=cizgi(f'M{20+i*80} 18V52',2.4,KIRMIZI)
    for i in range(4): g+=yazi(60+i*80,70,f'{i+1}. parça',12)
    g+=yazi(180,12,'3 kesim → 4 parça',12.5)
    return svg(360,76,g)
U1=ust('Parçayı değil, gerekiyorsa <b>kesimi ya da aralığı</b> say.',cubuk(),
 '<table class="tb ikili"><tr><td>Çubuk kesme</td><td class="v">kesim = parça − 1</td><td>Kapalı çevre</td><td class="v">ağaç = aralık</td></tr>'
 '<tr><td>İki ucu dikili yol</td><td class="v">ağaç = aralık + 1</td><td>1. kattan n. kata</td><td class="v">n − 1 kat arası</td></tr></table>')
assert (6-1)*4==20
assert 54//3*7==126 and 54%3==0
assert len(range(0,121,10))==13
B1=kutu(1,'Kesme, Aralık ve Basamak',U1,
 ornek(1,'Bir tahta 6 parçaya ayrılacaktır. Her kesim 4 dakika sürdüğüne göre iş kaç dakikada biter?',['6 parça → 5 kesim','5 · 4 = 20'],'20 dakika'),
 ornek(2,'Kat araları eşit bir binada zeminden 3. kata 54 basamakla çıkılıyor. Zeminden 7. kata kaç basamak vardır?',['Bir kat arası 54 : 3 = 18','7 · 18'],'126 basamak'),
 hata('120 m yolun iki ucu dahil, 10 m arayla ağaç','120 : 10 = 12','12 + 1 = 13'))

# ---------- 2. Periyodik durumlar ----------
dizi=['K','K','B','B','B','M']
U2=ust('Tekrar eden durumda <b>bir turun uzunluğunu</b> bul.<br>n. eleman için n’yi tura böl ve <b>kalana</b> bak. Kalan 0 ise turun sonuncusudur.<br>Farklı aralıkla tekrarlayanlar <b>EKOK</b> kadar sonra yine birlikte olur.',
 '<div class="ip">Günlerde tur <b>7</b>, saat kadranında <b>12</b>, tam günde <b>24</b> saattir.</div>')
from math import lcm
assert lcm(12,18)==36
assert (dizi*20)[99]=='B' and 100%6==4
gun=['Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi','Pazar']
assert gun[(1+9*3)%7]=='Pazartesi'
B2=kutu(2,'Periyodik Durumlar',U2,
 ornek(1,'Biri 12, öteki 18 dakikada bir çalan iki zil 09.00’da birlikte çalıyor. Bundan sonra ilk kez saat kaçta birlikte çalar?',['EKOK(12, 18) = 36','09.00 + 36 dakika'],'09.36'),
 ornek(2,'Bir dizide 2 kırmızı, 3 beyaz, 1 mavi boncuk aynı sırayla tekrar ediyor. 100. boncuk hangi renktir?',['Tur 6 boncuk, 100 = 6 · 16 + 4','Turun 4. boncuğu'],'Beyaz'),
 hata('3 günde bir nöbet; ilki Salı. 10. nöbet?','10 · 3 = 30 gün sonra','9 · 3 = 27 gün sonra: Pazartesi'))

# ---------- 3. Örüntüler ----------
def kibrit():
    g=''; x0=12
    for n in (1,2,3):
        w=34
        def c(x1,y1,x2,y2): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#1b8a5a" stroke-width="3.4" stroke-linecap="round"/>'
        for i in range(n):
            x=x0+i*w; g+=c(x+4,8,x+w-4,8)+c(x+4,42,x+w-4,42)
        for i in range(n+1): g+=c(x0+i*w,12,x0+i*w,38)
        g+=yazi(x0+n*w/2,66,f'{3*n+1} çöp',12.5)
        x0+=n*w+62
    return svg(352,74,g)
U3=ust('İlk birkaç adımı say. Artış sabitse:<br><b>n. adım = ilk adım + (n − 1) · artış</b>',kibrit(),
 '<div class="ip">Kareler yan yana dizildiğinde ortak kenar <b>bir kez</b> sayılır: her yeni kare 3 çöp ekler.</div>')
assert [len({e for i in range(n) for e in [(i,0,'y'),(i,1,'y'),(i,0,'d'),(i+1,0,'d')]}) for n in (1,2,3,20)]==[4,7,10,61]
assert min(m for m in range(1,99) if 6+4*(m-1)>=50)==12
B3=kutu(3,'Sayı ve Şekil Örüntüleri',U3,
 ornek(1,'Yukarıdaki düzenle yan yana 20 kare yapmak için kaç kibrit çöpü gerekir?',['İlk 4, artış 3','4 + 19 · 3'],'61 çöp'),
 ornek(2,'Tek masaya 6 kişi oturuyor. Uç uca eklenen her masa 4 kişilik yer açıyor. 50 kişi için en az kaç masa gerekir?',['6 + (n − 1) · 4 ≥ 50','n ≥ 12'],'12 masa'),
 hata('Yan yana 20 kare için çöp sayısı','20 · 4 = 80','4 + 19 · 3 = 61'))

# ---------- 4. Tersten çözme ----------
def akis():
    g=''
    for x,m in ((10,'x'),(170,'3x'),(330,'25')): g+=kare(x,30,60,30,'#edf8f2')+yazi(x+30,50,m,14)
    for x,a,b in ((70,'· 3',': 3'),(230,'− 8','+ 8')):
        g+=cizgi(f'M{x+8} 38H{x+92}')+cizgi(f'M{x+84} 33L{x+92} 38L{x+84} 43')+yazi(x+50,24,a,13)
        g+=cizgi(f'M{x+92} 54H{x+8}',1.4,KIRMIZI)+cizgi(f'M{x+16} 49L{x+8} 54L{x+16} 59',1.4,KIRMIZI)+yazi(x+50,76,b,13,KIRMIZI)
    return svg(400,84,g)
U4=ust('Son durum belliyse <b>sondan başla</b>: işlem sırasını ters çevir, her işlemin de tersini yap.<br>Toplama ↔ çıkarma, çarpma ↔ bölme, yarısını alma ↔ 2 ile çarpma',akis(),
 '<div class="ip">Bulduğun başlangıç değerini işlemlere <b>baştan sokup</b> kontrol et.</div>')
assert (7*4+6)/2==17
def bak(n):
    for _ in range(3): n=2*n-5
    return n
assert bak(10)==45
assert 11*3-8==25
B4=kutu(4,'Tersten Çözme',U4,
 ornek(1,'Bir sayı 4 ile çarpılıp 6 ekleniyor, sonuç 2’ye bölününce 17 çıkıyor. Bu sayı kaçtır?',['17 · 2 = 34','34 − 6 = 28'],'28 : 4 = 7'),
 ornek(2,'Bir kavanozdaki boncuklar her adımda 2 katına çıkarılıp ardından 5 tanesi alınıyor. 3 adım sonra 45 boncuk varsa başta kaç boncuk vardı?',['(45+5) : 2 = 25','(25+5) : 2 = 15','(15+5) : 2 = 10'],'10 boncuk'),
 hata('3 katının 8 eksiği 25 olan sayı','25 : 3 + 8','(25 + 8) : 3 = 11'))

# ---------- 5. Tablo ve kural okuma ----------
U5=ust('Yeni tanımlanan işlemde harflerin sayıları <b>verilen sırayla</b> yaz; önce parantez.<br>Tarifede dilimin <b>nereden başladığına</b> bak.<br>Puanlamada doğru ve yanlışı ayrı hesapla.',
 tablo([['İlk 2 saat (toplam)','60 TL'],['Sonraki her saat','25 TL']],['Otopark süresi','Ücret']))
st=lambda a,b:a*b-a+b
assert st(st(2,3),4)==25 and st(5,3)==13 and st(3,5)==17
assert 60+(5-2)*25==135
B5=kutu(5,'Tablo ve Kural Okuma',U5,
 ornek(1,'a ★ b = a · b − a + b olduğuna göre (2 ★ 3) ★ 4 kaçtır?',['2 ★ 3 = 6 − 2 + 3 = 7','7 ★ 4 = 28 − 7 + 4'],'25'),
 ornek(2,'Yukarıdaki tarifeye göre aracını 5 saat bırakan biri kaç TL öder?',['İlk 2 saat 60 TL','Kalan 3 saat: 3 · 25 = 75'],'60 + 75 = 135 TL'),
 hata('a ★ b = a · b − a + b ise 5 ★ 3','15 − 3 + 5 = 17','15 − 5 + 3 = 13'))

# ---------- 6. En az / en çok ----------
U6=ust('<b>“Kesinlikle / garanti”</b> deniyorsa en şanssız durumu düşün:<br>istenen olmadan alınabilecek <b>en çok sayıyı bul, 1 ekle</b>.',
 '<div class="ip">Bir sayının <b>en büyük</b> olması için ötekiler olabildiğince <b>küçük</b>, en küçük olması için ötekiler olabildiğince büyük seçilir.</div>')
from itertools import combinations, product
def garanti(stok,kosul):
    return 1+max(sum(c) for c in product(*[range(s+1) for s in stok]) if not kosul(c))
assert garanti((5,7,9),lambda c:max(c)>=3)==7
assert max(c[-1] for c in combinations(range(1,31),5) if sum(c)==30)==20
assert garanti((5,5,5),lambda c:max(c)>=2)==4
B6=kutu(6,'En Az / En Çok',U6,
 ornek(1,'Torbada 5 kırmızı, 7 mavi, 9 yeşil bilye var. Aynı renkten 3 bilyeyi garantilemek için bakmadan en az kaç bilye çekilmelidir?',['En kötü: her renkten 2 tane','2 + 2 + 2 = 6'],'6 + 1 = 7'),
 ornek(2,'Toplamları 30 olan birbirinden farklı 5 pozitif tam sayının en büyüğü en çok kaçtır?',['Ötekiler: 1, 2, 3, 4','30 − 10'],'20'),
 hata('3 renk, her birinden 5 bilye. Aynı renkten 2 bilye?','2 çekmek yeter','3 + 1 = 4'))

# ---------- 7. Tartma, taşıma, geçiş ----------
U7=ust('<b>Terazi:</b> iki kefeden aynı cisimleri çıkarmak dengeyi bozmaz; bir cismin yerine dengi konabilir.<br><b>Taşıma:</b> bölüm tam çıkmazsa sefer sayısı <b>yukarı</b> yuvarlanır.<br><b>Geçiş:</b> aracı geri getirecek birini hesaba kat; gidiş ve dönüş ayrı geçiştir.',
 '<div class="ip">Yük taşıyan kişi de araca biniyorsa ağırlığını <b>kapasiteden düş</b>.</div>')
kup=6/2; assert 3*(2*kup+1)==21
def gecis():
    bas=(2,2,0); gor={bas}; sira=[bas]; adim=0
    while (0,0,1) not in sira:
        yeni=[]
        for y,c,k in sira:
            yy,cc=(y,c) if k==0 else (2-y,2-c)
            for dy,dc in ((1,0),(0,1),(0,2)):
                if dy<=yy and dc<=cc:
                    s=(y-dy,c-dc,1) if k==0 else (y+dy,c+dc,0)
                    if s not in gor: gor.add(s);yeni.append(s)
        sira=yeni;adim+=1
    return adim
assert gecis()==9
assert -(-37//((300-60)//40))==7
B7=kutu(7,'Tartma, Taşıma ve Geçiş',U7,
 ornek(1,'Dengedeki terazilerde 2 küp = 6 bilye, 1 silindir = 2 küp + 1 bilyedir. 3 silindir kaç bilyeye denktir?',['1 küp = 3 bilye','1 silindir = 7 bilye'],'3 · 7 = 21 bilye'),
 ornek(2,'2 yetişkin ve 2 çocuk, 1 yetişkin ya da en çok 2 çocuk alan tek kayıkla karşıya geçecek. Herkes kürek çekebiliyor. En az kaç geçiş gerekir?',['2 çocuk gider, biri döner,','yetişkin gider, öteki çocuk döner','Her yetişkine 4, sonda 1 geçiş'],'2 · 4 + 1 = 9'),
 hata('300 kg’lık asansör, 60 kg görevli, 37 tane 40 kg koli','37 : 6 → 6 sefer','6 sefer + 1 koli → 7 sefer'))

# ---------- 8. Sık tuzaklar ----------
def parcalar():
    g=''.join(kare(25+i*40,8,40,18,'#8fd0ae') for i in range(5))
    for i in range(1,5): g+=cizgi(f'M{25+i*40} 3V31',2.4,KIRMIZI)
    return svg(250,38,g)
T1=parcalar()
T2=svg(250,48,''.join(kare(35+i*30,4,30,22,'#8fd0ae' if i==5 else '#fff')+yazi(50+i*30,43,str(i+1),12) for i in range(6)))
T3=svg(250,48,cizgi('M35 14H215')+''.join(f'<circle cx="{35+i*60}" cy="14" r="7" fill="#1b8a5a"/>' for i in range(4))+''.join(yazi(65+i*60,40,'3 sn',12) for i in range(3)))
import math
def cevre():
    g='<circle cx="125" cy="40" r="30" fill="none" stroke="#0f5c3a" stroke-width="1.4"/>'
    for i in range(16):
        a=i*math.pi/8; g+=f'<circle cx="{125+30*math.cos(a):.1f}" cy="{40+30*math.sin(a):.1f}" r="4" fill="#1b8a5a"/>'
    return svg(250,80,g)
T4=cevre()
assert 20//4-1==4
assert (list(range(1,7))*10)[59]==6
assert 9/(4-1)*(8-1)==21
assert len({x%80 for x in range(0,81,5)})==16
def tuzak(ad,soru,sekil,yanlis,dogru):
    return f'<div class="tz"><b class="et">{ad}</b><p>{soru}</p>{sekil}<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>'
B8=('<div class="kutu"><div class="bas">8. Sık Tuzaklar</div><div class="dort">'
  +tuzak('Parça mı, kesim mi?','20 m ip 4 m’lik parçalara kaç kesimle ayrılır?',T1,'20 : 4 = 5','5 − 1 = 4')
  +tuzak('Kalan 0','6’lı turda 60. eleman turun kaçıncısıdır?',T2,'Kalan 0 → 1. eleman','Kalan 0 → 6. (sonuncu)')
  +tuzak('Çalma sayısı, aralık sayısı','Bir duvar saati 4 kez 9 saniyede çalıyor. 8 kez kaç saniyede çalar?',T3,'9 · 2 = 18','7 aralık · 3 = 21')
  +tuzak('Açık mı, kapalı mı?','Çevresi 80 m olan bahçeye 5 m arayla kaç ağaç dikilir?',T4,'80 : 5 + 1 = 17','80 : 5 = 16')
  +'</div></div>')

if 8 not in KUTU:
    d = B8[B8.index('<div class="dort">'):]
    while d.count('</div>') > d.count('<div'):
        d = d[:d.rfind('</div>')]
    KUTU[8] = ('Sık Tuzaklar', 'Bu dört tuzağa sınavda çok düşülür; ✗ yanlış, ✓ doğru.', d, '', '', None)
# Problem özetleri yeşil temalıdır (ortak dosyalara dokunmadan, yalnız bu özet için)
RENK.clear()
YESIL_CSS = """<style>:root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--mavi-a:#1fa463;--zemin:#fbfffd;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}.formul{border-color:#b4ddc8}
.ust-k .tb td,.ust-k .tb th,.tb td,.tb th{border-color:#c3e4d3}</style>"""
def yesile(klasor):
    yol = os.path.join(klasor, 'konu-ozeti.html')
    h = open(yol, encoding='utf-8').read()
    h = h.replace('</style></head>', '</style>' + YESIL_CSS + '</head>')
    h = re.sub(r'<meta name="ust-yazi" content="([^"]*)">', lambda m: f'<meta name="ust-yazi" content="<span style=\'color:#0f5c3a\'>{m.group(1)}</span>">', h)
    open(yol, 'w', encoding='utf-8').write(h)

def sayfa(n, neden, dene, nedeni='', on=''):
    ad, kural, ust, o1, o2, h = KUTU[n]
    alt = YN.denemeler(*dene)
    if h:
        alt += YN.sik_hata(h[0], nedeni, h[1], h[2])
    return A.kutu(n, ad, kural, on + boya(ust) + YN.neden(neden), boya(o1), boya(o2), alt)

# ---------- cevap denetimi (Sen dene) ----------
assert (11-1)*6 == 60 and 12/3*6 == 24
assert 14 % 7 == 0 and 'ABCDE'[(43-1) % 5] == 'C' and __import__('math').lcm(4,6,10) == 60
assert 3+9*4 == 39 and max(n for n in range(1,50) if 3*n+1 <= 40) == 13 and sum(range(12,41,2)) == 390 and len(range(12,41,2)) == 15
assert 5*9+3 == 48 and (5+7)*3-6 == 30
x = 52
for _ in range(3): x = x//2 - 2
assert x == 3
assert 4*2-4+2 == 6 and 60+25 == 85 and 4*22-8 == 80
assert max(min(c) for c in itertools.combinations(range(1,40),4) if sum(c) == 40) == 8
assert 4*6//2 == 12 and -(-50//(400//30)) == 4 and 3*4+1 == 13
assert 30//5-1 == 5 and (49-1) % 7 + 1 == 7 and 4/2*5 == 10

EKCSS = """<style>.ust-k svg{display:block;margin:0 auto;max-width:100%}.ust-k .ip{margin:0 8px;text-align:center;font-size:13px;line-height:19px;background:var(--mz1);border-radius:6px;padding:4px 10px}.ust-k .tb{margin:0 auto}.ust-k .tb td,.ust-k .tb th{border-color:var(--kenar);height:23px;padding:1px 14px;font-size:13px}.ust-k .tb td:last-child{font-weight:700;color:var(--lacivert)}.dort{display:grid;grid-template-columns:1fr 1fr;align-self:stretch}.tz{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center;padding:8px 10px;font-size:13px}.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}.tz p{margin:0;line-height:18px}.tz .s{font-weight:700}.tz .nd{color:#4a5280;font-size:11.5px}.tz svg{margin:0}.baslik-kutusu h1{font-size:17px;line-height:23px}.baslik-kutusu .alt{font-size:10.5px;line-height:14px}.ust-k .tb.ikili td{padding:1px 9px;text-align:left}.ust-k .tb.ikili td.v{font-weight:700;color:var(--lacivert)}</style>"""

S = [
sayfa(1, 'Hiç kesmeden 1 parça vardır; her kesim parça sayısını 1 artırır.',
  [('Bir çubuk 5 kesimle kaç parçaya ayrılır?','6'),
   ('Yolun iki ucu dahil toplam 11 direk dikilmiştir. Yol kaç m’dir?<svg width="360" height="66" viewBox="0 0 360 66" style="display:block;margin:3px auto 1px;font-family:inherit"><line x1="30" y1="46" x2="195" y2="46" stroke="#0f5c3a" stroke-width="2"/><line x1="265" y1="46" x2="330" y2="46" stroke="#0f5c3a" stroke-width="2"/><text x="230" y="50" text-anchor="middle" font-size="18" font-weight="700" fill="#0f5c3a">…</text><line x1="30" y1="14" x2="30" y2="46" stroke="#1b8a5a" stroke-width="5"/><line x1="80" y1="14" x2="80" y2="46" stroke="#1b8a5a" stroke-width="5"/><line x1="130" y1="14" x2="130" y2="46" stroke="#1b8a5a" stroke-width="5"/><line x1="180" y1="14" x2="180" y2="46" stroke="#1b8a5a" stroke-width="5"/><line x1="280" y1="14" x2="280" y2="46" stroke="#1b8a5a" stroke-width="5"/><line x1="330" y1="14" x2="330" y2="46" stroke="#1b8a5a" stroke-width="5"/><text x="55" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">6 m</text><text x="105" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">6 m</text><text x="305" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">6 m</text></svg>','60'),
   ('Bir kütüğü 4 parçaya ayırmak 12 dakika sürüyor. 7 parçaya ayırmak kaç dakika sürer?','24')],
  'İki uca da ağaç dikilirse ağaç sayısı aralıktan bir fazladır.', '<div class="ip"><b>Formül ezberlemeden önce küçük bir durumu dene.</b> Kuralı gör, sonra büyük sayıya uygula.</div>'),
sayfa(2, 'Tur aynı sırayla tekrar ettiği için tam turları atabilirsin; yalnız kalan önemlidir.',
  [('Bugün Salı ise 14 gün sonra günlerden nedir?','Salı'),
   ('ABCDEABCDE… dizisinin 43. harfi nedir?','C'),
   ('4, 6 ve 10 dakikada bir yanan üç ışık 12.00’de birlikte yanıyor. Bundan sonra ilk kez saat kaçta birlikte yanar?','13.00')],
  '1. nöbetten 10. nöbete 9 aralık vardır.'),
sayfa(3, 'Her adımda aynı parça eklenir. n. adıma gelmek için bu ekleme n − 1 kez yapılır.',
  [('3, 7, 11, … örüntüsünün 10. terimi kaçtır?','39'),
   ('Şekildeki düzen sürdürülürse 40 kibrit çöpüyle yan yana en çok kaç kare yapılır?<svg width="180" height="54" viewBox="0 0 180 54" style="display:block;margin:3px auto 1px;font-family:inherit"><line x1="17" y1="8" x2="51" y2="8" stroke="#d96a0b" stroke-width="3.5"/><circle cx="51" cy="8" r="3.5" fill="#1b8a5a"/><line x1="17" y1="46" x2="51" y2="46" stroke="#d96a0b" stroke-width="3.5"/><circle cx="51" cy="46" r="3.5" fill="#1b8a5a"/><line x1="56" y1="43" x2="56" y2="11" stroke="#d96a0b" stroke-width="3.5"/><circle cx="56" cy="11" r="3.5" fill="#1b8a5a"/><line x1="59" y1="8" x2="93" y2="8" stroke="#d96a0b" stroke-width="3.5"/><circle cx="93" cy="8" r="3.5" fill="#1b8a5a"/><line x1="59" y1="46" x2="93" y2="46" stroke="#d96a0b" stroke-width="3.5"/><circle cx="93" cy="46" r="3.5" fill="#1b8a5a"/><line x1="98" y1="43" x2="98" y2="11" stroke="#d96a0b" stroke-width="3.5"/><circle cx="98" cy="11" r="3.5" fill="#1b8a5a"/><line x1="101" y1="8" x2="135" y2="8" stroke="#d96a0b" stroke-width="3.5"/><circle cx="135" cy="8" r="3.5" fill="#1b8a5a"/><line x1="101" y1="46" x2="135" y2="46" stroke="#d96a0b" stroke-width="3.5"/><circle cx="135" cy="46" r="3.5" fill="#1b8a5a"/><line x1="140" y1="43" x2="140" y2="11" stroke="#d96a0b" stroke-width="3.5"/><circle cx="140" cy="11" r="3.5" fill="#1b8a5a"/><line x1="14" y1="43" x2="14" y2="11" stroke="#d96a0b" stroke-width="3.5"/><circle cx="14" cy="11" r="3.5" fill="#1b8a5a"/><text x="160" y="32" text-anchor="middle" font-size="18" font-weight="700" fill="#0f5c3a">…</text></svg>','13'),
   ('Bir salonda ilk sırada 12 koltuk var; her sırada öncekinden 2 fazla. 15 sırada toplam kaç koltuk vardır?','390')],
  'Ortak kenar iki karede de vardır ama bir kez sayılır.'),
sayfa(4, 'Her işlem tersiyle geri alınır ve en son yapılan işlem en önce geri alınır.',
  [('5 katının 3 fazlası 48 olan sayı kaçtır?','9'),
   ('Bir sayıya 7 ekleniyor, sonuç 3 ile çarpılıp 6 çıkarılınca 30 oluyor. Sayı kaçtır?','5'),
   ('Bir manav her gün elindeki elmaların yarısını, sonra 2 elma daha satıyor. 3. günün sonunda 3 elması kalıyor. Başta kaç elması vardı?','52')],
  'Önce 8’i geri ekle, sonra 3’e böl.'),
sayfa(5, 'Bu sorular ezber istemez; verilen tanımı ya da tabloyu harfi harfine uygularsın.',
  [('a ★ b = a · b − a + b ise 4 ★ 2 kaçtır?','6'),
   ('Yukarıdaki otopark tarifesine göre 3 saat için kaç TL ödenir?','85'),
   ('Doğru 4 puan getiriyor, yanlış 1 puan götürüyor. 30 sorunun hepsini cevaplayan biri 80 puan aldıysa kaç doğrusu vardır?','22')],
  'a yerine 5, b yerine 3 yazılır; sıra değiştirilmez.'),
sayfa(6, '“Garanti” demek, şans ne kadar kötü giderse gitsin sonucun sağlanması demektir.',
  [('4 renkten yeterince bilye olan torbadan aynı renkten 2 bilyeyi garantilemek için en az kaç bilye çekilir?','5'),
   ('6 siyah, 4 beyaz çorap arasından her renkten en az birini garantilemek için en az kaç çorap çekilir?','7'),
   ('Toplamları 40 olan birbirinden farklı 4 pozitif tam sayının en küçüğü en çok kaçtır?','8')],
  'En kötü durumda ilk 3 bilyenin üçü de ayrı renktedir.'),
sayfa(7, 'Dengede iki kefenin ağırlığı eşittir; bu yüzden terazi bir denklem gibi işler.',
  [('Terazi dengededir. 6 defter kaç kalemle dengelenir?<svg width="380" height="70" viewBox="0 0 380 70" style="display:block;margin:3px auto 1px;font-family:inherit"><line x1="50" y1="40" x2="330" y2="40" stroke="#0f5c3a" stroke-width="3"/><path d="M190 42 L176 66 L204 66 Z" fill="#0f5c3a" stroke="#0f5c3a" stroke-width="1.6"/><rect x="60" y="12" width="10" height="28" rx="0" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.4"/><rect x="82" y="12" width="10" height="28" rx="0" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.4"/><rect x="104" y="12" width="10" height="28" rx="0" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.4"/><rect x="126" y="12" width="10" height="28" rx="0" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.4"/><rect x="245" y="16" width="32" height="24" rx="0" fill="#fbe3cc" stroke="#d96a0b" stroke-width="1.4"/><rect x="285" y="16" width="32" height="24" rx="0" fill="#fbe3cc" stroke="#d96a0b" stroke-width="1.4"/><text x="98" y="56" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">4 kalem</text><text x="281" y="56" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">2 defter</text></svg>','12'),
   ('400 kg taşıyan yük asansörüyle 30 kg’lık 50 koli en az kaç seferde taşınır?','4'),
   ('3 yetişkin ve 2 çocuk, 1 yetişkin ya da en çok 2 çocuk alan kayıkla en az kaç geçişte karşıya geçer? (Herkes kürek çekebiliyor.)','13')],
  'Artan koli için bir sefer daha gerekir.'),
sayfa(8, 'Küçük bir durumu çizip saymak, formülü yanlış yere uygulamanı önler.',
  [('30 m ip 5 m’lik parçalara kaç kesimle ayrılır?','5'),
   ('7’li turda 49. eleman turun kaçıncısıdır?','7.'),
   ('Bir duvar saati 3 kez 4 saniyede çalıyor. 6 kez kaç saniyede çalar?','10')]),
]
S[0] = EKCSS + S[0]
YN.yaz_ozet(D, PID, 'Rutin Olmayan Problemler', ['Kesme ve aralık', 'Periyodik durumlar', 'Örüntüler', 'Tersten çözme', 'Tablo ve kural okuma', 'En az, en çok', 'Tartma ve geçiş', 'Sık tuzaklar'], S)
yesile(D)
