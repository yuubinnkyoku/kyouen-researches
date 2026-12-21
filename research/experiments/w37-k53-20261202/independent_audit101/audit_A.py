"""Audit 101 (A1-A3): spread cap bound, profile rigidity, first-moment tautology.

Every number printed here is recomputed with audit-101 code (geom.py, dpc.py);
nothing is imported from the round-101 experiments.

A1  |C ^ L| <= K - q^2 for blocking sets (spread through L); sharpness at the
    known optima q=3/K=11, q=5/K=29, q=7/K=55 (max k_L = 2/4/6); the q=7,K=53
    consequences (k_L <= 4, 24 <= E <= 48, at most 24 lines with k_L >= 2).
A2  profile rigidity: {k_L - 1} partitions c = K - q^2 - 1 (parts <= c); the
    q=7,K=53 shapes (4),(3,2),(2,2,2); the 55-set version (partition of 5).
A3  B_L = sum_{L' ~ L, L' != L} j_L' = (q-1) j_L + c for EVERY point set.
"""

import json
import random
import time

from geom import W3q, bits, verify_spread
import dpc


def partitions_of(n, maxpart):
    out = []

    def rec(rem, cap, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for p in range(min(rem, cap), 0, -1):
            rec(rem - p, p, cur + [p])

    rec(n, maxpart, [])
    return out


def spread_k(W, spread, mask):
    return [  (mask & W.lines[li]).bit_count() for li in spread ]


def main():
    R = {"A1": {}, "A2": {}, "A3": {}}
    t0 = time.time()
    print("=== A1: spread cap bound ===")
    res = {}
    for q, K, expect_max in ((3, 11, 2), (5, 29, 4), (7, 55, 6)):
        W = W3q(q)
        pairs = W.collinear_pairs()
        # use the double-pencil witness (the known optimum at each q)
        xi, yi = pairs[0]
        fam = dpc.all_sets(W, xi, yi)
        assert len(fam) == 2 ** q - 2, len(fam)
        masks = sorted(set(fam.values()))
        best = None
        for T, m in fam.items():
            if best is None or m == fam[min(fam)]:
                pass
        m0 = fam[1]
        h = W.hist_of(m0)
        kvals = [k for k in h for _ in range(h[k])]
        ok_size = m0.bit_count() == K
        ok_block = W.is_blocking(m0)
        mx = max(h)
        # cap bound on every line
        viol = sum(1 for lm in W.lines if (m0 & lm).bit_count() > K - q * q)
        # the bound is attained by L (the defining line): K - q^2
        Lm = W.lines[W.line_of[(xi, yi)]]
        kL = (m0 & Lm).bit_count()
        # spread through L: the other q^2 lines each carry exactly 1 point
        sp = W.spread_through(W.line_of[(xi, yi)])
        verify_spread(W, sp)
        ks = spread_k(W, sp, m0)
        other = [ks[i] for i, li in enumerate(sp) if li != W.line_of[(xi, yi)]]
        res[f"q{q}"] = {
            "K": K, "size_ok": ok_size, "blocking": ok_block,
            "line_histogram": {str(k): v for k, v in sorted(h.items())},
            "max_line_intersection": mx, "K_minus_q2": K - q * q,
            "attained": mx == K - q * q,
            "cap_bound_violations_over_all_400_lines": viol,
            "k_on_defining_line_L": kL,
            "spread_through_L_others_all_1": set(other) == {1},
            "spread_sum_k_minus_1": sum(k - 1 for k in ks),
            "K_minus_(q2+1)": K - (q * q + 1),
            "spread_identity_holds": sum(k - 1 for k in ks) == K - (q * q + 1),
        }
        print(f"  q={q} K={K}: size={m0.bit_count()} blocking={ok_block} "
              f"max k_L={mx} (K-q^2={K-q*q}) attained={mx==K-q*q} "
              f"capviol={viol} hist={dict(sorted(h.items()))} "
              f"spread(other lines all 1)={set(other)=={1}}")
        # extra: all 126 sets satisfy the cap bound and are blocking
        allviol = 0
        nonblock = 0
        for m in masks:
            if any((m & lm).bit_count() > K - q * q for lm in W.lines):
                allviol += 1
            if not W.is_blocking(m):
                nonblock += 1
        res[f"q{q}"]["all_2^q_minus_2_sets_cap_violations"] = allviol
        res[f"q{q}"]["all_2^q_minus_2_sets_non_blocking"] = nonblock
        print(f"       over all {len(masks)} S(T): cap-bound violations={allviol}, "
              f"non-blocking={nonblock}")
    R["A1"]["sharpness"] = res

    # ---- q=7, K=53 consequences
    q = 7
    W = W3q(q)
    K53 = 53
    X = (q + 1) * K53 - (q + 1) * (q * q + 1)   # sum k_L - 400  = 8K - 400
    c = K53 - q * q - 1
    # exhaustive: all j-vectors (parts <= 3) with sum 24 -> range of E
    parts = partitions_of(X, 3)
    Es = []
    for p in parts:
        Es.append(sum(j * (j + 1) // 2 for j in p))
    nz = max(len(p) for p in parts)
    R["A1"]["q7_K53"] = {
        "X_sum_j": X, "8K_minus_400": (q + 1) * K53 - (q + 1) * (q * q + 1),
        "c": c,
        "j_max_from_cap_bound": K53 - q * q,
        "partitions_of_X_with_parts_le_3": len(parts),
        "E_min": min(Es), "E_max": max(Es),
        "claimed_E_interval": [24, 48],
        "interval_matches": (min(Es), max(Es)) == (24, 48),
        "max_lines_with_k_ge_2": nz,
        "claimed_max_lines_ge_2": 24,
        "lines_with_exactly_1_point": 400 - 24,
        "all_partitions_parts_le_3": all(max(p) <= 3 for p in parts),
    }
    print(f"\n  q=7 K=53: X=sum j_L={X} c={c} j<=3 partitions={len(parts)} "
          f"E in [{min(Es)},{max(Es)}] max#lines with j>=1={nz}")
    # identity check on random 53-sets (not blocking!)
    rng = random.Random(101)
    bad = 0
    for _ in range(5):
        pts = rng.sample(range(W.n), K53)
        m = 0
        for p in pts:
            m |= 1 << p
        sp = W.spread_through(rng.randrange(W.nlines))
        verify_spread(W, sp)
        if sum(k - 1 for k in spread_k(W, sp, m)) != K53 - 50:
            bad += 1
    R["A1"]["q7_K53"]["random_53_sets_spread_identity_failures_of_5"] = bad
    print(f"       random 53-sets: spread sum(k-1)=3 failures: {bad}/5 "
          f"(identity holds for NON-blocking sets too)")

    # ================================================================ A2
    print("\n=== A2: profile rigidity ===")
    a2 = {}
    # (i) abstract: partitions of 3 with parts <= 3
    p3 = partitions_of(3, 3)
    a2["q7_K53_partitions_of_3"] = [list(p) for p in p3]
    a2["q7_K53_k_shapes"] = sorted({tuple(sorted(j + 1 for j in p)) for p in p3})
    a2["q7_K53_k_shapes_claimed"] = [(4,), (3, 2), (2, 2, 2)]
    a2["q7_K53_shapes_match"] = sorted({tuple(sorted(j + 1 for j in p)) for p in p3}) \
        == [(2, 2, 2), (3, 2), (4,)]
    # (ii) the partition statement is just sum k_L = K: test with random 53-sets
    nz_parts = 0
    bad2 = 0
    for _ in range(10):
        pts = rng.sample(range(W.n), K53)
        m = 0
        for p in pts:
            m |= 1 << p
        sp = W.spread_through(rng.randrange(W.nlines))
        ks = spread_k(W, sp, m)
        if sum(ks) != K53:
            bad2 += 1
        j = [k - 1 for k in ks]
        if any(x < 0 for x in j):
            nz_parts += 1
    a2["random_53_sets_sum_k_ne_K"] = bad2
    a2["random_53_sets_with_negative_part(i.e._not_blocking)"] = nz_parts
    # (iii) the 55-set: c = 55 - 49 - 1 = 5, several spreads, all three classes
    xi, yi = W.collinear_pairs()[0]
    fam55 = dpc.all_sets(W, xi, yi)
    per_T = {}
    ok = True
    global_seen = set()
    for T in (1, 2, 3, 5, 9, 21, 42, 63):
        m55 = fam55[T]
        h55 = W.hist_of(m55)
        seen = []
        okT = True
        for trial in range(6):
            if trial == 0:
                sp = W.spread_through(W.line_of[(xi, yi)])
            elif trial < 3:
                sp = W.spread_through(rng.randrange(W.nlines))
            else:
                sp = W.any_spread(rng.randrange(W.nlines))
            verify_spread(W, sp)
            ks = spread_k(W, sp, m55)
            j = [k - 1 for k in ks]
            if sum(ks) != 55 or sum(j) != 5 or any(x < 0 for x in j) or max(j) > 5:
                okT = False
                ok = False
            seen.append(tuple(sorted(x for x in j if x)))
        global_seen.update(seen)
        per_T[str(T)] = {
            "line_histogram": {str(k): v for k, v in sorted(h55.items())},
            "E": W.E_of_hist(h55),
            "sum(k-1)_over_6_spreads_eq_5": okT,
            "observed_partitions": sorted({p for p in seen}),
        }
    a2["set55"] = {
        "K": 55, "c_equals_K_minus_q2_minus_1": 55 - 49 - 1,
        "task_prompt_said_7": 7,
        "spreads_tested_per_set": 6,
        "all_sum(k-1)_eq_5_parts_le_5_nonneg": ok,
        "observed_partitions_union": sorted(global_seen),
        "n_distinct_partitions_observed": len(global_seen),
        "per_T": per_T,
    }
    print(f"  partitions of 3 (parts<=3): {p3} -> k-shapes "
          f"{sorted({tuple(sorted(j+1 for j in p)) for p in p3})}")
    print(f"  random 53-sets: sum k != K failures {bad2}/10; "
          f"{nz_parts}/10 had a negative part (i.e. were not blocking)")
    print(f"  55-set: c={55-49-1} (NOT 7); 48 (set,spread) checks all give sum(j)=5, "
          f"parts<=5: {ok}; observed partitions {sorted(global_seen)}")
    for T, d in per_T.items():
        print(f"     T={T:>2} hist={d['line_histogram']} E={d['E']} "
              f"partitions={d['observed_partitions']}")
    R["A2"] = a2

    # ================================================================ A3
    print("\n=== A3: first-moment tautology ===")
    a3 = {}
    for q in (3, 5, 7):
        Wq = W3q(q)
        rngq = random.Random(3000 + q)
        checks = 0
        fails = 0
        # random NON-blocking sets of several sizes
        for trial in range(6):
            K = rngq.randrange(1, Wq.n)
            mask = 0
            for p in rngq.sample(range(Wq.n), K):
                mask |= 1 << p
            k = Wq.cap_bound_table(mask)
            c = K - q * q - 1
            for li in range(Wq.nlines):
                # lines meeting L (they are the lines through one of its points)
                neigh = set()
                for p in bits(Wq.lines[li]):
                    neigh.update(Wq.lines_at[p])
                neigh.discard(li)
                B = sum(k[l2] - 1 for l2 in neigh)
                if B != (q - 1) * (k[li] - 1) + c:
                    fails += 1
                checks += 1
            if Wq.is_blocking(mask):
                a3.setdefault(f"q{q}", {}).setdefault("accidentally_blocking", 0)
        a3[f"q{q}"] = {"sets": 6, "line_checks": checks, "failures": fails,
                       "max_abs_ok": fails == 0}
        print(f"  q={q}: {checks} (set,line) checks of B_L=(q-1)j_L+c on random "
              f"NON-blocking sets -> failures {fails}")
    # also on the blocking 55-set at q=7
    W7 = W3q(7)
    m55 = dpc.all_sets(W7, *W7.collinear_pairs()[0])[1]
    k = W7.cap_bound_table(m55)
    c = 55 - 49 - 1
    fails = 0
    for li in range(W7.nlines):
        neigh = set()
        for p in bits(W7.lines[li]):
            neigh.update(W7.lines_at[p])
        neigh.discard(li)
        if sum(k[l2] - 1 for l2 in neigh) != 6 * (k[li] - 1) + c:
            fails += 1
    a3["q7_55set"] = {"line_checks": W7.nlines, "failures": fails}
    print(f"  q=7 blocking 55-set: 400 checks -> failures {fails}")
    R["A3"] = a3
    R["timing_s"] = round(time.time() - t0, 1)
    with open("audit_A.json", "w", encoding="utf-8") as f:
        json.dump(R, f, indent=1)
    print("\n[written] audit_A.json  (%.1fs)" % (time.time() - t0))


if __name__ == "__main__":
    main()
