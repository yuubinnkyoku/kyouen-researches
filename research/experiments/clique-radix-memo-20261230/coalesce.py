"""Separate untimed experiments. Pair-group interaction increments, isolated higher-edge minus-one blocks."""
from itertools import combinations, product
from collections import Counter
from functools import lru_cache
from math import prod
from pathlib import Path
import sys,json
def bits(m):
 while m:
  b=m&-m;yield b;m^=b
def nbits(m):return m.bit_count()
def mex(g):
 z=0
 while z in g:z+=1
 return z
def parts(n,E):
 # K8125 priority; retain original bit labels so reference has no coordinate permutation.
 adj={1<<i:0 for i in range(n)};hi=Counter()
 for e in E:
  if nbits(e)==2:
   b,d=bits(e);adj[b]|=d;adj[d]|=b
  else:hi.update(bits(e))
 order=sorted(adj,key=lambda b:(-nbits(adj[b]),-hi[b],b))
 rem=(1<<n)-1;blocks=[]
 while rem:
  opts=rem;c=0
  for b in order:
   if b&opts:c|=b;opts&=adj[b]
  blocks.append(c);rem^=c
 return adj,blocks
def choices(n,E,join):
 adj,B=parts(n,E);raw=prod(nbits(c)+1 for c in B);groups=[];free=set(range(len(B)));single=sum(c for c in B if nbits(c)==1)
 # Remove arbitrary disjoint internal hyperedges among leftover singleton clique blocks.
 if join==2:
  for e in sorted(E,key=lambda e:(nbits(e),e)):
   if nbits(e)>2 and e&~single==0:
    for b in bits(e):free.remove(B.index(b))
    single^=e;groups.append(('edge',e,0))
 if join:
  while True:
   best=None
   for i,j in combinations(sorted(free),2):
    u,v=B[i],B[j];x=sum(nbits(adj[b]&v) for b in bits(u));d=(nbits(u)+1)*(nbits(v)+1)
    if x and (best is None or x*best[1]>best[0]*d):best=x,d,i,j
   if best is None:break
   x,d,i,j=best;free.remove(i);free.remove(j);groups.append(('two',B[i],B[j]))
 for i in sorted(free):groups.append(('one',B[i],0))
 w={};op={};wd={};D=[];M=1
 for kind,u,v in groups:
  if kind=='edge':
   labels=list(bits(u));L=[sum(b for j,b in enumerate(labels) if h>>j&1) for h in range(2**len(labels)-1)]
   for i,b in enumerate(labels):w[b]=M*(1<<i);op[b]=0
  else:
   L=[0,*bits(u),*bits(v)]
   for i,b in enumerate(L[1:],1):w[b]=M*i;op[b]=(v if b&u else u)
   for b in bits(u):
    for d in bits(v):
     if not d&adj[b]:
      code=len(L)*M;L.append(b|d);wd[b,d]=code-w[d];wd[d,b]=code-w[b]
  D.append(L);M*=len(L)
 def plus(b,s): # safe addition or removing an occupied b
  other=op[b]&s
  return wd[b,other] if other else w[b]
 return raw,M,D,plus,Counter(k for k,_,_ in groups)
def check(n,E,join,full=True):
 N=1<<n;old,M,D,add,ng=choices(n,E,join)
 encoded={};cover=0
 # Enumerate every tuple. First dimension fastest, as in implementation.
 for a in product(*D[::-1]):
  s=sum(a);index=len(encoded);assert s not in encoded;encoded[s]=index
 assert len(encoded)==M
 for s,i in encoded.items():
  for b in bits(s):
   assert encoded[s^b]+add(b,s^b)==i and i-add(b,s)==encoded[s^b]
 # The check above covers every oriented one-move edge of the product domain; raw forbidden edges may further prune it.
 if not full:return M,ng
 @lru_cache(None)
 def sg(s):return mex({sg(s|b) for b in bits((N-1)^s) if all((s|b)&e!=e for e in E)})
 memo=[None]*M
 def compressed(s,j):
  assert encoded[s]==j
  if memo[j] is None:
   memo[j]=mex({compressed(s|b,j+add(b,s)) for b in bits((N-1)^s) if all((s|b)&e!=e for e in E)})
  return memo[j]
 assert compressed(0,0)==sg(0)
 legal=sum(1 for s in encoded if memo[encoded[s]] is not None)
 assert sg.cache_info().currsize==legal and all(memo[j] is None or memo[j]==sg(s) for s,j in encoded.items())
 return old,M,legal,ng
def read(f):
 ls=Path(f).read_text().splitlines();assert int(ls[0])==len(ls)-1
 for l in ls[1:]:
  _,n,m,*E=map(int,l.split());assert len(E)==m and max(E,default=0)<1<<n;yield n,tuple(E)
def small():
 for n in range(1,6):
  A=[e for e in range(1<<n) if nbits(e)>=2]
  def rec(E,C):
   yield n,tuple(E)
   for i,e in enumerate(C):yield from rec(E+[e],[f for f in C[i+1:] if e&f not in (e,f)])
  yield from rec([],A)
def bench(rows):
 counts=Counter();groups=Counter()
 for n,E in rows:
  old,m,legal,_=check(n,E,1);old2,h,l,g=check(n,E,2);assert old==old2 and l==legal and max(m,h)<=old<=1<<n
  counts.update(boards=1,raw=1<<n,clique=old,pairjoined=m,mixed=h,legal=legal,mixed_reduces=int(h<old),mixed_beats_pair=int(h<m),mixed_loses_pair=int(h>m));groups.update(g)
 return dict(counts=counts,groups=groups)
def family(m):
 # 3-way edges plus a bridge triple from each block to next; no forbidden pair, connected primal.
 E=tuple(7<<(3*i) for i in range(m))+tuple(28<<(3*i) for i in range(m-1))
 n=3*m;old,M,_,_,ng=choices(n,E,2);assert old==8**m and M==7**m
 if m<=4: _,_,l,_=check(n,E,2)
 else:l=None
 return dict(m=m,raw=old,mixed=M,exhaustive_safe=l)
if __name__=='__main__':
 assert len(sys.argv)==5
 out={'all_small':bench(small()),'family':[family(m) for m in [1,2,3,4,6,12,20]]}
 for k,f in zip(['fixed27','holdout36','oldFresh36','new36'],sys.argv[1:]):out[k]=bench(read(f))
 print(json.dumps(out,indent=2))
