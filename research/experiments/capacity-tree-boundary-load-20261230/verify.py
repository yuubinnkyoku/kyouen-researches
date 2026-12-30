#!/usr/bin/env python3
"""Stdlib. Resource-tree region DP, independently checked against original forbidden sets."""
from functools import lru_cache
from collections import Counter
from itertools import combinations
from pathlib import Path
from math import comb
import json,sys,hashlib,random

def ones(s):
 while s:
  v=s&-s;yield v;s^=v
def idx(b):return b.bit_length()-1
def mex(a):
 x=0
 while x in a:x+=1
 return x
def xor(a):
 x=0
 for z in a:x^=z
 return x
def components(T,R):
 u=R
 while u:
  f=u&-u;seen=0
  while f:
   seen|=f;f=sum_union(T[idx(v)] for v in ones(f))&u&~seen
  yield seen;u^=seen
def sum_union(it):
 s=0
 for x in it:s|=x
 return s
class Model:
 def __init__(self,T,C,P):
  self.T=T;self.C=C;self.P=P;self.M=M=len(C);self.full=(1<<M)-1;self.n=len(P)
  assert M==len(T) and M>=1 and all(c>=1 for c in C) and all((t&~self.full)==0 and not(t>>i&1) for i,t in enumerate(T))
  assert all(T[idx(b)]>>i&1 for i,t in enumerate(T) for b in ones(t))
  assert sum(t.bit_count() for t in T)==2*(M-1) and list(components(T,self.full))==[self.full]
  units=sum(1<<i for i,c in enumerate(C) if c==1)
  assert all(p&units and p&~self.full==0 and list(components(T,p))==[p] for p in P)
  self.inc=[sum(1<<v for v,p in enumerate(P) if p>>i&1) for i in range(M)]
  self.L=max(1,sum(t.bit_count()==1 for t in T));self.c=max(C);self.maxz=0
  @lru_cache(None)
  def region(R,Z):
   # Z labels selected earlier moves whose footprints intersect R.
   bd=sum_union(T[idx(h)] for h in ones(R))&~R
   assert bd.bit_count()<=self.L and Z.bit_count()<=sum(C[idx(b)] for b in ones(bd))
   assert all((P[idx(z)]&bd and P[idx(z)]&R) for z in ones(Z))
   self.maxz=max(self.maxz,Z.bit_count())
   nearfull=sum(1<<idx(b) for b in ones(R) if (self.inc[idx(b)]&Z).bit_count()==C[idx(b)]-1)
   assert all((self.inc[idx(b)]&Z).bit_count()<C[idx(b)] for b in ones(R))
   vals=set()
   for v,p in enumerate(P):
    if p&~R:continue
    assert not (Z>>v&1)
    cut=p&nearfull;assert cut
    hist=Z|1<<v
    vals.add(xor(region(Q, self.local(Q,hist)) for Q in components(T,R&~cut)))
   return mex(vals)
  self.region=region
 def local(self,Q,S):return S & sum_union(self.inc[idx(h)] for h in ones(Q))
 def value(self,S=0):
  counts=[(s&S).bit_count() for s in self.inc];assert all(z<=c for z,c in zip(counts,self.C))
  alive=sum(1<<i for i,(z,c) in enumerate(zip(counts,self.C)) if z<c)
  return xor(self.region(R,self.local(R,S)) for R in components(self.T,alive))
 def forbidden(self):
  E=set()
  for s,c in zip(self.inc,self.C):
   E.update(sum(z) for z in combinations(ones(s),c+1))
  return mins(E)
def mins(E):
 out=[]
 for e in sorted(set(E),key=lambda e:(e.bit_count(),e)):
  if all(e&f!=f for f in out):out.append(e)
 return tuple(out)
def raw(n,E):
 U=(1<<n)-1
 @lru_cache(None)
 def g(s):
  return mex({g(s|b) for b in ones(U^s) if all((s|b)&e!=e for e in E)})
 return g
def safe(n,E):
 # enumerate exactly once via raw legal sorted extensions
 def rec(s,V):
  yield s
  while V:
   b=V&-V;V^=b
   if all((s|b)&e!=e for e in E):yield from rec(s|b,V)
 return rec(0,(1<<n)-1)
def reduce(n,E,S):
 D={e&~S for e in E};assert 0 not in D
 block=sum(e for e in D if e.bit_count()==1);live=((1<<n)-1)&~(S|block)
 rem=list(ones(live))
 return len(rem),mins(sum(1<<i for i,b in enumerate(rem) if b&e) for e in D if not e&block)
def model(n,E):
 if not n:return None
 # A sufficient recognition gate. Maximal pair cliques incl isolates, one resource per higher edge.
 A=[sum(e^(1<<i) for e in E if e.bit_count()==2 and e>>i&1) for i in range(n)]
 bags=[]
 def bron(R,P,X):
  if not(P|X):bags.append((R,1));return
  # exact maximal-clique enumeration, NOT claimed polynomial for general inputs.
  v=max(ones(P|X),key=lambda b:(P&A[idx(b)]).bit_count())
  for b in list(ones(P&~A[idx(v)])):
   bron(R|b,P&A[idx(b)],X&A[idx(b)]);P^=b;X|=b
 bron(0,(1<<n)-1,0);bags.extend((e,e.bit_count()-1) for e in E if e.bit_count()>2);bags.sort()
 # maximum spanning tree by prim on all bag intersections incl zero edges
 M=len(bags);T=[0]*M;used={0};best=[((bags[0][0]&s).bit_count(),0) for s,c in bags]
 while len(used)<M:
  i=max((j for j in range(M) if j not in used),key=lambda j:(best[j][0],-j));p=best[i][1];T[p]|=1<<i;T[i]|=1<<p;used.add(i)
  for j in range(M):
   if j not in used:
    w=(bags[i][0]&bags[j][0]).bit_count()
    if w>best[j][0]:best[j]=(w,i)
 P=[sum(1<<h for h,(s,c) in enumerate(bags) if s>>i&1) for i in range(n)]
 if not all(list(components(T,p))==[p] for p in P):return None
 a=Model(T,[c for s,c in bags],P);assert set(a.forbidden())==set(E)
 return a
def clutters(n):
 def rec(E,C):
  yield E
  for i,e in enumerate(C):yield from rec(E+(e,),[f for f in C[i+1:] if e&f not in (e,f)])
 return rec((),[e for e in range(1<<n) if e.bit_count()>=2])
def runboard(n,E,mode,stats):
 g=raw(n,E);g(0)
 for S in (safe(n,E) if mode=='real' else [0]):
  m,F=reduce(n,E,S);a=model(m,F);hi=any(e.bit_count()>2 for e in F)
  keys=['all']+(['root'] if not S else [])+(['mixed'] if hi else [])+(['live6'] if m>=6 else [])+(['root_mixed'] if not S and hi else [])
  for key in keys:stats[key]['queries']+=1
  if m and not a:continue
  val=a.value() if a else 0;assert val==g(S)
  for key in keys:
   st=stats[key];st['recognized']+=1;st['raw_queries_sg2plus']+=int(val>=2)
   if a:st['region_memo']+=a.region.cache_info().currsize;st['max_leafage_of_certificate']=max(st['max_leafage_of_certificate'],a.L);st['max_boundary_witness']=max(st['max_boundary_witness'],a.maxz)
  if not S and a:
   z,entries=primal(n,E);assert z==val;stats['root']['primal_memo_same_accepted_roots']+=entries
   for s in safe(n,E):assert g(s)==a.value(s);stats['root']['raw_states_checked_in_model']+=1
def primal(n,E):
 # Generic baseline on original labels; split on connected components of residual primal graph.
 def norm(V,D):
  D=set(D);assert 0 not in D
  B=sum(e for e in D if e.bit_count()==1)
  return V&~B,mins(e for e in D if not e&B)
 def value(V,F):
  pieces=[];U=V
  while U:
   C=U&-U
   while True:
    D=C|sum_union(e for e in F if e&C)
    if D==C:break
    C=D
   pieces.append(one(C,tuple(e for e in F if e&C)));U^=C
  return xor(pieces)
 @lru_cache(None)
 def one(V,F):return mex({value(*norm(V^b,[e&~b for e in F])) for b in ones(V)})
 z=value(*norm((1<<n)-1,E));return z,one.cache_info().currsize
def arm_formula(t):
 # Independent length DP; no footprint or forbidden-edge representation.
 @lru_cache(None)
 def bare(a):
  return mex({bare(j)^bare(a-j-d) for d in (1,2) for j in range(a-d+1)})
 @lru_cache(None)
 def active(A,q):
  if q==0:return xor(bare(a) for a in A)
  vals=set()
  for i,a in enumerate(A):
   def updated(l):return tuple(sorted(A[:i]+(l,)+A[i+1:]))
   for d in (1,2):
    for j in range(a-d+1):vals.add(active(updated(j),q)^bare(a-j-d))
   for j in range(1,a+1):vals.add(active(updated(0),q-1)^bare(a-j))
  return mex(vals)
 return active((t,t,t),2)
def Y(t):
 M=1+3*t;T=[0]*M;P=[];C=[2]+[1]*(M-1)
 for arm in range(3):
  prev=0;prefix=1
  for j in range(t):
   v=1+arm*t+j;T[prev]|=1<<v;T[v]|=1<<prev;prefix|=1<<v
   P.extend([1<<v,prefix])
   if j:P.append(1<<v|1<<prev)
   prev=v
 a=Model(T,C,P);g=a.value();assert arm_formula(t)==g;f=[1,2]
 for j in range(2,t+1):f.append(2*f[-1]+f[-2])
 A=sum(f[:t]);B=f[t];cnt=sum(comb(3,k)*A**k*B**(3-k) for k in range(3))
 if t<=3:
  E=a.forbidden();oracle=raw(a.n,E);assert sum(1 for s in safe(a.n,E))==cnt and oracle(0)==g
  for s in safe(a.n,E):assert a.value(s)==oracle(s)
 baseline=None
 if t<=4:
  z,baseline=primal(a.n,a.forbidden());assert z==g
 return dict(t=t,primal_component_memo=baseline,moves=a.n,nodes=M,leaves=a.L,maxcap=a.c,sg=g,legal_positions=cnt,memo=a.region.cache_info().currsize,max_witness_size=a.maxz)
def randoms():
 rng=random.Random(4301);out=Counter()
 for k in range(300):
  M=rng.randrange(1,11);T=[0]*M
  for i in range(1,M):
   j=rng.randrange(i);T[j]|=1<<i;T[i]|=1<<j
  C=[rng.randrange(1,4) for _ in T];C[rng.randrange(M)]=1
  units=[i for i in range(M) if C[i]==1];P=[]
  for _ in range(rng.randrange(1,12)):
   r=1<<rng.choice(units)
   for _ in range(rng.randrange(M)):
    v=list(ones(sum_union(T[idx(b)] for b in ones(r))&~r))
    if v:r|=rng.choice(v)
   P.append(r)
  a=Model(T,C,P);E=a.forbidden();g=raw(len(P),E);out['cases']+=1
  out['with_irredundant_higher']+=any(e.bit_count()>2 for e in E)
  for s in safe(len(P),E):assert a.value(s)==g(s);out['states']+=1
 return out
def targeted():
 # Two branching resources joined by a host edge; each has c+1 unit leaves.
 # Guarantees an irredundant higher constraint at both centers and includes a cross-center move.
 rng=random.Random(4317);out=Counter()
 for _ in range(150):
  c0,c1=rng.choice([2,3]),rng.choice([2,3]);C=[c0,c1]+[1]*(c0+c1+2);T=[2,1]+[0]*(len(C)-2);P=[];A=[];B=[]
  for i in range(2,len(T)):
   h=int(i>=3+c0);T[h]|=1<<i;T[i]|=1<<h;P.append((1<<i)|(1<<h));(B if h else A).append(i)
  P.append(3|(1<<rng.choice(A))|(1<<rng.choice(B)))
  for j in range(rng.randrange(1,4)):
   u=rng.choice(A+B);P.append(1<<u if rng.randrange(2) else P[rng.randrange(len(P))])
  a=Model(T,C,P);E=a.forbidden();g=raw(len(P),E);out['cases']+=1;assert any(e.bit_count()>2 for e in E)
  for s in safe(len(P),E):assert a.value(s)==g(s);out['states']+=1
  out['max_boundary_witness']=max(out['max_boundary_witness'],a.maxz)
 return out
def main(paths):
 assert len(paths)==2
 out={};cats=['all','root','mixed','root_mixed','live6']
 for key,path in zip(['fixed27','holdout36'],paths):
  data=Path(path).read_bytes();ls=data.decode().splitlines();assert len(ls)==int(ls[0])+1;stat={k:Counter() for k in cats}
  for line in ls[1:]:
   _,n,m,*E=map(int,line.split());assert len(E)==m;runboard(n,E,'real',stat)
  out[key]=dict(sha256=hashlib.sha256(data).hexdigest(),stats=stat)
 stat={k:Counter() for k in cats}
 for n in range(1,6):
  for E in clutters(n):runboard(n,E,'small',stat)
 out['all_small']=stat;out['random_resources']=randoms();out['targeted_mixed']=targeted()
 T=[14,1,1,1];d=Model(T,[2,1,1,1],[3,2,5,9])
 assert d.value(1)==1 and d.value(2)==0
 out['region_only_counterexample']=[d.value(1),d.value(2)]
 out['three_arms']=[Y(t) for t in [1,2,3,4,8,12,16,20]]
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main(sys.argv[1:])
