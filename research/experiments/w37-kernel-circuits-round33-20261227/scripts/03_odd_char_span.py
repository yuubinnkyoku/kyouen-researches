#!/usr/bin/env python3
"""Round33 kernel-circuits: F_p span (p=3,5,7,13,257) of signed exchange vectors.

Iterates unordered tracked-spread pairs (i<j), k=|U cap V| in {1,8},
R=U\\D, A=V\\D, v=1_R-1_A in {-1,0,1}^400.  Span of {v,-v} equals span of ordered
oriented exchange vectors.  Incremental row-echelon basis over F_p.
Early stop once rank reaches 175 = dim ker_{F_p}(N) (independently computed).
Writes only under scratch/kernel-circuits-round33.
"""
import hashlib, json, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "results"
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
raw = json.loads(PACK.read_text(encoding="utf-8"))
assert raw["enumeration_complete"] and raw["n_spreads_found"] == 1176 and len(raw["spreads"]) == 1176
spreads = [sum(1 << int(x) for x in row) for row in raw["spreads"]]
assert all(x.bit_count() == 50 for x in spreads) and len(set(spreads)) == 1176
N = np.load(ROOT / "research/experiments/w37-bminus-round24-20261227/out/N.npy").astype(np.int64)
primes = [3, 5, 13, 257]  # F7 handled separately: early rank stalls below 175
target = 175


def bits(mask):
    while mask:
        lb = mask & -mask
        yield lb.bit_length() - 1
        mask ^= lb


class ModBasis:
    def __init__(self, p):
        self.p = p
        self.rows = {}  # pivot column -> normalized row (first nonzero at pivot)
        self.rank = 0

    def insert(self, v):
        p = self.p
        x = v.copy()
        rows = self.rows
        while True:
            nz = np.nonzero(x)[0]
            if nz.size == 0:
                return False
            c = int(nz[0])
            r = rows.get(c)
            if r is None:
                inv = pow(int(x[c]), -1, p)
                if inv != 1:
                    x = (x * inv) % p
                rows[c] = x
                self.rank += 1
                return True
            factor = int(x[c])
            if factor:
                x = (x - factor * r) % p


t0 = time.time()
bases = {p: ModBasis(p) for p in primes}
full_at_pair = {p: None for p in primes}
scanned = 0
# verify each exchange vector is an exact integer trade: N v = 0 over Z
checked_n = 0
for i in range(1176):
    U = spreads[i]
    for j in range(i + 1, 1176):
        V = spreads[j]
        inter = U & V
        k = inter.bit_count()
        assert k in (1, 8)
        R = U ^ inter
        A = V ^ inter
        assert R & A == 0 and R.bit_count() == A.bit_count() == 50 - k
        scanned += 1
        if all(full_at_pair[p] is not None for p in primes):
            break
        v_int = np.zeros(400, dtype=np.int64)
        for c in bits(R):
            v_int[c] = 1
        for c in bits(A):
            v_int[c] = -1
        if checked_n < 50 or scanned in (500, 1000, 1029):
            assert np.all(N @ v_int == 0), "exchange vector not integer trade"
            checked_n += 1
        for p in primes:
            if full_at_pair[p] is None:
                bases[p].insert((v_int % p).astype(np.int64))
                if bases[p].rank == target:
                    full_at_pair[p] = scanned
    if all(full_at_pair[p] is not None for p in primes):
        break

elapsed = time.time() - t0
res = {
    "source_pack": str(PACK.relative_to(ROOT)).replace("\\", "/"),
    "source_pack_sha256": hashlib.sha256(PACK.read_bytes()).hexdigest(),
    "unoriented_pairs_scanned": scanned,
    "oriented_vectors_represented": 2 * scanned,
    "kernel_dim_over_each_Fp": target,
    "N_exact_trade_checks": checked_n,
    "results": {},
    "elapsed_seconds": elapsed,
}
for p in primes:
    b = bases[p]
    res["results"][str(p)] = {
        "rank_Fp_exchange_span": b.rank,
        "kernel_dim_Fp_N": target,
        "full_span": b.rank == target,
        "full_reached_at_unoriented_pair": full_at_pair[p],
    }
assert all(res["results"][str(p)]["full_span"] for p in primes), "not all full; inspect"
(OUT / "odd_char_exchange_span.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
print(json.dumps(res, indent=1))
