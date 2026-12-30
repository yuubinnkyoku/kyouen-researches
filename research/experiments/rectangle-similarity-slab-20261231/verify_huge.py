"""Independent 4D Ehrhart denominator and interpolation on a skew homothetic family."""
from fractions import Fraction as F
from itertools import combinations
from math import lcm,isqrt,comb
import json
from count import count,get_fan
# Primitive Gaussian template equal up to rotation/translation to the sphere-5 chiral shape.
# Difference from (1,2), divided by (1-i); gcd of resulting differences is a unit since one is 1.
P=[(0,0),(1,0),(-1,-2),(1,-3)] # (-3,-1)/(1-i)=-1-2i; (-2,-4)/(1-i)=1-3i
A,B=5,4
def vertices():
    cs=[]
    for x,y in P:
        for row,b in [((x,-y,1,0),A),((y,x,0,1),B)]:
            cs.extend([(row,b),(tuple(-t for t in row),0)])
    ver=set()
    for I in combinations(cs,4):
        m=[list(map(F,r))+[F(b)] for r,b in I]
        for i in range(4):
            j=next((j for j in range(i,4) if m[j][i]),None)
            if j is None:break
            m[i],m[j]=m[j],m[i];m[i]=[x/m[i][i] for x in m[i]]
            for j in range(4):
                if i!=j:m[j]=[u-m[j][i]*v for u,v in zip(m[j],m[i])]
        else:
            p=tuple(r[4] for r in m)
            if all(sum(t*v for t,v in zip(r,p))<=b for r,b in cs):ver.add(p)
    return len(ver),lcm(*(v.denominator for p in ver for v in p))

def enum(k):
    W=A*k+1;H=B*k+1
    long=max((x-z)**2+(y-t)**2 for (x,y),(z,t) in combinations(P,2))
    m=isqrt(((W-1)**2+(H-1)**2)//long)
    n=0
    for a in range(-m,m+1):
        for b in range(-m,m+1):
            if (a,b)==(0,0):continue
            xs=[a*x-b*y for x,y in P];ys=[a*y+b*x for x,y in P]
            n+=max(0,W-max(xs)+min(xs))*max(0,H-max(ys)+min(ys))
    return n
nv,d=vertices();assert (nv,d)==(24,30)
s=17;vs=[enum(s+d*i) for i in range(7)]
row=vs[:5];diff=[]
while row:diff.append(row[0]);row=[v-u for u,v in zip(row,row[1:])]
def ev(t):return sum(comb(t,i)*v for i,v in enumerate(diff) if t>=i)
assert [ev(i) for i in [5,6]]==vs[5:]
t=10**55+3;k=s+d*t;W=A*k+1;H=B*k+1
stats={'slabs':0,'residues':0}
v=count(get_fan(P),W,H,stats)
assert ev(t)==v
print(json.dumps(dict(template=P,vertices=nv,period_multiple=d,residue=s,enumerated=vs,differences=diff,W=str(W),H=str(H),count=str(v),**stats),indent=2))
