import json,re
from fractions import Fraction as F
import math
W='https://www.mustafaktoriyel.com/2026/12/'
KON=[('Çarpanlar ve Katlar','lgs-carpanlar-ve-katlar-ebob-mu-ekok-mu'),('Üslü İfadeler','lgs-uslu-ifadeler-negatif-usten'),('Kareköklü İfadeler','lgs-karekoklu-ifadeler-tam-kareden'),('Veri Analizi','lgs-veri-analizi-sutun-cizgi-ve-daire'),('Olasılık','lgs-olasilik-olasi-durumlari-say'),('Cebirsel İfadeler ve Özdeşlikler','lgs-cebirsel-ifadeler-ozdeslikler-ve'),('Doğrusal Denklemler','lgs-dogrusal-denklemler-denklemden'),('Eşitsizlikler','lgs-esitsizlikler-isaretin-yonu-ne'),('Üçgenler','lgs-ucgenler-ucgen-esitsizliginden'),('Eşlik ve Benzerlik','lgs-eslik-ve-benzerlik-karsilikli'),('Dönüşüm Geometrisi','lgs-donusum-geometrisi-oteleme-ve'),('Geometrik Cisimler','lgs-geometrik-cisimler-acinimdan')]
k=lambda a,b:f'<span class="k"><i>{a}</i><i>{b}</i></span>'; u=lambda a,b:f'{a}<sup>{b}</sup>'
Q=[]
def q(kon,bol,soru,dog,yan,yer,coz,sek=''):
    s=list(yan); s.insert('ABCD'.index(yer),dog); assert len(set(s))==4,soru; Q.append(dict(k=kon,b=bol,s=soru,o=s,d='ABCD'.index(yer),c=coz,f=sek))
sv=lambda w,h,ic:f'<svg viewBox="0 0 {w} {h}" style="max-width:{w}px" role="img" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">{ic}</svg>'
t=lambda x,y,z,a='middle':f'<text x="{x}" y="{y}" text-anchor="{a}">{z}</text>'
assert 2**2*3**2*5==180
q(0,'Asal çarpanlara ayırma','180 sayısının asal çarpanlarına ayrılmış biçimi aşağıdakilerden hangisidir?','2² · 3² · 5',['2² · 9 · 5','2² · 3 · 5²','2 · 3² · 5'],'B','180 = 4 · 9 · 5 = 2² · 3² · 5. 9 asal olmadığı için olduğu gibi bırakılmaz.')
assert 48//math.gcd(48,60)+60//math.gcd(48,60)==9
q(0,'EBOB ve EKOK','48 cm ve 60 cm uzunluğundaki iki tahta, hiç artmayacak biçimde eşit ve en uzun parçalara ayrılacaktır. Toplam kaç parça elde edilir?','9',['12','18','20'],'A','EBOB(48, 60) = 12. 48 ÷ 12 = 4 ve 60 ÷ 12 = 5; toplam 9 parça.')
assert F(1,8)+F(1,4)==F(3,8)
q(1,'Negatif üs',f'{u(2,"−3")} + {u(4,"−1")} işleminin sonucu kaçtır?',k(3,8),['−10',k(1,12),'12'],'D',f'{u(2,"−3")} = {k(1,8)} ve {u(4,"−1")} = {k(1,4)}. Toplam {k(3,8)}. Eksi üs sayıyı eksi yapmaz, ters çevirir.')
q(1,'Bilimsel gösterim','0,00047 sayısının bilimsel gösterimi aşağıdakilerden hangisidir?',f'4,7 · {u(10,"−4")}',[f'47 · {u(10,"−5")}',f'4,7 · {u(10,"4")}',f'4,7 · {u(10,"−3")}'],'C','Baştaki sayı 1 ile 10 arasında olmalı: 4,7. Virgül 4 basamak sağa kaydığı için üs −4 olur.')
assert abs(75**.5-12**.5-3*3**.5)<1e-9
q(2,'a√b biçimi ve işlemler','√75 − √12 işleminin sonucu kaçtır?','3√3',['√63','7√3','3√5'],'A','√75 = 5√3 ve √12 = 2√3. Fark 3√3. Köklerin içi çıkarılmaz.')
q(2,'Yaklaşık değer','√40 sayısı hangi iki ardışık doğal sayı arasındadır?','6 ile 7',['5 ile 6','7 ile 8','20 ile 21'],'B','36 &lt; 40 &lt; 49 olduğundan √40, 6 ile 7 arasındadır.')
assert 360*10/36==100
q(3,'Daire grafiği','36 kişilik bir sınıfta 10 öğrenci yüzme kursunu seçmiştir. Seçimler daire grafiğiyle gösterilirse yüzmeye ait dilimin merkez açısı kaç derecedir?','100°',['10°','36°','90°'],'D','Her öğrenciye 360° ÷ 36 = 10° düşer. 10 öğrenci için 100°.')
q(4,'Olmama olasılığı','Bir torbada renkleri dışında özdeş 4 kırmızı, 5 mavi ve 3 sarı top vardır. Rastgele çekilen bir topun mavi <strong>olmama</strong> olasılığı kaçtır?',k(7,12),[k(5,12),k(5,7),k(2,3)],'C','12 topun 4 + 3 = 7’si mavi değildir. Renk sayısına değil top sayısına bakılır.')
q(5,'Özdeşlikler','(x − 3)² ifadesinin açılımı aşağıdakilerden hangisidir?','x² − 6x + 9',['x² − 9','x² + 9','x² − 6x − 9'],'D','(a − b)² = a² − 2ab + b². Ortadaki −6x unutulmaz, son terim artıdır.')
q(5,'Çarpanlara ayırma','4x² − 25 ifadesinin çarpanlarına ayrılmış biçimi aşağıdakilerden hangisidir?','(2x − 5)(2x + 5)',['(2x − 5)²','(4x − 5)(x + 5)','(4x − 25)(x + 1)'],'A','İki kare farkıdır: (2x)² − 5² = (2x − 5)(2x + 5).')
assert F(3-1,2)+F(3,3)==2
q(6,'Denklem çözme',f'{k("x − 1",2)} + {k("x",3)} = 2 denkleminin çözümü kaçtır?','3',['1',k(9,5),k(13,5)],'B','İki taraf 6 ile çarpılır: 3(x − 1) + 2x = 12, 5x = 15, x = 3.')
g=''.join(f'<path d="M{30+i*32} 14V142" stroke-width="1" opacity=".25"/>' for i in range(6))+''.join(f'<path d="M14 {126-i*32}H206" stroke-width="1" opacity=".25"/>' for i in range(4))
q(6,'Eğim','Şekildeki doğrunun eğimi kaçtır?','−'+k(1,2),['−2',k(1,2),'2'],'A','Soldan sağa 4 birim gidince 2 birim iniyor. Eğim = −2 ÷ 4 = −½. Aşağı inen doğrunun eğimi eksidir.',sv(220,156,g+'<path d="M30 8V148M10 126H212" stroke-width="1.6"/><path d="M14 54L190 142" class="v" stroke-width="3"/><circle cx="30" cy="62" r="4" class="n"/><circle cx="158" cy="126" r="4" class="n"/>'+t(19,84,'2')+t(150,146,'4')+t(210,118,'x')+t(42,16,'y')+t(20,140,'O')))
q(7,'Eksi sayıya bölme','−2x + 3 &gt; 11 eşitsizliğinin çözümü aşağıdakilerden hangisidir?','x &lt; −4',['x &gt; −4','x &lt; 4','x &lt; −7'],'C','−2x &gt; 8. İki taraf −2’ye bölünürken eşitsizlik yön değiştirir: x &lt; −4.')
assert len([c for c in range(1,30) if 3<c<13])==9
q(8,'Üçgen eşitsizliği','İki kenarının uzunluğu 5 cm ve 8 cm olan üçgenin üçüncü kenarı, cm cinsinden kaç farklı tam sayı olabilir?','9',['8','10','11'],'B','Üçüncü kenar 8 − 5 = 3’ten büyük, 8 + 5 = 13’ten küçüktür: 4, 5, …, 12. Toplam 9 değer.')
q(8,'Pisagor bağıntısı','10 m uzunluğundaki merdivenin alt ucu duvardan 6 m uzaktadır. Merdivenin üst ucu yerden kaç metre yüksektedir?','8',['4','√136','16'],'A','h² + 6² = 10² → h² = 64 → h = 8. Merdiven en uzun kenardır (hipotenüs).',sv(210,150,'<path d="M150 10V128M14 128H190"/><path d="M54 128L150 24" class="v" stroke-width="4"/><path d="M138 128V116H150" stroke-width="1.6"/>'+t(102,146,'6 m')+t(84,72,'10 m','end')+t(162,80,'?','start')))
q(9,'Benzerlik oranı','Şekilde ABC ve DEF üçgenleri benzerdir. (A ile D, B ile E, C ile F eşleşir.) EF kenarı kaç cm’dir?','6',['5','7',k(27,2)],'D','Oran 4 ÷ 6 = 2 ÷ 3. EF = 9 · 2 ÷ 3 = 6. Kenarlardan aynı sayı çıkarılmaz, aynı sayıyla çarpılır.',sv(300,150,'<path d="M44 24L20 120H164Z"/><path d="M212 56L196 120H292Z"/>'+t(44,17,'A')+t(12,136,'B')+t(170,136,'C')+t(212,49,'D')+t(190,136,'E')+t(294,136,'F')+t(24,74,'6','end')+t(92,138,'9')+t(196,90,'4','end')+t(244,138,'?')))
q(9,'Karşılıklı elemanlar','ABC ve DEF üçgenleri eştir (ABC ≅ DEF). Buna göre aşağıdakilerden hangisi kesinlikle doğrudur?','AC = DF',['AB = EF','BC = DE','A açısı = E açısı'],'C','Eşlikte harf sırası önemlidir: A–D, B–E, C–F. Bu yüzden AC ile DF eşittir.')
q(10,'Öteleme ve yansıma','A(−3, 2) noktası 4 birim sağa ve 5 birim aşağı öteleniyor, sonra x eksenine göre yansıtılıyor. Son noktanın koordinatları nedir?','(1, 3)',['(1, −3)','(−1, −3)','(−7, 3)'],'D','Öteleme: (−3 + 4, 2 − 5) = (1, −3). x eksenine göre yansımada yalnız y’nin işareti değişir: (1, 3).')
assert 3*9*5==135
q(11,'Silindirin hacmi','Taban yarıçapı 3 cm, yüksekliği 5 cm olan dik silindirin hacmi kaç cm³’tür? (π = 3 al.)','135',['45','90','144'],'C','Hacim = π · r² · h = 3 · 9 · 5 = 135.')
q(11,'Dik piramit','Tabanı altıgen olan dik piramidin kaç ayrıtı vardır?','12',['6','7','18'],'B','Tabanda 6, tepeye çıkan 6 ayrıt vardır: toplam 12.')
from collections import Counter
print(len(Q),Counter(x['d'] for x in Q),Counter(x['k'] for x in Q)); assert len(Q)==20 and sum(x['k']<6 for x in Q)==10
TPL='''<script>document.documentElement.classList.add('mf-oo');</script>
<p>Kısa sorularla hangi LGS konularında eksiğin olduğunu gör. Bitince sana önce hangi konuya çalışman gerektiği söylenir.</p>
<style>
.mf-et{font-size:17px;line-height:1.5;color:var(--metin)}
.mf-et button,.mf-et a.d{font:inherit;cursor:pointer;color:inherit}
.mf-et .sec button{display:block;width:100%;text-align:left;margin:0 0 10px;padding:14px 16px;min-height:56px;border:1.5px solid var(--kenar);border-radius:14px;background:var(--kart)}
.mf-et .sec b{display:block;color:var(--baslik)}
.mf-et .sec small{color:var(--metin2);font-size:15px}
.mf-et .ust{display:flex;justify-content:space-between;align-items:center;color:var(--metin2);font-size:15px;margin:0 0 8px}
.mf-et .cz{height:6px;border-radius:9px;background:var(--kenar);overflow:hidden;margin:0 0 18px}
.mf-et .cz i{display:block;height:100%;background:var(--link);border-radius:9px;transition:width .2s}
.mf-et .s{font-size:18px;font-weight:600;color:var(--baslik);margin:0 0 14px}
#mfEt button,#mfEt button:hover,#mfEt button:focus,#mfEt button:active{background:var(--kart)!important;color:var(--metin)!important}
#mfEt .y{background:none!important}
#mfEt .y,#mfEt .y:hover,#mfEt .y:focus{color:var(--metin2)!important}
#mfEt .duz,#mfEt .duz:hover,#mfEt .duz:focus{background:none!important;color:var(--link)!important}
.mf-et .s:focus{outline:none}
.mf-et svg{display:block;width:100%;height:auto;margin:0 auto 16px;color:var(--metin)}
.mf-et svg text{font-size:15px;font-weight:600;fill:currentColor;stroke:none}
.mf-et svg .v{stroke:var(--link)}
.mf-et svg .n{fill:var(--link);stroke:none}
.mf-et .o button{display:flex;align-items:center;gap:12px;width:100%;text-align:left;min-height:52px;margin:0 0 10px;padding:8px 14px;border:1.5px solid var(--kenar);border-radius:14px;background:var(--kart)}
.mf-et .o button>b{flex:none;color:var(--metin2)}
.mf-et .o button.x{border-color:var(--link);box-shadow:inset 0 0 0 1px var(--link)}
.mf-et .o button.x>b{color:var(--link)}
.mf-et .o .y{justify-content:center;border-style:dashed;color:var(--metin2);background:none}
.mf-et .k{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.2;font-size:.9em;margin:0 2px}
.mf-et .k i{font-style:normal;padding:1px 4px}
.mf-et .k i+i{border-top:1.5px solid currentColor}
.mf-et sup{font-size:.7em;line-height:0}
.mf-et .duz{border:0;background:none;padding:10px 0;color:var(--link)!important;font-weight:600}
.mf-et h2{margin:26px 0 6px}
.mf-et .kn{padding:12px 0;border-bottom:1px solid var(--kenar)}
.mf-et .kn a{font-weight:700}
.mf-et .kn span.b{display:block;color:var(--metin2);font-size:15.5px}
.mf-et details{border-bottom:1px solid var(--kenar);padding:12px 0}
.mf-et summary{cursor:pointer;font-weight:600}
.mf-et details p{margin:10px 0 0}
.mf-et details .s{font-size:16.5px;margin:12px 0}
</style>
<div class="mf-et" id="mfEt"></div>
<noscript>Bu test için tarayıcında JavaScript açık olmalı.</noscript>
<h2>Sonuç ne kadar kesin?</h2>
<p>Kesin değil. Her konudan yalnız 1–2 soru var; bir soruyu şansla yapabilir ya da dikkatsizlikle kaçırabilirsin. Sonucu nereden başlayacağını gösteren bir ipucu say, asıl kararı konunun 20 soruluk testiyle ver.</p>
<script>
(function(){
var K=@K@,Q=@Q@,E=document.getElementById("mfEt"),A="mf-lgs-eksik",L=[],C={},I=0,M="";
function kay(){try{localStorage.setItem(A,JSON.stringify({m:M,c:C,i:I}))}catch(e){}}
function sil(){try{localStorage.removeItem(A)}catch(e){}}
function sec(m){M=m;L=[];Q.forEach(function(q,i){if(m==="t"||q.k<6)L.push(i)})}
function yukari(){var y=E.getBoundingClientRect().top;if(y<0)window.scrollBy(0,y-90)}
function bas(){E.innerHTML='<div class="sec"><p class="s">Okulda nereye kadar geldin?</p><button type="button" data-m="b"><b>1. dönem konuları</b><small>10 soru · yaklaşık 10 dakika</small></button><button type="button" data-m="t"><b>Bütün konular</b><small>20 soru · yaklaşık 20 dakika</small></button></div>'}
function soru(){var q=Q[L[I]],c=C[L[I]],h='<div class="ust"><span>Soru '+(I+1)+' / '+L.length+'</span></div><div class="cz"><i style="width:'+(I/L.length*100)+'%"></i></div><p class="s">'+q.s+'</p>'+q.f+'<div class="o">';
q.o.forEach(function(o,i){h+='<button type="button" data-c="'+i+'"'+(c===i?' class="x" aria-pressed="true"':'')+'><b>'+"ABCD"[i]+'</b><span>'+o+'</span></button>'});
h+='<button type="button" data-c="-1" class="y'+(c===-1?' x':'')+'">Bilmiyorum</button></div>';if(I)h+='<button type="button" class="duz" data-g="1">← Önceki soru</button>';E.innerHTML=h;yukari()}
function sonuc(){var T={},d=0,Y=[],P=[[],[],[]];
L.forEach(function(n){var q=Q[n],t=T[q.k]||(T[q.k]={n:0,d:0,b:[]});t.n++;if(C[n]===q.d){t.d++;d++}else{t.b.push(q.b);Y.push(n)}});
Object.keys(T).forEach(function(i){var t=T[i];P[t.d===t.n?2:t.d?1:0].push(+i)});
function kn(i){return '<div class="kn"><a href="'+K[i][1]+'">'+K[i][0]+'</a>'+(T[i].b.length?'<span class="b">Takıldığın yer: '+T[i].b.join(", ").toLocaleLowerCase("tr").replace("ebob","EBOB").replace("ekok","EKOK").replace("pisagor","Pisagor")+'</span>':'')+'</div>'}
var h='<p class="s" tabindex="-1" id="mfSon">'+L.length+' sorudan '+d+' doğru yaptın.</p>';
if(P[0].length)h+='<h2>Önce bunlara çalış</h2><p>Sırayla git. Konuya dokun, özeti oku, sonra 20 soruluk testi çöz.</p>'+P[0].map(kn).join("");
if(P[1].length)h+='<h2>'+(P[0].length?'Sonra':'Önce')+' bunları tekrar et</h2><p>Temelin var, bir yerinde takıldın.</p>'+P[1].map(kn).join("");
if(P[2].length)h+='<h2>Bunlarda eksik görünmüyor</h2><p>'+P[2].map(function(i){return K[i][0]}).join(", ")+'.</p>';
if(!Y.length)h+='<p>Hepsi doğru. Sıradaki adımın <a href="/p/lgs-denemeleri.html">LGS denemeleri</a>.</p>';
else{h+='<h2>Yapamadığın sorular</h2>'+Y.map(function(n){var q=Q[n],c=C[n];return '<details><summary>Soru '+(L.indexOf(n)+1)+': '+q.b+'</summary><p class="s">'+q.s+'</p>'+q.f+'<p>Senin cevabın: '+(c>=0?q.o[c]:'boş')+'<br>Doğru cevap: <strong>'+q.o[q.d]+'</strong></p><p>'+q.c+'</p></details>'}).join("")}
h+='<p><button type="button" class="duz" data-y="1">Testi yeniden çöz</button></p>';E.innerHTML=h;yukari();document.getElementById("mfSon").focus({preventScroll:true})}
E.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var v=b.dataset;
if(v.m){sec(v.m);C={};I=0;kay();soru()}
else if(v.g){I--;kay();soru()}
else if(v.y){sil();C={};I=0;bas();yukari()}
else if(v.c!==undefined){C[L[I]]=+v.c;I++;kay();I<L.length?soru():sonuc()}});
try{var z=JSON.parse(localStorage.getItem(A));if(z&&z.m&&z.i>0){sec(z.m);C=z.c;I=z.i;I<L.length?soru():sonuc()}else bas()}catch(e){L=[];C={};I=0;bas()}
})();
</script>
'''
js=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
s=TPL.replace('@K@',js([[a,W+b+'.html'] for a,b in KON])).replace('@Q@',js(Q)); open('lgs-eksik-testi.html','w',encoding='utf-8').write(s); print(len(s))

V=json.load(open('/tmp/v.json')) if __import__('os').path.exists('/tmp/v.json') else {}
g=lambda d:''.join(f'{a}:{b};' for a,b in d.items())
open('lgs-eksik-bulma-testi-deneme.html','w',encoding='utf-8').write('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>LGS Matematik Eksik Bulma Testi (taslak)</title><style>:root{'+g(V)+'}body{margin:0;background:var(--kart);color:var(--metin);font:17px/1.6 Roboto,system-ui,sans-serif}main{max-width:640px;margin:0 auto;padding:20px 18px 40px}h1{font-size:27px;line-height:1.25;color:var(--baslik);margin:0 0 14px}h2{font-size:22px;color:var(--baslik)}a{color:var(--link)}</style></head><body><main><h1>LGS Matematik Eksik Bulma Testi</h1>'+s.replace('href="/p/','href="https://www.mustafaktoriyel.com/p/')+'</main></body></html>')
