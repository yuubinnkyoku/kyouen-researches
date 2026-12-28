import os, sys, json, collections, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
import newcuts_model as N
import refined_model as R
print('lines total', len(M.lines), 'cand', len(M.cand), 'dem', collections.Counter(M.dem))
print('D1', len(M.D1), 'D2', len(M.D2))
print('E_var pairs/types:')
for pr, js in sorted(M.E_var.items()):
    print(' ', pr, 'O6' if pr in M.O6 else 'Eo', js)
print('MM_var cells', len(M.MM_var))
# MT: map MA x MB
MA=sorted(set(a for a,b in M.MM_var)); MB=sorted(set(b for a,b in M.MM_var))
print('MA',MA,'MB',MB)
for a in MA:
    print('row',a, [M.MM_var[(a,b)] for b in MB])
print('cols')
for b in MB:
    print('col',b, [M.MM_var[(a,b)] for a in MA])
# Z sets
Z_SA=N.Z_SA; Z_SB=N.Z_SB
print('Z_SA',Z_SA[:10],len(Z_SA)); print('Z_SB',Z_SB[:10],len(Z_SB))
print('O6A',N.O6A,'O6B',N.O6B)
print('EoA_pairs',N.EoA_pairs); print('EoB_pairs',N.EoB_pairs)
# check classification of MMp points: each on unique MM variable
typ={}
ev={j:pr for pr,js in M.E_var.items() for j in js}
for j in range(372):
    if j in M.pvar: typ[j]='PAIR'
    elif j in ev: typ[j]='E0' if ev[j] in M.O6 else 'Eo'
    elif j in M.MM_var.values(): typ[j]='MM'
    elif j in M.ZVars: typ[j]='Z'
    else: typ[j]='S'
print('types',collections.Counter(typ.values()))
# census masks
R41=os.path.join(M.ROOT,'research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv')
masks=[]
t0=time.time()
with open(R41,encoding='utf-8') as f:
    for ln in f:
        if ln.startswith('#') or not ln.strip(): continue
        _,hx=ln.rstrip('\n').split('\t')
        masks.append(int(hx,16))
print('masks',len(masks),'read',time.time()-t0)
import numpy as np
cand=np.array(M.cand,dtype=np.int64)
n=len(masks)
big=np.array(masks,dtype=object) if False else None
# residual selection matrix: since ints too big for uint64 (400 bits), use Python loop per mask maybe 37k*372=13.8M bit tests acceptable (~3s?)
# Faster: precompute line bits as python ints
bits=np.array([1<<c for c in M.cand],dtype=object)
# build via chunks? simple list comp
t0=time.time()
X=np.zeros((n,372),dtype=np.int8)
for i,mk in enumerate(masks):
    for j in range(372):
        if (mk>>int(cand[j]))&1: X[i,j]=1
print('matrix built',time.time()-t0, 'row sums',collections.Counter(X.sum(axis=1).tolist()))
# verify point equations
for p in M.D1+M.D2:
    js=[j for j in range(372) if p in M.h1[j] or p in M.h2[j]]
    vals=(X[:,js].sum(axis=1))
    assert vals.min()==vals.max()==M.dem[p], (p,vals.min(),vals.max(),M.dem[p])
print('all residual point equations hold on census')
pvar=np.array(M.pvar)
PAIRsel=X[:,pvar]
Psets=collections.defaultdict(list)
for i,row in enumerate(PAIRsel):
    P=tuple(q for q in range(12) if row[q])
    Psets[P].append(i)
print('census P distribution:')
for P,ids in sorted(Psets.items(), key=lambda kv:(-len(kv[1]),kv[0])):
    print(' ',P,len(ids))
# aggregates
idx={t:[j for j in range(372) if typ[j]==t] for t in ['PAIR','S','E0','Eo','MM','Z']}
print('variable counts',{t:len(v) for t,v in idx.items()})
MMsel=X[:,[M.MM_var[(a,b)] for a in MA for b in MB]]
MMtot=MMsel.sum(axis=1)
print('MM total distribution all census',dict(sorted(collections.Counter(MMtot.tolist()).items())))
print('MM total distribution by P:')
for P,ids in sorted(Psets.items(), key=lambda kv:(-len(kv[1]),kv[0])):
    print(' ',P,dict(sorted(collections.Counter(MMtot[ids].tolist()).items())))
# for idx3 subset P=(0,2)
ids02=Psets.get((0,2),[])
print('idx3 P=(0,2) census masks:',len(ids02))
# values of aggregates per MM for all census
E=np.array([ev[j] for j in idx['E0']+idx['Eo']])  # not straightforward
# compute via info dict by explicit index sets
def agg_for_rows(rows):
    Xs=X[rows]
    vals=collections.defaultdict(list)
    return Xs
# Reports formulas for P=(0,2) on all masks with kA=2 etc:
for P,ids in sorted(Psets.items(), key=lambda kv:(-len(kv[1]),kv[0])):
    Pset=set(P); k=len(P); kA=len(Pset & M.A); kB=len(Pset&M.B)
    if (k,kA,kB)!=(2,2,0): continue
    Xs=X[ids]
    MMv=Xs[:,[M.MM_var[(a,b)] for a in MA for b in MB]].sum(axis=1)
    EA=sum(Xs[:,M.E_var[pr]].sum(axis=1) for pr in M.E_var if pr[0]<6)
    EB=sum(Xs[:,M.E_var[pr]].sum(axis=1) for pr in M.E_var if pr[0]>=6)
    Zt=Xs[:,M.ZVars].sum(axis=1)
    E0A=sum(Xs[:,M.E_var[pr]].sum(axis=1) for pr in N.O6A)
    E0B=sum(Xs[:,M.E_var[pr]].sum(axis=1) for pr in N.O6B)
    EoA=sum(Xs[:,M.E_var[pr]].sum(axis=1) for pr in N.EoA_pairs)
    EoB=sum(Xs[:,M.E_var[pr]].sum(axis=1) for pr in N.EoB_pairs)
    zA=Xs[:,N.Z_SA].sum(axis=1); zB=Xs[:,N.Z_SB].sum(axis=1)
    St=Xs[:,idx['S']].sum(axis=1)
    print('P',P,'n',len(ids),'k,kA,kB',k,kA,kB)
    for name,arr in [('MM',MMv),('EA',EA),('EB',EB),('Z',Zt),('E0A',E0A),('E0B',E0B),('EoA',EoA),('EoB',EoB),('zA',zA),('zB',zB),('S',St)]:
        print('   ',name,dict(sorted(collections.Counter(arr.tolist()).items())))
    # check formulas
    print('   EA=24-MM?',all(EA==24-MMv),'EB=32-MM?',all(EB==32-MMv),'Z=18+MM?',all(Zt==18+MMv),'Eo=44-2MM?',all(EoA+EoB==44-2*MMv))
    print('   E0A+E0B=12?',all(E0A+E0B==12),'EoA+EoB',collections.Counter((EoA+EoB).tolist()))
    # row/col sums patterns
    rs=np.stack([Xs[:,[M.MM_var[(a,b)] for b in MB]].sum(axis=1) for a in MA],axis=1)
    cs=np.stack([Xs[:,[M.MM_var[(a,b)] for a in MA]].sum(axis=1) for b in MB],axis=1)
    print('   row sum hist by row:',[dict(sorted(collections.Counter(rs[:,i].tolist()).items())) for i in range(6)])
    print('   col sum hist by col:',[dict(sorted(collections.Counter(cs[:,i].tolist()).items())) for i in range(6)])
    break
np.save(os.path.join(HERE,'census_X.npy'),X)
