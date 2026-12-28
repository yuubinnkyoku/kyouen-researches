import sys, os, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
ev={j:pr for pr,js in M.E_var.items() for j in js}
mmv={j:ab for ab,j in M.MM_var.items()}
def typ(j):
    if j in M.pvar: return 'PAIR'
    if j in ev: return 'E0' if ev[j] in M.O6 else 'Eo'
    if j in mmv: return 'MM'
    if j in M.ZVars: return 'Z'
    if j in M.svars: return 'S'
    return '?'
P=[0,2,6]
fixed={M.pvar[q]:(1 if q in P else 0) for q in range(12)}
for j,(own,u,t) in M.sing_meta.items():
    if own in P: fixed[j]=0
pairq={}
for q,p in enumerate(M.pairs):
    for x in p['d2_points']: pairq[x]=q
deg={p:sum(1 for j in range(372) if p in M.h1[j] or p in M.h2[j]) for p in range(400)}
MMp=set(p for p in M.D2 if deg[p]==7)
OTp=set(p for p in M.D2 if deg[p]==8 and p not in pairq)
D6p=set(p for p in M.D2 if deg[p]==6)
def inc(p): return [j for j in range(372) if p in M.h1[j] or p in M.h2[j]]
for cname,ps in [('D1',M.D1),('pair',sorted(pairq)),('MMp',sorted(MMp)),('OTp',sorted(OTp)),('D6p',sorted(D6p))]:
    stats=collections.Counter()
    for p in ps:
        incs=inc(p)
        f=[j for j in incs if j in fixed]; u=[j for j in incs if j not in fixed]
        fpos=sum(fixed[j] for j in f)
        resid=M.dem[p]-fpos
        # forced zero vars in u? none initially
        stats[(len(incs),len(f),fpos,resid,tuple(sorted(collections.Counter(typ(j) for j in u).items())))]+=1
    print('===',cname,len(ps))
    for k,v in sorted(stats.items(),key=lambda kv:str(kv[0])): print('  ',v,k)
# detailed tight OTp: list equations with residual and z vars etc
print('\nOTp equations: distribution of #residual S per point')
cnt=collections.Counter()
for p in sorted(OTp):
    u=[j for j in inc(p) if j not in fixed]
    cnt[(sum(1 for j in u if typ(j)=='S'),sum(1 for j in u if typ(j)=='Z'))]+=1
print(dict(cnt))
print('\nMMp residual S counts')
cnt=collections.Counter()
for p in sorted(MMp):
    u=[j for j in inc(p) if j not in fixed]
    cnt[sum(1 for j in u if typ(j)=='S')]+=1
print(dict(cnt))
print('\nSelected pair q pair-point equations:')
for q in P:
    print('pair',q)
    for p in sorted(M.pairs[q]['d2_points']):
        u=[j for j in inc(p) if j not in fixed]
        print('  p',p,[(j,typ(j)) for j in u])
print('\nUnselected q pair-point sample q=1:',[(p,[(j,typ(j)) for j in inc(p) if j not in fixed]) for p in sorted(M.pairs[1]['d2_points'])])
