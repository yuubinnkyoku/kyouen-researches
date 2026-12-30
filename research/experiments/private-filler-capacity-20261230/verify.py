import sys
from functools import cache
R=[list(map(int,l.split())) for l in open(sys.argv[1]).read().splitlines()[1:]]
cert=alln=beyond=root=large=crosslarge=0; sizes={}
for _,n,m,*edges in R:
 E=set(edges);F=(1<<n)-1
 @cache
 def sg(s):
  z={sg(s|1<<i) for i in range(n) if not s>>i&1 and not any(e&(s|1<<i)==e for e in E)}
  return next(i for i in range(n+1) if i not in z)
 sg(0)
 for s in range(1<<n):
  if any(e&s==e for e in E):continue
  alln+=1; D={e&~s for e in E}; dead=sum(x for x in D if x.bit_count()==1);U=F&~(dead|s)
  D={x for x in D if not x&~U};D={x for x in D if not any(y!=x and y&x==y for y in D)}
  blocks=set()
  for i in range(n):
   b=1<<i
   if not b&U:continue
   inc=[e for e in D if e&b]
   if any(e.bit_count()!=2 for e in inc):continue
   B=b|sum(e^b for e in inc)
   if all((1<<a|1<<j) in D for a in range(n) for j in range(a) if B>>a&1 and B>>j&1):blocks.add(B)
  if sum(x.bit_count() for x in blocks)!=U.bit_count() or any(x&y for x in blocks for y in blocks if x!=y):continue
  assert sg(s)==len(blocks)%2;cert+=1
  root+=not s;large+=U.bit_count()>=6;sizes[U.bit_count()]=sizes.get(U.bit_count(),0)+1
  crosslarge+=(U.bit_count()>=6 and any(not any(x&B==x for B in blocks) for x in D))
  beyond+=any(not any(x&B==x for B in blocks) for x in D)
print(alln,cert,beyond,root,large,crosslarge,sorted(sizes.items()))
