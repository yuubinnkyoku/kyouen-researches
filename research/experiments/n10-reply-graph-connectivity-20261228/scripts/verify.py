import csv, itertools, collections, hashlib, json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'input/source.csv'
rows=list(csv.DictReader(p.open()))
N=10
# All 8 symmetries are realized by transpose and independent reflections.
def act(v,swap,rx,ry):
    x,y=v%N,v//N
    if swap: x,y=y,x
    if rx: x=N-1-x
    if ry: y=N-1-y
    return y*N+x
edges=set()
seen=set()
for row in rows:
    u,v=map(int,(row['first_id'],row['winning_second_reply_id']))
    assert u!=v and row['result_for_first_player']=='LOSS'
    assert (u%N,u//N)==(int(row['first_x']),int(row['first_y']))
    assert (v%N,v//N)==(int(row['reply_x']),int(row['reply_y']))
    orbit={act(u,*g) for g in itertools.product([0,1], repeat=3)}
    assert not seen & orbit
    seen |= orbit
    for g in itertools.product([0,1],repeat=3):
        edges.add(tuple(sorted((act(u,*g),act(v,*g)))))
assert seen==set(range(N*N))
C={44,45,54,55}
assert len(rows)==15
adj={i:set() for i in seen}
for u,v in edges:
    adj[u].add(v);adj[v].add(u)
assert all(len(adj[u])==1 and adj[u]<=C for u in seen-C)
assert all(len(adj[u]&C)==2 for u in C)
assert len(edges)==100
D={}
for s in seen:
    d={s:0}; q=collections.deque([s])
    while q:
        u=q.popleft()
        for v in adj[u]:
            if v not in d:d[v]=d[u]+1;q.append(v)
    assert len(d)==100
    D[s]=max(d.values())
result={'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'vertices':len(seen),'edges':len(edges),'center':sorted(C),'outer_vertices':len(seen-C),'center_cycle_edges':[e for e in sorted(edges) if set(e)<=C],'spanning_subgraph_diameter':max(D.values()),'spanning_subgraph_radius':min(D.values()),'edges_list':sorted(edges),'trust_boundary':'Uses K0022 exact-search classifications as premises; verifies orbit expansion and graph only.'}
print(json.dumps(result,indent=2))
