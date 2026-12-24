"""TYT Rutin Olmayan Problemler konu özeti (yeşil tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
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
S=''.join(f'<div class="sayfa">{a}{b_}</div>' for a,b_ in ((B3,B4),(B5,B6),(B7,B8)))
CSS='''
:root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--mavi-a:#1fa463;--turuncu:#1fa463;--turuncu-y:#12704a;--turuncu-z:#edf8f2;
--zemin:#fff;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f;--metin:#14291f;--ikincil:#4b6658}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}
body>.serit,body>.bolum,.baslik-kutusu,.kutu{margin-right:2px}
.serit{font-size:12.5px;line-height:18px;margin-bottom:8px}
.kutu+.kutu{margin-top:10px}.kutu>.bas{font-size:15px;height:29px;line-height:29px}.kutu>.ic{padding:0;font-size:13.5px;line-height:19px}
.kural{text-align:center;font-size:14.5px;line-height:21px;color:var(--lacivert);padding:5px 10px 3px}
.kural b{font-weight:700}
svg{display:block;margin:0 auto 3px;max-width:100%}
.cev{margin:0 auto 5px;border-collapse:collapse;font-size:13.5px}
.cev td{padding:0 10px;height:22px;border-bottom:1px solid var(--kenar)}.cev tr:last-child td{border-bottom:0}
.cev .ok{color:var(--mavi);font-weight:700}.cev .m{font-weight:700;color:var(--lacivert);min-width:110px}
.iki{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--kenar)}
.h{padding:5px 13px 6px;display:flex;flex-direction:column}.h+.h{border-left:1px solid var(--kenar)}
.et{color:var(--mavi);font-size:12px}
.h p{margin:2px 0 4px;font-size:13.5px;line-height:19px;min-height:57px}
.h .y{background:var(--mz1);border-radius:6px;text-align:center;font-weight:700;padding:3px 4px 4px;line-height:19px;margin-top:auto}
.cv{color:var(--lacivert);font-size:14.5px}
.hata{display:flex;align-items:center;justify-content:space-between;gap:12px;background:#fff5f5;border-top:1px solid var(--kenar);padding:3px 13px;min-height:36px}
.hata .et{color:#d02a2a;flex:none}.hata .d{flex:1;font-size:13px;line-height:18px}.hata .s{flex:none;font-weight:700;white-space:nowrap}
.frac{font-size:.86em;line-height:1.15}
.sayfa{break-before:page;height:952px;display:flex;flex-direction:column;gap:12px}
.sayfa .kutu{margin:0 2px 0 0;flex:1 1 auto;display:flex;flex-direction:column}
.sayfa .kutu>.bas{flex:none}.sayfa .kutu>.ic{flex:1;display:flex;flex-direction:column;font-size:14px}
.ust{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;padding:3px 0 6px}
.ust svg{margin:0 auto}
.sayfa .h p{min-height:57px}.sayfa .hata{min-height:40px}
.tb{margin:0 auto;border-collapse:collapse;font-size:13.5px}
.tb td,.tb th{border:1px solid var(--kenar);padding:2px 14px;height:25px;text-align:center}
.tb th{background:var(--mz2)}.tb td:first-child{text-align:left}.tb td:last-child{font-weight:700;color:var(--lacivert)}
.ip{margin:0 14px;text-align:center;font-size:13px;line-height:19px;background:var(--mz1);border-radius:6px;padding:4px 8px}
.dort{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr}
.tz{display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;text-align:center;padding:5px 12px;font-size:13.5px}
.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}
.tz p{margin:0;line-height:19px}.tz .s{font-weight:700}.tz svg{margin:0}
'''
CSS+='.tb.ikili td{padding:1px 9px;height:22px;text-align:left}.tb.ikili td.v{font-weight:700;color:var(--lacivert)}.tb.ikili{margin-bottom:5px}'
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Rutin Olmayan Problemler</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Rutin Olmayan Problemler – Konu Özeti</title><style>{CSS}</style></head><body>'
   '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Rutin Olmayan Problemler</h1>'
   '<div class="alt">Konu Özeti&nbsp;• Örüntü ve mantık&nbsp;• En az, en çok&nbsp;• Sık hatalar</div></div></div>'
   '<div class="serit"><b>Formül ezberlemeden önce küçük bir durumu dene.</b> Kuralı gör, sonra büyük sayıya uygula.</div>'
   '<div class="bolum">RUTİN OLMAYAN PROBLEMLER <span class="t">(TYT Matematik)</span></div>'
   f'{B1}{B2}{S}</body></html>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
