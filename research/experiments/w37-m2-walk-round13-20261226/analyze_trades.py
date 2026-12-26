"""Analyze repaired186 vs known1428 and extract signed incidence trades.

Reads only scratch assets; writes trades_summary.json, trades_unique.jsonl(.gz).
"""
from __future__ import annotations
import gzip, json, sys, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
geom = [tuple(map(int, L.split())) for L in (HERE / "geom.txt").read_text().splitlines() if L.strip()]
lines = [set(L) for L in geom]
assert len(lines) == 400 and all(len(L) == 8 for L in lines)

recs = json.loads((HERE / "validated_covers.json").read_text())
uniq = {}
for r in recs:
    m = int(r["mask_hex"], 16)
    uniq.setdefault(m, r)
assert len(uniq) == 186, len(uniq)
repaired = sorted(uniq, key=lambda m: uniq[m]["mask_hex"])
repaired_hex = [uniq[m]["mask_hex"] for m in repaired]
known_json = json.loads((HERE / "pseudo1428_masks.json").read_text())
known = [int(h, 16) for h in known_json["mask_hex"]]
known_set = set(known)
K = len(known)
print("repaired", len(repaired), "known", K)

def loads(mask):
    ld = [0] * 400
    for l in range(400):
        if (mask >> l) & 1:
            for p in geom[l]:
                ld[p] += 1
    return ld

# Verify all masks quickly through xor bit iteration
for name, masks in (("repaired", repaired), ("known", known)):
    ok = 0
    for m in masks:
        assert m.bit_count() == 100
        assert all(v == 2 for v in loads(m)), name
        ok += 1
    print(name, "verified valid 2covers", ok)

# Pairwise overlaps within repaired and against known
ov_rr = Counter()
for i in range(len(repaired)):
    mi = repaired[i]
    for j in range(i + 1, len(repaired)):
        ov_rr[(mi & repaired[j]).bit_count()] += 1
print("repaired-repaired overlap hist:", dict(sorted(ov_rr.items())))

ov_rk = Counter()
best_rk = []
PER = 64
for i, mi in enumerate(repaired):
    best = (-1, -1)
    c = Counter()
    for j, kj in enumerate(known):
        o = (mi & kj).bit_count()
        c[o] += 1
        if o > best[0]:
            best = (o, j)
    ov_rk.update(c)
    best_rk.append(best)
print("repaired-known overlap hist:", dict(sorted(ov_rk.items())))
print("max repaired-known overlap:", max(b[0] for b in best_rk))
print("top repaired-known pairs:", sorted(((b[0], i, b[1]) for i, b in enumerate(best_rk)), reverse=True)[:25])

ov_kk = Counter()
best_kk = []
for i in range(K):
    mi = known[i]
    best = -1
    for j in range(i + 1, K):
        o = (mi & known[j]).bit_count()
        ov_kk[o] += 1
        if o > best:
            best = o
    best_kk.append(best)
print("known-known overlap hist:", dict(sorted(ov_kk.items())))
print("top known-known overlaps:", sorted(enumerate(best_kk), key=lambda t: -t[1])[:20])

out = dict(n_repaired=len(repaired), n_known=K,
           ov_rr={str(k): v for k, v in sorted(ov_rr.items())},
           ov_rk={str(k): v for k, v in sorted(ov_rk.items())},
           best_rk=[[b[0], i, b[1]] for i, b in enumerate(best_rk)],
           ov_kk={str(k): v for k, v in sorted(ov_kk.items())},
           best_kk=[[i, b] for i, b in enumerate(best_kk)])
(HERE / "overlap_stats.json").write_text(json.dumps(out, indent=1))

# ---- trade decomposition ----
# adjacency of lines: intersect at a point
adj = [0] * 400
for a in range(400):
    ma = 0
    for b in range(400):
        if a != b and (lines[a] & lines[b]):
            ma |= 1 << b
    adj[a] = ma

_trade_cache = {}
def decompose(R, A):
    """R,A disjoint nonzero masks with equal point degrees; return component trades."""
    nodes = R | A
    rem = nodes
    comps = []
    while rem:
        low = rem & -rem
        comp = 0
        frontier = low
        while frontier:
            comp |= frontier
            nb = 0
            f = frontier
            while f:
                lb = f & -f
                idx = lb.bit_length() - 1
                nb |= adj[idx]
                f ^= lb
            frontier = nb & nodes & ~comp
        rem &= ~comp
        r = R & comp
        a = A & comp
        # verify balance
        ld = [0] * 400
        f = r
        while f:
            lb = f & -f
            for p in geom[lb.bit_length() - 1]:
                ld[p] += 1
            f ^= lb
        f = a
        while f:
            lb = f & -f
            for p in geom[lb.bit_length() - 1]:
                ld[p] -= 1
            f ^= lb
        assert all(v == 0 for v in ld), "unbalanced component"
        comps.append((r, a))
    return comps

def add_trade(store, r, a, origin):
    assert r and a and not (r & a)
    key = (min(r, a), max(r, a))
    if key not in store:
        store[key] = dict(rsize=r.bit_count(), asize=a.bit_count(),
                          rhex=format(r, "0100x"), ahex=format(a, "0100x"),
                          origin=[origin], count=1)
    else:
        store[key]["count"] += 1
        if len(store[key]["origin"]) < 8:
            store[key]["origin"].append(origin)

def analyze_pairs(name, pairs, store, max_store=None):
    t0 = time.time()
    npairs = 0
    comp_size = Counter()
    whole_size = Counter()
    for (label, mi, mj) in pairs:
        if mi == mj:
            continue
        R = mi & ~mj
        A = mj & ~mi
        assert R.bit_count() == A.bit_count()
        npairs += 1
        whole_size[R.bit_count()] += 1
        cs = decompose(R, A)
        comp_size[len(cs)] += 1
        for r, a in cs:
            assert r.bit_count() == a.bit_count()
            add_trade(store, r, a, label)
            if max_store and len(store) >= max_store:
                print(name, "hit max_store", max_store)
                break
        if max_store and len(store) >= max_store:
            break
    print(name, "pairs", npairs, "elapsed", round(time.time() - t0, 2),
          "whole a hist", dict(sorted(whole_size.items())),
          "components/pair hist", dict(sorted(comp_size.items())),
          "store", len(store))
    return whole_size, comp_size

store = {}
pairs_rr = ((("rr", repaired[i], repaired[j]) for i in range(len(repaired)) for j in range(i + 1, len(repaired))))
analyze_pairs("repaired-pairs", pairs_rr, store)
pairs_rk = ((("rk", repaired[i], known[j]) for i in range(len(repaired)) for j in range(K)))
analyze_pairs("repaired-known", pairs_rk, store)

# summarize trade size distribution
tsz = Counter((v["rsize"], v["asize"]) for v in store.values())
print("unique trades:", len(store), "sizes:", dict(sorted(tsz.items())))
origin_counts = Counter(v["origin"][0][0] if False else v["origin"][0].split(":")[0] for v in store.values())
# Better origin classification from stored labels: repair origin labels are rr/rk plus endpoints encoded later.
with gzip.open(HERE / "trades_unique.jsonl.gz", "wt") as f:
    for key, v in sorted(store.items(), key=lambda kv: (kv[1]["rsize"], kv[1]["rhex"])):
        row = dict(a=v["rsize"], rhex=v["rhex"], ahex=v["ahex"], count=v["count"],
                   origins=v["origin"][:8], n_origins=len(v["origin"]))
        f.write(json.dumps(row) + "\n")
summary = dict(unique_trades=len(store), size_hist={f"{k[0]}": v for k, v in sorted(tsz.items())},
               min_a=min(k[0] for k in tsz), max_a=max(k[0] for k in tsz))
(HERE / "trades_summary.json").write_text(json.dumps(summary, indent=1))
print("summary", summary)
