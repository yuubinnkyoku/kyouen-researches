from itertools import permutations
from functools import cache
from collections import Counter
import sys
@cache
def canon(n,E):
 best=E
 for p in permutations(range(n)):
  t=tuple(sorted(sum(1<<p[i] for i in range(n) if e>>i&1) for e in E))
  best=min(best,t)
 return n,best
def sig(n,E,s,gate):
 D={e&~s for e in E}; assert 0 not in D
 blocked=sum(e for e in D if e.bit_count()==1)
 D={e for e in D if not blocked&e}
 D={e for e in D if not any(t!=e and t&e==t for t in D)}
 core=0
 for e in D:core|=e
 I=[i for i in range(n) if core>>i&1]
 f=(((1<<n)-1)&~(s|blocked|core)).bit_count()%2
 if len(I)>5:return None,f
 key=(len(I),tuple(sorted(sum(1<<j for j,i in enumerate(I) if e>>i&1) for e in D)))
 return (canon(*key) if gate==2 else key),f
def run(cases,gate):
 trans={}; stats=Counter();roots=[]
 for _,n,m,*E in cases:
  @cache
  def sg(s):
   stats['entered']+=1
   k,f=sig(n,E,s,gate) if gate else (None,0)
   if k in trans:stats['hits']+=1;return trans[k]^f
   stats['expanded']+=1
   a={sg(s|1<<i) for i in range(n) if not s>>i&1 and all((s|1<<i)&e!=e for e in E)}
   z=0
   while z in a:z+=1
   if k is not None:trans[k]=z^f
   return z
  roots.append(sg(0))
 return roots,dict(stats),len(trans)
C=[list(map(int,l.split())) for l in open(sys.argv[1]).read().splitlines()[1:]]
from time import perf_counter
from statistics import median
times=[[] for _ in range(3)]
for r in range(9):
 for j in range(3):
  g=(j+r)%3;canon.cache_clear();t=perf_counter(); z=run(C,g);times[g].append(perf_counter()-t)
  if r==0 and g==0:ref=z[0]
  assert z[0]==ref
  if r==0:print(g,z)
print('median seconds',list(map(median,times)))
# Untimed independent exhaustive check of every proposed cross-board cache identity.
groups={};check=0
for _,n,m,*E in C:
 full=(1<<n)-1
 raw={}
 for s in range(full,-1,-1):
  if any(s&e==e for e in E):continue
  opts={raw[s|1<<i] for i in range(n) if not s>>i&1 and s|1<<i in raw}
  z=next(g for g in range(n+1) if g not in opts);raw[s]=z
  k,f=sig(n,E,s,2)
  if k is not None:
   assert groups.setdefault(k,z^f)==z^f
   check+=1
print('exhaustive micro hits, classes',check,len(groups))
