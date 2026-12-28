# Sayilari bagimsiz sayimla karsilastirir ve sayfalar arasi metin benzerligini olcer
import json,re,sys,itertools,os
from metin import BOLUMLER, UNILER
V=json.load(open(sys.argv[1])); cik=sys.argv[2]
def tablo(h): return re.findall(r"<tr><td>",h)
def govde(h):
    h=re.sub(r"<style>.*?</style>|<table.*?</table>","",h,flags=re.S)
    h=h.split("<h2>Bunlara da bak</h2>")[0]
    return re.findall(r"\w+",re.sub(r"<[^>]+>"," ",h).lower())
KISA = {"elektrik-elektronik-muhendisligi": "elektrik-elektronik", "fizyoterapi-ve-rehabilitasyon": "fizyoterapi",
        "ilkogretim-matematik-ogretmenligi": "ilkogretim-matematik", "rehberlik-ve-psikolojik-danismanlik": "rehberlik-pdr",
        "gastronomi-ve-mutfak-sanatlari": "gastronomi", "istanbul-universitesi-cerrahpasa": "cerrahpasa",
        "istanbul-teknik-universitesi": "itu", "karadeniz-teknik-universitesi": "ktu"}


def adres(dos):
    """Blogger sayfa adresini yaklaşık 39 harfte kırpar; 38'i geçme."""
    d = KISA.get(dos, dos)
    for son in ("-taban-puanlari-2026", "-taban-puanlari", "-taban"):
        if len(d + son) <= (36 if son.endswith("2026") else 38): return d + son
    raise ValueError(dos)


T={};hata=[]
for b in BOLUMLER+UNILER:
    slug=adres(b[0]); h=open(f"{cik}/s/{slug}.html").read()
    if len(b)==7: n=sum(1 for r in V['d'] if re.sub(r"\s*\(.*","",V['p'][r[3]]).strip()==b[1] and r[4]==b[2])
    else: n=sum(1 for r in V['d'] if V['u'][r[1]]==b[1])
    if len(tablo(h))!=n: hata.append((slug,len(tablo(h)),n))
    for g in re.findall(r"src='g/([^']+)'",h):
        if not os.path.getsize(f"{cik}/g/{g}"): hata.append(g)
    w=govde(h); T[slug]={tuple(w[i:i+5]) for i in range(len(w)-4)}
o=sorted(((len(T[a]&T[b])/len(T[a]|T[b]),a,b) for a,b in itertools.combinations(T,2)),reverse=True)
print("hata:",hata); print("en benzer 3 çift:",[(round(x*100),a,b) for x,a,b in o[:3]]); print("ortalama %",round(100*sum(x[0] for x in o)/len(o),1))
