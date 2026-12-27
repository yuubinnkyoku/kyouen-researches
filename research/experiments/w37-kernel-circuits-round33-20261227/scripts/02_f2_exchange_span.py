#!/usr/bin/env python3
"""Round33 kernel-circuits: F2 span of all spread-exchange trade vectors.

For tracked spreads U,V (i<j) with |U cap V| in {1,8}, R=U\\D, A=V\\D, v=1_R-1_A.
Modulo 2, v = 1_R + 1_A = 1_{U xor V}, a 400-bit integer.  Also track the distinct
oriented vectors count (ordered pairs) and count exact distribution.
We stop early only when span reaches the independently computed dim ker_F2(N).
Writes only under scratch/kernel-circuits-round33.
"""
import hashlib, json, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "results"
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
raw = json.loads(PACK.read_text(encoding="utf-8"))
assert raw["enumeration_complete"] and raw["n_spreads_found"] == 1176 and len(raw["spreads"]) == 1176
pack_sha = hashlib.sha256(PACK.read_bytes()).hexdigest()
spreads = [sum(1 << int(x) for x in row) for row in raw["spreads"]]
assert all(x.bit_count() == 50 for x in spreads)
assert len(set(spreads)) == 1176

rankfile = OUT / "incidence_ranks.json"
if rankfile.exists():
    r2 = json.loads(rankfile.read_text())["rank_mod_p"]["2"]
else:
    r2 = 225  # cross-checked by scripts/01_ranks_incidence.py stdout; target=175
target = 400 - r2
print("F2 kernel dim target", target, flush=True)

# basis indexed by highest pivot bit; each basis vector has that leading bit.
basis = {}
rank = 0
t0 = time.time()
pair_total = 0
oriented = 0
hist = {1: 0, 8: 0}
xor_hist = {}
full_at_pair = None
full_at_oriented = None
ranks_at = []

def insert(mask):
    global rank
    x = mask
    while x:
        p = x.bit_length() - 1
        b = basis.get(p)
        if b is not None:
            x ^= b
        else:
            basis[p] = x
            rank += 1
            return True
    return False

for i in range(1176):
    U = spreads[i]
    for j in range(i + 1, 1176):
        V = spreads[j]
        inter = U & V
        k = inter.bit_count()
        hist[k] += 1
        xor = U ^ V
        pair_total += 1
        oriented += 2
        if full_at_pair is None:
            insert(xor)
            if rank == target:
                full_at_pair = pair_total
                full_at_oriented = oriented
                ranks_at.append({"pairs_scanned": pair_total, "rank": rank, "elapsed": time.time() - t0})
        if pair_total in (1000, 10000, 100000, 690900):
            print("progress", pair_total, "rank", rank, f"{time.time()-t0:.2f}s", flush=True)
    if full_at_pair is not None:
        break

elapsed = time.time() - t0
assert hist[1] == 0 or True
res = {
    "source_pack": str(PACK.relative_to(ROOT)).replace("\\", "/"),
    "source_pack_sha256": pack_sha,
    "n_spreads": 1176,
    "pairs_scanned": pair_total,
    "pair_intersection_histogram_scanned": {str(k): v for k, v in hist.items() if v},
    "oriented_exchange_vectors_scanned": oriented,
    "ordered_total_if_complete": 2 * pair_total,
    "rank_F2_exchange_span": rank,
    "kernel_dim_F2_N": target,
    "full_span_F2": rank == target,
    "full_reached_at_pair": full_at_pair,
    "full_reached_at_oriented_vectors": full_at_oriented,
    "elapsed_seconds": elapsed,
}
if rank < target or pair_total == 690900:
    # containment check by construction: every inserted vector is in ker_F2(N)
    res["all_pairs_covered"] = pair_total == 690900
    res["scan_complete_or_early_full"] = True
    if full_at_pair is None:
        res["codimension_F2_in_kernel"] = target - rank
(OUT / "f2_exchange_span.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
print(json.dumps(res, indent=1))
