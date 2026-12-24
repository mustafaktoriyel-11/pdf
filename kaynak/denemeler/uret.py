"""python3 kaynak/denemeler/uret.py  -> blogger/yazilar/ayt-matematik-denemesi-<n>.html ve blogger/sayfalar/ayt-matematik-denemeleri.html"""
import json,os,re,sys,collections
K=os.path.dirname(os.path.abspath(__file__)); KOK=os.path.dirname(os.path.dirname(K)); sys.path.insert(0,KOK+'/kaynak/soru-bankasi')
from latex import cev
S='https://www.mustafaktoriyel.com'; YOL='/2026/12/ayt-matematik-denemesi-%d.html'; HEP='/p/ayt-matematik-denemeleri.html'; NN=(1,2,3)
P=json.load(open(KOK+'/liste.json',encoding='utf-8'))['pdfler']
OZEL={'tyt-permutasyon-kombinasyon':'tyt-permutasyon','ayt-fonksiyonlarda-uygulamalar':'ayt-fonksiyonlar-1','ayt-trigonometri':'ayt-trigonometri-1-temel-kavramlar','ayt-logaritma':'ayt-ustel-logaritmik-1','ayt-diziler':'ayt-aritmetik-dizi','ayt-limit-ve-sureklilik':'ayt-limit','ayt-turev':'ayt-turev-1','ayt-integral':'ayt-integral-1','tyt-temel-kavramlar':'tyt-temel-kavramlar-1','tyt-fonksiyonlar':'tyt-fonksiyonlar-1'}
Y={p['id'][:-len('-konu-ozeti')]:p['yazi'] for p in P if p['id'].endswith('-konu-ozeti') and p.get('yazi')}
def adres(k): return S+Y[OZEL.get(k,k)]
sab=open(K+'/sablon.html',encoding='utf-8').read(); mat=open(KOK+'/kaynak/soru-bankasi/stil-mat.css').read().replace('.mfs sup','.mfd sup').replace('.mfs sub','.mfd sub').replace('.mfs .','.mfd .')
mat='\n'.join(l for l in mat.splitlines() if 'mfs-m' not in l and 'mfs-s,' not in l)
ozet={}
for n in NN:
    d=json.load(open(f'{K}/ayt-matematik-deneme-{n}.json',encoding='utf-8')); L=d['sorular']; A=''.join(q['cevap'] for q in L); assert len(L)==40 and A==d['cevap_anahtari'] and [q['no'] for q in L]==list(range(1,41))
    k=collections.OrderedDict()
    for q in L: k.setdefault(q['konu'],[adres(q['konu_yazi']),0])[1]+=1
    k=sorted(k.items(),key=lambda x:-x[1][1]); ozet[n]=k
    kon='<ul class="mfd-k">'+''.join(f'<li><a href="{u}">{a} <b>{s}</b></a></li>' for a,(u,s) in k)+'</ul>'
    coz=''.join(f'<details class="mfd-a"><summary>{i+1}–{i+10}. soruların çözümleri</summary>\n'+''.join(f'<div class="mfd-c" id="cozum-{q["no"]}" data-k="{q["konu"]}"><h4>{q["no"]}. soru: {q["cevap"]} · <a href="{adres(q["konu_yazi"])}">{q["konu"]}</a></h4><div>{cev(q["cozum"])}</div></div>\n' for q in L[i:i+10])+'</details>\n' for i in range(0,40,10))
    b=sab
    for a,v in (('AD',d['id']),('ANAHTAR',A),('KONULAR',kon),('CEVAPLAR',''.join(f'<li><small>{i+1}</small><b>{c}</b></li>' for i,c in enumerate(A))),('COZUMLER',coz),('MAT',mat)): b=b.replace(f'@@{a}@@',v)
    dig=' ve '.join(f'<a href="{S}{YOL%m}">Deneme {m}</a>' for m in NN if m!=n)
    o=f'''<p>AYT Matematik Denemesi {n}: matematik ve geometriden 40 soruluk ücretsiz PDF deneme. Kâğıtta ya da ekranda çöz, cevaplarını aşağıdaki optik forma işaretle; netin ve eksik konuların çıksın. 40 sorunun çözümü de bu sayfada.</p>
<div class="mf-pdf" data-pdf="{d['id']}"></div>
<h2>Nasıl çözmelisin?</h2>
<ul class="mfd-n">
<li>90 dakika tut. AYT’de 160 soruya 180 dakika veriliyor; matematik ve fen çözen bir öğrenciye 80 soru için 180 dakika kalır.</li>
<li>Takıldığın soruyu boş bırakıp geç, tur sonunda dön.</li>
<li>Emin olmadığın soruyu rastgele işaretleme: 4 yanlış 1 doğruyu götürür.</li>
</ul>
{b}
<h2>Sırada ne var?</h2>
<p>Netini aldıysan <a href="{S}/p/yks-puan-hesaplama.html">YKS puan hesaplama</a> sayfasında puanını gör. Diğer denemeler: {dig}. Hepsi <a href="{S}{HEP}">AYT Matematik Denemeleri</a> sayfasında.</p>
'''
    assert '@@' not in o; open(f'{KOK}/blogger/yazilar/ayt-matematik-denemesi-{n}.html','w',encoding='utf-8').write(o); print(n,len(o)//1024,'KB',len(k),'konu')
stil=open(KOK+'/kaynak/sinif-sayfalari/stil.css',encoding='utf-8').read()
kart=''
for n in NN: kart+=f'<a class="mf-s9-k{" mf-s9-a" if n==1 else ""}" href="{S}{YOL%n}"><b>AYT Matematik Denemesi {n}</b><span>40 soru. En çok: {", ".join(a+" "+str(s) for a,(u,s) in ozet[n][:3])}</span><u>PDF, optik form ve çözümler</u></a>\n'
open(KOK+'/blogger/sayfalar/ayt-matematik-denemeleri.html','w',encoding='utf-8').write(f'''<p>Ücretsiz AYT matematik denemeleri: her biri 40 soru, matematik ve geometri birlikte. PDF’i indir, çöz, cevaplarını optik forma işaretle; netini ve dönmen gereken konuları gör.</p>
<!-- mf-deneme-sayfasi -->
<style>
{stil}</style>
<div class="mf-s9">
<h2>Denemeler</h2>
<div class="mf-s9-y">
{kart}</div>
<h2>Deneme nasıl işe yarar?</h2>
<p>Denemenin asıl faydası netten çok, sonrasında yaptığın iştir. Optik form yanlış ve boşlarını konulara ayırır. En çok soru kaçırdığın iki konuyu seç, konu anlatımını oku, testini çöz, sonra yeni denemeye geç.</p>
<p>Yanlış yaptığın soruyu çözümüne bakmadan ertesi gün bir kez daha dene. Yine çözemiyorsan eksiğin dikkatte değil, konudadır.</p>
<h2>Eksik konuların için</h2>
<p>Bütün TYT ve AYT konu anlatımları <a href="{S}/p/yks.html">YKS sayfasında</a>. Netlerini puana çevirmek için <a href="{S}/p/yks-puan-hesaplama.html">puan hesaplama</a> sayfasını kullan.</p>
</div>
''')
