from math import gcd
from collections import Counter
P=[(5,0),(-5,0),(0,5),(0,-5),(3,4)]
D=Counter()
nn=0
for a in range(-150,151):
 for b in range(-150,151):
  if gcd(a,b)!=1:continue
  nn+=1
  X,Y=zip(*[(x*a-y*b,x*b+y*a) for x,y in P]);W=max(X)-min(X);H=max(Y)-min(Y)
  if W==H:D[W]+=1
for t in range(1,1501):
 E=0
 if t%10==0:
  a=t//10
  E=4*sum(gcd(a,b)==1 for b in range(-(a//2),a//3+1))
 assert E==D[t],(t,E,D[t])
print(nn, sum(D.values()), sorted(D.items())[:10])
