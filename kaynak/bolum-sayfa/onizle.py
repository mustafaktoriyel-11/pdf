# Onay icin telefon boyunda tek PDF (tablolar ilk 8 satirla)
import json,re,sys
from playwright.sync_api import sync_playwright
cik=sys.argv[1]; L=json.load(open(cik+"/liste.json"))
def kisalt(h):
    def f(m):
        r=re.findall(r"<tr>.*?</tr>",m[0],flags=re.S); n=len(r)-1
        ek=f"<p class='bs-not'>… ve {n-8} satır daha (yayında tamamı açılır listede).</p>" if n>8 else ""
        return "<table class='bs-t'>"+"".join(r[:9])+"</table>"+ek
    h=re.sub(r"<table class='bs-t'>.*?</table>",f,h,flags=re.S)
    return h.replace("<details>","<div>").replace("</details>","</div>").replace("<summary>Listeyi aç</summary>","").replace(" loading='lazy'","").replace("src='g/",f"src='g/")
ic="".join(f"<li>{i+1}. {x['baslik']}</li>" for i,x in enumerate(L))
g=f"<h1>Onay için önizleme</h1><p>{len(L)} sayfa, henüz hiçbiri yayında değil.</p><ul style='list-style:none;padding:0'>{ic}</ul>"
for i,x in enumerate(L):
    g+=f"<section style='break-before:page'><h1>{i+1}. {x['baslik']}</h1>{kisalt(open(cik+'/s/'+x['slug']+'.html').read())}</section>"
open(cik+"/onizleme.html","w").write("<!doctype html><meta charset='utf-8'><style>body{font-family:Poppins,sans-serif;font-size:13px;line-height:1.5;margin:0;color:#1c1f33}h1{font-size:19px}h2{font-size:15px;break-after:avoid}img,tr{break-inside:avoid}</style>"+g)
with sync_playwright() as p:
    b=p.chromium.launch(); s=b.new_page(); s.goto("file://"+cik+"/onizleme.html"); s.wait_for_load_state("networkidle")
    s.pdf(path=cik+"/Bolum ve Universite Sayfalari Onizleme.pdf",width="110mm",height="195mm",margin=dict(top="8mm",bottom="8mm",left="6mm",right="6mm"),print_background=True); b.close()
