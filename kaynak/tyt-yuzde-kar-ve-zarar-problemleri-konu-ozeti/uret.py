"""TYT Yüzde, Kâr ve Zarar Problemleri konu özeti (yeşil tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-yuzde-kar-ve-zarar-problemleri-konu-ozeti'
KIRMIZI,YESIL,KOYU='#d02a2a','#12894f','#0f5c3a'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
ek=lambda a,b,e:f'<span style="white-space:nowrap">{fr(a,b)}{e}</span>'
YOK,VAR=f'<b style="color:{KIRMIZI}">✗</b>',f'<b style="color:{YESIL}">✓</b>'

# ---------- denetimler ----------
def y(a):return F(a,100)                    # yüzde a
# 1
x=F(72)/y(30);assert x==240 and x*y(45)==108
assert F(14,40)*100==35 and F(16,64)*100==25 and F(64,16)*100==400
assert [y(a) for a in (10,20,25,50,75)]==[F(1,10),F(1,5),F(1,4),F(1,2),F(3,4)]
# 2
assert 600*(1+y(15))==690 and F(310-250,250)*100==24
assert F(50-40,40)*100==25 and F(50-40,50)*100==20
# 3
assert 100*(1+y(20))==120 and 120*(1-y(20))==96
assert (1+y(10))*(1+y(30))==1+y(43)
assert 800*(1-y(25))*(1+y(20))==720
assert (1-y(30))*(1-y(10))==1-y(37)
# 4
assert 350*(1+y(18))==413 and 600*(1-y(15))==510
assert F(320)/(1-y(20))==400 and 320*(1+y(20))==384
# 5
assert 100*(1+y(50))==150 and 150*(1-y(20))==120
assert 900*(1-y(30))==630 and 600*(1+y(5))==630
assert 160*(1-y(25))==120
assert (1+y(40))*(1-y(40))==1-y(16)
# 6
a1,a2=F(600)/(1+y(20)),F(600)/(1-y(20));assert (a1,a2)==(500,750) and F(a1+a2-1200,a1+a2)*100==4
mal=50*20;sat=30*20*(1+y(40))+20*20*(1-y(10));assert mal==1000 and 30*20*(1+y(40))==840 and 20*20*(1-y(10))==360 and F(sat-mal,mal)*100==20
kalan=500*(1+y(7))-300*(1+y(25));assert kalan==160 and F(200-kalan,200)*100==20
# 7
assert 100*12==1200 and 1200*(1+y(20))==1440 and 100*(1-y(20))==80 and F(1440,80)==18
assert F(840)/(1+y(20))==700 and 840-700==140
assert 400*y(5)==20 and 400-20==380
assert F(220)/(1+y(10))==200 and 220*(1-y(10))==198
# 8
assert 100*(1-y(50))*(1+y(100))==100
assert F(125-100,125)*100==20
assert F(30)/y(20)==150 and 30*y(20)==6
assert 400-400*y(20)==320 and F(400)/(1+y(20))!=320
def ornek(no,soru,cozum,cevap):
    return f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p><div class="y">{"<br>".join(cozum)}<div class="cv">{cevap}</div></div></div>'
def hata(durum,yanlis,dogru):
    return f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}</div><div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>'
def kutu(no,ad,ust,o1,o2,h_):
    return f'<div class="kutu"><div class="bas">{no}. {ad}</div><div class="ic">{ust}<div class="iki">{o1}{o2}</div>{h_}</div></div>'


def tablo(bas_,satirlar,sinif=''):
    return (f'<table class="tb {sinif}">'+('<tr>'+''.join(f'<th>{h}</th>' for h in bas_)+'</tr>' if bas_ else '')
            +''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in satirlar)+'</table>')
def akis(dugumler,oklar,not_):
    g=''
    for i,(ad,deger) in enumerate(dugumler):
        g+=f'<div class="dg"><span>{ad}</span><b>{deger}</b></div>'
        if i<len(oklar):g+=f'<div class="ok_"><span>{oklar[i][0]}</span><i>→</i><span>{oklar[i][1]}</span></div>'
    return f'<div class="akis">{g}</div><div class="akis-not">{not_}</div>'
kural=lambda *s:'<div class="kural">'+'<br>'.join(s)+'</div>'

# ---------- 1 ----------
B1=kutu(1,'Yüzde Hesabı',
 kural('a sayısının <b>%b’si</b>: a · '+fr('b',100),'%b’si A olan sayı: <b>A : '+fr('b',100)+'</b>')
 +'<div class="kural ek_">A, B’nin yüzde kaçı: '+fr('A','B')+' · 100</div>'
 +tablo([],[['<b>Yüzde</b>','%10','%20','%25','%50','%75'],['<b>Kesir</b>',fr(1,10),fr(1,5),fr(1,4),fr(1,2),fr(3,4)]],'yatay'),
 ornek(1,'%30’u 72 olan sayının %45’i kaçtır?',['x · 0,30 = 72 , x = 240','240 · 0,45 = 108'],'108'),
 ornek(2,'40 kişilik bir sınıfta 14 öğrenci gözlüklüdür. Gözlüklüler sınıfın yüzde kaçıdır?',[fr(14,40)+' · 100 = 35'],'%35'),
 hata('“16, 64’ün yüzde kaçıdır?”','%400','%25'))
# ---------- 2 ----------
B2=kutu(2,'Yüzde Artış ve Azalış',
 kural('Artış ve azalışı tek <b>çarpanla</b> yaz.','Değişim yüzdesi = '+fr('fark','<b>ilk</b> değer')+' · 100')
 +tablo(['Değişim','Çarpan','Yeni değer'],[['%20 artış','1,20','1,20 · x'],['%15 azalış','0,85','0,85 · x'],['%40 azalış','0,60','0,60 · x']]),
 ornek(1,'Fiyatı 600 TL olan bir monta %15 zam yapılıyor. Yeni fiyat kaç TL olur?',['600 · 1,15 = 690'],'690 TL'),
 ornek(2,'Bir mahalledeki bisiklet sayısı 250’den 310’a çıkıyor. Artış yüzde kaçtır?',['310 − 250 = 60',fr(60,250)+' · 100 = 24'],'%24'),
 hata('Fiyat 40 TL’den 50 TL’ye çıktı.',fr(10,50)+' → %20',fr(10,40)+' → %25'))
# ---------- 3 ----------
B3=kutu(3,'Art Arda Değişim',
 kural('Art arda değişimlerde <b>çarpanlar çarpılır</b>, yüzdeler toplanmaz.','Her yeni yüzde, bir önceki sonuçtan alınır.')
 +akis([('Başlangıç','100'),('Zamlı','120'),('Son','96')],[('%20 zam','· 1,20'),('%20 indirim','· 0,80')],'%20 zam + %20 indirim = <b>%4 azalış</b>'),
 ornek(1,'Bir ürüne önce %10, sonra %30 zam yapılıyor. Toplam artış yüzde kaçtır?',['1,10 · 1,30 = 1,43'],'%43'),
 ornek(2,'Önce %25 indirim, sonra %20 zam gören bir ayakkabı 720 TL oluyor. İlk fiyatı kaç TL’dir?',['x · 0,75 · 1,20 = 720','0,90x = 720'],'x = 800 TL'),
 hata('%30 indirim, ardından %10 indirim','toplam %40','toplam %37'))
# ---------- 4 ----------
B4=kutu(4,'Alış, Satış, Kâr, Zarar',
 kural('<b>Satış = Alış + Kâr</b> &nbsp;,&nbsp; <b>Satış = Alış − Zarar</b>','Aksi söylenmedikçe kâr ve zarar yüzdesi <b>alıştan</b> (maliyetten) hesaplanır.','“Satış fiyatı üzerinden” denirse yüzdeyi satıştan al.')
 +tablo(['Durum','Alış','Satış'],[['%30 kâr','100x','130x'],['%10 zarar','100x','90x'],['Satış üzerinden %20 kâr','80x','100x']]),
 ornek(1,'Alışı 350 TL olan bir saat %18 kârla kaç TL’ye satılır?',['350 · 1,18 = 413'],'413 TL'),
 ornek(2,'Bir çanta 510 TL’ye satılınca %15 zarar ediliyor. Çantanın alış fiyatı kaç TL’dir?',['0,85x = 510'],'x = 600 TL'),
 hata('%20 zararla 320 TL’ye satılan malın alışı','320 · 1,20 = 384','320 : 0,80 = 400'))
# ---------- 5 ----------
B5=kutu(5,'Etiket ve İndirim',
 kural('<b>İndirim</b> etiket fiyatından, <b>kâr</b> alış fiyatından hesaplanır.','Alış fiyatı verilmemişse 100x seç.')
 +akis([('Alış','100x'),('Etiket','150x'),('Satış','120x')],[('%50 fazlası','· 1,50'),('%20 indirim','· 0,80')],'Kâr: 120x − 100x = 20x → <b>%20 kâr</b>'),
 ornek(1,'Etiketi 900 TL olan ürün %30 indirimle satılınca %5 kâr ediliyor. Alış fiyatı kaç TL’dir?',['Satış: 900 · 0,70 = 630','1,05x = 630'],'x = 600 TL'),
 ornek(2,'Alışın %60 fazlasıyla etiketlenen bir ürün %25 indirimle satılıyor. Kâr yüzde kaçtır?',['Alış 100x, etiket 160x','160x · 0,75 = 120x'],'%20 kâr'),
 hata('Alışın %40 fazlası etiket, sonra %40 indirim','ne kâr ne zarar','%16 zarar'))
# ---------- 6 ----------
B6=kutu(6,'Birden Çok Mal',
 kural('<b>Toplam kâr = toplam satış − toplam maliyet</b>','Kâr yüzdesini toplam maliyetten hesapla.','İki malı da 600 TL’ye sat: birinde %20 kâr, diğerinde %20 zarar olsun.')
 +tablo(['','Alış','Satış'],[['%20 kârlı mal','500 TL','600 TL'],['%20 zararlı mal','750 TL','600 TL'],['<b>Toplam</b>','<b>1250 TL</b>','<b>1200 TL</b>']])+'<div class="akis-not">50 TL zarar: 1250’nin <b>%4’ü</b></div>',
 ornek(1,'Kilosu 20 TL’den 50 kg elma alan manav, 30 kg’ını %40 kârla, kalanını %10 zararla satıyor. Toplam kâr yüzde kaçtır?',['Maliyet: 1000 TL','Satış: 840 + 360 = 1200 TL'],'%20 kâr'),
 ornek(2,f'Alış fiyatları aynı olan ürünlerinin {ek(3,5,"’ini")} %25 kârla satan satıcı, toplamda %7 kâr etmek için kalanını yüzde kaç zararla satmalıdır?',['Maliyet 500x, hedef satış 535x','İlk 3’ü 375x, kalan 2’si 160x','200x − 160x = 40x'],'%20 zarar'),
 hata('Aynı fiyata biri %20 kârlı, biri %20 zararlı','ne kâr ne zarar','%4 zarar'))
# ---------- 7 ----------
B7=kutu(7,'Fire, KDV ve Komisyon',
 kural('Bu üçünde yüzdenin <b>neyin üzerinden</b> alındığına bak.')
 +tablo([],[['<b>Fire</b>','Maliyet alınan malın tümünden, satış geliri yalnız kalan maldan hesaplanır.'],
            ['<b>KDV</b>','KDV’li fiyat = KDV’siz fiyat · (1 + oran). Geri dönerken <b>bölersin</b>.'],
            ['<b>Komisyon</b>','Hangi tutardan alındığını sorudan oku. Satıştan %5 ise 400 TL’lik satışta 20 TL komisyon çıkar, satıcıya 380 TL kalır.']],'acik'),
 ornek(1,'Kilosu 12 TL’den alınan 100 kg domatesin %20’si çürüyor. Toplamda %20 kâr için kalanın kilosu kaç TL’ye satılmalıdır?',['Maliyet 1200, hedef satış 1440','Kalan 80 kg , 1440 : 80'],'18 TL'),
 ornek(2,'KDV oranı %20 olsun. KDV dahil fiyatı 840 TL olan üründeki KDV kaç TL’dir?',['840 : 1,20 = 700','840 − 700 = 140'],'140 TL'),
 hata('KDV %10 olsun. KDV dahil 220 TL’nin KDV’sizi','220 · 0,90 = 198','220 : 1,10 = 200'))
# ---------- 8 ----------
def tuzak(no,soru,yanlis,dogru,aciklama):
    return (f'<div class="tz"><b class="et">Tuzak {no}</b><p>{soru}</p><div class="sc"><div>{YOK} {yanlis}</div><div>{VAR} <b>{dogru}</b></div></div>'
            f'<div class="ac">{aciklama}</div></div>')
B8=('<div class="kutu"><div class="bas">8. Sık Tuzaklar</div><div class="ic"><div class="dort">'
 +tuzak(1,'%50 azalan bir değer eski hâline dönmek için yüzde kaç artmalı?','%50','%100','100 → 50 → 100<br>50’yi 50 artırman gerekir.')
 +tuzak(2,'A, B’den %25 fazlaysa B, A’dan yüzde kaç azdır?','%25','%20','B = 100, A = 125<br>Fark 25, bu kez 125’e bölünür.')
 +tuzak(3,'%20’si 30 olan sayı kaçtır?','30 · 0,20 = 6','30 : 0,20 = 150','Aranan sayı bütündür,<br>30’dan büyük olmalı.')
 +tuzak(4,'Satış fiyatı üzerinden %20 kârla 400 TL’ye satılan malın alışı kaç TL’dir?','400 : 1,20','400 · 0,80 = 320','Kâr satışın %20’si: 80 TL<br>Alış: 400 − 80')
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
'''
CSS+='''
.sayfa{display:flex;flex-direction:column;gap:12px;height:952px;break-after:page}
.sayfa.ilk{height:752px;gap:8px}.sayfa.son{break-after:auto}
.sayfa>.kutu{flex:1 1 auto;display:flex;flex-direction:column;margin:0 2px 0 0}
.sayfa>.kutu>.bas{flex:none;justify-content:flex-start}
.sayfa>.kutu>.ic{flex:1;display:flex;flex-direction:column}
.iki{flex:1}.hata{flex:none}
.tb{margin:2px auto 7px;border-collapse:collapse;font-size:13px;text-align:center}
.tb th{background:var(--mz2);color:var(--lacivert);padding:0 16px;height:21px;border:1px solid var(--kenar)}
.tb td{padding:0 16px;height:21px;border:1px solid var(--kenar)}
.tb.yatay td{padding:1px 18px}
.tb.acik{width:92%;text-align:left}.tb.acik td{padding:3px 12px}
.akis{display:flex;justify-content:center;align-items:center;gap:10px;margin:4px 0 2px}
.dg{border:1.5px solid var(--mavi);background:var(--mz1);border-radius:8px;width:96px;text-align:center;padding:4px 0;font-size:12px;color:var(--ikincil)}
.dg b{display:block;font-size:17px;color:var(--lacivert)}
.ok_{width:100px;text-align:center;font-size:12px;line-height:16px;color:var(--lacivert)}
.ok_ i{display:block;font-style:normal;font-size:20px;color:var(--mavi);line-height:18px}
.akis-not{text-align:center;font-size:13.5px;margin:2px 0 7px}
.ilk .kural{padding:3px 10px 1px;line-height:19px}.ilk .kural.ek_{padding-top:0}
.ilk .tb{margin-bottom:4px;font-size:12.5px}.ilk .tb td,.ilk .tb th{height:18px}.ilk .tb.yatay td{padding:0 18px}
.ilk .h{padding:3px 13px 4px}.ilk .h p{font-size:13px;line-height:18px;margin:1px 0 3px;min-height:36px}
.ilk .h .y{padding:2px 4px 3px;line-height:18px}.ilk .hata{min-height:32px;padding:2px 13px}
.genis .kural{font-size:15px;line-height:24px;padding:11px 14px 7px}
.genis .tb{font-size:14px;margin:4px auto 12px}.genis .tb td,.genis .tb th{height:26px}
.genis .akis{margin:9px 0 6px}.genis .akis-not{font-size:14.5px;margin-bottom:12px}
.genis .h{padding:11px 15px 12px}.genis .h p{font-size:14.5px;line-height:21px;margin:6px 0 8px}
.genis .h .y{font-size:14.5px;line-height:23px;padding:9px 4px}.genis .cv{font-size:15.5px}
.genis .hata{min-height:42px;font-size:14px}.genis .hata .d{font-size:14px}.genis .et{font-size:13px}
.sik .kural{padding:7px 14px 3px;line-height:21px}.sik .akis{margin:5px 0 3px}.sik .akis-not{margin-bottom:7px}
.sik .tb{margin-bottom:7px}.sik .tb td,.sik .tb th{height:22px}
.sik .h{padding:7px 15px 8px}.sik .h p{margin:3px 0 5px;line-height:20px}.sik .h .y{padding:5px 4px;line-height:21px}
.dort{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr}
.tz{padding:10px 14px;display:flex;flex-direction:column;justify-content:center;text-align:center}
.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}
.tz p{font-size:14px;line-height:20px;margin:5px 0 8px}
.sc{display:flex;justify-content:center;gap:20px;font-size:14.5px;background:#fff5f5;border-radius:6px;padding:6px 4px}
.ac{font-size:13px;line-height:20px;color:var(--ikincil);margin-top:8px}
'''
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Yüzde, Kâr ve Zarar Problemleri</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Yüzde, Kâr ve Zarar Problemleri – Konu Özeti</title><style>{CSS}</style></head><body>'
   '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Yüzde, Kâr ve Zarar Problemleri</h1>'
   '<div class="alt">Konu Özeti&nbsp;• Yüzde hesabı&nbsp;• Kâr ve zarar&nbsp;• Sık tuzaklar</div></div></div>'
   '<div class="serit"><b>Önce yüzdenin neyin üzerinden alındığını bul.</b> Tutar verilmemişse 100x seç.</div>'
   '<div class="bolum">YÜZDE, KÂR VE ZARAR PROBLEMLERİ <span class="t">(TYT Matematik)</span></div>'
   f'<div class="sayfa ilk">{B1}{B2}</div><div class="sayfa genis">{B3}{B4}</div><div class="sayfa genis sik">{B5}{B6}</div>'
   f'<div class="sayfa genis son">{B7}{B8}</div></body></html>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
