"""Independent third-party xcheck for K2205 (parabola RSA) and K2206 (Eisenstein RSA).

Geometry: 5th implementation — exact cross-ratio in Q(sqrt(3)) complex arithmetic.
  4 distinct points are cocircular-or-collinear iff the cross ratio
  CR = (z1-z3)(z2-z4)/((z1-z4)(z2-z3)) is real, i.e. Im(P * conj(Q)) == 0
  with P=(z1-z3)(z2-z4), Q=(z1-z4)(z2-z3) (|Q|^2 > 0 for distinct points).
  This shares no code path with: parabola primary (sum==0), parabola
  independent (4x4 integer det), Eisenstein primary (integer det),
  Eisenstein independent (Q(sqrt(3)) circumcenter).

RSA process: from-scratch safety predicates (no incremental blocked set),
same rng consumption pattern and same candidate ordering as the published
scripts, so per-trial size arrays must match element-wise.

Usage: python3 xcheck_indep.py <stage>
  stage 1: geometry checks (parabola + Eisenstein)
  stage 2: parabola RSA trajectory compare
  stage 3: Eisenstein RSA trajectory compare
"""

import json
import random
import statistics
import sys
from fractions import Fraction
from itertools import combinations

# ---------------- Q(sqrt(3)) field: (p, q) = p + q*sqrt(3) ----------------

def q3(p, q=0):
    return (Fraction(p), Fraction(q))

def fadd(u, v):
    return (u[0] + v[0], u[1] + v[1])

def fsub(u, v):
    return (u[0] - v[0], u[1] - v[1])

def fmul(u, v):
    return (u[0] * v[0] + 3 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])

def fis_zero(u):
    return u[0] == 0 and u[1] == 0

# complex z = (x, y), x and y in Q(sqrt(3)); z = x + i*y

def zsub(z1, z2):
    return (fsub(z1[0], z2[0]), fsub(z1[1], z2[1]))

def zmul(z1, z2):
    # (x1 + i y1)(x2 + i y2) = (x1x2 - y1y2) + i (x1y2 + x2y1)
    re = fsub(fmul(z1[0], z2[0]), fmul(z1[1], z2[1]))
    im = fadd(fmul(z1[0], z2[1]), fmul(z1[1], z2[0]))
    return (re, im)

def zconj(z):
    # complex conjugate: flip the imaginary unit i, i.e. negate ALL of y
    # (y = y0 + y1*sqrt3) — NOT just its sqrt3-component
    return (z[0], (-z[1][0], -z[1][1]))

def crossratio_forbidden(z4):
    """True iff the 4 distinct points lie on a common circle or line."""
    z1, z2, z3, z4_ = z4
    P = zmul(zsub(z1, z3), zsub(z2, z4_))
    Q = zmul(zsub(z1, z4_), zsub(z2, z3))
    PQ = zmul(P, zconj(Q))
    return fis_zero(PQ[1])

def z_parabola(t):
    # point (t, t^2): z = t + i t^2
    return (q3(t), q3(t * t))

def z_eisenstein(i, j):
    # x = i + j/2, y = (sqrt(3)/2) j  ->  x = (i+j/2) + 0*sqrt3, y = 0 + (j/2)*sqrt3
    return (q3(Fraction(i) + Fraction(j, 2)), q3(0, Fraction(j, 2)))

# ---------------- stage 1: geometry ----------------

def stage1():
    fails = 0
    # --- parabola: crossratio_forbidden <=> sum==0 ---
    print("[parabola] crossratio vs sum==0")
    for n in (8, 12, 16, 20):
        pts = list(range(-n, n + 1))
        zs = {t: z_parabola(t) for t in pts}
        cnt = 0
        mism = 0
        for quad in combinations(pts, 4):
            a = crossratio_forbidden([zs[t] for t in quad])
            b = (sum(quad) == 0)
            if a:
                cnt += 1
            if a != b:
                mism += 1
                if mism <= 3:
                    print("  MISMATCH", n, quad, a, b)
        print(f"  n={n}: quads={cnt} forbidden, mismatches={mism}")
        fails += mism
    rng = random.Random(12345)
    for n in (30, 40):
        pts = list(range(-n, n + 1))
        zs = {t: z_parabola(t) for t in pts}
        total = len(pts)
        idx4 = list(range(total))
        mism = 0
        cnt = 0
        for _ in range(20000):
            qs = tuple(sorted(rng.sample(idx4, 4)))
            quad = tuple(pts[k] for k in qs)
            a = crossratio_forbidden([zs[t] for t in quad])
            b = (sum(quad) == 0)
            cnt += a
            if a != b:
                mism += 1
                if mism <= 3:
                    print("  MISMATCH", n, quad, a, b)
        print(f"  n={n}: sampled 20000, forbidden={cnt}, mismatches={mism}")
        fails += mism

    # --- Eisenstein: my quad SET vs published geom forbidden_quads ---
    print("[eisenstein] crossratio quad set vs published geom.forbidden_quads")
    sys.path.insert(0, "/home/user/xcheck/eisenstein-lattice-20261212")
    import geom as pub_geom  # published primary (integer det)
    for n in (4, 5, 6, 7, 8):
        pts = [(i, j) for i in range(n) for j in range(n)]
        zs = [z_eisenstein(i, j) for (i, j) in pts]
        mine = set()
        for quad in combinations(range(n * n), 4):
            if crossratio_forbidden([zs[k] for k in quad]):
                mine.add(quad)
        pub = set(pub_geom.forbidden_quads(n, "eisenstein"))
        same = (mine == pub)
        print(f"  n={n}: mine={len(mine)} pub={len(pub)} set_equal={same}")
        if not same:
            fails += 1
            print("   diff mine-pub:", sorted(mine - pub)[:5])
            print("   diff pub-mine:", sorted(pub - mine)[:5])
        if n <= 6:
            indep = set(pub_geom.independent_quads(n))
            print(f"  n={n}: kit-independent={len(indep)} equal_to_mine={indep == mine}")
            if indep != mine:
                fails += 1
    print("STAGE1 FAILS:", fails)
    return fails

# ---------------- stage 2: parabola RSA trajectories ----------------

def pub_rsa_run_parabola(n, rng):
    """Verbatim copy of published rsa_parabola.rsa_run (for instrumented rerun)."""
    pts = list(range(-n, n + 1))
    placed = []
    placed_set = set()
    blocked = set()
    while True:
        choices = [t for t in pts if t not in placed_set and t not in blocked]
        if not choices:
            return placed
        s = rng.choice(choices)
        for a, b in combinations(placed, 2):
            blocked.add(-(a + b + s))
        placed.append(s)
        placed_set.add(s)
        blocked.discard(s)

def indep_rsa_run_parabola(n, rng):
    """Independent: from-scratch blocked set by distinct-triple enumeration,
    no incremental state.  Semantically: t blocked iff some distinct triple
    of placed points sums to -t."""
    pts = list(range(-n, n + 1))
    placed = []
    placed_set = set()
    while True:
        blocked = set()
        for a, b, c in combinations(placed, 3):
            blocked.add(-(a + b + c))
        choices = [t for t in pts if t not in placed_set and t not in blocked]
        if not choices:
            return placed
        s = rng.choice(choices)
        placed.append(s)
        placed_set.add(s)

def indep_verify_parabola(n, placed):
    sset = set(placed)
    for quad in combinations(placed, 4):
        assert sum(quad) != 0, ("unsafe", quad)
    for t in range(-n, n + 1):
        if t in sset:
            continue
        assert any(sum(tri) + t == 0 for tri in combinations(placed, 3)), ("not maximal", t)

def stage2():
    NS = {8: 3000, 12: 3000, 16: 2000, 20: 2000, 30: 1500, 40: 1500}
    pub = json.load(open("/home/user/k2205/rsa.json"))["boards"]
    fails = 0
    rng = random.Random(20261212)      # published-instrumented chain
    rng2 = random.Random(20261212)    # independent chain (same consumption)
    for n, trials in NS.items():
        # published-instrumented (verbatim published process, chained rng)
        arr_pub = []
        for _ in range(trials):
            arr_pub.append(len(pub_rsa_run_parabola(n, rng)))
        # summary stats must reproduce the published JSON exactly
        e = pub[str(n)]
        ss = sorted(arr_pub)
        rep = {
            "mean": statistics.fmean(arr_pub),
            "stdev": statistics.pstdev(arr_pub),
            "min": ss[0], "p05": ss[int(0.05 * trials)],
            "median": ss[trials // 2], "p95": ss[int(0.95 * trials) - 1],
            "max": ss[-1],
        }
        stat_ok = all(rep[k] == e[k] for k in rep)
        # independent run, chained rng2, FULL trials, element-wise compare
        arr_ind = []
        for trial in range(trials):
            placed = indep_rsa_run_parabola(n, rng2)
            if trial < 10:
                indep_verify_parabola(n, placed)
            arr_ind.append(len(placed))
        mism = next((i for i in range(trials) if arr_pub[i] != arr_ind[i]), None)
        print(f"  n={n}: pub_stats_reproduce={stat_ok} indep_trials={trials} "
              f"first_divergence={mism}")
        if not stat_ok:
            fails += 1
            print("   pub:", {k: e[k] for k in rep})
            print("   rep:", rep)
        if mism is not None:
            fails += 1
    print("STAGE2 FAILS:", fails)
    return fails

# ---------------- stage 3: Eisenstein RSA trajectories ----------------

def stage3():
    sys.path.insert(0, "/home/user/xcheck/eisenstein-lattice-20261212")
    import geom as pub_geom
    NS = {4: 3000, 5: 3000, 6: 2000, 7: 1500, 8: 1200}
    pub = json.load(open("/home/user/k2206/rsa.json"))["boards"]
    fails = 0
    rng = random.Random(20261212)    # published-instrumented chain
    rng2 = random.Random(20261212)    # independent chain
    for n, trials in NS.items():
        quads = pub_geom.forbidden_quads(n, "eisenstein")
        m = n * n
        quads_at = [[] for _ in range(m)]
        for q in quads:
            full = 0
            for p in q:
                full |= 1 << p
            for p in q:
                quads_at[p].append(full & ~(1 << p))
        # published-instrumented (verbatim published rsa_run)
        def pub_run(rng_):
            placed = []
            mask = 0
            while True:
                choices = []
                for p in range(m):
                    if (mask >> p) & 1:
                        continue
                    if any(mask & t == t for t in quads_at[p]):
                        continue
                    choices.append(p)
                if not choices:
                    return placed
                s = rng_.choice(choices)
                placed.append(s)
                mask |= 1 << s
        arr_pub = [len(pub_run(rng)) for _ in range(trials)]
        e = pub[str(n)]
        ss = sorted(arr_pub)
        rep = {
            "mean": statistics.fmean(arr_pub),
            "stdev": statistics.pstdev(arr_pub),
            "min": ss[0], "p05": ss[int(0.05 * trials)],
            "median": ss[trials // 2], "p95": ss[int(0.95 * trials) - 1],
            "max": ss[-1],
        }
        stat_ok = all(rep[k] == e[k] for k in rep)

        # independent: my cross-ratio quads, set-based from-scratch safety
        pts = [(i, j) for i in range(n) for j in range(n)]
        zs = [z_eisenstein(i, j) for (i, j) in pts]
        my_quads = [q for q in combinations(range(m), 4)
                    if crossratio_forbidden([zs[k] for k in q])]
        my_at = [[] for _ in range(m)]
        for q in my_quads:
            for p in q:
                my_at[p].append(set(q) - {p})
        rng2_local = rng2  # chained across boards (do NOT reseed)
        arr_ind = []
        for trial in range(trials):
            placed = []
            pset = set()
            while True:
                choices = []
                for p in range(m):
                    if p in pset:
                        continue
                    if any(t <= pset for t in my_at[p]):
                        continue
                    choices.append(p)
                if not choices:
                    break
                s = rng2_local.choice(choices)
                placed.append(s)
                pset.add(s)
            if trial < 10:
                # independent maximality+ safety on my quads
                for q in my_quads:
                    assert not set(q) <= pset, ("unsafe", q)
                for p in range(m):
                    if p in pset:
                        continue
                    assert any(t <= pset for t in my_at[p]), ("not maximal", p)
            arr_ind.append(len(placed))
        mism = next((i for i in range(trials) if arr_pub[i] != arr_ind[i]), None)
        print(f"  n={n}: pub_stats_reproduce={stat_ok} indep_trials={trials} "
              f"my_quads={len(my_quads)} first_divergence={mism}")
        if not stat_ok:
            fails += 1
        if mism is not None:
            fails += 1
    print("STAGE3 FAILS:", fails)
    return fails

if __name__ == "__main__":
    stage = int(sys.argv[1])
    f = {1: stage1, 2: stage2, 3: stage3}[stage]()
    print("RESULT stage", stage, "FAILS", f)
