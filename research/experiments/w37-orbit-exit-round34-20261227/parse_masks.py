#!/usr/bin/env python3
"""Parse orbit39000 masks and literal known10080 into 7xuint64 little-endian binaries."""
from pathlib import Path
import json, numpy as np
ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
EXP = ROOT / 'research/experiments'
val = EXP / 'w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv'
rows = []
seen = {}
orbit = []
orbit_uid = []
dup_pairs = {}
with val.open() as f:
    hdr = f.readline().rstrip('\n').split('\t')
    print('header', hdr)
    for ln in f:
        c = ln.rstrip('\n').split('\t')
        d = dict(zip(hdr, c))
        m = int(d['mask_hex'], 16)
        assert m.bit_count() == 100
        oid = int(d['orbit_cover_id'])
        if m in seen:
            dup_pairs.setdefault(seen[m], []).append(oid)
        else:
            seen[m] = oid
            orbit_uid.append(oid)
            orbit.append(m)
        assert d['popcount'] == '100' and d['loads_all2'] == '1'
N = len(orbit)
print('orbit rows', len(seen), 'distinct', N, 'duplicates', dup_pairs)
def words(m):
    return np.array([(m >> (64*w)) & ((1 << 64)-1) for w in range(7)], dtype=np.uint64)
O = np.stack([words(m) for m in orbit])
O.tofile(OUT / 'orbit_distinct.u64')
np.save(OUT / 'orbit_distinct.npy', O)
oc = json.loads((EXP / 'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())
known = [int(h, 16) for h in oc['mask_hex']]
assert len(known) == 10080 == len(set(known))
assert all(m.bit_count() == 100 for m in known)
K = np.stack([words(m) for m in known])
K.tofile(OUT / 'known10080.u64')
np.save(OUT / 'known10080.npy', K)
# flags
bset = set(known)
flags = [('literal' if m in bset else 'nonliteral') for m in orbit]
print('distinct orbit literal', flags.count('literal'))
import hashlib
for name in ['orbit_distinct.u64', 'known10080.u64']:
    p = OUT / name
    print(name, p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest())
with (OUT / 'orbit_distinct_map.tsv').open('w') as f:
    f.write('distinct_index\torbit_cover_id\tmask_hex\n')
    for i, (oid, m) in enumerate(zip(orbit_uid, orbit)):
        f.write(f'{i}\t{oid}\t{m:0100x}\n')
with (OUT / 'dup_pairs.json').open('w') as f:
    json.dump(dup_pairs, f, indent=1)
