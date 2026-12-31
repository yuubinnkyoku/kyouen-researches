#!/usr/bin/env python3
"""Shallow-M beyond-region census (2125z fast lane, 3rd result).

K8359's beyond census (G5) covered M >= 4 only (STAIRCASE-EXT / BFP require it).
This sweep closes the gap: ALL (a,v) with 0 <= M <= 3 (i.e. a <= 4v+4; M >= 1 iff a >= v+2),
v = 2..16, checking the same beyond-region properties:
  (B1) non-vanishing: d_k(t0,v) != 0 for all t0 in [0,M+1], k <= a+1, t0+k >= M+2
  (B2) row single crossing: sign sequence over k = max(0,M+2-t0)..a+1 is
       +...+ -...- (at most one sign change) or all +  [C2 pattern]
       -- we ALSO record any other pattern (all -, -...+ etc.) as a deviation
  (B3) tail sign == sign(A_a(v)) (identity d_{a+1} = (a+1)! A is universal)
  (B4) k*(t0) monotone non-increasing in t0; s* = t0+k* each value <= 2 rows
  (B5) zero triangle {t in [0,M], t+k <= M} still all-zero (EXT-ZROW window,
       holds for any M by the same Pascal argument -- machine re-check here)
  (B6) antidiagonal t+k = M+1: constant in t? sign? (BFP is NOT proved for
       M <= 3; record the sign of Num(M+1,v) per pair)

Exact integer arithmetic, fail-closed on internal errors; deviations are
RECORDED (not fatal) since C2 was only conjectured for M >= 4.
"""
import json, sys, time

def prod(rng):
    r = 1
    for x in rng:
        r *= x
    return r

def NumL(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 3))
    t3 = tv * prod(N - j for j in range(1, a))
    t4 = (t - a) * t * prod(N - j for j in range(1, a))
    t5 = prod(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prod(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def A_lead(a, v):
    return 2 * v**3 * (v + 1)**(a - 4) - (v + 1)**(a - 1) - v**(a - 1)

def sgn(x):
    return (x > 0) - (x < 0)

def diff_triangle(vals):
    tri = [vals]
    cur = vals
    while len(cur) > 1:
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
        tri.append(cur)
    return tri

def main():
    t0 = time.time()
    pairs = []
    stats = {"pairs": 0, "b1_violations": 0, "b2_dev_rows": 0, "b3_violations": 0,
             "b4_violations": 0, "b5_violations": 0, "b6_nonconstant": 0, "m0_pairs": 0,
             "antidiag_sign": {}, "row_patterns": {}, "crossing_pairs": 0}
    deviations = []
    crossing_set = set()
    for v in range(2, 17):
        for a in range(6, 61):
            M = (a - 1) // (v + 1)
            if not (0 <= M <= 3):
                continue
            pairs.append((a, v, M))
            if M == 0:
                stats["m0_pairs"] += 1
            A = A_lead(a, v)
            # values t = 0 .. (M+1)+(a+1)
            tmax = (M + 1) + (a + 1)
            vals = [NumL(a, t, v) for t in range(0, tmax + 1)]
            tri = diff_triangle(vals)
            # d_k(t0) = tri[k][t0]
            def d(k, t0):
                return tri[k][t0]
            # B5: zero triangle
            for t0 in range(0, M + 1):
                for k in range(0, M - t0 + 1):
                    if d(k, t0) != 0:
                        stats["b5_violations"] += 1
                        deviations.append({"type": "B5_zero_triangle", "a": a, "v": v, "M": M, "t0": t0, "k": k})
            # B6: antidiagonal t+k = M+1, t in [0, M+1]
            anti = [d(M + 1 - t, t) for t in range(0, M + 2)]
            if len(set(anti)) > 1:
                stats["b6_nonconstant"] += 1
                deviations.append({"type": "B6_nonconstant_antidiag", "a": a, "v": v, "M": M,
                                   "vals": [str(x) for x in anti]})
            stats["antidiag_sign"][sgn(anti[0])] = stats["antidiag_sign"].get(sgn(anti[0]), 0) + 1
            # B1/B2/B3: beyond region rows
            kstar = {}
            row_pat_counter = {}
            for t0 in range(0, M + 2):
                kmin = max(0, M + 2 - t0)
                seq = [d(k, t0) for k in range(kmin, a + 2)]
                # B1 non-vanishing
                for i, x in enumerate(seq):
                    if x == 0:
                        stats["b1_violations"] += 1
                        deviations.append({"type": "B1_zero_beyond", "a": a, "v": v, "M": M,
                                           "t0": t0, "k": kmin + i})
                # B2 pattern classification
                signs = [sgn(x) for x in seq]
                # count sign changes
                changes = sum(1 for i in range(len(signs) - 1) if signs[i] != signs[i + 1])
                if changes == 0:
                    pat = "all+" if signs[0] > 0 else "all-"
                elif changes == 1:
                    pat = "+to-" if signs[0] > 0 else "-to+"
                else:
                    pat = f"multi({changes})"
                row_pat_counter[pat] = row_pat_counter.get(pat, 0) + 1
                stats["row_patterns"][pat] = stats["row_patterns"].get(pat, 0) + 1
                if pat not in ("all+", "+to-"):
                    stats["b2_dev_rows"] += 1
                    deviations.append({"type": "B2_pattern", "a": a, "v": v, "M": M, "t0": t0, "pat": pat})
                # B3 tail sign
                if sgn(seq[-1]) != sgn(A):
                    stats["b3_violations"] += 1
                    deviations.append({"type": "B3_tail_sign", "a": a, "v": v, "M": M, "t0": t0})
                # k*
                if pat == "+to-":
                    kk = kmin
                    while sgn(d(kk, t0)) > 0:
                        kk += 1
                    kstar[t0] = kk
            if kstar:
                stats["crossing_pairs"] += 1
                crossing_set.add((a, v, M))
                rows = sorted(kstar)
                # B4 monotonicity
                for i in range(len(rows) - 1):
                    if kstar[rows[i]] < kstar[rows[i + 1]]:
                        stats["b4_violations"] += 1
                        deviations.append({"type": "B4_kstar_monotone", "a": a, "v": v, "M": M,
                                           "t0": rows[i], "k*": [kstar[r] for r in rows]})
                svals = {}
                for r in rows:
                    svals.setdefault(r + kstar[r], 0)
                    svals[r + kstar[r]] += 1
                for s, cnt in svals.items():
                    if cnt > 2:
                        stats["b4_violations"] += 1
                        deviations.append({"type": "B4_s_share", "a": a, "v": v, "M": M, "s": s, "cnt": cnt})
    stats["pairs"] = len(pairs)
    # cross-tab: crossing <=> A<0
    across = []
    for (a, v, M) in pairs:
        sA = sgn(A_lead(a, v))
        has_cross = (a, v, M) in crossing_set
        across.append({"a": a, "v": v, "M": M, "signA": sA, "crossing": has_cross})
    xtab = {"A_neg_cross": sum(1 for x in across if x["signA"] < 0 and x["crossing"]),
            "A_neg_nocross": sum(1 for x in across if x["signA"] < 0 and not x["crossing"]),
            "A_pos_cross": sum(1 for x in across if x["signA"] > 0 and x["crossing"]),
            "A_pos_nocross": sum(1 for x in across if x["signA"] > 0 and not x["crossing"])}
    stats["xtab_cross_vs_signA"] = xtab
    out = {"stats": stats, "pairs": pairs, "crossing_records": across,
           "deviations": deviations[:200],
           "n_deviations": len(deviations)}
    with open("output/shallow_census.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({"stats": stats, "n_deviations": len(deviations)}, indent=1))
    if deviations:
        print("FIRST DEVIATIONS:")
        for dv in deviations[:12]:
            print(" ", json.dumps(dv)[:220])

main()
