"""TYT Yaş Problemleri konu özeti (yeşil tema). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-yas-problemleri-konu-ozeti'
KIRMIZI,YESIL,KOYU='#d02a2a','#12894f','#0f5c3a'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
ek=lambda a,b,e:f'<span style="white-space:nowrap">{fr(a,b)}{e}</span>'
YOK,VAR=f'<b style="color:{KIRMIZI}">✗</b>',f'<b style="color:{YESIL}">✓</b>'

# ---------- denetimler ----------
x=14;assert x+6==2*(x-4)
assert 15-3==12 and 15+5==20
assert (38+41+9,42+45+13)==(88,100) and 88+3*4==100
assert 46+4*3==58
t=7;assert 51+3*t==72
assert 17-11==27-21==6 and F(17,11)!=F(27,21)
k=14;assert 3*k-k==28
t=5;assert 19+t==2*(7+t) and 19-7==12
x=10;assert 4*x+5==3*(x+5)
k=4;assert F(3*k+4,5*k+4)==F(2,3) and (3*k,5*k)==(12,20)
y=12;x=2*y-4;assert x+y==32 and x-y==y-4 and x==20
assert 35-25==25-15
assert (2030-2012,2030-2021)==(18,9) and 2020<2021 and 2020-2012==8
assert (2031-2009)+(2031-2013)==40
assert 76-6==70 and 70-2*10==50 and 6<10
assert (4*24-2*39)/2==9
s=12;assert 3*s+4==2*(s+2*4) and 3*s==36 and 7+5==s
t=9;assert 30+t==3*(4+t)
t=16;assert 32+t==2*(8+t) and 8+t==24
assert 20+2*7==34
k=6;assert 5*k-2*k==18

def ornek(no,soru,cozum,cevap):
    return f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p><div class="y">{"<br>".join(cozum)}<div class="cv">{cevap}</div></div></div>'
def hata(durum,yanlis,dogru):
    return f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}</div><div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>'
def kutu(no,ad,ust,o1,o2,h_):
    return f'<div class="kutu"><div class="bas">{no}. {ad}</div><div class="ic">{ust}<div class="iki">{o1}{o2}</div>{h_}</div></div>'


def tablo(bas,satirlar,sinif=''):
    return (f'<table class="tb {sinif}"><tr>'+''.join(f'<th>{a}</th>' for a in bas)+'</tr>'
            +''.join('<tr>'+''.join(f'<td>{a}</td>' for a in s)+'</tr>' for s in satirlar)+'</table>')
def ust(kural,ek='',alt=''):
    a=f'<div class="alt-not">{alt}</div>' if alt else ''
    return f'<div class="ust"><div class="kural">{kural}</div>{ek}{a}</div>'

B1=kutu(1,'Geçmiş ve Gelecek',ust('Bugünkü yaşa <b>x</b> de.<br>Geçmişe giderken <b>çıkar</b>, geleceğe giderken <b>ekle</b>.',
 tablo(['','t yıl önce','Bugün','t yıl sonra'],[['Yaş','x − t','x','x + t'],['Örnek (t = 4)','11','15','19']])),
 ornek(1,'Ali’nin 6 yıl sonraki yaşı, 4 yıl önceki yaşının 2 katıdır. Ali bugün kaç yaşındadır?',['x + 6 = 2(x − 4)','x + 6 = 2x − 8'],'x = 14'),
 ornek(2,'Selin’in 3 yıl önceki yaşı 12’dir. Selin’in 5 yıl sonraki yaşı kaçtır?',['x − 3 = 12 , x = 15','15 + 5'],'20'),
 hata('“5 yıl önceki yaşının 3 katı”','3x − 5','3(x − 5)'))

B2=kutu(2,'Yaşlar Toplamı',ust('<b>n</b> kişinin yaşları toplamı <b>t</b> yılda <b>n · t</b> değişir.<br>Sonrası için ekle, öncesi için çıkar.',
 tablo(['','Anne','Baba','Çocuk','Toplam'],[['Bugün','38','41','9','88'],['4 yıl sonra','42','45','13','88 + 3 · 4 = 100']])),
 ornek(1,'4 kardeşin yaşları toplamı 46’dır. Bu toplam 3 yıl sonra kaç olur?',['Artış: 4 · 3 = 12','46 + 12'],'58'),
 ornek(2,'3 arkadaşın yaşları toplamı 51’dir. Kaç yıl sonra toplam 72 olur?',['51 + 3t = 72','3t = 21'],'t = 7'),
 hata('3 kişinin toplamı T ise 5 yıl sonra?','T + 5','T + 15'))

B3=kutu(3,'Yaş Farkı',ust('İki kişinin <b>yaş farkı hiç değişmez.</b><br>Yaşların oranı ise zamanla değişir.',
 tablo(['','Abla','Kardeş','Fark','Oran'],[['Bugün','17','11','<b>6</b>',fr(17,11)],['10 yıl sonra','27','21','<b>6</b>',fr(27,21)]]),
 'Soruda fark verildiyse ya da bulunabiliyorsa önce onu yaz.'),
 ornek(1,'Bir baba ile kızının yaş farkı 28’dir. Babanın yaşı kızının yaşının 3 katı olduğunda kız kaç yaşında olur?',['Kız k , baba 3k','3k − k = 28 , 2k = 28'],'k = 14'),
 ornek(2,'Ağabey 19, kardeşi 7 yaşındadır. Kaç yıl sonra ağabeyin yaşı kardeşininkinin 2 katı olur?',['Fark: 19 − 7 = 12','2 kat olunca kardeş 12 yaşında','12 − 7'],'5 yıl'),
 hata('Fark bugün 8. 10 yıl sonra fark?','8 + 10 = 18','8'))

B4=kutu(4,'Kat ve Oran',ust('“Katı” hangi zaman için söylendiyse o zamanın yaşlarını yaz.<br>Oran verildiyse yaşlara <b>3k, 5k</b> gibi değer ver.',
 tablo(['Cümle','Matematik'],[['Anne kızının 3 katı yaşında','kız x , anne 3x'],['5 yıl sonra 2 katı olacak','3x + 5 = 2(x + 5)'],['Yaşlarının oranı '+fr(3,5),'3k ve 5k']],'sol')),
 ornek(1,'Bir baba oğlunun 4 katı yaşındadır. 5 yıl sonra 3 katı yaşında olacaktır. Oğul bugün kaç yaşındadır?',['4x + 5 = 3(x + 5)','4x + 5 = 3x + 15'],'x = 10'),
 ornek(2,f'Ece ile Mert’in yaşlarının oranı {ek(3,5,"’tir")}. 4 yıl sonra oran {fr(2,3)} olacaktır. Mert bugün kaç yaşındadır?',['3(3k + 4) = 2(5k + 4)','k = 4'],'5 · 4 = 20'),
 hata('“5 yıl sonra 2 katı olacak”','3x + 5 = 2x','3x + 5 = 2(x + 5)'))

B5=kutu(5,'“Ben Senin Yaşındayken”',ust('İki zamanı tabloya yaz.<br><b>Fark her sütunda aynıdır.</b>',
 '<div class="yan"><div><div class="soz">“Ben senin yaşındayken sen <b>a</b> yaşındaydın.”</div>'
 +tablo(['','O zaman','Bugün'],[['Ben (büyük)','y','x'],['Sen (küçük)','a','y']])
 +'<div class="fark">x − y = y − a</div></div>'
 +'<div><div class="soz">“Sen benim yaşıma geldiğinde ben <b>b</b> olacağım.”</div>'
 +tablo(['','Bugün','O zaman'],[['Ben (büyük)','x','b'],['Sen (küçük)','y','x']])
 +'<div class="fark">x − y = b − x</div></div></div>'),
 ornek(1,'“Ben senin yaşındayken sen 4 yaşındaydın.” Bugün ikisinin yaşları toplamı 32 ise büyük olan kaç yaşındadır?',['x − y = y − 4 , x = 2y − 4','3y − 4 = 32 , y = 12'],'x = 20'),
 ornek(2,'25 yaşındaki Arda: “Sen benim yaşıma geldiğinde ben 35 olacağım.” Arda’nın konuştuğu kişi kaç yaşındadır?',['Fark: 35 − 25 = 10','25 − 10'],'15'),
 hata('Sen 4 yaşındayken benim yaşım?','x','x − (y − 4)'))

B6=kutu(6,'Doğum Yılı',ust('<b>Yaş = bulunulan yıl − doğum yılı</b><br>Doğum yılı küçük olan daha büyüktür.',
 tablo(['','Doğum yılı','2020’deki yaşı','2030’daki yaşı'],[['Deniz','2012','8','18'],['Can','2021','doğmadı','9']]),
 '<b>Doğmamış kişiye eksi yaş yazma.</b> O yılın toplamına onu katma.'),
 ornek(1,'2009 doğumlu Elif ile 2013 doğumlu kardeşinin 2031 yılındaki yaşları toplamı kaçtır?',['2031 − 2009 = 22','2031 − 2013 = 18'],'22 + 18 = 40'),
 ornek(2,'Anne, baba ve 6 yaşındaki çocuğun yaşları toplamı bugün 76’dır. 10 yıl önce ailenin yaşları toplamı kaçtı?',['Anne + baba = 76 − 6 = 70','10 yıl önce çocuk yoktu.','70 − 2 · 10'],'50'),
 hata('Örnek 2’de 10 yıl önceki toplam','76 − 3 · 10 = 46','70 − 2 · 10 = 50'))

B7=kutu(7,'Aile ve Ortalama',ust('<b>Toplam = yaş ortalaması · kişi sayısı</b><br>Ortalama verildiyse önce toplamı bul.',
 tablo(['t yıl sonra (kimse ayrılmaz, katılmazsa)','Değişim'],[['Her kişinin yaşı','t artar'],['n kişinin yaş toplamı','n · t artar'],['Yaş ortalaması','t artar']],'sol')),
 ornek(1,'Anne, baba ve iki çocuğun yaş ortalaması 24’tür. Anne ile babanın yaş ortalaması 39 ise çocukların yaş ortalaması kaçtır?',['Toplam: 4 · 24 = 96','Anne + baba: 2 · 39 = 78','(96 − 78) : 2'],'9'),
 ornek(2,'Bir anne, iki çocuğunun yaşları toplamının 3 katı yaşındadır. 4 yıl sonra bu toplamın 2 katı yaşında olacaktır. Anne kaç yaşındadır?',['Toplam s , anne 3s','3s + 4 = 2(s + 8) , s = 12'],'3s = 36'),
 hata('4 kişinin ortalaması 5 yıl sonra?','5 · 4 = 20 artar','5 artar'))

def tuzak(no,ad,soru,yanlis,dogru,not_):
    return (f'<div class="tz"><b class="et">{no}) {ad}</b><p>{soru}</p><div class="s">{YOK} {yanlis}</div>'
            f'<div class="s">{VAR} {dogru}</div><div class="n">{not_}</div></div>')
B8=('<div class="kutu"><div class="bas">8. Sık Tuzaklar</div><div class="ic dort">'
 +tuzak(1,'Tek kişiyi büyütmek','Anne 30, kızı 4 yaşında. Kaç yıl sonra anne kızının 3 katı yaşında olur?','30 + t = 3 · 4','30 + t = 3(4 + t) , t = 9','Zaman herkes için geçer.')
 +tuzak(2,'Soruyu yarıda bırakmak','Baba 32, oğlu 8 yaşında. Baba oğlunun 2 katı olduğunda oğul kaç yaşında olur?','16','8 + 16 = 24','t süredir, yaş değildir.')
 +tuzak(3,'Kişi sayısını unutmak','İki kardeşin yaşları toplamı 20’dir. Kaç yıl sonra toplam 34 olur?','20 + t = 34 , t = 14','20 + 2t = 34 , t = 7','Her kardeş t yaş büyür.')
 +tuzak(4,'Farkı bir yaşa eşitlemek',f'Yaşlarının oranı {fr(2,5)} olan iki kişinin yaş farkı 18’dir. k kaçtır?','5k = 18','5k − 2k = 18 , k = 6','Fark, iki yaşın farkıdır.')
 +'</div></div>')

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
.sayfa{height:953px;display:flex;flex-direction:column;break-after:page;overflow:hidden}
.sayfa:last-child{break-after:auto}
.sayfa>.kutu{flex:1 0 auto;display:flex;flex-direction:column}
.sayfa>.kutu+.kutu{margin-top:10px}
.sayfa>.baslik-kutusu,.sayfa>.serit,.sayfa>.bolum{flex:none;margin-right:2px}
.sayfa>.kutu>.bas{flex:none}
.sayfa>.kutu>.ic{flex:1;display:flex;flex-direction:column}
.ust{flex:1;display:flex;flex-direction:column;justify-content:center;padding:4px 10px 8px;vertical-align:baseline;font-size:inherit;line-height:inherit}
.kural{padding:3px 0 7px;font-size:15px;line-height:22px}
.tb{margin:0 auto;border-collapse:collapse;font-size:13.5px;text-align:center}
.tb th{background:var(--mz2);color:var(--lacivert);padding:2px 14px;border:1px solid var(--kenar);height:25px}
.tb td{padding:2px 14px;border:1px solid var(--kenar);height:27px}
.tb td:first-child{font-weight:700;color:var(--lacivert);background:var(--mz1)}
.tb.sol td:first-child{font-weight:400;color:var(--metin);background:#fff;text-align:left}
.tb.sol td:last-child{font-weight:700;color:var(--lacivert)}
.tb .frac{font-size:.8em}
.alt-not{text-align:center;font-size:13px;margin-top:7px;color:var(--ikincil)}
.yan{display:grid;grid-template-columns:1fr 1fr;gap:14px}.yan .tb td,.yan .tb th{padding:2px 9px}
.soz{text-align:center;font-size:13px;line-height:18px;margin:2px 0 6px;min-height:36px}
.fark{text-align:center;font-weight:700;color:var(--lacivert);font-size:14.5px;margin:5px 0 0}
.h .y{padding:5px 4px 6px;line-height:21px}
.hata{flex:none;min-height:38px}
.sayfa:first-child .h p{min-height:38px}
.sayfa:first-child .tb td{height:23px}.sayfa:first-child .tb th{height:23px}
.ic.dort{display:grid!important;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr}
.tz{padding:7px 13px;display:flex;flex-direction:column;justify-content:center;text-align:center}
.tz:nth-child(even){border-left:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}
.tz .et{font-size:13px;text-align:left}
.tz p{margin:3px 0 6px;font-size:13.5px;line-height:19px;text-align:left}
.tz .s{font-weight:700;line-height:22px}
.tz .n{font-size:12.5px;color:var(--ikincil);margin-top:4px}
'''
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Yaş Problemleri</span>"
sayfa=lambda ic:f'<div class="sayfa">{ic}</div>'
ILK=('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Yaş Problemleri</h1>'
   '<div class="alt">Konu Özeti&nbsp;• Geçmiş ve gelecek&nbsp;• Toplam ve fark&nbsp;• Sık tuzaklar</div></div></div>'
   '<div class="serit"><b>Önce “hangi zaman?” diye sor.</b> Herkesin yaşını aynı zamana göre yaz.</div>'
   '<div class="bolum">YAŞ PROBLEMLERİ <span class="t">(TYT Matematik)</span></div>')
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Yaş Problemleri – Konu Özeti</title><style>{CSS}</style></head><body>'
   +sayfa(ILK+B1+B2)+sayfa(B3+B4)+sayfa(B5+B6)+sayfa(B7+B8)+'</body></html>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
