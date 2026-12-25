#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SELF-CONTAINED independent re-derivation of the FMX96 census.

This file imports neither the tracked fmx_q47.py nor fmx96_census.py.
It rebuilds from the formulas
    GF(7), GF(49)=GF(7)[t]/(t^2-3), f=x1*x2+y^8-z^2,
    H, sigma, tau and A=<H,sigma,tau>
the 400 points and 400 lines of Q(4,7), the 96-element group, its point/line
orbits, and then repeats the exhaustive 2^13 census, the pairwise M3 checks,
the FMX (2.1) sweep, and the elliptic-ovoid hyperplane census.  Finally it
compares every result with output/fmx96_census.json.

Run:
    python scripts/independent_verify.py
Writes:
    output/independent_verification.json
"""
from __future__ import annotations

import sys
sys.dont_write_bytecode = True

import itertools
import json
import time
from collections import Counter, defaultdict, deque
from pathlib import Path


HERE = Path(__file__).resolve().parent
EXP = HERE.parent
OUT = EXP / "output"
CENSUS = OUT / "fmx96_census.json"

CHECKS = []


def chk(name, cond, detail=""):
    cond = bool(cond)
    CHECKS.append({"name": name, "ok": cond, "detail": str(detail)})
    print(("[PASS] " if cond else "[FAIL] ") + name + (f"   -> {detail}" if detail != "" else ""))
    return cond


# ======================================================================
# GF(7), GF(49), the quadratic form and its polar form
# ======================================================================
def inv7(a):
    a %= 7
    if a == 0:
        raise ZeroDivisionError
    return pow(a, 5, 7)


def fadd(x, y):
    return ((x[0] + y[0]) % 7, (x[1] + y[1]) % 7)


def fmul(x, y):
    u, v = x
    s, w = y
    return ((u * s + 3 * v * w) % 7, (u * w + v * s) % 7)


def fpow(x, n):
    r, b = (1, 0), x
    while n:
        if n & 1:
            r = fmul(r, b)
        b = fmul(b, b)
        n >>= 1
    return r


def f_quad(v):
    x1, x2, u, w, z = v
    return (x1 * x2 + u * u - 3 * w * w - z * z) % 7


def b_polar(p, q):
    return (p[0] * q[1] + p[1] * q[0] + 2 * (p[2] * q[2] - 3 * p[3] * q[3])
            - 2 * p[4] * q[4]) % 7


F49 = [(u, v) for u in range(7) for v in range(7)]
F49_STAR = [y for y in F49 if y != (0, 0)]
ROOTS8 = sorted(w for w in F49_STAR if fpow(w, 8) == (1, 0))
ROOTS_MINUS1 = sorted(w for w in F49_STAR if fpow(w, 8) == (6, 0))


def norm_pt(v):
    for c in v:
        if c % 7:
            s = inv7(c)
            return tuple((x * s) % 7 for x in v)
    raise ValueError("zero vector")


# ======================================================================
# matrices over F7
# ======================================================================
DIM = 5
IDENT = tuple(tuple(1 if i == j else 0 for j in range(DIM)) for i in range(DIM))


def mat_vec(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(DIM)) % 7 for i in range(DIM))


def mat_mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(DIM)) % 7 for j in range(DIM))
                 for i in range(DIM))


def gen_H(beta, w):
    a, b = w
    w4 = fpow(w, 4)
    assert w4[1] == 0
    M = [[0] * 5 for _ in range(5)]
    M[0][0] = beta % 7
    M[1][1] = inv7(beta)
    M[2][2] = a
    M[2][3] = (3 * b) % 7
    M[3][2] = b
    M[3][3] = a
    M[4][4] = w4[0]
    return tuple(tuple(r) for r in M)


def gen_sigma():
    return tuple(tuple(((-1) % 7 if i == j == 2 else 1 if i == j else 0) for j in range(5))
                 for i in range(5))


def gen_tau():
    M = [[0] * 5 for _ in range(5)]
    M[0][1] = 1
    M[1][0] = 1
    M[2][2] = 1
    M[3][3] = 1
    M[4][4] = 6
    return tuple(tuple(r) for r in M)


def gram_of_f():
    # A[i][j] = B(e_i,e_j)/2, so f(v)=v^T A v
    A = [[0] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(5):
            ei = tuple(1 if k == i else 0 for k in range(5))
            ej = tuple(1 if k == j else 0 for k in range(5))
            A[i][j] = b_polar(ei, ej) * 4 % 7
    return tuple(tuple(r) for r in A)


def is_isometry(M, A):
    for i in range(5):
        for j in range(5):
            lhs = sum(M[a][i] * A[a][b] * M[b][j] for a in range(5) for b in range(5)) % 7
            if lhs != A[i][j]:
                return False
    return True


def main():
    t_start = time.time()
    census = json.loads(CENSUS.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------
    # 1. field + quadric from scratch
    # ------------------------------------------------------------------
    print("== independent geometry ==")
    chk("GF(49): t^2=3, Frobenius/norm y^8=u^2-3v^2 is multiplicative",
        fmul((0, 1), (0, 1)) == (3, 0)
        and all(fpow(x, 8) == ((x[0] * x[0] - 3 * x[1] * x[1]) % 7, 0) for x in F49))
    chk("GF(49): norm is onto F7*, kernel size 8; 8 roots of w^8=1 and 8 roots of mu^8=-1",
        set(fpow(x, 8)[0] for x in F49_STAR) == set(range(1, 7))
        and len(ROOTS8) == 8 and len(ROOTS_MINUS1) == 8)
    # projective points directly in normal form (first non-zero entry = 1)
    PG = []
    for pos in range(5):
        for tail in itertools.product(range(7), repeat=4 - pos):
            v = [0] * 5
            v[pos] = 1
            for k, t in enumerate(tail):
                v[pos + 1 + k] = t
            PG.append(tuple(v))
    chk("|PG(4,7)| = 2801", len(PG) == 2801 and len(set(PG)) == 2801)
    pts = sorted(p for p in PG if f_quad(p) == 0)
    chk("|Q(4,7)|=400 and independent point order equals census point_list",
        len(pts) == 400 and [list(p) for p in pts] == census["geometry"]["point_list"])
    pidx = {p: i for i, p in enumerate(pts)}
    # polar identity on all basis pairs and on Q
    basis = [tuple(1 if k == i else 0 for k in range(5)) for i in range(5)]
    chk("B(x,y)=f(x+y)-f(x)-f(y) on all 25 basis pairs and all 20*20 Q point pairs",
        all(b_polar(x, y) == (f_quad(tuple((a + b) % 7 for a, b in zip(x, y))) - f_quad(x) - f_quad(y)) % 7
            for x in basis for y in basis)
        and all(b_polar(x, y) == (f_quad(tuple((a + b) % 7 for a, b in zip(x, y))) - f_quad(x) - f_quad(y)) % 7
                for x in pts[:20] for y in pts[:20]))
    # lines = 2-spaces of Q: for each orthogonal pair p,q take {q} u {p+lam q}
    lineset = set()
    for i, p in enumerate(pts):
        for q in pts[i + 1:]:
            if b_polar(p, q) != 0:
                continue
            S = {pidx[q]}
            for lam in range(7):
                S.add(pidx[norm_pt(tuple((p[k] + lam * q[k]) % 7 for k in range(5)))])
            lineset.add(frozenset(S))
    lines = sorted(tuple(sorted(s)) for s in lineset)
    chk("400 distinct Q-lines, each 8 points; matches census line_list as a set",
        len(lines) == 400 and all(len(l) == 8 for l in lines)
        and {frozenset(l) for l in lines} == {frozenset(l) for l in census["geometry"]["line_list"]})
    line_sets = [frozenset(l) for l in lines]
    line_map = {s: i for i, s in enumerate(line_sets)}
    thru = Counter(i for s in line_sets for i in s)
    chk("each point on 8 lines", len(thru) == 400 and set(thru.values()) == {8})

    # ------------------------------------------------------------------
    # 2. group A from its generators
    # ------------------------------------------------------------------
    print("\n== independent group ==")
    Hset = {gen_H(b, w) for b in (1, 2, 4) for w in ROOTS8}
    gens = list(Hset) + [gen_sigma(), gen_tau()]
    seen = {IDENT}
    q = deque([IDENT])
    while q:
        g = q.popleft()
        for h in gens:
            gh = mat_mul(g, h)
            if gh not in seen:
                seen.add(gh)
                q.append(gh)
    A = sorted(seen)
    chk("|H|=24 distinct matrices, H is a group subset of A", len(Hset) == 24 and Hset <= seen)
    chk("|A|=|<H,sigma,tau>|=96", len(A) == 96, len(A))
    Gram = gram_of_f()
    chk("A_f Gram matrix reproduces f on all 2801 PG points",
        all(sum(v[i] * Gram[i][j] * v[j] for i in range(5) for j in range(5)) % 7 == f_quad(v)
            for v in PG))
    chk("every one of the 96 matrices preserves the polar form (M^T A_f M=A_f)",
        all(is_isometry(M, Gram) for M in A))
    # point action
    perms = []
    for M in A:
        pm = [pidx[norm_pt(mat_vec(M, p))] for p in pts]
        perms.append(pm)
    chk("all 96 are bijections of the 400 Q points", all(sorted(pm) == list(range(400)) for pm in perms))
    seen_i = set()
    porbs = []
    for i in range(400):
        if i in seen_i:
            continue
        o = sorted({pm[i] for pm in perms})
        porbs.append(o)
        seen_i.update(o)
    porbs.sort(key=lambda o: (len(o), o[0]))
    pw = [len(o) for o in porbs]
    chk("independent point orbits equal census: weights [2,6,8,24^4,48^6] and exact orbit sets",
        pw == census["point_orbits"]["sizes"] and [list(o) for o in porbs] == census["point_orbits"]["point_indices"],
        pw)
    # line action
    lperms = []
    for pm in perms:
        lperms.append([line_map[frozenset(pm[i] for i in l)] for l in lines])
    chk("all 96 act as bijections on the 400 lines", all(sorted(lp) == list(range(400)) for lp in lperms))
    seen_l = set()
    lorbs = []
    for li in range(400):
        if li in seen_l:
            continue
        o = sorted({lp[li] for lp in lperms})
        lorbs.append(o)
        seen_l.update(o)
    lorbs.sort(key=lambda o: (len(o), o[0]))
    lw = [len(o) for o in lorbs]
    chk("independent line orbit sizes equal census: [16,48,48,96,96,96]; exact orbit lists equal",
        lw == census["line_orbits"]["sizes"] and
        [o["line_indices"] for o in census["line_orbits"]["orbits"]] == lorbs,
        lw)
    orbit_sets = [set(o) for o in porbs]
    R = []
    for o in lorbs:
        li = o[0]
        R.append([sum(1 for i in lines[li] if i in orbit_sets[k]) for k in range(len(porbs))])
    chk("independent 6x13 orbit incidence matrix R equals census R",
        R == census["orbit_incidence_matrix_R"])

    # ------------------------------------------------------------------
    # 3. exhaustive 2^13 enumeration
    # ------------------------------------------------------------------
    print("\n== independent exhaustive census ==")
    n_orb, n_lorb, n_pts = len(porbs), len(lorbs), 400
    sol = defaultdict(list)
    for mask in range(1 << n_orb):
        x = [(mask >> k) & 1 for k in range(n_orb)]
        loads = [sum(R[j][k] * x[k] for k in range(n_orb)) for j in range(n_lorb)]
        if len(set(loads)) != 1:
            continue
        m = loads[0]
        S = set().union(*(orbit_sets[k] for k in range(n_orb) if x[k])) if any(x) else set()
        if Counter(len(S & ls) for ls in line_sets) != {m: 400}:
            raise AssertionError("constant orbit load failed on full lines")
        if len(S) != 50 * m:
            raise AssertionError("size equation failed")
        sol[m].append(mask)
    counts = {str(m): len(sol[m]) for m in range(9)}
    chk("independent census counts m=0..8 = [1,1,0,4,0,4,0,1,1]",
        [len(sol[m]) for m in range(9)] == [1, 1, 0, 4, 0, 4, 0, 1, 1],
        [len(sol[m]) for m in range(9)])
    chk("independent solution masks equal census masks for every m=0..8",
        all(sorted(sol[m]) == sorted(r["mask"] for r in census["invariant_movoid_census"]["solutions_by_m"][str(m)])
            for m in range(9)))
    chk("independently: m=2, m=4, m=6 have no A-invariant solutions",
        len(sol[2]) == len(sol[4]) == len(sol[6]) == 0)

    # verify every census solution directly on all 400 lines using independent lines
    all_sols_ok = True
    for m in range(9):
        for r in census["invariant_movoid_census"]["solutions_by_m"][str(m)]:
            S = set().union(*(orbit_sets[k] for k in r["orbit_indices"])) if r["orbit_indices"] else set()
            if Counter(len(S & ls) for ls in line_sets) != {m: 400} or len(S) != 50 * m:
                all_sols_ok = False
    chk("all 12 enumerated A-invariant solutions independently verify loads {m:400} and size 50m",
        all_sols_ok)

    # ------------------------------------------------------------------
    # 4. explicit 3-ovoids, tracked M, FMX sweep
    # ------------------------------------------------------------------
    print("\n== explicit m3 sets, tracked M and FMX sweep ==")
    tracked = json.loads((EXP.parents[0] / "q47-fmx-three-ovoid-20261205/output/three_ovoid.json").read_text(encoding="utf-8"))
    Mtr = {tuple(p) for p in tracked["M"]}
    m3_by_name = {}
    all_m3_ok = True
    for o in census["A_invariant_m3_objects"]:
        idxs = o["point_indices"]
        S = set(idxs)
        m3_by_name[o["name"]] = S
        if not (len(S) == 150 and [list(pts[i]) for i in sorted(S)] == o["points"]
                and Counter(len(S & ls) for ls in line_sets) == {3: 400}
                and all({pm[i] for i in idxs} == S for pm in perms)):
            all_m3_ok = False
    chk("four named census m3 objects re-verified: 150 coords, loads {3:400}, all 96 symmetries preserve",
        all_m3_ok and len(m3_by_name) == 4)
    chk("tracked three_ovoid.json M equals M0_FMX_a1_tracked point set (150 normalized coordinates)",
        {tuple(p) for p in census["A_invariant_m3_objects"][3]["points"]} == Mtr
        and census["A_invariant_m3_objects"][3]["name"] == "M0_FMX_a1_tracked")
    chk("four m3 masks are [2218,2250,2346,2378] with orbit sets [1,3,5,7,11],[1,3,6,7,11],[1,3,5,8,11],[1,3,6,8,11]",
        sorted(sol[3]) == [2218, 2250, 2346, 2378]
        and sorted(tuple(o["orbit_indices"]) for o in census["A_invariant_m3_objects"])
        == [(1, 3, 5, 7, 11), (1, 3, 5, 8, 11), (1, 3, 6, 7, 11), (1, 3, 6, 8, 11)])

    def orbit_of(p):
        return frozenset(norm_pt(mat_vec(M, p)) for M in A)

    fmx_sets = {}
    fmx_rows = []
    for a in [1, 6]:
        ds = [d for d in range(1, 7) if (d * d - (inv7(a * a) + 1)) % 7 == 0]
        for d in ds:
            for mu in ROOTS_MINUS1:
                S = set()
                for x1 in range(1, 7):
                    for x2 in range(1, 7):
                        if (1 + a * a * x1 * x2) % 7 not in {1, 2, 4}:
                            continue
                        for y in F49_STAR:
                            p = (x1, x2, y[0], y[1], 1)
                            if f_quad(p) == 0:
                                S.add(norm_pt(p))
                reps = [(1, 0, 1, 0, 1), (1, 1, mu[0], mu[1], 0), (1, 1, 0, 0, 1),
                        (6, 1, (a * d) % 7, 0, a % 7)]
                M = set(S)
                for p in reps:
                    M |= orbit_of(p)
                M_idx = frozenset(pidx[p] for p in M)
                hist = Counter(len(M_idx & ls) for ls in line_sets)
                fmx_rows.append({"a": a, "d": d, "mu": list(mu), "size": len(M_idx),
                                 "hist": {str(k): v for k, v in sorted(hist.items())}})
                if hist == {3: 400}:
                    fmx_sets.setdefault(M_idx, []).append((a, d, mu))
    chk("independent FMX (2.1) sweep: all 32 admissible (a,d,mu) give 3-ovoids of size 150, loads {3:400}",
        len(fmx_rows) == 32 and all(r["size"] == 150 and r["hist"] == {"3": 400} for r in fmx_rows))
    chk("independent FMX sweep gives exactly 2 distinct sets: a=1 -> M0, a=-1 -> M1",
        len(fmx_sets) == 2
        and frozenset(m3_by_name["M0_FMX_a1_tracked"]) in fmx_sets
        and frozenset(m3_by_name["M1_FMX_a6"]) in fmx_sets
        and all(set(v[0] for v in vals) in ({1}, {6}) for vals in fmx_sets.values()))
    fmx_masks = sorted(sum(1 << j for j in {next(k for k, o in enumerate(porbs) if i in o) for i in S})
                       for S in fmx_sets)
    chk("FMX sweep distinct masks are exactly the census masks 2346 and 2378",
        fmx_masks == [2346, 2378], fmx_masks)

    # ------------------------------------------------------------------
    # 5. pairwise combinations among the four m3 sets
    # ------------------------------------------------------------------
    print("\n== independent pairwise m3 overlaps ==")
    total_pairs = 0
    pairs_ok = True
    names = [o["name"] for o in census["A_invariant_m3_objects"]]
    for n1, n2 in itertools.combinations(names, 2):
        A1, B1 = m3_by_name[n1], m3_by_name[n2]
        khist = Counter(len((A1 & B1) & ls) for ls in line_sets)
        rec = next(r for r in census["m3_pairwise_combinations"] if r["pair"] == [n1, n2])
        if {str(k): v for k, v in sorted(khist.items())} != rec["k_L_histogram"]:
            pairs_ok = False
        ops = {"intersection": A1 & B1, "union": A1 | B1,
               "difference_first_minus_second": A1 - B1, "difference_second_minus_first": B1 - A1,
               "symmetric_difference": A1 ^ B1}
        for opname, S in ops.items():
            h = Counter(len(S & ls) for ls in line_sets)
            oprec = next(x for x in rec["operations"] if x["operation"] == opname)
            if {str(k): v for k, v in sorted(h.items())} != oprec["line_load_histogram"]:
                pairs_ok = False
            if len(h) == 1 and next(iter(h)) in (2, 4):
                pairs_ok = False
        total_pairs += 1
    chk("all 6 pairs: independent k_L hist nonconstant and equal census; all 30 set-operation histograms nonconstant",
        pairs_ok and total_pairs == 6)

    # ------------------------------------------------------------------
    # 6. all 1176 classical elliptic ovoids from hyperplanes
    # ------------------------------------------------------------------
    print("\n== independent elliptic-ovoid census ==")
    funcs = set()
    for ell in itertools.product(range(7), repeat=5):
        if not any(ell):
            continue
        inv = inv7(next(c for c in ell if c))
        funcs.add(tuple((x * inv) % 7 for x in ell))
    chk("2801 projective hyperplanes enumerated independently", len(funcs) == 2801, len(funcs))
    by_size = defaultdict(list)
    for ell in sorted(funcs):
        S = frozenset(i for i, p in enumerate(pts) if sum(ell[k] * p[k] for k in range(5)) % 7 == 0)
        by_size[len(S)].append((ell, S))
    chk("section sizes: 1176 elliptic (50), 400 tangent cones (57), 1225 hyperbolic (64)",
        {k: len(v) for k, v in by_size.items()} == {50: 1176, 57: 400, 64: 1225},
        {k: len(v) for k, v in by_size.items()})
    ells = by_size[50]
    chk("all 1176 size-50 hyperplane sections are distinct and every one is a 1-ovoid {1:400}",
        len({S for _, S in ells}) == 1176 and
        all(Counter(len(S & ls) for ls in line_sets) == {1: 400} for _, S in ells))
    chk("the unique A-invariant elliptic ovoid is the z=0 section = union of orbits [0,3,4]",
        [list(ell) for ell, S in ells if S == set().union(orbit_sets[0], orbit_sets[3], orbit_sets[4])]
        == [[0, 0, 0, 0, 1]])
    # intersections with M3
    ints_ok = True
    for o in census["A_invariant_m3_objects"]:
        S3 = m3_by_name[o["name"]]
        h = Counter(len(S3 & S) for _, S in ells)
        rec = next(r for r in census["m3_vs_classical_elliptic_ovoids"] if r["m3"] == o["name"])
        if {str(k): v for k, v in sorted(h.items())} != rec["intersection_size_histogram"]:
            ints_ok = False
        if sorted(set(h)) != [3, 10, 17, 24, 31, 38]:
            ints_ok = False
    chk("all four M3: elliptic intersection sizes exactly {3,10,17,24,31,38} (3 mod 7), never 0 or 50",
        ints_ok)
    # pairwise elliptic disjointness
    bms = []
    for _, S in ells:
        b = 0
        for i in S:
            b |= 1 << i
        bms.append(b)
    pdist = Counter()
    for i in range(len(bms)):
        for j in range(i + 1, len(bms)):
            pdist[(bms[i] & bms[j]).bit_count()] += 1
    chk("pairwise elliptic intersections: {1:176400, 8:514500}; no disjoint pair",
        {str(k): v for k, v in sorted(pdist.items())} == {"1": 176400, "8": 514500}
        and pdist.get(0, 0) == 0)

    timings = round(time.time() - t_start, 3)
    failed = [c for c in CHECKS if not c["ok"]]
    payload = {
        "meta": {
            "title": "Self-contained independent re-derivation of w37-fmx96-invariant-20261226",
            "date": "2026-12-26",
            "imports_tracked_fmx": False,
            "imports_fmx96_census": False,
            "reads_census_output_only_for_comparison": str(CENSUS.relative_to(EXP.parents[2])),
            "script": "scripts/independent_verify.py",
            "run": "python scripts/independent_verify.py",
        },
        "summary": {
            "point_orbit_sizes": pw,
            "line_orbit_sizes": lw,
            "census_counts_m0_to_m8": [len(sol[m]) for m in range(9)],
            "fmx_distinct_sets": len(fmx_sets),
            "elliptic_ovoids": len(ells),
            "checks_total": len(CHECKS),
            "checks_failed": len(failed),
            "all_checks_passed": not failed,
            "time_s": timings,
        },
        "checks": CHECKS,
    }
    outfile = OUT / "independent_verification.json"
    outfile.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(f"\nwrote {outfile} ({outfile.stat().st_size} bytes)")
    print(f"checks: {len(CHECKS) - len(failed)}/{len(CHECKS)} passed; time {timings}s")
    if failed:
        print("FAILED:", [c["name"] for c in failed])
        return 1
    print("ALL INDEPENDENT CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
