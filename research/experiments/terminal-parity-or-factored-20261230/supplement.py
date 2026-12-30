"""Separate decomposition-only coverage from prime-leaf brute force."""
from pathlib import Path
import json
from collections import Counter
from cotree import parse,solve,bits,node,leaf
from verify import read,child
def size(t):
    if t.op=='L':return (1,1,len(t.facets),sum(x.bit_count() for x in t.facets))
    a,b=map(size,t.kids)
    return (1+a[0]+b[0],a[1]+b[1],a[2]+b[2],a[3]+b[3])
def main():
    d={}
    for s in ('roots','children'):
        out={}
        for k in (4,6,8,10):
            counts=Counter()
            for name in ('fixed27','holdout36','fresh36'):
                roots=list(read(name))
                rows=roots if s=='roots' else [child(v,e,i) for v,e in roots for i in bits(v)]
                for V,E in rows:
                    t=parse(V,E,k)
                    if t is None:continue
                    yes=any(solve(t,V,b) is not None for b in (0,1))
                    counts['decided']+=1;counts['accepted']+=int(yes)
                    if V.bit_count()>k:
                        counts['decided_n_gt_k']+=1
                        counts['accepted_n_gt_k']+=int(yes)
                    else:
                        counts['decided_n_le_k']+=1
                        counts['accepted_n_le_k']+=int(yes)
            out[k]=dict(counts)
        d[s]=out
    m=101; groups=[1,2,12,48];t=leaf((groups[0],))
    for g in groups[1:]:t=node('J',t,leaf((g,)))
    for j in range(m):
        base=6+2*j;t=node('P',t,node('J',leaf((1<<base,)),leaf((2<<base,))))
    n,l,f,i=size(t);d['synthetic101']={'tree_nodes':n,'leaves':l,'facets_across_leaf_lists':f,'leaf_facet_vertex_incidences':i,'full_inside_plus_two_down_and_avoid_node_visit_bound':5*n,'global_terminals':4*2**m}
    print(json.dumps(d,indent=2,sort_keys=True))
if __name__=='__main__':main()
