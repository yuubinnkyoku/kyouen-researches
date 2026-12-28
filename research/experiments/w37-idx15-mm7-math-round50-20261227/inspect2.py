import sys, os, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
ev={j:pr for pr,js in M.E_var.items() for j in js}
mmv={j:ab for ab,j in M.MM_var.items()}
def typ(j):
    if j in M.pvar: return 'PAIR'
    if j in ev: return 'E'
    if j in mmv: return 'MM'
    if j in M.ZVars: return 'Z'
    if j in M.svars: return 'S'
    return '?'
for p in [0,1,11,18,53,213,160,303,259,111,8,17,26,35,37,55]:
    inc=[j for j in range(372) if p in M.h1[j] or p in M.h2[j]]
    print('point',p,'dem',M.dem[p],'type','D1' if p in M.D1 else 'D2','inc types',dict(collections.Counter(typ(j) for j in inc)), 'incs',[(j,typ(j)) for j in inc])
# singleton structure
print('--- singleton owners/targets')
for j in sorted(M.svars)[:20]:
    print(j, 'h1', M.h1[j], 'owner,point,target', M.sing_meta[j], 'h2', M.h2[j], 'h2 types', [(p, 'pair' if any(p in M.pairs[q]['d2_points'] for q in range(12)) else '') for p in M.h2[j]])
# point type counts
pairpts={}
for q,p in enumerate(M.pairs):
    for x in p['d2_points']: pairpts[x]=q
print('counts: D1',len(M.D1),'pair D2',len(pairpts),'other D2',len(M.D2)-len(pairpts))
# for each D2 type, incidences by var type
stats=collections.defaultdict(lambda: collections.Counter())
for p in M.D2:
    # classify: pair point of q, or other; degree
    ks=tuple(sorted(collections.Counter(typ(j) for j in range(372) if p in M.h2[j]).items()))
    stats[ks][p in pairpts]+=1
for k,v in sorted(stats.items(), key=lambda kv:str(kv[0])):
    print('D2 incidence pattern',dict(k),'pairpoint' ,dict(v))
# D1 incidence pattern
ks=collections.Counter()
for p in M.D1:
    ks[tuple(sorted(collections.Counter(typ(j) for j in range(372) if p in M.h1[j] or p in M.h2[j]).items()))]+=1
print('D1 patterns',dict(ks))
# For each non-pair D2 point: which point categories? E lines counts etc.
# E_var[pr] each line h2 distribution over pairs
print('--- E line h2 pair memberships examples')
for pr in sorted(M.E_var)[:5]:
    print('pr',pr)
    for j in M.E_var[pr]:
        h2=M.h2[j]
        print(' j',j,'pairpts per q',dict(collections.Counter(pairpts[p] for p in h2 if p in pairpts)),'nonpair',len([p for p in h2 if p not in pairpts]))
print('--- MM line example')
for ab,j in list(sorted(M.MM_var.items()))[:3]:
    print(ab,j,'h2',[(p,pairpts.get(p)) for p in M.h2[j]])
print('--- Z line example')
for j in sorted(M.ZVars)[:5]:
    print(j,'h2 anypair',sum(1 for p in M.h2[j] if p in pairpts),'h2',M.h2[j])
# E_var line h2 pair distribution overall
cE=collections.Counter()
for pr,js in M.E_var.items():
    for j in js:
        cE[tuple(sorted(collections.Counter(pairpts[p] for p in M.h2[j] if p in pairpts).items()))]+=1
print('E h2 pairpt distributions',cE)
cM=collections.Counter()
for ab,j in M.MM_var.items():
    cM[tuple(sorted(collections.Counter(pairpts[p] for p in M.h2[j] if p in pairpts).items()))]+=1
print('MM h2 pairpt distributions',cM)
# singleton target incidence: h2 pairpts
cS=collections.Counter()
for j in M.svars:
    own,u,t=M.sing_meta[j]
    cS[tuple(sorted(collections.Counter(pairpts.get(p,-1) for p in M.h2[j]).items()))]+=1
print('S h2 pairpt distributions',cS)
