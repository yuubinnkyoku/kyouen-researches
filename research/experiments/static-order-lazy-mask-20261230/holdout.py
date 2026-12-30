#!/usr/bin/env python3
"""Outcome-blind holdout, fixed design: 36 greedily sampled 7x7 residuals; not 11x11."""
from itertools import combinations
from random import Random
import json,sys
N=7
rng=Random(4120261230)
pts=[(i%N,i//N,(i%N)**2+(i//N)**2) for i in range(N*N)]
def determinant(a,b,c,d):
 x,y,z=pts[a];u,v,w=pts[b];p,q,r=pts[c];h,j,k=pts[d]
 u-=x;v-=y;w-=z;p-=x;q-=y;r-=z;h-=x;j-=y;k-=z
 return u*(q*k-r*j)-v*(p*k-r*h)+w*(p*j-q*h)
edges=[sum(1<<i for i in q) for q in combinations(range(N*N),4) if determinant(*q)==0]
full=(1<<(N*N))-1
def bits(x):
 while x:
  b=x&-x;yield b;x-=b
def residual(s,normalize=False):
 D={e&~s for e in edges};assert 0 not in D
 blocked=0
 for e in D:
  if e.bit_count()==1:blocked|=e
 B=list(bits(full&~(s|blocked)))
 if not normalize:return B,None
 idx={b:i for i,b in enumerate(B)}
 K=[]
 for e in sorted(D,key=lambda x:(x.bit_count(),x)):
  if not(e&blocked) and all(k&e!=k for k in K):K.append(e)
 return B,sorted(sum(1<<idx[b] for b in bits(e)) for e in K)
found=[[],[],[]];seen=set();tries=0
while min(map(len,found))<12:
 tries+=1;assert tries<10000
 s=0;prefix=[]
 while True:
  V,E=residual(s);n=len(V)
  grp=0 if 5<=n<=8 else 1 if 9<=n<=12 else 2 if 13<=n<=20 else None
  if grp is not None and len(found[grp])<12 and s not in seen:
   V,E=residual(s,True)
   seen.add(s);found[grp].append(dict(prefix=prefix[:],live=[b.bit_length()-1 for b in V],edges=E,attempt=tries));break
  if n<5:break
  v=rng.choice(V);s|=v;prefix.append(v.bit_length()-1)
with open(sys.argv[1],"w") as out:
 print(36,file=out)
 for i,L in enumerate(found):
  for x in L:print(i,len(x['live']),len(x['edges']),*x['edges'],file=out)
with open(sys.argv[2],"w") as out:
 json.dump(dict(board="7x7",quadruples=len(edges),seed=4120261230,attempts=tries,suites=found),out,indent=2);out.write("\n")
