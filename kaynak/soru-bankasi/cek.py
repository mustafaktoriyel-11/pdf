"""python3 cek.py <konu no> <ad> [1/2]  (70 sorudan kalabalık konu iki sayfaya bölünür)
odak deposu /tmp/odak'ta olmalı.
Soruları modülden KOPYALAR (odak deposuna yazmaz), konular/<ad>.py taslağını açar, okuma listesini ve şekil sayfasını /tmp/dene/ altına koyar."""
import sys,json,os,re
from ortak import K
k,ad=sys.argv[1:3]; od='/tmp/odak'; bl=sys.argv[3] if len(sys.argv)>3 else '1/1'; n=k.split('.')[0]
d=json.load(open(f'{od}/veri/izinde/sorular-{n}.json',encoding='utf-8')); L=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list) and v and 's' in v[0])
L=sorted((q for q in L if q['konu']==k),key=lambda q:(q['zorluk'],q['id'])); assert L,'konu boş'
i,b=map(int,bl.split('/')); L=L[i-1::b]
if len(L)>70: sys.exit(f'{len(L)} soru var, 1/2 ve 2/2 ile böl')
L=[{a:q[a] for a in('id','konu','zorluk','s','o','c','a','sekil') if a in q} for q in L]
json.dump(L,open(f'{K}/sorular/{ad}.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
m=max(1,round(len(L)/10+.2)); m+= -(-len(L)//m)>10; bol=[L[i*len(L)//m:(i+1)*len(L)//m] for i in range(m)]; T=[]
for g in bol:
    o=sum(q['zorluk'] for q in g)/len(g); s=[q for q in g if 'sekil' in q]; d=[q for q in g if 'sekil' not in q]; r=[]
    while s or d: r.append((s if len(s)*len(g)>=len(d)*len(g) and s else d or s).pop(0))
    T.append(('Kolay' if o<1.5 else 'Zor' if o>2.5 else 'Orta',' '.join(q['id'] for q in r)))
y=f'{K}/konular/{ad}.py'
if not os.path.exists(y):
    t=ad.replace('-',' ').title()
    open(y,'w',encoding='utf-8').write(f'''from cizim import grafik as G
KONU={k!r}; SINIF={n}; TARIH='YYYY/AA'   # yayın günü
BASLIK='{n}. Sınıf ... Soruları ve Çözümleri'
ADRES='{n} Sinif ... Sorulari'          # Türkçe harfsiz, en çok 39 harf
ETIKET=['{n}. Sınıf','...','Soru Bankası']
KART=('...: {len(L)} soru','{len(T)} test, kolaydan zora, çözümlü')
KONU_ADI='...'
YAZILI=''
ANLATIM=None                            # (adres, 'x konu anlatımına')
TESTLER=[{(","+chr(10)+" ").join(map(repr,T))}]
CIKAR={{}}
EK=[]
DUZELT={{}}
SEKIL={{}}
HATIRLATMA_SEKIL=''
HATIRLATMA=['...']
''')
os.makedirs('/tmp/dene',exist_ok=True)
with open(f'/tmp/dene/{ad}.txt','w',encoding='utf-8') as f:
    for q in L: f.write(f"{q['id']} z{q['zorluk']}{' ŞEKİL' if 'sekil' in q else ''}\nS {q['s']}\nO {' | '.join(q['o'])}  -> {'ABCDE'[q['c']]}\nA {q['a']}\n")
s=[q for q in L if 'sekil' in q]
if s:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        g=p.chromium.launch().new_page(viewport={'width':1500,'height':600}); g.set_content('<body style="margin:6px;display:grid;grid-template-columns:repeat(5,1fr);gap:8px;font:700 13px Roboto">'+''.join(f'<div style="border:1px solid #ccc;padding:4px">{q["id"]}{q["sekil"]}</div>' for q in s)); g.screenshot(path=f'/tmp/dene/{ad}-sekiller.png',full_page=True)
print(len(L),'soru,',len(s),'şekilli;',len(T),'test; oku: /tmp/dene/'+ad+'.txt'+(f' ve {ad}-sekiller.png' if s else ''))
