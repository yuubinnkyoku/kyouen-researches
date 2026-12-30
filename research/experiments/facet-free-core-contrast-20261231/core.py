#!/usr/bin/env python3
"""Facet-free closure / label-stable live core SG audit. Standard library only."""
import sys,json,time,random,statistics
from functools import lru_cache
from itertools import combinations
from pathlib import Path
from operator import or_,xor
from functools import reduce
def union(E):return reduce(or_,E,0)
def bits(s):
 while s:
  p=s&-s;yield p;s-=p
def mex(vals):
 s=set(vals);i=0
 while i in s:i+=1
 return i
def mini(es):
 out=[]
 for e in sorted(set(es),key=lambda e:(e.bit_count(),e)):
  if e==0:raise ValueError("illegal")
  if not any(e&f==f for f in out):out.append(e)
 return tuple(sorted(out))
def project(A,raw):
 # raw and A describe legal choices BEFORE deleting singleton bans. Remove dead
 # vertices *and every edge that contains one*, then minimize before computing free.
 dead=union(e for e in raw if not e&(e-1)); live=A&~dead
 E=mini(e for e in raw if not e&dead); free=live&~union(E)
 return E,free
class Core:
 def __init__(self,n,E,split=True):
  self.n=n;self.E=tuple(sorted(E));self.split=split
  @lru_cache(None)
  def G(E):
   if not E:return 0
   A=union(E)
   if split:
    left=A;comps=[]
    while left:
     c=left&-left
     while True:
      d=c|union(e for e in E if e&c)
      if d==c:break
      c=d
     comps.append(c);left^=c
    if len(comps)>1:return reduce(xor,(G(tuple(e for e in E if e&c)) for c in comps),0)
   vals=[]
   for v in bits(A):
    new,f=project(A^v,[e&~v for e in E])
    vals.append(G(new)^(f.bit_count()%2))
   return mex(vals)
  self.G=G
 def at(self,S):
  A=((1<<self.n)-1)^S; E,f=project(A,[e&~S for e in self.E])
  return self.G(E)^(f.bit_count()%2)
class Graph:
 def __init__(self,n,E,split=True):
  neigh=[0]*n
  for e in E:
   for p in bits(e):neigh[p.bit_length()-1]|=e^p
  def strip(L):
   f=0
   for p in bits(L):
    if not L&neigh[p.bit_length()-1]:f|=p
   return L^f,f.bit_count()%2
  @lru_cache(None)
  def G(A):
   if not A:return 0
   if split:
    comps=[];todo=A
    while todo:
     front=todo&-todo;c=front
     while front:
      front=A&~c&union(neigh[p.bit_length()-1] for p in bits(front));c|=front
     comps.append(c);todo^=c
    if len(comps)>1:return reduce(xor,(G(c) for c in comps),0)
   opts=[]
   for p in bits(A):
    c,f=strip(A&~(p|neigh[p.bit_length()-1]));opts.append(G(c)^f)
   return mex(opts)
  self.G=G;self.strip=strip;self.neigh=neigh;self.n=n
 def at(self,S):
  c,p=self.strip(((1<<self.n)-1)&~(S|union(self.neigh[v.bit_length()-1] for v in bits(S))))
  return self.G(c)^p
def raw(n,E):
 A=(1<<n)-1; pos={}
 def g(S):
  if S not in pos:
   opts=[]
   for p in bits(A^S):
    T=S|p
    if all(T&e!=e for e in E):opts.append(g(T))
   pos[S]=mex(opts)
  return pos[S]
 g(0);return pos
def check(n,E,facet=True):
 R=raw(n,E);r0=R[0]
 F=[S for S in R if all(S|p not in R for p in bits(((1<<n)-1)^S))]
 I=set()
 sol=[Core(n,E,False),Core(n,E,True)]
 if all(e.bit_count()==2 for e in E):sol+=[Graph(n,E,True)]
 for s in sol:assert s.at(0)==r0
 sizes=[s.G.cache_info().currsize for s in sol]
 for S,v in R.items():
  if facet:
   C=reduce(int.__and__,(T for T in F if T&S==S))
   e,f=project(((1<<n)-1)^S,[e&~S for e in E]);assert S|f==C
   I.add(C)
  for s in sol:assert s.at(S)==v
 return [len(R),len(F),len(I),*sizes[:2],int(len(sizes)==3),sum(x>1 for x in R.values())]
def read(path):
 lines=path.read_text().splitlines()
 for line in lines[1:]:
  i,n,m,*E=map(int,line.split());assert len(E)==m;yield n,tuple(E)
def audit(directory):
 res={}
 for name in ('fixed27','holdout36','fresh36'):
  rows=list(read(Path(directory)/(name+'.txt')))
  record=[check(n,E) for n,E in rows]
  res[name]={'count':len(rows),'raw_facets_intersections_unsplitcore_splitcore_pairboards_multiN':list(map(sum,zip(*record)))}
 gen=random.Random(921534); more=[]
 for q in range(130):
  n=gen.randrange(3,10);rawE=[sum(1<<i for i in c) for r in (2,3,4) for c in combinations(range(n),r) if gen.random()<(0.1 if r<=3 else 0.02)];more.append(check(n,mini(rawE)))
 res['random']={'count':len(more),'totals':list(map(sum,zip(*more)))}
 return res
def fam(k):
 n=2*k+1;H=1<<(2*k);E=tuple([3<<(2*i) for i in range(k)]+[H|1<<i for i in range(2*k)])
 g=Graph(n,E);sg=g.at(0);assert sg==1+(k%2==0)
 return [k,sg,g.G.cache_info().currsize,2**k+1,3**k+1]
if __name__=='__main__':print(json.dumps({'fixtures':audit(sys.argv[1]),'family':[fam(k) for k in (2,3,8,16,32,64)]},indent=2))
