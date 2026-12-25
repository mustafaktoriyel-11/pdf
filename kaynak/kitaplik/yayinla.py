"""Sınıf sayfalarını (yazı açmadan) canlıya alır: python3 kaynak/kitaplik/yayinla.py
main'deki sayfa canlıyla aynı olmalı. Bitince main eşitlenir. 429 çıkarsa aynı komutu sonra yeniden çalıştır."""
import subprocess,json,hashlib,time,sys,re,os
KOK=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D='claude/baslik-guncelleme-1223'
def k(*a): return subprocess.run(a,cwd=KOK,text=True,capture_output=True,check=True).stdout.strip()
k('git','fetch','-q','origin','+refs/heads/main:refs/remotes/origin/main',f'+refs/heads/{D}:refs/remotes/origin/{D}')
k('git','merge','-q','--no-edit','origin/main')
# yarım kalmış yayın denemelerinin dosyaları alınmaz, yalnız geçmişi birleştirilir
k('git','merge','-q','-s','ours','--no-edit',f'origin/{D}')
k(sys.executable,'kaynak/sinif-sayfalari/uret.py')
gun=[]
for n in range(5,13):
    f=f'blogger/sayfalar/{n}-sinif'+('-matematik' if n<9 else '')+'.html'
    eski=k('git','show',f'origin/main:{f}')
    if open(f'{KOK}/{f}',encoding='utf-8').read().strip()!=eski:
        gun.append(dict(yol=f'/p/{n}-sinif-matematik.html',dosya=f,eski_sha=hashlib.sha256(eski.encode()).hexdigest()))
if not gun: sys.exit('güncellenecek sayfa yok')
json.dump(dict(kuru=False,not_=time.strftime('%F %T'),yeni=[],guncelle=gun),open(f'{KOK}/blogger/ekler/yeni.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
k('git','add','-A'); k('git','commit','-qm','Sınıf sayfaları: soru bankası kitaplığı'); k('git','push','-q','origin',f'HEAD:{D}'); sha=k('git','rev-parse','HEAD')
R='repos/mustafaktoriyel-11/pdf/actions'
for _ in range(100):
    time.sleep(5); j=[x for x in json.loads(k('gh','api',f'{R}/runs?head_sha={sha}'))['workflow_runs'] if x['name']=='Blogger yeni']
    if j and j[0]['status']=='completed': break
else: sys.exit('iş bitmedi, sonra bak')
i=json.loads(k('gh','api',f"{R}/runs/{j[0]['id']}/jobs"))['jobs'][0]['id']; g=k('gh','api',f'{R}/jobs/{i}/logs')
print('\n'.join(m[1] for m in re.finditer(r'^\S+ ((?:Yedek|ÖLÜ|TAMAM|FARK|HATA|GÜNC|ZATEN|\w*Error).*)$',g,re.M))); print('SONUÇ:',j[0]['conclusion'])
if j[0]['conclusion']!='success': sys.exit(1)
k('git','push','-q','origin','HEAD:main'); print('main eşitlendi')
