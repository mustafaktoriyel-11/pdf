# Uretilen sayfalari depoya koyar ve blogger/ekler/yeni.json'u yazar. Kullanim: python3 yayin.py cikti_klasoru kuru|yayin
import json,sys,shutil,glob,os
cik,mod=sys.argv[1],sys.argv[2]; os.chdir("/home/claude/pdf")
os.makedirs("gorsel/bolum",exist_ok=True); os.makedirs("blogger/sayfalar/bolum",exist_ok=True)
for f in glob.glob(cik+"/g/*.jpg"): shutil.copy(f,"gorsel/bolum/")
yeni=[]
for x in json.load(open(cik+"/liste.json")):
    h=open(f"{cik}/s/{x['slug']}.html").read().replace("src='g/","src='https://pdf.mustafaktoriyel.com/gorsel/bolum/")
    yol=f"blogger/sayfalar/bolum/{x['slug']}.html"; open(yol,"w").write(h)
    yeni.append(dict(tur="pages",yol=f"/p/{x['slug']}.html",adres_basligi=x['slug'].replace("-"," "),title=x['baslik'],dosya=yol))
json.dump(dict(kuru=mod=="kuru",yeni=yeni,guncelle=[]),open("blogger/ekler/yeni.json","w"),ensure_ascii=False,indent=1)
print(len(yeni))
