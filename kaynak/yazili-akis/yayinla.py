#!/usr/bin/env python3
"""Yenilenen bir özeti AYNI id ile yerine koyar: PDF + kapak + iç etiketler + liste.json + tanıtım sayfaları. Commit/push YAPMAZ.
Kullanım (depo kökünde): python3 kaynak/yazili-akis/yayinla.py ID yeni.pdf YYYY-AA-GG "Bölüm 1|Bölüm 2|..."  (yalnız Mustafa onayladıktan sonra)"""
import json,os,re,shutil,subprocess,sys
sys.path.insert(0,'araclar'); import ekle
i,pdf,gun,bol=sys.argv[1:5]
def yaz(d):
    with open('liste.json','w',encoding='utf-8') as f: json.dump(d,f,ensure_ascii=False,indent=1); f.write('\n')
d=json.load(open('liste.json',encoding='utf-8')); p=next(x for x in d['pdfler'] if x['id']==i)
shutil.copy(pdf,p['dosya'])
p.update(sayfa=int(re.search(r'Pages:\s+(\d+)',subprocess.check_output(['pdfinfo',pdf],text=True))[1]),guncelleme=gun,bolumler=bol.split('|'))
ekle.kapak(p['dosya'],p['kapak']); yaz(d)
subprocess.check_call([sys.executable,'araclar/etiketle.py',i])
p['boyut_kb']=round(os.path.getsize(p['dosya'])/1024); yaz(d)
subprocess.check_call([sys.executable,'araclar/sayfalar.py']); subprocess.call(['git','checkout','-q','--','araclar/__pycache__'])
print('Tamam:',p['dosya'],p['sayfa'],'sayfa',p['boyut_kb'],'KB. Şimdi git status, commit ve push.')
