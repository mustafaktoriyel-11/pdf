from lib2 import *
class Lg(Ex):
    SN='LGS'; SURE='20 soru • 40 dakika'; DAG='8. sınıf matematik'; N=20; EK=['#5EEAD4']
    HR={'#0b1a7a':'#00525F','#1e3fd8':'#007A91','#e6eaff':'#daf3f6','#eef1ff':'#e4f4f7','#c9d0ea':'#b4dde4','#cdd4ee':'#b9dbe1','#9aa5d0':'#a9d6de','#4a5280':'#476970','#d5dbf0':'#cfe6ea','#8a93b8':'#7a9da5','#1b2147':'#10343B','rgba(30,63,216,':'rgba(0,122,145,'}
    TEMA='<meta name="tema" content="lgs"><style>:root{--lacivert:#00525F;--mavi:#007A91;--zemin:#fbfeff;--kenar:#d3eef1;--mz1:#ecf9fb;--mz2:#daf3f6;--sol:#2f6b75}.dort .o.gen{grid-template-columns:1fr 1fr}.dort .o.tek{grid-template-columns:1fr}.dort .o.gen>span{font-size:13px;gap:9px;padding:5px 9px 5px 5px;white-space:normal}.vt.by{font-size:17px}.vt.by td,.vt.by th{padding:10px 24px}.o .frac{font-size:12.5px;line-height:1.1}.baslik-kutusu{background:linear-gradient(135deg,#fbfeff,#ecf9fb)}</style>'
    def tema(s,h):
        for a,b in s.HR.items(): h=re.sub(re.escape(a),b,h,flags=re.I)
        return h.replace('</style>','</style>'+s.TEMA,1)
    def p(s,konu,text,ask,o,ans,sol,fig='',geo=False):
        o=[str(x) for x in o]; assert len(o)==4 and len(set(o))==4; s.Q.append(dict(konu=konu,text=text if text.startswith('<') else ''.join(f'<p>{t}</p>' for t in text.split('\n')),fig=fig,ask=ask,o=o,h='ABCD'[o.index(str(ans))],sol=sol,geo=geo)); m_=max(len(re.sub('<[^>]+>','',x)) for x in o); s.Q[-1]['genis']=m_>17; s.Q[-1]['tek']=m_>34
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789-')
def fr(a,b): return f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
def val(s):
    s=str(s).replace('−','-').replace('°','')
    m=re.match(r'<span class="frac"><span>(\d+)</span><span>(\d+)',s)
    if m: return int(m[1])/int(m[2])
    m=re.fullmatch(r'([\d,]+)·10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)',s)
    if m: return float(m[1].replace(',','.'))*10**int(m[2].translate(SUP))
    m=re.fullmatch(r'(\d+)([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)',s)
    if m: return int(m[1])**int(m[2].translate(SUP))
    m=re.fullmatch(r'(\d*)√(\d+)',s)
    if m: return int(m[1] or 1)*math.sqrt(int(m[2]))
    if re.fullmatch(r'-?[\d,]+',s): return float(s.replace(',','.'))
    return None
class Lgs(Lg):
    """k(): havuz = ans dışındaki çeldiriciler (öncelik sırasıyla); sayısalsa küçükten büyüğe dizilir, doğru şık dengeli dağılır"""
    def k(s,konu,text,ask,ans,pool,sol,fig='',geo=False,fix=False):
        ans=str(ans); pool=[str(x) for x in pool]; assert ans not in pool and len(set(pool))==len(pool)>=3,(konu,ans,pool)
        v=[val(x) for x in pool+[ans]]; num=None not in v and not fix
        if num:
            assert len(set(round(x,12) for x in v))==len(v),(konu,ans,pool)
            lo=[x for x in pool if val(x)<val(ans)]; hi=[x for x in pool if val(x)>val(ans)]; ok=range(max(0,3-len(hi)),min(3,len(lo))+1)
        else: ok=range(4)
        ok=list(ok); mk=(lambda i:sorted(lo[:i]+[ans]+hi[:3-i],key=val)) if num else (lambda i:pool[:i]+[ans]+pool[i:3])
        if not hasattr(s,'Z'): s.Z={}
        s.Z[len(s.Q)]=(ok,mk,ans); s.p(konu,text,ask,mk(ok[0]),ans,sol,fig,geo)
    def build(s):
        R_=random.Random(11*s.no); best=None; sabit={i:'ABCD'.index(q['h']) for i,q in enumerate(s.Q) if i not in s.Z}
        for _ in range(60000):
            a=[sabit[i] if i in sabit else R_.choice(s.Z[i][0]) for i in range(len(s.Q))]
            c=sum((a.count(k)-len(a)/4)**2 for k in range(4))+3*sum(a[i]==a[i+1]==a[i+2] for i in range(len(a)-2))
            if best is None or c<best[0]: best=(c,a)
            if c==0: break
        for i,(ok,mk,ans) in s.Z.items(): q=s.Q[i]; q['o']=mk(best[1][i]); q['h']='ABCD'[best[1][i]]; assert q['o'][best[1][i]]==ans and len(set(q['o']))==4
        super().build()
def pie(cx,cy,r,acs,cols,labs=(),k=.62,sz=13):
    a=90; b=''
    for i,d in enumerate(acs):
        b+=wedge(cx,cy,r,a-d,a,cols[i%len(cols)],'#fff'); m=math.radians(a-d/2)
        if labs: 
            for j,t in enumerate(str(labs[i]).split('|')): b+=tx(cx+r*k*math.cos(m),cy-r*k*math.sin(m)+4+(j-.5*str(labs[i]).count('|'))*15,t,sz,'#10343B')
        a-=d
    return b
PC=['#9ed9e3','#ffc27a','#c9ecd6','#ffe49a','#e3d3f3']
def graf(x0,y0,w,h,xm,ym,xl,yl,xt=(),yt=()):
    X=lambda v:x0+v*w/xm; Yy=lambda v:y0-v*h/ym
    b=ln(x0,y0,x0+w+18,y0)+ln(x0,y0,x0,y0-h-18)+path(f'M{x0+w+24} {y0}l-9 -4v8z',L,L,1)+path(f'M{x0} {y0-h-24}l-4 9h8z',L,L,1)+tx(x0+w+30,y0+5,xl,12.5,L,'start')+tx(x0+9,y0-h-16,yl,12.5,L,'start')+tx(x0-9,y0+17,'0',12)
    for v in xt: b+=ln(X(v),y0-4,X(v),y0+4)+tx(X(v),y0+19,v,12.5)
    for v in yt: b+=ln(x0-4,Yy(v),x0+4,Yy(v))+tx(x0-9,Yy(v)+4,v,12.5,L,'end')
    return b,X,Yy
def ekn(u,x0,y0,n):   # koordinat düzlemi: -n..n
    X=lambda v:x0+v*u; Yy=lambda v:y0-v*u; b=grid(X(-n),Yy(n),2*n,2*n,u)
    b+=ln(X(-n)-8,y0,X(n)+8,y0)+ln(x0,Yy(-n)+8,x0,Yy(n)-8)+tx(X(n)+18,y0+5,'x',14)+tx(x0+12,Yy(n)-6,'y',14)+tx(X(1),y0+15,'1',11.5)+tx(x0-9,Yy(1)+4,'1',11.5)
    return b,X,Yy
def kesik(x,y,w,h,f='none'): return rc(x,y,w,h,f,L,1.8).replace('/>',' stroke-dasharray="6 5"/>')
