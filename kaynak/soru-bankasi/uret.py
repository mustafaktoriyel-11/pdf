"""python3 uret.py <ad>  -> blogger/yazilar/<n>-sinif-<konu>-sorulari.html   (--cikti DOSYA ile başka yere)"""
import sys,re
from ortak import *
ad=sys.argv[1]; c=ayar(ad); o='';n=0
def kisa(v):
    u=re.sub('<[^>]+>','',cev(v)); return len(u)<=5 and '=' not in u and not re.search(r'[a-zçğıöşü]{4}',u)
for t,(z,l) in enumerate(c['T']):
    if len(c['T'])>7: sys.exit('en çok 7 test; konuyu cek.py ... 1/2 ve 2/2 ile böl')
    if len(l)>10: sys.exit('bir testte en çok 10 soru')
    o+=f'<h3 class="mfs-h">Test {t+1} <span>{z}</span></h3>\n'
    for k,i in enumerate(l):
        q=c['Q'][i]; h='ABCDE'[q['c']]; assert len(q['o'])==(4 if c['SINIF']<9 else 5)==len(set(q['o'])),i
        tip='kisa' if all(map(kisa,q['o'])) and i not in c.get('UZUN',()) else 'uzun'; f=sekil(q,c)
        o+=(f'<section class="mfs-q" id="s{i}" data-t="{t}" data-c="{q["c"]}">\n<p class="mfs-n">Soru {k+1}</p>\n<div class="mfs-s">{cev(q["s"])}</div>\n'+(f'<div class="mfs-f">{f}</div>\n' if f else '')
          +f'<div class="mfs-o {tip}">'+''.join(f'<button type="button" class="mfs-b"><b>{"ABCDE"[j]}</b><span>{cev(v)}</span></button>' for j,v in enumerate(q['o']))+'</div>\n<p class="mfs-d" role="status"></p>\n'
          +f'<details class="mfs-c"><summary>Çözümü göster</summary><div>{cev(q["a"])} <strong>Cevap: {h}</strong></div></details>\n</section>\n')
oz=c.get('HATIRLATMA_SEKIL','')+'\n<ul>\n'+''.join(f'<li>{cev(x)}</li>\n' for x in c['HATIRLATMA'])+'</ul>'
b=open(f'{K}/sablon.html',encoding='utf-8').read()
for a,v in (('AD',ad),('ZOR',','.join(z for z,_ in c['T'])),('N',str(c['N'])),('OZET',oz),('MAT',open(f'{K}/stil-mat.css').read())): b=b.replace(f'@@{a}@@',v)
b=b.replace('<!--SORULAR-->',o)
if c['SINIF']<9: b=b.replace('#1E3BD6','#007A91').replace('color:#E2E8FF','color:#E4F4F7').replace('.mfs .mfs-o.kisa{grid-template-columns:repeat(5','.mfs .mfs-o.kisa{grid-template-columns:repeat(4')   # ortaokul rengi, dört şık
if c['SINIF']<9: b=b.replace('.mfs .m{white-space:nowrap}','.mfs .m{white-space:nowrap}.mfs .m.uz{white-space:normal}',1); assert '.m.uz{' in b
y=f'''<p>{c['SINIF']}. sınıf {c['KONU_ADI']} konusundan {c['N']} çözümlü soru, {len(c['T'])} teste bölünmüş ve kolaydan zora sıralı. Şıkka dokun, sonucu hemen gör, takılırsan çözümü aç. {c.get('YAZILI','')}</p>
{b}
<p>'''+(f'Konuyu baştan çalışmak istersen <a href="{c["ANLATIM"][0]}">{c["ANLATIM"][1]}</a>, diğer konular için ' if c.get('ANLATIM') else 'Diğer konular için ')+f'''<a href="{S}/p/{c['SINIF']}-sinif-matematik.html">{c['SINIF']}. Sınıf Matematik</a> sayfasına bak. Her gün 5 yeni soru çözmek istersen <a href="https://odak.mustafaktoriyel.com/">MF Odak</a> uygulamasındaki Matematiğin İzinde bölümü bunun için.</p>
'''
assert '@@' not in y; yer=sys.argv[3] if '--cikti' in sys.argv else f"{KOK}/{c['DOSYA']}"
open(yer,'w',encoding='utf-8').write(y); print(ad,c['N'],'soru',len(c['T']),'test',len(y)//1024,'KB',c['YOL'])
