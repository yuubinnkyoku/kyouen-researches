from itertools import combinations
from collections import Counter
import json

def rank(cols):
    basis = {}
    for x in cols:
        while x:
            p = x.bit_length()-1
            if p not in basis:
                basis[p] = x
                break
            x ^= basis[p]
    return len(basis)

def betti(faces):
    layers = {}
    for x in faces:
        layers.setdefault(x.bit_count()-1, []).append(x)
    ranks = {}
    for d, xs in layers.items():
        if d < 0:
            ranks[d] = 0
            continue
        prev = {x:i for i,x in enumerate(layers[d-1])}
        cols=[]
        for x in xs:
            col=0
            z=x
            while z:
                bit=z&-z
                col |= 1 << prev[x^bit]
                z ^= bit
            cols.append(col)
        ranks[d] = rank(cols)
    return {d:b for d,xs in layers.items()
            if (b:=len(xs)-ranks[d]-ranks.get(d+1,0))}

def chi(faces):
    return sum((-1 if x.bit_count()%2==0 else 1) for x in faces)

counts = Counter()
nonzero = Counter()
checked_faces = 0
for n in range(2,6):
    all_edges=list(combinations(range(n),2))
    for mask in range(1<<len(all_edges)):
        edges=[e for j,e in enumerate(all_edges) if mask>>j&1]
        m=len(edges)
        stars=[sum(1<<j for j,e in enumerate(edges) if v in e) for v in range(n)]
        if not all(stars): continue
        I=[s for s in range(1<<n) if all(not(s>>u&1 and s>>v&1) for u,v in edges)]
        K=[s for s in range(1<<m) if all(s&t != t for t in stars)]
        bi,bk=betti(I),betti(K)
        assert bk == {d+m-n:b for d,b in bi.items()}, (n,mask,bi,bk)
        sign = -1 if (m-n)%2 else 1
        assert chi(K)==sign*chi(I)
        Cminus=sum((-1)**(m-s.bit_count()) for s in K)
        inc=sum((-1)**u.bit_count() for u in range(1<<n)
                if all(u>>a&1 or u>>b&1 for a,b in edges))
        assert Cminus==inc
        counts[n] += 1
        nonzero[n] += bool(bk)
        checked_faces += len(I)+len(K)
print(json.dumps({'graphs_by_n':dict(counts),'total_graphs':sum(counts.values()),
                  'nonzero_reduced_homology_by_n':dict(nonzero),
                  'faces_enumerated':checked_faces,'field':'GF(2)','status':'PASS'},indent=2))
