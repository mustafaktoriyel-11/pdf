#!/usr/bin/env python3
"""TYT Geometri - Özel Üçgenler Yeni Nesil Test: bağımsız doğrulama.
Her soru koordinatlı kurulum/denklemle python'da çözülür (formül yerine mümkün olduğunca koordinat/kök bulma);
test.html'deki şık metinleri sayıya çevrilip tam olarak bir şıkkın doğru olduğu ve cevap anahtarının uyduğu denetlenir. Sonuç: 30/30."""
import math, os, re
from collections import Counter
H=math.hypot; R=math.radians; S3=math.sqrt(3)
def seg(a,b): return H(a[0]-b[0],a[1]-b[1])
def dl(p,a,b):  # noktanın doğruya uzaklığı
    return abs((b[0]-a[0])*(a[1]-p[1])-(a[0]-p[0])*(b[1]-a[1]))/seg(a,b)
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
def ang(v,p,q):  # v köşesinde p-v-q açısı (derece)
    a=math.atan2(p[1]-v[1],p[0]-v[0]);b=math.atan2(q[1]-v[1],q[0]-v[0])
    d=abs(a-b)%(2*math.pi); d=min(d,2*math.pi-d); return math.degrees(d)
def t1():
    x=root(lambda x:(3*x-2)-(x+6),0,100); return 2*(3*x-2)
def t2(): return area((0,12),(-5,0),(5,0))
def t3():
    b=root(lambda b:2*H(b,12)+2*b-36,0.1,100); return H(b,12)+b+12
def t4():
    h=root(lambda h:2*H(6,h)+12-32,0.1,100); return H(6,h)
def t5(): return H(17,8) if False else math.sqrt(17**2-8**2)
def t6(): return H(5,12)
def t7():
    h=math.sqrt(25**2-7**2); return area((0,h),(-7,0),(7,0))
def t8():
    y=root(lambda y:2*H(y,6)+2*y-36,0.1,100); return 2*y
def t9():
    # ikizkenar (taban/yükseklik oranı 3/4 yerine h bilinmiyor): h'yi PD=7, PE=5 olacak biçimde bul
    def f(h):
        b=0.75*h; A=(0,h);B=(-b,0);C=(b,0)
        # P'yi PD=7 olacak biçimde bul
        x=root(lambda x:dl((x,0),A,B)-7,-b,b); return dl((x,0),A,C)-5
    h=root(f,5,40); b=0.75*h; A=(0,h);B=(-b,0);C=(b,0)
    assert abs(f(h))<1e-9
    return dl(C,A,B)
def t10():
    A=(0,8);B=(-6,0);C=(6,0); v=[dl((x,0),A,B)+dl((x,0),A,C) for x in (-4,-2,0,3,5)]
    assert max(v)-min(v)<1e-9; return v[0]
def t11():
    def S(h): A=(0,h);B=(-15,0);C=(15,0); return dl((0,0),A,B)+dl((0,0),A,C)
    h=root(lambda h:S(h)-24,1,100); A=(0,h);B=(-15,0);C=(15,0)
    x=root(lambda x:dl((x,0),A,B)-10,-15,15); assert abs(dl((x,0),A,C)-14)<1e-9
    return area(A,B,C)
def t12(): return math.sqrt(8**2-4**2)
def t13():
    a=root(lambda a:math.sqrt(a*a-(a/2)**2)-7*S3,1,100); return 3*a
def t14():
    return root(lambda a:math.sqrt(a*a-(a/2)**2)-12,1,100)
def t15():
    A=(0,0);B=(10,0);y=math.sqrt(10**2-5**2);D=(5,y);C=(B[0]+D[0],B[1]+D[1])
    assert abs(seg(A,D)-10)<1e-9 and abs(seg(B,D)-10)<1e-9
    return seg(A,C)
def t16(): return area((0,0),(0,6),(math.sqrt(36-9),3))
def t17():
    a=root(lambda a:area((0,0),(a,0),(a/2,math.sqrt(a*a-a*a/4)))-36*S3,1,100); return 3*a
def t18():
    a=root(lambda a:math.sqrt(a*a-a*a/4)-6,1,100); return area((0,0),(a,0),(a/2,6))
def t19():
    a=12;h=math.sqrt(a*a-(a/2)**2);A=(a/2,h);B=(0,0);C=(a,0)
    m=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2)
    return area(A,B,C)-area(m(B,C),m(A,C),m(A,B))
def t20():
    a=8*S3;h=math.sqrt(a*a-a*a/4);A=(a/2,h);B=(0,0);C=(a,0)
    # P: BC'ye 3, CA'ya 4
    px=root(lambda x:dl((x,3),C,A)-4,0,a)
    P=(px,3); assert 0<px<a
    return dl(P,A,B)
def t21():
    def f(a):
        h=math.sqrt(a*a-a*a/4);A=(a/2,h);B=(0,0);C=(a,0);P=(0.5*a,0.3*h)
        return dl(P,B,C)+dl(P,C,A)+dl(P,A,B)-15
    a=root(f,1,100); h=math.sqrt(a*a-a*a/4); return area((0,0),(a,0),(a/2,h))
def t22():
    a=root(lambda a:area((0,0),(a,0),(a/2,math.sqrt(a*a-a*a/4)))-48*S3,1,100)
    h=math.sqrt(a*a-a*a/4);A=(a/2,h);B=(0,0);C=(a,0)
    # P=(px,py): dist(BC)=x, dist(CA)=2x, dist(AB)=3x ; py=x
    def g(x):
        py=x; px=root(lambda p:dl((p,py),A,B)-3*x,0,a); return dl((px,py),C,A)-2*x
    x=root(g,0.01,h/3); py=x; px=root(lambda p:dl((p,py),A,B)-3*x,0,a)
    assert abs(dl((px,py),C,A)-2*x)<1e-7
    return 3*x
def t23():
    L=8; t12=(0,L); t4=(L*math.sin(R(120)),L*math.cos(R(120))); return seg(t12,t4)
def t24():
    a=root(lambda a:0.5*a*a*math.sin(R(120))-27*S3,1,100)
    B=(a*math.cos(R(210)),a*math.sin(R(210)));C=(a*math.cos(R(330)),a*math.sin(R(330))); return seg(B,C)
def t25():
    b=root(lambda b:ang((0,0),(-b,-5),(b,-5))-120,0.1,100)
    return 2*H(b,5)+2*b
def t26():
    A=(6,6*S3);D=(3,0); return seg(A,D)
def t27():
    A=(0,0);B=(16,0)
    xc=root(lambda x:seg((x,0),B) if False else (H(x-16,math.sqrt(max(64-(x-8)**2,0)))-8),8,16)
    h=math.sqrt(64-(xc-8)**2) if False else math.sqrt(64-(16-xc)**2)
    D=(xc-8,h);C=(xc,h)
    assert abs(seg(A,D)-8)<1e-9 and abs(seg(C,B)-8)<1e-9 and abs(seg(D,C)-8)<1e-9
    return area(A,B,C,D)
def t28():
    B=(0,0);C=(6,0);A=(3,3*S3)
    d=root(lambda d:ang((3,-d),B,C)-120,0.01,50); D=(3,-d)
    assert abs(seg(D,B)-seg(D,C))<1e-9
    return seg(A,D)
def t29():
    big=area((0,0),(12,0),(6,6*S3)); small=area((0,0),(2,0),(1,S3)); return big/small
def t30():
    return area((0,0),(12,0),(6,6*S3))+area((0,0),(12,0),(6,math.sqrt(100-36)))
S={n:globals()['t%d'%n] for n in range(1,31)}
def val(txt):
    t=txt.strip().replace(',','.')
    t=re.sub(r'\s*(m²|cm²|m|cm)$','',t)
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
        hit=[i for i,x in enumerate(vals) if math.isclose(x,v,rel_tol=1e-9,abs_tol=1e-9)]
        assert len(hit)==1,(n,v,opts)
        assert len({round(x,6) for x in vals})==5,('yinelenen şık',n)
        assert vals==sorted(vals),('şıklar artan değil',n)
        key+='ABCDE'[hit[0]]
        if hk[n-1]==key[-1]: ok+=1
        else: print('anahtar uyuşmuyor',n,hk[n-1],key[-1])
    print(key,dict(sorted(Counter(key).items())),'ardışık 3:',any(key[i]==key[i+1]==key[i+2] for i in range(28)))
    print('%d/30'%ok)
