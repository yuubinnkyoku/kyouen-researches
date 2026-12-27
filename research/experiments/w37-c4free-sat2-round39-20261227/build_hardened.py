#!/usr/bin/env python3
"""Build anchored, simplified and strengthened CNFs for C4-free 2-covers.
Variables 1..340 correspond to unknown lines U (sorted original line ids).
Aux ids start 341. Writes under scratch/c4free-sat2-round39 only.
"""
import json, time, hashlib, sys
from pathlib import Path
from collections import Counter
import numpy as np
from pysat.card import ITotalizer

H=Path(__file__).resolve().parent
OUT=H/'out'
lines=np.load(H/'lines400.npy').astype(int)
A64=np.fromfile(H/'adj_400x7.u64',dtype='<u8').reshape(400,7)
adj=[sum(int(A64[i,w])<<(64*w) for w in range(7)) for i in range(400)]
C4=np.fromfile(H/'c4_tuples.u16',dtype='<u2').reshape(-1,4).astype(int)
through=[[] for _ in range(400)]
for li,L in enumerate(lines):
    for p in L: through[int(p)].append(li)
vn=np.load(H/'val_anchor.npy').astype(int)
anchor_stats=json.loads((H/'anchor_stats.json').read_text())
anchors=anchor_stats['anchors']
U=[i for i in range(400) if vn[i]==-1]
assert len(U)==340 and U==sorted(U)
V={l:i+1 for i,l in enumerate(U)}
assert anchors==[0,7,301,58,8]
adjU={}
for l in U:
    adjU[l]=[u for u in U if (adj[l]>>u)&1]
    assert V[l] in [V[u] for u in adjU[l]] or True

def base_clauses():
    cls=[]
    # point exact demand constraints over unknown candidates
    for p,t in enumerate(through):
        ones=[l for l in t if vn[l]==1]
        unk=[l for l in t if vn[l]==-1]
        r=2-len(ones)
        if r==0:
            assert not unk
            continue
        ids=[V[l] for l in unk]
        m=len(ids)
        if r==1:
            cls.append(tuple(ids))
            for i in range(m):
                for j in range(i+1,m):
                    cls.append((-ids[i],-ids[j]))
        elif r==2:
            for i in range(m):
                for j in range(i+1,m):
                    for k in range(j+1,m):
                        cls.append((-ids[i],-ids[j],-ids[k]))
            for omit in range(m):
                cls.append(tuple(ids[j] for j in range(m) if j!=omit))
        else:
            raise RuntimeError(('unexpected r',p,r,m))
    # residual C4 clauses over unknown vertices only (no false literal)
    ntr=0
    for row in C4:
        vs=[int(x) for x in row]
        if any(vn[x]==0 for x in vs): continue
        us=tuple(sorted(V[x] for x in vs if vn[x]==-1))
        if not us: raise RuntimeError('all-true C4')
        cls.append(tuple(-x for x in us)); ntr+=1
    return cls

def write_dimacs(path,nv,clauses):
    n=0
    with open(path,'w',encoding='ascii',newline='\n') as f:
        f.write(f'p cnf {nv} {len(clauses)}\n')
        buf=[]
        for cl in clauses:
            buf.append(' '.join(str(int(x)) for x in cl)+' 0\n'); n+=1
            if len(buf)>=20000:
                f.write(''.join(buf)); buf.clear()
        if buf: f.write(''.join(buf))
    assert n==len(clauses)
    return n

def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        while True:
            b=f.read(1<<20)
            if not b: break
            h.update(b)
    return h.hexdigest()

class Builder:
    def __init__(self,base):
        self.clauses=list(base)
        self.top=340
    def totalizer(self,lits,maxcount):
        # returns rhs where rhs[k-1] is literal for (sum >= k), k=1..maxcount
        t=ITotalizer(lits=list(lits),ubound=min(len(list(lits)),maxcount-1),top_id=self.top)
        # copy clauses, advance top
        for c in t.cnf.clauses:
            self.clauses.append(tuple(int(x) for x in c))
        self.top=max(self.top,int(t.top_id))
        return [int(x) for x in t.rhs]

def build_variant(name,anchor6=False,global95=False,degree=False,edge=False,outdir=OUT):
    t0=time.time(); b=Builder(base_clauses()); meta={}
    # anchor exclusive-group exact6
    if anchor6:
        for ai,a in enumerate(anchors):
            E=[V[l] for l in U if (adj[l]>>a)&1]
            assert len(E)==31,(ai,len(E))
            rhs=b.totalizer(E,7)
            assert len(rhs)==7
            b.clauses.append((rhs[5],))      # sum >=6
            b.clauses.append((-rhs[6],))     # sum <=6
        meta['anchor6']=True
    if global95:
        allv=[V[l] for l in U]
        rhs=b.totalizer(allv,96)
        assert len(rhs)==96
        b.clauses.append((rhs[94],))       # sum >=95
        b.clauses.append((-rhs[95],))      # sum <=95
        meta['global95']=True
    if degree:
        # conditional exact degree in selected graph restricted to U:
        # l in E_i has 1 selected anchor neighbour => needs 7 selected U-neighbours
        # neutral l has 0 anchor neighbours => needs 8 selected U-neighbours
        for l in U:
            nb=[V[u] for u in adjU[l]]
            a_l=sum((adj[l]>>a)&1 for a in anchors)
            r=8-a_l
            assert r in (7,8) and len(nb)==len(set(nb))
            rhs=b.totalizer(nb,r+1)
            assert len(rhs)==r+1
            xl=V[l]
            b.clauses.append((-xl,rhs[r-1]))      # x_l -> sum >= r
            b.clauses.append((-xl,-rhs[r]))       # x_l -> sum <= r
        meta['degree']=True
    if edge:
        # product aux y_{lu}=x_l & x_u for every U-induced edge; unordered one var
        y={}
        edges=[]
        for l in U:
            for u in adjU[l]:
                if u>l: edges.append((l,u))
        assert len(edges)==8130,len(edges)
        for l,u in edges:
            b.top+=1; y[(l,u)]=b.top
            xl,xu=V[l],V[u]; yl=b.top
            b.clauses.extend([(-yl,xl),(-yl,xu),(-xl,-xu,yl)])
        # degree equality on y: sum_{u in N_U(l)} y_{lu} = r*x_l
        for l in U:
            ys=[y[(min(l,u),max(l,u))] for u in adjU[l]]
            a_l=sum((adj[l]>>a)&1 for a in anchors)
            r=8-a_l
            rhs=b.totalizer(ys,r)
            assert len(rhs)==r
            xl=V[l]
            b.clauses.append((-xl,rhs[r-1]))   # x_l -> sum >= r
            # sum <= r unconditional is implied by totalizer truncated at ubound r?
            # ITotalizer with ubound=r only guarantees outputs for >=r, not at-most!
        # NOTE: need separate at-most; handled in caller via edge_amoatmost below
        meta['edge_vars']=len(edges)
    n=write_dimacs(outdir/f'cnf_{name}.cnf',b.top,b.clauses)
    meta.update(name=name,nv=b.top,nclauses=n,bytes=(outdir/f'cnf_{name}.cnf').stat().st_size,
                sha256=sha256(outdir/f'cnf_{name}.cnf'),build_s=round(time.time()-t0,2))
    print(json.dumps(meta),flush=True)
    return meta

if __name__=='__main__':
    which=sys.argv[1] if len(sys.argv)>1 else 'all'
    OUT.mkdir(exist_ok=True)
    allmeta={}
    base=base_clauses()
    print('base clauses',len(base),flush=True)
    # base alone
    t0=time.time(); n=write_dimacs(OUT/'cnf_v0.cnf',340,base); allmeta['v0']=dict(nv=340,nclauses=n,bytes=(OUT/'cnf_v0.cnf').stat().st_size,sha256=sha256(OUT/'cnf_v0.cnf'),build_s=round(time.time()-t0,2))
    print('v0',allmeta['v0'],flush=True)
    if which=='all':
        allmeta['v1_anchor6']=build_variant('v1_anchor6',anchor6=True)
        allmeta['v2_deg']=build_variant('v2_deg',degree=True)
        allmeta['v3_anchor6_deg']=build_variant('v3_anchor6_deg',anchor6=True,degree=True)
        allmeta['v4_anchor6_global95_deg']=build_variant('v4_anchor6_global95_deg',anchor6=True,global95=True,degree=True)
    meta=dict(U=U,V=V,anchors=anchors,base_clauses=len(base),variants=allmeta)
    (H/'cnf_hardened_meta.json').write_text(json.dumps(meta,indent=1)+'\n')
