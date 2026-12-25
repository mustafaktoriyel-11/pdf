import json,re,runpy,sys,os
K=os.path.dirname(os.path.abspath(__file__)); KOK=os.path.dirname(os.path.dirname(K)); sys.path.insert(0,K)
from latex import cev
S='https://www.mustafaktoriyel.com'
RENK={'#141B3F':'var(--baslik)','#9AA3C7':'var(--metin2)','#1E3BD6':'var(--link)','#1FA463':'var(--dg)'}
def ayar(ad):
    c=runpy.run_path(f'{K}/konular/{ad}.py'); c['AD']=ad; c.setdefault('EK',[]); c.setdefault('DUZELT',{}); c.setdefault('SEKIL',{}); c.setdefault('CIKAR',{})
    Q={q['id']:dict(q) for q in json.load(open(f'{K}/sorular/{ad}.json',encoding='utf-8'))}
    for q in c['EK']: Q[q['id']]=q
    for i,d in c['DUZELT'].items(): Q[i].update(d)
    c['T']=[(z,i.split()) for z,i in c['TESTLER']]; kul=[i for _,l in c['T'] for i in l]
    if len(kul)!=len(set(kul)): sys.exit('aynı soru iki kez: '+str({i for i in kul if kul.count(i)>1}))
    if fark:=set(Q)-set(kul)-set(c['CIKAR']): sys.exit(f'teste konmamış ve CIKAR\'a yazılmamış: {sorted(fark)}')
    if fark:=set(kul)&set(c['CIKAR']): sys.exit(f'hem testte hem CIKAR\'da: {fark}')
    c['Q']=Q; c['N']=len(kul); c['YOL']=f"/{c['TARIH']}/{c['ADRES'].lower().replace(' ','-')}.html"; c['DOSYA']='blogger/yazilar/'+ad.replace('-','-sinif-',1)+'-sorulari.html'
    return c
def sekil(q,c):
    """Önce konu dosyasındaki yeniden çizim, yoksa modüldeki SVG (renkleri gece moduna bağlanır)."""
    v=c['SEKIL'].get(q['id']) or q.get('sekil')
    if not v or 'mfs-' in v: return v
    v=re.sub(r'(<text[^>]*fill=")#FF8A1F',r'\1var(--f2)',v,flags=re.I)
    v=re.sub(r'(<path[^>]*fill="#9AA3C7")',r'\1 fill-opacity=".3"',v,flags=re.I)   # koyu dilimde yazı okunsun
    if c['SINIF']<9: v=re.sub(r'(<(?:rect|polygon|circle|ellipse)(?![^>]*fill-opacity)[^>]*fill="#9AA3C7")',r'\1 fill-opacity=".3"',v,flags=re.I)
    for a,b in RENK.items(): v=re.sub(a,b,v,flags=re.I)
    w=float(re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+)',v)[1])
    return re.sub(r'<svg ',f'<svg class="mfs-m" style="max-width:{min(440,max(200,w*1.45)):.0f}px" ',re.sub(r'(<svg[^>]*?) (?:width|height|style)="[^"]*"',r'\1',v),count=1)
