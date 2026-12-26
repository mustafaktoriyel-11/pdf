"""LGS denemeleri. Kitapçık: lgs/ klasörünü /home/claude/deneme olarak kopyala, python3 l1.py ... l5.py -> PDF ve l<n>/q.json.
Sonra: python3 kaynak/denemeler/uret_lgs.py -> JSON, dosya/lgs, kapak, liste.json, blogger/yazilar ve blogger/sayfalar/lgs-denemeleri.html
LGS: 20 soru, 4 şık, 3 yanlış 1 doğruyu götürür; renk turkuaz."""
import json,os,re,sys,collections,subprocess,fitz
from PIL import Image
K=os.path.dirname(os.path.abspath(__file__)); KOK=os.path.dirname(os.path.dirname(K)); D='/home/claude/deneme'; GUN='2026-12-27'
S='https://www.mustafaktoriyel.com'; YOL='/2026/12/lgs-matematik-denemesi-%d.html'; HEP='/p/lgs-denemeleri.html'; NN=(1,2,3,4,5)
L_=json.load(open(KOK+'/liste.json',encoding='utf-8')); P=L_['pdfler'] if isinstance(L_,dict) else L_
KY={p['unite']:S+p['yazi'] for p in P if p['id'].startswith('lgs-') and p['id'].endswith('-konu-ozeti')}
sab=open(K+'/sablon.html',encoding='utf-8').read()
for a,b,c in (("H='ABCDE'","H='ABCD'",1),('dg-y/4)','Math.round((dg-y/3)*100)/100)',1),('repeat(5,','repeat(4,',2),('.mfd .mfd-g{display:grid;grid-template-columns:repeat(4,','.mfd .mfd-g{display:grid;grid-template-columns:repeat(2,',1),('#1E3BD6','#007A91',None),('#1A33BD','#00616F',1),('#E2E8FF','#DDF5F9',1),('--gr:#C9D0EA','--gr:#A9D6DE',1),('mavi numara boş','turkuaz numara boş',1),('--gr:#36417F','--gr:#2C6672',1)):
    assert sab.count(a)==c if c else sab.count(a),(a,sab.count(a)); sab=sab.replace(a,b)
for n in NN:
    i=f'lgs-matematik-deneme-{n}'; ad=f'LGS Matematik Denemesi {n}'
    L=[dict(no=no,konu=q['konu'],cevap=q['h'],cozum=q['sol']) for no,q in enumerate(json.load(open(f'{D}/l{n}/q.json',encoding='utf-8')),1)]
    A=''.join(q['cevap'] for q in L); assert len(L)==20 and set(A)<=set('ABCD')
    d=fitz.open(f'{D}/{ad}.pdf'); t=''.join(d[-1].get_text().split()); assert all(f'{q["no"]}.({q["cevap"]})' in t for q in L),n
    d.set_metadata({'title':f'{ad} – mustafaktoriyel.com','author':'Mustafa Gökdemir'})
    f=f'dosya/lgs/{i}.pdf'; kp=f'kapak/{i}.webp'; d.save(f'{KOK}/{f}',garbage=4,deflate=True); say=d.page_count
    subprocess.run(['pdftoppm','-f','1','-l','1','-r','60','-png','-singlefile',f'{KOK}/{f}',f'/tmp/{i}'],check=True); Image.open(f'/tmp/{i}.png').convert('RGB').save(f'{KOK}/{kp}',quality=80)
    json.dump(dict(id=i,baslik=ad,sinav='LGS',ders='Matematik',pdf=i+'.pdf',sayfa=say,soru_sayisi=20,cevap_anahtari=A,sorular=L),open(f'{K}/{i}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    k=sorted(collections.Counter(q['konu'] for q in L).items(),key=lambda x:-x[1])
    p=next((x for x in P if x['id']==i),None)
    if not p: p={}; P.append(p)
    p.update(sayfa=say,boyut_kb=os.path.getsize(f'{KOK}/{f}')//1024,sinav='LGS',ders='Matematik',unite=f'Deneme {n}',tur='Deneme',baslik=ad,bolumler=[a for a,_ in k[:6]],id=i,soru=20,sure_dk=40,dosya=f,kapak=kp,eklenme=p.get('eklenme',GUN),yazi=YOL%n,guncelleme=GUN)
    kon='<ul class="mfd-k">'+''.join(f'<li><a href="{KY[a]}">{a} <b>{s}</b></a></li>' for a,s in k)+'</ul>'
    coz=''.join(f'<details class="mfd-a"><summary>{a+1}–{a+10}. soruların çözümleri</summary>\n'+''.join(f'<div class="mfd-c" id="cozum-{q["no"]}" data-k="{q["konu"]}"><h4>{q["no"]}. soru: {q["cevap"]} · <a href="{KY[q["konu"]]}">{q["konu"]}</a></h4><div>{q["cozum"]}</div></div>\n' for q in L[a:a+10])+'</details>\n' for a in (0,10))
    b=sab
    for a,v in (('AD',i),('ANAHTAR',A),('KONULAR',kon),('CEVAPLAR',''.join(f'<li><small>{j+1}</small><b>{c}</b></li>' for j,c in enumerate(A))),('COZUMLER',coz),('MAT','')): b=b.replace(f'@@{a}@@',v)
    dig=', '.join(f'<a href="{S}{YOL%m}">Deneme {m}</a>' for m in NN if m!=n)
    kap='1. dönem konularından' if n<3 else '8. sınıfın bütün konularından'
    o=f'''<p>LGS Matematik Denemesi {n}: {kap} 20 soruluk, ücretsiz PDF deneme. Çöz, cevaplarını optik forma işaretle; netin ve eksik konuların çıksın.</p>
<div class="mf-pdf" data-pdf="{i}"></div>
<h2>Nasıl çözmelisin?</h2>
<ul class="mfd-n">
<li>40 dakika tut.</li>
<li>Takıldığın soruyu boş bırakıp geç, sonunda dön.</li>
<li>Emin olmadığın soruyu rastgele işaretleme: 3 yanlış 1 doğruyu götürür.</li>
</ul>
{b}
<h2>Sırada ne var?</h2>
<p>Diğer denemeler: {dig}. Tahmini puanın için <a href="{S}/p/lgs-puan-simulatoru.html">LGS puan simülatörü</a>.</p>
'''
    assert '@@' not in o; open(f'{KOK}/blogger/yazilar/lgs-matematik-denemesi-{n}.html','w',encoding='utf-8').write(o); print(i,say,p['boyut_kb'],'KB',A)
json.dump(L_,open(KOK+'/liste.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); open(KOK+'/liste.json','a').write('\n')
stil=re.search(r"STIL='''(.*?)'''",open(K+'/liste_sayfasi.py',encoding='utf-8').read(),re.S)[1]
kart=lambda n:f'<a class="mfdl-k" href="{S}{YOL%n}"><img src="https://pdf.mustafaktoriyel.com/kapak/lgs-matematik-deneme-{n}.webp" alt="LGS Matematik Denemesi {n} kapağı" width="496" height="702" loading="lazy"><b>Deneme {n}</b></a>\n'
gr=lambda b,ns:f'<h2>{b}</h2>\n<div class="mfdl-g">\n'+''.join(map(kart,ns))+'</div>\n'
open(KOK+'/blogger/sayfalar/lgs-denemeleri.html','w',encoding='utf-8').write(f'''<!-- mf-deneme-sayfasi -->
<style>
{stil}
</style>
<div class="mfdl">
<p>Ücretsiz, 20 soruluk matematik denemeleri. Kapağa dokun, PDF’i çöz, optik formda netini gör.</p>
{gr('1. dönem konuları',(1,2))}{gr('Bütün konular',(3,4,5))}<p class="mfdl-n">Netini puana çevir: <a href="{S}/p/lgs-puan-simulatoru.html">LGS puan simülatörü</a></p>
</div>
''')
