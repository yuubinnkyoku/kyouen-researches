import functools,itertools,random,json,pathlib
from collections import Counter
def mex(s):
 i=0
 while i in s:i+=1
 return i
def solve(n,E):
 U=(1<<n)-1
 @functools.cache
 def oracle(S):
  return mex({oracle(S|1<<i) for i in range(n) if not S>>i&1 and not any(e & (S|1<<i)==e for e in E)})
 c=Counter()
 for S in [0]+[1<<i for i in range(n)]:
  V=[i for i in range(n) if not S>>i&1 and not any((S|1<<i)&e==e for e in E)]
  W=sum(1<<i for i in V)
  es={e&~S for e in E if not (e&~S)&~W}
  es={e for e in es if not any(f!=e and e&f==f for f in es)}
  c['queries']+=1
  if any(e.bit_count()!=2 for e in es):continue
  c['graph']+=1
  def adj(i,j):return i!=j and (1<<i|1<<j) not in es
  # Build topological order left-to-right. Reject every directed length-two path whose endpoints are nonadjacent.
  ticks=0
  def order(p,left):
   nonlocal ticks
   if not left:return p
   ticks+=1
   if ticks>3000:raise TimeoutError
   for x in sorted(left):
    if any(adj(a,b) and adj(b,x) and not adj(a,x) for a,b in itertools.combinations(p,2)):continue
    q=order(p+[x],left-{x})
    if q is not None:return q
  try:q=order([],set(V))
  except TimeoutError:c['unknown']+=1;continue
  if q is None:continue
  c['certified']+=1
  def lt(a,b):return a<b and (a==-1 or b==len(q) or adj(q[a],q[b]))
  @functools.cache
  def g(a,b):
   return mex({g(a,x)^g(x,b) for x in range(a+1,b) if lt(a,x) and lt(x,b)})
  assert g(-1,len(q))==oracle(S)
  for x in range(len(q)):assert g(-1,x)^g(x,len(q))==oracle(S|1<<q[x])
  c['children_checked']+=len(q)
 return c
if __name__=='__main__':
 r=random.Random(8064);cases=pathlib.Path(__file__).with_name('cases.txt').read_text().splitlines()[1:];real=Counter();syn=Counter()
 for line in cases:
  group,n,m,*es=map(int,line.split());assert len(es)==m;real+=solve(n,es)
 for k in range(80):
  n=8; a=list(range(n));r.shuffle(a);es=[1<<i|1<<j for i,j in itertools.combinations(range(n),2) if a[i]>a[j]];syn+=solve(n,es)
 print(json.dumps(dict(real=dict(real),synthetic=dict(syn)),sort_keys=True,indent=2))
