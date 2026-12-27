import math, os, random, subprocess, itertools, json, re, sys
from fractions import Fraction as F
from itertools import permutations, combinations, product
L='#0b1a7a'; T='#ff8a1f'; G='#C45E07'; M='#1e3fd8'; A='#e6eaff'; TA='#fff1e3'; OR='#ffc27a'; Y='#1FA463'; R='#d93a3a'; GR='#8a93b8'
LOGO='file:///home/claude/pdf/kaynak/logo-tam.png'
# ---------- çizim ----------
def svg(w,h,*b): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(b)}</svg>'
def ln(a,b,c,d,col=L,k=2,dash=''): return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{col}" stroke-width="{k}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def tx(x,y,s,sz=14,col=L,a='middle',w=700): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" fill="{col}" text-anchor="{a}" font-weight="{w}" font-family="DejaVu Sans">{s}</text>'
def rc(x,y,w,h,f='#fff',s=L,k=2,r=0): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{k}"/>'
def ci(x,y,r,f='#fff',s=L,k=2): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{k}"/>'
def pg(p,f='#fff',s=L,k=2): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in p)}" fill="{f}" stroke="{s}" stroke-width="{k}" stroke-linejoin="round"/>'
def path(d,f='none',s=L,k=2): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{k}"/>'
def boxes(items,w=64,h=52,gap=12,sz=20,fills=None,under=None):
    n=len(items); b=''
    for i,s in enumerate(items):
        x=2+i*(w+gap); b+=rc(x,2,w,h,(fills or ['#fff']*n)[i],L,2,9)+tx(x+w/2,2+h/2+sz*.36,s,sz)
        if under: b+=tx(x+w/2,h+22,under[i],13,'#222')
    return svg(n*(w+gap)-gap+4,h+(30 if under else 4),b)
def cards(list_):  # [(başlık, satır, satır)]
    w=170; b=''
    for i,c in enumerate(list_):
        x=2+i*(w+16); h=30+22*(len(c)-1)+10
        b+=rc(x,2,w,h,TA,T,2,10)+tx(x+w/2,24,c[0],14,G)
        for j,s in enumerate(c[1:]): b+=tx(x+w/2,48+22*j,s,13,'#222')
    return svg(len(list_)*(w+16)-12,max(30+22*(len(c)-1)+14 for c in list_),b)
def screen(title,rows,w=300):
    h=34+28*len(rows)+8; b=rc(2,2,w,h,'#f7f9ff',L,2,14)+path(f'M2 34V16a14 14 0 0 1 14-14H{w-12}a14 14 0 0 1 14 14V34Z',L,L)+tx(w/2+2,23,title,13,'#fff')
    for i,(a,c) in enumerate(rows):
        y=34+28*i; b+=tx(16,y+20,a,13,'#222','start',400)+tx(w-12,y+20,c,13,L,'end')
        if i: b+=ln(12,y+2,w-8,y+2,'#c9d0ea',1)
    return svg(w+4,h+4,b)
def bars(labels,vals,ymax=None,ylab='',w=360,h=190,show=True,colors=None,ticks=None):
    ymax=ymax or max(vals); x0,y0=46,h-28; H=h-52; b=ln(x0,y0,w-4,y0)+ln(x0,y0,x0,14)+tx(x0-4,11,ylab,11,'#222','start')
    for t in (ticks or sorted(set(vals))):
        y=y0-H*t/ymax; b+=ln(x0,y,w-4,y,'#c9d0ea',1,'4 4')+tx(x0-7,y+4,t,11,'#222','end')
    s=(w-x0-10)/len(vals)
    for i,(n,v) in enumerate(zip(labels,vals)):
        x=x0+10+i*s; b+=rc(x,y0-H*v/ymax,s*.55,H*v/ymax,(colors or [T]*len(vals))[i],L,1.5)+tx(x+s*.27,y0+18,n,11.5,'#222')
    return svg(w,h,b)
def venn(vals,names=('A','B'),w=300):
    b=rc(2,2,w-4,166,'#fff',GR,1.5,8)+ci(112,90,68,'rgba(30,63,216,.10)')+ci(188,90,68,'rgba(255,138,31,.16)',G)
    b+=tx(64,24,names[0],14)+tx(236,24,names[1],14,G)
    for x,v in zip((78,150,222,278),vals): b+=tx(x,95 if x<270 else 156,v,16,'#222')
    return svg(w,170,b)
def numline(a,b_,points,ticks=(),segs=(),w=460):
    X=lambda v:30+(v-a)*(w-70)/(b_-a); s=ln(6,36,w-12,36,'#222',2)+path(f'M{w-4} 36l-12-5v10z','#222','#222',1)
    for p,q in segs: s+=ln(X(p),36,X(q),36,T,6)
    for v,l in ticks: s+=ln(X(v),30,X(v),42,'#222',1.5)+tx(X(v),62,l,13,'#222')
    for v,l in points: s+=ci(X(v),36,6,M)+tx(X(v),22,l,14)
    return svg(w,70,s)
def table(rows):
    return '<table class="vt">'+''.join('<tr>'+''.join(f'<{"th" if j==0 or i==0 else "td"}>{c}</{"th" if j==0 or i==0 else "td"}>' for j,c in enumerate(r))+'</tr>' for i,r in enumerate(rows))+'</table>'
def geo(P,polys=(),segs=(),circles=(),arcs=(),right=(),texts=(),dots=(),lab=None,H=190,W=420,hide=()):
    xs=[p[0] for p in P.values()]; ys=[p[1] for p in P.values()]
    for c,r in circles: xs+=[P[c][0]-r,P[c][0]+r]; ys+=[P[c][1]-r,P[c][1]+r]
    k=min((W-60)/max(max(xs)-min(xs),1e-9),(H-44)/max(max(ys)-min(ys),1e-9))
    w=(max(xs)-min(xs))*k+60; h=(max(ys)-min(ys))*k+44
    S=lambda p:((p[0]-min(xs))*k+30,(max(ys)-p[1])*k+22)
    N=lambda n:S(P[n] if isinstance(n,str) else n)
    b=''
    for c,r in circles: x,y=N(c); b+=ci(x,y,r*k,'#fff6ec')
    for names,f in polys: b+=pg([N(n) for n in names],f)
    for s in segs:
        p,q=N(s[0]),N(s[1]); b+=ln(*p,*q,GR if len(s)>2 else L,1.8,'6 4' if len(s)>2 else '')
    for v,p,q,l in arcs:
        o,u,z=N(v),N(p),N(q); a1=math.atan2(u[1]-o[1],u[0]-o[0]); a2=math.atan2(z[1]-o[1],z[0]-o[0])
        d=(a2-a1)%(2*math.pi); sw=1
        if d>math.pi: d=2*math.pi-d; sw=0
        r=20; m=a1+(d/2 if sw else -d/2)
        b+=path(f'M{o[0]+r*math.cos(a1):.1f} {o[1]+r*math.sin(a1):.1f}A{r} {r} 0 0 {sw} {o[0]+r*math.cos(a2):.1f} {o[1]+r*math.sin(a2):.1f}',s=G,k=1.8)
        rr=r+17 if d>0.6 else r+30
        b+=tx(o[0]+rr*math.cos(m),o[1]+rr*math.sin(m)+4,l,13,G)
    for v,p,q in right:
        o,u,z=N(v),N(p),N(q)
        e=lambda t:((t[0]-o[0])/math.dist(t,o)*11,(t[1]-o[1])/math.dist(t,o)*11)
        a,c=e(u),e(z); b+=path(f'M{o[0]+a[0]:.1f} {o[1]+a[1]:.1f}l{c[0]:.1f} {c[1]:.1f}l{-a[0]:.1f} {-a[1]:.1f}',s=L,k=1.4)
    for n in dots: x,y=N(n); b+=ci(x,y,3.5,L)
    cx=sum(N(n)[0] for n in P)/len(P); cy=sum(N(n)[1] for n in P)/len(P)
    for n in P:
        if n in hide: continue
        x,y=N(n)
        if lab and n in lab: dx,dy=lab[n]
        else:
            d=math.hypot(x-cx,y-cy) or 1; dx,dy=(x-cx)/d*15,(y-cy)/d*15
        b+=tx(x+dx,y+dy+5,n,14)
    for pos,s,*o in texts:
        x,y=N(pos); dx,dy=o[0] if o else (0,0); b+=tx(x+dx,y+dy+5,s,13,G)
    return svg(round(w),round(h),b)

# ---------- deneme ----------
def fmt(v):
    if isinstance(v,str): return v
    v=F(v).limit_denominator(10000)
    s=str(abs(v.numerator)) if v.denominator==1 else (f'{float(abs(v)):g}'.replace('.',',') if v.denominator in (2,4,5,10) else f'{abs(v.numerator)}/{v.denominator}')
    return ('−' if v<0 else '')+s

class Exam:
    def __init__(s,no,level,color,seed):
        s.no,s.level,s.color=no,level,color; s.Q=[]; r=random.Random(seed)
        while True:
            k=list('ABCDE'*8); r.shuffle(k)
            if not any(k[i]==k[i+1]==k[i+2] for i in range(38)) and sum(k[i]==k[i+1] for i in range(39))<=6: break
        s.key=k; s.r=r
    def add(s,konu,text,ask,ans,sol,fig='',wrong=None,step=1,opts=None,geo=False,expect=None,show=None):
        i=len(s.Q); k='ABCDE'.index(s.key[i])
        if expect is not None: assert ans==expect or (not isinstance(ans,str) and math.isclose(float(ans),float(expect))),(s.no,i+1,'hesap',ans,expect)
        if opts is not None:            # metin şıkları: 4 yanlış
            assert len(opts)==4 and ans not in opts and len(set(opts))==4,(s.no,i+1,ans,opts)
            o=list(opts); o.insert(k,ans); o=[str(x) for x in o]
        else:
            d=F(ans).limit_denominator(10000); step=F(step).limit_denominator(1000)
            def side(sign,n):
                c=sorted({F(w).limit_denominator(10000) for w in (wrong or []) if (F(w).limit_denominator(10000)-d)*sign>0},key=lambda w:abs(w-d))[:n]
                j=1
                while len(c)<n and j<80:
                    w=d+sign*j*step; j+=1
                    if w not in c and (w>0 or d<=0): c.append(w)
                return c
            lo=side(-1,k); assert len(lo)==k or d>0,(s.no,i+1)
            if len(lo)<k:               # pozitif kalacak yeterli küçük değer yok: adımı küçült
                lo=[d*F(j,k+1) for j in range(1,k+1)]
                assert all(x.denominator==1 for x in lo) or d.denominator>1,(s.no,i+1,'küçük şık yok',d,k)
            vals=sorted(lo)+[d]+sorted(side(1,4-k)); assert len(set(vals))==5
            o=[(show or fmt)(v) for v in vals]
        s.Q.append(dict(konu=konu,text=text,fig=fig,ask=ask,o=o,h=s.key[i],sol=sol,geo=geo))
    def oncul(s,konu,text,items,true,sol,ask='ifadelerinden hangileri doğrudur?',fig='',geo=False):
        ALL=[('Yalnız I',{1}),('Yalnız II',{2}),('Yalnız III',{3}),('I ve II',{1,2}),('I ve III',{1,3}),('II ve III',{2,3}),('I, II ve III',{1,2,3})]
        i=len(s.Q); k='ABCDE'.index(s.key[i]); j=[v for _,v in ALL].index(set(true))
        lo=min(k,j); lo=max(lo,4-(6-j)); before=s.r.sample(range(j),lo); after=s.r.sample(range(j+1,7),4-lo)
        o=[ALL[x][0] for x in sorted(before+[j]+after)]; h='ABCDE'[sorted(before+[j]+after).index(j)]
        body=text+'<div class="onc">'+''.join(f'<div><b>{a}.</b> {b}</div>' for a,b in zip(('I','II','III'),items))+'</div>'
        s.Q.append(dict(konu=konu,text=body,fig=fig,ask=ask,o=o,h=h,sol=sol,geo=geo))

    def build(s):
        assert len(s.Q)==40,len(s.Q)
        name=f'TYT Matematik Denemesi {s.no}'
        css=open('/home/claude/deneme/stil.css').read()
        head=f'<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="ust-yazi" content="TYT Matematik • Deneme {s.no}"><link rel="stylesheet" href="file:///home/claude/pdf/kaynak/sablon.css"><style>{css}</style>'
        def block(i):
            q=s.Q[i]; t=q['text'] if q['text'].startswith('<p') else f'<p>{q["text"]}</p>'
            return (f'<section class="q{" g" if q["geo"] else ""}"><div class="n">{i+1}</div><div class="b">{t}'
              +(f'<div class="f">{q["fig"]}</div>' if q['fig'] else '')+f'<p class="a">{q["ask"]}</p><div class="o">'
              +''.join(f'<span><i>{c}</i>{v}</span>' for c,v in zip('ABCDE',q['o']))+'</div><div class="bos"></div></div></section>')
        pages=''.join('<div class="pg"><div class="qs">'+block(i)+block(i+1)+'</div></div>' for i in range(0,40,2))
        key=''.join('<tr>'+''.join(f'<th>{a+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{s.Q[a+j]["h"]}</td>' for j in range(10))+'</tr>' for a in range(0,40,10))
        pages+=(f'<div class="son"><div class="baslik-kutusu kisa"><img class="logo-tam" src="{LOGO}"><div><h1>Cevap Anahtarı ve Kısa Çözümler</h1><div class="alt">{name}</div></div></div>'
          f'<table class="anahtar">{key}</table>'+''.join(f'<div class="s"><b>{i+1}. ({q["h"]})</b> <em>{q["konu"]}</em> — {q["sol"]}</div>' for i,q in enumerate(s.Q))+'</div>')
        d=f'/home/claude/deneme/d{s.no}'; os.makedirs(d,exist_ok=True)
        open(d+'/s.html','w').write(head+pages)
        # kapak
        lv=['Kolay','Orta','Zor']; dots=''.join(f'<span class="{"on" if x==s.level else ""}">{x}</span>' for x in lv)
        art=svg(600,250,
            ''.join(ci(300,125,r,'none',s.color,1.2) for r in (62,90,120)),
            pg([(96,205),(210,205),(96,50)],A,L,2.5),path('M96 189h16v16',s=L),
            rc(420,52,104,104,TA,T,2.5,4),ci(472,104,52,'none',G,2),ln(420,156,524,52,G,2,'6 5'),
            tx(300,158,str(s.no),104,s.color),
            tx(210,40,'π',34,T),tx(398,226,'√x',30,L),tx(45,110,'Σ',34,G),tx(560,205,'%',34,L),tx(215,238,'a² + b²',20,L),tx(400,36,'x ≤ 7',20,G))
        kapak=(head+f'<style>:root{{--v:{s.color}}}</style><div class="kpk"><img src="{LOGO}"><div class="ust2">TEMEL YETERLİLİK TESTİ</div><h1>TYT<br>Matematik<br>Denemesi</h1>'
          f'<div class="art">{art}</div><div class="sev">{dots}</div><div class="bil"><div><b>40</b>soru</div><div><b>60</b>dakika</div><div><b>30 + 10</b>matematik + geometri</div></div>'
          '<div class="ad"><span>Adı Soyadı:</span></div><div class="ad iki"><span>Sınıf:</span><span>No:</span><span>Tarih:</span></div>'
          '<div class="ab">Cevap anahtarı ve kısa çözümler son sayfalardadır.<br>mustafaktoriyel.com</div></div>')
        open(d+'/k.html','w').write(kapak)
        open(d+'/pr.js','w').write("""const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:702,height:1000}});
await p.goto('file://'+__dirname+'/s.html');await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>JSON.stringify({bos:[...document.querySelectorAll('.bos')].map((e,i)=>[i+1,Math.round(e.getBoundingClientRect().height)]).filter(a=>a[1]<25),
tasma:[...document.querySelectorAll('.q')].map((e,i)=>[i+1,e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth]).filter(a=>a[1]>1||a[2]>1),
genis:[...document.querySelectorAll('.f')].filter(e=>e.scrollWidth>e.clientWidth+1).length})));
await p.goto('file://'+__dirname+'/k.html');await p.pdf({path:__dirname+'/k.pdf',format:'A4',printBackground:true});await b.close()})()""")
        env=dict(os.environ,NODE_PATH='/opt/node-tools/node_modules')
        subprocess.check_call(['node',d+'/pr.js'],env=env)
        subprocess.check_call(['python3','/home/claude/pdf/kaynak/bas.py',d+'/s.html',d+'/s.pdf'])
        out=f'/home/claude/deneme/{name}.pdf'
        subprocess.check_call(['pdfunite',d+'/k.pdf',d+'/s.pdf',out])
        json.dump([{k:q[k] for k in ('konu','text','ask','o','h','sol')} for q in s.Q],open(d+'/q.json','w'),ensure_ascii=False,indent=0)
        print(out,''.join(q['h'] for q in s.Q))
