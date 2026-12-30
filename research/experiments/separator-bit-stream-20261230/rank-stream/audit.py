import sys
from collections import Counter
raw=peak=0
for line in open(sys.argv[1]).read().splitlines()[1:]:
 _,n,m,*E=map(int,line.split()); assert len(E)==m
 F=[{} for _ in range(n+1)]
 for x in range(1<<n):
  if all(x&e!=e for e in E): F[x.bit_count()][x]=0
 ref={}
 for row in reversed(F):
  for x in row:
   kids={ref[x|1<<i] for i in range(n) if not x>>i&1 and (x|1<<i) in ref}
   ref[x]=next(j for j in range(n+1) if j not in kids)
 above={}; p=0
 for k in reversed(range(n+1)):
  import itertools
  cur={}
  for cs in itertools.combinations(range(n),k):
   x=sum(1<<i for i in cs)
   if any(x&e==e for e in E): continue
   kids={above[x|1<<i] for i in range(n) if (x|1<<i) in above}
   cur[x]=next(j for j in range(n+1) if j not in kids)
   assert cur[x]==ref[x]
  p=max(p,len(above)+len(cur));above=cur
 peak+=p;raw+=len(ref)
print(raw,peak)
