#!/usr/bin/env python3
"""Bounded verification of the parity-OR outcome formula. No game-solver imports."""
from itertools import combinations
from collections import Counter
from pathlib import Path
from hashlib import sha256
import json, argparse, random

def bits(x):
    while x:
        v=x&-x; yield v; x^=v

def power_ideals(n):
    # Bit i marks subset i legal; this includes empty complex (removed by caller).
    ideals=[0,1]
    for k in range(n):
        offset=1<<k
        ideals=[a|(b<<offset) for a in ideals for b in ideals if not b&~a]
    return ideals

def game(faces,n):
    # Every option is one added bit; decreasing integer order is topological.
    allbits=(1<<n)-1
    sg={}; moves={}
    for s in sorted(faces,reverse=True):
        children=[s|v for v in bits(allbits^s) if s|v in faces]
        moves[s]=tuple(c^s for c in children)
        a={sg[c] for c in children}; g=0
        while g in a:g+=1
        sg[s]=g
    return sg,moves

def check(faces, n, z,b, s, sg, moves):
    q=b^(s.bit_count()%2)
    available=moves[s]
    live=[a for a in available if a&z]
    if s&z or not live:
        pred=q^bool(s&z)
        assert sg[s]==pred,(z,b,s,sg[s],pred,'fixed')
        return "fixed_sg"
    after=any(not (v&z) and all((s|v|w) not in faces for w in live) for v in available)
    p=(q==0 or after)
    assert bool(sg[s])==p,(z,b,s,sg[s],p,'active')
    return "active_pn"

def small(nmax):
    c=Counter(); by={}
    for n in range(nmax+1):
        allbits=(1<<n)-1; cases=0
        for family in power_ideals(n):
            if not (family&1):continue
            f={s for s in range(1<<n) if family>>s&1}
            sg,m=game(f,n); T=[s for s in f if not m[s]]; cases+=1
            for b in (0,1):
                largest=allbits
                for t in T:
                    if t.bit_count()%2==b:largest &= ~t
                expected=all(t&largest for t in T if t.bit_count()%2!=b)
                valid=set()
                for z in range(1<<n):
                    if any(((t.bit_count()%2)^bool(t&z))!=b for t in T):continue
                    valid.add(z);c["certificates"]+=1
                    for s in f:c[check(f,n,z,b,s,sg,m)]+=1
                assert expected==(largest in valid)==bool(valid)
                assert all(not (z&~largest) for z in valid)
            c["cases"]+=1;c["states"]+=len(f)
        by[n]=cases
    return dict(totals=c,by_labels=by)

def raw_faces(n,edges):
    # Enumerate sets in increasing vertex order, not recursive win/loss stops.
    ans={0}
    for k in range(n):
        v=1<<k
        ans.update([s|v for s in ans if not any((s|v)&e==e for e in edges)])
    return ans

def on_rows(n,faces,sg,moves,c):
    T=[s for s in faces if not moves[s]]
    even=[t for t in T if t.bit_count()%2==0]
    odd=[t for t in T if t.bit_count()%2]
    largest=[]; singleton_or = (not odd or not even)
    for b,(same,diff) in enumerate(((even,odd),(odd,even))):
        z=(1<<n)-1
        for t in same:z&=~t
        if any(not (t&z) for t in diff):continue
        largest.append((z,b))
        if any(all(t&w for t in diff) for w in bits(z)):singleton_or=True
    c["cases"]+=1;c["states"]+=len(faces)
    c["recognized"]+=bool(largest); c["only_multi"]+=bool(largest) and not singleton_or
    for z,b in largest:
        assert all((t.bit_count()%2)^bool(t&z)==b for t in T)
        for s in faces:c[check(faces,n,z,b,s,sg,moves)]+=1

def fixtures(path):
    overall={}
    for name in ('fixed27','holdout36','fresh36'):
        p=path/(name+'.txt')
        body=p.read_bytes(); lines=body.decode().splitlines()
        assert int(lines[0])==len(lines)-1
        root,children=Counter(),Counter()
        for row in lines[1:]:
            _,n,k,*edges=map(int,row.split())
            assert k==len(edges) and all(0<e<1<<n for e in edges)
            F=raw_faces(n,edges); sg,moves=game(F,n)
            on_rows(n,F,sg,moves,root)
            for v in moves[0]:
                # Fix v, then project it away. Other dead labels intentionally NOT
                # compacted; oracle and direct eligibility checks handle ghosts.
                H={s^v for s in F if s&v}; sg1,m1=game(H,n)
                assert all(sg1[s]==sg[s|v] for s in H)
                on_rows(n,H,sg1,m1,children)
        overall[name]=dict(input_sha256=sha256(body).hexdigest(),roots=root,children=children)
    return overall

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--fixtures',type=Path)
    p.add_argument('--small',type=int,choices=range(0,6))
    a=p.parse_args(); result={}
    if a.small is not None:result["all_nonvoid_downsets"]=small(a.small)
    if a.fixtures:result["fixtures"]=fixtures(a.fixtures)
    print(json.dumps(result,indent=2,sort_keys=True))
