import json,re,glob,hashlib,html
d=json.load(open('liste.json',encoding='utf-8')); L=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
M={i:p for p in L for i in p.get('drive',[])}; yol={}
for l in open("/tmp/oku.txt",encoding="utf-8"):
    if l.startswith("CANLI|"): _,u,f,_t=[x.strip() for x in l.split("|",3)]; yol[f]=u
A=r'<a\b[^>]*href="https://drive\.google\.com/file/d/([\w-]+)[^"]*"[^>]*>(?:(?!</a>).)*</a>'
kay=[];n=sil=0
for f in sorted(glob.glob('blogger/yazilar/*.html')):
    e=open(f,encoding='utf-8').read()
    if 'drive.google' not in e: continue
    var={p['id'] for t in re.findall(r'data-pdf="([^"]+)"',e) for p in L if p['id']==t or t in p.get('takma',[])}
    def c(m):
        global n,sil
        p=M[m[2]]; n+=1
        if p['id'] in var: sil+=1; return ''
        var.add(p['id'])
        return f'<div class="mf-pdf" data-pdf="{p["id"]}"><a href="https://pdf.mustafaktoriyel.com/k/{p["id"]}/">{html.escape(p["baslik"])} (PDF)</a></div>'
    y=re.sub(r'<(p|div)>\s*'+A+r'(?:<br\s*/?>|&nbsp;|\s)*</\1>',c,e,flags=re.S)
    assert 'google.com' not in y,(f,re.findall(r'.{80}google\.com.{60}',y,re.S)[:2])
    open(f,'w',encoding='utf-8').write(y); kay.append({"yol":yol[f.split('/')[-1]],"dosya":f,"eski_sha":hashlib.sha256(e.strip().encode()).hexdigest()})
json.dump({"kuru":True,"drive_izin":True,"yazilar":kay},open("blogger/ekler/liste.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(kay),"yazı,",n,"bağlantı,",sil,"tekrar silindi")
