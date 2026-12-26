import sys
sys.path.insert(0,'.')
import common
pts, lines, through, pop = common.get_geom()
N=400
bad=[]
for a in range(N):
    m=set()
    for p in through[a]:
        for b in through[p]:
            if b!=a: m.add(b)
    if len(m)!=56: bad.append((a,len(m)))
print('bad adj counts',len(bad),bad[:20])
# alternative adjacency from lines intersection
adj=set()
for p in range(N):
    ls=through[p]
    for i in range(len(ls)):
        for j in range(i+1,len(ls)):
            adj.add((ls[i],ls[j])); adj.add((ls[j],ls[i]))
print('adj pairs distinct', len(adj))
cnt=[0]*N
for a,b in adj: cnt[a]+=1
from collections import Counter
print(Counter(cnt))
# inspect line27
print('line27',lines[27], 'through pts', [sorted(through[p]) for p in lines[27]])
print('through[3]',through[3],'through[27]?', len(through[27]))
print('through duplicate?', [p for p in range(N) if len(set(through[p]))!=8])
print('lines duplicate?', len(set(lines)), set(len(set(L)) for L in lines))
