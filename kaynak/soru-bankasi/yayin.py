"""python3 yayin.py <ad> [<ad>...]          deneme: hiçbir şey yazmaz, yalnız denetler
python3 yayin.py <ad> [<ad>...] --yayinla  deneme hatasızsa: yazıları açar, sınıf sayfasını günceller, main'i eşitler"""
import sys,json,subprocess,hashlib,time
from ortak import *
D='claude/baslik-guncelleme-1223'; ad=[x for x in sys.argv[1:] if x[0]!='-']; yay='--yayinla' in sys.argv
def k(*a,**o): return subprocess.run(a,cwd=KOK,text=True,capture_output=True,check=True,**o).stdout.strip()
k('git','fetch','-q','origin','main'); M=k('git','rev-parse','FETCH_HEAD'); k('git','merge-base','--is-ancestor',M,'HEAD')
yeni=[];sinif=set(); sd=lambda n:f'blogger/sayfalar/{n}-sinif'+('-matematik' if n<9 else '')+'.html'
for a in ad:
    c=ayar(a)
    if '...' in c['BASLIK']+c['ADRES']+''.join(c['ETIKET'])+c['KART'][0]+c['KONU_ADI']+''.join(c['HATIRLATMA']) or not re.fullmatch(r'20\d\d/\d\d',c['TARIH']): sys.exit(a+': doldurulmamış alan var')
    if not re.fullmatch(r'[A-Za-z0-9 ]{1,39}',c['ADRES']): sys.exit(a+': ADRES Türkçe harfsiz ve en çok 39 harf olmalı')
    if c['TARIH']!=time.strftime('%Y/%m'): sys.exit(a+': TARIH bugünkü ay değil')
    if str(c['N']) not in c['KART'][0] or f"{len(c['T'])} test" not in c['KART'][1]: sys.exit(a+': KART sayıları tutmuyor')
    k(sys.executable,f'{K}/uret.py',a); sinif.add(c['SINIF'])
    yeni.append(dict(tur='posts',yol=c['YOL'],adres_basligi=c['ADRES'],title=c['BASLIK'],labels=c['ETIKET'],dosya=c['DOSYA']))
k(sys.executable,'kaynak/sinif-sayfalari/uret.py')
gun=[dict(yol=f'/p/{n}-sinif-matematik.html',dosya=sd(n),eski_sha=hashlib.sha256(k('git','show',f'{M}:{sd(n)}').strip().encode()).hexdigest()) for n in sorted(sinif)]
json.dump(dict(kuru=not yay,not_=time.strftime('%F %T'),yeni=yeni,guncelle=gun),open(f'{KOK}/blogger/ekler/yeni.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
k('git','add','-A'); k('git','commit','-qm',('Soru bankası yayın: ' if yay else 'Soru bankası deneme: ')+', '.join(ad)); k('git','push','-q','origin',f'HEAD:{D}'); sha=k('git','rev-parse','HEAD')
R='repos/mustafaktoriyel-11/pdf/actions'
for _ in range(90):
    time.sleep(5); j=[x for x in json.loads(k('gh','api',f'{R}/runs?head_sha={sha}'))['workflow_runs'] if x['name']=='Blogger yeni']
    if j and j[0]['status']=='completed': break
else: sys.exit('iş bitmedi, sonra bak')
i=json.loads(k('gh','api',f"{R}/runs/{j[0]['id']}/jobs"))['jobs'][0]['id']; g=k('gh','api',f'{R}/jobs/{i}/logs')
print('\n'.join(m[1] for m in re.finditer(r'^\S+ ((?:Yedek|VAR|AÇIL|ÖLÜ|KURU|TAMAM|FARK|ATLAN|HATA|GÜNC|ZATEN|\w*Error).*)$',g,re.M))); print('SONUÇ:',j[0]['conclusion'])
if j[0]['conclusion']!='success': sys.exit(1)
if yay: k('git','push','-q','origin','HEAD:main'); print('main eşitlendi')
