import sys
from math import comb
from functools import cache
R=[list(map(int,l.split())) for l in open(sys.argv[1]).read().splitlines()[1:]]
cert=alln=beyond=root=large=crosslarge=multicap=0; sizes={}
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
  blocks={}
  for i in range(n):
   b=1<<i
   if not b&U:continue
   inc=[e for e in D if e&b]
   ranks={e.bit_count() for e in inc}
   if not inc:B=b;r=1
   elif len(ranks)!=1:continue
   else:
    r=ranks.pop()-1;B=b
    for e in inc:B|=e
    if sum(e.bit_count()==r+1 and e&B==e for e in D)!=comb(B.bit_count(),r+1):continue
   blocks[B,r]=blocks.get((B,r),0)+1
  if any(k<r for (B,r),k in blocks.items()):continue
  if sum(B.bit_count() for B,r in blocks)!=U.bit_count() or any(B&C for B,r in blocks for C,t in blocks if (B,r)!=(C,t)):continue
  assert sg(s)==sum(r for B,r in blocks)%2;cert+=1
  multicap+=any(r>1 for B,r in blocks)
  blocks={B for B,r in blocks}
  root+=not s;large+=U.bit_count()>=6;sizes[U.bit_count()]=sizes.get(U.bit_count(),0)+1
  crosslarge+=(U.bit_count()>=6 and any(not any(x&B==x for B in blocks) for x in D))
  beyond+=any(not any(x&B==x for B in blocks) for x in D)
print(alln,cert,beyond,root,large,crosslarge,multicap,sorted(sizes.items()))
