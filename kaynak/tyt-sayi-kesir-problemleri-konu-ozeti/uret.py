"""TYT Sayı ve Kesir Problemleri konu özeti (yeşil tema, örnek 1. sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__))
PID='tyt-sayi-kesir-problemleri-konu-ozeti'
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
ust_yazi=f"<span style='color:{KOYU}'>TYT Matematik • Sayı ve Kesir Problemleri</span>"
H=(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="{ust_yazi}">'
   f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/"><link rel="stylesheet" href="../sablon.css">'
   f'<title>Sayı ve Kesir Problemleri – Konu Özeti</title><style>{CSS}</style></head><body>'
   '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Matematik<br>Sayı ve Kesir Problemleri</h1>'
   '<div class="alt">Konu Özeti&nbsp;• Denklem kurma&nbsp;• Kesir problemleri&nbsp;• Sık hatalar</div></div></div>'
   '<div class="serit"><b>Önce neyin sorulduğunu bul, ona göre x seç.</b> Bulduğun sonucu soru cümlesinde dene.</div>'
   '<div class="bolum">SAYI VE KESİR PROBLEMLERİ <span class="t">(TYT Matematik)</span></div>'
   f'{B1}{B2}</body></html>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
