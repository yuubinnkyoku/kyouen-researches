"""Check an implementation against explicit materialized faces; benchmark roots only.
Arguments: fixture/Phase51 directory, candidate implementation directory."""
import argparse, importlib.util, json, sys
from pathlib import Path
from statistics import median
from time import perf_counter
from collections import Counter
from independent import raw_faces, game, bits, check
def fresh_case(f):
    active=sorted(v for v in f if v.bit_count()==1)
    to_new={v:1<<i for i,v in enumerate(active)}
    f={sum(to_new[v] for v in bits(s)) for s in f}
    n=len(active); full=(1<<n)-1
    blockers=set()
    for s in f:
        for v in bits(full^s):
            q=s|v
            if q not in f and all(q^w in f for w in bits(q)):blockers.add(q)
    assert all(e.bit_count()>=2 for e in blockers)
    return n,tuple(sorted(blockers)),f
def run(phase51,cand):
    sys.path.insert(0,str(phase51));sys.path.insert(1,str(cand))
    spec=importlib.util.spec_from_file_location('candidate',cand/'certifier.py')
    C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
    out={};batch=[]
    for name in ('fixed27','holdout36','fresh36'):
        st={'root':Counter(),'child':Counter()}
        for row in (phase51/(name+'.txt')).read_text().splitlines()[1:]:
            _,n,_,*edges=map(int,row.split()); fullf=raw_faces(n,edges)
            for label, f in [('root',fullf)]+[('child',{s^v for s in fullf if s&v}) for v in bits((1<<n)-1)]:
                k,E,F=fresh_case(f);sg,m=game(F,k);ts=[s for s in F if not m[s]]
                if label=='root':batch.append((k,E,sg[0]))
                base=C.make(k,E,'single')
                guess=C.make(k,E)
                count=st[label];count['cases']+=1
                count['base']+=base is not None
                if not guess:
                    assert base is None;continue
                z,b=guess['z'],guess['b'];count['recognized']+=1;count['multi']+=z.bit_count()>1
                assert base is None or (z,b)==(base['z'],base['b'])
                assert all(t.bit_count()%2^bool(t&z)==b for t in ts)
                assert C.check(k,E,guess)==bool(sg[0])
                for s in F: count[check(F,k,z,b,s,sg,m)]+=1
        out[name]=st
    return out
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('phase51',type=Path);parser.add_argument('candidate',type=Path)
    a=parser.parse_args();print(json.dumps(run(a.phase51.resolve(),a.candidate.resolve()),indent=2,sort_keys=True))
