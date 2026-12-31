#!/usr/bin/env python3
"""Row 0..4 flip-point census, a <= 200 (2300z fast lane, target 2).

For v in {2,3} and rows t0 in [0,4]: extract k*(t0)(a) (first negative k in the
beyond region, single-crossing), stall years (k*(a) == k*(a-1)), and
s* = t0 + k*. Row 4 for v=2 is m(2)(a)+1 (m-column), connecting the row-0 stall
structure to the L3 stall law.
"""
import json, sys

def prod(rng):
    r = 1
    for x in rng:
        r *= x
    return r

def NumL(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 3))
    t3 = tv * prod(N - j for j in range(1, a))
    t4 = (t - a) * t * prod(N - j for j in range(1, a))
    t5 = prod(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prod(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def M_of(a, v): return (a - 1) // (v + 1)
def sgn(x): return (x > 0) - (x < 0)

AMAX = 200
ROWMAX = 4

def row_flips(a, v):
    M = M_of(a, v)
    tmax = min(M + 1, ROWMAX)
    n = tmax + a + 2
    vals = [NumL(a, t, v) for t in range(0, n + 1)]
    D = [vals]
    for k in range(1, a + 2):
        prev = D[-1]
        D.append([prev[i+1] - prev[i] for i in range(len(prev) - 1)])
    out = {}
    ok = True
    for t0 in range(0, tmax + 1):
        kb = M + 2 - t0
        if kb < 0: kb = 0
        seq = []
        for k in range(kb, a + 2):
            val = D[k][t0]
            if val == 0:
                ok = False
                break
            seq.append(sgn(val))
        if not ok:
            out[t0] = None
            continue
        flips = sum(1 for i in range(len(seq) - 1) if seq[i] != seq[i+1])
        if flips > 1:
            ok = False
            out[t0] = None
            continue
        neg = [i for i, s in enumerate(seq) if s < 0]
        out[t0] = (kb + neg[0]) if neg else None
    return M, out, ok

def main():
    census = {}
    AMAX_V = {2: 400, 3: 430}
    for v in (2, 3):
        rows = []
        for a in range(6, AMAX_V[v] + 1):
            M, ks, ok = row_flips(a, v)
            rows.append({"a": a, "M": M, "kstar": {str(t): ks.get(t) for t in sorted(ks)},
                         "single_crossing_ok": ok})
        census[str(v)] = rows
        print(f"=== v={v}: single-crossing all ok: {all(r['single_crossing_ok'] for r in rows)}")
        for t0 in range(0, ROWMAX + 1):
            k0 = {r["a"]: r["kstar"][str(t0)] for r in rows if str(t0) in r["kstar"] and r["kstar"][str(t0)] is not None}
            if len(k0) < 10:
                print(f"row {t0}: incomplete"); continue
            stalls = [a for a in sorted(k0) if a - 1 in k0 and k0[a] == k0[a-1]]
            gaps = [b - a for a, b in zip(stalls, stalls[1:])]
            ks_sorted = sorted(k0)
            print(f"row {t0}: a-range: {ks_sorted[0]}..{ks_sorted[-1]} ({len(ks_sorted)} pts)")
            print(f"row {t0}: k*({t0}) first20: {[k0[a] for a in ks_sorted[:20]]}")
            print(f"row {t0}: stalls: {stalls}")
            print(f"row {t0}: gaps: {gaps}")
    for v in (2, 3):
        with open("row_census_v%d.json" % v, "w") as f:
            json.dump({"amax": AMAX_V[v], "rowmax": ROWMAX, "v": v,
                       "census": census[str(v)]}, f, separators=(",", ":"))
    print("saved row_census_v2.json, row_census_v3.json")

if __name__ == "__main__":
    main()
