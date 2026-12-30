"""Independent homogeneous determinant audit and new holdout overlap counter."""
from itertools import combinations,permutations
import json
from pathlib import Path
from new_holdout import forbidden
from core import read
P=[(1,i%7,i//7,(i%7)**2+(i//7)**2) for i in range(49)]
terms=[(q,(-1)**sum(q[i]>q[j] for i,j in combinations(range(4),2))) for q in permutations(range(4))]
found=set();cnt=0
for ia,ib,ic,id in combinations(range(49),4):
    a,b,c,d=P[ia],P[ib],P[ic],P[id]
    if not sum(s*a[q[0]]*b[q[1]]*c[q[2]]*d[q[3]] for q,s in terms):
        found.add((1<<ia)|(1<<ib)|(1<<ic)|(1<<id))
    cnt+=1
assert found==set(forbidden())
rows=json.load(open('new-holdout.json'))['rows']
old={r for name in ('fixed27','holdout36','fresh36') for r in read(Path('../terminal-parity-local-affine-components-20261230')/(name+'.txt'))}
assert len({tuple(row['selected']) for row in rows})==len(rows)
same=sum((r['n'],tuple(r['edges'])) in old for r in rows)
print(json.dumps({'quad_tests':cnt,'forbidden_quads':len(found),'fresh_selected_sets':len(rows),'exact_label_stable_residual_overlap_old':same},indent=2))
