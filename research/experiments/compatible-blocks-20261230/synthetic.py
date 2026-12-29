import random,json,itertools
from verify import run
r=random.Random(8096)
random_cases=[]
for k in range(200):
 n=8;E=set()
 for rank,p in [(2,.45),(3,.1),(4,.04)]:
  for v in itertools.combinations(range(n),rank):
   e=sum(1<<i for i in v)
   if not any(f&e==f for f in E) and r.random()<p:E.add(e)
 random_cases.append(run(n,E))
# Long connected compatible graph made from triangles sharing articulation vertices.
chains=[]
for k in (3,6,12,24):
 n=2*k+1
 C={tuple(sorted(pair)) for j in range(k) for pair in itertools.combinations((2*j,2*j+1,2*j+2),2)}
 E=[1<<a|1<<b for a,b in itertools.combinations(range(n),2) if (a,b) not in C]
 # Some triangle cliques themselves forbidden, exercising higher edges.
 E.extend(7<<(2*j) for j in range(0,k,2))
 chains.append(run(n,E))
print(json.dumps({'random_cases':len(random_cases),'random_multiblock':sum(x[1]>1 for x in random_cases),'chains':chains}))
