"""TYT Grafik Problemleri konu özeti (yeşil tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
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

CSS='''
:root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--mavi-a:#1fa463;--turuncu:#1fa463;--turuncu-y:#12704a;--turuncu-z:#edf8f2;
--zemin:#fff;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f;--metin:#14291f;--ikincil:#4b6658}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}
.baslik-kutusu,.serit,.bolum,.kutu{margin-right:2px}
.serit{font-size:12px;line-height:18px;margin-bottom:8px}
.sayfa{height:952px;display:flex;flex-direction:column;gap:12px}.sayfa+.sayfa{break-before:page}
.ilk{gap:0}.ilk>*{flex:none}.ilk>.kutu{flex:1 1 auto}.ilk>.kutu+.kutu{margin-top:10px}
.sayfa>.kutu{flex:1 1 auto;display:flex;flex-direction:column}
.kutu>.bas{font-size:15px;height:29px;line-height:29px;flex:none}
.kutu>.ic{flex:1;display:flex;flex-direction:column;padding:0;font-size:14px;line-height:19px}
.ust{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;padding:2px 0 3px}
.kural{text-align:center;font-size:13.5px;line-height:19px;color:var(--lacivert);padding:3px 10px 1px}
svg{display:block;margin:0 auto;flex:none}
.yan{display:flex;justify-content:center;align-items:center;gap:8px}.yan svg{margin:0}
.lej{display:flex;justify-content:center;gap:28px;font-size:12.5px;font-weight:700;color:var(--lacivert)}
.lej i{display:inline-block;width:13px;height:13px;margin-right:6px;vertical-align:-2px;border:1px solid var(--lacivert)}
.iki{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--kenar)}
.h{padding:4px 13px 5px;display:flex;flex-direction:column}.h+.h{border-left:1px solid var(--kenar)}
.et{color:var(--mavi);font-size:12px}
.h p{margin:1px 0 3px;font-size:13px;line-height:18px}
.h .y{background:var(--mz1);border-radius:6px;text-align:center;font-weight:700;font-size:12.8px;padding:2px 4px 3px;line-height:18px;margin-top:auto}
.ok{color:var(--mavi)}.cv{color:var(--lacivert);font-size:14px}
.hata{display:flex;align-items:center;justify-content:space-between;gap:12px;background:#fff5f5;border-top:1px solid var(--kenar);padding:2px 13px;min-height:35px}
.hata .et{color:#d02a2a;flex:none}.hata .d{flex:1;font-size:13px;line-height:17px}.hata .s{flex:none;font-weight:700;white-space:nowrap;font-size:13px}
.frac{font-size:.82em;line-height:1.1}
.tb{border-collapse:collapse;font-size:13px}
.tb td,.tb th{border:1px solid var(--kenar);padding:2px 14px;height:28px;text-align:center}
.tb th{background:var(--mz2)}.tb td:last-child{font-weight:700;color:var(--lacivert)}
.ip{margin:0 14px;text-align:center;font-size:12.5px;line-height:18px;background:var(--mz1);border-radius:6px;padding:3px 8px}
.sayfa>.kutu.son{flex:0 0 520px}
.dort{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr}
.tz{display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;text-align:center;padding:4px 10px;font-size:13px}
.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}
.tz p{margin:0;line-height:18px;min-height:36px}.tz .s{font-weight:700;line-height:18px}.tz svg{margin:0}
.ikili{display:flex;gap:8px;height:144px;align-items:center}.alt-ad{font-weight:700;color:var(--lacivert);font-size:12.5px;margin-top:4px}
'''
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Grafik Problemleri</span>"
bas=('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Grafik Problemleri</h1>'
   '<div class="alt">Konu Özeti&nbsp;• Sütun, çizgi, daire&nbsp;• Doğrusal grafikler&nbsp;• Sık tuzaklar</div></div></div>'
   '<div class="serit"><b>Önce başlığı, eksen adını, birimi ve ölçeği oku.</b> Sonra istenen değeri grafikten al.</div>'
   '<div class="bolum">GRAFİK PROBLEMLERİ <span class="t">(TYT Matematik)</span></div>')
S=f'<div class="sayfa ilk">{bas}{B1}{B2}</div>'+''.join(f'<div class="sayfa">{a}{c}</div>' for a,c in ((B3,B4),(B5,B6),(B7,B8)))
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Grafik Problemleri – Konu Özeti</title><style>{CSS}</style></head><body>{S}</body></html>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
