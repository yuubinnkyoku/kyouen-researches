from functools import cache
from pathlib import Path
for path in ['fixed27.txt','holdout36.txt','fresh36.txt','new36.txt']:
 data=[list(map(int,line.split())) for line in Path(path).read_text().splitlines()]
 assert len(data)==1+data[0][0]
 total=nodes=arcs=children=0
 for group,n,m,*edges in data[1:]:
  assert len(edges)==m and all(2<=e.bit_count()<=4 and e<(1<<n) for e in edges)
  @cache
  def rec(s):
   global arcs
   if any((s&e)==e for e in edges): raise ValueError('illegal')
   v=set()
   for i in range(n):
    t=s|(1<<i)
    if t==s or any((t&e)==e for e in edges):continue
    arcs+=1;v.add(rec(t))
   z=0
   while z in v:z+=1
   return z
  a=rec(0);total+=a
  children+=a+sum(rec(1<<i) for i in range(n))
  nodes+=rec.cache_info().currsize
  rec.cache_clear()
 print(path,'root checksum',total,'joint checksum',children,'legal states',nodes,'legal transitions',arcs)
