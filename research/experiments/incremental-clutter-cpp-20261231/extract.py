"""Extract exactly four published K8168 fixture groups from source checkout."""
import hashlib, json, pathlib, sys
repo=pathlib.Path(sys.argv[1])
parent=repo/'research/experiments'
d=parent/'terminal-parity-local-affine-components-20261230'
paths=[d/(name+'.txt') for name in ('fixed27','holdout36','fresh36')]
paths+=[parent/'facet-free-core-contrast-20261231/new-holdout.json']
for p in paths:print(hashlib.sha256(p.read_bytes()).hexdigest(),p.relative_to(repo))
for p in paths[:-1]:pathlib.Path(p.name).write_bytes(p.read_bytes())
rows=json.loads(paths[-1].read_text())['rows']
with open('new36.txt','w') as f:
 print(len(rows),file=f)
 for row in rows:print(0,row['n'],len(row['edges']),*row['edges'],file=f)
# Header: fixture count. Row: group id, number of labels, edge count, edge masks.
