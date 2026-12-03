#!/usr/bin/env python3
"""Konu özetindeki örneklerin hesap kontrolü."""
import math
from fractions import Fraction as F
nd=lambda n:sum(1 for d in range(1,n+1) if n%d==0)
lcm=lambda *a:__import__('functools').reduce(lambda x,y:x*y//math.gcd(x,y),a)
assert nd(90)==12
assert nd(150)==12 and sum(1 for d in range(1,151) if 150%d==0 and d%2)==6 and 12-6==6
assert lcm(8,12,14)==168
assert math.gcd(84,126)==42 and (84//42)*(126//42)==6
assert 5*90==450 and lcm(15,20)==60
assert [a for a in range(10) if int('5%d47'%a)%3==0]==[2,5,8]
assert min(n for n in range(1,200) if n%4==3 and n%5==4)==19 and lcm(4,5)==20
f=lambda x:x*x-3*x; assert {f(x) for x in range(4)}=={-2,0}
g=lambda x:x**5-x; assert all(g(-x)==-g(x) for x in range(-5,6))
h=lambda x:x**4-3; assert all(h(-x)==h(x) for x in range(-5,6))
k=lambda x:x*x+x; assert any(k(-x)!=k(x) for x in range(1,5)) and any(k(-x)!=-k(x) for x in range(1,5))
assert (-1)**4==1**4 and len({3*x+1 for x in range(-9,10)})==19
assert F(5,4)*F(3,5)==F(3,4) and 2*F(1,2)==1
assert 84*F(3,7)==36
# grafik örneği (-2,2),(0,-1),(2,3),(4,1): max 3, min -1, f=2 çözümleri -2, 1.5, 3
P=[(-2,2),(0,-1),(2,3),(4,1)]
assert max(y for _,y in P)==3 and min(y for _,y in P)==-1
assert F(2)+F(1,2)*0==2 and -1+2*F(3,2)==2 and 3+(-1)*(3-2)==2
# kareli zemin (0,0),(4,1),(2,3) alanı 5 (testteki S23: (1,1),(7,3),(3,5) farklı)
assert abs(0*(1-3)+4*(3-0)+2*(0-1))/2==5
assert F(30,50)==F(3,5) and F(10,40)==F(1,4)
# sinüs-kosinüs-sinüslü alan örnekleri (testteki S22: 60/45/6√3; S23: 5-8-60°; S24: 10-8-150° ile farklı)
sd=lambda d:math.sin(math.radians(d)); cd=lambda d:math.cos(math.radians(d))
assert abs(8*sd(30)/sd(45)-4*math.sqrt(2))<1e-9
assert abs(7**2+8**2-2*7*8*cd(120)-169)<1e-9 and 7**2+8**2+7*8==169
assert abs(0.5*7*8*sd(120)-14*math.sqrt(3))<1e-9
assert abs(sd(120)-sd(60))<1e-12 and abs(sd(150)-sd(30))<1e-12 and abs(cd(120)+0.5)<1e-12 and abs(cd(150)+math.sqrt(3)/2)<1e-12
print('tamam')
