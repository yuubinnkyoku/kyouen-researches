import json,sys,itertools
from collections import Counter
cases=[list(map(int,l.split())) for l in open(sys.argv[1]).read().splitlines()[1:]]
res=Counter()
for (_,n,m,*E),row in zip(cases,json.load(open(sys.argv[2]))['rows'],strict=True):
 legal=lambda x:all(x&e!=e for e in E)
 V={};full=(1<<n)-1
 for x in reversed(range(1<<n)):
  if legal(x): V[x]=any(not V[x|1<<v] for v in range(n) if not x>>v&1 and x|1<<v in V)
 for name in ('dense','pair','triple','oracle'):
  K=row[name]['K'];U=full^K
  B={x:False for x in V if x&~K==0};peak=len(B)
  while U:
   C=U&-U
   while True:
    N=C|sum(1<<v for v in range(n) if (U&~C)>>v&1 and any(legal((1<<v)|(1<<i)) for i in range(n) if C>>i&1))
    if N==C:break
    C=N
   U^=C;last={};bag=[i for i in range(n) if (C|K)>>i&1]
   for k in reversed(range(1,len(bag)+1)):
    cur={}
    for I in itertools.combinations(bag,k):
     x=sum(1<<i for i in I)
     if not x&C or not legal(x):continue
     cur[x]=any(not last[x|1<<i] for i in bag if x|1<<i in last)
     assert cur[x]==V[x]
     y=x&C
     if not cur[x] and y.bit_count()==1:B[x^y]=True
    peak=max(peak,len(B)+len(last)+len(cur));last=cur
  for x in sorted(B,reverse=True):
   B[x]|=any(not B[x|1<<i] for i in range(n) if not x>>i&1 and x|1<<i in B)
   assert B[x]==V[x]
  res[name]+=peak
print(dict(res))
