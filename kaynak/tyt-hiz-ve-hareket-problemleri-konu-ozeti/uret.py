"""TYT Hız ve Hareket Problemleri konu özeti (yeşil tema). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-hiz-ve-hareket-problemleri-konu-ozeti'
KIRMIZI,YESIL,KOYU,TURUNCU='#d02a2a','#12894f','#0f5c3a','#b85f0e'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
YOK,VAR=f'<b style="color:{KIRMIZI}">✗</b>',f'<b style="color:{YESIL}">✓</b>'

# ---------- denetimler ----------
ms=lambda v:F(v)/F(36,10)
assert ms(72)==20 and ms(72)*15==300 and ms(36)==10 and ms(18)==5
assert 80*F(45,60)==60 and F(20,60)==F(1,3) and 2+F(30,60)==F(5,2)
assert F(420,80+60)==3 and F(400,70+90)==F(5,2)
assert F(90,100-70)==3 and 60*2==120 and F(120,90-60)==4
assert F(240,80)==3 and 60*4==240
assert F(400,80)-F(400,100)==1 and 80*5==100*4==400
assert F(60+90,2)==75 and F(2*60*90,60+90)==72
assert F(120+180,4)==75 and F(2*180,F(180,60)+F(180,90))==72 and F(2*40*60,40+60)==48
assert F(400,5+3)==50 and F(600,6-4)==300 and 6*300-4*300==600
assert F(150+350,25)==20 and F(48,20+4)+F(48,20-4)==5
assert ms(90)==25 and ms(90)*20==500 and F(240,3+1)==60
assert F(300-60,60+90)==F(8,5) and F(300,90+60)*90==180

# ---------- semalar ----------
def yazi(x,y,m,boy=15,renk=KOYU,capa='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{capa}" font-family="DejaVu Sans" font-size="{boy}" font-weight="700" fill="{renk}">{m}</text>'
def cizgi(x1,y1,x2,y2,renk=KOYU,k=2):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{renk}" stroke-width="{k}" fill="none"/>'
def ok(x,y,boy,renk):
    u=10 if boy>0 else -10
    return cizgi(x,y,x+boy,y,renk,3)+f'<path d="M{x+boy+u} {y}L{x+boy} {y-6}V{y+6}Z" fill="{renk}"/>'
def nokta(x,y,renk=KOYU):return f'<circle cx="{x}" cy="{y}" r="6" fill="{renk}"/>'
def olcu(a,b,y,m):
    return cizgi(a,y,b,y,KOYU,1.2)+cizgi(a,y-6,a,y+6,KOYU,1.2)+cizgi(b,y-6,b,y+6,KOYU,1.2)+yazi((a+b)/2,y+25,m)
def svg(w,h,g):return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{g}</svg>'

def yol_karsi():
    g=cizgi(40,48,620,48)+nokta(40,48,YESIL)+nokta(620,48,TURUNCU)+cizgi(378,39,378,57)
    g+=ok(40,27,90,YESIL)+ok(620,27,-70,TURUNCU)
    g+=yazi(175,32,'v₁',17,YESIL)+yazi(505,32,'v₂',17,TURUNCU)+yazi(378,26,'karşılaşma')
    g+=olcu(40,620,68,'aradaki yol = (v₁ + v₂) · t')
    return svg(660,99,g)
def yol_yetis():
    g=cizgi(40,62,620,62)+nokta(40,62,YESIL)+nokta(260,62,TURUNCU)+cizgi(560,52,560,72)
    g+=ok(40,38,120,YESIL)+ok(260,38,70,TURUNCU)
    g+=yazi(105,19,'hızlı: v₁',15,YESIL)+yazi(302,19,'yavaş: v₂',15,TURUNCU)+yazi(560,38,'yetişme')
    g+=olcu(40,260,90,'aradaki fark')
    return svg(660,124,g)
def pist(ayni):
    g=yazi(130,18,'AYNI YÖN' if ayni else 'ZIT YÖN')
    g+=f'<circle cx="130" cy="88" r="46" fill="none" stroke="{KOYU}" stroke-width="3"/>'+nokta(130,134)
    g+=yazi(130,94,'pist',14)
    # pist disinda hareket yonleri
    sag=f'<path d="M150 146Q190 132 192 94" fill="none" stroke="{YESIL}" stroke-width="3"/><path d="M192 82L186 97H198Z" fill="{YESIL}"/>'
    if ayni:
        g+=sag+f'<path d="M158 160Q212 145 214 100" fill="none" stroke="{TURUNCU}" stroke-width="3"/><path d="M214 88L208 103H220Z" fill="{TURUNCU}"/>'
    else:
        g+=sag+f'<path d="M110 146Q70 132 68 94" fill="none" stroke="{TURUNCU}" stroke-width="3"/><path d="M68 82L62 97H74Z" fill="{TURUNCU}"/>'
    g+=yazi(130,188,'t = çevre : (v₁ − v₂)' if ayni else 't = çevre : (v₁ + v₂)',16)
    return svg(260,196,g)
def tren():
    g=cizgi(30,62,630,62)+f'<rect x="170" y="63" width="330" height="10" fill="#8fd0ae"/>'
    g+=f'<rect x="60" y="32" width="110" height="24" rx="6" fill="{YESIL}"/>'
    g+=f'<rect x="500" y="32" width="110" height="24" rx="6" fill="#fff" stroke="{KOYU}" stroke-width="1.6" stroke-dasharray="5 4"/>'
    g+=yazi(115,20,'ilk an')+yazi(555,20,'son an')+yazi(335,50,'köprü')
    g+=olcu(170,610,88,'alınan yol = köprü boyu + tren boyu')
    return svg(660,120,g)

# ---------- kutular ----------
def ornek(no,soru,cozum,cevap):
    return f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p><div class="y">{"<br>".join(cozum)}<div class="cv">{cevap}</div></div></div>'
def hata(durum,yanlis,dogru):
    return f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}</div><div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>'
def kutu(no,ad,ust,o1,o2,h_):
    return f'<div class="kutu"><div class="bas">{no}. {ad}</div><div class="ic"><div class="govde">{ust}</div><div class="iki">{o1}{o2}</div>{h_}</div></div>'
kural=lambda m:f'<div class="kural">{m}</div>'
formul=lambda *a:'<div class="fml">'+''.join(f'<span>{x}</span>' for x in a)+'</div>'
def tablo(bas,sat):
    return '<table class="tb"><tr>'+''.join(f'<th>{x}</th>' for x in bas)+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in s)+'</tr>' for s in sat)+'</table>'

K=[]
K.append(kutu(1,'Yol, Hız, Zaman',
 kural('<b>Yol = hız × zaman.</b> Hız, yol ve süre birimleri birbirine uymalı.')
 +formul('x = v · t',f'v = {fr("x","t")}',f't = {fr("x","v")}')
 +tablo(['Çevirme','İşlem','Örnek'],[['km/sa → m/sn','3,6’ya böl','36 km/sa = 10 m/sn'],['m/sn → km/sa','3,6 ile çarp','5 m/sn = 18 km/sa'],['dakika → saat','60’a böl','30 dk = 0,5 sa']]),
 ornek(1,'Saatte 72 km hızla giden bir araç 15 saniyede kaç metre yol alır?',['72 : 3,6 = 20 m/sn','20 · 15 = 300'],'300 m'),
 ornek(2,'Saatte 80 km hızla giden bir otomobil 45 dakikada kaç km yol alır?',[f'45 dk = {fr(3,4)} sa',f'80 · {fr(3,4)} = 60'],'60 km'),
 hata('2 saat 30 dakika','2,30 sa','2,5 sa')))
K.append(kutu(2,'Karşılaşma ve Zıt Yönde Uzaklaşma',
 kural('Birbirine yaklaşırken de zıt yönlere uzaklaşırken de <b>hızlar toplanır.</b>')+yol_karsi(),
 ornek(1,'Aralarında 420 km olan iki araç, aynı anda 80 km/sa ve 60 km/sa hızla birbirine doğru yola çıkıyor. Kaç saat sonra karşılaşırlar?',['(80 + 60) · t = 420','140t = 420'],'t = 3 saat'),
 ornek(2,'Aynı noktadan aynı anda zıt yönlere 70 km/sa ve 90 km/sa hızla giden iki aracın arası kaç saatte 400 km olur?',['(70 + 90) · t = 400','160t = 400'],'t = 2,5 saat'),
 hata('Birbirine doğru gidiş','v₁ − v₂','v₁ + v₂')))
K.append(kutu(3,'Yetişme ve Arayı Açma',
 kural('Aynı yönde <b>hızlar çıkarılır.</b> Ara, <b>(v₁ − v₂) · t</b> kadar kapanır ya da açılır.')+yol_yetis(),
 ornek(1,'Aynı yöne giden iki araç arasında 90 km vardır. Arkadaki 100 km/sa, öndeki 70 km/sa hızlaysa kaç saat sonra yetişir?',['(100 − 70) · t = 90','30t = 90'],'t = 3 saat'),
 ornek(2,'Bir kamyon 60 km/sa hızla yola çıkıyor. 2 saat sonra aynı yerden 90 km/sa hızla çıkan otomobil kaç saatte yetişir?',['Fark: 60 · 2 = 120 km','(90 − 60) · t = 120'],'t = 4 saat'),
 hata('2 saat önce çıkan','fark = 2','fark = 60 · 2 km')))
K.append(kutu(4,'Aynı Yol, Farklı Hız',
 kural('Yol aynıysa <b>hız ile süre ters orantılıdır:</b> v₁ · t₁ = v₂ · t₂')
 +tablo(['','Yavaş araç','Hızlı araç'],[['Hız oranı','4','5'],['Süre oranı','5k','4k']])
 +tablo(['Varış durumları','Süre farkı'],[['10 dk erken – tam vaktinde','10 dk'],['10 dk erken – 5 dk geç','10 + 5 = 15 dk'],['10 dk geç – 5 dk geç','10 − 5 = 5 dk']]),
 ornek(1,'60 km/sa hızla 4 saatte alınan yol, 80 km/sa hızla kaç saatte alınır?',['80 · t = 60 · 4','80t = 240'],'t = 3 saat'),
 ornek(2,'Bir araç bir yolu 80 km/sa yerine 100 km/sa hızla giderse 1 saat erken varıyor. Yol kaç km’dir?',['Süreler: 5k ve 4k','5k − 4k = 1 , k = 1'],'80 · 5 = 400 km'),
 hata('5 dk erken ve 5 dk geç','fark = 0','fark = 10 dk')))
K.append(kutu(5,'Ortalama Hız',
 formul(f'Ortalama hız = {fr("toplam yol","toplam süre")}')
 +tablo(['İki hız için durum','Ortalama hız','60 ve 90 için'],[['Süreler eşit',fr('v₁ + v₂',2),'75 km/sa'],['Yollar eşit',fr('2 · v₁ · v₂','v₁ + v₂'),'72 km/sa']]),
 ornek(1,'Bir araç 2 saat 60 km/sa, sonra 2 saat 90 km/sa hızla gidiyor. Ortalama hızı kaç km/sa’tir?',['Yol: 120 + 180 = 300',f'{fr(300,4)} = 75'],'75 km/sa'),
 ornek(2,'180 km’lik yolu 60 km/sa hızla gidip 90 km/sa hızla dönen aracın ortalama hızı kaç km/sa’tir?',['Süre: 3 + 2 = 5 sa',f'{fr(360,5)} = 72'],'72 km/sa'),
 hata('Gidiş 40, dönüş 60','ortalama 50','ortalama 48')))
K.append(kutu(6,'Dairesel Pist',
 kural('Aynı noktadan aynı anda çıkanların <b>ilk buluşma</b> süresi:')+f'<div class="pist">{pist(False)}{pist(True)}</div>',
 ornek(1,'400 m’lik pistte aynı noktadan zıt yönlere 5 m/sn ve 3 m/sn hızla koşanlar kaç saniye sonra karşılaşır?',['(5 + 3) · t = 400','8t = 400'],'t = 50 sn'),
 ornek(2,'600 m’lik pistte aynı noktadan aynı yöne 6 m/sn ve 4 m/sn hızla koşuluyor. Hızlı koşan, yavaşa ilk kez kaç saniyede yetişir?',['(6 − 4) · t = 600','2t = 600'],'t = 300 sn'),
 hata('Aynı yönde ilk yetişme','eşit tur','hızlıya +1 tur')))
K.append(kutu(7,'Tren, Tünel ve Akıntı',
 kural('Köprüyü ya da tüneli <b>tamamen</b> geçen tren kendi boyu kadar fazla yol alır.<br>Direğin yanından geçerken yol = tren boyu.')+tren()
 +formul('Akıntı yönünde: v + a','Akıntıya karşı: v − a'),
 ornek(1,'150 m uzunluğundaki bir tren 25 m/sn hızla 350 m’lik köprüyü kaç saniyede tamamen geçer?',['150 + 350 = 500 m','500 : 25 = 20'],'20 sn'),
 ornek(2,'Durgun suda hızı 20 km/sa olan tekne, akıntı hızı 4 km/sa olan nehirde 48 km gidip dönüyor. Toplam süre kaç saattir?',['Gidiş: 48 : 24 = 2 sa','Dönüş: 48 : 16 = 3 sa'],'5 saat'),
 hata('Köprüyü geçen tren','yol = köprü','köprü + tren')))
def tz(ad,soru,yanlis,dogru):
    return f'<div class="tz"><b class="et">{ad}</b><p>{soru}</p><div class="s yanlis">{YOK} {yanlis}</div><div class="s dogru">{VAR} {"<br>".join(dogru)}</div></div>'
K.append('<div class="kutu"><div class="bas">8. Sık Tuzaklar</div><div class="ic dort">'
 +tz('Birim karışıklığı','90 km/sa hızla 20 saniyede kaç metre gidilir?','90 · 20 = 1800 m',['90 : 3,6 = 25 m/sn','25 · 20 = 500 m'])
 +tz('Mola süresi','240 km’lik yol, 3 saat sürüş ve 1 saat molayla bitiyor. Ortalama hız kaçtır?','240 : 3 = 80 km/sa',['Mola da süreye girer.','240 : 4 = 60 km/sa'])
 +tz('Farklı çıkış saati','Ara 300 km. A 60 km/sa ile çıktıktan 1 saat sonra B, 90 km/sa ile karşıdan çıkıyor. B çıktıktan kaç saat sonra karşılaşırlar?','300 : 150 = 2 sa',['300 − 60 = 240 km','240 : 150 = 1,6 sa'])
 +tz('Karşılaşma noktası','Ara 300 km. 90 ve 60 km/sa hızlı araçlar aynı anda karşılıklı çıkıyor. Hızlı olan kaç km gider?','Yarı yol: 150 km',['300 : 150 = 2 sa','90 · 2 = 180 km'])
 +'</div></div>')

CSS='''
:root{--lacivert:#0f5c3a;--mavi:#1b8a5a;--mavi-k:#0c4a2f;--mavi-a:#1fa463;--turuncu:#1fa463;--turuncu-y:#12704a;--turuncu-z:#edf8f2;
--zemin:#fff;--kenar:#c3e4d3;--mz1:#eef8f2;--mz2:#dcf1e6;--sol:#2f6b4f;--metin:#14291f;--ikincil:#4b6658}
.baslik-kutusu{background:linear-gradient(135deg,#fcfffd,#e9f6ef)}.bolum .t{color:#c9f2dc}
.sayfa{height:956px;display:flex;flex-direction:column;gap:10px;overflow:hidden}.sayfa+.sayfa{break-before:page}
.sayfa>.baslik-kutusu,.sayfa>.serit,.sayfa>.bolum{flex:none;margin:0 2px 0 0}
.serit{font-size:13px;line-height:18px}
.sayfa>.kutu{flex:1 1 auto;min-height:0;display:flex;flex-direction:column;margin:0 2px 0 0}
.sayfa>.kutu>.bas{flex:none;font-size:16px;height:30px;line-height:30px}
.sayfa>.kutu>.ic{flex:1;display:flex;flex-direction:column;padding:0;font-size:15px;line-height:21px;min-height:0}
.govde{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;gap:3px;padding:3px 0}
.kural{text-align:center;font-size:15px;line-height:21px;color:var(--lacivert);padding:0 12px}
svg{display:block;margin:0 auto;flex:none}
.fml{display:flex;justify-content:center;gap:16px}.fml>span{border:1.5px solid var(--kenar);background:var(--mz1);border-radius:8px;padding:3px 16px;font-weight:700;font-size:16px;color:var(--lacivert);display:flex;align-items:center;gap:5px}
.tb{margin:0 auto;border-collapse:collapse;font-size:14px}.tb th{background:var(--mz2);color:var(--lacivert);padding:0 18px;height:23px;border:1px solid var(--kenar)}
.tb td{border:1px solid var(--kenar);padding:1px 18px;height:23px;text-align:center}.tb td:first-child{font-weight:700;color:var(--lacivert)}
.pist{display:flex;justify-content:center;gap:90px}
.iki{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--kenar)}
.h{padding:4px 12px 5px;display:flex;flex-direction:column}.h+.h{border-left:1px solid var(--kenar)}
.et{color:var(--mavi);font-size:13px}
.h p{margin:1px 0 4px;font-size:14.5px;line-height:19px}
.h .y{background:var(--mz1);border-radius:6px;text-align:center;font-weight:700;font-size:14.5px;line-height:20px;padding:2px 4px 3px;margin-top:auto}
.cv{color:var(--lacivert);font-size:16px}
.hata{flex:none;display:flex;align-items:center;justify-content:space-between;gap:14px;background:#fff5f5;border-top:1px solid var(--kenar);padding:3px 13px;min-height:30px;font-size:14px}
.hata .et{color:#d02a2a;flex:none}.hata .d{flex:1}.hata .s{flex:none;font-weight:700;white-space:nowrap}
.frac{font-size:.9em;line-height:1.15}
.sayfa>.kutu>.ic.dort{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr}
.tz{padding:8px 15px 10px;display:flex;flex-direction:column;justify-content:space-between;gap:4px;text-align:center}
.tz:nth-child(n+3){border-top:1px solid var(--kenar)}.tz:nth-child(even){border-left:1px solid var(--kenar)}
.tz .et{font-size:14.5px;text-align:left}.tz p{margin:0;text-align:left;font-size:14.5px;line-height:20px}
.tz .s{border-radius:6px;padding:3px;font-weight:700;line-height:22px}.tz .yanlis{color:var(--metin);background:#fff5f5}.tz .dogru{background:var(--mz1)}
'''
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Hız ve Hareket Problemleri</span>"
BASLIK=('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Hız ve Hareket Problemleri</h1>'
   '<div class="alt">Konu Özeti&nbsp;• Yol–hız–zaman&nbsp;• Karşılaşma&nbsp;• Yetişme&nbsp;• Ters orantı&nbsp;• Ortalama hız&nbsp;• Dairesel pist&nbsp;• Tren ve akıntı</div></div></div>'
   '<div class="serit"><b>Önce birimleri eşitle, sonra yolu çiz.</b> Kim ne zaman, hangi yöne çıkıyor?</div>'
   '<div class="bolum">HIZ VE HAREKET PROBLEMLERİ <span class="t">(TYT Matematik)</span></div>')
S=''.join(f'<div class="sayfa">{BASLIK if i==0 else ""}{K[2*i]}{K[2*i+1]}</div>' for i in range(4))
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Hız ve Hareket Problemleri – Konu Özeti</title><style>{CSS}</style></head><body>{S}</body></html>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
