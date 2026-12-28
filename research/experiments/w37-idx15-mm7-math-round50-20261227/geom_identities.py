import sys, os, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
import newcuts_model as N
ev={j:pr for pr,js in M.E_var.items() for j in js}
mmv={j:ab for ab,j in M.MM_var.items()}
def typ(j):
    if j in M.pvar: return 'PAIR'
    if j in ev: return 'E'
    if j in mmv: return 'MM'
    if j in M.ZVars: return 'Z'
    if j in M.svars: return 'S'
    return '?'
# classify D2 points
pairq={}
for q,p in enumerate(M.pairs):
    for x in p['d2_points']: pairq[x]=q
deg={p:sum(1 for j in range(372) if p in M.h1[j] or p in M.h2[j]) for p in range(400)}
MMp=set(p for p in M.D2 if deg[p]==7)
OTp=set(p for p in M.D2 if deg[p]==8 and p not in pairq)  # other degree8
D6p=set(p for p in M.D2 if deg[p]==6)
print('MMp',len(MMp),'OTp',len(OTp),'D6p',len(D6p),'pair',len(pairq),'D1',len(M.D1))
# number of MM points per line by type
cnt=collections.defaultdict(collections.Counter)
for j in range(372):
    h2=M.h2[j]
    cnt[typ(j)][sum(1 for p in h2 if p in MMp)]+=1
print('distribution of #MM-points on line by type',dict(cnt))
# for each MM line, its 4 MM points and incidence weights
Mspec=[]
for j in sorted(M.MM_var.values()):
    pts=sorted(set(M.h2[j])&MMp)
    assert len(pts)==4
    w=collections.Counter()
    for l in range(372):
        wt=sum(1 for p in M.h2[l] if p in pts)
        if wt: w[l]=wt
    assert w[j]==4
    Mspec.append((j,mmv[j],pts,w))
# summarize weight patterns
pat=collections.Counter()
for j,ab,pts,w in Mspec:
    pat[tuple(sorted(collections.Counter((typ(l),wt) for l,wt in w.items()).items()))]+=1
print('MM-lines 4-MMpoint identity patterns:')
for p,n in pat.items(): print(n,dict(p))
print('examples:')
for j,ab,pts,w in Mspec[:4]:
    print('MM',j,ab,'pts',pts)
    print(' w by type:', {t:{l:wt for l,wt in w.items() if typ(l)==t} for t in ['E','S','Z','MM','PAIR']})
# Check other lines' h2 point type composition
comp=collections.defaultdict(collections.Counter)
for j in range(372):
    c=collections.Counter()
    for p in M.h1[j]: c['D1']+=1
    for p in M.h2[j]:
        if p in pairq: c['pair']+=1
        elif p in MMp: c['MMp']+=1
        elif p in OTp: c['OTp']+=1
        elif p in D6p: c['D6p']+=1
        else: c['other']+=1
    comp[typ(j)][tuple(sorted(c.items()))]+=1
print('line h1+h2 point-type composition by var type:')
for t,c in comp.items():
    print(t)
    for k,v in c.items(): print('  ',dict(k),v)
# E lines: #MMpoints each?
for t in ['E','S','Z','MM']:
    d=collections.Counter(sum(1 for p in M.h2[j] if p in MMp) for j in range(372) if typ(j)==t)
    print(t,'#MMp on line:',dict(d))
# M_j residual at P: which S fixed0 appear with weight; residual count and max weight sum
P=[0,2,6]; fixed={}
for q in range(12): fixed[M.pvar[q]]=1 if q in P else 0
for j,(own,u,t) in M.sing_meta.items():
    if own in P: fixed[j]=0
print('M_j fixed contributions:')
for j,ab,pts,w in Mspec[:6]:
    fr={l:wt for l,wt in w.items() if l in fixed}
    print(j,ab,'fixed',[(l,typ(l),fixed[l],wt) for l,wt in fr.items()],'resid rhs',8-sum(fixed[l]*wt for l,wt in fr.items()))
# save Mspec as json
out=[]
for j,ab,pts,w in Mspec:
    out.append(dict(j=j,ab=ab,pts=pts,w={str(k):v for k,v in sorted(w.items())}))
json.dump(out,open(os.path.join(HERE,'mm_linecut_identities.json'),'w'),indent=1)
