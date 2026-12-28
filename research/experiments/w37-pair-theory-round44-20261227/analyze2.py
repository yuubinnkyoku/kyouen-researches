import json, os, collections, itertools
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
R42=os.path.join(ROOT,'research/experiments/w37-pair-decomposition-round42-20261227')
R41=os.path.join(ROOT,'research/experiments/w37-known-anchor-census-round41-20261227')
G=json.load(open(os.path.join(R42,'G144_on_pairs.json')))
print('G sample',G[:3])
A=set(range(6)); B=set(range(6,12)); XA={0,3,5}; YA={1,2,4}; XB={6,8,11}; YB={7,9,10}
O6={tuple(sorted(x)) for x in [(0,1),(2,5),(3,4),(6,9),(7,8),(10,11)]}
M=set()
for S in [XA,YA,XB,YB]:
    for i,j in itertools.combinations(sorted(S),2): M.add(tuple(sorted((i,j))))
E=set(itertools.combinations(sorted(A),2))|set(itertools.combinations(sorted(B),2))
Eother=E-O6
# analyze G: does it preserve X/Y? blocks?
maps=collections.Counter()
for g in G:
    # g list permutation images of 0..11?
    imgA=tuple(sorted(g[i] for i in A)); imgB=tuple(sorted(g[i] for i in B))
    maps[(imgA==tuple(sorted(A)), imgA==tuple(sorted(B)))]+=1
print('G block preservation',maps)
# colour membership consistency
col={**{i:'X' for i in XA|XB},**{i:'Y' for i in YA|YB}}
pres=collections.Counter()
for g in G:
    # does g map X set to X or Y etc
    imgX=tuple(sorted(g[i] for i in XA|XB))
    pres[(imgX==tuple(sorted(XA|XB)), imgX==tuple(sorted(YA|YB)), imgX==tuple(sorted(XA|YA)))]+=1
print('G colour global',pres)

def ptype(P):
    return (len(set(P)&A),len(set(P)&B), sum((tuple(sorted(p)) in O6) for p in itertools.combinations(sorted(P),2)), sum((tuple(sorted(p)) in M) for p in itertools.combinations(sorted(P),2)), sum((tuple(sorted(p)) in Eother) for p in itertools.combinations(sorted(P),2)))
# Known P from census? load table directly
rows=[]
with open(os.path.join(R41,'pairline_orbit_census_round42.tsv')) as f:
    for line in f:
        if line.startswith('#') or not line.strip(): continue
        p=line.rstrip().split('\t'); idx=int(p[0]); k=int(p[1]); mask=int(p[2]); pairs=tuple(int(x) for x in p[3].split(',')) if p[3] else (); osz=int(p[4]); known=int(p[5]); cnt=int(p[6]); rows.append(dict(idx=idx,k=k,mask=mask,pairs=pairs,osz=osz,known=known,cnt=cnt))
known=[r for r in rows if r['known']]
excl=[r for r in rows if not r['known']]
print('known orbits:')
for r in known: print(r['idx'],r['pairs'],'osz',r['osz'],'cnt',r['cnt'],'type',ptype(r['pairs']))
print('remaining5 types:')
for r in excl:
    if r['idx'] in [3,5,14,15,32]: print(r['idx'],r['pairs'],'osz',r['osz'],'type',ptype(r['pairs']))
# enumerate orbit reps by P patterns: for each G orbit find representative; map all subsets to orbit idx
rows_by_idx={r['idx']:r for r in rows}
# assign orbit idx from table: orbit of mask -> minimal element under G, match to rep
orbit_of={}
for mask in range(4096):
    orb={sum(g[i]<<i for i in range(12)) for g in G}
    m=min(orb)
    # find row with mask=m
    for r in rows:
        if r['mask']==m: orbit_of[mask]=r['idx']; break
assert len(orbit_of)==4096
print('check sizes',collections.Counter(len({sum(g[i]<<i for i in range(12)) for g in G}) for _ in [0]))
# aggregate known subset counts by basic stats
stat=collections.Counter()
for mask in range(4096):
    r=rows_by_idx[orbit_of[mask]]
    P=tuple(i for i in range(12) if mask>>i&1)
    k=len(P); inA=[i for i in P if i<6]; inB=[i for i in P if i>=6]
    # classify block patterns
    def cat(S):
        if len(S)==0: return '0'
        if len(S)==1: return '1'
        if len(S)==2:
            t=tuple(sorted(S))
            if t in O6: return 'O6'
            if t in M: return 'M'
            if t in Eother: return 'Eo'
        return 'other'
    stat[(k,cat(inA),cat(inB),r['known'])]+=1
print('patterns (k,catA,catB,known)->#subsets:')
for k,v in sorted(stat.items()): print(k,v)
