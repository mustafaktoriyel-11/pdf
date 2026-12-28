"""Meraklısına Türev: ortak araçlar. Şıklar ve cevaplar yazıldığı gibi sympy'ye çevrilip kontrol edilir."""
from mk import *
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication
x,y=sp.symbols('x y',real=True); E=sp.E
import sys as _s,os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'..','ortak')); from sinir import sinirli
It=lambda a,b:sinirli('∫',a,b)
us=lambda s:f'<sup>{s}</sup>'
def ts(s,u,son=''): return f'{s}<tspan dy="-6" font-size="10">{u}</tspan><tspan dy="6">{son or "&#8203;"}</tspan>'
def _den(s,i):          # s[i]=='(' -> kapanışın sonrası
    n=0
    for j in range(i,len(s)):
        n+={'(':1,')':-1}.get(s[j],0)
        if n==0: return j+1
    raise ValueError(s)
FN='arcsin|arccos|arctan|sin|cos|tan|cot|ln'
def _cev(e):
    o='';i=0
    while i<len(e):
        m=re.match(rf'({FN})(\*\*\(\d\))? ?',e[i:])
        if m and not(o and o[-1].isalpha()):
            i+=m.end()
            if e[i]=='(': j=_den(e,i); a='('+_cev(e[i+1:j-1])+')'
            else: k=re.match(r'\d*\.?\d*(?:pi|[a-z])?(?:\*\*\([^)]*\))?',e[i:]); a='('+k[0]+')'; j=i+k.end()
            o+=f'({ {"ln":"log","arcsin":"asin","arccos":"acos","arctan":"atan"}.get(m[1],m[1])}{a}){m[2] or ""}'; i=j
        else: o+=e[i]; i+=1
    return o
def oku(s):
    e=s.replace('−','-').replace('·','*').replace('π','pi').replace('∞','oo').replace('&nbsp;',' ')
    e=re.sub(r'(\d),(\d)',r'\1.\2',e)
    for a,b in(('²','2'),('³','3'),('⁴','4'),('⁵','5'),('⁶','6')): e=e.replace(a,f'**({b})')
    e=re.sub(r'<sup>(.*?)</sup>',r'**(\1)',e); e=re.sub(r'\{([^{}|]*)\|([^{}|]*)\}',r'((\1)/(\2))',e)
    e=re.sub(r'\|([^|]+)\|',r'(\1)',e)
    e=re.sub(r'√(\d+|[a-z])',r'√(\1)',e).replace('√','sqrt')
    e=re.sub(r'(?<![a-zA-Zçğışöü])i(?![a-zA-Zçğışöü])','I',e); o=_cev(e)
    o=o.replace('xy','x*y'); o=re.sub(r'(?<![a-z])e(?![a-z])','E',o)
    return parse_expr(o,local_dict={'x':x,'y':y,'E':sp.E},transformations=standard_transformations+(implicit_multiplication,))
NOK=[(.31,1.7),(.73,.6),(.52,2.3)]
def esit(a,b):
    a,b=sp.sympify(a),sp.sympify(b)
    if a.is_infinite or b.is_infinite: return a==b
    if not(a.free_symbols|b.free_symbols): return abs(sp.N(a-b,30))<1e-15
    return all(abs(complex(sp.N((a-b).subs({x:u,y:v}),20)))<1e-12 for u,v in NOK)
def chk(s,g): assert esit(oku(s),g),(s,oku(s),g); return s
def chi(s,g): assert s.endswith(' + C') and esit(sp.diff(oku(s[:-4]),x),g),(s,g); return s
def bi(f,a,b): return sp.simplify(sp.integrate(f,(x,a,b)))
def lim(f,a,yon='+'): return sp.limit(f,x,a) if a in(sp.oo,-sp.oo) else sp.limit(f,x,a,yon)
def d(f,a=None,n=1): r=sp.diff(f,x,n); return r if a is None else sp.simplify(r.subs(x,a))
def kap(F,a=None,b=None):   # F(x,y)=0 -> y'
    r=-sp.diff(F,x)/sp.diff(F,y)
    if a is None: return r
    assert sp.simplify(F.subs({x:a,y:b}))==0,(F,a,b); return sp.simplify(r.subs({x:a,y:b}))
def ss(*q): return [(s,(c if g is None else (chi if c.endswith(' + C') else chk)(c,g))) for s,c,g in q]
class Test2(Test):
    def q(s,m,ans,dog,pool,coz,fig='',ask=''):
        C=ans.endswith(' + C'); O_=(lambda z:sp.diff(oku(z[:-4]),x)) if C else oku   # belirsiz integral: şıkların türevi karşılaştırılır
        v=[O_(p) for p in pool]; a=O_(ans); assert esit(a,dog),(m,ans,a,dog); H=v+[a]
        for i in range(len(H)):
            for j in range(i): assert not esit(H[i],H[j]),(m,'aynı şık',H[i],H[j])
        if any(h.free_symbols for h in H):
            assert len(pool)==4,m; okk=list(range(5)); mk=lambda i:[T(z) for z in pool[:i]+[ans]+pool[i:]]
        else:
            f=lambda z:float(sp.N(oku(z))); P=sorted(pool,key=f); lo=[p for p in P if f(p)<f(ans)]; hi=[p for p in P if f(p)>f(ans)]
            okk=list(range(max(0,4-len(hi)),min(4,len(lo))+1)); assert okk and len(P)>=4,(m,len(lo),len(hi))
            mk=lambda i:[T(z) for z in (lo[len(lo)-i:] if i else [])+[ans]+hi[:4-i]]
        s.Q.append((T(m),fig,T(ask),okk,mk,T(coz)))
def bitir(yol,ad,grp='Türev'):
    h=open(yol,encoding='utf-8').read(); em=min(1,38/len(ad)); em2=min(1,37/(len(ad)+7))
    for a,b in(('Meraklısına Trigonometri<br>'+ad+' – Test</h1>',f'Meraklısına {grp}<br><span style="font-size:{em2:.2f}em;white-space:nowrap">{ad} – Test</span></h1>'),('Meraklısına Trigonometri<br>'+ad+'</h1>',f'Meraklısına {grp}<br><span style="font-size:{em:.2f}em;white-space:nowrap">{ad}</span></h1>'),('Meraklısına Trigonometri • ',f'Meraklısına {grp} • '),('Meraklısına • Trigonometri"',f'Meraklısına • {grp}"')): h=h.replace(a,b)
    h=h.replace('HOSPİTAL','HOSPITAL'); assert 'Meraklısına Trigonometri' not in h; h=h.replace('</style></head>','sup{font-size:.68em;line-height:0;vertical-align:.45em}sub{font-size:.72em;line-height:0}</style></head>')
    open(yol,'w',encoding='utf-8').write(h)
def cikti(O,t,idd,ad,grp='Türev'):
    k='https://pdf.mustafaktoriyel.com/k/meraklisina-'+idd
    O.yaz(idd+'-konu-ozeti.html',k+'-konu-ozeti/'); bitir(idd+'-konu-ozeti.html',ad,grp); assert len(t.Q)==20; t.yaz(idd+'-test.html',k+'-test/',40); bitir(idd+'-test.html',ad,grp)
class Pl:                # grafik: W×H piksel, x ve y aralığı
    def __init__(s,W,H,xr,yr,eksen=(0,0),ad=('x','y'),pay=(30,20)):
        s.W,s.H,s.xr,s.yr,s.pay=W,H,xr,yr,pay; s.X=lambda v:pay[0]+(v-xr[0])/(xr[1]-xr[0])*W; s.Y=lambda v:pay[1]+(yr[1]-v)/(yr[1]-yr[0])*H
        X,Y=s.X,s.Y; a,b=eksen
        s.b=ln(X(xr[0])-8,Y(b),X(xr[1])+10,Y(b),'#444',1.2)+ln(X(a),Y(yr[0])+6,X(a),Y(yr[1])-10,'#444',1.2)+tx(X(xr[1])+20,Y(b)+5,ad[0],13,'#444')+tx(X(a)-11,Y(yr[1])-4,ad[1],13,'#444')
        s.y0=Y(b)
    def f(s,g,a,b,c=K,k=2.5): s.b+=egri(g,a,b,s.X,s.Y,c,k); return s
    def tg(s,a,v,m,L,L2=None,c=TR): L2=L if L2 is None else L2; s.b+=ln(s.X(a-L),s.Y(v-m*L),s.X(a+L2),s.Y(v+m*L2),c,2.5); return s
    def n(s,a,v,c=TR): s.b+=ci(s.X(a),s.Y(v),4.2,c,c); return s
    def l(s,a,v,m,dx=0,dy=0,c=TR,z=13,an='middle'): s.b+=tx(s.X(a)+dx,s.Y(v)+dy,m,z,c,an); return s
    def ks(s,a,v,a2,v2,c='#d8b48a'): s.b+=ln(s.X(a),s.Y(v),s.X(a2),s.Y(v2),c,1.4,'4 4'); return s
    def i(s,*q):
        for v,m in q: s.b+=ln(s.X(v),s.y0-4,s.X(v),s.y0+4,'#444',1.3)+tx(s.X(v),s.y0+18,m,12.5,'#444')
        return s
    def yaz(s,sag=0,w=None,sol=0): W=s.W+s.pay[0]+32+sag+sol; return svg((-sol,0,W,s.H+s.pay[1]+24),s.b,w or min(W,520))
def yz(x0,y0,m,c=D,z=14,an='start'): return tx(x0,y0,m,z,c,an)
