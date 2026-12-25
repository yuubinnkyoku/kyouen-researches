#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FMX order-96 automorphism group on Q(4,7): complete census of A-invariant
m-ovoids of the 400 POINTS of Q(4,7), plus exact checks of pairwise
combinations of the explicit 3-ovoids and classical elliptic ovoids.

The geometry and the group generators are taken from the tracked, already
independently verified construction
    research/experiments/q47-fmx-three-ovoid-20261205/scripts/fmx_q47.py
(read-only import; byte-code writing disabled).  Everything else in this file
is new.  No existing file is modified.

Run:
    python scripts/fmx96_census.py
Writes:
    output/fmx96_census.json
"""
from __future__ import annotations

import sys
sys.dont_write_bytecode = True

import hashlib
import importlib.util
import itertools
import json
import os
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import hstack, eye


HERE = Path(__file__).resolve().parent
EXP = HERE.parent
ROOT = EXP.parents[2]
TRACKED_SCRIPT = ROOT / "research/experiments/q47-fmx-three-ovoid-20261205/scripts/fmx_q47.py"
TRACKED_M = ROOT / "research/experiments/q47-fmx-three-ovoid-20261205/output/three_ovoid.json"
OUT = EXP / "output"
OUT.mkdir(exist_ok=True)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def jhist(h) -> dict:
    """JSON-friendly histogram with string keys, sorted by integer key."""
    return {str(k): int(v) for k, v in sorted(h.items())}


def load_tracked_fmx():
    spec = importlib.util.spec_from_file_location("fmx_q47_tracked", str(TRACKED_SCRIPT))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    t_start = time.time()
    checks = []
    timings = {}

    def chk(name, cond, detail=""):
        cond = bool(cond)
        checks.append({"name": name, "ok": cond, "detail": str(detail)})
        print(("[PASS] " if cond else "[FAIL] ") + name + (f"   -> {detail}" if detail != "" else ""))
        return cond

    fmx = load_tracked_fmx()
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

    # ======================================================================
    # 1. Geometry Q(4,7): 400 points, 400 lines
    # ======================================================================
    print("== Q(4,7) geometry ==")
    t0 = time.time()
    Q = fmx.quadric_points()
    lines = fmx.quadric_lines(Q)
    Qset = set(Q)
    P = len(Q)
    L = len(lines)
    chk("model: V=F7 x F7 x F49 x F7, f=x1*x2+y^8-z^2, GF(49)=GF(7)[t]/(t^2-3)",
        fmx.f49_mul((0, 1), (0, 1)) == (3, 0))
    chk("|Q(4,7)| = (q+1)(q^2+1) = 400", P == 400, P)
    chk("|lines| = 400", L == 400, L)
    chk("every line carries q+1 = 8 points", all(len(line) == 8 for line in lines))
    thru = Counter(p for line in lines for p in line)
    chk("every point lies on q+1 = 8 lines", len(thru) == 400 and set(thru.values()) == {8})
    chk("every point of every line lies on Q", all(set(line) <= Qset for line in lines))
    # GQ axioms
    pidx = {p: i for i, p in enumerate(Q)}
    line_idx = [tuple(pidx[p] for p in line) for line in lines]
    line_sets = [frozenset(li) for li in line_idx]
    pair_to_line = {}
    pair_dup = 0
    for li, s in enumerate(line_idx):
        for a, b in itertools.combinations(s, 2):
            key = (a, b)
            if key in pair_to_line:
                pair_dup += 1
            pair_to_line[key] = li
    chk("two distinct points lie on at most one line (all 400*8*7/2=11200 pairs distinct)",
        pair_dup == 0 and len(pair_to_line) == 11200, len(pair_to_line))
    pt_pair_cnt = len(pair_to_line)
    chk("collinear point pairs = 400 * C(8,2) = 11200", pt_pair_cnt == 400 * 28)
    timings["geometry_s"] = time.time() - t0

    # ======================================================================
    # 2. The group A = <H, sigma, tau> of order 96
    # ======================================================================
    print("\n== group A = <H, sigma, tau> ==")
    t0 = time.time()
    gens, A = fmx.build_group()
    Hset = {fmx.gen_H(b, w) for b in (1, 2, 4) for w in fmx.eighth_roots_of_unity()}
    chk("|H| = 24, H acts faithfully", len(Hset) == 24, len(Hset))
    chk("|<H,sigma,tau>| = 96", len(A) == 96, len(A))
    Af = fmx.mat_of_quadform()
    chk("every element of A is an isometry of f (M^T A_f M = A_f)",
        all(fmx.is_isometry(M, Af, Af) for M in A))
    chk("A permutes the 400 points of Q",
        all(fmx.norm_pt(fmx.mat_vec(M, p)) in Qset for M in A for p in Q))

    def point_perm(M):
        return [pidx[fmx.norm_pt(fmx.mat_vec(M, p))] for p in Q]

    perms = [point_perm(M) for M in A]
    # sanity: perms are bijections
    chk("all 96 matrices give bijections of the 400 points",
        all(sorted(pm) == list(range(P)) for pm in perms))

    def line_perm(pm):
        return [line_map[frozenset(pm[i] for i in line_idx[li])] for li in range(L)]

    line_map = {line_sets[li]: li for li in range(L)}
    lperms = [line_perm(pm) for pm in perms]
    chk("A permutes the 400 lines", all(sorted(lp) == list(range(L)) for lp in lperms))

    # ---- A-orbits on points, canonical order (size, min index)
    seen = set()
    point_orbits = []
    for i in range(P):
        if i in seen:
            continue
        o = sorted({pm[i] for pm in perms})
        point_orbits.append(o)
        seen.update(o)
    point_orbits.sort(key=lambda o: (len(o), o[0]))
    weights = [len(o) for o in point_orbits]
    n_orb = len(point_orbits)
    chk("A-orbits on Q points: 13 orbits, sizes {2:1,6:1,8:1,24:4,48:6}",
        n_orb == 13 and dict(Counter(weights)) == {2: 1, 6: 1, 8: 1, 24: 4, 48: 6},
        weights)
    chk("point-orbit sizes sum to 400 and each divides |A|=96",
        sum(weights) == 400 and all(96 % w == 0 for w in weights))
    orbit_sets = [set(o) for o in point_orbits]
    orb_of_index = {i: k for k, o in enumerate(point_orbits) for i in o}

    # ---- A-orbits on lines
    seen_l = set()
    line_orbits = []
    for li in range(L):
        if li in seen_l:
            continue
        o = sorted({lp[li] for lp in lperms})
        line_orbits.append(o)
        seen_l.update(o)
    line_orbits.sort(key=lambda o: (len(o), o[0]))
    lweights = [len(o) for o in line_orbits]
    n_lorb = len(line_orbits)
    chk("A-orbits on Q lines: 6 orbits, sizes {16:1,48:2,96:3}",
        n_lorb == 6 and dict(Counter(lweights)) == {16: 1, 48: 2, 96: 3}, lweights)
    chk("line-orbit sizes sum to 400 and each divides 96",
        sum(lweights) == 400 and all(96 % w == 0 for w in lweights))

    # ---- orbit incidence matrix R[j][k] = |L_j cap O_k| for one representative line per line orbit
    R = []
    line_orbit_records = []
    for j, lo in enumerate(line_orbits):
        li = lo[0]
        row = [sum(1 for p in line_idx[li] if p in orbit_sets[k]) for k in range(n_orb)]
        R.append(row)
        line_orbit_records.append({
            "orbit_index": j,
            "size": len(lo),
            "representative_line_index": li,
            "representative_line_point_indices": list(line_idx[li]),
            "profile_row": row,
            "profile_sum": sum(row),
            "line_indices": lo,
        })
    chk("every line-orbit profile row sums to 8", all(sum(r) == 8 for r in R))
    uniq_profiles = Counter(tuple(r) for r in R)
    chk("the 6 line-orbit profiles are pairwise distinct (6 unique profiles)",
        len(uniq_profiles) == 6 and set(uniq_profiles.values()) == {1},
        [len(uniq_profiles), sorted(uniq_profiles.values())])
    # R independent of representative: verify using ALL 400 lines directly
    R_all_ok = True
    for j, lo in enumerate(line_orbits):
        for li in lo:
            row = tuple(sum(1 for p in line_idx[li] if p in orbit_sets[k]) for k in range(n_orb))
            if row != tuple(R[j]):
                R_all_ok = False
    chk("the profile row is literally constant on every line orbit (checked all 400 lines)", R_all_ok)
    timings["group_orbits_s"] = time.time() - t0

    # ======================================================================
    # 3. Complete enumeration of all 2^13 A-invariant subsets of Q points
    # ======================================================================
    print("\n== complete census of A-invariant m-ovoids (2^13 subsets) ==")
    t0 = time.time()
    # direct exhaustive loop (no MILP, no solver): 8192 unions of the 13 orbits
    all_consistent = []
    for mask in range(1 << n_orb):
        x = [(mask >> k) & 1 for k in range(n_orb)]
        loads = [sum(R[j][k] * x[k] for k in range(n_orb)) for j in range(n_lorb)]
        if len(set(loads)) == 1:
            m = loads[0]
            size = sum(weights[k] * x[k] for k in range(n_orb))
            chosen = [k for k in range(n_orb) if x[k]]
            sol_set = set().union(*(orbit_sets[k] for k in chosen)) if chosen else set()
            hist = Counter(len(sol_set & ls) for ls in line_sets)
            all_consistent.append({
                "mask": mask,
                "m": m,
                "size": size,
                "orbit_indices": chosen,
                "line_load_histogram": jhist(hist),
                "_set": sol_set,
            })
    by_m = defaultdict(list)
    for rec in all_consistent:
        by_m[rec["m"]].append(rec)
    chk("total A-invariant subsets enumerated = 8192", (1 << n_orb) == 8192)
    chk("total A-invariant subsets with constant line load = 12", len(all_consistent) == 12,
        len(all_consistent))
    chk("every constant-load subset has all 400 lines carrying its m (histogram {m:400})",
        all(r["line_load_histogram"] == {str(r["m"]): 400} for r in all_consistent))
    chk("size = 50m for every constant-load subset (8|S| = m*400)",
        all(r["size"] == 50 * r["m"] for r in all_consistent))
    census_counts = {m: len(by_m[m]) for m in range(9)}
    chk("census counts m=0..8 = 1,1,0,4,0,4,0,1,1",
        census_counts == {0: 1, 1: 1, 2: 0, 3: 4, 4: 0, 5: 4, 6: 0, 7: 1, 8: 1},
        census_counts)
    chk("m=2, m=4, m=6 have ZERO A-invariant solutions",
        census_counts[2] == census_counts[4] == census_counts[6] == 0)

    def rec_public(rec):
        return {k: v for k, v in rec.items() if k != "_set"}

    census_json = {
        "variables": "one 0/1 variable x_k per A-orbit O_k of the 400 points, k=0..12",
        "method": "complete enumeration of all 2^13 = 8192 unions of point orbits; no solver used",
        "point_orbit_sizes": weights,
        "line_orbit_sizes": lweights,
        "orbit_incidence_matrix_R": R,
        "equations": "for each of the 6 line orbits j: sum_k R[j][k] x_k = m; size sum_k |O_k| x_k = 50m",
        "counts_by_m": {str(m): census_counts[m] for m in range(9)},
        "solutions_by_m": {
            str(m): [rec_public(r) for r in sorted(by_m[m], key=lambda r: r["mask"])]
            for m in range(9)
        },
    }
    timings["enumeration_s"] = time.time() - t0

    # ---- independent-in-spirit cross check with HiGHS MILP on the same orbit system
    print("\n== HiGHS cross-check of the orbit-count MILP ==")
    t0 = time.time()
    milp_rows = []
    Rm = np.array(R, dtype=float)
    A_orbit = np.vstack([Rm, np.array(weights, dtype=float)[None, :]])
    for m in range(9):
        rhs = np.array([m] * n_lorb + [50 * m], dtype=float)
        res = milp(
            c=np.zeros(n_orb),
            integrality=np.ones(n_orb),
            bounds=Bounds(0, 1),
            constraints=LinearConstraint(A_orbit, rhs, rhs),
            options={"time_limit": 60.0, "presolve": True, "disp": False},
        )
        witness_mask = None
        if res.x is not None:
            witness_mask = sum((1 << k) for k in range(n_orb) if res.x[k] > 0.5)
        milp_rows.append({
            "m": m,
            "status": int(res.status),
            "message": str(res.message),
            "witness_mask": witness_mask,
            "expected_count": census_counts[m],
        })
    chk("HiGHS orbit MILP: m=1,3,5,7 feasible and m=0,2,4,6,8 status as expected",
        all((row["status"] == 0) == (census_counts[row["m"]] > 0) for row in milp_rows),
        [(r["m"], r["status"]) for r in milp_rows])
    chk("every feasible HiGHS witness mask is in the enumerated census",
        all(row["witness_mask"] is None or
            any(r["mask"] == row["witness_mask"] for r in by_m[row["m"]])
            for row in milp_rows))
    chk("HiGHS proves m=2,4,6 INFEASIBLE (status 2) on the 13-variable orbit system",
        all(row["status"] == 2 for row in milp_rows if row["m"] in (2, 4, 6)),
        [(r["m"], r["status"], r["message"]) for r in milp_rows if r["m"] in (2, 4, 6)])
    timings["milp_crosscheck_s"] = time.time() - t0

    # ======================================================================
    # 4. The explicit FMX 3-ovoid and parameter sweep
    # ======================================================================
    print("\n== tracked FMX 3-ovoid and FMX parameter sweep at q=7 ==")
    t0 = time.time()
    tracked_payload = json.loads(TRACKED_M.read_text(encoding="utf-8"))
    M_tracked = {tuple(p) for p in tracked_payload["M"]}
    chk("tracked three_ovoid.json has 150 distinct Q points", len(M_tracked) == 150 and M_tracked <= Qset)
    M_tracked_idx = {pidx[p] for p in M_tracked}
    tracked_mask = None
    for r in by_m[3]:
        if r["_set"] == M_tracked_idx:
            tracked_mask = r["mask"]
    chk("tracked FMX M is one of the four A-invariant m=3 census solutions", tracked_mask is not None,
        tracked_mask)
    tracked_orbits = sorted({orb_of_index[i] for i in M_tracked_idx})
    chk("tracked M consists of A-orbits [1,3,6,8,11] (sizes 6,24,24,48,48)",
        tracked_orbits == [1, 3, 6, 8, 11] and sorted(weights[k] for k in tracked_orbits) == [6, 24, 24, 48, 48],
        tracked_orbits)

    # FMX (2.1) sweep: a in F7* with 1+a^2 a square; d^2=a^{-2}+1; mu^8=-1.
    admissible_a = [a for a in range(1, 7) if (1 + a * a) % 7 in fmx.SQ7]
    roots_mu = [y for y in fmx.F49_STAR if fmx.f49_pow(y, 8) == (6, 0)]
    chk("admissible a in F7* (1+a^2 square) are a=1 and a=6=-1", admissible_a == [1, 6], admissible_a)
    chk("there are exactly 8 admissible mu with mu^8=-1", len(roots_mu) == 8, len(roots_mu))
    fmx_combos = []
    fmx_distinct = {}
    for a in admissible_a:
        ds = [d for d in range(1, 7) if (d * d - (fmx.inv7(a * a) + 1)) % 7 == 0]
        for d in ds:
            for mu in roots_mu:
                Sset = set()
                for x1 in range(1, 7):
                    for x2 in range(1, 7):
                        if (1 + a * a * x1 * x2) % 7 not in fmx.SQ7:
                            continue
                        for y in fmx.F49_STAR:
                            p = (x1, x2, y[0], y[1], 1)
                            if fmx.f_quad(p) == 0:
                                Sset.add(fmx.norm_pt(p))
                reps = [
                    (1, 0, 1, 0, 1),
                    (1, 1, mu[0], mu[1], 0),
                    (1, 1, 0, 0, 1),
                    ((-1) % 7, 1, (a * d) % 7, 0, a % 7),
                ]
                Mset = set(Sset)
                rep_orbits = []
                for p in reps:
                    o = fmx.orbit(A, p)
                    rep_orbits.append(sorted(orb_of_index[pidx[q]] for q in o))
                    Mset |= o
                M_idx = {pidx[q] for q in Mset}
                mask = sum(1 << k for k in sorted({orb_of_index[i] for i in M_idx}))
                hist = Counter(len(Mset & set(line)) for line in lines)
                fmx_combos.append({
                    "a": a,
                    "d": d,
                    "mu": list(mu),
                    "S_size": len(Sset),
                    "M_size": len(Mset),
                    "line_load_histogram": jhist(hist),
                    "orbit_indices": sorted(orb_of_index[i] for i in M_idx),
                    "mask": mask,
                    "is_3ovoid": hist == {3: 400},
                    "equals_tracked_M": M_idx == M_tracked_idx,
                })
                if hist == {3: 400}:
                    fmx_distinct[mask] = Mset
    chk("all 2*2*8 = 32 FMX (2.1) admissible parameter choices give a 3-ovoid",
        len(fmx_combos) == 32 and all(c["is_3ovoid"] for c in fmx_combos),
        len(fmx_combos))
    chk("the 32 FMX parameter choices give only 2 distinct point sets (a=1 and a=-1)",
        len(fmx_distinct) == 2, sorted(fmx_distinct))
    chk("every FMX sweep set is one of the four A-invariant m=3 census solutions",
        all(any(r["mask"] == mask for r in by_m[3]) for mask in fmx_distinct))
    chk("FMX a=1 gives exactly the tracked M; FMX a=6 gives one other A-invariant 3-ovoid",
        any(c["a"] == 1 and c["equals_tracked_M"] for c in fmx_combos)
        and all(c["equals_tracked_M"] for c in fmx_combos if c["a"] == 1)
        and all(not c["equals_tracked_M"] for c in fmx_combos if c["a"] == 6))
    timings["fmx_sweep_s"] = time.time() - t0

    # Name the four A-invariant 3-ovoids by their orbit-index sets.
    name_by_orbit_tuple = {
        (1, 3, 6, 8, 11): "M0_FMX_a1_tracked",
        (1, 3, 5, 8, 11): "M1_FMX_a6",
        (1, 3, 5, 7, 11): "M2_extra_not_FMX2p1",
        (1, 3, 6, 7, 11): "M3_extra_not_FMX2p1",
    }
    m3_objects = []
    for r in sorted(by_m[3], key=lambda r: r["mask"]):
        key = tuple(r["orbit_indices"])
        assert key in name_by_orbit_tuple, key
        pts = sorted(r["_set"])
        m3_objects.append({
            "name": name_by_orbit_tuple[key],
            "mask": r["mask"],
            "orbit_indices": r["orbit_indices"],
            "orbit_sizes": [weights[k] for k in r["orbit_indices"]],
            "size": r["size"],
            "point_indices": pts,
            "points": [list(Q[i]) for i in pts],
        })
    chk("four A-invariant 3-ovoids named; two are FMX (2.1), two extra; all size 150, loads {3:400}",
        len(m3_objects) == 4 and all(o["size"] == 150 for o in m3_objects)
        and all(o["name"].startswith(("M0_FMX", "M1_FMX")) == (o["mask"] in fmx_distinct)
                for o in m3_objects))
    def is_A_invariant(idxs):
        s = set(idxs)
        return all({pm[i] for i in idxs} == s for pm in perms)

    for o in m3_objects:
        chk(f"{o['name']}: A-invariant, |M|=150, every one of 400 lines meets M in 3",
            is_A_invariant(o["point_indices"])
            and Counter(len(set(o["point_indices"]) & ls) for ls in line_sets) == {3: 400})

    # ======================================================================
    # 5. Pairwise combinations of the A-invariant 3-ovoids
    # ======================================================================
    print("\n== pairwise combinations of the four A-invariant 3-ovoids ==")
    t0 = time.time()
    m3_sets = {o["name"]: set(o["point_indices"]) for o in m3_objects}

    def load_hist(Sidx):
        return Counter(len(Sidx & ls) for ls in line_sets)

    pair_records = []
    for n1, n2 in itertools.combinations([o["name"] for o in m3_objects], 2):
        A1, B1 = m3_sets[n1], m3_sets[n2]
        inter, union, diffAB, diffBA, sym = A1 & B1, A1 | B1, A1 - B1, B1 - A1, A1 ^ B1
        khist = Counter(len(inter & ls) for ls in line_sets)
        # k_L = |(M cap M') cap L|; each M meets L in 3, so k_L in {0,1,2,3}
        all_ops = [
            ("intersection", inter, Counter({k: v for k, v in khist.items()})),
            ("union", union, Counter({6 - k: v for k, v in khist.items()})),
            ("difference_first_minus_second", diffAB, Counter({3 - k: v for k, v in khist.items()})),
            ("difference_second_minus_first", diffBA, Counter({3 - k: v for k, v in khist.items()})),
            ("symmetric_difference", sym, Counter({6 - 2 * k: v for k, v in khist.items()})),
        ]
        ops_json = []
        for opname, Sset, expected in all_ops:
            h = load_hist(Sset)
            assert h == expected, (n1, n2, opname, h, expected)
            ops_json.append({
                "operation": opname,
                "size": len(Sset),
                "line_load_histogram": jhist(h),
                "constant_line_load": (sorted(h) if len(h) == 1 else None),
                "is_m2_or_m4": (len(h) == 1 and next(iter(h)) in (2, 4)),
            })
        rec = {
            "pair": [n1, n2],
            "intersection_size": len(inter),
            "union_size": len(union),
            "k_L_histogram": jhist(khist),
            "k_L_is_constant": len(khist) == 1,
            "k_values": sorted(khist),
            "operations": ops_json,
            "any_new_m2_or_m4": any(op["is_m2_or_m4"] for op in ops_json),
        }
        pair_records.append(rec)
        print(f"  {n1} vs {n2}: |cap|={len(inter)}, k_L hist={dict(sorted(khist.items()))}, "
              f"constant={len(khist) == 1}")
    chk("all 6 pairs of A-invariant 3-ovoids have non-constant k_L (no constant overlap)",
        len(pair_records) == 6 and all(not r["k_L_is_constant"] for r in pair_records))
    chk("no intersection/union/difference/symmetric-difference of two A-invariant 3-ovoids is m2 or m4",
        all(not r["any_new_m2_or_m4"] for r in pair_records))
    chk("pairwise intersection sizes are only 78, 102 or 126 (never a multiple of 50, ruling out constant k_L)",
        sorted({r["intersection_size"] for r in pair_records}) == [78, 102, 126],
        sorted({r["intersection_size"] for r in pair_records}))
    timings["m3_pairs_s"] = time.time() - t0

    # ======================================================================
    # 6. Classical elliptic quadric ovoids (m=1): all hyperplane sections
    # ======================================================================
    print("\n== classical elliptic quadric 1-ovoids of Q(4,7) ==")
    t0 = time.time()
    funcs = set()
    for ell in itertools.product(range(7), repeat=5):
        if not any(ell):
            continue
        for c in ell:
            if c:
                inv = fmx.inv7(c)
                funcs.add(tuple((x * inv) % 7 for x in ell))
                break
    chk("PG(4,7) has 2801 hyperplanes (projective non-zero linear functionals)", len(funcs) == 2801,
        len(funcs))
    sections_by_size = defaultdict(list)
    for ell in sorted(funcs):
        S = frozenset(i for i, p in enumerate(Q) if sum(ell[k] * p[k] for k in range(5)) % 7 == 0)
        sections_by_size[len(S)].append((ell, S))
    chk("hyperplane-section sizes: 50 (elliptic Q^-(3,7)) 1176, 57 (tangent cone) 400, 64 (hyperbolic Q^+(3,7)) 1225",
        {k: len(v) for k, v in sections_by_size.items()} == {50: 1176, 57: 400, 64: 1225},
        {k: len(v) for k, v in sections_by_size.items()})
    elliptic = sections_by_size[50]
    elliptic_sets = [S for ell, S in elliptic]
    chk("the 1176 elliptic hyperplane sections are 1176 distinct 50-point sets",
        len(set(elliptic_sets)) == 1176, len(set(elliptic_sets)))
    elliptic_load_signatures = Counter()
    all_elliptic_ovoids_ok = True
    for S in elliptic_sets:
        h = Counter(len(S & ls) for ls in line_sets)
        if h != {1: 400}:
            all_elliptic_ovoids_ok = False
        elliptic_load_signatures[tuple(sorted(h.items()))] += 1
    chk("every one of the 1176 elliptic hyperplane sections is a 1-ovoid ({1:400})",
        all_elliptic_ovoids_ok and
        dict(elliptic_load_signatures) == {((1, 400),): 1176})

    O0_idx = set().union(orbit_sets[0], orbit_sets[3], orbit_sets[4])
    O0_match = [(list(ell), sorted(S)) for ell, S in elliptic if S == O0_idx]
    chk("the unique A-invariant 1-ovoid is the elliptic section z=0 = orbits {0,3,4} (size 2+24+24=50)",
        len(O0_match) == 1 and tuple(O0_match[0][0]) == (0, 0, 0, 0, 1),
        [m[0] for m in O0_match])
    chk("the z=0 section equals the union of A-orbits 0,3,4 and is A-invariant",
        is_A_invariant(O0_idx) and Counter(len(O0_idx & ls) for ls in line_sets) == {1: 400})

    # pairwise intersections of all 1176 elliptic ovoids (disjoint pair -> union m2)
    t1 = time.time()
    bit_masks = []
    for S in elliptic_sets:
        bm = 0
        for i in S:
            bm |= 1 << i
        bit_masks.append(bm)
    inter_pair = Counter()
    disjoint_pairs = []
    for i in range(len(bit_masks)):
        bi = bit_masks[i]
        for j in range(i + 1, len(bit_masks)):
            c = (bi & bit_masks[j]).bit_count()
            inter_pair[c] += 1
            if c == 0:
                disjoint_pairs.append((i, j))
    chk("no two distinct classical elliptic ovoids are disjoint (no union-of-two-ovoids m=2)",
        len(disjoint_pairs) == 0, f"min intersection {min(inter_pair)}")
    timings["elliptic_ovoids_s"] = time.time() - t0
    timings["elliptic_pairwise_s"] = time.time() - t1

    # M3 versus each of the 1176 elliptic 1-ovoids: intersection sizes and line overlap
    m3_vs_elliptic = []
    for o in m3_objects:
        M = m3_sets[o["name"]]
        isz = Counter(len(M & S) for S in elliptic_sets)
        possible_contained = sum(1 for S in elliptic_sets if S <= M)
        possible_disjoint = sum(1 for S in elliptic_sets if len(M & S) == 0)
        # k_L = |M cap O cap L| in {0,1}; constant 1 would need |M cap O|=50, constant 0 size 0
        constant_overlap_possible = any((50 * c) in isz for c in (0, 1))
        m3_vs_elliptic.append({
            "m3": o["name"],
            "count_elliptic_ovoids": len(elliptic_sets),
            "intersection_size_histogram": jhist(isz),
            "min_intersection": min(isz),
            "max_intersection": max(isz),
            "intersection_sizes_mod7": sorted({k % 7 for k in isz}),
            "elliptic_ovoids_contained_in_M3": possible_contained,
            "elliptic_ovoids_disjoint_from_M3": possible_disjoint,
            "constant_line_overlap_possible": constant_overlap_possible,
            "any_m2_or_m4_from_pair": (possible_contained > 0 or possible_disjoint > 0),
        })
        print(f"  {o['name']} vs 1176 elliptic ovoids: |cap| hist {dict(sorted(isz.items()))}")
    chk("for each A-invariant M3: elliptic ovoid intersections are 3 mod 7 only, never 0 or 50",
        all(r["intersection_size_histogram"].get("0", 0) == 0 and
            r["intersection_size_histogram"].get("50", 0) == 0 and
            r["intersection_sizes_mod7"] == [3]
            for r in m3_vs_elliptic))
    chk("no classical elliptic ovoid is contained in or disjoint from any A-invariant 3-ovoid",
        all(r["elliptic_ovoids_contained_in_M3"] == 0 and
            r["elliptic_ovoids_disjoint_from_M3"] == 0 for r in m3_vs_elliptic))
    chk("no M3/elliptic-ovoid pair yields a constant k_L, hence no m2/m4 from these pairs",
        all(not r["constant_line_overlap_possible"] for r in m3_vs_elliptic))

    # ======================================================================
    # 7. Write output
    # ======================================================================
    timings["total_s"] = time.time() - t_start
    payload = {
        "meta": {
            "title": "FMX order-96 invariant m-ovoid census on Q(4,7) points and pairwise combination obstructions",
            "date": "2026-12-26",
            "q": 7,
            "model": "V=F7 x F7 x F49 x F7, f(x1,x2,y,z)=x1*x2+y^8-z^2, GF(49)=GF(7)[t]/(t^2-3)",
            "tracked_geometry_script": str(TRACKED_SCRIPT.relative_to(ROOT)),
            "tracked_geometry_sha256": sha256(TRACKED_SCRIPT),
            "tracked_three_ovoid_json": str(TRACKED_M.relative_to(ROOT)),
            "tracked_three_ovoid_sha256": sha256(TRACKED_M),
            "script": "scripts/fmx96_census.py",
            "run": "python scripts/fmx96_census.py",
            "new_files_only": True,
        },
        "geometry": {
            "num_points": P,
            "num_lines": L,
            "points_per_line": 8,
            "lines_per_point": 8,
            "point_list": [list(p) for p in Q],
            "line_list": [list(li) for li in line_idx],
            "point_list_order": "same as tracked fmx_q47.quadric_points() (lexicographic normalized tuples)",
        },
        "group": {
            "A": "<H,sigma,tau>, H={(x1,x2,y,z)->(x1*beta,x2/beta,w*y,w^4*z): beta in squares, w^8=1}",
            "order_A": len(A),
            "order_H": len(Hset),
            "num_generators_used": len(gens),
            "all_elements_preserve_f": True,
            "action_on_points": "13 orbits",
            "action_on_lines": "6 orbits",
        },
        "point_orbits": {
            "order": "sorted by (orbit size, minimum point index)",
            "sizes": weights,
            "histogram": jhist(Counter(weights)),
            "representative_point_index": [o[0] for o in point_orbits],
            "representative_point": [list(Q[o[0]]) for o in point_orbits],
            "point_indices": point_orbits,
        },
        "line_orbits": {
            "order": "sorted by (orbit size, minimum line index)",
            "sizes": lweights,
            "histogram": jhist(Counter(lweights)),
            "orbits": line_orbit_records,
        },
        "orbit_incidence_matrix_R": R,
        "invariant_movoid_census": census_json,
        "invariant_movoid_short_table": {str(m): census_counts[m] for m in range(9)},
        "milp_crosscheck_highs": milp_rows,
        "tracked_M3_check": {
            "tracked_M3_mask": tracked_mask,
            "tracked_M3_orbit_indices": tracked_orbits,
            "tracked_M3_equals_census_solution": tracked_mask is not None,
            "tracked_M3_size": len(M_tracked),
            "tracked_M3_line_histogram": jhist(Counter(len(M_tracked_idx & ls) for ls in line_sets)),
        },
        "fmx_parameter_sweep": {
            "formula": "M=S cup O(1,0,1,1) cup O(1,1,mu,0) cup O(1,1,0,1) cup O(-1,1,a*d,a), S={z=1,x1*x2*y!=0,1+a^2*x1*x2 square}",
            "admissible_a": admissible_a,
            "admissible_mu_count": len(roots_mu),
            "admissible_mu": [list(y) for y in roots_mu],
            "combos": fmx_combos,
            "distinct_masks": sorted(fmx_distinct),
            "distinct_count": len(fmx_distinct),
        },
        "A_invariant_m3_objects": m3_objects,
        "m3_pairwise_combinations": pair_records,
        "elliptic_ovoids": {
            "definition": "all hyperplane sections Q cap H of cardinality q^2+1=50 (elliptic Q^-(3,7)); 1176 of them",
            "hyperplane_counts_by_section_size": {str(k): len(v) for k, v in sorted(sections_by_size.items())},
            "elliptic_count": len(elliptic_sets),
            "all_are_m1_ovoids": True,
            "elliptic_hyperplane_normals": [list(ell) for ell, S in elliptic],
            "unique_A_invariant_ovoid": {
                "hyperplane_normal": [0, 0, 0, 0, 1],
                "orbit_indices": [0, 3, 4],
                "size": len(O0_idx),
                "point_indices": sorted(O0_idx),
                "line_histogram": jhist(load_hist(O0_idx)),
            },
            "pairwise_intersection_size_histogram": jhist(inter_pair),
            "disjoint_pairs": disjoint_pairs,
            "num_pair_pairs_checked": len(bit_masks) * (len(bit_masks) - 1) // 2,
        },
        "m3_vs_classical_elliptic_ovoids": m3_vs_elliptic,
        "timings_s": {k: round(v, 3) for k, v in timings.items()},
        "checks": checks,
        "num_checks": len(checks),
        "num_failed_checks": sum(1 for c in checks if not c["ok"]),
        "all_checks_passed": all(c["ok"] for c in checks),
    }
    outfile = OUT / "fmx96_census.json"
    outfile.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(f"\nwrote {outfile} ({outfile.stat().st_size} bytes)")
    print(f"checks: {len(checks) - payload['num_failed_checks']}/{len(checks)} passed")
    print(f"census counts m=0..8: {[census_counts[m] for m in range(9)]}")
    print(f"timings: {payload['timings_s']}")
    if payload["num_failed_checks"]:
        print("FAILED CHECKS:")
        for c in checks:
            if not c["ok"]:
                print("  -", c["name"], c["detail"])
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
