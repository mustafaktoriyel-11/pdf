#!/usr/bin/env python3
"""TYT Geometri - Açıortay Yeni Nesil Test: bağımsız doğrulama.
Her soru koordinatlı kurulumla (açıortay doğrultusu, yansıma, dik iniş, kesişim noktaları) python'da çözülür; formül (oran teoremi)
yerine mümkün olduğunca doğrudan koordinat kullanılır. test.html'deki şık metinleri sayıya çevrilip tam olarak bir şıkkın doğru
olduğu, şıkların artan ve birbirinden farklı olduğu ve cevap anahtarının uyduğu denetlenir. Sonuç: 30/30."""
import math, os, re
from collections import Counter
R=math.radians
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,k): return (a[0]*k,a[1]*k)
def dist(a,b): return math.hypot(a[0]-b[0],a[1]-b[1])
def unit(v): L=math.hypot(*v); return (v[0]/L,v[1]/L)
def mid(a,b): return ((a[0]+b[0])/2,(a[1]+b[1])/2)
def dl(p,a,b):  # noktanın doğruya uzaklığı
    return abs((b[0]-a[0])*(a[1]-p[1])-(a[0]-p[0])*(b[1]-a[1]))/dist(a,b)
def foot(p,a,b):
    d=unit(sub(b,a)); t=(p[0]-a[0])*d[0]+(p[1]-a[1])*d[1]; return add(a,mul(d,t))
def refl(p,a,b): f=foot(p,a,b); return (2*f[0]-p[0],2*f[1]-p[1])
def lint(p,d,q,e):
    det=d[0]*(-e[1])-d[1]*(-e[0]); t=((q[0]-p[0])*(-e[1])-(q[1]-p[1])*(-e[0]))/det; return add(p,mul(d,t))
def angle(v,p,q):
    a=math.atan2(p[1]-v[1],p[0]-v[0]);b=math.atan2(q[1]-v[1],q[0]-v[0]); d=abs(a-b)%(2*math.pi); return math.degrees(min(d,2*math.pi-d))
def area(*pts):
    s=0
    for i in range(len(pts)):
        x1,y1=pts[i];x2,y2=pts[(i+1)%len(pts)]; s+=x1*y2-x2*y1
    return abs(s)/2
def root(f,lo,hi):
    flo=f(lo)
    for _ in range(300):
        m=(lo+hi)/2
        if flo*f(m)<=0: hi=m
        else: lo=m; flo=f(lo)
    return (lo+hi)/2
def tri(a,b,c):  # a=BC, b=CA, c=AB ; B orijin
    B=(0.0,0.0);C=(float(a),0.0);x=(c*c+a*a-b*b)/(2*a);return (x,math.sqrt(c*c-x*x)),B,C
def tri_ang(A,Bd,a=10.0):
    Cd=180-A-Bd; c=a*math.sin(R(Cd))/math.sin(R(A)); b=a*math.sin(R(Bd))/math.sin(R(A)); return tri(a,b,c)
def bis_in(A,B,C): return lint(A,add(unit(sub(B,A)),unit(sub(C,A))),B,sub(C,B))
def bis_out(A,B,C): return lint(A,sub(unit(sub(B,A)),unit(sub(C,A))),B,sub(C,B))
def incenter(A,B,C):
    a=dist(B,C);b=dist(C,A);c=dist(A,B); return ((a*A[0]+b*B[0]+c*C[0])/(a+b+c),(a*A[1]+b*B[1]+c*C[1])/(a+b+c))
def t1():
    x=root(lambda x:(3*x-4)-(x+6),0,50)
    phi=R(30);P=(10,0);U=(math.cos(phi),math.sin(phi));W=(math.cos(phi),-math.sin(phi))   # kollar: P simetrik -> uzaklıklar eşit
    assert abs(dl(P,(0,0),U)-dl(P,(0,0),W))<1e-9
    return x+6
def t2():
    phi=math.atan2(6,8); t=root(lambda t:t*math.cos(phi)-8,0.1,100)    # |OH|=8, |PK|=|PH|=t sin(phi)=6
    P=(t,0);U=(math.cos(phi),math.sin(phi)); assert abs(dl(P,(0,0),U)-6)<1e-9 and abs(dist((0,0),foot(P,(0,0),U))-8)<1e-9
    return dist((0,0),P)
def t3():
    phi=math.atan2(5,12); t=13.0; U=(math.cos(phi),math.sin(phi));W=(math.cos(phi),-math.sin(phi));P=(t,0)
    H=foot(P,(0,0),U);K=foot(P,(0,0),W); assert abs(dist(P,H)-5)<1e-9 and abs(dist((0,0),K)-12)<1e-9
    return area((0,0),H,P,K)
def t4():
    def f(a):
        A,B,C=tri(a,7,9);D=bis_in(A,B,C); return dl(D,A,B)-3
    a=root(f,4.0,9.0); A,B,C=tri(a,7,9);D=bis_in(A,B,C)
    assert abs(dl(D,A,C)-3)<1e-9; return area(A,B,C)
def t5():
    A,B,C=tri(24,20,12);D=bis_in(A,B,C); return dist(B,D)
def t6():
    def f(a):
        A,B,C=tri(a,10,14);return dist(B,bis_in(A,B,C))-7
    a=root(f,4.5,23.9); return a
def t7():
    def f(x):
        A,B,C=tri(3*x+1,21,14);D=bis_in(A,B,C); return dist(B,D)-(x+2)
    x=root(f,7.5,8.5); A,B,C=tri(3*x+1,21,14);D=bis_in(A,B,C); assert abs(dist(D,C)-(2*x-1))<1e-7; return dist(B,C)
def t8():
    def f(b):
        A,B,C=tri(15,b,30-b);return dist(B,bis_in(A,B,C))-9
    b=root(f,10.01,19.9); return b
def t9():
    A,B,C=tri(8,8,12);E=bis_out(A,B,C); return dist(C,E)
def t10():
    A,B,C=tri(6,15,10);E=bis_out(A,B,C); return dist(B,E)
def t11():
    A,B,C=tri(12,8,16);D=bis_in(A,B,C);E=bis_out(A,B,C); return dist(D,E)
def t12():
    def f(c):
        A,B,C=tri(8,9,c);E=bis_out(A,B,C);return dist(B,E)-20
    c=root(f,9.01,16.9); A,B,C=tri(8,9,c);E=bis_out(A,B,C); assert abs(dist(C,E)-12)<1e-7; return c
def t13():
    vals=[]
    for Bd in (30,45,35):
        A,B,C=tri_ang(50,Bd);E=bis_out(A,B,C); vals.append(angle(A,C,E))
    assert max(vals)-min(vals)<1e-9; return vals[0]
def t14():
    D=(0.0,0.0);E=(15.0,0.0);A=(5.4,7.2);B=(-15.0,0.0);C=(5.0,0.0)
    assert abs(bis_in(A,B,C)[0])<1e-9 and abs(bis_out(A,B,C)[0]-15)<1e-9 and abs(dist(A,D)-9)<1e-9 and abs(dist(A,E)-12)<1e-9
    assert abs(angle(A,D,E)-90)<1e-9; return dist(D,E)
def t15():
    def f(A):
        a,b,c=tri_ang(A,30); return angle(bis_out(a,b,c),a,b)-28
    A_=root(f,30,80); a,b,c=tri_ang(A_,30); return angle(c,a,b)
def t16():
    A,B,C=tri_ang(80,40);D=bis_in(A,B,C); E=lint(A,unit(sub(A,B)),C,sub(D,A)); return angle(C,E,B)
def t17():
    def f(b):
        A,B,C=tri(10,b,9);D=bis_in(A,B,C);E=lint(A,unit(sub(A,B)),C,sub(D,A));return dist(A,E)-6
    b=root(f,1.5,9.0); A,B,C=tri(10,b,9);D=bis_in(A,B,C); return dist(B,D)
def t18():
    vals=[]
    for a in (16,18,20):
        A,B,C=tri(a,15,10);D=bis_in(A,B,C)
        E=lint(D,unit(sub(C,A)),A,unit(sub(B,A)));F=lint(D,unit(sub(B,A)),A,unit(sub(C,A)))
        vals.append(dist(A,E)+dist(E,D)+dist(D,F)+dist(F,A))
    assert max(vals)-min(vals)<1e-9; return vals[0]
def t19():
    O=(0.0,0.0);U=(math.cos(R(60)),math.sin(R(60)));M=mul(U,9);b=(math.cos(R(30)),math.sin(R(30)))
    N=lint(M,b,(0,0),(1,0)); assert N[0]<0 and abs(dist(O,N)-9)<1e-9; return dist(M,N)
def t20():
    vals=[]
    for a in (9,12,14):
        A,B,C=tri(a,15,7);D=bis_in(A,B,C);H=foot(B,A,D);K=refl(B,A,D)
        assert abs(angle(A,K,C))<1e-6 and dist(A,K)<dist(A,C); vals.append(dist(H,mid(B,C)))
    assert max(vals)-min(vals)<1e-9; return vals[0]
def t21():
    ang=2*math.asin(6/10); A=(0.0,0.0);B=(10*math.cos(-ang/2-math.pi/2),10*math.sin(-ang/2-math.pi/2));C=(10*math.cos(ang/2-math.pi/2),10*math.sin(ang/2-math.pi/2))
    assert abs(dist(B,C)-12)<1e-9 ; D=(0,-5.0);H=foot(B,A,D); return dist(A,H)
def t22():
    A,B,C=tri_ang(60,100);D=bis_in(A,B,C);K=refl(B,A,D); assert abs(angle(A,K,C))<1e-6; return angle(B,K,C)
def t23():
    vals=[]
    for a in (8,10,12):
        A,B,C=tri(a,9,14);D=bis_in(A,B,C);H=foot(B,A,D);K=refl(B,A,D)
        assert abs(angle(A,K,C))<1e-6 and dist(A,K)>dist(A,C); vals.append(dist(H,mid(B,C)))
    assert max(vals)-min(vals)<1e-9; return vals[0]
def t24():
    A,B,C=(2.5,6.5),(0.0,0.0),(10.0,0.0);I=incenter(A,B,C);r=dl(I,A,B); k=9/r
    A,B,C=[mul(p,k) for p in (A,B,C)];I=incenter(A,B,C)
    d=(dl(I,A,B),dl(I,B,C),dl(I,A,C)); assert max(d)-min(d)<1e-9
    x=root(lambda x:(2*x+1)-d[0],0,50); assert abs((3*x-3)-d[1])<1e-9; return d[2]
def t25():
    Bd=2*25;Cd=2*35;A,B,C=tri_ang(180-Bd-Cd,Bd);I=incenter(A,B,C)
    assert abs(angle(B,I,C)-25)<1e-9 and abs(angle(C,I,B)-35)<1e-9; return angle(A,B,I)
def t26():
    ph=math.asin(5/13);A=(0.0,0.0);I=(0.0,-13.0)
    B=(math.cos(-math.pi/2-ph),math.sin(-math.pi/2-ph));C=(math.cos(-math.pi/2+ph),math.sin(-math.pi/2+ph))
    assert abs(dl(I,A,B)-5)<1e-9 and abs(dl(I,A,C)-5)<1e-9
    return dist(A,foot(I,A,B))+dist(A,foot(I,A,C))
def t27():
    A=(0.0,6.0);B=(0.0,0.0);C=(8.0,0.0);D=bis_in(A,B,C); return dl(D,A,C)
def t28():
    A,B,C=tri(10,6,9);D=bis_in(A,B,C);E=bis_out(A,B,C); assert abs(angle(A,D,E)-90)<1e-9; return dist(A,mid(D,E))
def t29():
    def f(b):
        A,B,C=tri(15,b,12);return dist(B,bis_in(A,B,C))-6
    b=root(f,3.01,26.9); A,B,C=tri(15,b,12);assert abs(dist(bis_in(A,B,C),C)-9)<1e-7; return b
def t30():
    vals=[]
    for b in (5,6,7):
        def f(c):
            A,B,C=tri(16,b,c);return dist(B,bis_in(A,B,C))-12
        c=root(f,max(16-b,0)+1e-3,b+15.99); A,B,C=tri(16,b,c);E=bis_out(A,B,C); vals.append(dist(C,E))
    assert max(vals)-min(vals)<1e-6; return vals[0]
S={n:globals()['t%d'%n] for n in range(1,31)}
def val(txt):
    t=txt.strip().replace(',','.')
    t=re.sub(r'\s*(m²|cm²|m|cm|°)$','',t)
    t=re.sub(r'(\d)\s*√(\d+)',r'\1*sqrt(\2)',t); t=re.sub(r'√(\d+)',r'sqrt(\1)',t)
    return float(eval(t,{'sqrt':math.sqrt}))
if __name__=='__main__':
    here=os.path.dirname(os.path.abspath(__file__))
    html=open(os.path.join(here,'test.html'),encoding='utf-8').read()
    a=html[html.index('<table class="anahtar">'):html.index('<div class="cozumler">')]
    rows=re.findall(r'<tr>(.*?)</tr>',a,re.S)
    hk=''.join(''.join(re.findall(r'<td>([A-E])</td>',r)) for r in rows[1::2])
    assert len(hk)==30
    key='';ok=0
    for n in range(1,31):
        blk=re.search(r'<span class="no">%d</span>.*?<div class="siklar"[^>]*>(.*?)</div></div>\n'%n,html,re.S).group(1)
        opts=re.findall(r'<div class="sik"><b>[A-E]\)</b> (.*?)</div>',blk)
        assert len(opts)==5,n
        v=S[n]();vals=[val(o) for o in opts]
        hit=[i for i,x in enumerate(vals) if math.isclose(x,v,rel_tol=1e-9,abs_tol=1e-7)]
        assert len(hit)==1,(n,v,opts)
        assert len({round(x,6) for x in vals})==5,('yinelenen şık',n)
        assert vals==sorted(vals),('şıklar artan değil',n)
        key+='ABCDE'[hit[0]]
        if hk[n-1]==key[-1]: ok+=1
        else: print('anahtar uyuşmuyor',n,hk[n-1],key[-1])
    print(key,dict(sorted(Counter(key).items())),'ardışık 3:',any(key[i]==key[i+1]==key[i+2] for i in range(28)))
    print('%d/30'%ok)
