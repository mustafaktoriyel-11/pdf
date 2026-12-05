#!/usr/bin/env python3
"""Yenilenmiş konu özetlerini yayına hazırlar: kaynak/<id>/konu-ozeti.html (yoksa test.html) -> dosya/..pdf, kapak, liste.json (sayfa, boyut_kb, guncelleme), etiketle, sayfalar.
Kullanım (depo kökünde): python3 araclar/ozet-yayinla.py ID [ID ...]  -- sonra commit + main."""
import json, os, sys, subprocess, datetime
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, KOK+'/araclar'); os.chdir(KOK)
import ekle, etiketle
ids=sys.argv[1:]
lj='liste.json'; L=json.load(open(lj,encoding='utf-8')); var={p['id']:p for p in L['pdfler']}
bugun=datetime.date.today().isoformat()
for i in ids:
    p=var[i]; pdf=p['dosya']
    kay=f'kaynak/{i}/konu-ozeti.html' if os.path.exists(f'kaynak/{i}/konu-ozeti.html') else f'kaynak/{i}/test.html'
    subprocess.run(['python3','kaynak/bas.py',kay,pdf],check=True)
    ekle.kapak(pdf,p['kapak'])
    n=int([l for l in subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout.splitlines() if l.startswith('Pages')][0].split()[1])
    p['sayfa']=n; p['guncelleme']=bugun
open(lj,'w',encoding='utf-8').write(json.dumps(L,ensure_ascii=False,indent=1)+'\n')
etiketle.main(ids)
for i in ids:
    p=var[i]; p['boyut_kb']=round(os.path.getsize(p['dosya'])/1024); print(i,p['sayfa'],p['boyut_kb'])
open(lj,'w',encoding='utf-8').write(json.dumps(L,ensure_ascii=False,indent=1)+'\n')
subprocess.run(['python3','araclar/sayfalar.py'],check=True)
