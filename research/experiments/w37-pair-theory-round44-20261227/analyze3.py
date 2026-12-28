import json, os, collections, itertools
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
R42=os.path.join(ROOT,'research/experiments/w37-pair-decomposition-round42-20261227')
R41=os.path.join(ROOT,'research/experiments/w37-known-anchor-census-round41-20261227')
G=json.load(open(os.path.join(R42,'G144_on_pairs.json')))
A=set(range(6)); B=set(range(6,12)); XA={0,3,5}; YA={1,2,4}; XB={6,8,11}; YB={7,9,10}
O6={tuple(sorted(x)) for x in [(0,1),(2,5),(3,4),(6,9),(7,8),(10,11)]}
M=set(); Ecross=set()
for X,Y in [(XA,YA),(XB,YB)]:
    for a,b in itertools.combinations(sorted(X),2): M.add((a,b))
    for a,b in itertools.combinations(sorted(Y),2): M.add((a,b))
    for a in X:
        for b in Y: Ecross.add(tuple(sorted((a,b))))
Eother=Ecross-O6
print(len(O6),len(M),len(Ecross),len(Eother))
# all pair set universe
allpairs=[tuple(sorted(x)) for x in itertools.combinations(range(12),2)]
# check G preserves each class
for name,S in [('O6',O6),('M',M),('Eother',Eother),('cross',set(allpairs)-O6-M-Eother)]:
    maps=collections.Counter()
    for g in G:
        imgs={tuple(sorted((g[a],g[b]))) for a,b in S}
        maps[imgs==S]+=1
    print(name,'G-invariant?',maps)
# check G maps O6 pairs within A to O6 pairs within? some cross?
for g in G[:3]:
    print('g',g,'O6 imgs',[tuple(sorted((g[a],g[b]))) for a,b in sorted(O6)])
# rows parse and assign orbits by minimal under G: build orbit map id per mask using union find via rows reps
rows=[]
with open(os.path.join(R41,'pairline_orbit_census_round42.tsv')) as f:
    for line in f:
        if line.startswith('#') or not line.strip(): continue
        p=line.rstrip().split('\t'); rows.append(dict(idx=int(p[0]),k=int(p[1]),mask=int(p[2]),pairs=tuple(int(x) for x in p[3].split(',')) if p[3] else (),osz=int(p[4]),known=int(p[5]),cnt=int(p[6])))
rep2idx={r['mask']:r['idx'] for r in rows}
print('DEBUG',len(rows),len(rep2idx),rep2idx.get(0),list(rep2idx.items())[:3],rows[0])
orbit_of={}
for mask in range(4096):
    orb={sum(g[i]<<i for i in range(12) if (mask>>i)&1) for g in G}
    found=[rep2idx[m] for m in orb if m in rep2idx]
    assert len(found)==1,(mask,found)
    orbit_of[mask]=found[0]
rows_by_idx={r['idx']:r for r in rows}
print('orbit_of ok',len(set(orbit_of.values())))
# check consistency orbit_of[mask]==orbit_of[g(mask)] for sample all g few masks
for mask in range(4096):
    for g in G[:5]:
        im=sum(g[i]<<i for i in range(12) if mask>>i&1)
        assert orbit_of[im]==orbit_of[mask]
# classify each P by per-block structure
def blockcat(S):
    S=set(S)
    if len(S)==0: return '0'
    if len(S)==1: return '1'
    if len(S)==2:
        t=tuple(sorted(S))
        if t in O6: return 'O6'
        if t in M: return 'M'
        if t in Eother: return 'Eo'
    if len(S)==3:
        if len(set(S)&(XA if S<=A else XB))==3: return 'XXX'
        if len(set(S)&(YA if S<=A else YB))==3: return 'YYY'
        return 'mix'
    return 'other'
stat=collections.Counter()
for mask in range(4096):
    r=rows_by_idx[orbit_of[mask]]
    P=[i for i in range(12) if mask>>i&1]
    stat[(len(P),blockcat([i for i in P if i<6]),blockcat([i for i in P if i>=6]),r['known'])]+=1
print('patterns (k,catA,catB,known)->#subsets:')
for k,v in sorted(stat.items()): print(k,v)
# print known orbits with types
print('known orbits')
for r in rows:
    if r['known']:
        P=r['pairs']; print(r['idx'],P,'osz',r['osz'],'cnt',r['cnt'],'A',blockcat([i for i in P if i<6]),'B',blockcat([i for i in P if i>=6]))
print('remaining5')
for r in rows:
    if not r['known'] and r['idx'] in [3,5,14,15,32]:
        P=r['pairs']; print(r['idx'],P,'osz',r['osz'],'A',blockcat([i for i in P if i<6]),'B',blockcat([i for i in P if i>=6]))
