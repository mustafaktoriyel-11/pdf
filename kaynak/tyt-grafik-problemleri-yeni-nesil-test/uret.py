"""TYT Grafik Problemleri yeni nesil test üreticisi (yeşil tema). Kullanım: python3 uret.py  ->  test.html
Grafikler ve cevaplar aynı veriden hesaplanır; her cevap assert ile denetlenir."""
import os, math
from collections import Counter
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-grafik-problemleri-yeni-nesil-test'
KOYU='#0f5c3a'
ANA,ACIK,SOLUK,IZGARA='#1b8a5a','#8fd0ae','#d4efe1','#cfd8d3'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'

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
        assert (s.y1-s.y0)/n>=13,(yad,n)  # her ölçek çizgisi numaralı
        for i in range(n+1):
            v=alt+i*adim; y=s.Y(v)
            if i: g+=cizgi(sol,y,w-sag,y,IZGARA,1)
            g+=cizgi(sol-4,y,sol,y)+yazi(sol-8,y+3.8,sayi(v),11,kalin=400,hiza='end')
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

# ---------- test grafikleri (sütun genişliği 330) ----------
GEN=330
def boy(h,tepe,adim,alt,ek=23): return max(h,int(34+ek+14*round((tepe-alt)/adim)+1))
def sutun(veri,tepe,adim,yad,alt=0,h=186,silik=(),bw=34):
    h=boy(h,tepe,adim,alt)
    e=Eksen(GEN,h,tepe,adim,yad,alt=alt,sag=6);e.sutun(veri,bw,silik);return svg(GEN,h,e.g)
def cift(veri,tepe,adim,yad,lej,h=186,bw=23):
    h=boy(h,tepe,adim,0)
    e=Eksen(GEN,h,tepe,adim,yad,sag=6);e.cift(veri,bw)
    return lejant((lej[0],ANA),(lej[1],ACIK))+svg(GEN,h,e.g)
def _cizgi_(e,deg,renk,kesik=''):
    for v in deg:e.olcekte(v)
    p=[(e.yer(i,len(deg)),e.Y(v)) for i,v in enumerate(deg)]
    d=f' stroke-dasharray="{kesik}"' if kesik else ''
    e.g+=f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in p)}" fill="none" stroke="{renk}" stroke-width="2.6"{d}/>'
    for x,y in p:
        e.g+=(f'<rect x="{x-4:.1f}" y="{y-4:.1f}" width="8" height="8" fill="#fff" stroke="{KOYU}" stroke-width="1.6"/>' if kesik
              else f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="{KOYU}"/>')
def cizgi_g(adlar,seriler,tepe,adim,yad,alt=0,h=186,lej=None):
    h=boy(h,tepe,adim,alt)
    e=Eksen(GEN,h,tepe,adim,yad,alt=alt,sag=6)
    for i,s_ in enumerate(seriler):_cizgi_(e,s_,ANA if i==0 else '#b0442c','6 3' if i else '')
    for i,a in enumerate(adlar):e.ad(e.yer(i,len(adlar)),a)
    l=''
    if lej:l=(f'<div class="lej"><span><svg width="28" height="10"><line x1="0" y1="5" x2="28" y2="5" stroke="{ANA}" stroke-width="2.6"/><circle cx="14" cy="5" r="4" fill="{KOYU}"/></svg>{lej[0]}</span>'
        f'<span><svg width="28" height="10"><line x1="0" y1="5" x2="28" y2="5" stroke="#b0442c" stroke-width="2.6" stroke-dasharray="6 3"/><rect x="10" y="1" width="8" height="8" fill="#fff" stroke="{KOYU}" stroke-width="1.6"/></svg>{lej[1]}</span></div>')
    return l+svg(GEN,h,e.g)
def dogru(xs,tepe,adim,cizgiler,yad,xad,h=200,xadim=1,lej=None):
    """cizgiler: [[(x,y),...],...] köşe noktaları; her köşe ölçek çizgilerinin kesişiminde."""
    h=boy(h,tepe,adim,0,40)
    e=Eksen(GEN,h,tepe,adim,yad,sol=42,sag=16,xad=xad)
    X=lambda t:42+t/xs*(GEN-58)
    for t in range(0,xs+1,xadim):
        if t: e.g+=cizgi(X(t),e.y0,X(t),e.y1,IZGARA,1)
        e.g+=cizgi(X(t),e.y1,X(t),e.y1+4)+yazi(X(t),e.y1+16,str(t),11,kalin=400)
    for i,c in enumerate(cizgiler):
        for t,v in c:e.olcekte(v);assert t%xadim==0 and 0<=t<=xs
        renk,kesik=(ANA,'') if i==0 else ('#b0442c',' stroke-dasharray="7 3"')
        e.g+=f'<polyline points="{" ".join(f"{X(t):.1f},{e.Y(v):.1f}" for t,v in c)}" fill="none" stroke="{renk}" stroke-width="2.8"{kesik}/>'
        for t,v in c:e.g+=f'<circle cx="{X(t):.1f}" cy="{e.Y(v):.1f}" r="4" fill="{KOYU}"/>'
    l=''
    if lej:l=(f'<div class="lej"><span><svg width="28" height="10"><line x1="0" y1="5" x2="28" y2="5" stroke="{ANA}" stroke-width="2.8"/></svg>{lej[0]}</span>'
        f'<span><svg width="28" height="10"><line x1="0" y1="5" x2="28" y2="5" stroke="#b0442c" stroke-width="2.8" stroke-dasharray="7 3"/></svg>{lej[1]}</span></div>')
    return l+svg(GEN,h,e.g)
def pasta(dilim,r=60,w=GEN,h=None):
    h=h or 2*r+80
    renk=(ANA,ACIK,SOLUK,'#fff','#b9d9c8')
    return daire(w,h,dilim,r,renkler=renk,boy=12)
def tablo(baslik,satirlar):
    return '<table class="tb"><tr>'+''.join(f'<th>{h}</th>' for h in baslik)+'</tr>'+''.join('<tr>'+''.join(f'<td>{h}</td>' for h in s)+'</tr>' for s in satirlar)+'</table>'

# ---------- sorular ----------
ANAHTAR='CADBEBEAEDAECBDCBAECCDDABDBEAC'
SORU=[];SENARYO=[]
def sayiyaz(v):
    v=F(v)
    return str(v.numerator) if v.denominator==1 else f'{float(v):g}'.replace('.',',')
def ekle(metin,sekil,v,beklenen,adim,cozum,senaryo=False,birim='',on=''):
    n=len(SORU)+1
    v=F(v);assert v==F(str(beklenen)),(n,v,beklenen)
    harf=ANAHTAR[n-1];p='ABCDE'.index(harf);adim=F(str(adim))
    sik=[v+(i-p)*adim for i in range(5)];assert sik[0]>0 and sik==sorted(set(sik)) and sik[p]==v,(n,sik)
    SORU.append((metin,sekil,[on+sayiyaz(x)+birim for x in sik],harf,cozum))
    if senaryo:SENARYO.append(n)
T=lambda d:sum(d.values())
dilimler=lambda p:[(a_,[n_,f'{a_}°']) for n_,a_ in p.items()]
farklar=lambda c:[c[0]]+[c[i]-c[i-1] for i in range(1,len(c))]

# 1
d={'Çam':45,'Meşe':30,'Ladin':20,'Kavak':55}
ekle('Grafik, bir fidanlıkta dikilen fidanların sayısını gösteriyor. Çam ve meşe fidanlarının toplamı, kavak fidanlarından kaç fazladır?',
 sutun(list(d.items()),60,5,'Fidan sayısı'),d['Çam']+d['Meşe']-d['Kavak'],20,5,'45 + 30 = 75; 75 − 55 = 20')
# 2
t=[6,12,20,22,14,10]
ekle('Grafikte bir günde belirli saatlerde ölçülen hava sıcaklıkları verilmiştir. Art arda yapılan iki ölçüm arasındaki en büyük düşüş kaç °C’dir?',
 cizgi_g(['06.00','09.00','12.00','15.00','18.00','21.00'],[t],24,2,'Sıcaklık (°C)'),max(t[i]-t[i+1] for i in range(5)),8,2,'15.00 → 18.00 arasında 22 − 14 = 8',birim=' °C')
# 3
d={'Pzt':80,'Salı':50,'Çar':90,'Per':40,'Cuma':70,'Cmt':90}
ust=sum(x-60 for x in d.values() if x>60);alt_=sum(60-x for x in d.values() if x<60);assert (ust,alt_)==(90,30)
ekle('Bir atölyede günlük hedef 60 çantadır. Ekibe hedefin üstündeki her çanta için 15 TL eklenir, altında kalan her çanta için 10 TL kesilir. Grafikteki altı gün sonunda ekip kaç TL prim alır?',
 sutun(list(d.items()),100,10,'Çanta sayısı'),ust*15-alt_*10,1050,150,'Hedef üstü 20 + 30 + 10 + 30 = 90, altı 10 + 20 = 30; 90 · 15 − 30 · 10 = 1050')
# 4
p={'Roman':45,'Öykü':25,'Şiir':20,'Deneme':10};assert T(p)==100
ekle('Bir yayınevinin bastığı kitapların türlere göre dağılımı verilmiştir. Roman sayısı şiir sayısından 600 fazla olduğuna göre toplam kaç kitap basılmıştır?',
 pasta([(v*36//10,[a,f'%{v}']) for a,v in p.items()]),F(600*100,p['Roman']-p['Şiir']),2400,300,'%45 − %20 = %25 → 600 kitap; tümü 600 · 4 = 2400')
# 5
v=[('9-A',18,14),('9-B',12,22),('9-C',20,16),('9-D',16,16)]
ekle('Grafikte dört şubedeki kız ve erkek öğrenci sayıları verilmiştir. Mevcudu en fazla olan şubede kaç öğrenci vardır?',
 cift(v,24,2,'Öğrenci sayısı',('Kız','Erkek')),max(a+b for _,a,b in v),36,2,'Mevcutlar 32, 34, 36, 32 → en fazla 36')
# 6
d={'11.00':60,'14.00':90,'17.00':120,'20.00':150}
ekle('Bir sinemada bilet 17.00’den önceki seanslarda 80 TL, sonrakilerde (17.00 dâhil) 120 TL’dir. Grafik bir günde satılan biletleri gösteriyor. 17.00 ve 20.00 seanslarının geliri, diğer iki seansın gelirinden kaç TL fazladır?',
 sutun(list(d.items()),180,30,'Satılan bilet sayısı'),(d['17.00']+d['20.00'])*120-(d['11.00']+d['14.00'])*80,20400,1200,'270 · 120 − 150 · 80 = 32400 − 12000 = 20400',True)
# 7
d={'Mont':450,'Bot':600,'Çanta':350}
ekle('Bir mağazadaki üç ürünün fiyatları grafikte verilmiştir. Her üründen birer tane alan biri toplam kaç TL öder?',
 sutun(list(d.items()),650,50,'Fiyat (TL)',alt=200,h=200,bw=48),T(d),1400,100,'Eksen 200’den başlasa da tepeler ölçekten okunur: 450 + 600 + 350 = 1400')
# 8
t=[32,38,22,26,34]
al_sat=max(t[j]-t[i] for i in range(5) for j in range(i+1,5));assert al_sat==12 and max(t)-min(t)==16
ekle('Grafikte domatesin haldeki kilogram fiyatı verilmiştir. Bir manav bir gün 50 kg domates alıp daha sonraki bir gün o günün fiyatından tamamını satacaktır. En çok kaç TL kâr edebilir?',
 cizgi_g(['Pzt','Salı','Çar','Per','Cuma'],[t],40,2,'Kilogram fiyatı (TL)',alt=20),50*al_sat,600,50,'Çarşamba 22’den alıp cuma 34’ten satar: (34 − 22) · 50 = 600')
# 9
c=[40,60,140,180,240];g=farklar(c);assert g==[40,20,80,40,60]
ekle('Grafik, bir tiyatroda gişe açıldığından beri her günün sonunda satılmış <b>toplam</b> bilet sayısını gösteriyor. En çok satış yapılan gün ile en az satış yapılan günde satılan bilet sayılarının farkı kaçtır?',
 cizgi_g(['1. gün','2. gün','3. gün','4. gün','5. gün'],[c],260,20,'Toplam satılan bilet',h=240),max(g)-min(g),60,10,'Günlük satışlar 40, 20, 80, 40, 60; 80 − 20 = 60')
# 10
p={'Domates':150,'Biber':90,'Marul':72,'Boş':48};assert T(p)==360
dom=F(240,4)
ekle('Bir bahçenin bölümlere ayrılışı daire grafiğinde verilmiştir. Domates bölümünün her metrekaresine 4 fide olmak üzere toplam 240 fide dikilmiştir. Bahçenin tamamı kaç m²’dir?',
 pasta(dilimler(p)),dom*360/p['Domates'],144,12,'Domates 240 : 4 = 60 m² → 150°; tümü 60 · 360 : 150 = 144',True)
# 11
ekle('Bir yayın ucuna asılan kütleye göre boyu doğrusal olarak değişiyor. Grafikteki iki ölçüme göre yayın ucunda <b>hiç kütle yokken</b> boyu kaç cm’dir?',
 dogru(7,40,4,[[(2,20),(6,36)]],'Yayın boyu (cm)','Kütle (kg)',h=232),20-2*F(36-20,6-2),12,2,'1 kg: (36 − 20) : 4 = 4 cm; 20 − 2 · 4 = 12',birim=' cm')
# 12
d={'Tost':60,'Ayran':90,'Simit':80,'Su':120};f={'Tost':40,'Ayran':20,'Simit':15,'Su':5}
gel={a:d[a]*f[a] for a in d};assert T(gel)==6000 and max(gel.values())==2400
ekle('Bir kantinde bir günde satılan ürün sayıları grafikte, birim fiyatları tabloda verilmiştir. En çok gelir getiren ürünün geliri, o günkü toplam gelirin yüzde kaçıdır?',
 sutun(list(d.items()),130,10,'Satılan adet',h=182)+tablo(list(f),[[f'{x} TL' for x in f.values()]]),F(max(gel.values())*100,T(gel)),40,5,'Gelirler 2400, 1800, 1200, 600 → 2400 : 6000 = %40',True,on='%')
# 13
a=[30,45,40,60,55,70];b=[40,35,50,45,65,50]
ekle('Grafikte iki bayinin altı ayda sattığı telefon sayıları verilmiştir. A bayisinin B bayisinden <b>fazla</b> satış yaptığı aylardaki satış farklarının toplamı kaçtır?',
 cizgi_g(['Oca','Şub','Mar','Nis','May','Haz'],[a,b],75,5,'Satılan telefon',alt=20,h=232,lej=('A bayisi','B bayisi')),sum(x-y for x,y in zip(a,b) if x>y),45,5,'Farklar: şubat 10, nisan 15, haziran 20 → 45')
# 14
p={'Elma':120,'Armut':80,'Kiraz':100,'Ayva':60};assert T(p)==360
kg={a_:F(x*900,360) for a_,x in p.items()}
ekle('Bir manavın sattığı 900 kg meyvenin dağılımı daire grafiğinde verilmiştir. Aynı veri sütun grafiğiyle gösterilirse kiraz sütunu, ayva sütunundan kaç kg daha yüksek olur?',
 pasta(dilimler(p)),kg['Kiraz']-kg['Ayva'],100,25,'1° → 900 : 360 = 2,5 kg; (100 − 60) · 2,5 = 100')
# 15
K=lambda x:60+10*x;L=lambda x:20+15*x
ekle('İki taksi durağında ücret, gidilen yola göre doğrusal olarak artıyor. 20 kilometrelik bir yolculukta ucuz olan durağı seçen yolcu, diğerine göre kaç TL az öder?',
 dogru(12,200,20,[[(0,K(0)),(12,K(12))],[(0,L(0)),(12,L(12))]],'Ücret (TL)','Yol (km)',h=260,xadim=2,lej=('K durağı','L durağı')),L(20)-K(20),60,10,'K: 60 + 10 · 20 = 260; L: 20 + 15 · 20 = 320; fark 60',True,birim=' TL')
# 16
d={'Gitar':25,'Keman':10,'Piyano':35,'Flüt':20}
once=F(d['Keman']*360,T(d));sonra=F((d['Keman']+30)*360,T(d)+30);assert once==40 and sonra==120
ekle('Grafikte bir müzik kursundaki öğrencilerin çaldıkları çalgılar verilmiştir. Kursa keman çalan 30 öğrenci daha katılırsa, verinin daire grafiğinde keman diliminin merkez açısı kaç derece artar?',
 sutun(list(d.items()),40,5,'Öğrenci sayısı'),sonra-once,80,10,'Önce (10 : 90) · 360° = 40°; sonra (40 : 120) · 360° = 120°; artış 80°',birim='°')
# 17
v=[('K',40,60),('L',50,80),('M',80,100),('N',20,30)]
art={a_:F((y-x)*100,x) for a_,x,y in v};assert max(art,key=art.get)=='L'
ekle('Grafikte dört mağazanın iki yıldaki satış sayıları verilmiştir. Satışını <b>yüzde olarak</b> en çok artıran mağazanın artış oranı yüzde kaçtır?',
 cift(v,110,10,'Satış sayısı',('2025','2026'),h=226),art['L'],60,5,'K %50, L %60, M %25, N %50 → en büyük %60',on='%')
# 18
bil=30+45+60;x=F(bil,3);assert F(x,bil+x)==F(1,4)
ekle('Bir kütüphaneye dört ayda bağışlanan kitap sayıları grafikte verilmiştir. Mayıs ayında bağışlanan kitaplar, dört ayın toplamının %25’i olduğuna göre mayısta kaç kitap bağışlanmıştır?',
 sutun([('Mart',30),('Nisan',45),('Mayıs',0),('Haziran',60)],70,5,'Bağışlanan kitap',silik=('Mayıs',),h=244),x,45,5,'Diğer üç ay 135 = toplamın %75’i; %25’i 135 : 3 = 45')
# 19
gl=[60,80,90,120];gd=[50,50,60,100]
oran=[F((x-y)*100,y) for x,y in zip(gl,gd)]
ekle('Bir işletme, her ayın kârını o ayın giderine oranlayarak “verim” hesaplıyor. Grafikteki gelir ve gidere göre verimin en yüksek olduğu ayda kâr, giderin yüzde kaçıdır?',
 cizgi_g(['Ocak','Şubat','Mart','Nisan'],[gl,gd],130,10,'Tutar (bin TL)',alt=30,h=226,lej=('Gelir','Gider')),max(oran),60,5,'Oranlar 10/50, 30/50, 30/60, 20/100 → en büyüğü %60',True,on='%')
# 20
p={'Yürüyüş':135,'Yüzme':75};kal=360-T(p);assert kal==150
kisi=F(54,135)
ekle('Bir spor merkezindeki her üye tek bir spor yapmaktadır. Bisikletçiler koşucuların 2 katıdır ve yürüyüş yapanlar 54 kişidir. Bu merkezde kaç koşucu vardır?',
 pasta([(135,['Yürüyüş','135°']),(75,['Yüzme','75°']),(kal,['Bisiklet','ve koşu'])]),kal*kisi/3,20,4,'135° → 54 kişi, 1 kişi 2,5°; bisiklet + koşu 150° = 60 kişi; koşucu 60 : 3 = 20')
# 21
bil=45+55+40;cuma=F(200-bil,3)
ekle('Bir fırın beş günde toplam 200 kg un kullanmıştır. Grafikte iki günün sütunu silinmiştir. Perşembe kullanılan un, cuma kullanılanın 2 katı olduğuna göre perşembe günü kaç kg un kullanılmıştır?',
 sutun([('Pzt',45),('Salı',55),('Çar',40),('Per',0),('Cuma',0)],70,5,'Kullanılan un (kg)',silik=('Per','Cuma'),h=244),2*cuma,40,5,'200 − 140 = 60 = 3 · cuma → cuma 20, perşembe 40',True,birim=' kg')
# 22
d={'A':70,'B':40,'C':50,'D':20}
x=F(T(d),4)-d['D']
ekle('Dört rafta duran kutu sayıları grafikte verilmiştir. A rafından D rafına kaç kutu taşınırsa D rafındaki kutular, tüm kutuların %25’i olur?',
 sutun(list(d.items()),80,10,'Kutu sayısı'),x,25,5,'Toplam 180 değişmez; %25’i 45; 45 − 20 = 25')
# 23
d={'Resim':40,'Dans':60,'Yazılım':100};yz={'Resim':60,'Dans':50,'Yazılım':30}
kiz=sum(F(d[a_]*yz[a_],100) for a_ in d);assert kiz==84
ekle('Bir kurs merkezinde üç kursa kayıtlı kişi sayıları grafikte, her kurstaki kadınların oranı tabloda verilmiştir. Merkezdeki tüm kursiyerlerin yüzde kaçı kadındır?',
 sutun(list(d.items()),120,10,'Kursiyer sayısı')+tablo(list(yz),[[f'%{x}' for x in yz.values()]]),kiz*100/T(d),42,4,'Kadınlar 24 + 30 + 30 = 84; 84 : 200 = %42',True,on='%')
# 24
u={'2023':1.5,'2024':2,'2025':3,'2026':3.5}
ekle('Grafikte bir kooperatifin dört yılda ürettiği zeytinyağı verilmiştir. 2025 ve 2026 üretiminin tamamı litresi 300 TL’den satılırsa kaç <b>milyon</b> TL gelir elde edilir?',
 sutun(list(u.items()),4,.5,'Üretim (bin litre)'),F(int((u['2025']+u['2026'])*1000)*300,10**6),'1.95','0.15','(3 + 3,5) · 1000 = 6500 L; 6500 · 300 = 1,95 milyon TL')
# 25
bir=F(240,4);iki=F(840-240,9-4)-bir;assert iki==60
ekle('Bir atölyede önce yalnız birinci makine çalışmış, 4. saatte ikinci makine de üretime katılmıştır. Grafik toplam üretimi gösteriyor. Makinelerin hızları sabit olduğuna göre ikinci makine tek başına 6 saatte kaç parça üretir?',
 dogru(10,960,120,[[(0,0),(4,240),(9,840)]],'Toplam parça','Süre (saat)',h=244),6*iki,360,30,'1. makine saatte 240 : 4 = 60; ikisi 600 : 5 = 120; 2. makine 60 → 6 saatte 360',True)
# 26
t=[200,250,300,400];bes=F(t[-1]*75,100)
ekle('Grafikte bir internet sitesinin dört aydaki ziyaretçi sayıları verilmiştir. Mayısta ziyaretçi sayısı nisana göre %25 azalırsa mayıstaki sayı, ocaktakinden yüzde kaç fazla olur?',
 cizgi_g(['Ocak','Şubat','Mart','Nisan'],[t],450,50,'Ziyaretçi sayısı',h=226),(bes-t[0])*100/t[0],50,5,'400’ün %75’i 300; (300 − 200) : 200 = %50',on='%')
# 27
p={'Ada':144,'Bora':108,'Cem':72,'Geçersiz':36};assert T(p)==360
kul=F(36*360,p['Ada']-p['Bora']);assert kul==360
ekle('Bir okul seçiminde kullanılan oyların dağılımı verilmiştir. Ada, Bora’dan 36 oy fazla almıştır. Seçmenlerin %10’u oy kullanmadığına göre okuldaki toplam seçmen sayısı kaçtır?',
 pasta(dilimler(p)),kul*100/90,400,20,'36° → 36 oy; kullanılan 360 oy seçmenlerin %90’ı → 400',True)
# 28
p={'Tiyatro':120,'Satranç':90,'Robotik':150};kiz={'Tiyatro':28,'Satranç':12,'Robotik':20}
er={a_:F(x*144,360)-kiz[a_] for a_,x in p.items()};assert all(x>0 for x in er.values())
ekle('144 öğrencinin kulüplere dağılımı daire grafiğinde, her kulüpteki kız öğrenci sayısı sütun grafiğinde verilmiştir. Erkek sayısının en fazla olduğu kulüpte kaç erkek vardır?',
 pasta(dilimler(p),r=48)+sutun(list(kiz.items()),32,4,'Kız öğrenci sayısı',h=178),max(er.values()),40,4,'Mevcutlar 48, 36, 60; erkekler 20, 24, 40 → en fazla 40',True)
# 29
v=[('Oca',50,30),('Şub',60,40),('Mar',40,60),('Nis',70,40),('May',30,50)]
stok=[20+sum(u-x for _,u,x in v[:i+1]) for i in range(5)];assert stok==[40,60,40,70,50]
ekle('Grafikte bir fabrikanın beş ayda ürettiği ve sattığı ürün sayıları verilmiştir. Ocak başında depoda 20 ürün vardır; satılmayanlar depoda kalır. Ay sonlarında depodaki ürün sayısı en çok kaç olmuştur?',
 cift(v,80,10,'Ürün sayısı',('Üretilen','Satılan'),h=226),max(stok),70,10,'Ay sonlarında depo: 40, 60, 40, 70, 50 → en çok 70')
# 30
p={'Kira':90,'Maaş':150,'Enerji':80,'Diğer':40};assert T(p)==360
yeni=dict(p,Enerji=p['Enerji']*F(3,2));assert T(yeni)==400
ekle('Bir iş yerinin aylık giderlerinin dağılımı verilmiştir. Enerji gideri %50 artar, diğer giderler değişmezse yeni daire grafiğinde maaş diliminin merkez açısı kaç derece olur?',
 pasta(dilimler(p)),yeni['Maaş']*360/T(yeni),135,5,'Gider 360 birim olsun: enerji 80 → 120, toplam 400; (150 : 400) · 360° = 135°',True,birim='°')
assert len(SORU)==30 and len(SENARYO)==11,(len(SORU),SENARYO)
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
.soru svg{display:block;margin:0 auto}.lej{display:flex;justify-content:center;gap:20px;font-size:11.5px;font-weight:700;color:var(--lacivert)}
.lej i{display:inline-block;width:12px;height:12px;margin-right:5px;vertical-align:-2px;border:1px solid var(--lacivert)}.lej svg{display:inline-block;margin-right:5px}
.ikili{display:flex;gap:6px;justify-content:center;text-align:center}.alt-ad{font-weight:700;color:var(--lacivert);font-size:11.5px}
'''
KIRLAR=(28,)
s=''.join(('<div style="break-after:column"></div>' if i in KIRLAR else '')
  +f'<div class="soru"><span class="no">{i}</span><p>{m}</p>{e}<div class="siklar">'+''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h,o in zip('ABCDE',sik))+'</div></div>'
  for i,(m,e,sik,_,_) in enumerate(SORU,1))
tb='<table class="anahtar">'+''.join('<tr>'+''.join(f'<th>{i+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{SORU[i+j][3]}</td>' for j in range(10))+'</tr>' for i in (0,10,20))+'</table>'
cz=''.join(f'<div class="cozum"><b>{i}.</b> {z[4]}</div>' for i,z in enumerate(SORU,1))
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Grafik Problemleri</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Grafik Problemleri – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
   '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Grafik Problemleri</h1>'
   '<div class="alt">Sütun grafiği&nbsp;• Çizgi grafiği&nbsp;• Daire grafiği&nbsp;• Grafik dönüştürme&nbsp;• İki veri serisi&nbsp;• Doğrusal grafikler&nbsp;• Eksik bilgi</div></div></div>'
   '<div class="bilgi"><span>Adı Soyadı:</span><span>Sınıf:</span><span>No:</span><span>Süre: 50 dk</span></div>'
   '<div class="serit">Bu test <b>30 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. Önce <b>Grafik Problemleri Konu Özetini</b> gözden geçirmen önerilir.</div>'
   '<div class="bolum">GRAFİK PROBLEMLERİ <span class="t">(Sorular 1–30)</span></div>'
   f'<div class="sorular">{s}</div><div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tb}<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cz}</div></body></html>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
