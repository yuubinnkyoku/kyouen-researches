#!/usr/bin/env python3
# aggregate_check.py — verify that the chunked m=19 sweep records tile every
# (sigma, perm) pair space exactly once, and total the swept pairs.
#   python3 aggregate_check.py <dir-with-s{sig}_*.jsonl> <maxsigma>
import json, glob, collections, sys
from math import comb
def perm_pairs(m, prof):
    s = sorted(prof); return comb(m, s[0]) * comb(m, s[1])
def arrangements(sig):
    return [(a0,a1,a2,a3) for a0 in range(5) for a1 in range(5)
            for a2 in range(5) for a3 in range(5) if a0+a1+a2+a3 == sig]
d = sys.argv[1]; maxsig = int(sys.argv[2]); grand = 0; problems = []
for sig in range(maxsig + 1):
    byperm = collections.defaultdict(list)
    for f in sorted(glob.glob(f'{d}/s{sig}_*.jsonl')):
        for line in open(f):
            r = json.loads(line)
            byperm[r['perm']].append(r)
    for p, prof in enumerate(arrangements(sig)):
        recs = byperm.get(p, []); exp = perm_pairs(19, prof)
        ranges = sorted(set((r.get('pairFrom',0), r.get('pairTo',-1) if r.get('pairTo',-1) > 0 else exp) for r in recs))
        cur = 0; tiled = True
        for a,b in ranges:
            if a != cur: tiled = False; break
            cur = b
        if cur != exp: tiled = False
        unk = sum(r['unknown'] for r in recs); wit = sum(r['witnesses'] for r in recs)
        s = sum(r['pairs'] for r in recs); grand += s
        if not tiled or unk or wit: problems.append((sig, p, s, exp, unk, wit))
dedup = sum(perm_pairs(19, pr) for sig2 in range(maxsig + 1) for pr in arrangements(sig2))
print(json.dumps({"raw_total_pairs": grand, "dedup_tiled_total": dedup,
                  "problems": problems,
                  "verdict": "PASS" if not problems and dedup == 11439082 else "FAIL"}))

