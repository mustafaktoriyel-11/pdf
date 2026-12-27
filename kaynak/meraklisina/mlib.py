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
Sg=lambda a,b='∞':f'∑<span style="display:inline-block;vertical-align:middle;font-size:.68em;line-height:1.2;text-align:left;margin:0 3px 0 2px">{b}<br>{a}</span>'
