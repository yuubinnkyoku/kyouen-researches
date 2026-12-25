import json, glob, itertools, os
import numpy as np

BASE = 'research/experiments/w37-symmetric-m4-covers-20261226/output'
files = sorted(glob.glob(os.path.join(BASE, '*_inv_m4.json')))
data = {}
for f in files:
    j = json.load(open(f))
    name = os.path.basename(f).replace('_inv_m4.json', '')
    data[name] = j
    print('===', name, 'keys=', list(j.keys()))
    print(' matrix=', j['matrix'])
    print(' len(lines)=', len(j['lines']), 'first=', j['lines'][:8])
    print(' chosen_vars type=', type(j['chosen_vars']), 'len=', len(j['chosen_vars']), 'sample=', j['chosen_vars'][:5])
    print(' variables type=', type(j['variables']), 'len=', len(j['variables']), 'sample=', j['variables'][:2])
    print(' load_hist=', j['load_hist'], 'overlapY0=', j['overlapY0'])

# Need the 400-line universe indexing. Check lines values; likely indices 0..399.
for name, j in data.items():
    lines = [int(x) for x in j['lines']]
    print(name, 'min/max line idx', min(lines), max(lines), 'unique', len(set(lines)))
