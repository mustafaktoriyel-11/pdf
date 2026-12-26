"""TYT İşçi ve Havuz Problemleri konu özeti (yeni düzen: sayfa başına bir konu). Kullanım: python3 uret.py -> konu-ozeti.html"""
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

def kutu2(no, ad, boy, ust, o1, o2, h):
    return _kaydet(no, ad, '', ust, o1, o2, h)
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
h = lambda *a: 1 / sum(Q(1, x) for x in a)
assert Q(6,15) == Q(2,5) and (1-Q(2,5))/(Q(2,5)/8) == 12
assert h(3,6) == 2 and h(20,30) == 12 and 1/(Q(1,8)-Q(1,12)) == 24
assert (1-3*(Q(1,12)+Q(1,18)))*12 == 7 and Q(12-3,15) + Q(12,30) == 1
def sira(a, b, n):
    for g in range(1, 99):
        n -= a if g % 2 else b
        if n <= 0:
            return g
assert sira(2,1,10) == 7 and sira(2,1,12) == 8 and sira(3,2,30) == 12
assert Q(24,3) == 8 and 20/Q(5,4) == 16 and 1/(Q(1,8)/3) == 24
assert 5*12/10 == 6 and 8*6/4 == 12 and 2*12*6*10/(15*8) == 12
assert 1/(Q(1,4)-Q(1,6)) == 12 and 1/(Q(1,10)+Q(1,15)-Q(1,30)) == Q(15,2)
assert 2+Q(15,60) == Q(9,4) and 2*3+4 == 10 and 12*Q(1,4) == 3

EKCSS = """<style>.ust-k svg{display:block;margin:0 auto;max-width:100%}.ust-k .ip{margin:0 8px;text-align:center;font-size:13px;line-height:19px;background:var(--mz1);border-radius:6px;padding:4px 10px}.ust-k .tb{margin:0 auto}.ust-k .tb td,.ust-k .tb th{border-color:var(--kenar);height:23px;padding:1px 14px;font-size:13px}.ust-k .tb td:last-child{font-weight:700;color:var(--lacivert)}.dort{display:grid;grid-template-columns:1fr 1fr;align-self:stretch}.tz{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center;padding:8px 10px;font-size:13px}.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}.tz p{margin:0;line-height:18px}.tz .s{font-weight:700}.tz .nd{color:#4a5280;font-size:11.5px}.tz svg{margin:0}.baslik-kutusu h1{font-size:17px;line-height:23px}.baslik-kutusu .alt{font-size:10.5px;line-height:14px}.ust-k .an{margin:1px 8px;text-align:center}.zaman{display:flex;align-self:stretch;margin:2px 14px;border-radius:6px;overflow:hidden;font-weight:700;font-size:12px;text-align:center;line-height:26px}.cizim{display:flex;align-items:center;justify-content:center;gap:10px}.cizim svg{margin:0;max-width:50%}</style>"""

S = [
sayfa(1, 'Hız sabit olduğundan her gün işin eşit bir parçası biter. İş t günde bitiyorsa bir günde t parçadan biri yapılır.',
  [('Sabit hızla 8 günde biten bir işin 1 günde kaçta kaçı yapılır?','1/8'),
   ('Sabit hızla 15 günde biten işin 6 günde kaçta kaçı biter?','2/5'),
   ('Grafik, sabit hızla yapılan bir işi gösteriyor. Kalan iş kaç günde biter?<svg width="270" height="100" viewBox="0 0 270 100" style="display:block;margin:3px auto 1px;font-family:inherit"><line x1="46" y1="80" x2="250" y2="80" stroke="#0f5c3a" stroke-width="1.4"/><line x1="46" y1="6" x2="46" y2="80" stroke="#0f5c3a" stroke-width="1.4"/><text x="150" y="96" text-anchor="middle" font-size="11" font-weight="700" fill="#0f5c3a">8</text><text x="40" y="46" text-anchor="end" font-size="12" font-weight="700" fill="#0f5c3a">2/5</text><text x="40" y="84" text-anchor="end" font-size="11" font-weight="700" fill="#0f5c3a">0</text><line x1="46" y1="42" x2="150" y2="42" stroke="#aab1cf" stroke-width="1"/><line x1="150" y1="42" x2="150" y2="80" stroke="#aab1cf" stroke-width="1"/><line x1="46" y1="80" x2="150" y2="42" stroke="#1b8a5a" stroke-width="2.6"/><circle cx="150" cy="42" r="5" fill="#1b8a5a"/><text x="52" y="12" text-anchor="start" font-size="11" font-weight="700" fill="#0f5c3a">biten iş</text><text x="252" y="96" text-anchor="end" font-size="11" font-weight="700" fill="#0f5c3a">gün</text></svg>','12')],
  'Biten kısım = çalışılan gün : toplam gün.', '<div class="ip"><b>Hep şunu sor:</b> 1 günde (1 saatte) işin ne kadarı yapılıyor?</div>'),
sayfa(2, 'İkisi aynı gün içinde birlikte çalışır; o gün yaptıkları işler üst üste eklenir.',
  [('Biri 3, diğeri 6 günde bitirdiği işi birlikte kaç günde bitirir?','2'),
   ('A 20 günde, B 30 günde yapıyor. Birlikte kaç günde bitirirler?','12'),
   ('A ile B bir işi birlikte 8 günde, A tek başına 12 günde bitiriyor. B tek başına kaç günde bitirir?','24')],
  'Birlikte süre, hızlı olanın süresinden de kısadır; ortalama alınmaz.'),
sayfa(3, 'İşin miktarı değişmez. Hangi bölümde kim çalışırsa çalışsın, yapılan parçaların toplamı işin tamamıdır.',
  [('Her kare bir günlük eş iştir; boyalı kısım yapıldı. İşin kaçta kaçı kaldı?<svg width="300" height="40" viewBox="0 0 300 40" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="10" y="4" width="28" height="28" rx="0" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.4"/><rect x="38" y="4" width="28" height="28" rx="0" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.4"/><rect x="66" y="4" width="28" height="28" rx="0" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.4"/><rect x="94" y="4" width="28" height="28" rx="0" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.4"/><rect x="122" y="4" width="28" height="28" rx="0" fill="#fff" stroke="#1b8a5a" stroke-width="1.4"/><rect x="150" y="4" width="28" height="28" rx="0" fill="#fff" stroke="#1b8a5a" stroke-width="1.4"/><rect x="178" y="4" width="28" height="28" rx="0" fill="#fff" stroke="#1b8a5a" stroke-width="1.4"/><rect x="206" y="4" width="28" height="28" rx="0" fill="#fff" stroke="#1b8a5a" stroke-width="1.4"/><rect x="234" y="4" width="28" height="28" rx="0" fill="#fff" stroke="#1b8a5a" stroke-width="1.4"/><rect x="262" y="4" width="28" height="28" rx="0" fill="#fff" stroke="#1b8a5a" stroke-width="1.4"/></svg>','3/5'),
   ('A 12, B 18 günde yapıyor. 3 gün birlikte çalışıyorlar, sonra B ayrılıyor. A kalanı kaç günde bitirir?','7'),
   ('A 15, B 30 günde yapıyor. Birlikte başlıyorlar; A iş bitmeden 3 gün önce ayrılıyor. İş kaç günde biter?','12')],
  'Son bölümün süresi toplam süre değildir; önceki günleri de ekle.'),
sayfa(4, 'Sırayla çalışanlar aynı gün çalışmaz. Bu yüzden iki hız toplanıp her güne yazılamaz.',
  [('İş 10 birim. A günde 2, B günde 1 birim yapıyor; A başlayıp birer gün sırayla çalışıyorlar. İş kaçıncı günde biter?','7'),
   ('A 6, B 12 günde yapıyor. A başlayıp birer gün sırayla çalışırlarsa iş kaç günde biter?','8'),
   ('A 10, B 15 günde yapıyor. A başlayıp birer gün sırayla çalışırlarsa iş kaç günde biter?','12')],
  '1 birim iş, günde 3 birim yapan için günün yalnız üçte biridir.'),
sayfa(5, 'İş = hız × süre sabittir. Hız kaç katına çıkarsa süre o oranda küçülür.',
  [('A’nın hızı B’nin 3 katıdır. B işi 24 günde yapıyorsa A kaç günde yapar?','8'),
   ('A, B’den %25 daha hızlıdır. B işi 20 saatte yapıyorsa A kaç saatte yapar?','16'),
   ('A’nın hızı B’nin 2 katı; birlikte 8 günde bitiriyorlar. B tek başına kaç günde bitirir?','24')],
  'Hız %50 artınca süre %50 azalmaz; hız oranı ters çevrilir.'),
sayfa(6, '6 işçinin 15 günü ile 15 işçinin 6 günü aynı emektir: ikisi de 90 işçi-gün eder. (Günlük saat aynı.)',
  [('Eşit verimli işçilerden üstteki ekip işi 12 günde bitiriyor. Alttaki ekip kaç günde bitirir?<svg width="290" height="58" viewBox="0 0 290 58" style="display:block;margin:3px auto 1px;font-family:inherit"><text x="6" y="16" text-anchor="start" font-size="11" font-weight="700" fill="#0f5c3a">Ekip 1</text><text x="6" y="44" text-anchor="start" font-size="11" font-weight="700" fill="#0f5c3a">Ekip 2</text><circle cx="66" cy="9" r="5" fill="#1b8a5a"/><path d="M58 26 Q66 10 74 26 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="88" cy="9" r="5" fill="#1b8a5a"/><path d="M80 26 Q88 10 96 26 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="110" cy="9" r="5" fill="#1b8a5a"/><path d="M102 26 Q110 10 118 26 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="132" cy="9" r="5" fill="#1b8a5a"/><path d="M124 26 Q132 10 140 26 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="154" cy="9" r="5" fill="#1b8a5a"/><path d="M146 26 Q154 10 162 26 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="66" cy="37" r="5" fill="#1b8a5a"/><path d="M58 54 Q66 38 74 54 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="88" cy="37" r="5" fill="#1b8a5a"/><path d="M80 54 Q88 38 96 54 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="110" cy="37" r="5" fill="#1b8a5a"/><path d="M102 54 Q110 38 118 54 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="132" cy="37" r="5" fill="#1b8a5a"/><path d="M124 54 Q132 38 140 54 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="154" cy="37" r="5" fill="#1b8a5a"/><path d="M146 54 Q154 38 162 54 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="176" cy="37" r="5" fill="#1b8a5a"/><path d="M168 54 Q176 38 184 54 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="198" cy="37" r="5" fill="#1b8a5a"/><path d="M190 54 Q198 38 206 54 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="220" cy="37" r="5" fill="#1b8a5a"/><path d="M212 54 Q220 38 228 54 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="242" cy="37" r="5" fill="#1b8a5a"/><path d="M234 54 Q242 38 250 54 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/><circle cx="264" cy="37" r="5" fill="#1b8a5a"/><path d="M256 54 Q264 38 272 54 Z" fill="#9fd4bb" stroke="#1b8a5a" stroke-width="1.6"/></svg>','6'),
   ('Eşit verimli 8 işçi bir işi 6 günde bitiriyor. 4 günde bitmesi için kaç işçi gerekir?','12'),
   ('Eşit verimli 12 işçi günde 6 saatle 10 günde bir iş yapıyor. 15 işçi günde 8 saatle bunun 2 katı işi kaç günde yapar?','12')],
  'İş aynıyken işçi sayısı ile gün ters orantılıdır.'),
sayfa(7, 'Dolum ve boşaltma aynı anda olur. Bir saatte havuzda kalan su, gelen ile gidenin farkıdır.',
  [('Boş havuzu biri 3, diğeri 6 saatte dolduran iki musluk birlikte kaç saatte doldurur?','2'),
   ('4 saatte dolduran musluk ile dolu havuzu 6 saatte boşaltan dip musluğu açılıyor. Boş havuz kaç saatte dolar?','12'),
   ('A 10, B 15 saatte dolduruyor; dipteki C 30 saatte boşaltıyor. Üçü açılırsa boş havuz kaç saatte dolar?','7,5')],
  'Su, musluğun seviyesine gelmeden o musluktan akmaz.'),
sayfa(8, 'Her şeyi aynı birime çevirip “birim zamanda ne yapılıyor?” diye sorarsan bu dört tuzağa düşmezsin.',
  [('2 saat 15 dakika kaç saattir?','2,25'),
   ('1 usta 3 çırağa denktir. 2 usta ile 4 çırak kaç çırak eder?','10'),
   ('12 günlük işin 3/4’ü bitti. Aynı hızla kalan iş kaç gün sürer?','3')]),
]
S[0] = EKCSS + S[0]
YN.yaz_ozet(D, PID, 'İşçi ve Havuz Problemleri', ['İş ve zaman', 'Birlikte çalışma', 'Sonradan katılma ve ayrılma', 'Sırayla çalışma', 'Hız oranı', 'İşçi × gün × saat', 'Havuz', 'Sık tuzaklar'], S)
yesile(D)
