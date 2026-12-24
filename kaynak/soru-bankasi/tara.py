"""python3 tara.py <ad> [<ad>...]  -> soruları ÇÖZMEZ; yalnız iki doğru şık çıkabilecek "hangi aralık" köklerini, algoritma sorularını ve kopyaları listeler."""
import sys,json,re
from ortak import K
for ad in sys.argv[1:]:
    g={}
    for q in json.load(open(f'{K}/sorular/{ad}.json',encoding='utf-8')):
        s=q['s']; n=[]
        if re.search(r'hangi aralı|aralıkların hangi|aralıklardan hangi',s) and 'en geniş' not in s: n.append('ARALIK')
        if re.search(r'algoritma|döngü|←',s,re.I): n.append('ALGORİTMA')
        k=re.sub(r'[-\d\s{},.]+','#',s)
        if k in g: n.append('KOPYA? '+g[k])
        g[k]=q['id']
        if n: print(ad,q['id'],' '.join(n),'|',s,'|',' ; '.join(q['o']),'->','ABCDE'[q['c']])
