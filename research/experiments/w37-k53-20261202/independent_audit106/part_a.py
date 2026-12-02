"""Audit part A: claim 1 (field-reduction algebra) and claim 2(a) (1-tight = lines)."""
import sys, json
import numpy as np
from audit_core import W3q, partial_spread

out = {}

# ---------------------------------------------------------------- claim 1
# BKLP JCTA 114 (2007) sect. 5.3 table (verbatim, from independent_lit_bklp/FINDINGS.md):
#   W(2r-1, q^e) -> W(2er-1, q)      m-ovoid -> m (q^e-1)/(q-1) -ovoid
#   H(2r, q^{2e})-> W(2e(r+1)-1,q)   m-ovoid -> m (q^{2e}-1)/(q-1) -ovoid
q = 7
target = 3   # 2er-1 = 3

# W -> W line
sols_W = []
for e in range(1, 12):
    for r in range(1, 12):
        if 2 * e * r - 1 == target:
            mult = (pow(q, e) - 1) // (q - 1)
            sols_W.append((e, r, mult, pow(q, e) - 1, (q - 1), (pow(q, e) - 1) % (q - 1)))
# H -> W line
sols_H = []
for e in range(1, 12):
    for r in range(1, 12):
        if 2 * e * (r + 1) - 1 == target:
            mult = (pow(q, 2 * e) - 1) // (q - 1)
            sols_H.append((e, r, mult))

out["claim1"] = {
    "q": q, "target_rank2_dim": target,
    "W_to_W": {"solutions_2er_minus_1_eq_3": sols_W,
               "er_forced": 2,
               "note": "er=2 with e,r>=1 gives (1,2) and (2,1). r must be the rank of the SOURCE W(2r-1,q^e): r=1 gives W(1,q^e)=rank1, r=2 gives W(3,q^e) source."},
    "H_to_W": {"solutions": sols_H},
}
# enumerate er=2 fully
allpairs = [(e, r) for e in range(1, 6) for r in range(1, 6) if e * r == 2]
out["claim1"]["W_to_W"]["pairs_er_eq_2"] = allpairs
out["claim1"]["W_to_W"]["multiplier_for_(2,1)"] = (q**2 - 1) // (q - 1)
out["claim1"]["W_to_W"]["multiplier_for_(1,2)"] = (q**1 - 1) // (q - 1)
# H variant: e(r+1)=2 -> (1,1); multiplier (q^2-1)/(q-1)
out["claim1"]["H_to_W"]["pairs_er1_eq_2"] = [(e, r) for e in range(1, 6) for r in range(0, 6) if e * (r + 1) == 2]
out["claim1"]["H_to_W"]["multiplier_(1,1)"] = (q**2 - 1) // (q - 1)
# what m-ovoids does the rank-1 source have?
out["claim1"]["source_rank1_note"] = "source W(1,49) has 50 points and one 'line' = all 50; m-ovoid = any m-subset, m in 0..50; the induced m=1 image is the 8-ovoid == the whole point set (multiplier 8 => 8*(49+1)/... )"
# sanity: does multiplier 8 times an ovoid of the source (50 pts) give 400 = whole W(3,7)?
out["claim1"]["check_8_times_50"] = 8 * (q**2 + 1)

# ---------------------------------------------------------------- build W(3,7)
w = W3q(q)
out["model"] = {"points": w.n, "lines": w.nlines,
                "points_per_line": sorted({len(L) for L in w.lines}),
                "lines_per_point": sorted({len(s) for s in w.lines_at}),
                "perp_size": sorted({len(s) for s in w.perp})}

# ambient spectrum of the point graph
ev = w.spectrum(w.A)
vals, counts = np.unique(np.round(ev, 6), return_counts=True)
out["ambient_spectrum"] = {float(v): int(c) for v, c in zip(vals, counts)}

# non-isotropic line count: total lines of PG(3,7) minus isotropic
# total projective lines in PG(3,q): (q^2+1)(q^2+q+1)
tot_lines = (q*q + 1) * (q*q + q + 1)
out["model"]["noniso_lines"] = tot_lines - w.nlines
out["model"]["q2_q2p1"] = q*q*(q*q+1)

# ---------------------------------------------------------------- claim 2(a): 1-tight == lines
res = {}
L0 = w.lines[0]
# |L cap perp(P)| for P in L and P not in L
inL = [len(set(L0) & set(w.perp[p])) for p in L0]
outL = [len(set(L0) & set(w.perp[p])) for p in range(w.n) if p not in L0]
res["line_intersection_in"] = sorted(set(inL))
res["line_intersection_out"] = sorted(set(outL))
res["line_is_1_tight_twosided"] = w.is_itight(set(L0), 1)[:2]
res["line_tight_index"] = w.tight_index(set(L0))

# are there 1-tight sets that are NOT lines?  search random sets of size 8 that are 1-tight
rng = np.random.default_rng(1)
nonline = None
for _ in range(3000):
    T = set(rng.choice(w.n, size=q + 1, replace=False).tolist())
    ok, sz, bad = w.is_itight(T, 1)
    if ok and sz and frozenset(T) != frozenset(L0):
        # is it a line?
        if frozenset(T) not in w.lset:
            nonline = L0
            nonline = sorted(T)
            break
res["size8_random_1tight_not_a_line"] = nonline

# candidate sets that FAIL: ovoids / caps, partial spreads, single points, plane sections
def report(name, T):
    i = w.tight_index(set(T))
    return {"name": name, "size": len(T), "tight_index": i,
            "perp_counts_in": sorted({int(c) for p, c in zip(range(w.n), w.perp_counts(set(T))) if p in set(T)})[:6],
            "perp_counts_out": sorted({int(c) for p, c in zip(range(w.n), w.perp_counts(set(T))) if p not in set(T)})[:6]}

cands = []
cands.append(report("single point", [0]))
cands.append(report("line (1-tight)", w.lines[0]))
ps5 = partial_spread(w, 5, 7)
Tps5 = sorted({p for k in ps5 for p in w.lines[k]})
cands.append(report("partial spread of 5 lines", Tps5))
ps15 = partial_spread(w, 15, 11)
Tps15 = sorted({p for k in ps15 for p in w.lines[k]})
cands.append(report("partial spread of 15 lines", Tps15))
Tcomp = sorted(set(range(w.n)) - set(Tps15))
cands.append(report("complement of 15-line partial spread", Tcomp))
ps30 = partial_spread(w, 30, 13)
Tps30 = sorted({p for k in ps30 for p in w.lines[k]})
cands.append(report("partial spread of 30 lines", Tps30))
res["candidate_sets"] = cands

# exhaustive: 15 disjoint lines => 15-tight? check several random partial spreads of each k
for k in (1, 2, 5, 15, 30, 50):
    okall = True
    for s in range(3):
        ks = partial_spread(w, k, 100 + s)
        if len(ks) < k:
            okall = None
            break
        T = {p for kk in ks for p in w.lines[kk]}
        if w.tight_index(T) != k:
            okall = False
    res[f"partial_spread_k={k}_is_k_tight"] = okall

out["claim2a"] = res

print(json.dumps(out, indent=1, default=str))
