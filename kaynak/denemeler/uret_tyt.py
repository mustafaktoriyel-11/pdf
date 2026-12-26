"""TYT denemeleri. Kitapçık: tyt/ klasörünü /home/claude/deneme olarak kopyala, python3 n1.py (n2, n3) -> PDF ve d<n>/q.json.
Sonra: python3 kaynak/denemeler/uret_tyt.py -> JSON, dosya/tyt, kapak, liste.json, blogger/yazilar ve blogger/sayfalar/tyt-matematik-denemeleri.html"""
import json,os,re,sys,collections,subprocess,fitz
from PIL import Image
K=os.path.dirname(os.path.abspath(__file__)); KOK=os.path.dirname(os.path.dirname(K)); D='/home/claude/deneme'; GUN='2026-12-26'
S='https://www.mustafaktoriyel.com'; YOL='/2026/12/tyt-matematik-denemesi-%d.html'; HEP='/p/tyt-matematik-denemeleri.html'; NN=(1,2,3)
KY={'Rasyonel Sayılar':'tyt-rasyonel-sayilar','Üslü Sayılar':'tyt-uslu-ifadeler','Köklü Sayılar':'tyt-koklu-ifadeler','Temel Kavramlar':'tyt-temel-kavramlar-1','Gerçel Sayılar':('Basit Eşitsizlikler','tyt-basit-esitsizlikler'),'Basamak Kavramı':('Sayı Basamakları','tyt-sayi-basamaklari'),'Bölünebilme':('Bölme ve Bölünebilme','tyt-bolme-ve-bolunebilme'),'EBOB – EKOK':'tyt-ebob-ekok','Mutlak Değer':'tyt-mutlak-deger','Basit Eşitsizlikler':'tyt-basit-esitsizlikler','Çarpanlara Ayırma':'tyt-carpanlara-ayirma','Denklem Çözme':'tyt-denklem-cozme','Kümeler':'tyt-kumeler','Mantık':'tyt-mantik','Fonksiyonlar':'tyt-fonksiyonlar-1','Veri Analizi':('Veri ve İstatistik','tyt-veri-ve-istatistik'),
'Sayı Problemleri':('Sayı ve Kesir Problemleri','tyt-sayi-ve-kesir-problemleri'),'Kesir Problemleri':('Sayı ve Kesir Problemleri','tyt-sayi-ve-kesir-problemleri'),'Yaş Problemleri':'tyt-yas-problemleri','Oran – Orantı':'tyt-oran-oranti','Yüzde Problemleri':('Yüzde, Kâr ve Zarar','tyt-yuzde-kar-ve-zarar-problemleri'),'Kâr – Zarar Problemleri':('Yüzde, Kâr ve Zarar','tyt-yuzde-kar-ve-zarar-problemleri'),'Karışım Problemleri':'tyt-karisim-problemleri','Hız Problemleri':'tyt-hiz-ve-hareket-problemleri','İşçi – Havuz Problemleri':'tyt-isci-ve-havuz-problemleri','Grafik Problemleri':'tyt-grafik-problemleri','Tablo Yorumlama':('Grafik Problemleri','tyt-grafik-problemleri'),'Örüntüler':('Rutin Olmayan Problemler','tyt-rutin-olmayan-problemler'),'Rutin Olmayan Problemler':'tyt-rutin-olmayan-problemler','Sayma':('Permütasyon ve Kombinasyon','tyt-permutasyon'),'Olasılık':'tyt-olasilik',
'Doğruda Açılar':'tyt-dogruda-acilar','Üçgende Açılar':'tyt-ucgende-acilar','Dik Üçgen':('Dik Üçgen ve Pisagor','tyt-dik-ucgen-ve-pisagor'),'Üçgende Alan':'tyt-ucgende-alan','Çokgende Alan':('Dörtgenler','tyt-dortgenler'),'Üçgende Benzerlik':'tyt-ucgende-benzerlik','Çokgenler':'tyt-cokgenler','Dörtgenler':'tyt-dortgenler','Analitik Geometri':'ayt-analitik-geometri','Çember':('Çember ve Daire','tyt-cember-ve-daire'),'Katı Cisimler':'tyt-kati-cisimler'}
L_=json.load(open(KOK+'/liste.json',encoding='utf-8')); P=L_['pdfler']
Y={p['id'][:-len('-konu-ozeti')]:p['yazi'] for p in P if p['id'].endswith('-konu-ozeti') and p.get('yazi')}
adres=lambda k:S+Y[k]
sab=open(K+'/sablon.html',encoding='utf-8').read()
for n in NN:
    i=f'tyt-matematik-deneme-{n}'; ad=f'TYT Matematik Denemesi {n}'; L=[]
    for no,q in enumerate(json.load(open(f'{D}/d{n}/q.json',encoding='utf-8')),1):
        v=KY[q['konu']]; konu,ky=(q['konu'],v) if isinstance(v,str) else v
        L.append(dict(no=no,konu=konu,konu_yazi=ky,cevap=q['h'],cozum=q['sol']))
    A=''.join(q['cevap'] for q in L); assert len(L)==40
    d=fitz.open(f'{D}/{ad}.pdf'); d.set_metadata({'title':f'{ad} – mustafaktoriyel.com','author':'Mustafa Gökdemir'}); os.makedirs(KOK+'/dosya/tyt',exist_ok=True)
    f=f'dosya/tyt/{i}.pdf'; kp=f'kapak/{i}.webp'; d.save(f'{KOK}/{f}',garbage=4,deflate=True); say=d.page_count
    subprocess.run(['pdftoppm','-f','1','-l','1','-r','60','-png','-singlefile',f'{KOK}/{f}',f'/tmp/{i}'],check=True); Image.open(f'/tmp/{i}.png').convert('RGB').save(f'{KOK}/{kp}',quality=80)
    json.dump(dict(id=i,baslik=ad,sinav='TYT',ders='Matematik',pdf=i+'.pdf',sayfa=say,soru_sayisi=40,cevap_anahtari=A,sorular=L),open(f'{K}/{i}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    k=collections.OrderedDict()
    for q in L: k.setdefault(q['konu'],[adres(q['konu_yazi']),0])[1]+=1
    k=sorted(k.items(),key=lambda x:-x[1][1])
    p=next((x for x in P if x['id']==i),None)
    if not p: p={}; P.append(p)
    p.update(sayfa=say,boyut_kb=os.path.getsize(f'{KOK}/{f}')//1024,sinav='TYT',ders='Matematik',unite=f'Deneme {n}',tur='Deneme',baslik=ad,bolumler=[a for a,_ in k[:6]],id=i,soru=40,sure_dk=60,dosya=f,kapak=kp,eklenme=p.get('eklenme',GUN),yazi=YOL%n,guncelleme=GUN)
    kon='<ul class="mfd-k">'+''.join(f'<li><a href="{u}">{a} <b>{s}</b></a></li>' for a,(u,s) in k)+'</ul>'
    coz=''.join(f'<details class="mfd-a"><summary>{a+1}–{a+10}. soruların çözümleri</summary>\n'+''.join(f'<div class="mfd-c" id="cozum-{q["no"]}" data-k="{q["konu"]}"><h4>{q["no"]}. soru: {q["cevap"]} · <a href="{adres(q["konu_yazi"])}">{q["konu"]}</a></h4><div>{q["cozum"]}</div></div>\n' for q in L[a:a+10])+'</details>\n' for a in range(0,40,10))
    b=sab
    for a,v in (('AD',i),('ANAHTAR',A),('KONULAR',kon),('CEVAPLAR',''.join(f'<li><small>{j+1}</small><b>{c}</b></li>' for j,c in enumerate(A))),('COZUMLER',coz),('MAT','')): b=b.replace(f'@@{a}@@',v)
    dig=' ve '.join(f'<a href="{S}{YOL%m}">Deneme {m}</a>' for m in NN if m!=n)
    o=f'''<p>TYT Matematik Denemesi {n}: 30 matematik ve 10 geometri sorusundan oluşan ücretsiz PDF deneme. Kâğıtta ya da ekranda çöz, cevaplarını aşağıdaki optik forma işaretle; netin ve eksik konuların çıksın. 40 sorunun kısa çözümü de bu sayfada.</p>
<div class="mf-pdf" data-pdf="{i}"></div>
<h2>Nasıl çözmelisin?</h2>
<ul class="mfd-n">
<li>60 dakika tut. TYT’de 120 soruya 165 dakika veriliyor; matematiğe ayırdığın süreyi kendi hızına göre ayarlayabilirsin.</li>
<li>Takıldığın soruyu boş bırakıp geç, tur sonunda dön.</li>
<li>Emin olmadığın soruyu rastgele işaretleme: 4 yanlış 1 doğruyu götürür.</li>
</ul>
{b}
<h2>Sırada ne var?</h2>
<p>Netini aldıysan <a href="{S}/p/yks-puan-hesaplama.html">YKS puan hesaplama</a> sayfasında puanını gör. Diğer denemeler: {dig}. Hepsi <a href="{S}{HEP}">TYT Matematik Denemeleri</a> sayfasında.</p>
'''
    assert '@@' not in o; open(f'{KOK}/blogger/yazilar/tyt-matematik-denemesi-{n}.html','w',encoding='utf-8').write(o); print(i,say,'sayfa',p['boyut_kb'],'KB',len(k),'konu',p['bolumler'])
json.dump(L_,open(KOK+'/liste.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); open(KOK+'/liste.json','a').write('\n')
a=open(KOK+'/blogger/sayfalar/ayt-matematik-denemeleri.html',encoding='utf-8').read()
t=a.split('<h2>TYT denemeleri</h2>')[0]+a.split('<!-- /tyt -->\n')[1] if '<!-- /tyt -->' in a else a
y=t.replace('Ücretsiz AYT matematik','Ücretsiz TYT matematik').replace('/ayt-matematik-denemesi-','/tyt-matematik-denemesi-').replace('AYT Matematik Denemesi','TYT Matematik Denemesi').replace('her biri 40 soru, matematik ve geometri birlikte','her birinde 30 matematik ve 10 geometri sorusu')
y=y.replace('<h2>Deneme nasıl',f'<h2>AYT denemeleri</h2>\n<div class="mf-s9-y">\n<a class="mf-s9-k" href="{S}/p/ayt-matematik-denemeleri.html"><b>AYT Matematik Denemeleri</b><span>3 deneme</span><u>PDF, optik form ve çözümler</u></a>\n</div>\n<h2>Deneme nasıl')
open(KOK+'/blogger/sayfalar/tyt-matematik-denemeleri.html','w',encoding='utf-8').write(y)
a=t.replace('<h2>Deneme nasıl',f'<h2>TYT denemeleri</h2>\n<div class="mf-s9-y">\n<a class="mf-s9-k" href="{S}{HEP}"><b>TYT Matematik Denemeleri</b><span>3 deneme</span><u>PDF, optik form ve çözümler</u></a>\n</div>\n<!-- /tyt -->\n<h2>Deneme nasıl')
open(KOK+'/blogger/sayfalar/ayt-matematik-denemeleri.html','w',encoding='utf-8').write(a)
