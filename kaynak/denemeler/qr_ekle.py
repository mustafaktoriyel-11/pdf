"""Hazır denemelere QR: kapakta büyük, her sayfanın altında küçük (bas.py). /home/claude/deneme/{d,a,l}<n>/{s,k}.html -> PDF
python3 kaynak/denemeler/qr_ekle.py [d1 a1 l1 ...]"""
import sys,os,re,subprocess
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D='/home/claude/deneme'
src=open(K+'/bas.py',encoding='utf-8').read(); g={'__name__':'x'}; exec('import base64\n'+src[src.index('def qr_svg'):src.index("m = re.search")],g)
AD={'d':'tyt','a':'ayt','l':'lgs'}
for k in sys.argv[1:] or [a+str(n) for a,m in(('d',3),('a',3),('l',5)) for n in range(1,m+1)]:
    s,n=AD[k[0]],k[1:]; u=f'https://pdf.mustafaktoriyel.com/k/{s}-matematik-deneme-{n}/'; d=f'{D}/{k}'
    h=open(d+'/s.html',encoding='utf-8').read(); h=re.sub(r'<meta name="qr"[^>]*>','',h).replace('<meta charset="utf-8">',f'<meta charset="utf-8"><meta name="qr" content="{u}">',1); open(d+'/s.html','w',encoding='utf-8').write(h)
    h=open(d+'/k.html',encoding='utf-8').read(); h=re.sub(r'<div class="kqr".*?</div></div>','',h,flags=re.S)
    kq=f'<div class="kqr" style="position:absolute;right:18mm;top:15mm;width:31mm;text-align:center;font-size:11.5px;line-height:1.35;font-weight:700"><img src="{g["qr_svg"](u)}" style="width:31mm;height:31mm;display:block"><div>Optik form<br>ve çözümler</div></div>'
    assert h.count('<div class="kp2">')==1; h=h.replace('<div class="kp2">','<div class="kp2">'+kq,1); open(d+'/k.html','w',encoding='utf-8').write(h)
    subprocess.check_call(['node',d+'/pr.js'],env=dict(os.environ,NODE_PATH='/opt/node-tools/node_modules'))
    subprocess.check_call(['python3',K+'/bas.py',d+'/s.html',d+'/s.pdf'])
    subprocess.check_call(['pdfunite',d+'/k.pdf',d+'/s.pdf',f'{D}/{s.upper()} Matematik Denemesi {n}.pdf'])
# siteye: dosya/, kapak/, liste.json
import json,fitz,datetime
from PIL import Image
R=os.path.dirname(K); L=json.load(open(R+'/liste.json',encoding='utf-8')); P=L['pdfler'] if isinstance(L,dict) else L
for p in P:
    m=re.fullmatch(r'(tyt|ayt|lgs)-matematik-deneme-(\d)',p['id'])
    if not m: continue
    ad=f'{m[1].upper()} Matematik Denemesi {m[2]}'; d=fitz.open(f'{D}/{ad}.pdf'); assert d.page_count==p['sayfa']
    d.set_metadata({'title':f'{ad} – mustafaktoriyel.com','author':'Mustafa Gökdemir'}); d.save(f'{R}/{p["dosya"]}',garbage=4,deflate=True)
    subprocess.run(['pdftoppm','-f','1','-l','1','-r','60','-png','-singlefile',f'{R}/{p["dosya"]}','/tmp/kpk'],check=True); Image.open('/tmp/kpk.png').convert('RGB').save(f'{R}/{p["kapak"]}',quality=80)
    p['boyut_kb']=os.path.getsize(f'{R}/{p["dosya"]}')//1024; p['guncelleme']=datetime.date.today().isoformat()
json.dump(L,open(R+'/liste.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); open(R+'/liste.json','a').write('\n')
