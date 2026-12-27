#!/usr/bin/env python3
"""Round33 kernel-circuits: known10080 difference membership in exchange spans.

Known masks from tracked orbit_closure.json (10080 B-fixed covers, size100, load2).
Differences d_k = m_k - m_0 in {-1,0,1}^400.  Tests membership over F2/F3/F5/F7/F13/F257:
reconstruct exchange span basis from first pairs, reduce all differences.
For F2 also rank of known masks mod2 and differences mod2.
For F7 also compute rank of known diffs and exhibit explicit nonmembership if present.
Writes only under scratch/kernel-circuits-round33.
"""
import json, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "results"
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
OC = ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json"
raw = json.loads(PACK.read_text())
spreads = [sum(1 << int(x) for x in row) for row in raw["spreads"]]
oc = json.loads(OC.read_text())
hexes = oc["mask_hex"]
assert len(hexes) == 10080
known = [int(h, 16) for h in hexes]
assert all(x.bit_count() == 100 for x in known)
K = np.zeros((10080, 400), dtype=np.int8)
for k, m in enumerate(known):
    for i in range(400):
        K[k, i] = (m >> i) & 1
N = np.load(ROOT / "research/experiments/w37-bminus-round24-20261227/out/N.npy").astype(np.int64)
assert np.array_equal(K.astype(np.int64) @ N.T, np.full((10080, 400), 2))
base = K[0]
D = K.astype(np.int16) - base.astype(np.int16)  # 10080 x 400, {-1,0,1}
assert set(np.unique(D).tolist()) == {-1, 0, 1}


def bits(mask):
    while mask:
        lb = mask & -mask
        yield lb.bit_length() - 1
        mask ^= lb


class ModBasis:
    def __init__(self, p):
        self.p = p; self.rows = {}; self.rank = 0
    def reduce(self, x):
        x = x.copy(); p = self.p; rows = self.rows
        while True:
            nz = np.nonzero(x)[0]
            if nz.size == 0:
                return None
            c = int(nz[0]); r = rows.get(c)
            if r is None:
                return x, c
            fac = int(x[c])
            if fac:
                x = (x - fac * r) % p
    def insert(self, v):
        out = self.reduce(v)
        if out is None:
            return False
        r, c = out
        inv = pow(int(r[c]), -1, self.p)
        if inv != 1:
            r = (r * inv) % self.p
        self.rows[c] = r
        self.rank += 1
        return True


primes = [2, 3, 5, 7, 13, 257]
bases = {p: ModBasis(p) for p in primes}
window = {p: None for p in primes}  # number of initial pairs inserted (None=until full)
max_pairs = {2: 1029, 3: 1029, 5: 1029, 13: 1029, 257: 1029, 7: 5000}
t0 = time.time()
scanned = 0
for i in range(1176):
    U = spreads[i]
    for j in range(i + 1, 1176):
        V = spreads[j]
        inter = U & V
        k = inter.bit_count(); assert k in (1, 8)
        R = U ^ inter; A = V ^ inter
        scanned += 1
        v_int = np.zeros(400, dtype=np.int16)
        for c in bits(R): v_int[c] = 1
        for c in bits(A): v_int[c] = -1
        for p in primes:
            if bases[p].rank < 175 and scanned <= max_pairs[p]:
                bases[p].insert((v_int % p).astype(np.int64))
        if scanned >= max(max_pairs.values()):
            break
    if scanned >= max(max_pairs.values()):
        break
print("scanned", scanned, {p: bases[p].rank for p in primes}, f"{time.time()-t0:.2f}s", flush=True)

res = {
    "known_masks": 10080,
    "known_first_hex": hexes[0],
    "difference_entries": {"+1": int((D == 1).sum()), "-1": int((D == -1).sum()), "0": int((D == 0).sum())},
    "exchange_span_pairs_scanned": scanned,
    "per_prime": {},
    "elapsed_seconds": None,
}
for p in primes:
    b = bases[p]
    in_span = 0
    outside = []
    for k in range(10080):
        x = (D[k].astype(np.int64) % p)
        out = b.reduce(x)
        if out is None:
            in_span += 1
        elif len(outside) < 5:
            outside.append(k)
    # rank of known differences over F_p
    kb = ModBasis(p)
    for k in range(10080):
        kb.insert((D[k].astype(np.int64) % p))
    entry = {
        "exchange_basis_rank_from_scanned_prefix": b.rank,
        "known_diffs_in_prefix_exchange_span": in_span,
        "known_diffs_outside_prefix_exchange_span": 10080 - in_span,
        "outside_examples_indices": outside,
        "rank_known_diffs_Fp": kb.rank,
    }
    if b.rank == 175:
        entry["conclusion"] = "exchange prefix spans full kernel -> all known diffs in span"
    else:
        entry["conclusion"] = "exchange prefix rank <175; explicit outside count recorded (for F7 see full scan in f7_exchange_span_full.json)"
    res["per_prime"][str(p)] = entry
    print("prime", p, entry, f"{time.time()-t0:.2f}s", flush=True)
res["elapsed_seconds"] = time.time() - t0
(OUT / "known_containment.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
print("wrote known_containment.json")
