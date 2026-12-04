#!/usr/bin/env python3
"""TYT Geometri - Dik Üçgen ve Pisagor Yeni Nesil Test: bağımsız doğrulama.
Her soru koordinatlı kurulum/denklem ile python'da çözülür; test.html'deki şık metinleri sayıya çevrilip
tam olarak bir şıkkın doğru olduğu ve cevap anahtarının uyduğu denetlenir. Sonuç: 30/30."""
import math, os, re
from collections import Counter
H=math.hypot; R=math.radians
def seg(a,b): return H(a[0]-b[0],a[1]-b[1])
def dist_line(p,a,b):
    return abs((b[0]-a[0])*(a[1]-p[1])-(a[0]-p[0])*(b[1]-a[1]))/seg(a,b)
def root(f,lo,hi):
    for _ in range(200):
        m=(lo+hi)/2
        if f(lo)*f(m)<=0: hi=m
        else: lo=m
    return (lo+hi)/2
def t1(): return math.sqrt(10**2-6**2)
def t2(): return (15+20)-seg((0,15),(20,0))
def t3(): return seg((0,0),(64,48))
def t4(): return math.sqrt(26**2-10**2)
def t5(): return 12*math.cos(R(30))
def t6(): return seg((0,0),(12,12))
def t7(): return 14*math.sqrt(2)*math.sin(R(45))
def t8(): return root(lambda x:(2*x+6)+(3*x-11)-90,-100,100)
def t9(): a,b=24,70; return a+b+H(a,b)
def t10(): return math.sqrt(25**2-20**2)+1.5
def t11():
    B=(-8,0);C=(18,0); y=root(lambda y:(B[0])*(C[0])+y*y,0,100)  # AB.AC=0, A=(0,y)
    return y
def t12():
    A=(0,0);B=(16,0);C=(0,12); return dist_line(A,B,C)
def t13(): return 9*math.sqrt(3)/math.sin(R(60))
def t14():
    x=root(lambda x:(2*x+15)+(x+15)-90,-100,100)
    # üçgen AHC: C = 90 - HAC ; ABH: BAH = 90 - B ; C = BAH
    return 90-(x+15)
def t15():
    b=2*math.sqrt(17**2-8**2)   # A=(0,0),C=(0,16),B=(b,0),D=(b/2,8)
    return 16+b+seg((b,0),(0,16))
def t16():
    B=(0,0);C=(18,0);xA=root(lambda x:(x*x+0)-0,0,1)  # placeholder
    xA=(12**2)/18                       # A=(xA,yA), |AB|=12 ve AB.AC=0 koşulundan
    yA=math.sqrt(12**2-xA**2); A=(xA,yA)
    assert abs((B[0]-A[0])*(C[0]-A[0])+(B[1]-A[1])*(C[1]-A[1]))<1e-9
    return C[0]-A[0]
def t17(): return seg((0,0),(20,21))
def t18(): return seg((0,0),(12,6))
def t19(): return seg((36*2.5,0),(0,48*2.5))
def t20(): return seg((-3,2),(9,-3))
def t21():
    A=(0,0);C=(16,12);m=(8,6);d=(C[0]-A[0],C[1]-A[1])
    # orta dikme: d.(P-m)=0 ; y=0 ve y=12 ile kesişim
    ex=m[0]+(d[1]*m[1])/d[0]; fx=m[0]-(d[1]*(12-m[1]))/d[0]
    return seg((ex,0),(fx,12))
def t22():
    A=(0,6);B=(-3,0); c=root(lambda c:(B[0]-A[0])*(c-A[0])+(B[1]-A[1])*(0-A[1]),0,100)
    return seg(A,(c,0))
def t23():
    h=9*math.sqrt(3); s=h/math.sin(R(60)); return s*h/2
def t24():
    D=(0,0);A=(10*math.cos(R(120)),10*math.sin(R(120)));C=(10,0);B=(-10,0)
    assert abs((B[0]-A[0])*(C[0]-A[0])+(B[1]-A[1])*(C[1]-A[1]))<1e-9
    return abs((B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]))/2
def t25():
    return dist_line((20,0),(0,0),(20,15))
def t26():
    B=(0,0);C=(14,0);x=(13**2-15**2+14**2)/28;y=math.sqrt(13**2-x**2)
    assert abs(seg((x,y),C)-15)<1e-9
    return 14*y/2
def t27():
    a=50; b2=(a*a+700)/2; c2=a*a-b2
    return b2/a-c2/a
def t28(): return root(lambda x:x*x+24**2-(x+8)**2,1,1000)
def t29():
    t=40/5; b,c=3*t,4*t; return b*c/40
def t30():
    A=(0,0);B=(10,0);e=math.sqrt(10**2-8**2);E=(e,8)
    # F: AF, BE'nin orta dikmesi üzerinde, x=10
    m=((B[0]+E[0])/2,(B[1]+E[1])/2);d=(E[0]-B[0],E[1]-B[1])
    fy=m[1]-d[0]*(10-m[0])/d[1]
    return seg(A,(10,fy))
S={n:globals()['t%d'%n] for n in range(1,31)}
def val(txt):
    m=re.fullmatch(r'(\d+(?:,\d+)?)?(?:√(\d+))? ?(?:m²|m|cm|km|°)?',txt.strip())
    assert m,txt
    c=float(m.group(1).replace(',','.')) if m.group(1) else 1.0
    return c*(math.sqrt(float(m.group(2))) if m.group(2) else 1.0)
if __name__=='__main__':
    here=os.path.dirname(os.path.abspath(__file__))
    html=open(os.path.join(here,'test.html'),encoding='utf-8').read()
    a=html[html.index('<table class="anahtar">'):html.index('<div class="cozumler">')]
    rows=re.findall(r'<tr>(.*?)</tr>',a,re.S)
    hk=''.join(''.join(re.findall(r'<td>([A-E])</td>',r)) for r in rows[1::2])
    key='';ok=0
    for n in range(1,31):
        blk=re.search(r'<span class="no">%d</span>.*?<div class="siklar">(.*?)</div></div>\n'%n,html,re.S).group(1)
        opts=re.findall(r'<div class="sik"><b>[A-E]\)</b> (.*?)</div>',blk)
        assert len(opts)==5,n
        v=S[n]();vals=[val(o) for o in opts]
        hit=[i for i,x in enumerate(vals) if math.isclose(x,v,rel_tol=1e-9,abs_tol=1e-9)]
        assert len(hit)==1,(n,v,opts)
        assert len({round(x,6) for x in vals})==5,('yinelenen şık',n)
        key+='ABCDE'[hit[0]]
        if hk[n-1]==key[-1]: ok+=1
        else: print('anahtar uyuşmuyor',n,hk[n-1],key[-1])
    print(key,dict(sorted(Counter(key).items())),'ardışık 3:',any(key[i]==key[i+1]==key[i+2] for i in range(28)))
    print('%d/30'%ok)
