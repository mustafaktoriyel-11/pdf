from tlib import *
R=sp.Rational; Mx=sp.Matrix
say=lambda v:v if isinstance(v,str) else (str(v) if (v:=sp.sympify(v)).is_Integer or not v.is_Rational else '{%s|%s}'%(v.p,v.q) if v>0 else '-{%s|%s}'%(-v.p,v.q)).replace('-','−')
def M(rows,det=False):     # HTML matris ya da determinant
    if isinstance(rows,sp.MatrixBase): rows=rows.tolist()
    ks='border-radius:.5em;' if not det else ''
    return f'<span style="display:inline-grid;grid-template-columns:repeat({len(rows[0])},auto);column-gap:.75em;vertical-align:middle;border-left:1.6px solid;border-right:1.6px solid;{ks}padding:1px .45em;line-height:1.35;text-align:center;margin:0 2px">'+''.join(f'<span>{say(v)}</span>' for r in rows for v in r)+'</span>'
Dt=lambda rows:M(rows,True)
def sm(x0,y0,rows,w=34,h=28,c=K,hl=(),sz=16,det=False,bg='#f7dfe5'):   # SVG matris; sol üst köşe
    n,m=len(rows),len(rows[0]); W,H=w*m,h*n; b=''
    for i,j in hl: b+=rc(x0+j*w+2,y0+i*h+2,w-4,h-4,bg,'none',0,5)
    if det: b+=ln(x0,y0-2,x0,y0+H+2,c,2.2)+ln(x0+W,y0-2,x0+W,y0+H+2,c,2.2)
    else: b+=path(f'M{x0+7} {y0-3}Q{x0-6} {y0+H/2} {x0+7} {y0+H+3}',s=c,k=2.2)+path(f'M{x0+W-7} {y0-3}Q{x0+W+6} {y0+H/2} {x0+W-7} {y0+H+3}',s=c,k=2.2)
    for i,r in enumerate(rows):
        for j,v in enumerate(r): b+=tx(x0+j*w+w/2,y0+i*h+h/2+sz*.36,str(v).replace('-','−'),sz,c)
    return b
class TestM(Test2):
    def qm(s,m,ans,pool,coz,fig='',ask=''):
        ans=Mx(ans); pool=[Mx(p) for p in pool]; H=pool+[ans]; assert len(pool)==4 and all(H[i]!=H[j] for i in range(5) for j in range(i)),m
        s.Q.append((T(m),fig,T(ask),list(range(5)),lambda i:[T(M(z)) for z in pool[:i]+[ans]+pool[i:]],T(coz)))
    def qs(s,m,ans,pool,coz,fig='',ask=''):       # sözlü şıklar
        assert len(set(pool+[ans]))==5; s.Q.append((T(m),fig,T(ask),list(range(5)),lambda i:[T(z) for z in pool[:i]+[ans]+pool[i:]],T(coz)))
    def qc(s,m,ans,dog,pool,coz,fig='',ask=''):     # sırasız matematik şıkları (karmaşık sayı vb.)
        chk(ans,dog); H=[oku(p) for p in pool]+[oku(ans)]; assert len(H)==5 and all(not esit(H[i],H[j]) for i in range(5) for j in range(i)),m
        s.Q.append((T(m),fig,T(ask),list(range(5)),lambda i:[T(z) for z in pool[:i]+[ans]+pool[i:]],T(coz)))
Sg=lambda a,b='∞':f'<span style="white-space:nowrap">∑<span style="display:inline-block;vertical-align:middle;font-size:.68em;line-height:1.2;text-align:left;margin:0 3px 0 2px">{b}<br>{a}</span></span>'
Pr=lambda a,b='n':Sg(a,b).replace('∑','∏')
def tablo(x0,y0,rows,w=34,h=28,c=K,sz=15,bas=True,hl=()):   # kenarlıklı tablo; ilk satır/sütun başlık
    b=''
    for i,r in enumerate(rows):
        for j,v in enumerate(r): b+=rc(x0+j*w,y0+i*h,w,h,'#f7dfe5' if bas and (i==0 or j==0) else ('#fff0c9' if (i,j) in hl else '#fff'),'#d9a3b1',1.2)+tx(x0+j*w+w/2,y0+i*h+h/2+sz*.36,str(v),sz,D if bas and (i==0 or j==0) else c)
    return b
def taban(n,b):
    r=''
    while n: r='0123456789ABCDEF'[n%b]+r; n//=b
    return r or '0'
bs=lambda n,b:f'({taban(n,b) if isinstance(n,int) else n})<sub>{b}</sub>'
def par(p,fx,fy,a,b,c=K,k=2.6,n=120):     # parametrik eğri
    q=[(fx(a+(b-a)*i/n),fy(a+(b-a)*i/n)) for i in range(n+1)]; p.b+=path('M'+' L'.join(f'{p.X(u):.1f} {p.Y(v):.1f}' for u,v in q),s=c,k=k); return p
def ekle(z,*t): return z.replace('</svg>',''.join(yz(*i) for i in t)+'</svg>')
def et(O,A,B,t): return (A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t)
def kes(A,B,C,Q):      # AB ile CQ kesişimi
    (a,b),(c,d),(e,f),(g,h)=A,B,C,Q; D_=(a-c)*(f-h)-(b-d)*(e-g); u=a*d-b*c; v=e*h-f*g; return ((u*(e-g)-(a-c)*v)/D_,(u*(f-h)-(b-d)*v)/D_)
