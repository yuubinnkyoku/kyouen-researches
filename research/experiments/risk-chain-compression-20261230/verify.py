#!/usr/bin/env python3
"""Only stdlib. Frozen fixture masks are ordinary unordered forbidden subsets."""
from functools import lru_cache
from itertools import combinations,product
from math import prod
from collections import Counter
import json,sys,hashlib
def bits(x):
 while x:
  b=x&-x; yield b; x-=b
def mex(a):
 k=0
 while k in a:k+=1
 return k
def raw(n,E):
 A=(1<<n)-1
 @lru_cache(None)
 def ok(s):
  return all(s&e!=e for e in E)
 @lru_cache(None)
 def sg(s):
  return mex({sg(s|b) for b in bits(A^s) if ok(s|b)})
 return ok,sg
def chain_cover(n,E):
 # Independently checkable risks via explicit edge-substitution. Break equality by vertex ID.
 B=list(bits((1<<n)-1))
 def le(x,y):
  return all(any(f&((e^x)|y)==f for f in E) for e in E if e&x and not e&y)
 succ={x:[y for y in B if x!=y and le(x,y) and (not le(y,x) or x<y)] for x in B}
 M={}
 def aug(x,seen):
  for y in succ[x]:
   if y in seen:continue
   seen.add(y)
   if y not in M or aug(M[y],seen):
    M[y]=x;return True
  return False
 for x in B:aug(x,set())
 prev=dict(M);nxt={x:y for y,x in M.items()};L=[]
 for x in B:
  if x not in prev:
   c=[x]
   while c[-1] in nxt:c.append(nxt[c[-1]])
   assert all(le(u,v) for i,u in enumerate(c) for v in c[i+1:])
   L.append(tuple(reversed(c))) # high first
 return L
def core_solver(n,E,chains=None,baseline=False):
 A=(1<<n)-1; chains=chain_cover(n,E) if chains is None else chains
 caps=[max([0]+[min((e&sum(c)).bit_count(),e.bit_count()-1) for e in E]) for c in chains]
 def trim(s):
  if baseline:return s
  t=0
  for c,cap in zip(chains,caps):
   if cap==0:continue
   k=0
   for b in c:
    if s&b:
     t|=b;k+=1
     if k==cap:break
  return t
 def residual(d):
  assert not any((e&d)==e for e in E)
  R={e&~d for e in E};bl=0
  for e in R:
   if e&(e-1)==0:bl|=e
  rr=sorted((e for e in R if not e&bl),key=int.bit_count);minimal=[]
  for e in rr:
   if all(f&e!=f for f in minimal):minimal.append(e)
  hot=0
  for e in minimal:hot|=e
  free=A&~(d|bl|hot)
  return hot,free
 @lru_cache(None)
 def sg(d):
  hot,free=residual(d);p=free.bit_count()&1;op=set()
  for b in bits(hot):
   t=trim(d|b)
   assert t!=d
   op.add(sg(t)^((d.bit_count()+1-t.bit_count())&1)^p)
  return mex(op)^p
 def value(s):
  d=trim(s);return sg(d)^((s^d).bit_count()&1)
 return sg,value,trim,residual,chains
def audit(n,E,do_all=True,known_chains=None):
 E=tuple(E);ok,rawsg=raw(n,E);sg,g,trim,res,C=core_solver(n,E,known_chains)
 b,_,_,_,_=core_solver(n,E,C,True);root=sg(0);keys=sg.cache_info().currsize
 assert root==b(0)
 res0={'n':n,'rank':max([0]+[e.bit_count() for e in E]),'w':len(C),'dp':keys,'freeOnly':b.cache_info().currsize,'g':root}
 if do_all:
  assert rawsg(0)==root
  res0['safe']=rawsg.cache_info().currsize;cnt=0;compressed=set()
  for s in range(1<<n):
   if not ok(s):continue
   assert rawsg(s)==g(s)
   d=trim(s);compressed.add(d)
   if s!=d:
    cnt+=1
    hot,free=res(d)
    assert (s^d)&~free==0
  res0.update(omitted=cnt,allTrimKeys=len(compressed))
 return res0
def clutters(n):
 cand=[m for m in range(1<<n) if m.bit_count()>=2]
 def dfs(E,c):
  yield E
  for i,e in enumerate(c):
   yield from dfs(E+(e,),[f for f in c[i+1:] if (e&f) not in (e,f)])
 yield from dfs((),cand)
def ring(k):
 n=5*k;E=set();bit=lambda a,i:1<<(k*a+i)
 for a in range(5):
  for i in range(k):
   for j in range(k):
    if i+j>=k-1:E.add(bit(a,i)|bit((a+1)%5,j))
 for z in combinations(range(k),3):E.add(sum(bit(0,i) for i in z))
 return n,sorted(E),[[bit(a,i) for i in reversed(range(k))] for a in range(5)]
def ring_safe_count(k):
 # Partition by the maximum occupied index in each list; 0 means empty.
 def ways(a,m):
  return 1 if m==0 else (m if a==0 else 2**(m-1))
 return sum(prod(ways(a,m[a]) for a in range(5)) for m in product(range(k+1),repeat=5)
            if all(m[a]+m[(a+1)%5]<=k for a in range(5)))
def main(path):
 from pathlib import Path
 fixture=Path(path).read_bytes()
 rows=fixture.decode().splitlines()
 F=[];tot=Counter()
 for line in rows[1:]:
  suite,n,m,*e=map(int,line.split());assert len(e)==m
  y=audit(n,e);y['suite']=suite;F.append(y)
 for f in F:
  for key in ('safe','dp','freeOnly','allTrimKeys','omitted'):tot[key]+=f[key]
 T={}
 for n in range(1,6):
  z=Counter()
  for E in clutters(n):
   y=audit(n,E);z.update(instances=1,safe=y['safe'],omitted=y['omitted'],rank3plus=int(y['rank']>=3))
  T[n]=dict(z)
 synthetic={}
 for k in [3,4]:
  n,e,ch=ring(k);y=audit(n,e,True,ch);assert y["safe"]==ring_safe_count(k);synthetic[k]=y
 # extra sample without extensive selected-subset or freeOnly enumeration
 for k in [5,6]:
  n,e,ch=ring(k);sg,*_=core_solver(n,e,ch);v=sg(0)
  synthetic[k]=dict(n=n,rank=3,chains=5,g=v,dp=sg.cache_info().currsize,safe_lb=2**(2*k),safe_by_maxima=ring_safe_count(k)) # whole parts 1,3 pairwise nonadjacent.
 sharp=[]
 for r in range(2,10):
  n=r+1;s=((1<<n)-1)^3;d=s^4;E=(3,s|1);ok,gg=raw(n,E)
  assert gg(s)==1 and gg(d)==2 and gg(s)!=(gg(d)^1)
  sharp.append(dict(r=r,n=n,S=s,D=d,gS=gg(s),gD=gg(d)))
 x={'one_fewer_counterexample':sharp,'head':'5df48ef1ae82b3e4ea1958bdef1487432d7c29ee','fixture_sha256':hashlib.sha256(fixture).hexdigest(),'fixture':F,'aggregate':dict(tot),'clutters':T,'family':synthetic}
 print(json.dumps(x,indent=2))
if __name__=='__main__':main(sys.argv[1])
