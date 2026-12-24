import sys,os,json,shutil,subprocess,re,html
A='/home/claude/pdf'; Y='/home/claude/yayin'
ids=[f'tyt-{k}-konu-ozeti' for k in sys.argv[1:]]
def run(*c,cwd=Y): 
    r=subprocess.run(c,cwd=cwd,capture_output=True,text=True)
    if r.returncode: sys.exit(f'{c}: {r.stdout}{r.stderr}')
    return r.stdout
run('git','fetch','origin','+refs/heads/main:refs/remotes/origin/main',cwd=A)
if not os.path.exists(Y): run('git','worktree','add','--detach',Y,'origin/main',cwd=A)
else: run('git','reset','--hard','-q','origin/main'); run('git','clean','-fdq')
shutil.copy(f'{A}/kaynak/ortak/ayt_ozet.py',f'{Y}/kaynak/ortak/ayt_ozet.py')
eski={p['id']:p for p in json.load(open(f'{Y}/liste.json'))['pdfler']}
for i in ids:
    os.makedirs(f'{Y}/kaynak/{i}',exist_ok=True)
    for f in ('uret.py','konu-ozeti.html','cikti.pdf'): shutil.copy(f'{A}/kaynak/{i}/{f}',f'{Y}/kaynak/{i}/{f}')
    shutil.copy(f'{Y}/kaynak/{i}/cikti.pdf',f'{Y}/{i}.pdf')
print(run('python3','araclar/ekle.py'))
d=json.load(open(f'{Y}/liste.json'))
for p in d['pdfler']:
    if p['id'] in ids:
        h=open(f"{Y}/kaynak/{p['id']}/konu-ozeti.html").read()
        alt=re.search(r'<div class="alt">(.*?)</div>',h,re.S).group(1)
        p['bolumler']=[x.strip() for x in html.unescape(alt).replace('\xa0',' ').split('•') if x.strip()]
open(f'{Y}/liste.json','w').write(json.dumps(d,ensure_ascii=False,indent=1)+'\n')
run('python3','araclar/sayfalar.py')
yeni={p['id']:p for p in d['pdfler']}
assert set(yeni)==set(eski), set(yeni)^set(eski)
for k in yeni:
    fark={a for a in set(yeni[k])|set(eski[k]) if yeni[k].get(a)!=eski[k].get(a)}
    if k not in ids: assert not fark,(k,fark)
    else:
        assert not fark&{'unite','baslik','id','dosya','yazi','takma','drive','ilgili','tur','eklenme'},(k,fark)
        n=int(re.search(r'Pages:\s+(\d+)',run('pdfinfo',yeni[k]['dosya'])).group(1))
        assert yeni[k]['sayfa']==n
        print(k,eski[k]['sayfa'],'->',n,yeni[k]['bolumler'])
run('git','add','-A','--','.',':!**/__pycache__/**')
st=run('git','status','--short').split('\n')
print(len(st),'dosya'); print([l for l in st if l and not re.search(r' (k/|dosya/tyt/|kapak/|kaynak/(tyt-|ortak/ayt_ozet)|liste.json|sitemap.xml|robots.txt)',l)])
msg=f"TYT konu özetleri yeni konsept (mavi tema): {', '.join(sys.argv[1:])}"
run('git','commit','-qm',msg+os.environ.get('IMZA',''))
print(run('git','push','origin','HEAD:main'))
print(run('git','log','--oneline','-2'))
