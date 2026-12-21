#!/usr/bin/env python3
"""Independent verifier for the rho/blocking census (K0328/K0297/K0298 quantities).

Deliberately different method from rho_census.js:
- No curve catalog. For each orbit representative S and each 3-subset T of S, the unique
  line (if T collinear) or circle (otherwise) through T is constructed in exact INTEGER
  homogeneous form: line Ax+By+C=0, circle d(x^2+y^2)+bx+cy+e=0 with d = 2*signed area.
  A point p is blocked by T iff it satisfies the equation (the 4 points then share a
  unique rich curve, so blocked triples and blocking curves are in bijection).
- The scan is inverted relative to the JS census: for each stone triple, every board
  point is tested once, and empty members accumulate the triple in their blocking list.
- Safety is re-verified independently: no 4th stone lies on any stone-triple's curve.
- Maximality: every empty point has at least one blocking triple.
- tau(p) = min stones hitting every blocking triple of p (brute force by subset size).
- Aggregates are compared field-by-field with the JS census JSON.

Usage: verify_rho_census.py N K rowfile.json js_census.json
Exit 0 with VERIFY PASS on success; nonzero with a discrepancy report otherwise.
"""
import json
import sys
from itertools import combinations

def main():
    N = int(sys.argv[1])
    K = int(sys.argv[2])
    rowfile = sys.argv[3]
    jsfile = sys.argv[4]

    NP = N * N
    xs = [i % N for i in range(NP)]
    ys = [i // N for i in range(NP)]
    sq = [xs[i] * xs[i] + ys[i] * ys[i] for i in range(NP)]

    row = json.load(open(rowfile))
    js = json.load(open(jsfile))
    witnesses = row["witnesses"]
    assert row["N"] == N and row["K"] == K

    def curve_through(a, b, c):
        """Integer homogeneous curve through points a,b,c:
        ('line', (A,B,C)) with Ax+By+C=0, or ('circle', (d,B,C,E)) with
        d(x^2+y^2)+Bx+Cy+E=0 and d = 2*signed area (nonzero)."""
        x1, y1, x2, y2, x3, y3 = xs[a], ys[a], xs[b], ys[b], xs[c], ys[c]
        d = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
        if d == 0:
            A = y2 - y1
            B = x1 - x2
            C = x2 * y1 - x1 * y2
            return ("line", (A, B, C))
        t = x2 * x2 + y2 * y2 - (x1 * x1 + y1 * y1)
        u = x3 * x3 + y3 * y3 - (x1 * x1 + y1 * y1)
        Bc = -t * (y3 - y1) + u * (y2 - y1)
        Cc = -(x2 - x1) * u + (x3 - x1) * t
        E = -d * (x1 * x1 + y1 * y1) - Bc * x1 - Cc * y1
        return ("circle", (d, Bc, Cc, E))

    rho_orbit = {}
    rho_config = {}
    minb_orbit = {}
    minb_config = {}
    orbit_size_hist = {}
    tau_over = {}
    b_over = {}
    rho_ge2 = []
    unsafe = 0
    nonmax = 0

    for w in witnesses:
        S = sorted(w)
        assert len(set(S)) == K
        Sset = set(S)
        inS = [1 if i in Sset else 0 for i in range(NP)]
        # per-triple curve + inverted scan
        blocking = {p: [] for p in range(NP) if not inS[p]}
        safe = True
        for T in combinations(S, 3):
            kind, co = curve_through(*T)
            if kind == "line":
                A, B, C = co
                for p in range(NP):
                    if A * xs[p] + B * ys[p] + C == 0:
                        if inS[p] and p not in T:
                            safe = False  # 4th stone on the line
                        elif not inS[p]:
                            blocking[p].append(T)
            else:
                d, Bc, Cc, E = co
                for p in range(NP):
                    if d * sq[p] + Bc * xs[p] + Cc * ys[p] + E == 0:
                        if inS[p] and p not in T:
                            safe = False  # 4th stone on the circle
                        elif not inS[p]:
                            blocking[p].append(T)
        if not safe:
            unsafe += 1
        rho = None
        minb = None
        maximal = True
        for p, triples in blocking.items():
            if not triples:
                maximal = False
                continue
            b = len(triples)
            tau = None
            for size in range(1, K + 1):
                done = False
                for R in combinations(S, size):
                    Rs = set(R)
                    ok = True
                    for T in triples:
                        if not (Rs & set(T)):
                            ok = False
                            break
                    if ok:
                        tau = size
                        done = True
                        break
                if done:
                    break
            tau_over[tau] = tau_over.get(tau, 0) + 1
            b_over[b] = b_over.get(b, 0) + 1
            if rho is None or tau < rho:
                rho = tau
            if minb is None or b < minb:
                minb = b
        if not maximal:
            nonmax += 1
        # orbit size by D4 images
        imgs = set()
        maps = [
            (lambda x, y: (x, y)),
            (lambda x, y: (N - 1 - x, y)),
            (lambda x, y: (x, N - 1 - y)),
            (lambda x, y: (N - 1 - x, N - 1 - y)),
            (lambda x, y: (y, x)),
            (lambda x, y: (N - 1 - y, x)),
            (lambda x, y: (y, N - 1 - x)),
            (lambda x, y: (N - 1 - y, N - 1 - x)),
        ]
        for m in maps:
            img = tuple(sorted(m(xs[q], ys[q])[0] + N * m(xs[q], ys[q])[1] for q in S))
            imgs.add(img)
        os_ = len(imgs)
        orbit_size_hist[os_] = orbit_size_hist.get(os_, 0) + 1
        rho_orbit[rho] = rho_orbit.get(rho, 0) + 1
        rho_config[rho] = rho_config.get(rho, 0) + os_
        minb_orbit[minb] = minb_orbit.get(minb, 0) + 1
        minb_config[minb] = minb_config.get(minb, 0) + os_
        if rho >= 2:
            rho_ge2.append({"witness": S, "rho": rho, "minb": minb, "orbitSize": os_})

    errs = []
    def cmp(name, py, jsr):
        if py != jsr:
            errs.append(f"{name}: python={py} js={jsr}")

    cmp("orbits", len(witnesses), js["orbits"])
    cmp("orbit_size_histogram", orbit_size_hist, {int(k): v for k, v in js["orbit_size_histogram"].items()})
    cmp("rho_orbit_histogram", rho_orbit, {int(k): v for k, v in js["rho_orbit_histogram"].items()})
    cmp("rho_config_histogram", rho_config, {int(k): v for k, v in js["rho_config_histogram"].items()})
    cmp("minb_orbit_histogram", minb_orbit, {int(k): v for k, v in js["minb_orbit_histogram"].items()})
    cmp("minb_config_histogram", minb_config, {int(k): v for k, v in js["minb_config_histogram"].items()})
    cmp("tau_over_empty_points", tau_over, {int(k): v for k, v in js["tau_over_empty_points"].items()})
    cmp("b_over_empty_points", b_over, {int(k): v for k, v in js["b_over_empty_points"].items()})
    cmp("rho_ge2_orbit_count", len(rho_ge2), js["rho_ge2_orbit_count"])
    cmp("safety_violations", unsafe, js["safety_violations"])
    cmp("non_maximal_witnesses", nonmax, js["non_maximal_witnesses"])
    if js["rho_ge2_orbit_count"] <= 200:
        js_ge2 = {tuple(e["witness"]) for e in js["rho_ge2_examples"]}
        py_ge2 = {tuple(e["witness"]) for e in rho_ge2}
        if js_ge2 != py_ge2:
            errs.append(f"rho_ge2 witness sets differ: py_only={len(py_ge2-js_ge2)} js_only={len(js_ge2-py_ge2)}")

    if errs:
        print(f"VERIFY FAIL N={N} K={K}")
        for e in errs:
            print("  " + e)
        sys.exit(1)
    print(f"VERIFY PASS N={N} K={K} orbits={len(witnesses)} rho_orbit={rho_orbit} minb_orbit={minb_orbit} maxrho={max(rho_orbit) if rho_orbit else None}")

if __name__ == "__main__":
    main()
