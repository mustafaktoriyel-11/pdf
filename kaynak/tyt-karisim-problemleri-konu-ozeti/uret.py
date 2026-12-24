"""TYT Karışım Problemleri konu özeti (yeşil tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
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
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Karışım Problemleri</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Karışım Problemleri – Konu Özeti</title><style>{CSS}</style></head><body>'
   '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Karışım Problemleri</h1>'
   '<div class="alt">Konu Özeti&nbsp;• Yüzde ve oran&nbsp;• Ekleme ve eksiltme&nbsp;• Sık hatalar</div></div></div>'
   '<div class="serit"><b>Önce saf madde miktarını bul.</b> Sonra onu tüm karışıma böl.</div>'
   '<div class="bolum">KARIŞIM PROBLEMLERİ <span class="t">(TYT Matematik)</span></div>'
   f'{B1}{B2}{S}</body></html>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
