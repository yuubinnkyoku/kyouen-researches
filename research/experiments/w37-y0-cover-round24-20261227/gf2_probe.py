#!/usr/bin/env python3
"""GF(2) / linear-algebra probe of residual capacity-2 exact cover.

x in {0,1}^300 must satisfy A x = 2*1 over Z, hence A x = 0 over GF(2).
So x lies in ker_F2(A).  If nullity is small, enumerate all kernel vectors
and test load==2 exactly.  Also reports ranks over GF(p) for other primes
and a rational rowspace/kernel dimension indicator.
"""
import sys, json, time
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from geom import Geom, NP, NFREE

g = Geom()
# rows: point bitmasks over 300 free lines
rows2 = []
for p in range(NP):
    m = 0
    for l in g.inc[p]:
        m |= 1 << l
    rows2.append(m)

# Gaussian elimination over GF(2): track whether each row is pivot etc.
def gf2_rank_nullspace(rows, ncols):
    piv = {}  # pivot col -> row bits (with RHS bit at ncols if augmented)
    aug = [(r << 1) for r in rows]  # RHS 0: x in kernel -> rows homogeneous
    basis = []
    for r in aug:
        while r:
            pc = r.bit_length() - 2  # highest variable bit
            if pc in piv:
                r ^= piv[pc]
            else:
                piv[pc] = r
                break
    rank = len(piv)
    # construct kernel basis by back-substitution: free columns
    free = [c for c in range(ncols) if c not in piv]
    # Reduced row echelon: eliminate pivot columns from other rows
    pivot_cols = sorted(piv.keys())
    # First ensure each pivot row has pivot bit and no other pivot bits above? Do full RREF.
    # Convert piv to rows with pivot column only among pivot cols
    # Perform elimination of each pivot from all other pivot rows.
    for pc in pivot_cols:
        r = piv[pc]
        for qc in pivot_cols:
            if qc != pc and ((piv[qc] >> (qc + 1)) & 1) and ((piv[qc] >> (pc + 1)) & 1):
                piv[qc] ^= r
    # Now each pivot row qc: x_qc = sum_{free c in row} x_c
    kernel = []
    for fc in free:
        v = 1 << fc
        for pc in pivot_cols:
            if (piv[pc] >> (fc + 1)) & 1:
                v |= 1 << pc
        kernel.append(v)
    return rank, free, kernel, piv

t0 = time.time()
rank2, free, kernel, piv = gf2_rank_nullspace(rows2, NFREE)
nullity = NFREE - rank2
print(f"[GF2] 400x{NFREE}: rank={rank2} nullity={nullity} time={time.time()-t0:.3f}s")

res = {"gf2_rank": rank2, "gf2_nullity": nullity, "n_free": NFREE}

if nullity <= 26:
    # enumerate all 2^nullity kernel vectors, count weight-100 and load patterns
    K = len(kernel)
    print(f"enumerating 2^{K} = {1 << K} kernel vectors...")
    # Gray code enumeration
    v = 0
    weights = Counter()
    load_ok = []
    cand_weight100 = 0
    minmax = {}
    for i in range(1 << K):
        if i:
            b = (i & -i).bit_length() - 1
            v ^= kernel[b]
        w = v.bit_count()
        weights[w] += 1
        if w == 100:
            cand_weight100 += 1
            # verify loads exactly 2
            loads = [0] * NP
            x = v
            while x:
                lb = x & -x
                l = lb.bit_length() - 1
                x ^= lb
                for p in g.lines[l]:
                    loads[p] += 1
            if all(z == 2 for z in loads):
                load_ok.append(format(v, "0300b"))
            minmax[max(loads)] = minmax.get(max(loads), 0) + 1
    print("kernel weight histogram:", dict(sorted(weights.items())))
    print("weight-100 kernel vectors:", cand_weight100)
    print("weight-100 with max load histogram:", dict(sorted(minmax.items())))
    print("EXACT residual solutions found:", len(load_ok))
    for s in load_ok[:20]:
        print("  SOL", s)
    res.update({"enumerated": 1 << K, "kernel_weight_hist": dict(sorted(weights.items())),
                "weight100_kernel_vectors": cand_weight100,
                "weight100_maxload_hist": dict(sorted(minmax.items())),
                "exact_solutions": len(load_ok),
                "exact_solution_bits": load_ok[:100]})
else:
    print("nullity too large for direct enumeration")
    # Analyze kernel random samples: weight distribution of random kernel elements
    import random
    rnd = random.Random(1)
    weights = Counter()
    for _ in range(20000):
        v = 0
        for k in kernel:
            if rnd.getrandbits(1):
                v ^= k
        weights[v.bit_count()] += 1
    print("random kernel weight mean≈", sum(w*c for w,c in weights.items())/20000, "range", min(weights), max(weights))

Path(__file__).with_name("gf2_probe.json").write_text(json.dumps(res, indent=2))
