"""Colored Boolean triangle-support products for any fixed number of off-carrier sites."""
from itertools import combinations
from functools import lru_cache
from collections import Counter
import verify as V,json,sys
def general(n,k,r,Q0,Q1,Q2):
 # Qj are integer bitsets indexed by off-site subsets. All matrices here are symmetric.
 color_adj={}
 for a in range(n):
  for b in range(a+1,n):
   col=Q2[a,b]
   if col:
    adj=color_adj.setdefault(col,[0]*n);adj[a]|=1<<b;adj[b]|=1<<a
 @lru_cache(None)
 def tail(q,x):
  return V.mex({tail(q,x|1<<i) for i in range(k) if not (x>>i)&1 and (q>>(x|1<<i))&1})
 pairS={}
 for a in range(n):
  for b in range(a+1,n):
   col=Q2[a,b]
   if not col or r<2:continue
   ts=set()
   if r>=3:
    for l,A in color_adj.items():
     if not A[a]:continue
     for m,B in color_adj.items():
      if A[a]&B[b] and (q:=col&l&m):ts.add(q)
   pairS[a,b]=ts
 @lru_cache(None)
 def f(u,x):
  q=Q0 if not u else (Q1[u[0]] if len(u)==1 else Q2[u])
  assert (q>>x)&1
  opts={f(u,x|1<<i) for i in range(k) if not x>>i&1 and (q>>(x|1<<i))&1}
  if len(u)==2:opts|={tail(z,x) for z in pairS.get(u,()) if (z>>x)&1}
  elif len(u)<r:
   for a in range(n):
    if a in u:continue
    v=tuple(sorted(u+(a,)))
    if ((Q1[a] if len(v)==1 else Q2[v])>>x)&1:opts.add(f(v,x))
  return V.mex(opts)
 return f((),0), [f((a,),0) for a in range(n)]+[f((),1<<j) for j in range(k)]
def audit(path):
 rows=sum(json.load(open(path))['suites'],[]);pts=[(i%7,i//7) for i in range(49)]
 incid=[[] for p in pts]
 for a,b,c,d in combinations(range(49),4):
  if V.on(V.circle(pts[a],pts[b],pts[c]),pts[d]):
   e=sum(1<<v for v in (a,b,c,d))
   for v in (a,b,c,d):incid[v].append(e)
 def ok(s,a):return not any((s|1<<a)&e==e for e in incid[a])
 def subset(s,U):
  for a in U:
   if not ok(s,a):return False
   s|=1<<a
  return True
 counts=Counter();hits=[]
 for rid,row in enumerate(rows):
  pre=row['prefix'];live=row['live'];g=V.raw(len(live),row['edges'])
  for move in [-1,*range(len(live))]:
   typ='root' if move<0 else 'child';sa=pre+([] if move<0 else [live[move]])
   s=sum(1<<v for v in sa);vs=[v for v in live if v not in sa and ok(s,v)]
   if len(vs)<6:continue
   counts[typ+'_tested_ge6']+=1
   best=None
   # Any carrier with <=3 exceptions has >=3 points from first 6.
   for tri in combinations(vs[:6],3):
    h=V.circle(*(pts[v] for v in tri));c=[v for v in vs if V.on(h,pts[v])]
    if best is None or len(c)>len(best[0]):best=(c,h)
   c,h=best;o=[v for v in vs if v not in c];k=len(o);n=len(c)
   if k>3:continue
   r=3-sum(V.on(h,pts[v]) for v in sa);assert r>=1
   def profile(u):
    return sum(1<<x for x in range(1<<k) if subset(s, list(u)+[o[i] for i in V.bits(x)]))
   q0=profile([]);q1=[profile([v]) for v in c];q2={(a,b):profile([c[a],c[b]]) for a,b in combinations(range(n),2)}
   score,opts=general(n,k,r,q0,q1,q2);b=0 if move<0 else 1<<move
   assert score==g(b) and all(x==g(b|1<<live.index(v)) for v,x in zip(c+o,opts))
   hits.append([rid,move,len(vs),k,r,score]);counts[f'{typ}_min_off_{k}']+=1
 return dict(counts=dict(counts),hits=hits)
if __name__=='__main__':print(json.dumps(audit(sys.argv[1]),indent=2))
