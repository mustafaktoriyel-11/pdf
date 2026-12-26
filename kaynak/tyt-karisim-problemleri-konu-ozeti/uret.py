"""TYT Karışım Problemleri konu özeti (yeni düzen: sayfa başına bir konu). Kullanım: python3 uret.py -> konu-ozeti.html"""
import os
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-karisim-problemleri-konu-ozeti'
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


def p(a,b): return F(a)/F(b)*100          # yüzde
SU,SAF,ACIK='#fff','#8fd0ae','#edf8f2'
def parca(x,y,w,h,dolgu,m,boy=14):        # dilim + ortasında yazı
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{dolgu}" stroke="{KOYU}" stroke-width="1.4"/>'
            +yazi(x+w/2,y+h/2+boy*0.36,m,boy))
def ok(x0,x1,y): return cizgi(f'M{x0} {y}H{x1}',2)+cizgi(f'M{x1-9} {y-6}L{x1} {y}L{x1-9} {y+6}',2)
def kap(x,y,w,h,su,saf):                   # su, saf: (yükseklik, yazı)
    g=''; alt=y+h
    hs,ms=saf; hu,mu=su
    if hs: g+=f'<rect x="{x}" y="{alt-hs}" width="{w}" height="{hs}" fill="{SAF}"/>'+yazi(x+w/2,alt-hs/2+5,ms,14)
    if hu: g+=f'<rect x="{x}" y="{alt-hs-hu}" width="{w}" height="{hu}" fill="{ACIK}"/>'+yazi(x+w/2,alt-hs-hu/2+5,mu,14)
    return g+cizgi(f'M{x} {y}V{alt}H{x+w}V{y}',2.2)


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
# ---------- 1. kutu ----------
assert p(40,40+160)==20
assert 80*F(65,100)==52
assert p(20,80)==25 and p(20,20+80)==20
s1=svg(430,72, parca(20,6,120,30,SAF,'30 g şeker')+parca(140,6,270,30,SU,'70 g su')
   +cizgi('M20 41V47H410V41')+yazi(215,65,'100 g karışım: %30 şekerli',12.5))
B1=kutu(1,'Karışım Oranı ve Yüzdesi',
 '<div class="kural">Yüzde = <b>saf madde : tüm karışım</b>. Saf madde = karışım miktarı · yüzde.</div>'+s1,
 ornek(1,'40 g tuz ile 160 g su karıştırılıyor. Karışımın tuz yüzdesi kaçtır?',['Karışım: 40 + 160 = 200 g',f'{fr(40,200)} = {fr(20,100)}'],'%20'),
 ornek(2,'Alkol oranı %35 olan 80 litrelik kolonyanın kaç litresi alkol <b>değildir</b>?',['Alkol dışı: 100 − 35 = %65',f'80 · {fr(65,100)} = 52'],'52 litre'),
 hata('20 g şeker + 80 g su: şeker yüzdesi?',f'{fr(20,80)} → %25',f'{fr(20,100)} → %20'))

# ---------- 2. kutu ----------
assert p(60*F(1,10)+20*F(1,2),80)==20
x=30;assert 15*x+40*(50-x)==25*50
assert F(20+60,2)==40 and p(30*F(2,10)+10*F(6,10),40)==30
B2=kutu(2,'İki Karışımı Birleştirme',
 '<div class="kural">Miktarlar toplanır, <b>saf maddeler toplanır</b>. Yüzdeler toplanmaz.</div>'
 +tablo([['1. karışım','a','%m',f'a · {fr("m",100)}'],['2. karışım','b','%n',f'b · {fr("n",100)}'],['<b>Yeni karışım</b>','<b>a + b</b>','<b>%k</b>',f'(a + b) · {fr("k",100)}']],['','Miktar','Yüzde','Saf madde'])
 +'<div class="ip" style="margin-top:6px">am + bn = (a + b)k &nbsp;;&nbsp; k, m ile n <b>arasındadır</b>.</div>',
 ornek(1,'%10’luk 60 g tuzlu su ile %50’lik 20 g tuzlu su karıştırılıyor. Yeni karışım yüzde kaç tuzludur?',['Tuz: 6 + 10 = 16 g',f'{fr(16,80)} = {fr(20,100)}'],'%20'),
 ornek(2,'%15’lik ve %40’lık şekerli sulardan %25’lik 50 litre karışım yapılıyor. %15’likten kaç litre alınmıştır?',['15x + 40(50 − x) = 25 · 50','25x = 750'],'x = 30 litre'),
 hata('30 g %20’lik + 10 g %60’lık',f'{fr("20 + 60",2)} → %40',f'{fr("6 + 6",40)} → %30'))

# ---------- 3. kutu ----------
x=30;assert 50*F(24,100)==F(15,100)*(50+x)==12
su=40*F(80,100);top=su/F(64,100);assert su==32 and top==50 and top-40==10 and p(8+10,50)==36
assert p(10+20,100)==30 and p(10+20,100+20)==25
s3=svg(460,158, kap(20,20,100,110,(66,'su'),(34,'saf'))+ok(135,185,80)+yazi(160,68,'+ su',14)
   +kap(200,10,100,120,(86,'su ↑'),(34,'saf'))+yazi(385,58,'saf madde',14)+yazi(385,80,'aynı kalır',14)+yazi(385,102,'yüzde düşer',14)
   +yazi(70,147,'önce',12.5)+yazi(250,147,'sonra',12.5))
s3=s3.replace('width="460" height="158"','width="420" height="144"')   # sayfa 2 taşmasın
B3=kutu(3,'Su ya da Saf Madde Ekleme',
 ust('Eklenmeyen madde <b>değişmez</b>: denklemi onun üzerinden kur.',s3,
  tablo([['Su ekleme (%0)','saf madde aynı','yüzde düşer'],['Saf madde ekleme (%100)','su aynı','yüzde artar']],['Eklenen','Değişmeyen','Sonuç'])),
 ornek(1,'Alkol oranı %24 olan 50 litre karışıma kaç litre su eklenirse alkol oranı %15 olur?',['Alkol: 50 · 0,24 = 12 L','12 = 0,15 · (50 + x)'],'x = 30 litre'),
 ornek(2,'%20’lik 40 g şekerli suya kaç g şeker eklenirse şeker oranı %36 olur?',['Su aynı: 32 g, yeni oranı %64','Yeni karışım: 32 : 0,64 = 50 g'],'50 − 40 = 10 g'),
 hata('%10’luk 100 g’a 20 g tuz ekle',f'{fr("10 + 20",100)} → %30',f'{fr("10 + 20",120)} → %25'))

# ---------- 4. kutu ----------
x=60;assert 150*F(12,100)==F(20,100)*(150-x)==18
kati=8*F(15,100);assert kati/F(25,100)==F(48,10)
assert p(10,100-50)==20
s4=svg(460,158, kap(20,10,100,120,(86,'su'),(34,'tuz'))+ok(135,205,80)+yazi(170,68,'su gider',14)
   +kap(220,40,100,90,(56,'su ↓'),(34,'tuz'))+yazi(395,68,'tuz aynı',14)+yazi(395,90,'yüzde artar',14)
   +yazi(70,147,'önce',12.5)+yazi(270,147,'sonra',12.5))
B4=kutu(4,'Buharlaştırma ve Süzme',
 ust('Yalnız su eksiliyorsa <b>katı madde değişmez</b>.',s4,
  '<div class="ip">Su değil de <b>karışımın kendisi</b> dökülürse kalanın <b>yüzdesi değişmez</b>, yalnız miktarı azalır.</div>'),
 ornek(1,'%12’lik 150 g tuzlu sudan kaç g su buharlaştırılırsa tuz oranı %20 olur?',['Tuz: 150 · 0,12 = 18 g','18 = 0,20 · (150 − x)'],'x = 60 g'),
 ornek(2,'Su oranı %85 olan 8 kg yoğurttan yalnız su süzülünce su oranı %75 oluyor. Geriye kaç kg yoğurt kalır?',['Katı: 8 · 0,15 = 1,2 kg','Yeni katı oranı %25: 1,2 : 0,25'],'4,8 kg'),
 hata('%10’luk 100 g’dan 50 g su uçtu','%10 kalır',f'{fr(10,50)} → %20'))

# ---------- 5. kutu ----------
assert 30*F(6,10)==18 and 18-10*F(6,10)==12 and p(12,30)==40
s=40*F(4,5);s2=s*F(4,5);assert (s,s2)==(32,F(128,5)) and s-8*F(8,10)==s2 and p(s2,40)==64
assert 50*F(4,10)-10*F(4,10)==16
def adim():
    g=''
    for i,(su_,saf_,ad,ust_) in enumerate((((48,'su'),(48,'saf'),'başta','T litre'),((36,'su'),(36,'saf'),'a litre alındı','T − a'),((60,'su'),(36,'saf'),'a litre su kondu','T litre'))):
        x=40+i*170
        g+=yazi(x+50,18,ust_,14)+kap(x,30,100,110,su_,saf_)+yazi(x+50,160,ad,13)
        if i<2: g+=ok(x+113,x+157,100)
    return svg(510,170,g)
B5=kutu(5,'Alıp Yerine Koyma',
 ust('Alınan kısımda da <b>aynı yüzde</b> vardır: su da saf madde de gider.',adim(),
  f'<div class="ip">Yerine su konursa her seferinde: kalan saf madde = önceki saf madde · {fr("T − a","T")}</div>'),
 ornek(1,'%60’lık 30 litre alkollü sudan 10 litre alınıp yerine su konuyor. Yeni alkol oranı yüzde kaçtır?',['Alkol: 18 − 10 · 0,60 = 12 L',f'{fr(12,30)} = {fr(40,100)}'],'%40'),
 ornek(2,'40 litre saf meyve suyundan 8 litre alınıp yerine su konuyor. Bu işlem iki kez yapılırsa meyve suyu oranı yüzde kaç olur?',[f'40 · {fr(4,5)} · {fr(4,5)} = 25,6 L',f'{fr("25,6",40)} = {fr(64,100)}'],'%64'),
 hata('%40’lık 50 L alkollü sudan 10 L al: kalan alkol?','20 − 10 = 10 L','20 − 4 = 16 L'))

# ---------- 6. kutu ----------
assert F(2,5)==F(4,10) and (4+7,6+3)==(11,9) and (F(2,5)+F(7,10))/2==F(11,20)
m,b=64*F(3,8),64*F(5,8);assert (m,b)==(24,40) and F(m+16,b)==1
def serit_(y,ad,n,dolu):
    g=yazi(45,y+20,ad,14)
    for i in range(n): g+=f'<rect x="{90+i*34}" y="{y}" width="34" height="30" fill="{SAF if i<dolu else SU}" stroke="{KOYU}" stroke-width="1.4"/>'
    return g
s6=svg(450,104, serit_(4,'1. kap',10,4)+serit_(48,'2. kap',10,7)+yazi(160,99,'koyu: süt',12.5)+yazi(330,99,'beyaz: su',12.5))
B6=kutu(6,'Oranla Verilen Karışımlar',
 ust(f'süt : su = a : b ise karışım <b>a + b paydır</b>; sütün kesri {fr("a","a + b")} olur.<br>Eşit miktar karıştırılacaksa toplam payları <b>eşitle</b>.',s6,
  '<div class="ip">Şemada 2 : 3 oranı 10 paya genişletildi: <b>4 : 6</b>. Diğer kap <b>7 : 3</b>.</div>'),
 ornek(1,'Süt : su oranı 2 : 3 ve 7 : 3 olan iki karışımdan eşit miktarda alınıp karıştırılıyor. Yeni süt : su oranı kaçtır?',['Paylar 10’a eşitlenir: 4 : 6 ve 7 : 3','Süt 4 + 7, su 6 + 3'],'11 : 9'),
 ornek(2,'Mavi : beyaz oranı 3 : 5 olan 64 litre boyaya kaç litre mavi eklenirse oran 1 : 1 olur?',['Mavi 24 L, beyaz 40 L','24 + x = 40'],'x = 16 litre'),
 hata(f'süt : su = {fr(2,3)} ise sütün kesri?',fr(2,3),fr(2,5)))

# ---------- 7. kutu ----------
assert F(4*180+2*300,6)==220
assert F(30*14+10*22,40)==16
def ayar():
    g=''.join(f'<rect x="{13+i*18}" y="26" width="18" height="30" fill="{SAF if i<14 else SU}" stroke="{KOYU}" stroke-width="1.3"/>' for i in range(24))
    g+=yazi(139,17,'14 pay saf altın',13)+yazi(355,17,'10 pay diğer',13)+cizgi('M13 62V70H445V62')+yazi(229,87,'14 ayar = toplam 24 payda 14 pay altın',13)
    return svg(460,94,g)
B7=kutu(7,'Fiyat ve Alaşım Karışımları',
 ust('Karışımın birim değeri = <b>toplam değer : toplam miktar</b>.',
  tablo([['Kuruyemiş, çay…','kg fiyatı = toplam TL : toplam kg'],['Altın alaşımı','ayar = toplam (gram · ayar) : toplam gram']]),ayar(),
  '<div class="ip">Saf altın <b>24 ayardır</b>. Saf altın miktarı = gram · ayar : 24</div>'),
 ornek(1,'Kilosu 180 TL olan leblebiden 4 kg, kilosu 300 TL olan fıstıktan 2 kg karıştırılıyor. Karışımın kilosu kaç TL’dir?',['4 · 180 + 2 · 300 = 1320 TL','1320 : 6'],'220 TL'),
 ornek(2,'14 ayar 30 g altın ile 22 ayar 10 g altın eritilip karıştırılıyor. Yeni alaşım kaç ayardır?',['30 · 14 + 10 · 22 = 640','640 : 40'],'16 ayar'),
 hata('14 ayar altının altın oranı','%14',f'{fr(14,24)} = {fr(7,12)}'))

# ---------- 8. kutu ----------
assert p(6,30)==20 and p(6,40)==15 and p(6+10,40)==40 and 60-60*F(35,100)==39
def iki(a,b,c):   # iki kap + sonuç miktarı
    return svg(290,62, parca(8,16,120,30,a[1],a[0],13)+yazi(145,36,'+',16)+parca(162,16,120,30,b[1],b[0],13)+(yazi(145,60,c,12) if c else ''))
T1=iki(('%30’luk 20 L',SAF),('10 L su',SU),'')
T2=iki(('%20’lik 30 g',ACIK),('10 g saf tuz',SAF),'')
T3=svg(290,62, parca(8,16,110,30,SAF,'%30, 40 L',13)+ok(130,160,31)+parca(172,16,55,30,SAF,'%?',13)+yazi(260,36,'20 L',13))
T4=svg(290,62, parca(20,16,95,30,SAF,'şeker',13)+parca(115,16,155,30,SU,'su = ?',13))
def tuzak(ad,soru,sekil,yanlis,dogru):
    return f'<div class="tz"><b class="et">{ad}</b><p>{soru}</p>{sekil}<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>'
B8=('<div class="kutu"><div class="bas">8. Sık Tuzaklar</div><div class="dort">'
  +tuzak('Su %0’dır','Tuzlu suya su katılıyor. Yeni yüzde?',T1,f'{fr("30 + 0",2)} → %15',f'{fr(6,30)} → %20')
  +tuzak('Saf madde %100’dür','Tuzlu suya saf tuz katılıyor. Yeni yüzde?',T2,f'{fr("6 + 0",40)} → %15',f'{fr("6 + 10",40)} → %40')
  +tuzak('Dökünce yüzde değişmez','Karışımın yarısı dökülüyor. Kalanın yüzdesi?',T3,'%15','%30')
  +tuzak('Sorulan hangisi?','%35’i şeker olan 60 g şerbette kaç g su var?',T4,'60 · 0,35 = 21 g (şeker)','60 · 0,65 = 39 g')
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
pr = lambda s, t: Q(s) * 100 / Q(t)
assert 200*15/100 == 30 and pr(15,50) == 30 and Q(120)/Q(80,100) == 150
assert pr(6+12,60) == 30 and pr(4+18,100) == 22 and pr(30*Q(20,100)+20*Q(50,100),50) == 32
assert pr(6,30) == 20 and pr(24,80) == 30 and pr(16+20,100) == 36
assert pr(20,100) == 20 and pr(18,200) == 9 and pr(2,10) == 20
assert Q(4,2) == 2 and pr(15,20) == 75 and 50*Q(4,5)**2 == 32
assert pr(3,10) == 30 and 60*Q(4,5) == 48 and (Q(1,4)+Q(3,8))/2 == Q(5,16)
assert Q(2*100+4*160,6) == 140 and 12*Q(18,24) == 9 and 200*7+320*5 == 250*12
assert pr(12,40) == 30 and pr(10,40) == 25 and pr(9+10,100) == 19

EKCSS = """<style>.ust-k svg{display:block;margin:0 auto;max-width:100%}.ust-k .ip{margin:0 8px;text-align:center;font-size:13px;line-height:19px;background:var(--mz1);border-radius:6px;padding:4px 10px}.ust-k .tb{margin:0 auto}.ust-k .tb td,.ust-k .tb th{border-color:var(--kenar);height:23px;padding:1px 14px;font-size:13px}.ust-k .tb td:last-child{font-weight:700;color:var(--lacivert)}.dort{display:grid;grid-template-columns:1fr 1fr;align-self:stretch}.tz{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center;padding:8px 10px;font-size:13px}.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}.tz p{margin:0;line-height:18px}.tz .s{font-weight:700}.tz .nd{color:#4a5280;font-size:11.5px}.tz svg{margin:0}</style>"""

S = [
sayfa(1, 'Yüzde, 100 birimlik karışımda kaç birim saf madde olduğunu söyler. Bu yüzden payda hep tüm karışımdır.',
  [('Kaptaki tuzlu suda kaç g tuz vardır?<svg width="100" height="80" viewBox="0 0 100 80" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="22" y="28.8" width="56" height="31.2" rx="0" fill="#9fd4bb" stroke="none" stroke-width="1.4"/><path d="M22 6 V60 H78 V6" fill="none" stroke="#1b8a5a" stroke-width="1.6"/><text x="50" y="45" text-anchor="middle" font-size="13" font-weight="700" fill="#0f5c3a">%15</text><text x="50" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">200 g</text></svg>','30'),
   ('15 g şeker ile 35 g su karıştırılıyor. Karışım yüzde kaç şekerlidir?','30'),
   ('Tuz oranı %20 olan bir tuzlu suda 120 g su vardır. Karışım kaç g’dır?','150')],
  'Payda yalnız su değil, şeker + sudur.', '<div class="ip"><b>Önce saf madde miktarını bul.</b> Sonra onu tüm karışıma böl.</div>'),
sayfa(2, 'Karıştırınca madde kaybolmaz: saf maddeler de miktarlar da toplanır. Yeni yüzde bu iki toplamdan bulunur.',
  [('%20’lik 30 L ile %40’lık 30 L karıştırılırsa karışım yüzde kaçlık olur?','30'),
   ('İki tuzlu su karıştırılırsa karışım yüzde kaçlık olur?<svg width="240" height="80" viewBox="0 0 240 80" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="10" y="36.6" width="56" height="23.400000000000002" rx="0" fill="#9fd4bb" stroke="none" stroke-width="1.4"/><path d="M10 6 V60 H66 V6" fill="none" stroke="#1b8a5a" stroke-width="1.6"/><text x="38" y="45" text-anchor="middle" font-size="13" font-weight="700" fill="#0f5c3a">%10</text><text x="38" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">40 g</text><text x="84" y="42" text-anchor="middle" font-size="20" font-weight="700" fill="#0f5c3a">+</text><rect x="102" y="26.2" width="56" height="33.800000000000004" rx="0" fill="#9fd4bb" stroke="none" stroke-width="1.4"/><path d="M102 6 V60 H158 V6" fill="none" stroke="#1b8a5a" stroke-width="1.6"/><text x="130" y="45" text-anchor="middle" font-size="13" font-weight="700" fill="#0f5c3a">%30</text><text x="130" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">60 g</text><text x="178" y="42" text-anchor="middle" font-size="20" font-weight="700" fill="#0f5c3a">→</text><text x="208" y="45" text-anchor="middle" font-size="17" font-weight="700" fill="#d96a0b">%?</text></svg>','22'),
   ('%20’lik 30 L tuzlu suya yüzde kaçlık 20 L tuzlu su eklenirse karışım %32’lik olur?','50')],
  'Miktarlar farklıysa yüzdelerin ortalaması alınmaz.'),
sayfa(3, 'Su eklemek saf maddeyi artırmaz; aynı madde daha çok karışıma yayılır.',
  [('Şekildeki gibi su eklenirse karışımın oranı yüzde kaç olur?<svg width="240" height="80" viewBox="0 0 240 80" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="10" y="28.8" width="56" height="31.2" rx="0" fill="#9fd4bb" stroke="none" stroke-width="1.4"/><path d="M10 6 V60 H66 V6" fill="none" stroke="#1b8a5a" stroke-width="1.6"/><text x="38" y="45" text-anchor="middle" font-size="13" font-weight="700" fill="#0f5c3a">%30</text><text x="38" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">20 L</text><text x="84" y="42" text-anchor="middle" font-size="20" font-weight="700" fill="#0f5c3a">+</text><rect x="102" y="41.800000000000004" width="56" height="18.2" rx="0" fill="#9fd4bb" stroke="none" stroke-width="1.4"/><path d="M102 6 V60 H158 V6" fill="none" stroke="#1b8a5a" stroke-width="1.6"/><text x="130" y="45" text-anchor="middle" font-size="13" font-weight="700" fill="#0f5c3a">su</text><text x="130" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">10 L</text><text x="178" y="42" text-anchor="middle" font-size="20" font-weight="700" fill="#0f5c3a">→</text><text x="208" y="45" text-anchor="middle" font-size="17" font-weight="700" fill="#d96a0b">%?</text></svg>','20'),
   ('%40’lık 60 g tuzlu suya kaç g su eklenirse %30’luk olur?','20'),
   ('%20’lik 80 g tuzlu suya kaç g tuz eklenirse %36’lık olur?','20')],
  'Eklenen tuz hem tuza (pay) hem karışıma (payda) eklenir.'),
sayfa(4, 'Buharlaşan yalnız sudur. Tuz kapta kalır; karışım azaldıkça tuzun payı büyür.',
  [('%10’luk 200 g tuzlu sudan 100 g su buharlaşırsa tuz oranı yüzde kaç olur?','20'),
   ('%6’lık 300 g tuzlu sudan kaç g su buharlaştırılırsa oran %9 olur?','100'),
   ('Su oranı %90 olan 20 kg karpuz bekletilince su oranı %80’e düşüyor. Karpuz kaç kg olur?','10')],
  'Aynı tuz daha az karışımda kalır; yüzdesi artar.'),
sayfa(5, 'Kaptan aldığın her litrede, karışımın o anki oranı kadar saf madde vardır.',
  [('%50’lik 20 L alkollü sudan alınan 4 L’nin kaç L’si alkoldür?','2'),
   ('20 L saf alkolden 5 L alınıp yerine su konuyor. Alkol oranı yüzde kaç olur?','75'),
   ('50 L saf sütten 10 L alınıp su konuyor. Aynı işlem bir daha yapılırsa kapta kaç L süt kalır?','32')],
  'Alınan 10 L’nin yalnız %40’ı alkoldür.'),
sayfa(6, 'a : b oranı karışımı a + b eş paya böler; süt bunlardan a tanesidir.',
  [('Süt : su = 3 : 7 olan karışımın yüzde kaçı süttür?','30'),
   ('Tuz : su = 1 : 4 olan 60 g tuzlu suda kaç g su vardır?','48'),
   ('Süt : su oranları 1 : 3 ve 3 : 5 olan iki karışımdan eşit miktarda karıştırılıyor. Yeni süt : su oranı kaçtır?','5 : 11')],
  'Payda, iki parçanın toplamıdır: 2 + 3 = 5.'),
sayfa(7, 'Toplam para (ya da saf altın) karıştırınca değişmez; yalnız toplam miktara paylaştırılır.',
  [('Kilosu 100 TL olan üründen 2 kg, 160 TL olandan 4 kg karıştırılırsa kilosu kaç TL olur?','140'),
   ('18 ayar 12 g altında kaç g saf altın vardır?','9'),
   ('Kilosu 200 TL ve 320 TL olan çaylardan, kilosu 250 TL olan 12 kg karışım yapılıyor. Pahalı çaydan kaç kg kullanılır?','5')],
  '24 ayar saf altındır; ayar yüzde değil, 24’te kaç pay olduğudur.'),
sayfa(8, 'Saf maddeyi ve toplam miktarı ayrı ayrı yazarsan bu tuzakların hiçbirine düşmezsin.',
  [('%40’lık 30 L karışıma 10 L su eklenirse oran yüzde kaç olur?','30'),
   ('%25’lik 80 g şekerli suyun yarısı dökülürse kalan yüzde kaç şekerlidir?','25'),
   ('%10’luk 90 g tuzlu suya 10 g saf tuz eklenirse oran yüzde kaç olur?','19')]),
]
S[0] = EKCSS + S[0]
YN.yaz_ozet(D, PID, 'Karışım Problemleri', ['Yüzde ve oran', 'Karışım birleştirme', 'Su ve saf madde ekleme', 'Buharlaştırma', 'Alıp yerine koyma', 'Oranla karışım', 'Fiyat ve alaşım', 'Sık tuzaklar'], S)
yesile(D)
