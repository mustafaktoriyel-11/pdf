"""TYT İşçi ve Havuz Problemleri konu özeti (yeşil tema, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-isci-ve-havuz-problemleri-konu-ozeti'
KIRMIZI,YESIL,KOYU='#d02a2a','#12894f','#0f5c3a'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
ek=lambda a,b,e:f'<span style="white-space:nowrap">{fr(a,b)}{e}</span>'
YOK,VAR=f'<b style="color:{KIRMIZI}">✗</b>',f'<b style="color:{YESIL}">✓</b>'


# ---------- denetimler ----------
def sure(*h): return 1/sum(h)                      # hizlar -> sure
assert F(5,12)+F(7,12)==1 and 6/F(3,8)==16 and F(3,12)==F(1,4)
assert F(12,6)==2 and F(12,12)==1 and sure(F(1,6),F(1,12))==4
assert sure(F(1,10),F(1,15))==6 and sure(F(1,4)-F(1,12))==6 and sure(F(1,12),F(1,18),F(1,36))==6
assert (F(60,20),F(60,30))==(3,2) and (60-6*5)/F(2)==15
assert 3+F(24-3*2,3)==9
# sirayla: tablo (A:3, B:1, is 14)
top,g=0,[]
for i in range(7):
    top+=3 if i%2==0 else 1; g.append(top)
assert g==[3,4,7,8,11,12,15] and 6+F(14-12,3)==F(20,3)
assert 36==7*5+1 and 14+F(1,3)==F(43,3)          # Ali 3, Berk 2
assert 24-4*5==4 and 8+1+F(4-2,3)==F(29,3)       # Tuna 2, Selin 3
assert sure(F(1,8),F(1,24))==6                   # usta 3 kat
naz=F(1,30);assert 1/(naz*F(3,2))==20 and sure(naz,naz*F(3,2))==12
assert F(6*8*15,10*9)==8 and 240*F(6*8*5,4*5*6)==480 and F(4*12,8)==6
assert sure(F(1,8)-F(1,12))==24 and sure(F(1,20),F(1,30))==12
assert F(1,2)/F(1,4)+F(1,2)/(F(1,4)-F(1,2)/6)==5
assert (1-F(2,5))*10==6

def ornek(no,soru,cozum,cevap):
    return f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p><div class="y">{"<br>".join(cozum)}<div class="cv">{cevap}</div></div></div>'
def hata(durum,yanlis,dogru):
    return f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}</div><div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>'
def tablo(bas_,satirlar,cls=''):
    return (f'<table class="tb {cls}"><tr>'+''.join(f'<th>{a}</th>' for a in bas_)+'</tr>'
            +''.join('<tr>'+''.join(f'<td>{a}</td>' for a in s)+'</tr>' for s in satirlar)+'</table>')
def kutu2(no,ad,boy,ust,o1,o2,h_):
    return (f'<div class="kutu" style="height:{boy}px"><div class="bas">{no}. {ad}</div><div class="ic"><div class="ust">{ust}</div>'
            f'<div class="iki">{o1}{o2}</div>{h_}</div></div>')
p=lambda t:f'<p class="an">{t}</p>'
K=lambda t:f'<div class="kural">{t}</div>'

B1=kutu2(1,'İş ve Zaman',372,
 p('Sabit hızla çalışan biri bir işi <b>t</b> günde bitiriyorsa her gün işin aynı parçasını yapar. İşin tamamını <b>1</b> kabul et.')
 +K(f'1 günde {fr(1,"t")}’si, k günde {fr("k","t")}’si biter.')
 +p('<b>Kesirden kaçmak için:</b> işe, sürelerin EKOK’u kadar birim ver. Ayşe 6, Burak 12 günde bitiriyorsa iş 12 birim olsun: Ayşe günde 2, Burak 1 birim yapar.'),
 ornek(1,'Bir boyacı bir duvarı sabit hızla 12 saatte boyuyor. 5 saatin sonunda duvarın kaçta kaçı boyanmadan kalır?',[f'1 − {fr(5,12)}'],fr(7,12)),
 ornek(2,f'Sabit hızla çalışan bir terzi bir siparişin {ek(3,8,"’ini")} 6 günde dikiyor. Siparişin tamamı kaç günde biter?',[f'{fr(1,8)}’i 6 ÷ 3 = 2 günde'],'8 · 2 = 16 gün'),
 hata('12 günlük işin 3 günde biten kısmı?','3 · 12 = 36',f'{fr(3,12)} = {fr(1,4)}'))

B2=kutu2(2,'Birlikte Çalışma',372,
 p('Birlikte çalışılırken <b>süreler değil, bir günde yapılan işler</b> toplanır. A tek başına a günde, B tek başına b günde, ikisi birlikte x günde bitiriyorsa:')
 +K(f'{fr(1,"a")} + {fr(1,"b")} = {fr(1,"x")} &nbsp;&nbsp;→&nbsp;&nbsp; x = {fr("a · b","a + b")}')
 +p('Üç kişide <b>1/c</b> de eklenir (kısa x formülü yalnız iki kişi içindir).<br>12, 18, 36 günde bitirenler: iş 36 birim, günde 3 + 2 + 1 = 6 birim → <b>6 gün</b>.')
 +p('Bir kişinin süresi isteniyorsa birlikte yapılandan diğerininkini çıkar.'),
 ornek(1,'Sabit hızla çalışan iki makineden biri bir siparişi 10 saatte, diğeri 15 saatte hazırlıyor. Birlikte kaç saatte hazırlarlar?',[f'{fr(1,10)} + {fr(1,15)} = {fr(1,6)}'],'6 saat'),
 ornek(2,'İki işçi bir bahçeyi birlikte 4 günde, biri tek başına 12 günde düzenliyor. Hızları sabitse diğeri tek başına kaç günde düzenler?',[f'{fr(1,4)} − {fr(1,12)} = {fr(1,6)}'],'6 gün'),
 hata('6 ve 12 günde bitiren iki kişi birlikte?',f'{fr("6 + 12",2)} = 9 gün',f'{fr("6 · 12","6 + 12")} = 4 gün'))

def serit_(parcalar):
    return '<div class="zaman">'+''.join(f'<div style="flex:{f};background:{r};color:{c}">{t}</div>' for f,r,c,t in parcalar)+'</div>'
B3=kutu2(3,'Sonradan Katılma, Ayrılma, Kalan İş',470,
 p('Ekip değişiyorsa süreci <b>parçalara böl</b>. Her parçada kimlerin çalıştığını ve kaç gün sürdüğünü ayrı yaz; parçalarda yapılan işlerin toplamı işin tamamıdır.')
 +serit_([(2,'#1b8a5a','#fff','1. bölüm: ilk ekip'),(3,'#cdebdc','#0f5c3a','2. bölüm: yeni ekip (kalan iş)')])
 +K('1. bölümde yapılan + 2. bölümde yapılan = tüm iş')
 +p('Kısa yol: her kişinin <b>toplam çalıştığı gün</b> sayısını kendi süresine böl ve topla. A, x gün; B, y gün çalıştıysa:')
 +K(f'{fr("x","a")} + {fr("y","b")} = 1'),
 ornek(1,'Ali bir işi 20 günde, Veli 30 günde yapıyor. Sabit hızla 6 gün birlikte çalışıyorlar, sonra Ali ayrılıyor. Kalan işi Veli kaç günde bitirir?',['İş 60 birim: Ali 3, Veli 2','Yapılan: 6 · 5 = 30','Kalan: 30 ÷ 2'],'15 gün'),
 ornek(2,'Bir usta bir işi 12 günde, çırağı 24 günde yapıyor. Usta 3 gün yalnız çalışıyor, sonra çırak da katılıyor. Hızları sabitse iş toplam kaç günde biter?',['İş 24 birim: usta 2, çırak 1','Kalan: 24 − 6 = 18','18 ÷ 3 = 6 gün'],'3 + 6 = 9 gün'),
 hata('Soruda “iş toplam kaç günde biter?” deniyorsa','yalnız son bölüm: 6','iki bölüm: 3 + 6 = 9'))

B4=kutu2(4,'Sırayla ve Dönüşümlü Çalışma',475,
 p('Gün aşırı ya da sırayla çalışılıyorsa birlikte çalışma formülü <b>kullanılmaz</b>. Tekrar eden bölüme <b>tur</b> de (A bir gün, B bir gün = 2 günlük tur). Kaç tam tur sığdığını bul, kalanı <b>sıradaki kişiye</b> ver.')
 +p('<b>Tabloyla gör:</b> iş 14 birim; A günde 3, B günde 1 birim yapıyor, A başlıyor.')
 +tablo(['Gün','1','2','3','4','5','6','7'],[['Çalışan']+list('ABABABA'),['Toplam iş','3','4','7','8','11','12','<b>14</b>']],'genis')
 +p(f'7. gün A’ya 2 birim kalır; günün {ek(2,3,"’ü")} yeter. Süre {fr(20,3)} gündür, iş <b>7. günde</b> biter.'),
 ornek(1,'Ali bir işi 12 günde, Berk 18 günde yapıyor. Ali’nin başladığı, birer gün sırayla ve sabit hızla çalışmada iş kaçıncı günde biter?',['İş 36: Ali 3, Berk 2','7 tur = 14 gün, 35 birim',f'Kalan 1: Ali, {fr(1,3)} gün'],'15. günde'),
 ornek(2,'Selin bir işi 8 günde, Tuna 12 günde yapıyor. Tuna’nın başladığı, birer gün sırayla ve sabit hızla çalışmada iş kaç günde biter?',['İş 24: Selin 3, Tuna 2','4 tur = 8 gün, kalan 4','Tuna 1 gün, kalan 2',f'Selin {fr(2,3)} gün'],f'8 + 1 + {fr(2,3)} = {fr(29,3)} gün'),
 hata('Kalan 1 birim, sırada günde 3 birim yapan var','1 gün daha',f'{fr(1,3)} gün daha'))

B5=kutu2(5,'Çalışma Hızı Oranı',478,
 p('Aynı iş için <b>hız ile süre ters orantılıdır</b>: hızı 2 katına çıkan işi yarı sürede bitirir. Önce cümleyi <b>hız oranı</b> olarak yaz, sonra oranı ters çevirip süreye geç.')
 +tablo(['İfade','Hız (A : B)','Süre (A : B)'],[
   ['A, B’nin 2 katı hızda','2 : 1','1 : 2'],['A, B’den %50 daha hızlı','3 : 2','2 : 3'],
   ['A, B’den %25 daha hızlı','5 : 4','4 : 5'],['A, B’den %50 daha yavaş','1 : 2','2 : 1']],'genis')
 +K('Hız oranı m : n ise süre oranı n : m')
 +p('Birlikte çalışma sorusunda hızlara doğrudan birim ver: yavaş olan günde 1 birimse, 3 kat hızlı olan 3 birim yapar.'),
 ornek(1,'Bir ustanın çalışma hızı çırağının 3 katıdır. İkisi sabit hızla birlikte bir işi 6 günde bitiriyor. Usta tek başına kaç günde bitirir?',['Günlük: usta 3, çırak 1','İş: 6 · 4 = 24','24 ÷ 3'],'8 gün'),
 ornek(2,'Mert, Naz’dan %50 daha hızlı çalışıyor. Naz bir arşivi 30 saatte düzenliyor. Hızları sabitse ikisi birlikte kaç saatte düzenler?',['Mert: 20 saat',f'{fr(1,20)} + {fr(1,30)} = {fr(1,12)}'],'12 saat'),
 hata('B’nin süresi 30 saat; A %50 daha hızlı. A’nın süresi?','30’un yarısı: 15',f'30 · {fr(2,3)} = 20'))

B6=kutu2(6,'İşçi × Gün × Saat',468,
 p('İşçilerin <b>verimi eşit ve sabitse</b> toplam emek <b>işçi · gün · saat</b> çarpımıdır. Bu çarpım yapılan işle doğru orantılıdır.')
 +K(f'{fr("işçi₁ · gün₁ · saat₁","iş₁")} = {fr("işçi₂ · gün₂ · saat₂","iş₂")}')
 +p('İş aynıysa paydalar yazılmaz; çarpımlar eşitlenir.')
 +tablo(['Ne sabit?','Ne artarsa?','Sonuç'],[['İş','işçi sayısı','gün azalır'],['İş','günlük saat','gün azalır'],['Gün ve saat','iş miktarı','işçi artar'],['İşçi ve saat','iş miktarı','gün artar']],'genis'),
 ornek(1,'Eşit verimli 6 işçi günde 8 saat çalışarak bir işi 15 günde bitiriyor. Aynı işi 10 işçi günde 9 saat çalışarak kaç günde bitirir?',['6 · 15 · 8 = 10 · g · 9','720 = 90g'],'g = 8 gün'),
 ornek(2,'Eşit verimli 4 işçi günde 5 saat çalışarak 6 günde 240 m² parke döşüyor. 6 işçi günde 8 saatle 5 günde kaç m² döşer?',['Emek: 4·5·6 = 120 → 240 m²','6·8·5 = 240 emek'],'480 m²'),
 hata('4 işçi 12 günde; 8 eşit verimli işçi?','işçi 2 kat → 24 gün','işçi 2 kat → 6 gün'))

def havuz():
    s=f'<svg viewBox="0 0 330 150" width="318" height="145" font-family="DejaVu Sans" font-size="10.5" fill="{KOYU}">'
    s+=f'<rect x="80" y="72" width="140" height="62" fill="#cdebdc"/><path d="M80 34V134H220V34" fill="none" stroke="{KOYU}" stroke-width="2.4"/>'
    s+=f'<path d="M36 16H108V30" fill="none" stroke="{YESIL}" stroke-width="7"/><path d="M108 36V68" stroke="{YESIL}" stroke-width="2" stroke-dasharray="4 3"/>'
    s+=f'<text x="120" y="20" font-weight="700">dolduran (+)</text>'
    s+=f'<path d="M220 84H248" stroke="{KIRMIZI}" stroke-width="7"/><text x="254" y="81">ortadaki</text><text x="254" y="95">boşaltan (−)</text>'
    s+=f'<path d="M220 128H248" stroke="{KIRMIZI}" stroke-width="7"/><text x="254" y="125">tabandaki</text><text x="254" y="139">boşaltan (−)</text>'
    s+=f'<path d="M62 84H76M62 134H76M69 84V134" stroke="{KOYU}" stroke-width="1"/><text x="56" y="113" text-anchor="end">h/2</text>'
    s+=f'<path d="M20 34H32M20 134H32M26 34V134" stroke="{KOYU}" stroke-width="1"/><text x="19" y="88" text-anchor="end">h</text>'
    return s+'</svg>'
def grafik():
    s=f'<svg viewBox="0 0 320 150" width="318" height="149" font-family="DejaVu Sans" font-size="10.5" fill="{KOYU}">'
    s+=f'<path d="M30 12V128H308" fill="none" stroke="{KOYU}" stroke-width="1.4"/><text x="36" y="14" font-weight="700">doluluk</text><text x="308" y="143" text-anchor="end" font-weight="700">zaman</text>'
    s+=f'<path d="M30 128L90 68L170 40H228L294 128" fill="none" stroke="{YESIL}" stroke-width="2.6"/>'
    for x in (90,170,228):s+=f'<path d="M{x} {68 if x==90 else 40}V128" stroke="#9cc7b3" stroke-dasharray="3 3"/>'
    for x,t in ((60,'I'),(130,'II'),(199,'III'),(244,'IV')):s+=f'<text x="{x}" y="142" text-anchor="middle" font-weight="700">{t}</text>'
    return s+'</svg>'
B7=kutu2(7,'Havuz Problemleri',574,
 p('Havuz sorusu işçi sorusudur: dolduran musluk işi yapar <b>(+)</b>, boşaltan geri alır <b>(−)</b>. Hepsi sabit hızla akıyorsa 1 saatteki net dolum:')
 +K(f'{fr(1,"dolduran")} − {fr(1,"boşaltan")} = {fr(1,"dolma süresi")}')
 +'<div class="cizim">'+havuz()+grafik()+'</div>'
 +p('<b>Yükseklikteki musluk</b>, su onun seviyesine gelmeden akıtmaz: hesabı alt ve üst bölüm diye ayır.<br><b>Grafikte</b> çizgi ne kadar dikse dolum o kadar hızlıdır. I: hızlı dolum, II: yavaş dolum (boşaltan da açılmış olabilir), III: seviye sabit (giren = çıkan ya da hepsi kapalı), IV: boşalma.'),
 ornek(1,'Bir musluk boş havuzu 8 saatte dolduruyor, tabandaki musluk dolu havuzu 12 saatte boşaltıyor. Sabit hızlı bu iki musluk birlikte açılırsa boş havuz kaç saatte dolar?',[f'{fr(1,8)} − {fr(1,12)} = {fr(1,24)}'],'24 saat'),
 ornek(2,'Dik prizma biçimli boş havuzu sabit hızlı musluk 4 saatte dolduruyor. Yarı yükseklikteki sabit hızlı musluk, depo doluyken üstündeki yarıyı 6 saatte boşaltıyor. İkisi de açıkken havuz kaç saatte dolar?',['Alt yarı: 2 saat',f'Üst yarıda 1 saatte: {fr(1,4)} − {fr(1,12)} = {fr(1,6)}',f'{fr(1,2)} ÷ {fr(1,6)} = 3 saat'],'2 + 3 = 5 saat'),
 hata('Ortadaki boşaltan musluk ne zaman akıtır?','en baştan beri','su o seviyeyi geçince'))

def tz(ad,soru,y,d,neden):
    return (f'<div class="tz"><b class="et">{ad}</b><p>{soru}</p><div class="s">{YOK} {y}</div><div class="s">{VAR} {d}</div><div class="nd">{neden}</div></div>')
B8=('<div class="kutu" style="height:370px"><div class="bas">8. Sık Tuzaklar</div><div class="ic"><div class="dort">'
 +tz('Süre toplamak','20 ve 30 saatte dolduran iki musluk birlikte?','20 + 30 = 50 saat',f'{fr(1,20)} + {fr(1,30)} → 12 saat','Birlikte süre, hızlı olanınkinden kısadır.')
 +tz('Kalanı karıştırmak',f'10 günlük işin {ek(2,5,"’i")} bitti. Aynı hızla kalan kaç gün?',f'10 · {fr(2,5)} = 4',f'10 · {fr(3,5)} = 6','Yapılanı değil, 1’den çıkardığını kullan.')
 +tz('Birim karışıklığı','1 saat 30 dakika kaç saattir?','1,30 saat','1,5 saat','Tüm süreleri aynı birime çevir.')
 +tz('Verimi eşit sanmak','1 usta 2 çırağa denk. 1 usta + 2 çırak kaç çırak eder?','1 + 2 = 3 çırak','2 + 2 = 4 çırak','İşçi formülünden önce herkesi aynı birime çevir.')
 +'</div></div></div>')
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
.kutu{display:flex;flex-direction:column}.kutu>.bas{flex:none;justify-content:flex-start}
.kutu>.ic{flex:1;display:flex;flex-direction:column;min-height:0}
.ust{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;vertical-align:baseline;font-size:13.5px;line-height:19px;padding:2px 0}
.kutu .an{margin:1px 16px;text-align:center}
.kutu .kural{padding:2px 10px}
.h p{min-height:72px;font-size:12.5px;line-height:18px}
.hata{flex:none;min-height:40px}.hata .d{font-size:12.5px}.hata .s{font-size:12.5px}
.tb{border-collapse:collapse;margin:1px auto;font-size:12.5px;text-align:center}
.tb th{background:var(--mz2);color:var(--lacivert)}.tb th,.tb td{border:1px solid var(--kenar);padding:0 14px;height:19px;line-height:17px}
.tb.genis td,.tb.genis th{padding:0 12px}
.zaman{display:flex;margin:2px 24px;border-radius:6px;overflow:hidden;font-weight:700;font-size:12px;text-align:center;line-height:26px}
.cizim{display:flex;align-items:center;justify-content:center;gap:14px}.cizim svg{margin:0}
.dort{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr}
.tz{padding:6px 14px;display:flex;flex-direction:column;justify-content:center;gap:3px;text-align:center}
.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(-n+2){border-bottom:1px solid var(--kenar)}
.tz p{font-size:12.5px;line-height:18px}.tz .s{font-weight:700}.tz .nd{color:var(--ikincil);font-size:11.5px}
.sayfa-sonu{break-after:page;height:0}
.baslik-kutusu .alt{text-wrap:balance}
'''
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • İşçi ve Havuz Problemleri</span>"
SS='<div class="sayfa-sonu"></div>'
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>İşçi ve Havuz Problemleri – Konu Özeti</title><style>{CSS}</style></head><body>'
   '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>İşçi ve Havuz Problemleri</h1>'
   '<div class="alt">Konu Özeti&nbsp;• İş&nbsp;ve&nbsp;zaman&nbsp;• Birlikte&nbsp;çalışma&nbsp;• Sıralı&nbsp;çalışma&nbsp;• Havuz&nbsp;problemleri</div></div></div>'
   '<div class="serit"><b>Hep şunu sor: 1 günde (1 saatte) işin ne kadarı yapılıyor?</b></div>'
   '<div class="bolum">İŞÇİ VE HAVUZ PROBLEMLERİ <span class="t">(TYT Matematik)</span></div>'
   f'{B1}{B2}{SS}{B3}{B4}{SS}{B5}{B6}{SS}{B7}{B8}</body></html>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
