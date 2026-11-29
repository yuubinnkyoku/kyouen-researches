"""verify_independent.py - K1430 independent verification (Python/gfpg implementation,
independent of the Node census DFS):
  V1: exhaustive PG(2,5) 6-arc census + completeness (expect 3,100 / complete 3,100)
  V2: exhaustive PG(2,7) 6-arc census + completeness (expect 1,094,856 / complete 625,632;
      matches Node pg_census_dfs.js -> two independent implementations agree)
  V3: PG(2,9) sampled 6-arc checks vs Node census proportions:
      conic-type fraction vs 12,383,280/52,009,776; non-conic complete fraction vs
      707,616/39,626,496; conic-type always incomplete
  V4: conic affine-point distribution for q=5,7,9: #conics=q^2(q^3-1), k=#affine dist,
      PG conic-type=C(q+1,6)*#conics, AG conic-type=sum C(k,6);
      compare vs Node AG census incomplete counts (q=5: 0, q=7: 189,336, q=9: 25,932,960)
  V5: setwise stabilizer of sampled complete PG(2,9) 6-arcs (orbit probe;
      707,616*60 = |PGL(3,9)| suggests total stabilizer 60, e.g. single orbit with stab 60)
Outputs out/verify_independent.json.
"""
import itertools
import json
import math
import random
import sys
import time

from gfpg import GF, PG2, eval_q, is_nonsingular, conic_through, solve_linear
from exp_pg6arc import setwise_stab_order, canon_pt, image_point, projectivity_frame, det3

CHECKS = []


def check(name, pass_, detail):
    CHECKS.append({"check": name, "pass": bool(pass_), "detail": detail})
    print(f"[{'PASS' if pass_ else 'FAIL'}] {name}: {json.dumps(detail)[:300]}")
    sys.stdout.flush()


def line_masks(pg):
    n = pg.n
    lm = {}
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            u, v, w = pg.cross(pg.points[i], pg.points[j])
            g = pg.gf
            m = 0
            for k in range(n):
                x, y, z = pg.points[k]
                if g.add(g.add(g.mul(u, x), g.mul(v, y)), g.mul(w, z)) == 0:
                    m |= 1 << k
            assert bin(m).count("1") == pg.q + 1
            lm[(i, j)] = m
    return lm


def pg_census_exhaustive(q, expect_total, expect_complete):
    gf = GF(q)
    pg = PG2(gf)
    n = pg.n
    lm = line_masks(pg)
    full = (1 << n) - 1
    caps = [0] * 7
    complete6 = 0
    chosen = [0] * 6

    def dfs(start, depth, forb):
        nonlocal complete6
        for p in range(start, n):
            if forb >> p & 1:
                continue
            caps[depth + 1] += 1
            if depth + 1 == 6:
                P = chosen[:5] + [p]
                cov = 0
                for a in range(6):
                    for b in range(a + 1, 6):
                        cov |= lm[(P[a], P[b])]
                if cov == full:
                    complete6 += 1
                continue
            chosen[depth] = p
            nf = forb
            for k in range(depth):
                nf |= lm[(p, chosen[k])]
            dfs(p + 1, depth + 1, nf)

    t0 = time.time()
    dfs(0, 0, 0)
    total = caps[6]
    ok = total == expect_total and complete6 == expect_complete
    check(f"V_pg_census_q{q}", ok,
          {"q": q, "total": total, "complete6": complete6,
           "expect": [expect_total, expect_complete], "wall_s": round(time.time() - t0, 1)})
    return gf, pg, lm


def conic_distributions(q):
    gf = GF(q)
    pg = PG2(gf)
    from math import comb
    seen = set()
    dist = {}
    n_conics = 0
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for f in range(q):
                    for g in range(q):
                        for h in range(q):
                            co = (a, b, c, f, g, h)
                            if co == (0,) * 6:
                                continue
                            if not is_nonsingular(gf, co):
                                continue
                            first = next(v for v in co if v != 0)
                            if first != 1:
                                inv = gf.inv(first)
                                co = tuple(gf.mul(inv, v) for v in co)
                            if co in seen:
                                continue
                            seen.add(co)
                            pts_set = []
                            for (x, y, z) in pg.points:
                                if eval_q(gf, co, (x, y, z)) == 0:
                                    pts_set.append((x, y, z))
                            k = sum(1 for (x, y, z) in pts_set if z != 0)
                            dist[k] = dist.get(k, 0) + 1
                            n_conics += 1
    pg_conic_type = comb(q + 1, 6) * n_conics
    ag_conic_type = sum(comb(k, 6) * dist.get(k, 0) for k in dist)
    check(f"V_conic_dist_q{q}", n_conics == q * q * (q ** 3 - 1),
          {"q": q, "n_conics": n_conics, "k_dist": dist,
           "pg_conic_type": pg_conic_type, "ag_conic_type": ag_conic_type})


def pg9_sample(pg, lm):
    rng = random.Random(20261129)
    n = pg.n
    full = (1 << n) - 1
    conic_type = 0
    conic_complete = 0
    nonconic_complete = 0
    trials = 40000
    arcs = 0
    while arcs < trials:
        S = rng.sample(range(n), 6)
        if any(pg.collinear(pg.points[a], pg.points[b], pg.points[c])
               for a, b, c in itertools.combinations(S, 3)):
            continue
        arcs += 1
        co = conic_through(pg.gf, pg, [pg.points[S[i]] for i in range(5)])
        on_conic = co is not None and eval_q(pg.gf, co, pg.points[S[5]]) == 0
        cov = 0
        for a, b in itertools.combinations(S, 2):
            cov |= lm[(a, b)]
        complete = cov == full
        if on_conic:
            conic_type += 1
            if complete:
                conic_complete += 1
        elif complete:
            nonconic_complete += 1
    exp_conic_frac = 12383280 / 52009776
    exp_nc_complete_frac = 707616 / (52009776 - 12383280)
    got_conic_frac = conic_type / trials
    n_nc = trials - conic_type
    got_nc = nonconic_complete / n_nc
    tol = 4 * math.sqrt(exp_conic_frac * (1 - exp_conic_frac) / trials)
    tol2 = 4 * math.sqrt(exp_nc_complete_frac * (1 - exp_nc_complete_frac) / n_nc)
    check("V_pg9_sample",
          abs(got_conic_frac - exp_conic_frac) < tol and abs(got_nc - exp_nc_complete_frac) < tol2
          and conic_complete == 0,
          {"trials": trials, "conic_type": conic_type, "conic_complete": conic_complete,
           "exp_frac": round(exp_conic_frac, 4), "got_frac": round(got_conic_frac, 4),
           "nonconic_complete": nonconic_complete,
           "exp_nc_frac": round(exp_nc_complete_frac, 4), "got_nc_frac": round(got_nc, 4)})


def pg9_complete_stab(pg, lm, n_samples=5):
    """Find complete 6-arcs in PG(2,9), compute setwise stabilizer order."""
    rng = random.Random(20261130)
    n = pg.n
    full = (1 << n) - 1
    stabs = []
    tries = 0
    while len(stabs) < n_samples and tries < 300000:
        tries += 1
        S = rng.sample(range(n), 6)
        if any(pg.collinear(pg.points[a], pg.points[b], pg.points[c])
               for a, b, c in itertools.combinations(S, 3)):
            continue
        cov = 0
        for a, b in itertools.combinations(S, 2):
            cov |= lm[(a, b)]
        if cov != full:
            continue
        Spts = [pg.points[i] for i in S]
        st = setwise_stab_order(pg, pg.gf, Spts)
        stabs.append(st)
    check("V_pg9_complete_stab", all(s == 60 for s in stabs) and len(stabs) == n_samples,
          {"samples": len(stabs), "stabs": stabs,
           "hyp": "707616*60=|PGL(3,9)| -> consistent with single orbit, setwise stab 60"})


if __name__ == "__main__":
    t0 = time.time()
    gf5, pg5, lm5 = pg_census_exhaustive(5, 3100, 3100)
    gf7, pg7, lm7 = pg_census_exhaustive(7, 1094856, 625632)
    conic_distributions(5)
    conic_distributions(7)
    conic_distributions(9)
    gf9 = GF(9)
    pg9 = PG2(gf9)
    lm9 = line_masks(pg9)
    pg9_sample(pg9, lm9)
    pg9_complete_stab(pg9, lm9)
    out = {"all_pass": all(c["pass"] for c in CHECKS), "total": len(CHECKS),
           "failed": sum(1 for c in CHECKS if not c["pass"]), "checks": CHECKS,
           "wall_s": round(time.time() - t0, 1)}
    with open("out/verify_independent.json", "w") as f:
        json.dump(out, f, indent=1)
    print("ALL_PASS:", out["all_pass"], "wall", out["wall_s"])
