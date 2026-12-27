#!/usr/bin/env python3
"""Build exact DIMACS CNFs for C4-free 2-covers of W(3,7) lines.
Writes only under scratch/c4free-sat-round38. No tracked edits.
"""
import json, time, hashlib
from pathlib import Path
import numpy as np
from pysat.card import CardEnc, EncType

HERE=Path(__file__).resolve().parent
lines=np.load(HERE/'lines400.npy')  # 400x8 point indices
through=[[] for _ in range(400)]
for li,L in enumerate(lines):
    for p in L: through[int(p)].append(li)
assert all(len(t)==8 for t in through)
C4=np.fromfile(HERE/'c4_tuples.u16',dtype='<u2').reshape(-1,4)
assert C4.shape==(960400,4)

def write_dimacs(path,nv,clauses,expected):
    n=0
    with open(path,'w',encoding='ascii',newline='\n') as f:
        f.write(f'p cnf {nv} {expected}\n')
        buf=[]
        for cl in clauses:
            buf.append(' '.join(str(int(x)) for x in cl)+' 0\n')
            n+=1
            if len(buf)>=20000:
                f.write(''.join(buf)); buf.clear()
        if buf: f.write(''.join(buf))
    assert n==expected,(path,n,expected)
    return n

def base_clauses(include_atleast2=True, x0=False):
    # at-most-2 through every point: all C(8,3)=56 triples
    for p in range(400):
        t=through[p]
        for i in range(8):
            for j in range(i+1,8):
                for k in range(j+1,8):
                    yield (-(t[i]+1),-(t[j]+1),-(t[k]+1))
    if include_atleast2:
        # at-least-2 through every point: for each omitted line, some other is true
        for p in range(400):
            t=through[p]
            for omit in range(8):
                yield tuple(t[j]+1 for j in range(8) if j!=omit)
    if x0:
        yield (1,)  # WLOG line 0 selected (PSp transitive on 400 lines)

def c4_clauses():
    for a,b,c,d in C4:
        yield (-(int(a)+1),-(int(b)+1),-(int(c)+1),-(int(d)+1))

def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        while True:
            b=f.read(1<<20)
            if not b: break
            h.update(b)
    return h.hexdigest()

def main():
    t0=time.time(); meta={}
    # exact2-of-8 at every point; |S|=100 follows from incidence count 8*|S|=400*2
    for name,atleast,x0 in [('exact2',True,False),('exact2_x0',True,True)]:
        expected=22400+(3200 if atleast else 0)+960400+(1 if x0 else 0)
        path=HERE/f'cnf_{name}.cnf'
        def gen(atleast=atleast,x0=x0):
            yield from base_clauses(atleast,x0)
            yield from c4_clauses()
        write_dimacs(path,400,gen(),expected)
        meta[name]=dict(file=path.name,nv=400,nclauses=expected,atleast2=atleast,unit_x0=x0,
                        bytes=path.stat().st_size,sha256=sha256(path))
        print('wrote',name,expected,'elapsed',round(time.time()-t0,2),flush=True)
    # at-most-2 + exact cardinality |S|=100 (then all point loads exactly2)
    lits=list(range(1,401))
    for enc_name,enc in [('totalizer',EncType.totalizer)]:
        card=CardEnc.equals(lits=lits,bound=100,top_id=400,encoding=enc)
        assert card.nv>=400
        path=HERE/'cnf_card100.cnf'
        def gen(card=card):
            yield from base_clauses(False,False)
            yield from (tuple(c) for c in card.clauses)
            yield from c4_clauses()
        expected=22400+len(card.clauses)+960400
        write_dimacs(path,card.nv,gen(),expected)
        meta['card100']=dict(file=path.name,nv=card.nv,nclauses=expected,atleast2=False,
                             card_encoding=enc_name,card_aux_vars=card.nv-400,card_clauses=len(card.clauses),
                             unit_x0=False,bytes=path.stat().st_size,sha256=sha256(path))
        print('wrote card100',expected,'nv',card.nv,'aux',card.nv-400,'elapsed',round(time.time()-t0,2),flush=True)
    meta['common']=dict(nvars=400,points=400,lines=400,atmost2_clauses=22400,atleast2_clauses=3200,
                        c4_clauses=960400,c4_count=int(C4.shape[0]))
    (HERE/'cnf_build.json').write_text(json.dumps(meta,indent=2)+'\n')
    print(json.dumps(meta,indent=2))

if __name__=='__main__': main()
