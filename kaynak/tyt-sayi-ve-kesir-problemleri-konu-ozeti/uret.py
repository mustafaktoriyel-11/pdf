"""TYT Sayı ve Kesir Problemleri konu özeti (yeşil tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-sayi-ve-kesir-problemleri-konu-ozeti'
KIRMIZI,YESIL,KOYU='#d02a2a','#12894f','#0f5c3a'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
ek=lambda a,b,e:f'<span style="white-space:nowrap">{fr(a,b)}{e}</span>'
YOK,VAR=f'<b style="color:{KIRMIZI}">✗</b>',f'<b style="color:{YESIL}">✓</b>'

# ---------- denetimler ----------
x=6;assert 3*x+5==5*x-7
k=14;b=3*k-4;assert k+b==52 and b==38
x=30;assert 5*x-F(2,5)*5*x==90 and 5*x==150
x=15;t=12*x;kalan=t-F(1,4)*t;assert kalan-F(2,3)*kalan==45 and t==180
assert (1-F(1,3))*(1-F(1,2))==F(1,3) and 1-F(1,3)-F(1,2)==F(1,6)
assert 2*(3+4)!=2*3+4                      # parantez farki
h=6;ilk=F(1,3)*h;ikinci=F(1,4)*(h-ilk);assert (ilk,ikinci,h-ilk-ikinci)==(2,1,3)   # parca modeli

def ornek(no,soru,cozum,cevap):
    return f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p><div class="y">{"<br>".join(cozum)}<div class="cv">{cevap}</div></div></div>'
def hata(durum,yanlis,dogru):
    return f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}</div><div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>'
def kutu(no,ad,ust,o1,o2,h_):
    return f'<div class="kutu"><div class="bas">{no}. {ad}</div><div class="ic">{ust}<div class="iki">{o1}{o2}</div>{h_}</div></div>'

# ---------- 1. kutu ----------
cift=[('Bir sayının 3 katının 5 fazlası','3x + 5'),('Bir sayının 5 fazlasının 3 katı','3(x + 5)'),
      ('Bir sayının yarısının 4 eksiği',fr('x',2)+' − 4'),('Toplamları 40 olan iki sayı','x ve 40 − x')]
ust1=('<div class="kural">Aranana <b>x</b> de, cümleyi söylendiği sırayla çevir.</div><table class="cev">'
      +''.join(f'<tr><td>{a}</td><td class="ok">→</td><td class="m">{m}</td></tr>' for a,m in cift)+'</table>')
B1=kutu(1,'Cümleden Denkleme',ust1,
 ornek(1,'Bir sayının 3 katının 5 fazlası, aynı sayının 5 katından 7 eksiktir. Bu sayı kaçtır?',['3x + 5 = 5x − 7','12 = 2x'],'x = 6'),
 ornek(2,'Toplamları 52 olan iki sayıdan büyüğü, küçüğünün 3 katından 4 eksiktir. Büyük sayı kaçtır?',['x + (3x − 4) = 52','4x = 56 , x = 14'],'3 · 14 − 4 = 38'),
 hata('“Bir sayının 4 fazlasının 2 katı”','2x + 4','2(x + 4)'))

# ---------- 2. kutu: parca modeli ----------
def model():
    w,g,y=64,'',20
    renk=['#1b8a5a']*2+['#8fd0ae']+['#fff']*3
    for i,r in enumerate(renk):g+=f'<rect x="{2+i*w}" y="{y}" width="{w}" height="26" fill="{r}" stroke="{KOYU}" stroke-width="1.4"/>'
    def ad(a,b,m,alt):
        x0,x1=2+a*w+3,2+b*w-3
        yy,u=(y+32,-5) if alt else (y-6,5)
        ty=yy+15 if alt else yy-5
        return (f'<path d="M{x0} {yy+u}V{yy}H{x1}V{yy+u}" fill="none" stroke="{KOYU}" stroke-width="1.2"/>'
                f'<text x="{(x0+x1)/2}" y="{ty}" text-anchor="middle" font-family="DejaVu Sans" font-size="12.5" font-weight="700" fill="{KOYU}">{m}</text>')
    g+=ad(0,2,'önce 1/3’ü',False)+ad(2,6,'kalan',False)+ad(2,3,'kalanın 1/4’ü',True)+ad(3,6,'son kalan',True)
    return f'<svg viewBox="0 0 388 70" width="380" height="69">{g}</svg>'
ust2=('<div class="kural">Bütüne paydalara bölünebilen bir değer ver (5x, 12x gibi).<br><b>“Kalanın”</b> kesri, bütünden değil kalandan alınır.</div>'+model())
B2=kutu(2,'Bütünün ve Kalanın Kesri',ust2,
 ornek(1,f'Ece parasının {ek(2,5,"’ini")} harcayınca geriye 90 TL kalıyor. Ece’nin başta kaç TL’si vardı?',['Para 5x, harcanan 2x','3x = 90 , x = 30'],'5x = 150 TL'),
 ornek(2,f'Can bir kitabın önce {ek(1,4,"’ünü")}, sonra kalanın {ek(2,3,"’ünü")} okuyunca 45 sayfa kalıyor. Kitap kaç sayfadır?',['Kitap 12x, kalan 9x','9x − 6x = 45 , x = 15'],'12x = 180 sayfa'),
 hata(f'Paranın {ek(1,3,"’ü")}, sonra kalanın {ek(1,2,"’si")} gitti. Kalan?',f'1 − {fr(1,3)} − {fr(1,2)} = {fr(1,6)}',f'{fr(2,3)} · {fr(1,2)} = {fr(1,3)}'))

# ---------- 3-8. kutular (2-4. sayfalar) ----------
def yazi(x,y,m,boy=13,renk=KOYU,kalin=700):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="{boy}" font-weight="{kalin}" fill="{renk}">{m}</text>'
def svg(w,h,g): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{g}</svg>'
def cizgi(d,k=1.4,renk=KOYU): return f'<path d="{d}" fill="none" stroke="{renk}" stroke-width="{k}"/>'
def kare(x,y,w,h,dolgu='#fff'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{dolgu}" stroke="{KOYU}" stroke-width="1.4"/>'
def tablo(satirlar,baslik=None):
    b='<tr>'+''.join(f'<th>{h}</th>' for h in baslik)+'</tr>' if baslik else ''
    return '<table class="tb">'+b+''.join('<tr>'+''.join(f'<td>{h}</td>' for h in s)+'</tr>' for s in satirlar)+'</table>'
def ust(kural,*p): return f'<div class="ust"><div class="kural">{kural}</div>{"".join(p)}</div>'

# 3. Ardışık sayılar
def atlama(adlar,adim):
    g=''
    for i,a in enumerate(adlar):
        x=40+i*110; g+=kare(x-32,42,64,30,'#edf8f2')+yazi(x,62,a,14)
    for i in range(len(adlar)-1):
        x=40+i*110; g+=cizgi(f'M{x+8} 36Q{x+55} 10 {x+102} 36')+cizgi(f'M{x+93} 34L{x+102} 36L{x+100} 27')+yazi(x+55,16,adim,13)
    return svg(300,76,g)
U3=ust('Ardışık sayılar arasındaki <b>fark sabittir</b>: ilkine x de, farkı ekleyerek ilerle.',
  atlama(['x','x + 1','x + 2'],'+1'),
  tablo([['Ardışık sayılar','x, x + 1, x + 2'],['Ardışık çift ya da ardışık tek','x, x + 2, x + 4'],['Ardışık 5’in katları','x, x + 5, x + 10']]),
  '<div class="ip">Ardışık üç tek ya da çift sayıda ortadakine x de: <b>(x − 2) + x + (x + 2) = 3x</b></div>')
x=29;assert (x-2)+x+(x+2)==87 and x%2==1 and x+2==31
x=36;assert x+(x+6)+(x+12)+(x+18)==180 and x%6==0
B3=kutu(3,'Ardışık Sayılar',U3,
 ornek(1,'Ardışık üç tek sayının toplamı 87’dir. En büyük sayı kaçtır?',['Sayılar x − 2, x, x + 2','3x = 87 , x = 29'],'x + 2 = 31'),
 ornek(2,'6’nın katı olan ardışık dört sayının toplamı 180’dir. En küçük sayı kaçtır?',['x + (x+6) + (x+12) + (x+18) = 180','4x + 36 = 180'],'x = 36'),
 hata('Ardışık üç tek sayı','x, x + 1, x + 3','x, x + 2, x + 4'))

# 4. Paylaştırma ve gruplama
U4=ust('Değişmeyen çokluğu <b>iki farklı yoldan</b> yaz ve eşitle.',
  tablo([['x kişiye 4’er veriliyor, 7 tane artıyor','4x + 7'],['x kişiye 6’şar vermek için 5 tane eksik','6x − 5'],
         ['x sıraya 3’er oturuluyor, 4 kişi ayakta','3x + 4'],['x sıraya 4’er oturuluyor, 2 sıra boş','4(x − 2)']],['Cümle','Toplam']),
  '<div class="ip">Artan ve açıkta kalan <b>eklenir</b>. Eksik olan <b>çıkarılır</b>. Boş sıra önce <b>sıra sayısından</b> düşülür.</div>')
x=11;assert 4*x+13==6*x-9==57
x=18;assert 2*x+6==3*(x-4)==42
B4=kutu(4,'Paylaştırma ve Gruplama',U4,
 ornek(1,'Kalemler öğrencilere 4’er dağıtılırsa 13 kalem artıyor, 6’şar dağıtmak için 9 kalem daha gerekiyor. Kaç kalem vardır?',['4x + 13 = 6x − 9','x = 11 (öğrenci)'],'4 · 11 + 13 = 57 kalem'),
 ornek(2,'Öğrenciler sıralara 2’şer oturursa 6 kişi ayakta kalıyor, 3’er oturursa 4 sıra boş kalıyor. Kaç öğrenci vardır?',['2x + 6 = 3(x − 4)','x = 18 (sıra)'],'2 · 18 + 6 = 42 öğrenci'),
 hata('3’er oturulunca 2 sıra boş (x sıra)','3x − 2','3(x − 2)'))

# 5. Adet ve değer
U5=ust('Toplam adet n ise bir türe <b>x</b>, ötekine <b>n − x</b> de. Denklemi <b>değer</b> (TL, ayak) üzerinden kur.',
  tablo([['5 TL’lik','x','5','5x'],['10 TL’lik','20 − x','10','10(20 − x)'],['<b>Toplam</b>','<b>20</b>','','<b>5x + 10(20 − x)</b>']],['Örnek: 20 para','Adet','Birim değer','Toplam değer']),
  '<div class="ip">Toplam değer = <b>adet · birim değer</b> çarpımlarının toplamı</div>')
x=11;assert 5*(30-x)+10*x==205
x=12;assert 2*(35-x)+4*x==94
B5=kutu(5,'Adet ve Değer',U5,
 ornek(1,'Kumbaradaki 5 TL ve 10 TL’lik 30 paranın toplamı 205 TL’dir. Kaç tane 10 TL’lik vardır?',['10x + 5(30 − x) = 205','5x + 150 = 205'],'x = 11'),
 ornek(2,'Tavuk ve koyunların bulunduğu bir çiftlikte 35 hayvan, 94 ayak vardır. Koyun sayısı kaçtır?',['4x + 2(35 − x) = 94','2x + 70 = 94'],'x = 12'),
 hata('Toplam 30 para, x tanesi 5 TL’lik. Kalanı?','x − 30','30 − x'))

# 6. Alıp verme ve eşitleme
def aktar():
    g=kare(10,30,110,44,'#edf8f2')+kare(290,30,110,44,'#edf8f2')+yazi(65,57,'A − a',15)+yazi(345,57,'B + a',15)
    g+=cizgi('M134 52H276',2)+cizgi('M266 45L276 52L266 59',2)+yazi(205,40,'a kadar verir')
    g+=yazi(65,20,'veren')+yazi(345,20,'alan')
    return svg(410,80,g)
U6=ust('Aktarmada <b>toplam değişmez</b>; biri a azalır, öteki a artar.',aktar(),
  tablo([['Aktarmayla eşitlik','A − a = B + a'],['Eşitlemek için aktarılan','farkın yarısı'],['t hafta sonra birikim','başlangıç + t · haftalık miktar']]),
  '<div class="ip">Birikimde para dışarıdan gelir: <b>toplam artar</b>.</div>')
x=18;assert 80-x==44+x
x=9;assert 120+35*x==300+15*x
B6=kutu(6,'Alıp Verme ve Eşitleme',U6,
 ornek(1,'Ali’nin 80, Veli’nin 44 bilyesi var. Ali, Veli’ye kaç bilye verirse bilyeleri eşit olur?',['80 − x = 44 + x','36 = 2x'],'x = 18'),
 ornek(2,'120 TL’si olan Elif haftada 35 TL, 300 TL’si olan Mert haftada 15 TL biriktiriyor. Kaç hafta sonra paraları eşit olur?',['120 + 35t = 300 + 15t','20t = 180'],'t = 9 hafta'),
 hata('Fark 24 bilye. Eşitlemek için kaç bilye verilir?','24','24 : 2 = 12'))

# 7. Kesir uygulamaları
def ip():
    g=yazi(160,18,'ip: boyu L',13)+cizgi('M20 40H300',5,'#1b8a5a')+cizgi('M300 40H400',5,'#9fd4ba')+yazi(350,22,'kesilen k',13)
    for x in (160,210): g+=cizgi(f'M{x} 31V49',2)
    g+=yazi(102,68,'yeni orta',12)+yazi(268,68,'eski orta',12)+cizgi('M160 55V64H144')+cizgi('M210 55V64H226')
    return svg(420,76,g)
U7=ust('Her parçayı <b>bütünün kesri</b> olarak yaz.<br>İpin bir ucundan k kadar kesilirse orta nokta <b>k/2</b> kayar.',ip(),
  tablo([['Boyanan direk, kesilen ip','boyasız (kalan) = boy − parçalar'],['Depoya su ekleme','eklenen = (son kesir − ilk kesir) · hacim'],['Sulu kap','ağırlık = boş kap + su']]))
L=42;k_=F(2,7)*L;assert k_/2==6 and L/2-(L-k_)/2==6
su,kap=12,5;assert kap+F(1,3)*su==9 and kap+F(3,4)*su==14
assert F(3,4)-F(1,3)==F(5,12)
B7=kutu(7,'Kesir Uygulamaları',U7,
 ornek(1,f'Bir ipin ucundan {ek(2,7,"’si")} kesilince orta noktası 6 cm kayıyor. İpin ilk boyu kaç cm’dir?',['İp 7x, kesilen 2x','Kayma 2x : 2 = x = 6'],'7x = 42 cm'),
 ornek(2,f'Bir kap {ek(1,3,"’ü")} su doluyken 9 kg, {ek(3,4,"’ü")} su doluyken 14 kg’dır. Boş kap kaç kg’dır?',['Tam su 12x: 9x − 4x = 14 − 9','x = 1 , üçte bir su 4 kg'],'9 − 4 = 5 kg'),
 hata('Boş kap 2 kg, yarısı su doluyken 10 kg. Tam dolusu?','2 · 10 = 20','10 + 8 = 18'))

# 8. Sık tuzaklar
def bar(x,y,w,n,dolu):
    return ''.join(f'<rect x="{x+i*w}" y="{y}" width="{w}" height="22" fill="{"#8fd0ae" if i<dolu else "#fff"}" stroke="{KOYU}" stroke-width="1.3"/>' for i in range(n))
T1=svg(250,70,kare(20,8,210,20,'#edf8f2')+yazi(125,23,'x',13)+kare(20,40,150,20,'#8fd0ae')+yazi(95,55,'x − 5')+yazi(200,55,'5 eksik',12))
T2=svg(250,70,bar(35,8,60,3,2)+cizgi('M38 36V42H152V36')+yazi(95,59,'24')+yazi(185,59,'her parça 12',12))
T3=svg(250,70,yazi(35,23,'b')+kare(55,8,110,20,'#8fd0ae')+yazi(35,55,'a')+kare(55,40,110,20,'#8fd0ae')+kare(165,40,60,20)+yazi(195,55,'6'))
T4=svg(250,70,yazi(50,23,'küçük')+kare(95,8,50,20,'#8fd0ae')+yazi(120,23,'x')+yazi(50,55,'büyük')+kare(95,40,50,20,'#8fd0ae')+kare(145,40,50,20,'#8fd0ae')+kare(195,40,22,20)+yazi(120,55,'x')+yazi(170,55,'x')+yazi(206,55,'1'))
assert 24*F(3,2)==36 and F(2,3)*36==24
x=9;assert 2*x+1==19 and x+(2*x+1)==28
def tuzak(ad,soru,sekil,yanlis,dogru):
    return f'<div class="tz"><b class="et">{ad}</b><p>{soru}</p>{sekil}<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>'
B8=('<div class="kutu"><div class="bas">8. Sık Tuzaklar</div><div class="dort">'
  +tuzak('“Eksiği” sırası','Bir sayının 5 eksiği',T1,'5 − x','x − 5')
  +tuzak('Kesri verilen sayı',f'Bir sayının {ek(2,3,"’ü")} 24 ise sayı kaçtır?',T2,f'24 · {fr(2,3)} = 16',f'24 · {fr(3,2)} = 36')
  +tuzak('“Fazla” hangi tarafta?','a sayısı b’den 6 fazladır.',T3,'a + 6 = b','a = b + 6')
  +tuzak('Sorulan x mi?','Büyük sayı küçüğün 2 katından 1 fazla, toplamları 28. Büyük sayı?',T4,'x = 9 (küçük sayı)','2 · 9 + 1 = 19')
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
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Sayı ve Kesir Problemleri</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Sayı ve Kesir Problemleri – Konu Özeti</title><style>{CSS}</style></head><body>'
   '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Sayı ve Kesir Problemleri</h1>'
   '<div class="alt">Konu Özeti&nbsp;• Denklem kurma&nbsp;• Kesir problemleri&nbsp;• Sık hatalar</div></div></div>'
   '<div class="serit"><b>Önce neyin sorulduğunu bul, ona göre x seç.</b> Bulduğun sonucu soru cümlesinde dene.</div>'
   '<div class="bolum">SAYI VE KESİR PROBLEMLERİ <span class="t">(TYT Matematik)</span></div>'
   f'{B1}{B2}{S}</body></html>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
