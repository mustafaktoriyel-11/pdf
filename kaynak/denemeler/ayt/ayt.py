import sys; sys.path.insert(0,'/home/claude/pdf/kaynak/soru-bankasi')
from lib2 import *
import lib2
from latex import cev as _cev
def cev(t): return _cev(t).replace('&lt;u&gt;','<u>').replace('&lt;/u&gt;','</u>')
MAT=open('/home/claude/pdf/kaynak/soru-bankasi/stil-mat.css').read().replace('.mfs .','.').replace('.mfs sup','sup').replace('.mfs sub','sub')
SA,MV='#ffd97a','#8fc0ff'; PE='#D6336C'
lib2.CSS+=MAT+'''
.mfs-k{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;font-size:.86em;line-height:1.3;margin:0 2px}.mfs-k>span:first-child{border-bottom:1.5px solid currentColor;padding:0 4px}
.m{white-space:nowrap}.f1{margin:6px 0 9px 22px;font-size:16px}.pr{display:inline-flex;align-items:center;gap:7px;vertical-align:middle}.pr>b{font-weight:400;font-size:46px;line-height:1;transform:scaleX(.7)}.pr>span{display:grid;grid-template-columns:auto auto;column-gap:26px;row-gap:3px}
.md{margin:4px 0 8px 22px}.s{font-size:11.7px!important;line-height:1.55!important;margin-bottom:-8px!important;padding-bottom:14px}.o>span{min-height:36px}.sade .b{font-size:17.5px;line-height:1.62}.sade .f1{font-size:19px;margin:9px 0 12px 24px}.sade .o{margin-top:5px}.o.gen{grid-template-columns:repeat(3,1fr)}.o.gen>span.uz{font-size:15px!important}.sade .o>span{font-size:16px;min-height:42px}.sade .o>span.uz{font-size:12px}.sade p{margin-bottom:9px}.sade .b>p:first-child{margin-top:4px}'''
def eg(fn,a,b,Xf,Yf,n=160): return 'M'+'L'.join(f'{Xf(x):.1f} {Yf(fn(x)):.1f}' for x in (a+(b-a)*i/n for i in range(n+1)))
def crv(fn,a,b,Xf,Yf,c=M,k=3): return path(eg(fn,a,b,Xf,Yf),s=c,k=k)
def fill(fn,a,b,Xf,Yf,c,g=None):
    g=g or (lambda x:0); u=eg(fn,a,b,Xf,Yf); v=eg(g,b,a,Xf,Yf); return path(u+'L'+v[1:]+'Z',c,'none',0)
def eks(ox,oy,x0,x1,y0,y1,o=True): return arrow(x0,oy,x1,oy,L,1.8)+arrow(ox,y0,ox,y1,L,1.8)+tx(x1+10,oy+5,'x',14)+tx(ox+13,y1+8,'y',14)+(tx(ox-10,oy+17,'O',13) if o else '')
class Ay(Ex):
    def __init__(s,no,color,geo0): s.geo0=geo0; super().__init__(no,'',color,1); s.J=json.load(open(f'/home/claude/pdf/kaynak/denemeler/ayt-matematik-deneme-{no}.json'))['sorular']
    def a(s,text,ask,o,chk,fig=''):
        """chk: bağımsız hesaplanan doğru şıkkın sırası (0-4)"""
        i=len(s.Q); j=s.J[i]; assert len(o)==5 and len(set(o))==5; assert 'ABCDE'[chk]==j['cevap'],(i+1,chk,j['cevap'])
        t=''.join(l if l.startswith('<') else f'<div class="f1">{cev(l[1:])}</div>' if l.startswith('@') else f'<p>{cev(l)}</p>' for l in text.split('\n'))
        s.Q.append(dict(konu=j['konu'],text=t,fig=fig,ask=cev(ask),o=[cev(x) for x in o],h=j['cevap'],sol=cev(j['cozum']),geo=i+1>=s.geo0))
from sympy import symbols,sqrt,Rational as R,limit,solve,integrate,diff,Abs,log,expand,Poly,simplify,oo
from math import gcd,comb,factorial
KR='#d93a3a'
def frs(*l): return [f'${"-" if v<0 else ""}\\dfrac{{{abs(F(v).numerator)}}}{{{F(v).denominator}}}$' if F(v).denominator>1 else f'${v}$' for v in map(F,l)]
def bul(l,v): return [i for i,x in enumerate(l) if abs(float(x)-float(v))<1e-9][0]
def onc(*l): return '<div class="onc">'+''.join(f'<div><b>{r}.</b> {cev(v)}</div>' for r,v in zip(('I','II','III'),l))+'</div>'
def md(*l): return '<div class="md">'+'<br>'.join(cev(v) for v in l)+'</div>'
def parca(ad,*l): return '<div class="f1">'+cev(ad)+' <span class="pr"><b style="font-size:'+str(24*len(l))+'px">{</b><span>'+''.join(f'<span>{cev(p)}</span><span>, {cev(q)}</span>' for p,q in l)+'</span></span></div>'
def tik(p,q,c=KR):
    mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2; t=math.atan2(q[1]-p[1],q[0]-p[0]); return ln(mx-7*math.sin(t),my+7*math.cos(t),mx+7*math.sin(t),my-7*math.cos(t),c,2.4)
def kes(p,q,r,s):
    d=(q[0]-p[0])*(s[1]-r[1])-(q[1]-p[1])*(s[0]-r[0]); t=((r[0]-p[0])*(s[1]-r[1])-(r[1]-p[1])*(s[0]-r[0]))/d; return (p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1]))
def aci(o,p): return math.degrees(math.atan2(o[1]-p[1],p[0]-o[0]))%360
def sh(P_): return abs(sum(P_[i][0]*P_[(i+1)%len(P_)][1]-P_[(i+1)%len(P_)][0]*P_[i][1] for i in range(len(P_))))/2
def krk(P,X,Y,c=M,k=3): return path('M'+'L'.join(f'{X(p):.1f} {Y(q):.1f}' for p,q in P),s=c,k=k)
def el(x,y,rx,ry,f='#fff',s=L,k=2.2): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{k}"/>'
