import sys, os, json, collections, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
import newcuts_model as N
import refined_model as R
ev={j:pr for pr,js in M.E_var.items() for j in js}
mmv={j:ab for ab,j in M.MM_var.items()}
def typ(j):
    if j in M.pvar: return 'PAIR'
    if j in ev: return 'E0' if ev[j] in M.O6 else 'Eo'
    if j in mmv: return 'MM'
    if j in M.ZVars: return 'Z'
    if j in M.svars: return 'S'
    return '?'
P=[0,2,6]; k=3; MMfix=7

# ---- build linear equations over x: dict var->positive coefficient, rhs
eqs=[]  # list (name, dict, rhs)
def add(name,d,rhs):
    d={j:int(c) for j,c in d.items() if c}
    eqs.append((name,d,rhs))
# exact point equations
for p in M.D1+M.D2:
    d={}
    for j in range(372):
        if p in M.h1[j] or p in M.h2[j]: d[j]=d.get(j,0)+1
    add('pt%d'%p,d,M.dem[p])
# fixed pvar
for q in range(12): add('pvar%d'%q,{M.pvar[q]:1},1 if q in P else 0)
# target equations
for q in range(12):
    d={}
    for j,(own,u,t) in M.sing_meta.items():
        if t==q: d[j]=d.get(j,0)+1
    for pr,js in M.E_var.items():
        if q in pr: d[pr[0] if False else 0]=d.get(0,0)  # placeholder no
    # E lines involving q
    for pr,js in M.E_var.items():
        if q in pr:
            for j in js: d[j]=d.get(j,0)+1
    if q<6:
        for a in M.MA:
            if q in a:
                for b in M.MB: d[M.MM_var[(a,b)]]=d.get(M.MM_var[(a,b)],0)+1
    else:
        for b in M.MB:
            if q in b:
                for a in M.MA: d[M.MM_var[(a,b)]]=d.get(M.MM_var[(a,b)],0)+1
    add('target%d'%q,d,12-6*(1 if q in P else 0))
# E aggregates
E0A=[j for pr in N.O6A for j in M.E_var[pr]]
E0B=[j for pr in N.O6B for j in M.E_var[pr]]
EoA=[j for pr in N.EoA_pairs for j in M.E_var[pr]]
EoB=[j for pr in N.EoB_pairs for j in M.E_var[pr]]
def lin(js): return {j:1 for j in js}
add('E0',lin(E0A+E0B),12)
add('Eo',lin(EoA+EoB),28)
add('EA',lin(E0A+EoA),18)
add('EB',lin(E0B+EoB),22)
add('Z',lin(M.ZVars),28)
add('MM',lin(M.MM_var.values()),7)
# N1,N2
d={}
for j in E0A: d[j]=d.get(j,0)+2
for j in EoB: d[j]=d.get(j,0)+1
for j in N.Z_SA: d[j]=d.get(j,0)+2
add('N1',d,48+2*k)
d={}
for j in E0B: d[j]=d.get(j,0)+2
for j in EoA: d[j]=d.get(j,0)+1
for j in N.Z_SB: d[j]=d.get(j,0)+2
add('N2',d,48+2*k)
# refined 6
model,x,info=R.build(P,fix_mm=MMfix,cuts='enh2+r47new+r48deep6')
for sp in info['refined_specs']:
    d={}
    pr=tuple(sp['pr'])
    for j in M.E_var[pr]: d[j]=d.get(j,0)+4
    for j in sp['eo']: d[j]=d.get(j,0)+2
    for j in sp['H']: d[j]=d.get(j,0)+2
    for j in sp['Z']: d[j]=d.get(j,0)+2
    add('refined_%s_%s'%(sp['block'],pr),d,sp['rhs'])
# linecuts 36
LC=json.load(open(os.path.join(HERE,'linecuts_validation.json')))['cuts']
nlc=0
for c in LC:
    add('linecut_%s_%s_%d'%(c['side'],c['pr'],c['Eline']),{int(k):v for k,v in c['w'].items()},c['rhs']); nlc+=1
# line-local identities 1140
LL=json.load(open(os.path.join(HERE,'line_local_identities.json')))
for i,c in enumerate(LL):
    add('ll_%s_%s_%d'%(c['jtype'],c['pointclass'],c['j']),{int(k):v for k,v in c['w'].items()},c['rhs'])
print('equations',len(eqs),'(linecuts %d, line-local %d)'%(nlc,len(LL)))

fixed={}
def propagate(verbose=True, maxrounds=200):
    fixed={}
    # equations residual by removing fixed vars
    changed=True; rounds=0
    active=list(range(len(eqs)))
    while changed and rounds<maxrounds:
        changed=False; rounds+=1
        newactive=[]
        for ei in active:
            name,d,rhs=eqs[ei]
            f=0; unk=[]
            for j,c in d.items():
                if j in fixed:
                    f+=c*fixed[j]
                else: unk.append((j,c))
            need=rhs-f
            if need<0:
                return fixed,'CONTRADICTION eq %s rhs %d fixedcontrib %d'%(name,rhs,f),rounds
            tot=sum(c for j,c in unk)
            if need>tot:
                return fixed,'CONTRADICTION eq %s need %d > max %d'%(name,need,tot),rounds
            if need==0:
                for j,c in unk:
                    if fixed.get(j,1)!=0:
                        if j in fixed: return fixed,'CONTRADICTION setting %d=0 already1'%j,rounds
                        fixed[j]=0; changed=True
            elif need==tot:
                for j,c in unk:
                    if fixed.get(j,0)!=1:
                        if j in fixed: return fixed,'CONTRADICTION setting %d=1 already0'%j,rounds
                        fixed[j]=1; changed=True
            else:
                newactive.append(ei)
        active=newactive
    return fixed,None,rounds

t0=time.time()
fixed,contra,rounds=propagate()
print('propagation rounds',rounds,'vars fixed',len(fixed),'time',round(time.time()-t0,2))
print('fixed by type',dict(collections.Counter(typ(j) for j in fixed)))
if contra: print('CONTRADICTION:',contra)
else:
    print('ones',sum(fixed.values()),'zeros',sum(1 for v in fixed.values() if v==0))
    for t in ['PAIR','S','E0','Eo','MM','Z']:
        vs=[j for j in range(372) if typ(j)==t]
        print(t,'fixed',sum(1 for j in vs if j in fixed),'ones',sum(1 for j in vs if fixed.get(j)==1),'zeros',sum(1 for j in vs if fixed.get(j)==0),'of',len(vs))
    for t in ['MM','E0','Eo','Z']:
        ones=[j for j in range(372) if typ(j)==t and fixed.get(j)==1]
        print(t,'ones',ones)
    # unfixed equations residuals
    rem=[]
    for name,d,rhs in eqs:
        f=sum(c*fixed[j] for j,c in d.items() if j in fixed)
        unk=[(j,c) for j,c in d.items() if j not in fixed]
        rem.append((rhs-f,sum(c for j,c in unk),name,unk))
    print('remaining active equations',sum(1 for need,tot,name,unk in rem if 0<need<tot),'of',len(eqs))
    json.dump(dict(fixed={str(k):v for k,v in fixed.items()},contra=contra,rounds=rounds),open(os.path.join(HERE,'prop_result.json'),'w'),indent=1)
