import sys, collections, itertools
sys.path.insert(0,'.')
from lib_residual import analyze
from cpsat_probe import rows
A=analyze(); lines=A['lines']; cand=A['cand']; dem=A['dem']; pvs=[j for j,l in A['pair_vars']]
D2=set(A['D2']); pair_pts={q:set(lines[cand[q]]) for q in pvs}
types={}
EA=[];EB=[];M=[];Z=[];S=[]
for j,l in A['neut_vars']:
    pts=set(lines[l])&D2
    met=tuple(sorted(i for i,q in enumerate(pvs) if pts&pair_pts[q]))
    if len(met)==0: Z.append(j)
    elif len(met)==2:
        (EA if met[0]<6 else EB).append(j)
    else: M.append(j)
S=[j for j,l in A['sing_vars']]
# build 396 equations rows (points with dem>0); each row bitmask of vars
inc=[[] for _ in range(400)]
for j,l in enumerate(cand):
    for p in lines[l]: inc[p].append(j)
pts=[p for p in range(400) if dem[p]>0]
n=len(pts)
# represent each row as python int bitset of nvars; RHS vector bits over equations
rowsmask=[]
for p in pts:
    mask=0
    for j in inc[p]: mask ^= (1<<j)
    rowsmask.append(mask)
# Gauss over F2 on rows: track combination? To get functionals in row space, just row reduction basis rows; a functional c is in row space iff reduction to0. RHS propagation: store rhs bit per row; row ops xor RHS too (mod2 dem[p]: dem1->1,dem2->0)
rhs=[dem[p]&1 for p in pts]
# Gaussian eliminate basis by pivot variable, storing augmented rhs; keep basis mapping pivot->(rowmask,rhs). We can reduce any functional using basis pivot.
basis={}
for mask,r in zip(rowsmask,rhs):
    while mask:
        piv=mask.bit_length()-1
        if piv in basis:
            bm,br=basis[piv]; mask^=bm; r^=br
        else:
            basis[piv]=(mask,r); break
    else:
        if r: print('INCONSISTENT F2'); break
print('rank F2',len(basis),'of',n)
def reduce_func(vec):
    # vec int bitset functional; reduce by basis to get constant
    r=0
    v=vec
    while v:
        piv=v.bit_length()-1
        if piv in basis:
            bm,br=basis[piv]; v^=bm; r^=br
        else:
            return None # not in row space
    return r
funcs={'EA':sum(1<<j for j in EA),'EB':sum(1<<j for j in EB),'M':sum(1<<j for j in M),'Z':sum(1<<j for j in Z),'S':sum(1<<j for j in S),'P':sum(1<<j for j in pvs)}
for name,v in funcs.items():
    # fixed P: functional parity = sum over selected pair vars if P included; in row space reduction ignores P contributions because rows only include all variables. For fixed P, constant = reduce(v) xor dot(v,pmask)
    pass
# per rep compute fixed-P parity of each type count: c = reduce(vec) xor parity(vec & Pbits)
def parity(x): return bin(x).count('1')&1
out=[]
for r in rows:
    Pbits=0
    for i,j in enumerate(pvs):
        if (r['mask']>>i)&1: Pbits |= 1<<j
    vals={}
    for name,v in funcs.items():
        red=reduce_func(v)
        vals[name]= None if red is None else parity(red ^ (v & Pbits))
    # type counts excluding P etc: EA/EB/M/Z/S funcs don't include pair vars so Pbits no overlap
    out.append((r['idx'],r['k'],r['known'],vals))
for idx,k,known,vals in out:
    print(idx,k,'K' if known else 'X',vals)
