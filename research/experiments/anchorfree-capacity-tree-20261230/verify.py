"""Capacity-tree exact SG with stocks and greedy transversal. Python 3, stdlib; asserts enabled."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
from math import comb
from random import Random
import json,sys
def bits(m):
 while m:
  b=m&-m;yield b;m^=b
def ids(m):return [b.bit_length()-1 for b in bits(m)]
def mex(xs):
 s=set(xs);v=0
 while v in s:v+=1
 return v
def xor(xs):
 v=0
 for x in xs:v^=x
 return v
def comps(T,m):
 while m:
  q=m&-m;c=0
  while q:
   c|=q;z=0
   for i in ids(q):z|=T[i]
   q=z&m&~c
  yield c;m^=c
def path(M):return [(1<<(i-1) if i else 0)|(1<<(i+1) if i+1<M else 0) for i in range(M)]
class Model:
 def __init__(self,T,C,P):
  self.T=T;self.C=C;self.P=P;self.M=m=len(C);self.n=len(P);self.V=v=(1<<m)-1
  assert m>0 and len(T)==m and all(type(c)==int and c>0 for c in C) and all(not (a&~v or a>>i&1) and all(T[j]>>i&1 for j in ids(a)) for i,a in enumerate(T))
  assert sum(a.bit_count() for a in T)==2*(m-1) and list(comps(T,v))==[v]
  assert all(f and f&~v==0 and list(comps(T,f))==[f] for f in P)
  self.q=dict(sorted(Counter(P).items()));self.isites={f:ids(f) for f in self.q}
  self.h=sum(1<<i for i,c in enumerate(C) if c>1);self.U=[f for f,q in self.q.items() if q<min(C[i] for i in self.isites[f])]
  un=[f for f in self.q if not f&~self.h]
  dep=[None]*m;dep[0]=0;stack=[0]
  while stack:
   u=stack.pop()
   for w in ids(T[u]):
    if dep[w] is None:dep[w]=dep[u]+1;stack.append(w)
  tops={f:min(ids(f),key=dep.__getitem__) for f in un}
  hit=0;pack=[]
  for f in sorted(un,key=lambda x:(-dep[tops[x]],x)):
   if f&hit:continue
   assert all(not f&j for j in pack);pack.append(f);hit|=1<<tops[f]
  assert all(f&hit for f in un) and len(pack)==hit.bit_count()
  self.hit=hit;self.k=len(pack);self.L=max(1,sum(a.bit_count()==1 for a in T));self.c=max(C);self.limit=self.L*self.c+self.k*(self.c-1)
  self.stats=Counter()
  @lru_cache(None)
  def dp(R,high,stock):
   # high is sparse nonzero load, stock contains only actual deficits below current spare.
   load=dict(high);left=dict(stock);N=set()
   for f in self.q:
    if f&~R or left.get(f,1)==0:continue
    a=load.copy();cut=0
    for i in self.isites[f]:
     a[i]=a.get(i,0)+1;assert a[i]<=C[i]
     if a[i]==C[i]:cut|=1<<i
    s=left.copy()
    if f in s:s[f]-=1
    if not cut:self.stats['unsplit_moves']+=1
    pieces=[]
    for Q in comps(T,R&~cut):
     st=tuple((t,q) for t,q in sorted(s.items()) if not t&~Q and q<min(C[i]-a.get(i,0) for i in self.isites[t]))
     pieces.append(dp(Q,tuple(sorted((i,u) for i,u in a.items() if Q>>i&1)),st))
    N.add(xor(pieces))
   return mex(N)
  self.dp=dp
 def value(self,S=0):
  selected=[self.P[j] for j in ids(S)];used=Counter(selected)
  load=[sum(1 for f in selected if f>>i&1) for i in range(self.M)]
  assert all(x<=c for x,c in zip(load,self.C));alive=sum(1<<i for i,(l,c) in enumerate(zip(load,self.C)) if l<c)
  pieces=[]
  for R in comps(self.T,alive):
   intersect=[f for f in selected if f&R];bd=0
   for i in ids(R):bd|=self.T[i]
   bd&=~R
   crossed=[f for f in intersect if f&~R];inside=[f for f in intersect if not f&~R]
   assert bd.bit_count()<=self.L and all(f&bd for f in crossed) and len(crossed)<=sum(self.C[i] for i in ids(bd))
   assert all(f&self.hit for f in inside) and len(inside)<=sum(self.C[i]-1 for i in ids(self.hit&R))
   assert len(intersect)<=self.limit
   s=tuple((f,q-used[f]) for f,q in self.q.items() if not f&~R and q-used[f]<min(self.C[i]-load[i] for i in self.isites[f]))
   assert all(f in self.U for f,_ in s)
   pieces.append(self.dp(R,tuple((i,load[i]) for i in ids(R) if load[i]),s))
  return xor(pieces)
def history(a):
 # Separate explicit labelled (R,Z) DP. It tests the second parameter bound directly.
 inc=[sum(1<<j for j,f in enumerate(a.P) if f>>h&1) for h in range(a.M)]
 @lru_cache(None)
 def g(R,Z):
  assert Z.bit_count()<=a.limit
  near=sum(1<<h for h in ids(R) if (inc[h]&Z).bit_count()+1==a.C[h])
  opt=set()
  for j,p in enumerate(a.P):
   if Z>>j&1 or p&~R:continue
   zz=Z|1<<j;v=0
   for r in comps(a.T,R&~(p&near)):
    z=sum(b for b in bits(zz) if a.P[b.bit_length()-1]&r)
    v^=g(r,z)
   opt.add(v)
  return mex(opt)
 val=g(a.V,0);return val,g.cache_info().currsize
def audit(a):
 # Direct labelled safety and mex on all bitmasks, no components, grouping, or certificate DP.
 n=a.n;live=[]
 for s in range(1<<n):
  if all(sum(1 for j,f in enumerate(a.P) if s>>j&1 and f>>i&1)<=c for i,c in enumerate(a.C)):live.append(s)
 D={}
 for s in reversed(live):
  D[s]=mex(D[z] for j in range(n) if not s>>j&1 and (z:=s|1<<j) in D)
  assert a.value(s)==D[s]
 if a.M<=8: # Independent exhaustive hitting set size.
  U=[f for f in a.q if not f&~a.h]
  assert a.k==min(s.bit_count() for s in range(1<<a.M) if all(s&f for f in U))
 assert history(a)[0]==D[0]
 return len(live),D[0]
def arm(t):
 @lru_cache(None)
 def B(s):
  return mex(B(j)^B(s-j-d) for d in (1,2) for j in range(s-d+1))
 P=tuple(range(1,t+1))+(t,)
 @lru_cache(None)
 def G(p,q,s):
  ans=[]
  if len(p)<2:
   for j,r in enumerate(P):
    if j in p:continue
    pp=tuple(sorted(p+(j,)))
    if q and sum(P[k]>=q for k in pp)>1:continue
    ans.append(G(pp,q,s))
  if s and not q:
   for j in range(1,t+1):
    if sum(P[k]>=j for k in p)<=1:ans.append(G(p,j,0)^B(s-1))
  for d in (1,2):
   for j in range(s-d+1):ans.append(G(p,q,j)^B(s-j-d))
  return mex(ans)
 return G((),0,t)
def family(t):
 C=[2]*t+[1]*t;P=[(1<<i)-1 for i in range(1,t+1)]+[(1<<t)-1]
 P.extend((1<<(t+1))-(1<<j) for j in range(t))
 P.extend(1<<(t+j) for j in range(t));P.extend(3<<(t+j) for j in range(t-1))
 a=Model(path(2*t),C,P);sg=a.value();assert a.k==1 and sg==arm(t)
 hist,hkeys=history(a);assert hist==sg
 f=[1,2]
 for i in range(2,t+1):f.append(2*f[-1]+f[-2])
 N=1+t+1+comb(t+1,2)
 count=N*f[t]+sum(N-comb(t-j+2,2) for j in range(1,t+1))*f[t-1]
 if t<=3:assert audit(a)==(count,sg)
 return dict(t=t,labels=a.n,H=a.h.bit_count(),U=len(a.U),k=a.k,legal_sets=count,sg=sg,history_keys=hkeys,keys=a.dp.cache_info().currsize)
def small():
 out=Counter()
 for m in (1,2,3):
  T=path(m);fs=[f for f in range(1,1<<m) if list(comps(T,f))==[f]]
  for C in product((1,2,3),repeat=m):
   for q in product(range(3),repeat=len(fs)):
    if not 1<=sum(q)<=5:continue
    a=Model(T,C,[f for f,n in zip(fs,q) for _ in range(n)]);n,g=audit(a);out.update(models=1,states=n,unanchored=int(a.k!=0),understock=int(bool(a.U)))
 return dict(out)
def random_models():
 rng=Random(450122);out=Counter()
 for j in range(450):
  m=rng.randrange(2,8);T=[0]*m
  for i in range(1,m):
   p=rng.randrange(i);T[p]|=1<<i;T[i]|=1<<p
  C=[rng.randrange(1,4) for i in T];fs=[f for f in range(1,1<<m) if list(comps(T,f))==[f]]
  P=rng.choices(fs,k=rng.randrange(3,10))
  a=Model(T,C,P);n,_=audit(a);out.update(models=1,states=n,unanchored=int(a.k!=0),understock=int(bool(a.U)))
 return dict(out)
def special():
 a=Model(path(2),[2,2],[1,2,3]);assert a.value(4)==0 and a.value(3)==1;assert audit(a)[0]==8
 b=Model(path(1),[3],[1,1]);assert [b.value(x) for x in [0,1,3]]==[0,1,0];audit(b)
 b=Model(path(1),[2],[1,1,1]);assert not b.U and b.value(3)==0;audit(b)
 # Center-anchored cross type is removed by a split. Two distinct high-only remnants survive.
 c=Model(path(3),[2,2,2],[7,2,2,1,1,4,4]);assert c.value(3)==0;audit(c)
 # A competing singleton makes another type's deficit irrelevant before either site dies.
 d=Model(path(2),[3,3],[3,3,1,1,1]);assert 3 in d.U;d.value(4);audit(d)
 return dict(load_collision_sg=[a.value(4),a.value(3)],cases=5)
if __name__=='__main__':
 print(json.dumps(dict(special=special(),exhaustive=small(),seeded=random_models(),family=[family(t) for t in (1,2,3,5,8,12,18)]),indent=2,sort_keys=True))
