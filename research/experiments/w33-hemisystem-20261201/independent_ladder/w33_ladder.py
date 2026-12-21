"""The complete K ladder of W(3,3) = GQ(3,3):   K(s) = max |S| with |S cap L| <= s
for every line L, for s = 0,1,2,3,4, together with the counting ceiling 10*s.

Nothing is assumed from other experiment directories: the board, the searches and every
witness are recomputed here.  Run ``python w33_ladder.py`` (writes result.json).

Counting identity used throughout:  sum over lines of |S cap L| = 4*|S|  (each point
lies on 4 lines).  Since each line contributes at most s,  |S| <= 40*s/4 = 10*s, and
equality holds iff *every* line meets S in exactly s points.
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

import sympy

import w33_board as bd
import w33_search as sr

HERE = Path(__file__).resolve().parent
OUT = HERE / "result.json"
T0 = time.perf_counter()
LOG = []


def log(msg):
    line = f"[{time.perf_counter() - T0:7.2f}s] {msg}"
    LOG.append(line)
    print(line, flush=True)


def sha(masks):
    """Stable digest of an explicit list of point sets."""
    h = hashlib.sha256()
    for m in sorted(masks):
        h.update(m.to_bytes(5, "big"))
    return h.hexdigest()


def find_clique(adj, size, n=bd.N):
    """One explicit clique of the requested size (or None)."""
    full = (1 << n) - 1

    def rec(mask, cand):
        if mask.bit_count() == size:
            return mask
        if mask.bit_count() + cand.bit_count() < size:
            return None
        c = cand
        while c:
            b = c & -c
            c ^= b
            v = b.bit_length() - 1
            got = rec(mask | b, cand & adj[v])
            if got is not None:
                return got
            cand &= ~b
        return None

    return rec(0, full)


def main():
    board = bd.build()
    line_pts = board["line_pts"]
    line_mask = board["line_mask"]
    lines_of_point = board["lines_of_point"]
    perp_point = board["perp_point"]
    n, k, ls = bd.N, bd.K, bd.LS
    full = (1 << n) - 1
    log(f"board built and verified: {n} points, {k} lines, {ls} points/line")

    result = {
        "experiment": "w33-hemisystem-20261201/independent_ladder",
        "board": {
            "points": n,
            "lines": k,
            "points_per_line": ls,
            "lines_per_point": 4,
            "model": "W(3,3)=GQ(3,3): 1-spaces of F_3^4 with "
                     "B(x,y)=x0y1-x1y0+x2y3-x3y2, lines = totally isotropic 2-spaces",
            "verified": [
                "40 points, 40 lines, 4 points per line, 4 lines per point",
                "two points lie on at most one common line; collinear iff B(p,q)=0",
                "collinearity graph is srg(40,12,2,4): 12-regular, lambda=2, mu=4",
                "its complement (non-collinearity graph) is 27-regular",
                "perp(point) is a 13-point plane; the polarity is an involution on lines",
            ],
        },
    }

    # ------------------------------------------------------------------ s = 0
    # |S cap L| = 0 on every line forces S = empty, since the lines cover all points.
    result_s0 = {
        "K": 0,
        "ceiling": 0,
        "attained": True,
        "count_attaining": 1,
        "count_exact_s": 1,
        "witness": {
            "size": 0,
            "points": [],
            "line_histogram": dict(bd.line_intersection_profile(0, line_mask)),
            "check": "the empty set is the only set with |S cap L| = 0 on every line",
        },
        "ceiling_defect": 0,
        "reason": "s = 0 admits only the empty set",
    }
    log("s=0: K(0)=0, ceiling 0, attained by the empty set")

    # ------------------------------------------------------------------ s = 1
    # |S cap L| <= 1  <=>  S is a partial ovoid  <=>  S is a clique of the
    # non-collinearity graph (p,q are non-collinear iff B(p,q) != 0).
    pts = board["pts"]
    adj = [0] * n
    for p in range(n):
        m = 0
        for q in range(n):
            if q != p and bd.bilin(pts[p], pts[q]) != 0:
                m |= 1 << q
        adj[p] = m
    assert all(m.bit_count() == 27 for m in adj), "non-collinearity graph must be 27-regular"
    omega1, cnt1 = sr.max_clique_count(adj, n)
    log(f"s=1: maximum clique of the non-collinearity graph = {omega1}; "
        f"number of them = {cnt1}")

    # spectrum of partial ovoids by size (only ~40k of them)
    by_size = {}
    stack = [(0, full)]
    while stack:
        mask, cand = stack.pop()
        sz = mask.bit_count()
        by_size[sz] = by_size.get(sz, 0) + 1
        c = cand
        while c:
            b = c & -c
            c ^= b
            v = b.bit_length() - 1
            stack.append((mask | b, cand & adj[v]))
            cand &= ~b
    log(f"s=1: partial ovoids by size {dict(sorted(by_size.items()))}; "
        f"total {sum(by_size.values())}")
    assert by_size.get(omega1, 0) == cnt1
    ovoid10 = sr.enumerate_exact_t(1, line_pts, lines_of_point)
    log(f"s=1: sets meeting every line in exactly 1 point (size-10 ovoids) = {len(ovoid10)}")

    w1 = find_clique(adj, omega1)
    assert w1 is not None and all((w1 & lm).bit_count() <= 1 for lm in line_mask)
    result_s1 = {
        "K": omega1,
        "ceiling": 10,
        "attained": False,
        "count_attaining": cnt1,
        "count_exact_s": len(ovoid10),
        "witness": {
            "size": w1.bit_count(),
            "points": bd.mask_to_list(w1),
            "line_histogram": dict(bd.line_intersection_profile(w1, line_mask)),
            "check": "a clique of the non-collinearity graph, so no line carries 2 of its points",
        },
        "ceiling_defect": 10 - omega1,
        "spectrum_by_size": {str(sz): by_size[sz] for sz in sorted(by_size)},
        "reason": "ceiling 10 would force every line to meet S in exactly 1 point, i.e. a "
                  "size-10 ovoid (10 pairwise non-collinear points); the exhaustive clique "
                  "search gives maximum 7, and the ovoid search returns nothing",
    }
    log(f"s=1: K(1)={omega1}, count={cnt1}, witness={bd.mask_to_list(w1)}")

    # ------------------------------------------------------------------ s = 2
    # |S cap L| <= 2  <=>  no 3 collinear points  <=>  a cap of the GQ.
    # Ceiling 20 is attained iff every line carries exactly 2 points of S: a hemisystem.
    t0 = time.perf_counter()
    hemi_masks = sorted(sr.enumerate_exact_t(2, line_pts, lines_of_point))
    log(f"s=2: sets meeting every line in exactly 2 points (hemisystems) = {len(hemi_masks)} "
        f"({time.perf_counter() - t0:.2f}s)")

    # Independent cross-check by linear algebra: for a hemisystem S the vector
    # y = 2*1_S - 1 in {+-1}^40 satisfies (A + 4I) y = 0, A = collinearity adjacency.
    A = [[0] * n for _ in range(n)]
    for p, ls_ in enumerate(lines_of_point):
        for li in ls_:
            for q in line_pts[li]:
                if q != p:
                    A[p][q] = 1
    assert all(sum(A[p]) == 12 for p in range(n))
    assert all(A[p][q] == A[q][p] for p in range(n) for q in range(n))
    M = sympy.Matrix([[A[p][q] + (4 if p == q else 0) for q in range(n)] for p in range(n)])
    R, pivots = M.rref()
    pivots = list(pivots)
    free = [c for c in range(n) if c not in pivots]
    rank = len(pivots)
    log(f"s=2: rank(A+4I) = {rank}, nullity = {len(free)}")

    dens, nums = [], []
    for r in range(rank):
        row = [R[r, f] for f in free]
        den = int(sympy.ilcm(*[sympy.denom(x) for x in row]))
        dens.append(den)
        nums.append([int(sympy.Rational(x * den)) for x in row])

    nfree = len(free)
    total_patterns = 1 << nfree
    found = set()
    ksize = 0
    for pat in range(total_patterns):
        y = [0] * n
        for i, f in enumerate(free):
            y[f] = 1 if (pat >> i) & 1 else -1
        good = True
        for r, c in enumerate(pivots):
            num = -sum(nums[r][i] * y[f] for i, f in enumerate(free))
            den = dens[r]
            if num % den:
                good = False
                break
            val = num // den
            if val not in (1, -1):
                good = False
                break
            y[c] = val
        if not good:
            continue
        ksize += 1
        # exact recheck of (A + 4I) y = 0
        for p in range(n):
            if sum(A[p][q] * y[q] for q in range(n)) + 4 * y[p] != 0:
                good = False
                break
        assert good, "reconstruction must satisfy the eigenvector equation"
        mask = 0
        for p in range(n):
            if y[p] == 1:
                mask |= 1 << p
        if mask.bit_count() == 20 and all((mask & lm).bit_count() == 2 for lm in line_mask):
            found.add(mask)
    log(f"s=2: {ksize} +-1 vectors of ker(A+4I) among {total_patterns} sign patterns; "
        f"{len(found)} of them are hemisystems")
    assert found == set(hemi_masks), (len(found), len(hemi_masks))
    log("s=2: eigenspace route and exact-cover route give the same hemisystem set")
    # complements of hemisystems are hemisystems, so the 432 sets form complementary pairs
    assert all((full ^ m) in set(hemi_masks) for m in hemi_masks)
    assert len({min(m, full ^ m) for m in hemi_masks}) * 2 == len(hemi_masks)
    log(f"s=2: the {len(hemi_masks)} hemisystems form {len(hemi_masks)//2} complementary pairs")

    w2 = hemi_masks[0]
    result_s2 = {
        "K": 20,
        "ceiling": 20,
        "attained": True,
        "count_attaining": len(hemi_masks),
        "count_exact_s": len(hemi_masks),
        "witness": {
            "size": w2.bit_count(),
            "points": bd.mask_to_list(w2),
            "line_histogram": dict(bd.line_intersection_profile(w2, line_mask)),
            "check": "each of the 40 lines meets this 20-set in exactly 2 points",
        },
        "ceiling_defect": 0,
        "reason": "the ceiling 20 is attained: hemisystems of W(3,3) exist",
        "hemisystem_complementary_pairs": len(hemi_masks) // 2,
        "all_hemisystems_sha256": sha(hemi_masks),
        "eigenspace_cross_check": {
            "matrix": "A + 4I with A the adjacency of the collinearity graph srg(40,12,2,4)",
            "rank": rank,
            "nullity": nfree,
            "sign_patterns_tested": total_patterns,
            "plus_minus_one_vectors": ksize,
            "hemisystems_recovered": len(found),
        },
    }
    log(f"s=2: K(2)=20 attained by {len(hemi_masks)} hemisystems; witness={bd.mask_to_list(w2)}")

    # ------------------------------------------------------------------ s = 3
    # K(3) = 40 - tau, tau = minimum blocking set: complementation is a bijection between
    # "{|S cap L| <= 3 for all L}" and "T meets every line".
    t0 = time.perf_counter()
    proj_lines = board["proj_lines"]
    perp_2space = board["perp_2space"]
    family = set()
    n_planes = 0
    for P in range(n):
        perpP = set(perp_point[P])
        inside = [U for U in proj_lines if P not in U and set(U) <= perpP]
        n_planes += 1
        assert len(inside) == 9, (P, len(inside))     # projective lines of perp(P) not through P
        for U in inside:
            perpU = set(perp_2space[U])
            C = (perpP - set(U) - {P}) | (perpU - {P})
            family.add(frozenset(C))
    blockers = sorted(bd.set_mask(sorted(C)) for C in family)
    log(f"s=3: blocking family C(P,U) regenerated: {len(blockers)} distinct sets "
        f"({time.perf_counter() - t0:.2f}s)")
    assert len(blockers) == 360
    assert all(b.bit_count() == 11 for b in blockers)
    assert all(all(b & lm for lm in line_mask) for b in blockers), "each set must block"
    comps = sorted(full ^ b for b in blockers)
    assert all(c.bit_count() == 29 for c in comps)
    assert all(all((c & lm).bit_count() <= 3 for lm in line_mask) for c in comps)
    log("s=3: all 360 are size-11 blocking sets and all complements are size-29 sets "
        "with at most 3 points per line")

    # tau >= 11: a blocking set T has 4|T| incidences covering 40 lines, so |T| >= 10;
    # |T| = 10 would meet every line exactly once, i.e. be a size-10 ovoid -- none exist.
    assert len(ovoid10) == 0
    log("s=3: |T| = 10 would meet every line exactly once; no such set exists, so tau >= 11")
    t30 = sr.enumerate_exact_t(3, line_pts, lines_of_point)
    log(f"s=3: sets meeting every line in exactly 3 points (size 30) = {len(t30)}")

    covers, nodes, capped = sr.enumerate_covers(11, line_pts, lines_of_point, node_cap=6_000_000)
    log(f"s=3: exhaustive minimum-blocking-set search: {len(covers)} sets, {nodes} nodes, "
        f"capped={capped}")
    if not capped:
        assert set(blockers) == covers, (len(blockers), len(covers))
        log("s=3: the regenerated family is exactly the complete set of minimum blocking sets")

    w3 = comps[0]
    result_s3 = {
        "K": 29,
        "ceiling": 30,
        "attained": False,
        "count_attaining": len(blockers),
        "count_exact_s": len(t30),
        "witness": {
            "size": w3.bit_count(),
            "points": bd.mask_to_list(w3),
            "line_histogram": dict(bd.line_intersection_profile(w3, line_mask)),
            "check": "complement of the minimum blocking set "
                     + str(bd.mask_to_list(blockers[0]))
                     + ", so every line keeps at most 3 points",
        },
        "ceiling_defect": 1,
        "reason": "ceiling 30 forces exactly 3 points of S on every line, so the complement "
                  "would be a 10-point blocking set, i.e. an ovoid of size 10; the maximum "
                  "partial ovoid is 7, so this is impossible. K(3) = 40 - tau with tau = 11, "
                  "attained by the 360 complements of the minimum blocking sets",
        "tau": 11,
        "blocking_family_size": len(blockers),
        "blocking_family_complete_by_exhaustive_search": (not capped),
        "min_blocking_search_nodes": nodes,
        "all_maximum_sets_sha256": sha(comps),
        "all_minimum_blocking_sets_sha256": sha(blockers),
    }
    log(f"s=3: K(3)=29 via tau=11; count={len(blockers)}; witness={bd.mask_to_list(w3)}")

    # ------------------------------------------------------------------ s = 4
    assert bd.max_line_intersection(full, line_mask) == ls
    result_s4 = {
        "K": 40,
        "ceiling": 40,
        "attained": True,
        "count_attaining": 1,
        "count_exact_s": 1,
        "witness": {
            "size": 40,
            "points": bd.mask_to_list(full),
            "line_histogram": dict(bd.line_intersection_profile(full, line_mask)),
            "check": "the whole point set meets every line in all 4 of its points",
        },
        "ceiling_defect": 0,
        "reason": "s = 4 is vacuous: every subset of the 40 points is admissible",
    }
    log("s=4: K(4)=40, attained by the whole point set")

    # ------------------------------------------------------------------ assemble
    ladder = {0: result_s0, 1: result_s1, 2: result_s2, 3: result_s3, 4: result_s4}
    ceilings = {s: 10 * s for s in range(5)}
    result["s_values"] = [0, 1, 2, 3, 4]
    result["ceilings"] = {str(s): ceilings[s] for s in range(5)}
    result["K"] = {str(s): ladder[s]["K"] for s in range(5)}
    result["attained"] = {str(s): ladder[s]["attained"] for s in range(5)}
    result["count_attaining"] = {str(s): ladder[s]["count_attaining"] for s in range(5)}
    result["count_exact_s"] = {str(s): ladder[s]["count_exact_s"] for s in range(5)}
    result["ceiling_defect"] = {str(s): ladder[s]["ceiling_defect"] for s in range(5)}
    result["witness"] = {str(s): ladder[s]["witness"] for s in range(5)}
    result["details"] = {str(s): {kk: vv for kk, vv in ladder[s].items() if kk != "witness"}
                         for s in range(5)}
    result["counting_ceiling"] = {
        "formula": "floor(40*s/4) = 10*s",
        "identity": "sum over the 40 lines of |S cap L| = 4*|S| (each point lies on 4 lines)",
        "equality_case": "|S| = 10*s iff every line meets S in exactly s points",
        "values": {str(s): ceilings[s] for s in range(5)},
    }
    result["notes"] = {
        "ceiling_attainment_criterion":
            "Because sum_L |S cap L| = 4|S| and each term is at most s, |S| <= 10s, with "
            "equality exactly when every line meets S in exactly s points. Hence the ceiling "
            "10s is attained iff a set with constant line intersection s exists.",
        "s1_gap":
            "The ceiling 10 would be a size-10 ovoid (exactly one point on every line). The "
            "exhaustive clique computation (and the ovoid search) show the maximum partial "
            "ovoid has 7 points, so no size-10 ovoid exists: K(1) = 7, three short of 10.",
        "s3_gap":
            "The ceiling 30 would be a 30-set with exactly 3 points on every line; its "
            "complement would then be a 10-set with exactly one point on every line, i.e. an "
            "ovoid of size 10, which does not exist. Because |S cap L| <= 3 for all L is the "
            "same as the complement meeting every line, K(3) = 40 - tau where tau is the "
            "minimum blocking-set size; tau >= 11 (counting plus the non-existence of a "
            "size-10 ovoid) and tau = 11 by the explicit family C(P,U), so K(3) = 29.",
        "s2_no_gap":
            "For s = 2 the ceiling 20 *is* attained: hemisystems of W(3,3) exist. They were "
            "enumerated twice by independent methods (exact cover search, and the +-1 vectors "
            "of the -4 eigenspace of the collinearity graph), with identical results.",
        "ladder_shape": "K = [0, 7, 20, 29, 40] against ceilings [0, 10, 20, 30, 40].",
        "independence":
            "Board, searches, witnesses and counts were recomputed from scratch here; the "
            "agreement of 7, 11 and 29 with the earlier ovoid and blocking experiments is a "
            "cross-check, not an input.",
    }
    result["runtime_seconds"] = round(time.perf_counter() - T0, 2)
    result["log"] = LOG
    OUT.write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
    log(f"wrote {OUT}")

    print()
    print(" s | ceiling 10s | K(s) | attained | count_attaining | count_exact_s")
    print("---+-------------+------+----------+------------------+---------------")
    for s in range(5):
        print(f" {s} |      {ceilings[s]:6d} | {ladder[s]['K']:4d} | "
              f"{str(ladder[s]['attained']):8s} | {ladder[s]['count_attaining']:16d} | "
              f"{ladder[s]['count_exact_s']:13d}")


if __name__ == "__main__":
    main()
