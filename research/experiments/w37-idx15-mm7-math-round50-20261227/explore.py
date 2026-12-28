import sys, os, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'research/experiments/w37-mm-deepcuts-round49-20261227'))
import base_model as M

print('ROOT', ROOT)
print('D1', len(M.D1), 'D2', len(M.D2), 'nvars', 372)
print('h1 sizes', collections.Counter(len(M.h1[j]) for j in range(372)))
print('h2 sizes', collections.Counter(len(M.h2[j]) for j in range(372)))
et={}
ev={j:pr for pr,js in M.E_var.items() for j in js}
mmv={j:ab for ab,j in M.MM_var.items()}
def typ(j):
    if j in M.pvar: return 'PAIR'
    if j in ev: return 'E'
    if j in mmv: return 'MM'
    if j in M.ZVars: return 'Z'
    if j in M.svars: return 'S'
    return '?'
print('types', collections.Counter(typ(j) for j in range(372)))
for t in ['PAIR','S','E','MM','Z']:
    c=collections.Counter((len(M.h1[j]),len(M.h2[j])) for j in range(372) if typ(j)==t)
    print(t,'(h1,h2) sizes', dict(c))
print('pair variables:')
for q,p in enumerate(M.pairs):
    print(q, 'var', p['var0'], 'd1', p['d1_endpoints'], 'd2', p['d2_points'], 'keys', list(p.keys()))
print('E_var keys', sorted(M.E_var))
print('MM_var keys', sorted(M.MM_var))
print('EApairs', sorted(pr for pr in M.Ecross if pr[0]<6))
print('E pairs', sorted(M.Ecross))
# N1 sets
import newcuts_model as N
print('O6A',N.O6A,'O6B',N.O6B)
print('EoA_pairs',N.EoA_pairs)
print('EoB_pairs',N.EoB_pairs)
print('zA',len(N.Z_SA),'zB',len(N.Z_SB))
# D2 point degrees and pair membership counts
pairpts=collections.Counter()
for q,p in enumerate(M.pairs):
    for x in p['d2_points']: pairpts[x]+=1
print('D2 point pair-membership histogram', collections.Counter(pairpts.get(p,0) for p in M.D2))
deg=collections.Counter()
for p in range(400):
    deg[p]=sum(1 for j in range(372) if p in M.h1[j] or p in M.h2[j])
print('degree histogram D1', collections.Counter(deg[p] for p in M.D1))
print('degree histogram D2', collections.Counter(deg[p] for p in M.D2))
print('degree vs pairhist', collections.Counter((deg[p],pairpts.get(p,0)) for p in M.D2))
print('D1 deg', [(p,deg[p]) for p in M.D1])
# lines per pair etc
# pair point sets and D2 points on E lines etc
# census
R41=os.path.join(ROOT,'research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv')
masks=[]
with open(R41,encoding='utf-8') as f:
    for ln in f:
        if ln.startswith('#') or not ln.strip(): continue
        _,hx=ln.rstrip('\n').split('\t'); masks.append(int(hx,16))
print('census masks', len(masks))
# analyze by P
byP=collections.Counter(); rows=[]
for m in masks:
    sel=[(m>>M.cand[j])&1 for j in range(372)]
    P=tuple(q for q in range(12) if sel[M.pvar[q]])
    byP[P]+=1
    if P==(0,2,6):
        E={pr:sum(sel[j] for j in M.E_var[pr]) for pr in M.E_var}
        EA=sum(E[pr] for pr in E if pr[0]<6); EB=sum(E[pr] for pr in E if pr[0]>=6)
        MMs=sum(sel[j] for j in M.MM_var.values()); Z=sum(sel[j] for j in M.ZVars)
        e0A=sum(E[pr] for pr in N.O6A); e0B=sum(E[pr] for pr in N.O6B)
        EoA=sum(E[pr] for pr in N.EoA_pairs); EoB=sum(E[pr] for pr in N.EoB_pairs)
        zA=sum(sel[j] for j in N.Z_SA); zB=sum(sel[j] for j in N.Z_SB)
        rows.append((MMs,EA,EB,Z,e0A,e0B,EoA,EoB,zA,zB,E))
print('byP', dict(byP))
print('idx15 census count', len(rows))
dist=collections.Counter(r[0] for r in rows)
print('MM distribution idx15 census', dict(sorted(dist.items())))
for r in sorted(rows,key=lambda r:(r[0],r[1:])):
    print('MM=%d EA=%d EB=%d Z=%d e0A=%d e0B=%d EoA=%d EoB=%d zA=%d zB=%d'%r[:10])
    print('   E:', {('%d,%d'%pr):v for pr,v in sorted(r[10].items()) if v})
