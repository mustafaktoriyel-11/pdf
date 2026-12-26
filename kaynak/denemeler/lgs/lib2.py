import lib
from lib import *
W1,W2='#8a6a3c','#d9b98c'
S=svg
def dim(x1,y1,x2,y2,s,dx=0,dy=0,c=G):
    a=math.atan2(y2-y1,x2-x1); p,q=-math.sin(a)*5,math.cos(a)*5
    return ln(x1,y1,x2,y2,c,1.5)+ln(x1-p,y1-q,x1+p,y1+q,c,1.5)+ln(x2-p,y2-q,x2+p,y2+q,c,1.5)+tx((x1+x2)/2+dx,(y1+y2)/2+dy,s,14,c)
def ground(x1,x2,y): return ln(x1,y,x2,y,'#777',2)+''.join(ln(x,y,x-7,y+8,'#aaa',1.2) for x in range(int(x1)+10,int(x2)+1,18))
def arrow(x1,y1,x2,y2,c=L,k=2.5):
    a=math.atan2(y2-y1,x2-x1); f=lambda t:(x2-10*math.cos(a+t),y2-10*math.sin(a+t))
    return ln(x1,y1,x2-6*math.cos(a),y2-6*math.sin(a),c,k)+pg([(x2,y2),f(.45),f(-.45)],c,c,1)
def grid(x0,y0,nx,ny,u): return ''.join(ln(x0+i*u,y0,x0+i*u,y0+ny*u,'#d5dbf0',1) for i in range(nx+1))+''.join(ln(x0,y0+i*u,x0+nx*u,y0+i*u,'#d5dbf0',1) for i in range(ny+1))
def ang(o,a1,a2,r,l='',rr=None,c=G):   # derece, matematik yönü
    f=lambda a,R:(o[0]+R*math.cos(math.radians(a)),o[1]-R*math.sin(math.radians(a)))
    p,q=f(a1,r),f(a2,r); m=f((a1+a2)/2,rr or r+18)
    return path(f'M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {int(abs(a2-a1)>180)} 0 {q[0]:.1f} {q[1]:.1f}',s=c,k=2)+(tx(m[0],m[1]+5,l,14,c) if l else '')
def rt(o,a,b,k=11):
    u=lambda t:((t[0]-o[0])/math.dist(t,o)*k,(t[1]-o[1])/math.dist(t,o)*k); p,q=u(a),u(b)
    return path(f'M{o[0]+p[0]:.1f} {o[1]+p[1]:.1f}l{q[0]:.1f} {q[1]:.1f}l{-p[0]:.1f} {-p[1]:.1f}',s=L,k=1.4)
def wedge(cx,cy,r,a1,a2,f,s='#fff'):
    g=lambda a:(cx+r*math.cos(math.radians(a)),cy-r*math.sin(math.radians(a))); p,q=g(a1),g(a2)
    return path(f'M{cx} {cy}L{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {int(a2-a1>180)} 0 {q[0]:.1f} {q[1]:.1f}Z',f,s,2)
def person(x,y,h=46,c=M): return ci(x,y-h+7,7,c,c,1)+path(f'M{x-8} {y-h*.3}V{y-h+22}a8 8 0 0 1 16 0V{y-h*.3}Z',c,c,1)+ln(x-4,y-h*.3,x-4,y,c,5)+ln(x+4,y-h*.3,x+4,y,c,5)
def axes(x0,y0,x1,y1,xl,yl): return ln(x0,y0,x1,y0)+ln(x0,y0,x0,y1)+tx(x0+8,y1+2,yl,13,L,'start')+tx(x1+6,y0+5,xl,13,L,'start')
def vt(rows): return table(rows)

CSS=open('/home/claude/deneme/stil.css').read()+'''.dort .o{grid-template-columns:repeat(4,1fr)}body{font-size:15px;line-height:1.55}.f{margin:6px 0 11px}.o>span{font-size:14px;padding:6px}.o>span.uz{font-size:11.5px;gap:4px;padding:7px 4px}.q{padding-top:14px}.f svg{zoom:.88;max-width:640px}.vt{font-size:14px}.vt td,.vt th{padding:6px 18px}
.s{font-size:12px}
.kp2{width:210mm;height:296.5mm;position:relative;overflow:hidden;background:#fff}.kp2 .ic{padding:15mm 18mm 0}.kp2 .ic>img{height:17mm}
.kp2 h1{font-size:60px;line-height:1.08;margin:15mm 0 0;color:#0b1a7a;letter-spacing:-1.5px}.kp2 .sv{margin-top:6mm;font-size:21px;font-weight:700;color:var(--v)}
.kp2 .ar{position:absolute;left:0;top:121mm;width:210mm;height:126mm}.kp2 .ar svg{width:210mm;height:126mm;display:block}
.kp2 .alt2{position:absolute;left:18mm;right:18mm;bottom:11mm;display:flex;justify-content:space-between;align-items:flex-end;font-size:14px;color:#1B2147}.kp2 .alt2 div{line-height:1.7}.kp2 .yz span{display:inline-block;border-bottom:1.4px solid #555;width:62mm;margin-left:6px}.kp2 b{color:#0b1a7a}'''
class Ex(Exam):
    def __init__(s,no,level,color,seed): s.no,s.level,s.color=no,level,color; s.Q=[]; s.r=random.Random(seed)
    def pick(s,ok):
        c={k:sum(q['h']==k for q in s.Q) for k in 'ABCDE'}; last=[q['h'] for q in s.Q[-2:]]
        ok=[k for k in ok if not(len(last)==2 and last[0]==last[1]=='ABCDE'[k])]
        return min(ok,key=lambda k:(c['ABCDE'[k]]+(1 if last and last[-1]=='ABCDE'[k] else 0),s.r.random()))
    def q(s,konu,text,ask,ans,sol,fig='',o=None,step=1,expect=None,geo=False,pre='',wrong=(),fix=False):
        """o: metin şıkları (4 yanlış); sayısalda step ile dizi, wrong ile özel çeldirici. fix: o sırası korunur (5 şık)"""
        if expect is not None: assert ans==expect or math.isclose(float(ans),float(expect)),(len(s.Q)+1,ans,expect)
        if fix: opts=list(o); h='ABCDE'[opts.index(ans)]
        elif o: assert len(o)==4 and ans not in o; k=s.pick(range(5)); opts=list(o); opts.insert(k,ans); h='ABCDE'[k]
        else:
            d=F(ans).limit_denominator(1000); st=F(step).limit_denominator(1000); w=[F(x).limit_denominator(1000) for x in wrong]
            low=sorted({x for x in w if x<d}|{d-st*j for j in range(1,5) if d-st*j>0},key=lambda x:(x not in w,d-x))
            k=s.pick(range(0,min(4,len(low))+1)); lo=sorted(low[:k])
            hi=sorted({x for x in w if x>d}|{d+st*j for j in range(1,5)},key=lambda x:(x not in w,x-d))[:4-k]
            v=lo+[d]+sorted(hi); assert len(set(v))==5; opts=[pre+fmt(x) for x in v]; h='ABCDE'[k]
        s.Q.append(dict(konu=konu,text=text,fig=fig,ask=ask,o=opts,h=h,sol=sol,geo=geo))
    def onc(s,konu,text,items,true,sol,ask='ifadelerinden hangileri kesinlikle doğrudur?',fig=''):
        s.key=['ABCDE'[s.r.randrange(5)]]*41; s.oncul(konu,text,items,true,sol,ask,'')
        if fig: s.Q[-1]['text']=s.Q[-1]['text'].replace('<div class="onc">','<div class="f">'+fig+'</div><div class="onc">')
    def cover(s):
        r=random.Random(40+s.no); u=100; V=s.color; pal=['#1e3fd8','#ff8a1f',V,'#e6eaff','#fff1e3','#0b1a7a']+getattr(s,'EK',[]); b=''
        for j in range(5):
            for i in range(9):
                x,y=i*u,j*u; f,g=r.sample(pal,2)
                if 5<=i<=7 and 1<=j<=3: continue
                b+=f'<rect x="{x}" y="{y}" width="{u+.5}" height="{u+.5}" fill="{f}"/>'
                t=r.randrange(7)
                if t==0: b+=path(f'M{x} {y}h{u}a{u} {u} 0 0 1-{u} {u}z',g,g,0)
                if t==1: b+=path(f'M{x+u} {y+u}h-{u}a{u} {u} 0 0 1 {u}-{u}z',g,g,0)
                if t==2: b+=ci(x+50,y+50,34,g,g,0)
                if t==3: b+=pg([(x,y+u),(x+u,y+u),(x+u,y)],g,g,0)
                if t==4: b+=ci(x+50,y+50,30,'none',g,12)
                if t==5: b+=path(f'M{x} {y+50}a50 50 0 0 1 100 0z',g,g,0)+path(f'M{x} {y+u}a50 50 0 0 1 100 0z',g,g,0)
                if t==6: b+=pg([(x,y),(x+u,y),(x+50,y+50)],g,g,0)+pg([(x,y+u),(x+u,y+u),(x+50,y+50)],g,g,0)
        b+=f'<rect x="500" y="100" width="300" height="300" fill="{V}"/>'+tx(650,345,s.no,270,'#fff')
        return f'<svg viewBox="0 0 900 500" preserveAspectRatio="xMidYMid slice">{b}</svg>'
    def build(s):
        N=getattr(s,'N',40); assert len(s.Q)==N,len(s.Q)
        name=f'{getattr(s,"SN","TYT")} Matematik Denemesi {s.no}'
        head=f'<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="ust-yazi" content="{getattr(s,'SN','TYT')} Matematik • Deneme {s.no}"><link rel="stylesheet" href="file:///home/claude/pdf/kaynak/sablon.css"><style>{CSS}</style>'
        def block(i):
            q=s.Q[i]
            return (f'<section class="q{" dort" if len(q["o"])==4 else ""}{" g" if q["geo"] else ""}{" sade" if getattr(s,"SN","") and "<svg" not in q["fig"]+q["text"] else ""}"><div class="n">{i+1}</div><div class="b">'+(q['text'] if '<div' in q['text'] or q['text'].startswith('<p') else f'<p>{q["text"]}</p>')
              +(f'<div class="f">{q["fig"]}</div>' if q['fig'] else '')+f'<p class="a">{q["ask"]}</p><div class="o'+(' gen' if q.get('genis') else '')+(' tek' if q.get('tek') else '')+'">'+''.join(f'<span{chr(32)+"class=uz" if max(len(re.sub("<[^>]+>","",x)) for x in q["o"])>10 else ""}><i>{c}</i>{v}</span>' for c,v in zip('ABCDE',q['o']))+'</div><div class="bos"></div></div></section>')
        pages=''.join('<div class="pg"><div class="qs">'+block(i)+block(i+1)+'</div></div>' for i in range(0,N,2))
        key=''.join('<tr>'+''.join(f'<th>{a+j+1}</th>' for j in range(min(10,N)))+'</tr><tr>'+''.join(f'<td>{s.Q[a+j]["h"]}</td>' for j in range(min(10,N)))+'</tr>' for a in range(0,N,10))
        pages+=(f'<div class="son"><div class="baslik-kutusu kisa"><img class="logo-tam" src="{LOGO}"><div><h1>Cevap Anahtarı ve Kısa Çözümler</h1><div class="alt">{name}</div></div></div><table class="anahtar">{key}</table>'
          +''.join(f'<div class="s"><b>{i+1}. ({q["h"]})</b> <em>{q["konu"]}</em> — {q["sol"]}</div>' for i,q in enumerate(s.Q))+'</div>')
        pages+='''<script>document.querySelectorAll('.q').forEach(q=>{const b=q.querySelector('.bos'),v=[...q.querySelectorAll('.f svg')];if(!v.length)return;const W=Math.max(...v.map(e=>+e.getAttribute('width')));let z=Math.min(.88,640/W);const fit=()=>v.forEach(e=>e.style.zoom=z);fit();
while(z<1.3&&b.getBoundingClientRect().height>78&&W*(z+.03)<640){z+=.03;fit()}})</script>'''
        d=f'/home/claude/deneme/{getattr(s,"SN","TYT")[0].lower().replace("t","d")}{s.no}'; os.makedirs(d,exist_ok=True); open(d+'/s.html','w').write(getattr(s,'tema',str)(head+pages))
        open(d+'/k.html','w').write(getattr(s,'tema',str)(head+f'<style>:root{{--v:{s.color}}}</style><div class="kp2"><div class="ic"><img src="{LOGO}"><h1>{getattr(s,"SN","TYT")} Matematik<br>Denemesi {s.no}</h1><div class="sv">{getattr(s,"SURE","40 soru • 60 dakika")}</div></div><div class="ar">{s.cover()}</div>'
          '<div class="alt2"><div class="yz">Ad Soyad:<span></span><br>Tarih:<span></span></div><div style="text-align:right"><b>'+getattr(s,"DAG","30 matematik, 10 geometri")+'</b><br>mustafaktoriyel.com</div></div></div>'))
        open(d+'/pr.js','w').write("""const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:702,height:1000}});
await p.goto('file://'+__dirname+'/s.html');await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>JSON.stringify({bos:[...document.querySelectorAll('.bos')].map((e,i)=>[i+1,Math.round(e.getBoundingClientRect().height)]).filter(a=>a[1]<14||a[1]>190),
tasma:[...document.querySelectorAll('.q')].map((e,i)=>[i+1,e.querySelector('.b').scrollHeight-e.querySelector('.b').clientHeight,e.querySelector('.b').scrollWidth-e.querySelector('.b').clientWidth]).filter(a=>a[1]>1||a[2]>1),
sik:[...document.querySelectorAll('.o span')].map((e,i)=>[Math.floor(i/5)+1,e.scrollWidth-e.clientWidth]).filter(a=>a[1]>1),
svg:[...document.querySelectorAll('.q')].flatMap((q,i)=>[...q.querySelectorAll('.f svg')].flatMap(v=>{const V=v.getBoundingClientRect();return [...v.querySelectorAll('text')].filter(t=>{const r=t.getBoundingClientRect();return r.left<V.left-1||r.right>V.right+1||r.top<V.top-2||r.bottom>V.bottom+2}).map(t=>(i+1)+':'+t.textContent)}))})));
await p.goto('file://'+__dirname+'/k.html');await p.pdf({path:__dirname+'/k.pdf',format:'A4',printBackground:true});await b.close()})()""")
        subprocess.check_call(['node',d+'/pr.js'],env=dict(os.environ,NODE_PATH='/opt/node-tools/node_modules'))
        subprocess.check_call(['python3','/home/claude/pdf/kaynak/bas.py',d+'/s.html',d+'/s.pdf'])
        out=f'/home/claude/deneme/{name}.pdf'; subprocess.check_call(['pdfunite',d+'/k.pdf',d+'/s.pdf',out])
        json.dump([{k:q[k] for k in ('konu','text','ask','o','h','sol')} for q in s.Q],open(d+'/q.json','w'),ensure_ascii=False,indent=0)
        k=''.join(q['h'] for q in s.Q); print(out,k,{c:k.count(c) for c in 'ABCDE'})
