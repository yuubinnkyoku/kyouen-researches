"""verify_nc6_independent.py - K1432 independent verifier.

No code shared with nc6_closed_form.py:
- GF: digit-wise polynomial rings (GF(2)/(t^3+t+1), GF(3)/(t^2+1), prime fields).
- Conics: exhaustive enumeration of projective quadratic forms
  Q(x,y,z) = a x^2 + b y^2 + c z^2 + f yz + g zx + h xy (up to scalar,
  6-tuples of coefficients, (q^6-1)/(q-1) forms), nondegeneracy = the
  conic has exactly q+1 points (machine check, not a rank test).
  Conic = zero set; canonical form signature = sorted point tuple.
  This is a completely different route to N_0/N_1/N_2 than K1429's
  normal forms: pure brute force over all quadratic forms.
- AG(2,7) 6-cap total: independent DFS with forbidden-masks over the 49
  affine points, expected 460,992 (K1427 census) -> re-derives #AG6(7)
  and hence the whole composed formula at q=7 from scratch.
- PG(2,7) 6-arc total: independent DFS over 57 points, expected 1,094,856
  (K1430) -> checks Theorem 1 at q=7 directly.

Checks V1..V5, outputs out/verify_nc6_independent.json.
"""
import itertools
import json
import sys
from math import comb

sys.path.insert(0, ".")
from verify_stab_independent import GFx, make_pg, line_coeffs, on_line  # reuse the digit-wise GF class

CHECKS = []
def check(name, pass_, detail):
    CHECKS.append({"check": name, "pass": bool(pass_), "detail": detail})
    print(f"[{'PASS' if pass_ else 'FAIL'}] {name}: {json.dumps(detail, default=str)[:300]}")
    sys.stdout.flush()


def make_gf(q):
    if q == 4:
        return GFx(2, 2, [1, 1, 1])
    if q == 5:
        return GFx(5, 1, [0, 1])
    if q == 7:
        return GFx(7, 1, [0, 1])
    if q == 8:
        return GFx(2, 3, [1, 1, 0, 1])
    if q == 9:
        return GFx(3, 2, [1, 0, 1])
    raise ValueError


def evalq(g, a, b, c, f, h2, i2, x, y, z):
    v = g.mul(a, g.mul(x, x))
    v = g.add(v, g.mul(b, g.mul(y, y)))
    v = g.add(v, g.mul(c, g.mul(z, z)))
    v = g.add(v, g.mul(f, g.mul(y, z)))
    v = g.add(v, g.mul(h2, g.mul(z, x)))
    v = g.add(v, g.mul(i2, g.mul(x, y)))
    return v


def conic_census_and_type(gf, pts):
    """Brute-force all projective quadratic forms via coefficient hashing:
    for each (a,b,c,f,g) 5-tuple, a point p is a zero of
    Q = a xx + b yy + c zz + f yz + g zx + h xy  for exactly one value of h
    (if xy != 0) or for all/no h (if xy == 0). Dedup by point-set signature.
    Returns (N_counts_by_n_inf, total_conics, conic_type_6cap_sum).
    Completely different route from the closed forms: pure brute force.
    """
    g = gf
    mono = []
    for (x, y, z) in pts:
        mono.append((g.mul(x, x), g.mul(y, y), g.mul(z, z),
                     g.mul(y, z), g.mul(z, x), g.mul(x, y)))
    NEG = [g.neg(v) for v in range(g.q)]
    seen = {}
    for a in range(g.q):
        for b in range(g.q):
            for c in range(g.q):
                for f in range(g.q):
                    for h5 in range(g.q):
                        if (a, b, c, f, h5) == (0, 0, 0, 0, 0):
                            continue
                        # per-point: w = a xx + b yy + c zz + f yz + g zx,
                        # needed h = -w / xy (if xy != 0)
                        need = {}
                        base = []
                        zero0 = []
                        for i, (xx, yy, zz, yz, zx, xy) in enumerate(mono):
                            w = g.mul(a, xx)
                            w = g.add(w, g.mul(b, yy))
                            w = g.add(w, g.mul(c, zz))
                            w = g.add(w, g.mul(f, yz))
                            w = g.add(w, g.mul(h5, zx))
                            if xy == 0:
                                if w == 0:
                                    base.append(i)
                            else:
                                hv = g.mul(NEG[w], g.inv(xy))
                                if hv:
                                    need.setdefault(hv, []).append(i)
                                else:
                                    zero0.append(i)  # zero only when h6 == 0
                        nb = len(base)
                        n0 = len(zero0)
                        for h6 in range(g.q):
                            extra = need.get(h6, [])
                            if h6 == 0:
                                extra = extra + zero0
                            if nb + len(extra) != g.q + 1:
                                continue
                            zset = [pts[i] for i in base] + [pts[i] for i in extra]
                            if len(zset) < 3:
                                continue
                            u, v, w = line_coeffs(g, zset[0], zset[1])
                            if on_line(g, u, v, w, zset[2]):
                                continue  # double line (singular)
                            sig = frozenset(zset)
                            if sig in seen:
                                continue
                            n_inf = sum(1 for (x, y, z) in zset if z == 0)
                            seen[sig] = (n_inf, g.q + 1 - n_inf)

    counts = {0: 0, 1: 0, 2: 0}
    ct = 0
    for (n_inf, k) in seen.values():
        counts[n_inf] += 1
        ct += comb(k, 6)
    return counts, len(seen), ct


def affine_points(gf):
    return [(x, y, 1) for x in range(gf.q) for y in range(gf.q)]


def ag_dfs_count(q, k_target):
    """Count k-caps of AG(2,q) by DFS with forbidden masks. q=7 only."""
    gf = GFx(q, 1, [0, 1])
    pts = affine_points(gf)
    n = len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    # affine lines: all (slope, intercept) + vertical
    lines = []
    for m in range(q):
        for bb in range(q):
            lines.append(frozenset(idx[(x, (m * x + bb) % q, 1)] for x in range(q)))
    for x0 in range(q):
        lines.append(frozenset(idx[(x0, y, 1)] for y in range(q)))
    linemask = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            for L in lines:
                if i in L and j in L:
                    m = 0
                    for p in L:
                        m |= 1 << p
                    linemask[i][j] = m
    count = 0
    def rec(chosen, start, forbidden):
        nonlocal count
        if len(chosen) == k_target:
            count += 1
            return
        # candidates
        for p in range(start, n):
            bit = 1 << p
            if forbidden & bit:
                continue
            nf = forbidden
            for r in chosen:
                nf |= linemask[p][r]
            chosen.append(p)
            rec(chosen, p + 1, nf)
            chosen.pop()
    rec([], 0, 0)
    return count


def pg_dfs_count_6arcs(q):
    """Count 6-arcs of PG(2,q) by DFS with forbidden masks. q=7 only."""
    gf = GFx(q, 1, [0, 1])
    pts = make_pg(gf)
    n = len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    linemask = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            u, v, w = line_coeffs(gf, pts[i], pts[j])
            m = 0
            for t, p in enumerate(pts):
                if on_line(gf, u, v, w, p):
                    m |= 1 << t
            linemask[i][j] = linemask[j][i] = m
    count = 0
    def rec(chosen, start, forbidden):
        nonlocal count
        if len(chosen) == 6:
            count += 1
            return
        for p in range(start, n):
            bit = 1 << p
            if forbidden & bit:
                continue
            nf = forbidden
            for r in chosen:
                nf |= linemask[p][r]
            chosen.append(p)
            rec(chosen, p + 1, nf)
            chosen.pop()
    rec([], 0, 0)
    return count


def main():
    results = {}
    for q in (4, 5, 7, 8, 9):
        gf = make_gf(q)
        pts = make_pg(gf)
        counts, n_conics, ct = conic_census_and_type(gf, pts)
        results[q] = {"N": [counts[0], counts[1], counts[2]], "n_conics": n_conics,
                      "conic_type_direct": ct}
    # expected: N = q^3(q-1)^2/2, q^2(q^2-1), q^3(q^2-1)/2
    exp_n = {q: [q**3 * (q-1)**2 // 2, q*q*(q*q-1), q**3*(q*q-1)//2] for q in results}
    exp_ct = {4: 0, 5: 1000, 7: 197568, 8: 1279488, 9: 6259680}
    ok = all(results[q]["N"] == exp_n[q] for q in results) and \
        all(results[q]["conic_type_direct"] == exp_ct[q] for q in results)
    check("V1_conic_bruteforce_Ni_and_conic_type", ok,
          {q: {"N": results[q]["N"], "expected": exp_n[q],
               "conic_type": results[q]["conic_type_direct"]} for q in results})

    ag7 = ag_dfs_count(7, 6)
    check("V2_ag7_six_caps_dfs", ag7 == 460992, {"count": ag7, "expected": 460992,
                                                 "note": "independent DFS re-derives #AG6(7); with Lemma C ratio gives PG6=1094856 vs K1430"})
    # Lemma C consistency: AG6 * (q^2+q+1)/(q^2-5q+10) must equal the published PG value
    pg6_from_lemmaC = ag7 * (49 + 7 + 1) // (49 - 35 + 10)
    check("V3_lemmaC_q7_consistency", pg6_from_lemmaC == 1094856,
          {"pg6_from_AG7_and_LemmaC": pg6_from_lemmaC, "published_K1430": 1094856})
    pg7 = pg_dfs_count_6arcs(7)
    check("V4_pg7_six_arcs_dfs", pg7 == 1094856, {"count": pg7, "expected": 1094856,
                                                  "note": "independent PG(2,7) DFS directly re-derives K1430 Theorem 1 at q=7"})
    # q=7 NC_6 from scratch: ag7 - conic_type(q=7) computed by brute force
    ct7 = results[7]["conic_type_direct"]
    check("V5_nc6_q7_from_scratch", ag7 - ct7 == 263424,
          {"ag7": ag7, "conic_type7": ct7, "nc6_7": ag7 - ct7, "expected": 263424})

    out = {"all_pass": all(c["pass"] for c in CHECKS), "total": len(CHECKS),
           "failed": sum(1 for c in CHECKS if not c["pass"]), "checks": CHECKS,
           "conic_censuses": {str(q): v for q, v in results.items()},
           "ag7_six_caps": ag7, "pg7_six_arcs": pg7, "conic_type7": ct7,
           "nc6_7": ag7 - ct7}
    with open("out/verify_nc6_independent.json", "w") as f:
        json.dump(out, f, indent=1)
    print("ALL_PASS:", out["all_pass"])


if __name__ == "__main__":
    main()
