import json,sys,itertools
from functools import cache
def mex(s):
 i=0
 while i in s:i+=1
 return i
def run(n,E):
 @cache
 def sg(S):
  return mex({sg(S|1<<i) for i in range(n) if not S>>i&1 and not any(e&(S|1<<i)==e for e in E)})
 # Edge blocks by cycles: merge all edges on each fundamental cycle.
 edges=[(a,b) for a,b in itertools.combinations(range(n),2) if (1<<a|1<<b) not in E]; parent=list(range(len(edges)));tree=[[] for _ in range(n)]
 def find(i):
  while parent[i]!=i:i=parent[i]
  return i
 def path(a,b,p):
  if a==b:return []
  for c,i in tree[a]:
   if c!=p:
    x=path(c,b,a)
    if x is not None:return [i]+x
 for i,(a,b) in enumerate(edges):
  x=path(a,b,-1)
  if x is None:tree[a].append((b,i));tree[b].append((a,i))
  else:
   for j in x:parent[find(j)]=find(i)
 D={}
 for i,(a,b) in enumerate(edges):D[find(i)]=D.get(find(i),0)|1<<a|1<<b
 @cache
 def local(B,S):
  return mex({local(B,S|1<<i) for i in range(n) if B>>i&1 and not S>>i&1 and not any((S|1<<i)&e==e for e in E)})
 children=[mex({local(B,1<<a|1<<b) for B in D.values() if B>>a&1 for b in range(n) if a!=b and B>>b&1 and tuple(sorted((a,b))) in edges}) for a in range(n)]
 assert children==[sg(1<<a) for a in range(n)] and mex(set(children))==sg(0)
 return [n,len(D),max((B.bit_count() for B in D.values()),default=0),sg(0)]
if __name__ == "__main__":
 rows=[list(map(int,s.split())) for s in open(sys.argv[1]).read().splitlines()[1:]]
 print(json.dumps([run(n,e) for _,n,m,*e in rows]))
