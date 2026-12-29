from itertools import combinations
from collections import defaultdict,Counter
import random,json
def det(P):
 x,y=P[0];q=x*x+y*y
 (a,b,c),(d,e,f),(g,h,i)=[(u-x,v-y,u*u+v*v-q) for u,v in P[1:]]
 return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def carriers(P):
 n=len(P);out=set()
 for I in combinations(range(n),3):
  A=[P[i] for i in I];S=sum(1<<i for i in I)
  for j in range(n):
   if not S>>j&1 and det(A+[P[j]])==0:S|=1<<j
  if S.bit_count()>=4:out.add(S)
 return out
def bits(x):
 while x:
  a=x&-x;yield a;x^=a
def circuits(C,q):
 return {sum(s) for X in C for s in combinations(bits(X),q)}
def elimination(E):
 E=list(E)
 for A,B in combinations(E,2):
  for v in bits(A&B):
   U=(A|B)^v
   if not any(D&U==D for D in E):return False
 return True
def aug(n,E):
 I=[s for s in range(1<<n) if not any(e&s==e for e in E)]
 T=set(I)
 for A in I:
  bad=0
  for b in bits(((1<<n)-1)^A):
   if A|b not in T:bad|=b
  U=A|bad
  if U.bit_count()<=A.bit_count():continue
  for B in I:
   if B.bit_count()>A.bit_count() and B&U==B:return False
 return True
def structure(C,q):
 C=set(C)
 if q>=5:return all(not(A&B) for A,B in combinations(C,2))
 while C:
  comp={C.pop()};change=True
  while change:
   new={B for B in C if any(A&B for A in comp)}
   change=bool(new);comp|=new;C-=new
  if len(comp)==1:continue
  if any(A.bit_count()!=4 for A in comp):return False
  U=0
  for A in comp:U|=A
  groups=defaultdict(int);L=sorted(comp)
  for v in bits(U):
   groups[tuple(i for i,A in enumerate(L) if A&v)]|=v
  ps=list(groups.values())
  if any(p.bit_count()!=2 for p in ps) or {p|r for p,r in combinations(ps,2)}!=comp:return False
 return True
grid=[(i,j) for i in range(3) for j in range(3)]
boards=[tuple(grid[i] for i in range(9) if b>>i&1) for b in range(1<<9)]
rng=random.Random(20261229)
grid4=[(i,j) for i in range(4) for j in range(4)]
boards += [tuple(rng.sample(grid4,rng.randrange(5,11))) for _ in range(200)]
pairboards=[]
for k in range(3,7):
 for _ in range(1000):
  xy=[(x,rng.randrange(1,1000)) for x in rng.sample(range(1,1000),k)]
  P=tuple((x,y*s) for x,y in xy for s in (-1,1))
  C=carriers(P)
  wanted={3<<(2*i)|3<<(2*j) for i,j in combinations(range(k),2)}
  if C==wanted:break
 else:raise AssertionError(k)
 pairboards.append(P)
boards+=pairboards
boards.append(((5,0),(-5,0),(0,5),(0,-5),(3,4),(0,-1),(0,25)))
counts=Counter();aug_checks=0;carriers_count=0
for P in boards:
 C=carriers(P);carriers_count+=len(C)
 for q in (4,5,6):
  A={s for s in C if s.bit_count()>=q};E=circuits(A,q)
  x=elimination(E);y=structure(A,q)
  assert x==y,(P,q,A)
  counts[f'q{q}_matroid' if x else f'q{q}_nonmatroid']+=1
  if len(P)<=8:
   assert aug(len(P),E)==x
   aug_checks+=1
print(json.dumps(dict(boards=len(boards),q_checks=3*len(boards),augmentation_checks=aug_checks,active4_carriers=carriers_count,counts=counts,paired_witnesses=[len(P) for P in pairboards]),indent=2))
