"""9. Sınıf 1. Dönem 2. Yazılı konu özeti: sayfa başına bir konu, tahta çözümü, her sayfada Sıra sende.
Şekiller sekiller.py'den gelir. Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os
D0=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D0,'sekiller.py'),encoding='utf-8').read())
from fractions import Fraction as Q

def tahta(baslik,*sat,sek=''):
    ic=''.join(f'<div class="is">{a}</div><div class="ac">{b}</div>' for a,b in sat)
    return f'<div class="tahta"><b class="tb">{baslik}</b>{sek}<div class="tg">{ic}</div></div>'
def sira(*sc,sek='',sekiller=('','','')):
    assert len(sc)==3
    s=''.join(f'<div class="sr"><div class="so"><b>{i}.</b> {q}<span class="cev">Cevap: {c}</span></div><div class="ab">'
              +(f'<div class="ss">{f}</div>' if f else '')+'<div class="alan"></div></div></div>' for i,((q,c),f) in enumerate(zip(sc,sekiller),1))
    return f'<div class="sira"><b class="sb">Sıra sende</b>{sek}<div class="sl">{s}</div></div>'
def sayfa_(no,ad,kural,sekil,t1,t2,neden,hata_,s):
    sk=f'<div class="sekil">{sekil}</div>' if sekil else ''
    return (f'<section class="pg{" ilk" if no==1 else ""}"><div class="bas">{no}. {ad}</div><div class="govde"><div class="kural">{kural}</div>{sk}'
            f'<div class="iki">{t1}{t2}</div><div class="neden"><b>Neden?</b> {neden}</div><div class="hat"><b>Sık hata:</b> {hata_}</div>{s}</div></section>')
def ucgen(a,b,c,ea,eb,ec,u=130):
    "kenar uzunlukları a=BC, b=CA, c=AB; etiketler"
    T=tri(c,b,a,u/max(a,b,c),0,0);A,B,C=T;G=mer(T)
    return kutuk(T,cok(T,'none',K,2.4)+kose(T,'ABC')+kenar(A,B,G,ec,K,11,13)+kenar(A,C,G,eb,K,11,13)+kenar(B,C,G,ea,XR,12,14),24,24,20,22)
exec(open(os.path.join(D0,'../yazili-akis/olcu.py'),encoding='utf-8').read())
def acili(A_,B_,eA,eB,eC,u=118):
    return sekil_(aciT(A_,B_,180-A_-B_,u),'ABC',acilar=[(0,eA),(1,eB),(2,eC)],dolgu='none')
def disaci(A_,B_,eA,eB,eD,ikiz=False):
    "ABC üçgeni, [BC'nin C ötesinde D; C'deki dış açı"
    T=aciT(A_,B_,180-A_-B_,112);A,B,C=T;D=(C[0]+58,C[1]);assert abs(derece(C,A,D)-(A_+B_))<1e-6
    return sekil_(T,'AB',acilar=[(0,eA,XR),(1,eB,YR)],dolgu='none',ek=ln(C,D,K,2,'5 3'),esitler=[(0,1,1,.72),(0,2,1,.72)] if ikiz else (),
                  parca=[aci(C,A,D,eD,CV,14),(et(C[0],C[1]+12,'C',K,13),(C[0],C[1]+12,10,11)),(et(D[0]+9,D[1],'D',K,13),(D[0]+9,D[1],10,11))])
P=[]
# 1
assert [v for v in range(-20,21) if -3<=v<4]==list(range(-3,4))
P.append(sayfa_(1,'Aralıklar','Köşeli parantez [ ] uç dâhil (dolu nokta), yay ( ) uç hariç (boş nokta).',f1,
 tahta('A = [−1, 4), B = (2, 9]',('A ∩ B','ikisinde de olan'),('= (2, 4)','2 ve 4 dışarıda')),
 tahta('aynı A ve B',('A ∪ B','en az birinde olan'),('= [−1, 9]','iki uç da dâhil')),
 'Kesişimde bir ucun dâhil olması için o sayı iki aralıkta da bulunmalı.','4 ∈ [−1, 4) yanlış; yay olan uç aralığa girmez.',
 sira(('A = [−2, 3), B = (0, 5] ise A ∩ B = ?','(0, 3)'),('Aynı A ve B için A ∪ B = ?','[−2, 5]'),('[−3, 4) aralığında kaç tam sayı var?','7'))))
# 2
assert len([v for v in range(-20,21) if -3.5<v<2])==5 and Q(1,3)<Q(5,12)<Q(1,2)
P.append(sayfa_(2,'Sayı Kümeleri','ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ',f2,
 tahta('−2,7 < x < 3,1, x tam sayı',('−2, −1, 0, 1, 2, 3','soldan sağa say'),('6 tane','')),
 tahta('0,3 ile 0,4 arasında sayı',('(0,3 + 0,4) / 2','ortasını al'),('= 0,35','rasyonel sayı')),
 'ℚ ve ℝ’de iki sayının ortalaması da aynı kümededir; bu yüzden arada hep başka sayı bulunur.','“7 ile 8 arasında sayı yok” yalnız ℤ için doğru; ℚ’da 7,5 var.',
 sira(('−3,5 < x < 2 koşulunu sağlayan kaç tam sayı var?','5'),('−4’ü içeren en küçük küme: ℕ, ℤ, ℚ, ℝ?','ℤ'),(f'{fr(1,3)} ile {fr(1,2)} arasının tam ortası?',fr(5,12)))))
# 3
assert [v for v in range(-30,31) if abs(v-4)<=2]==[2,3,4,5,6]
P.append(sayfa_(3,'Mutlak Değer = Uzaklık','|x − a| ≤ r &nbsp;⇔&nbsp; a − r ≤ x ≤ a + r &nbsp;(x’in a’ya uzaklığı en çok r)',f3,
 tahta('|x − 2| ≤ 6',('−6 ≤ x − 2 ≤ 6','uzaklık en çok 6'),('−4 ≤ x ≤ 8','her yere 2 ekle'),('x ∈ [−4, 8]','')),
 tahta('12 kg’dan sapma en çok 0,5 kg',('|x − 12| ≤ 0,5','uzaklık yaz'),('11,5 ≤ x ≤ 12,5','12’nin iki yanı'),('x ∈ [11,5; 12,5]','')),
 'Mutlak değer yönü değil uzaklığı ölçer; a’nın solu da sağı da sayılır.','|x − 2| ≤ 4 için −4 ≤ x ≤ 4 yanlış; merkez 2’dir: −2 ≤ x ≤ 6.',
 sira(('|x − 3| ≤ 5 çözüm aralığı?','[−2, 8]'),('|x + 1| &lt; 4 çözüm aralığı?','(−5, 3)'),('|x − 4| ≤ 2 kaç tam sayı?','5'))))
# 4
P.append(sayfa_(4,'Doğrusal Fonksiyon',f'f(x) = ax + b &nbsp;•&nbsp; a = {fr("Δy","Δx")} &nbsp;•&nbsp; b: y eksenini kestiği yer',f4,
 tahta('f(1) = 5, f(4) = 14 ise f(x)?',(f'a = {fr("14 − 5","4 − 1")} = 3','eğim'),('5 = 3·1 + b','bir noktayı yaz'),('b = 2',''),('f(x) = 3x + 2','')),
 tahta('f(x) = −2x + 6 sıfırı?',('−2x + 6 = 0','f(x) yerine 0'),('2x = 6',''),('x = 3','x eksenini kestiği yer')),
 'Doğruda x bir artınca y hep aynı miktarda değişir; bu miktar a’dır.','f(x) = −x + 3 artan değildir; a &lt; 0 ise azalandır.',
 sira(('f(x) = 4x − 8 fonksiyonunun sıfırı?','2'),('f(0) = 3, f(2) = 11 ise f(x) = ?','4x + 3'),('f(x) = ax + 5 ve f(3) = −1 ise a = ?','−2'))))
# 5
g=KD(-3.4,5.4,-1,5,24,18)
h=lambda x:2-x if x<=2 else x-2
assert h(-2)==4 and h(0)==2 and h(4)==2 and h(2)==0
o=g.taban()+g.ciz(h,-2,4,K,3,'',(2,))+g.nk(-2,4)+g.nk(4,2)+g.nk(2,0)+g.yaz(-2,0,'−2',XR,0,12,11)+g.yaz(2,0,'2',XR,0,12,11)+g.yaz(4,0,'4',XR,0,12,11)+g.yaz(0,4,'4',YR,10,0,11)+g.yaz(0,2,'2',YR,-9,7,11)+g.kes(-2,0,-2,4)+g.kes(4,0,4,2)+g.kes(-2,4,0,4)+g.kes(0,2,4,2)
sg=g.svg(o)
P.append(sayfa_(5,'Tanım ve Görüntü Kümesi','Grafiği x eksenine düşür: tanım kümesi. y eksenine düşür: görüntü kümesi.',f5,
 tahta('f: [1, 6] → ℝ, f(x) = −x + 5',('f(1) = 4','sol uç'),('f(6) = −1','sağ uç'),('görüntü = [−1, 4]','küçükten büyüğe')),
 tahta('f(x) &gt; 0 nerede?',('sıfırlar: −2 ve 2','eksen kesimi'),('x ∈ (−2, 2)','grafik üstte'),sek=o52),
 'Tanım kümesi girebilen x’leri, görüntü kümesi çıkan y’leri toplar.','Artan olmak pozitif olmak değildir: artan yükselir, pozitif eksenin üstündedir.',
 sira(('Tanım kümesi?','[−2, 4]'),('Görüntü kümesi?','[0, 4]'),('f(0) = ?','2'),sek=f'<div class="sekil">{sg}</div>')))
# 6
assert all(-((x+1))+2==-x+1 for x in range(-9,9))
P.append(sayfa_(6,'Öteleme ve Yansıma','f(x) + k: yukarı &nbsp;•&nbsp; f(x − r): sağa &nbsp;•&nbsp; −f(x): x eksenine göre yansıma',f6,
 tahta('f(x) = x, g(x) = 2·f(x + 1) − 4',('f(x + 1) = x + 1','içine x + 1 yaz'),('2(x + 1) − 4','2 ile çarp, 4 çıkar'),('g(x) = 2x − 2','')),
 tahta('f(x) = x, g(x) = −f(x − 2) − 3',('f(x − 2) = x − 2','2 sağa'),('−(x − 2) − 3','yansıt, 3 indir'),('g(x) = −x − 1','')),
 'f(x − 2), eski değeri 2 birim geç alır; bu yüzden grafik sağa kayar.','f(x − 2) sola değil, sağa ötelemedir.',
 sira(('f(x) = x, g(x) = f(x) + 3 ise g(2) = ?','5'),('f(x) = x grafiği 4 birim sağa ötelenirse g(x) = ?','x − 4'),('f(x) = x, g(x) = −f(x + 1) + 2 ise g(x) = ?','−x + 1'))))
# 7
assert [x for x in range(-30,31) if abs(x-1)==6]==[-5,7]
P.append(sayfa_(7,'Mutlak Değer Fonksiyonu','Grafik V biçimindedir; tepe noktasında mutlak değerin içi 0 olur.',f7,
 tahta('f(x) = |3x − 9| tepe noktası',('3x − 9 = 0','içi sıfır yap'),('x = 3',''),('tepe (3, 0)','')),
 tahta('2|x − 5| + 1 = 9',('|x − 5| = 4','yalnız bırak'),('x − 5 = 4 ya da −4','iki durum'),('x = 9 ya da x = 1','')),
 'Mutlak değerin içi işaret değiştirdiği yerde grafik kırılır.','|x − 5| = 4 denkleminin tek çözümü 9 değildir; 1 de çözümdür.',
 sira(('f(x) = |2x − 8| tepe noktası?','(4, 0)'),('f(x) = |x + 3| − 2 tepe noktası?','(−3, −2)'),('|x − 1| = 6 denkleminin çözümleri?','−5 ve 7'))))
# 8
assert 40+6*10==10+9*10==100 and 50*101>3000+20*101 and not 50*100>3000+20*100
P.append(sayfa_(8,'Doğrusal Problemler','Ücret = sabit + birim ücret · adet. Önce kesişimi bul, sonra hangisi altta bak.',f8,
 tahta('A: 50 + 8x, B: 20 + 11x',('50 + 8x &lt; 20 + 11x','A ucuz olsun'),('30 &lt; 3x',''),('x &gt; 10','en az 11')),
 tahta('gider 5000 + 80x, satış 130x',('130x &gt; 5000 + 80x','kâr için'),('50x &gt; 5000',''),('x &gt; 100','en az 101 ürün')),
 'Kesişimde iki ücret eşittir; bunun bir yanında biri, öbür yanında diğeri ucuzdur.','x &gt; 100 ise en az 100 değil, 101’dir (100’de kâr 0).',
 sira(('40 + 6x ve 10 + 9x hangi x’te eşit olur?','10'),('Bu x değerinde ücret kaç TL?','100'),('Gider 3000 + 20x, gelir 50x. Kâr için en az kaç adet?','101'))))
# 9
assert len([x for x in range(1,40) if 4<x<14])==9
P.append(sayfa_(9,'Üçgende Kenarlar','|b − c| &lt; a &lt; b + c &nbsp;•&nbsp; Büyük açının karşısında büyük kenar bulunur.',ucgen(6,5,4,'a','b','c',190),
 tahta('Kenarlar 4, 11, x (x tam sayı)',('11 − 4 &lt; x &lt; 11 + 4','fark ve toplam'),('7 &lt; x &lt; 15',''),('x = 8, …, 14','7 değer'),sek=o91),
 tahta('A = 80°, B = 40°',('C = 180° − 80° − 40°','üçüncü açı'),('C = 60°',''),('|AC| &lt; |AB| &lt; |BC|','40° &lt; 60° &lt; 80°'),sek=o92),
 'Bir kenar diğer ikisinin toplamına ulaşırsa üçgen düz çizgiye döner; bu yüzden toplamdan kısa olmalı.','3, 4, 7 üçgen oluşturmaz; 3 + 4 = 7 düz çizgi verir.',
 sira(('x tam sayısı kaç farklı değer alır?','9'),('En uzun kenar hangisi?','BC'),('İki kenar 6 ve 10. Tam sayı üçüncü kenarla en küçük çevre?','21'),sekiller=(ucgen(9,7,5,'x','9','5'),acili(70,60,'70°','60°','50°'),ucgen(7,10,6,'x','10','6')))))
# 10
assert 40+65==105 and 120-45==75 and 180-(180-40)//2==110
P.append(sayfa_(10,'Üçgende Açılar','İç açılar toplamı 180° &nbsp;•&nbsp; Dış açı = kendisine komşu olmayan iki iç açının toplamı',f10,
 tahta('dış açı kaç?',('35° + 70°','uzak iki açı'),('= 105°',''),sek=o101),
 tahta('ikizkenar, tepe açısı 100°',('180° − 100° = 80°','kalan iki açı'),('80° / 2 = 40°','eşit açılar'),sek=o102),
 'İç açı hem 180° − (α + β) hem de 180° − dış açıdır; öyleyse dış açı α + β olur.','Dış açı yanındaki iç açıya eşit değildir; ikisinin toplamı 180°’dir.',
 sira(('Dış açı kaç derece?','105°'),('B açısı kaç derece?','75°'),('|AB| = |AC|. Tabandaki dış açı kaç derece?','110°'),sekiller=(disaci(40,65,'40°','65°','?'),disaci(45,75,'45°','?','120°'),disaci(40,70,'40°','','?',True)))))

CSS=CSS_OZET+'''
.pg{height:962px;display:flex;flex-direction:column;break-before:page;border:1px solid var(--kenar);border-radius:12px;overflow:hidden}
.pg.ilk{height:790px;break-before:auto}
.pg>.bas{background:var(--mavi);color:#fff;font-weight:700;font-size:17px;padding:7px 14px;flex:none}
.govde{flex:1;min-height:0;display:flex;flex-direction:column;gap:8px;padding:9px 12px}
.pg .kural{font-size:16px;font-weight:700;color:var(--lacivert);text-align:center;margin:0}
.sekil{display:flex;justify-content:center;align-items:center}.sekil svg{max-width:100%;max-height:170px;height:auto}
.iki{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.tahta{background:#fff;border:1px solid var(--kenar);border-radius:10px;padding:8px 10px}
.tb{display:block;color:var(--lacivert);font-size:13px;margin-bottom:6px}.tahta svg{display:block;margin:0 auto 4px;max-height:105px;width:auto}
.tg{display:grid;grid-template-columns:auto auto;gap:7px 12px;align-items:center;justify-content:start}
.is{font-size:14.5px;font-weight:700;color:#111;white-space:nowrap}.ac{font-size:11.5px;color:var(--mavi)}
.neden,.hat{font-size:12px;text-align:center}.neden b{color:var(--mavi)}.hat b{color:#d02a2a}
.sira{flex:1;display:flex;flex-direction:column;min-height:130px;border-top:2px solid var(--mavi);padding-top:5px}
.sb{color:var(--mavi);font-size:14px}.sl{flex:1;display:flex;flex-direction:column;gap:5px}
.sr{flex:1;display:flex;flex-direction:column}.so{display:flex;gap:6px;font-size:13px;align-items:center}
.cev{margin-left:auto;transform:rotate(180deg);font-size:10.5px;color:#5a628f;white-space:nowrap}
.alan{flex:1;min-height:30px;border:1px dashed var(--kenar);border-radius:8px;margin-top:3px;background:#fff radial-gradient(#c3c8dc 1px,transparent 1.2px) 0 0/18px 18px}
.uclu{display:flex;justify-content:space-around;align-items:flex-end;text-align:center;font-size:13px}.mg b{display:block;margin-top:3px}.sekil .uclu{width:100%}.sekil svg{max-height:165px}.ab{flex:1;display:flex;gap:8px;align-items:stretch}.ab .alan{flex:1}.ss{width:220px;display:flex;align-items:center;justify-content:center}.ss svg{max-width:100%;max-height:96px;height:auto;width:auto}'''
H=('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="9. Sınıf Matematik • Konu Özeti">'
 '<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/9-sinif-matematik-1-donem-2-yazili/"><link rel="stylesheet" href="../sablon.css">'
 f'<title>9. Sınıf Matematik 1. Dönem 2. Yazılı – Konu Özeti</title><style>{CSS}</style></head><body>'
 '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>9. Sınıf Matematik<br>1. Dönem 2. Yazılı – Konu Özeti</h1>'
 '<div class="alt">Aralıklar • Sayı kümeleri • Mutlak değer • Doğrusal fonksiyon • Görüntü kümesi • Dönüşümler • V grafiği • Problemler • Üçgen</div></div></div>'
 +''.join(P)+'</body></html>')
open(os.path.join(D0,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
print('tamam')
