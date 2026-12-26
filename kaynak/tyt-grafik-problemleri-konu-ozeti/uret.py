"""TYT Grafik Problemleri konu özeti (yeni düzen: sayfa başına bir konu). Kullanım: python3 uret.py -> konu-ozeti.html"""
import os, math
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-grafik-problemleri-konu-ozeti'
KIRMIZI,YESIL,KOYU='#d02a2a','#12894f','#0f5c3a'
ANA,ACIK,SOLUK,IZGARA='#1b8a5a','#8fd0ae','#d4efe1','#cfd8d3'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
YOK,VAR=f'<b style="color:{KIRMIZI}">✗</b>',f'<b style="color:{YESIL}">✓</b>'

def ornek(no,soru,cozum,cevap):
    return f'<div class="h"><p><b class="et">Örnek {no}</b> &nbsp;{soru}</p><div class="y">{"".join(c+"<br>" for c in cozum[:-1])}{cozum[-1]} <span class="ok">→</span> <span class="cv">{cevap}</span></div></div>'
def hata(durum,yanlis,dogru):
    return f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}</div><div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>'
def kutu(no,ad,ust,o1,o2,h_):
    return f'<div class="kutu"><div class="bas">{no}. {ad}</div><div class="ic">{ust}<div class="iki">{o1}{o2}</div>{h_}</div></div>'
def ust(kural,*p): return f'<div class="ust"><div class="kural">{kural}</div>{"".join(p)}</div>'
def yan(*p): return f'<div class="yan">{"".join(p)}</div>'
def tablo(satirlar,baslik=None):
    b='<tr>'+''.join(f'<th>{h}</th>' for h in baslik)+'</tr>' if baslik else ''
    return '<table class="tb">'+b+''.join('<tr>'+''.join(f'<td>{h}</td>' for h in s)+'</tr>' for s in satirlar)+'</table>'

# ---------- çizim: her koordinat veriden hesaplanır ----------
def yazi(x,y,m,boy=12,renk=KOYU,kalin=700,hiza='middle'):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" font-weight="{kalin}" fill="{renk}">{m}</text>'
def cizgi(x0,y0,x1,y1,renk=KOYU,k=1.4,kesik=''):
    d=f' stroke-dasharray="{kesik}"' if kesik else ''
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{renk}" stroke-width="{k}"{d}/>'
def kare(x,y,w,h,dolgu,kesik=''):
    d=f' stroke-dasharray="{kesik}"' if kesik else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{dolgu}" stroke="{KOYU}" stroke-width="1.2"{d}/>'
def kare_(x,y,w,h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff"/>'
def svg(w,h,g): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{g}</svg>'
def sayi(v): return f'{v:g}'.replace('.',',')

class Eksen:
    """w,h: çizim alanı; tepe/alt/adim: dikey ölçek; yad: dikey eksen adı (üstte); xad: yatay eksen adı."""
    def __init__(s,w,h,tepe,adim,yad,alt=0,sol=44,sag=14,xad=''):
        s.w,s.tepe,s.alt,s.adim,s.sol,s.sag=w,tepe,alt,adim,sol,sag
        s.y0,s.y1=34,h-(40 if xad else 23)
        g=yazi(4,13,yad,11.5,hiza='start')
        n=round((tepe-alt)/adim)
        atla=2 if (s.y1-s.y0)/n<14 else 1   # sık ölçekte sayılar birbirine değmesin
        for i in range(n+1):
            v=alt+i*adim; y=s.Y(v)
            if i: g+=cizgi(sol,y,w-sag,y,IZGARA,1)
            g+=cizgi(sol-4,y,sol,y)+(yazi(sol-8,y+3.8,sayi(v),11,kalin=400,hiza='end') if i%atla==0 else '')
        g+=cizgi(sol,s.y0-8,sol,s.y1)+cizgi(sol,s.y1,w-sag,s.y1)
        if alt:  # kırık eksen işareti
            y=s.y1
            g+=kare_(sol-3,y-15,6,9)+f'<path d="M{sol} {y-4}V{y-6}l-6 -3 12 -3 -6 -3V{y-17}" fill="none" stroke="{KOYU}" stroke-width="1.2"/>'
        if xad: g+=yazi((sol+w-sag)/2,h-4,xad,11.5)
        s.g=g
    def Y(s,v):
        assert s.alt<=v<=s.tepe
        return s.y1-(v-s.alt)/(s.tepe-s.alt)*(s.y1-s.y0)
    def olcekte(s,v): assert abs((v-s.alt)/s.adim-round((v-s.alt)/s.adim))<1e-9,v
    def yer(s,i,n): return s.sol+(i+.5)*(s.w-s.sol-s.sag)/n
    def ad(s,x,m): s.g+=yazi(x,s.y1+16,m,11.5)
    def sutun(s,veri,bw,silik=()):
        for i,(a,v) in enumerate(veri):
            x=s.yer(i,len(veri))
            if a in silik:   # boy, cevabı ele vermesin: tüm yükseklik
                s.g+=kare(x-bw/2,s.y0,bw,s.y1-s.y0,'#fff','5 4')+yazi(x,(s.y0+s.y1)/2+7,'?',22)
            else:
                s.olcekte(v); s.g+=kare(x-bw/2,s.Y(v),bw,s.y1-s.Y(v),ANA)
            s.ad(x,a)
    def cift(s,veri,bw):
        for i,(a,u,v) in enumerate(veri):
            x=s.yer(i,len(veri))
            for j,(deger,renk) in enumerate(((u,ANA),(v,ACIK))):
                s.olcekte(deger); s.g+=kare(x-bw+j*bw,s.Y(deger),bw,s.y1-s.Y(deger),renk)
            s.ad(x,a)

def nokta(cx,cy,r,a):  # a: saat 12'den saat yönünde derece
    t=math.radians(a); return cx+r*math.sin(t),cy-r*math.cos(t)
def daire(w,h,dilim,r,renkler=(ANA,ACIK,SOLUK,'#fff'),boy=12):
    """dilim: [(açı, etiket satırları)]; etiketler dairenin dışında."""
    assert sum(a for a,_ in dilim)==360
    cx,cy,g,bas=w/2,h/2,'',0
    for i,(a,et) in enumerate(dilim):
        x0,y0=nokta(cx,cy,r,bas); x1,y1=nokta(cx,cy,r,bas+a)
        g+=f'<path d="M{cx} {cy}L{x0:.2f} {y0:.2f}A{r} {r} 0 {int(a>180)} 1 {x1:.2f} {y1:.2f}Z" fill="{renkler[i]}" stroke="{KOYU}" stroke-width="1.3"/>'
        o=bas+a/2; x,y=nokta(cx,cy,r+10,o); s_=math.sin(math.radians(o)); c=math.cos(math.radians(o))
        hiza='start' if s_>.3 else 'end' if s_<-.3 else 'middle'
        ilk=y-(len(et)-1)*(boy+3)*(1+c)/2+(1-c)*boy*.4
        for n,m in enumerate(et):
            if m: g+=yazi(x,ilk+n*(boy+3),m,boy,hiza=hiza)
        bas+=a
    return svg(w,h,g)
def lejant(*p): return '<div class="lej">'+''.join(f'<span><i style="background:{r}"></i>{a}</span>' for a,r in p)+'</div>'
def not_(m): return f'<div class="ip">{m}</div>'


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
# ---------- 1. sütun ----------
kit=[('Pazartesi',30),('Salı',45),('Çarşamba',20),('Perşembe',50),('Cuma',35)]
k=dict(kit);T=sum(k.values())
assert F(max(k.values()),min(k.values()))==F(5,2) and max(k,key=k.get)=='Perşembe' and min(k,key=k.get)=='Çarşamba'
assert T==180 and F(k['Salı'],T)==F(1,4) and F(45,T-45)==F(1,3)
e=Eksen(660,160,50,5,'Ödünç alınan kitap sayısı');e.sutun(kit,56)
B1=kutu(1,'Sütun Grafiği Problemleri',ust('Sütunun <b>boyu değeri</b> verir: tepesinden sola bakıp ölçeği oku.<br><b>Fark</b> için çıkar, <b>toplam</b> için topla, <b>kat</b> ve <b>kesir</b> için böl.',
  svg(660,160,e.g)),
 ornek(1,'En çok kitap alınan günün sayısı, en az alınan günün sayısının kaç katıdır?',['Perşembe 50, Çarşamba 20','50 : 20'],'2,5 katı'),
 ornek(2,'Salı günü alınan kitaplar, beş günde alınanların kaçta kaçıdır?',['30 + 45 + 20 + 50 + 35 = 180','45 : 180'],fr(1,4)),
 hata('“Salı, toplamın kaçta kaçı?”',f'{fr(45,135)} (kalana bölmek)',f'{fr(45,180)} (tümüne böl)'))

# ---------- 2. çizgi ----------
bis=[('Ocak',40),('Şubat',50),('Mart',80),('Nisan',60),('Mayıs',60),('Haziran',90)]
b=dict(bis)
assert F(b['Mart']-b['Şubat'],b['Şubat'])*100==60 and F(b['Mart']-b['Nisan'],b['Mart'])*100==25 and F(b['Haziran']-b['Mayıs'],b['Mayıs'])*100==50
e=Eksen(660,160,100,10,'Satılan bisiklet sayısı')
for _,v in bis: e.olcekte(v)
p=[(e.yer(i,6),e.Y(v)) for i,(_,v) in enumerate(bis)]
e.g+=f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in p)}" fill="none" stroke="{ANA}" stroke-width="2.6"/>'
for (a,_),(x,y) in zip(bis,p): e.g+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="{KOYU}"/>';e.ad(x,a)
B2=kutu(2,'Çizgi Grafiği ve Değişim',ust('Çizgi <b>yükseliyorsa artış</b>, alçalıyorsa azalış vardır; yataysa değer değişmemiştir.<br><b>Yüzde değişim = (değişim miktarı : ilk değer) · 100</b>',svg(660,160,e.g)),
 ornek(1,'Şubattan marta satışlar yüzde kaç artmıştır?',['80 − 50 = 30','(30 : 50) · 100'],'%60 artış'),
 ornek(2,'Marttan nisana satışlar yüzde kaç azalmıştır?',['80 − 60 = 20','(20 : 80) · 100'],'%25 azalış'),
 hata('Mayıstan hazirana (60 → 90) artış',f'{fr(30,90)} (son değere)',f'{fr(30,60)} = %50 (ilk değere)'))

# ---------- 3. daire ----------
har=[('Yemek',144),('Ulaşım',90),('Kırtasiye',54),('Birikim',72)]
h=dict(har)
assert 2400*F(h['Yemek'],360)==960 and F(270,h['Kırtasiye'])==5 and 5*h['Ulaşım']==450 and F(h['Birikim'],360)*100==20
d3=daire(400,204,[(a,[n,f'{a}°']) for n,a in har],60,boy=12.5)
t3=tablo([['%10','36°',fr(1,10)],['%25','90°',fr(1,4)],['%50','180°',fr(1,2)],['%100','360°','tümü']],['Yüzde','Açı','Kesir'])
B3=kutu(3,'Daire Grafiği: Açı, Yüzde, Miktar',ust('Dairenin tamamı <b>360° = %100 = toplam miktar</b>dır.<br><b>Dilimin miktarı = toplam · (merkez açı : 360)</b>&nbsp; • &nbsp;<b>%1 = 3,6°</b>',
  yan(d3,t3),not_('Grafik: Ela’nın bir aylık harçlığının harcama dağılımı')),
 ornek(1,'Ela’nın aylık harçlığı 2400 TL ise yemeğe kaç TL harcamıştır?',['2400 · (144 : 360)','2400 · 0,4'],'960 TL'),
 ornek(2,'Başka bir ayda aynı dağılımla kırtasiyeye 270 TL gittiyse ulaşıma kaç TL gitmiştir?',['54° → 270 TL , 1° → 5 TL','90 · 5'],'450 TL'),
 hata('Birikim dilimi 72°','%72',f'{fr(72,360)} = %20'))

# ---------- 4. dönüşüm ----------
spor=[('Yüzme',30),('Basketbol',45),('Voleybol',25),('Tenis',20)]
s=dict(spor);T=sum(s.values());ac={n:F(v,T)*360 for n,v in spor}
assert T==120 and sum(ac.values())==360 and ac['Basketbol']==135 and ac['Tenis']==60 and F(s['Voleybol'],T)*240==50
e=Eksen(390,200,50,5,'Üye sayısı',sag=6);e.sutun(spor,40)
d4=daire(290,200,[(int(ac[n]),[n]) for n,_ in spor],68)
B4=kutu(4,'Grafikten Grafiğe Dönüştürme',ust('Sütun grafiği <b>miktarı</b>, daire grafiği <b>bütündeki payı</b> gösterir.<br>Önce <b>toplamı</b> bul, sonra <b>açı = (miktar : toplam) · 360°</b>.',
  yan(svg(390,200,e.g),d4),not_('Bir spor kulübünün üyeleri: iki grafik <b>aynı veriyi</b> gösterir.')),
 ornek(1,'Daire grafiğinde basketbol diliminin merkez açısı kaç derecedir?',['Toplam 30+45+25+20 = 120','(45 : 120) · 360°'],'135°'),
 ornek(2,'Dağılımı aynı olan 240 üyeli bir kulüpte kaç voleybolcu vardır?',['Voleybolun payı 25 : 120','240 · (25 : 120)'],'50 üye'),
 hata('Tenis (20 üye) dilimi','20°',f'{fr(20,120)} · 360° = 60°'))

# ---------- 5. iki seri ----------
kan=[('Eylül',40,30),('Ekim',55,35),('Kasım',45,50),('Aralık',70,45)]
kar={a:u-v for a,u,v in kan}
assert sum(u for _,u,v in kan)==210 and sum(v for _,u,v in kan)==160 and sum(kar.values())==50
assert kar['Eylül']==10 and kar['Ekim']==20 and kar['Kasım']==-5 and kar['Aralık']==25 and F(kar['Ekim']-kar['Eylül'],kar['Eylül'])==1
e=Eksen(660,208,70,5,'Tutar (bin TL)');e.cift(kan,38)
B5=kutu(5,'İki Veri Serisi: Gelir ve Gider',ust('Önce <b>renk açıklamasını</b> oku: hangi sütun neyi gösteriyor? <b>Kâr = gelir − gider</b><br>Gider gelirden büyükse <b>zarar</b> vardır; toplam kâr bulunurken zarar çıkarılır.',
  lejant(('Gelir',ANA),('Gider',ACIK)),svg(660,208,e.g),not_('Grafik: bir okul kantininin dört aylık gelir ve gideri')),
 ornek(1,'Dört ayın sonunda kantinin toplam kârı kaç bin TL’dir?',['Gelir 210, gider 160 (bin TL)','210 − 160'],'50 bin TL'),
 ornek(2,'Ekim ayının kârı, eylül ayının kârından yüzde kaç fazladır?',['Eylül 10, Ekim 20 (bin TL)','(10 : 10) · 100'],'%100'),
 hata('Toplam kâr (kasımda zarar var)','10 + 20 + 25','10 + 20 − 5 + 25'))

# ---------- 6. doğrusal ----------
def dogrusal(tepe,adim,xs,p0,p1,yad,xad):
    w,hh=328,202
    e=Eksen(w,hh,tepe,adim,yad,sol=42,sag=20,xad=xad)
    X=lambda t:42+t/xs*(w-62)
    for t in range(xs+1):
        e.g+=cizgi(X(t),e.y1,X(t),e.y1+4)+yazi(X(t),e.y1+16,str(t),11,kalin=400)
    for _,v in (p0,p1): e.olcekte(v)
    x,y=X(p1[0]),e.Y(p1[1])
    e.g+=cizgi(42,y,x,y,KOYU,1.1,'4 3')+cizgi(x,y,x,e.y1,KOYU,1.1,'4 3')+cizgi(X(p0[0]),e.Y(p0[1]),x,y,ANA,2.8)
    for t,v in (p0,p1): e.g+=f'<circle cx="{X(t):.1f}" cy="{e.Y(v):.1f}" r="4.2" fill="{KOYU}"/>'
    return svg(w,hh,e.g)
assert F(600-400,5)==40 and F(600,40)==15
assert F(80-20,4)==15 and 20+7*15==125 and F(80,4)==20
B6=kutu(6,'Doğrusal Grafikler',ust('Grafik bir doğru ise eşit sürelerde değer hep <b>aynı miktarda</b> değişir.<br><b>Birim değişim = değer farkı : süre farkı</b><br><b>Değer = başlangıç ± birim değişim · süre</b>',
  yan(dogrusal(700,100,8,(0,600),(5,400),'Depodaki su (L)','Süre (dakika)'),dogrusal(100,20,6,(0,20),(4,80),'Kiralama ücreti (TL)','Süre (saat)')),
  not_('Solda boşalan bir depo (değer <b>azalır</b>), sağda bisiklet kiralama tarifesi (değer <b>artar</b>)')),
 ornek(1,'Soldaki grafiğe göre dolu depo aynı hızla kaç dakikada tamamen boşalır?',['(600 − 400) : 5 = 40 L','600 : 40'],'15 dakika'),
 ornek(2,'Sağdaki tarifeye göre 7 saatlik kiralama kaç TL tutar?',['(80 − 20) : 4 = 15 TL','20 + 7 · 15'],'125 TL'),
 hata('Kiralamanın saatlik ücreti','80 : 4 = 20','(80 − 20) : 4 = 15'))

# ---------- 7. eksik bilgi ----------
ker=[('Limonata',35),('Börek',50),('Kek',45),('Gözleme',40)]
assert sum(v for _,v in ker)==170 and 170-(35+50+40)==45
assert 360-140-100==120 and F(48*360,120)==144 and F(48*120,360)==16
e=Eksen(350,180,60,5,'Satılan ürün sayısı',sag=6);e.sutun(ker,40,silik=('Kek',))
d7=daire(330,180,[(140,['Servis','140°']),(100,['Yürüyerek','100°']),(120,['Otobüs','?'])],52,renkler=(ANA,ACIK,'#fff'))
B7=kutu(7,'Eksik Bilgiyi Bulma',ust('Silik <b>sütun</b>: verilen toplamdan bilinenleri çıkar.<br>Silik <b>dilim</b>: açısını 360°’den bul; miktarı bilinen dilimden <b>toplama</b> git.',
  yan(svg(350,180,e.g),d7),not_('Solda bir kermesin satışları, sağda bir okuldaki öğrencilerin okula geliş biçimi')),
 ornek(1,'Kermeste toplam 170 ürün satılmıştır. Kaç tane kek satılmıştır?',['35 + 50 + 40 = 125','170 − 125'],'45 kek'),
 ornek(2,'Okula otobüsle gelen 48 öğrenci varsa okulda kaç öğrenci vardır?',['360° − (140° + 100°) = 120°','48 · (360 : 120)'],'144 öğrenci'),
 hata('120°’lik dilim 48 kişi. Tümü?',f'48 · {fr(120,360)} = 16',f'48 · {fr(360,120)} = 144'))

# ---------- 8. tuzaklar ----------
def kucuk(veri,tepe,adim,yad,alt=0):
    e=Eksen(300,144,tepe,adim,yad,alt=alt,sag=8);e.sutun(veri,44);return svg(300,144,e.g)
T1=kucuk([('A',52),('B',56)],58,2,'Puan',alt=50)
assert F(56-50,52-50)==3 and 56-52==4
T2=kucuk([('2024',1.5),('2025',2.5)],3,.5,'Satış (bin adet)')
assert 2.5*1000==2500
gun=[20,30,10];bir=[sum(gun[:i+1]) for i in range(3)];assert bir==[20,50,60]
T3=kucuk(list(zip(('Pazartesi','Salı','Çarşamba'),bir)),60,10,'Okunan toplam sayfa')
def mini(ad,n,y):
    a=y*360//100
    return f'<div>{daire(172,116,[(a,[f"%{y}"]),(360-a,[""])],44,renkler=(ANA,"#fff"))}<div class="alt-ad">{ad}: {n} kişi</div></div>'
T4=f'<div class="ikili">{mini("X okulu",200,40)}{mini("Y okulu",500,25)}</div>'
assert 200*40//100==80 and 500*25//100==125
def tuzak(ad,soru,sekil,yanlis,dogru):
    return f'<div class="tz"><b class="et">{ad}</b><p>{soru}</p>{sekil}<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>'
B8=('<div class="kutu son"><div class="bas">8. Sık Tuzaklar</div><div class="dort">'
  +tuzak('Sıfırdan başlamayan eksen','Eksen 50’den başlıyor. B’nin puanı A’nınkinin kaç katıdır?',T1,'Sütun 3 kat uzun, puan 3 katı','52 ve 56: yalnız 4 puan fazla')
  +tuzak('Eksen birimi','2025 yılında kaç ürün satılmıştır?',T2,'2,5 ürün','2,5 bin = 2500 ürün')
  +tuzak('Birikimli grafik','Her sütun o güne kadarki toplamdır. Salı günü kaç sayfa okunmuştur?',T3,'50 sayfa','50 − 20 = 30 sayfa')
  +tuzak('Toplamı farklı iki daire','Koyu dilim servis kullananlardır. Hangi okulda servis kullanan daha çoktur?',T4,'X okulu, çünkü %40 &gt; %25','Y okulu: X’te 80, Y’de 125 kişi')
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
v = [30,45,20,50,35]
assert v[3]-v[2] == 30 and sum(v) == 5*36 and 6*40-sum(v) == 60
assert Q(10,40)*100 == 25 and 90*Q(80,100) == 72
assert Q(90,360)*100 == 25 and 2000*Q(72,360) == 400 and 450*Q(360,144-54) == 1800
assert Q(30,120)*360 == 90 and Q(25,120)*360 == 75 and Q(75,150)*360 == 180
assert 70-45 == 25 and Q(10+20-5+25,4) == Q(25,2)
assert 600-40*10 == 200 and 20+15*3 == 65 and (170-20)/15 == 10
assert 50-35 == 15 and 180*Q(140,360) == 70 and 50*Q(120,100) == 60
assert 70-40 == 30 and 400*30//100 - 200*50//100 == 20

EKCSS = """<style>.ust-k svg{display:block;margin:0 auto;max-width:100%}.ust-k .ip{margin:0 8px;text-align:center;font-size:13px;line-height:19px;background:var(--mz1);border-radius:6px;padding:4px 10px}.ust-k .tb{margin:0 auto}.ust-k .tb td,.ust-k .tb th{border-color:var(--kenar);height:23px;padding:1px 14px;font-size:13px}.ust-k .tb td:last-child{font-weight:700;color:var(--lacivert)}.dort{display:grid;grid-template-columns:1fr 1fr;align-self:stretch}.tz{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center;padding:8px 10px;font-size:13px}.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}.tz p{margin:0;line-height:18px}.tz .s{font-weight:700}.tz .nd{color:#4a5280;font-size:11.5px}.tz svg{margin:0}.ust-k .yan{justify-content:center;align-items:center;gap:8px}.ust-k .yan svg{margin:0}.lej{display:flex;justify-content:center;gap:28px;font-size:12.5px;font-weight:700;color:var(--lacivert)}.lej i{display:inline-block;width:13px;height:13px;margin-right:6px;vertical-align:-2px;border:1px solid var(--lacivert)}.ikili{display:flex;gap:8px;align-items:center}.alt-ad{font-weight:700;color:var(--lacivert);font-size:12.5px;margin-top:4px}</style>"""

S = [
sayfa(1, 'Bütün sütunlar aynı sıfır çizgisinden başladığı için boyları doğrudan karşılaştırılır.',
  [('Grafiğe göre perşembe, çarşambadan kaç kitap fazladır?','30'),
   ('Grafiğe göre günde ortalama kaç kitap alınmıştır?','36'),
   ('Cumartesi kaç kitap alınırsa altı günün ortalaması 40 olur?','60')],
  '“Toplamın” dendiğinde payda bütün günlerin toplamıdır.', '<div class="ip"><b>Önce başlığı, eksen adını, birimi ve ölçeği oku.</b> Sonra istenen değeri al.</div>'),
sayfa(2, 'Yüzde değişim, farkın başlangıç değerine göre ne kadar büyük olduğunu ölçer.',
  [('Grafiğe göre ocaktan şubata satışlar yüzde kaç artmıştır?','25'),
   ('Hangi ayda satış bir önceki aya göre değişmemiştir?','Mayıs'),
   ('Temmuzda satış hazirana göre %20 azalırsa kaç bisiklet satılır?','72')],
  'Paydaya son değer değil, ilk değer yazılır.'),
sayfa(3, '360° bütün harcamaya karşılık gelir; her dilim kendi payı kadar açı alır.',
  [('Grafiğe göre harçlığın yüzde kaçı ulaşıma gitmiştir?','25'),
   ('Harçlık 2000 TL ise birikime kaç TL ayrılır?','400'),
   ('Yemeğe kırtasiyeden 450 TL fazla harcandıysa toplam harçlık kaç TL’dir?','1800')],
  'Derece ile yüzde aynı şey değildir: 360° = %100.'),
sayfa(4, 'İki grafik aynı veriyi farklı gösterir; oranlar değişmez.',
  [('Daire grafiğinde yüzme dilimi kaç derecedir?','90'),
   ('Daire grafiğinde voleybol dilimi kaç derecedir?','75'),
   ('Kulübe 30 basketbolcu daha katılırsa basketbol dilimi kaç derece olur?','180')],
  'Dilimin açısı üye sayısına eşit değildir; toplama oranlanır.'),
sayfa(5, 'Kâr, gelirden gider çıkınca elde kalandır. Gider büyükse sonuç eksidir, yani zarardır.',
  [('Grafiğe göre aralık ayının kârı kaç bin TL’dir?','25'),
   ('Gider en çok hangi aydadır?','Kasım'),
   ('Dört ayın aylık ortalama kârı kaç bin TL’dir?','12,5')],
  'Zarar edilen ay toplam kârı azaltır.'),
sayfa(6, 'Doğruda her birim sürede aynı miktar eklenir ya da çıkar; bu yüzden iki nokta bütün grafiği belirler.',
  [('Soldaki depo aynı hızla boşalırsa 10. dakikada kaç L su kalır?','200'),
   ('Sağdaki tarifeye göre 3 saatlik kiralama kaç TL’dir?','65'),
   ('Sağdaki tarifeye göre 170 TL ödeyen kaç saat kiralamıştır?','10')],
  '20 TL başlangıç ücretini çıkarmadan saatlik ücret bulunmaz.'),
sayfa(7, 'Bütün biliniyorsa eksik parça, bilinen parçalar bütünden çıkarılarak bulunur.',
  [('Kermeste börek, limonatadan kaç fazla satılmıştır?','15'),
   ('Okulda 180 öğrenci varsa kaçı servisle gelir?','70'),
   ('Yürüyerek gelen 50 öğrenci varsa otobüsle gelen kaç öğrenci vardır?','60')],
  '48 kişi 120°’lik dilimdir; tümü 360°’ye karşılık gelir.'),
sayfa(8, 'Grafik aynı veriyi abartılı gösterebilir; gerçek değeri eksenin başı, birimi ve toplam belirler.',
  [('Ekseni 40’tan başlayan bu grafikte A ile B arasındaki gerçek fark kaçtır?<svg width="152" height="84" viewBox="0 0 152 84" style="display:block;margin:3px auto 1px;font-family:inherit"><line x1="36" y1="66" x2="140" y2="66" stroke="#0f5c3a" stroke-width="1.4"/><line x1="36" y1="6" x2="36" y2="66" stroke="#0f5c3a" stroke-width="1.4"/><text x="30" y="70" text-anchor="end" font-size="10" font-weight="700" fill="#0f5c3a">40</text><rect x="48" y="41" width="28" height="25" rx="0" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.4"/><text x="62" y="37" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">45</text><text x="62" y="79" text-anchor="middle" font-size="10" font-weight="700" fill="#0f5c3a">A</text><rect x="94" y="16" width="28" height="50" rx="0" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.4"/><text x="108" y="12" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">50</text><text x="108" y="79" text-anchor="middle" font-size="10" font-weight="700" fill="#0f5c3a">B</text><path d="M30 60 L42 56 M30 55 L42 51" fill="none" stroke="#d96a0b" stroke-width="1.6"/></svg>','5'),
   ('Birikimli grafikte 1, 2, 3. gün sütunları 15, 40, 70. Üçüncü gün kaç sayfa okunmuştur?','30'),
   ('400 kişinin %30’u mu, 200 kişinin %50’si mi daha çoktur? Fark kaç kişidir?','%30’luk, 20')]),
]
S[0] = EKCSS + S[0]
YN.yaz_ozet(D, PID, 'Grafik Problemleri', ['Sütun grafiği', 'Çizgi grafiği', 'Daire grafiği', 'Grafik dönüştürme', 'Gelir ve gider', 'Doğrusal grafik', 'Eksik bilgi', 'Sık tuzaklar'], S)
yesile(D)
