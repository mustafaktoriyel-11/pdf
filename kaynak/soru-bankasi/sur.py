"""python3 sur.py            -> sıradaki en çok 4 yazıyı yayımlar (gerekirse önce bekler, en çok ~9 dk sürer). BİTTİ yazana kadar yeniden çalıştır.
python3 sur.py --durum    -> kalanları sayar, hiçbir şey yazmaz.
Sıra: bekleyen lise yazıları, sonra 8, 7, 6, 5. sınıf. Yayında sayılan: HTML'i origin/main'de olan."""
import sys,subprocess,time,re,os,json
from ortak import K,KOK
from ortaokul import P
D='claude/baslik-guncelleme-1223'; SAAT='/tmp/sur-saat.json'; ARA=420; ADET=4
def g(*a,ok=True):
    r=subprocess.run(('git',)+a,cwd=KOK,text=True,capture_output=True)
    if ok and r.returncode: sys.exit('DUR git '+' '.join(a)+'\n'+r.stdout[-600:]+r.stderr[-600:])
    return r.stdout.strip()
g('fetch','-q','origin','+refs/heads/main:refs/remotes/origin/main',f'+refs/heads/{D}:refs/remotes/origin/{D}')
var=set(g('ls-tree','--name-only','origin/main','blogger/yazilar/').split('\n')); yol=lambda a:'blogger/yazilar/'+a.replace('-','-sinif-',1)+'-sorulari.html'
lise=sorted((f[:-3] for f in os.listdir(f'{K}/konular') if re.match(r'(9|1[0-2])-.*\.py$',f)),key=lambda a:(int(a.split('-')[0]),a))
orta=[p[0] for n in '8765' for p in P if p[0][0]==n]; hepsi=lise+orta; kalan=[a for a in hepsi if yol(a) not in var]
print(f'yayında {len(hepsi)-len(kalan)} / {len(hepsi)}, kalan {len(kalan)}')
if '--durum' in sys.argv: print(' '.join(kalan)); sys.exit()
if not kalan:
    S='https://www.mustafaktoriyel.com'; import runpy; o='# Ortaokul soru bankası adresleri\n'
    for a in orta: c=runpy.run_path(f'{K}/konular/{a}.py'); o+=f"- {c['BASLIK']}: {S}/{c['TARIH']}/{c['ADRES'].lower().replace(' ','-')}.html\n"
    print('BİTTİ'); open(f'{K}/ORTAOKUL-ADRESLER.md','w',encoding='utf-8').write(o); sys.exit()
try: z=json.load(open(SAAT))['sonra']
except Exception: z=0
b=z-time.time()
if b>450: time.sleep(450); print(f'BEKLE: Blogger sınırı, {int((b-450)/60)+1} dk daha; komutu yeniden çalıştır'); sys.exit()
if b>0: time.sleep(b)
if g('status','--porcelain'): g('add','-A'); g('commit','-qm','Soru bankası: ara kayıt')
for x in('origin/main',f'origin/{D}'): g('merge','-q','--no-edit',x)
p=kalan[:ADET]; ay=time.strftime('%Y/%m')
for a in p:
    f=f'{K}/konular/{a}.py'; t=open(f,encoding='utf-8').read(); y=re.sub(r"TARIH='[^']*'",f"TARIH='{ay}'",t,count=1)
    if y!=t: open(f,'w',encoding='utf-8').write(y)
print('yayımlanıyor:',' '.join(p),flush=True)
r=subprocess.run([sys.executable,f'{K}/yayin.py',*p,'--yayinla'],text=True,capture_output=True); c=r.stdout+r.stderr; print(c[-3500:])
sinir='429' in c or 'rateLimit' in c
json.dump({'sonra':time.time()+(3600 if sinir else ARA)},open(SAAT,'w'))
if r.returncode==0: print(f'TAMAM, kalan {len(kalan)-len(p)}; komutu yeniden çalıştır')
elif sinir: print('SINIR: Blogger 1 saat bekletilecek. Açılanlar kalır, aynı komut kaldığı yerden sürer')
else: sys.exit('DUR: sınır dışı bir hata; günlüğü oku, düzelt, aynı komutu yeniden çalıştır')
