from itertools import combinations
from functools import lru_cache
from math import gcd
from time import perf_counter_ns
from statistics import median
import random,json
def bits(m):
    while m:a=m&-m;yield a;m^=a
P1=[[0,12,16,20,34,41,60,87,93,94,95,101,105,113],[0,12,19,20,38,45,60,76,77,89,93,110],[0,12,20,31,55,60,74,82,93,95,106,109,111,112],[19,34,40,46,48,60,72,74,80,91,95,97,102],[2,6,21,40,43,48,60,72,79,80,94,95,101],[16,19,29,40,48,55,60,72,74,75,80,107,113],[7,13,33,37,49,55,60,65,71,110],[1,7,18,22,49,55,60,65,71,72,92,107,118],[8,14,43,49,55,60,65,71,75,86,99,110]]
P2=[[0,2,12,20,21,46,55,60,73,76,80,93,109],[0,1,12,19,20,27,33,56,60,91,93],[0,12,14,20,54,56,60,82,88,93,101,105],[7,11,21,26,40,48,60,72,80,95,113],[2,29,40,46,48,54,60,72,80,89,97,102],[5,11,18,23,40,43,48,60,64,72,80,82],[21,31,49,55,60,65,71,72,74,110,113,114],[4,8,15,49,55,60,65,71,74,78,111,113],[1,2,21,28,47,49,55,60,65,71,73]]
pts=[(i%11,i//11) for i in range(121)];sq=[x*x+y*y for x,y in pts];C={}
for i,j,k in combinations(range(121),3):
    x,y=pts[i];u,v=pts[j];w,z=pts[k];A=x*(v-z)+u*(z-y)+w*(y-v)
    if A:
        B=-(sq[i]*(v-z)+sq[j]*(z-y)+sq[k]*(y-v));D=sq[i]*(u-w)+sq[j]*(w-x)+sq[k]*(x-u);F=-(A*sq[i]+B*x+D*y)
    else:B=v-y;D=x-u;F=-B*x-D*y
    g=gcd(gcd(A,B),gcd(D,F))
    if next(t for t in (A,B,D,F) if t)<0:g=-g
    h=(A//g,B//g,D//g,F//g);C[h]=C.get(h,0)|(1<<i)|(1<<j)|(1<<k)
E={sum(q) for m in C.values() if m.bit_count()>=4 for q in combinations(bits(m),4)}
assert len(E)==95670
def residual(ids):
    s=sum(1<<i for i in ids);assert all(s&e!=e for e in E)
    blocked=s
    for e in E:
        q=e&~s
        if q and not q&(q-1):blocked|=q
    V=list(bits(((1<<121)-1)&~blocked));n=len(V);idx={a:i for i,a in enumerate(V)};av=sum(V)
    es={sum(1<<idx[a] for a in bits(e&~s)) for e in E if e&~(s|av)==0}
    keep=set()
    for e in sorted(es,key=lambda e:(e.bit_count(),e)):
        q=(e-1)&e
        while q and q not in keep:q=(q-1)&e
        if not q:keep.add(e)
    return n,tuple(sorted(keep))

P3=[
[0,2,12,20,34,43,49,60,85,91,93,118],
[0,12,20,21,35,60,64,75,91,93,98,100],
[0,12,20,32,33,38,60,93,94,100,118],
[7,22,35,40,48,60,72,78,80,104,111],
[5,11,19,40,41,42,48,60,72,80,98],
[11,23,40,48,60,72,78,80,104,113,118],
[6,10,12,49,55,60,65,71,97,98,99],
[14,49,55,60,65,70,71,99,107,116,117],
[12,49,50,55,60,65,71,94,102,116]]
print(27)
for i,p in enumerate((P1,P2,P3)):
    for x in p:
        n,es=residual(x);print(i,n,len(es),*es)
