#!/usr/bin/env python3
# verify_capk_profile_count.py — cap-k profile parametrization / count theorem
# (published as K1874 by the parallel round30 addendum session in (d,s)
# coordinates; this verifier is an INDEPENDENT second-session implementation
# in (n0,n1) coordinates) and the boundary reduction corollary (K1877).
#
# Theorem under test (hand proof in K1874 / K1877; this script is the machine
# check of the algebra, plus independent brute-force ground truth):
#
# (P) Parametrization. For B(2,b,m), T = 3b+m-2-k (k >= 0), U = 2m-3, R = 2b,
#     the feasible row-size profiles (n3,n2,n1,n0) (conditions (i)-(iv) of
#     K1869: 3n3+2n2+n1=T, 3n3+n2<=U, n3+n2+n1+n0=R, all >= 0) are in
#     bijection with lattice points (p,q) = (n0,n1) in Z^2_{>=0} satisfying
#       3p + q <= 2k+1            (Sum2 budget, rewritten)
#       2p + q >= b+2+k-m         (n3 >= 0)
#       3p + 2q <= 3b-m+2+k       (n2 >= 0)
#     via n3 = m-b-2-k+q+2p, n2 = 3b-m+2+k-2q-3p.
#     Sum2 usage = 3n3+n2 = 2T-6b+3p+q, so the Sum2 slack is
#       U - (3n3+n2) = 2k+1-3n0-n1  (independent of b, m).
#
# (C) Corollary (universal, any safe set). For ANY safe set A in B(2,b,m)
#     with |A| = T (K1759 row size <= 3 and K1848 Sum2 disjointness give
#     (i)-(iv) for its actual profile):
#       3*n0(A) + n1(A) <= 6b+2m-3-2T,
#     i.e. empty rows cost 3 and singleton rows cost 1 against the budget
#     6b+2m-3-2|A|. For T = cap = 3b+m-2 this is 3n0+n1 <= 1 (K1869's
#     "exactly 2 profiles" root cause); for T = cap-k it is 3n0+n1 <= 2k+1
#     (K1870's 5-profile classification root cause).
#
# (N) Generic count. If b+2+k <= m <= 3b-3k the last two inequalities in (P)
#     are implied, the feasible set is exactly {(p,q) >= 0 : 3p+q <= 2k+1},
#     and the number of feasible profiles is
#       N(k) = sum_{p=0}^{floor((2k+1)/3)} (2k+2-3p) = floor((k+2)(2k+3)/3),
#     independent of b and m. Quasi-polynomial: k=3t -> (2t+1)(3t+2),
#     k=3t+1 -> (t+1)(6t+5), k=3t+2 -> 3(t+1)(2t+3).
#     First values 2, 5, 9, 15, 22, 30, 40, 51, 63, 77 (k=0..9).
#     [This is the linear side of K1874 (published independently by the
#     parallel round30 addendum session in (d,s) coordinates); the floor
#     closed form is a third equivalent form.]
#
# (BR) Boundary reduction corollary of (P) — NEW in this round, not covered
#     by K1874 (which only states the generic-domain attainment condition):
#       if m <= 3b-3k   then N(b,m,k) = A(k, f), f = max(0, b+2+k-m),
#         A(k,f) = #{(p,q) in Z^2_{>=0} : 3p+q <= 2k+1, 2p+q >= f};
#       if m >= b+2+k   then N(b,m,k) = B(k, e), e = max(0, m-(3b-3k)),
#         B(k,e) = #{(p,q) in Z^2_{>=0} : 3p+q <= 2k+1, 3p+2q <= 4k+2-e}.
#     Proof: below the domain the (n2>=0) constraint is implied by the Sum2
#     constraint (3p+2q = (3p+q)+q <= 2(3p+q) <= 4k+2 <= 3b-m+2+k), so only
#     f = b+2+k-m survives; above the domain the (n3>=0) constraint has a
#     nonpositive RHS, so only e = m-(3b-3k) survives. Hence outside the
#     generic domain the profile-space size depends only on k and the
#     one-sided distance of m from the domain, not on b and m separately.
#     On the domain A(k,0) = B(k,0) = N(k). Side facts: A(k,f) = 0 for
#     f >= 2k+2; B(k,e) >= 1 iff e <= 4k+2.
#
# Sections:
#   A. brute-force (independent enumeration) vs (P)/(N) over
#      b=1..12, m=b+2..3b+4, k=0..8 (quadruple loop for b<=8, exhaustive
#      (n3,n2) double loop with derived (n1,n0) for b=9..12 — complete
#      because (n1,n0) are functions of (n3,n2) given T).
#   B. cross-check against published brute-force data:
#      verify_cap_profile_thm.json (k=0, 192 cells),
#      verify_capm1_profile_thm.json (k=1, 192 cells),
#      profile_scan27.json / profile_scan27_inter.json /
#      profile_scan_b8b9.json / profile_scan_r28.json (round27/28 scans).
#   C. safe-set check: every published witness / warm state in the input
#      dir is re-verified safe (catalog-free Fraction geometry, same test
#      family as witness_check.py) and its actual profile must satisfy the
#      row-density inequality (C) with equality of the slack identity.
#   D. boundary census: exact N(b,m,k) for b=1..12, k=0..8, m=1..3b+6,
#      with generic-domain flags.
#   E. closed-form checks: floor formula = sum formula = quasi-polynomial
#      for k=0..60, and generic-domain count independence spot checks.
#   G. branch side (T = 2b+2m-3-k, K1874 part A): independent parametrization
#      check against brute force, and the branch boundary reduction (BR2):
#      below the upper domain edge the count is independent of b; above the
#      lower edge it depends only on k and m-b.
#   F. boundary reduction (BR): collapse check over the full census grid
#      (b=1..12, k=0..8, m=1..3b+6) against independently computed A/B
#      lattice counts, domain consistency A(k,0)=B(k,0)=N(k) for k=0..60,
#      and the side facts on A/B support.
#
# Usage: python3 verify_capk_profile_count.py <data_dir> <witness_dir> <out_dir>
#   data_dir    = dir with the published scan/verify JSONs for Section B
#                 (profile_scan27.json, profile_scan27_inter.json,
#                  profile_scan_b8b9.json, profile_scan_r28.json,
#                  verify_cap_profile_thm.json, verify_capm1_profile_thm.json)
#                 and greedy_2_7_8_T26_warm.json (optional extra)
#   witness_dir = dir with witness/warm JSONs for Section C (files without
#                 a "witness" array are skipped; in-repo this is
#                 output/worklist/, which also covers newer witnesses)
#   out_dir     = output dir for the JSON artifacts
# In-repo reproduction from the experiment root:
#   python3 scripts/verify_capk_profile_count.py output/worklist output/worklist /tmp/out
# All arithmetic is exact (Python ints / Fraction); no floating point.

import json
import os
import sys
from fractions import Fraction
from itertools import combinations


# ---------- theorem side ----------

def exact_points(b, m, k):
    """All (p,q) = (n0,n1) satisfying the three rewritten constraints."""
    pts = []
    p = 0
    while 3 * p <= 2 * k + 1:
        qlo = max(0, (b + 2 + k - m) - 2 * p)
        qhi = min(2 * k + 1 - 3 * p, (3 * b - m + 2 + k - 3 * p) // 2)
        for q in range(qlo, qhi + 1):
            pts.append((p, q))
        p += 1
    return pts


def profile_from_pq(b, m, k, p, q):
    n3 = m - b - 2 - k + q + 2 * p
    n2 = 3 * b - m + 2 + k - 2 * q - 3 * p
    return (n3, n2, q, p)


def theorem_profiles(b, m, k):
    return [profile_from_pq(b, m, k, p, q) for (p, q) in exact_points(b, m, k)]


def generic_count(k):
    return ((k + 2) * (2 * k + 3)) // 3


def generic_domain(b, m, k):
    return (b + 2 + k) <= m <= (3 * b - 3 * k)


def sum_formula(k):
    r = (2 * k + 1) // 3
    return sum(2 * k + 2 - 3 * p for p in range(r + 1))


def quasi(k):
    t, rem = divmod(k, 3)
    if rem == 0:
        return (2 * t + 1) * (3 * t + 2)
    if rem == 1:
        return (t + 1) * (6 * t + 5)
    return 3 * (t + 1) * (2 * t + 3)


def A_count(k, f):
    """#{(p,q) >= 0 : 3p+q <= 2k+1, 2p+q >= f}  (below-domain reduction)."""
    if f <= 0:
        return generic_count(k)
    n = 0
    p = 0
    while 3 * p <= 2 * k + 1:
        qlo = max(0, f - 2 * p)
        qhi = 2 * k + 1 - 3 * p
        if qhi >= qlo:
            n += qhi - qlo + 1
        p += 1
    return n


def B_count(k, e):
    """#{(p,q) >= 0 : 3p+q <= 2k+1, 3p+2q <= 4k+2-e}  (above-domain)."""
    cap = 4 * k + 2 - e
    if cap < 0:
        return 0
    n = 0
    p = 0
    while 3 * p <= 2 * k + 1 and 3 * p <= cap:
        qhi = min(2 * k + 1 - 3 * p, (cap - 3 * p) // 2)
        if qhi >= 0:
            n += qhi + 1
        p += 1
    return n


# ---------- branch side (T = 2b+2m-3-k, K1874 part A) ----------

def branch_points(b, m, k):
    """K1874 branch parametrization read directly: triangle lattice points
    (n3,s) with n3,s >= 0, n3+s <= k, filtered by feasibility n1,n2 >= 0,
    where n1 = 2b-2m+3-k+3n3+2s, n2 = 2m-3-s-3n3."""
    pts = []
    for n3 in range(0, k + 1):
        for s in range(0, k - n3 + 1):
            if 3 * n3 + 2 * s >= 2 * m - 2 * b - 3 + k and 3 * n3 + s <= 2 * m - 3:
                pts.append((n3, s))
    return pts


def branch_profile(b, m, k, n3, s):
    return (n3, 2 * m - 3 - s - 3 * n3, 2 * b - 2 * m + 3 - k + 3 * n3 + 2 * s,
            k - n3 - s)


def branch_brute(b, m, k):
    """Independent enumeration of (i)-(iv) profiles at branch T."""
    T = 2 * b + 2 * m - 3 - k
    U = 2 * m - 3
    R = 2 * b
    out = []
    for n3 in range(R + 1):
        for n2 in range(R - n3 + 1):
            n1 = T - 3 * n3 - 2 * n2
            if n1 < 0:
                continue
            n0 = R - n3 - n2 - n1
            if n0 < 0:
                continue
            if 3 * n3 + n2 > U:
                continue
            out.append((n3, n2, n1, n0))
    return out


def branch_below_count(k, m):
    """#{(n3,s) >= 0 : n3+s <= k, 3n3+s <= 2m-3}  — no b dependence."""
    n = 0
    for n3 in range(0, k + 1):
        for s in range(0, k - n3 + 1):
            if 3 * n3 + s <= 2 * m - 3:
                n += 1
    return n


def branch_above_count(k, d):
    """#{(n3,s) >= 0 : n3+s <= k, 3n3+2s >= 2d-3+k}  — depends on d = m-b only."""
    n = 0
    for n3 in range(0, k + 1):
        for s in range(0, k - n3 + 1):
            if 3 * n3 + 2 * s >= 2 * d - 3 + k:
                n += 1
    return n


# ---------- brute force side (independent) ----------

def brute_profiles(b, m, k, mode):
    T = 3 * b + m - 2 - k
    U = 2 * m - 3
    R = 2 * b
    out = []
    if mode == "quad":
        for n3 in range(R + 1):
            for n2 in range(R + 1):
                for n1 in range(R + 1):
                    n0 = R - n3 - n2 - n1
                    if n0 < 0:
                        continue
                    if 3 * n3 + 2 * n2 + n1 != T:
                        continue
                    if 3 * n3 + n2 > U:
                        continue
                    out.append((n3, n2, n1, n0))
    else:  # exhaustive (n3,n2) loop; (n1,n0) are determined by (i)/(iii)
        for n3 in range(R + 1):
            for n2 in range(R + 1):
                n1 = T - 3 * n3 - 2 * n2
                n0 = R - n3 - n2 - n1
                if n1 < 0 or n0 < 0:
                    continue
                if 3 * n3 + n2 > U:
                    continue
                out.append((n3, n2, n1, n0))
    return out


# ---------- geometry (same test family as witness_check.py) ----------

def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def cross_zero(a, b):
    c = [a[1] * b[2] - a[2] * b[1],
         a[2] * b[0] - a[0] * b[2],
         a[0] * b[1] - a[1] * b[0]]
    return all(v == 0 for v in c)


def quad_forbidden(p):
    p1, p2, p3, p4 = p
    u = [[Fraction(bb - aa) for aa, bb in zip(p1, q)] for q in (p2, p3, p4)]
    s = [Fraction(sum(x * x for x in q) - sum(x * x for x in p1))
         for q in (p2, p3, p4)]
    nz = [x for x in u if any(v != 0 for v in x)]
    if not nz:
        return True
    if all(cross_zero(nz[0], x) for x in u):
        return True  # collinear
    cols = [[u[0][i], u[1][i], u[2][i]] for i in range(3)] + [s]
    for drop in range(4):
        m = [[cols[c][r] for c in range(4) if c != drop] for r in range(3)]
        if det3(m) != 0:
            return False
    return True  # coplanar + consistent => concyclic


def witness_safe(pts):
    for quad in combinations(pts, 4):
        if quad_forbidden(quad):
            return False, quad
    return True, None


# ---------- witness profile analysis ----------

def analyze(box, ids):
    a, b, m = box
    pts = [(i % a, (i // a) % b, i // (a * b)) for i in ids]
    rows = {}
    for (x, y, z) in pts:
        rows.setdefault((x, y), []).append(z)
    sizes = [len(v) for v in rows.values()]
    n = {s: 0 for s in range(0, 10)}
    for s in sizes:
        n[s] += 1
    n0 = n.get(0, 0) + (2 * b - len(rows))  # rows absent entirely
    n1, n2, n3 = n.get(1, 0), n.get(2, 0), n.get(3, 0)
    # Sum2 sets per row
    sum2 = {}
    overlap = None
    allsums = set()
    for key, zs in rows.items():
        s2 = set()
        for za, zb in combinations(sorted(zs), 2):
            v = za + zb
            if v in allsums:
                overlap = (key, v)
            s2.add(v)
        if s2 & allsums:
            overlap = (key, sorted(s2 & allsums))
        allsums |= s2
        sum2[key] = s2
    U = 2 * m - 3
    inrange = all(1 <= v <= U for s2 in sum2.values() for v in s2)
    T = len(pts)
    usage = 3 * n3 + n2
    slack_identity = (6 * b + 2 * m - 3 - 2 * T) - (3 * n0 + n1)
    return {
        "box": box, "T": T, "rows_total": 2 * b, "rows_present": len(rows),
        "profile": [n3, n2, n1, n0], "row_max": max(sizes) if sizes else 0,
        "sum2_usage": usage, "sum2_union": len(allsums), "U": U,
        "sum2_disjoint": overlap is None, "sum2_overlap": overlap,
        "sum2_in_range": inrange,
        "usage_identity_ok": usage == len(allsums),
        "slack_U_minus_usage": U - len(allsums),
        "slack_identity": slack_identity,
        "slack_identity_ok": (U - len(allsums)) == (6 * b + 2 * m - 3 - 2 * T - 3 * n0 - n1),
        "row_density_lhs": 3 * n0 + n1,
        "row_density_rhs": 6 * b + 2 * m - 3 - 2 * T,
        "row_density_ok": 3 * n0 + n1 <= 6 * b + 2 * m - 3 - 2 * T,
        "k_from_cap": 3 * b + m - 2 - T,
    }


# ---------- main ----------

def main():
    data_dir, wit_dir, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
    report = {"tool": "verify_capk_profile_count.py", "sections": {}}

    # --- Section A: brute force vs theorem ---
    secA = {"grid": "b=1..12, m=b+2..3b+4, k=0..8",
            "modes": "quadruple loop b<=8; exhaustive (n3,n2) double loop b=9..12",
            "cells_checked": 0, "mismatches": [], "generic_cells": 0,
            "generic_mismatches": []}
    for b in range(1, 13):
        mode = "quad" if b <= 8 else "double"
        for m in range(b + 2, 3 * b + 5):
            for k in range(0, 9):
                bf = brute_profiles(b, m, k, mode)
                th = theorem_profiles(b, m, k)
                ok_set = sorted(bf) == sorted(th)
                ok_count = len(bf) == len(exact_points(b, m, k))
                cell = {"b": b, "m": m, "k": k, "n_brute": len(bf),
                        "n_theorem": len(th), "set_equal": ok_set}
                if not (ok_set and ok_count):
                    secA["mismatches"].append(cell)
                if generic_domain(b, m, k):
                    secA["generic_cells"] += 1
                    if len(bf) != generic_count(k):
                        secA["generic_mismatches"].append(cell)
                secA["cells_checked"] += 1
    secA["verdict"] = ("PASS" if not secA["mismatches"]
                       and not secA["generic_mismatches"] else "FAIL")
    report["sections"]["A_brute_vs_theorem"] = secA

    # --- Section B: published data cross-checks ---
    secB = {"files": {}, "mismatches": []}

    def check_scan(fname, key_box="box", key_T="T", key_profiles="profiles"):
        path = os.path.join(data_dir, fname)
        if not os.path.exists(path):
            secB["files"][fname] = "MISSING"
            return
        d = json.load(open(path))
        cells = d["cells"]
        checked = 0
        bad = []
        for c in cells:
            _, b, m = c[key_box]
            T = c[key_T]
            k = (3 * b + m - 2) - T
            profs = c[key_profiles]
            plist = []
            for pr in profs:
                if isinstance(pr, dict):
                    plist.append((pr["n3"], pr["n2"], pr["n1"], pr["n0"]))
                else:
                    plist.append(tuple(pr[0:4]) if isinstance(pr, list) else tuple(pr["profile"][0:4]))
            # every published profile must satisfy the rewritten Sum2 constraint
            for (n3, n2, n1, n0) in plist:
                if 3 * n0 + n1 > 2 * k + 1:
                    bad.append({"cell": c[key_box], "T": T, "k": k,
                                "profile": [n3, n2, n1, n0],
                                "why": "3n0+n1 > 2k+1"})
            th = sorted(theorem_profiles(b, m, k))
            if sorted(plist) != th:
                bad.append({"cell": c[key_box], "T": T, "k": k,
                            "n_published": len(plist), "n_theorem": len(th),
                            "why": "profile set differs from theorem"})
            gen = generic_domain(b, m, k)
            if gen and len(plist) != generic_count(k):
                bad.append({"cell": c[key_box], "T": T, "k": k,
                            "n": len(plist), "generic_expected": generic_count(k),
                            "why": "generic count mismatch"})
            checked += 1
        secB["files"][fname] = {"cells": checked, "bad": len(bad)}
        for x in bad:
            secB["mismatches"].append({"file": fname, **x})

    check_scan("profile_scan27.json")
    check_scan("profile_scan27_inter.json")
    check_scan("profile_scan_b8b9.json")
    check_scan("profile_scan_r28.json")

    # verify_cap_profile_thm.json (k=0) / verify_capm1_profile_thm.json (k=1)
    for fname, kfixed in [("verify_cap_profile_thm.json", 0),
                          ("verify_capm1_profile_thm.json", 1)]:
        path = os.path.join(data_dir, fname)
        if not os.path.exists(path):
            secB["files"][fname] = "MISSING"
            continue
        d = json.load(open(path))
        checked = 0
        bad = []
        for c in d["cells"]:
            b, m, T = c["b"], c["m"], c["T"]
            k = (3 * b + m - 2) - T
            if k != kfixed:
                bad.append({"b": b, "m": m, "why": "k != expected"})
            plist = []
            for pr in c["profiles"]:
                prof = pr["profile"] if isinstance(pr, dict) else pr
                plist.append(tuple(prof[0:4]))
            for (n3, n2, n1, n0) in plist:
                if 3 * n0 + n1 > 2 * k + 1:
                    bad.append({"b": b, "m": m, "profile": [n3, n2, n1, n0],
                                "why": "3n0+n1 > 2k+1"})
            th = sorted(theorem_profiles(b, m, k))
            if sorted(plist) != th:
                bad.append({"b": b, "m": m, "n_published": len(plist),
                            "n_theorem": len(th), "why": "profile set differs"})
            if generic_domain(b, m, k) and len(plist) != generic_count(k):
                bad.append({"b": b, "m": m, "n": len(plist), "why": "generic count"})
            checked += 1
        secB["files"][fname] = {"cells": checked, "bad": len(bad)}
        for x in bad:
            secB["mismatches"].append({"file": fname, **x})

    secB["verdict"] = "PASS" if not secB["mismatches"] else "FAIL"
    report["sections"]["B_published_crosscheck"] = secB

    # --- Section C: witnesses / warm states ---
    secC = {"files": {}, "mismatches": [], "quads_checked_total": 0,
            "safe_files": 0, "unsafe_files": 0, "unsafe_records": []}
    wfiles = sorted(os.listdir(wit_dir))
    extra = os.path.join(data_dir, "greedy_2_7_8_T26_warm.json")
    paths = [os.path.join(wit_dir, f) for f in wfiles]
    if os.path.exists(extra):
        paths.append(extra)
    for path in paths:
        fname = os.path.basename(path)
        try:
            d = json.load(open(path))
        except Exception as e:
            secC["files"][fname] = {"error": "json: %s" % e}
            continue
        box = d["box"]
        if "witness" not in d:
            secC["files"][fname] = {"skipped": "no witness array (metadata record)"}
            continue
        ids = d["witness"]
        a, b, m = box
        pts = [(i % a, (i // a) % b, i // (a * b)) for i in ids]
        if len(set(pts)) != len(pts):
            secC["mismatches"].append({"file": fname, "why": "duplicate points"})
            continue
        safe, badquad = witness_safe(pts)
        ana = analyze(box, ids)
        secC["quads_checked_total"] += len(pts) * (len(pts) - 1) * (len(pts) - 2) * (len(pts) - 3) // 24
        entry = {"box": box, "T": ana["T"], "safe": safe,
                 "row_max": ana["row_max"], "profile": ana["profile"],
                 "sum2_disjoint": ana["sum2_disjoint"],
                 "sum2_in_range": ana["sum2_in_range"],
                 "usage_identity_ok": ana["usage_identity_ok"],
                 "slack_identity_ok": ana["slack_identity_ok"],
                 "row_density_lhs": ana["row_density_lhs"],
                 "row_density_rhs": ana["row_density_rhs"],
                 "row_density_ok": ana["row_density_ok"],
                 "slack_U_minus_usage": ana["slack_U_minus_usage"],
                 "k_from_cap": ana["k_from_cap"]}
        secC["files"][fname] = entry
        # (C) is a theorem about SAFE sets. Warm states (SA warm starts) are
        # not certified safe; they are recorded but excluded from the (C)
        # verdict. Their empirical inequality status is kept as an observation.
        if safe:
            secC["safe_files"] += 1
            if ana["row_max"] > 3:
                secC["mismatches"].append({"file": fname, "why": "row size > 3 (K1759)"})
            if not ana["sum2_disjoint"]:
                secC["mismatches"].append({"file": fname, "why": "Sum2 overlap (K1848)",
                                           "overlap": ana["sum2_overlap"]})
            if not ana["sum2_in_range"]:
                secC["mismatches"].append({"file": fname, "why": "Sum2 out of [1,2m-3]"})
            if not ana["usage_identity_ok"]:
                secC["mismatches"].append({"file": fname, "why": "usage != |union Sum2|"})
            if not ana["slack_identity_ok"]:
                secC["mismatches"].append({"file": fname, "why": "slack identity fails"})
            if not ana["row_density_ok"]:
                secC["mismatches"].append({"file": fname, "why": "row-density inequality fails"})
        else:
            secC["unsafe_files"] += 1
            secC["unsafe_records"].append({
                "file": fname, "why": "forbidden quad",
                "quad": [list(p) for p in badquad],
                "still_satisfies_row_density": bool(ana["row_density_ok"]),
                "still_satisfies_slack_identity": bool(ana["slack_identity_ok"]),
                "still_sum2_disjoint": bool(ana["sum2_disjoint"])})
    secC["files_checked"] = len(secC["files"])
    secC["safe_files"] = secC.get("safe_files", 0)
    secC["unsafe_files"] = secC.get("unsafe_files", 0)
    secC["unsafe_records"] = secC.get("unsafe_records", [])
    secC["unsafe_all_still_satisfy_inequality"] = all(
        r["still_satisfies_row_density"] for r in secC["unsafe_records"])
    secC["verdict"] = "PASS" if not secC["mismatches"] else "FAIL"
    report["sections"]["C_witness_rowdensity"] = secC

    # --- Section D: boundary census ---
    census = {"b_range": [1, 12], "k_range": [0, 8], "m_range": "1..3b+6",
              "table": []}
    for b in range(1, 13):
        for k in range(0, 9):
            row = {"b": b, "k": k, "m_counts": {}, "generic_domain": None}
            lo, hi = b + 2 + k, 3 * b - 3 * k
            row["generic_domain"] = [lo, hi] if lo <= hi else None
            for m in range(1, 3 * b + 7):
                cnt = len(exact_points(b, m, k))
                if cnt or generic_domain(b, m, k):
                    row["m_counts"][str(m)] = cnt
            census["table"].append(row)
    with open(os.path.join(out_dir, "capk_boundary_census.json"), "w") as f:
        json.dump(census, f, indent=1)
    report["sections"]["D_census"] = {
        "file": "capk_boundary_census.json",
        "rows": len(census["table"]),
        "note": "exact N(b,m,k) for all b=1..12, k=0..8, m=1..3b+6 (0 entries omitted outside generic domain)"}

    # --- Section E: closed forms ---
    secE = {"k_range": [0, 60], "mismatches": []}
    for k in range(0, 61):
        if not (generic_count(k) == sum_formula(k) == quasi(k)):
            secE["mismatches"].append({"k": k, "floor": generic_count(k),
                                       "sum": sum_formula(k), "quasi": quasi(k)})
    # generic-domain independence: for k=4 (N=22), all (b,m) in domain give 22
    k = 4
    seen = set()
    for b in range(1, 40):
        for m in range(1, 120):
            if generic_domain(b, m, k):
                seen.add(len(exact_points(b, m, k)))
    secE["generic_independence_k4"] = sorted(seen)
    secE["verdict"] = ("PASS" if not secE["mismatches"] and secE["generic_independence_k4"] == [generic_count(4)] else "FAIL")
    report["sections"]["E_closed_forms"] = secE

    # --- Section F: boundary reduction (BR) ---
    secF = {"collapse_checks": 0, "mismatches": [], "domain_checks": 0,
            "side_fact_checks": 0}
    for b in range(1, 13):
        for k in range(0, 9):
            for m in range(1, 3 * b + 7):
                exact = len(exact_points(b, m, k))
                if m <= 3 * b - 3 * k:
                    f = max(0, b + 2 + k - m)
                    if exact != A_count(k, f):
                        secF["mismatches"].append(
                            {"b": b, "m": m, "k": k, "side": "below",
                             "exact": exact, "A": A_count(k, f)})
                    secF["collapse_checks"] += 1
                if m >= b + 2 + k:
                    e = max(0, m - (3 * b - 3 * k))
                    if exact != B_count(k, e):
                        secF["mismatches"].append(
                            {"b": b, "m": m, "k": k, "side": "above",
                             "exact": exact, "B": B_count(k, e)})
                    secF["collapse_checks"] += 1
    # domain consistency: A(k,0) = B(k,0) = N(k)
    for k in range(0, 61):
        ok = (A_count(k, 0) == generic_count(k) and B_count(k, 0) == generic_count(k))
        secF["domain_checks"] += 1
        if not ok:
            secF["mismatches"].append(
                {"k": k, "side": "domain", "A0": A_count(k, 0),
                 "B0": B_count(k, 0), "N": generic_count(k)})
    # side facts: A(k,f) = 0 for f >= 2k+2; B(k,e) >= 1 iff e <= 4k+2
    for k in range(0, 11):
        for f in range(0, 2 * k + 4):
            secF["side_fact_checks"] += 1
            if f >= 2 * k + 2 and A_count(k, f) != 0:
                secF["mismatches"].append({"k": k, "side": "A support", "f": f})
        for e in range(0, 4 * k + 4):
            secF["side_fact_checks"] += 1
            if (B_count(k, e) >= 1) != (e <= 4 * k + 2):
                secF["mismatches"].append({"k": k, "side": "B support", "e": e})
    # A/B tables for k=0..8 (census collapse artifact)
    tables = {}
    for k in range(0, 9):
        tables[str(k)] = {
            "A": {str(f): A_count(k, f) for f in range(0, 2 * k + 3)},
            "B": {str(e): B_count(k, e) for e in range(0, 4 * k + 4)},
        }
    with open(os.path.join(out_dir, "capk_boundary_AB_tables.json"), "w") as f:
        json.dump({"k_range": [0, 8],
                   "note": "A(k,f) = #{(p,q)>=0: 3p+q<=2k+1, 2p+q>=f} (m below domain, f=b+2+k-m); B(k,e) = #{(p,q)>=0: 3p+q<=2k+1, 3p+2q<=4k+2-e} (m above domain, e=m-(3b-3k)); N(b,m,k)=A for m<=3b-3k, =B for m>=b+2+k, =N(k)=A(k,0)=B(k,0) on the domain",
                   "tables": tables}, f, indent=1)
    secF["verdict"] = "PASS" if not secF["mismatches"] else "FAIL"
    report["sections"]["F_boundary_reduction"] = secF

    # --- Section G: branch-side parametrization + boundary reduction ---
    # (BR2) For the branch value T = 2b+2m-3-k (K1874 part A), with the
    # generic domain ceil((3k+3)/2) <= m <= floor((2b+3-k)/2) (nonempty iff
    # b >= 2k):
    #   - if m <= floor((2b+3-k)/2)  (n1 >= 0 is automatic on this range):
    #       M(b,m,k) = Bp(k, m) := #{(n3,s) >= 0 : n3+s <= k, 3n3+s <= 2m-3}
    #     — independent of b.
    #   - if m >= ceil((3k+3)/2)  (n2 >= 0 is implied by the triangle):
    #       M(b,m,k) = Ap(k, m-b) := #{(n3,s) >= 0 : n3+s <= k,
    #                                  3n3+2s >= 2(m-b)-3+k}
    #     — depends only on k and m-b.
    #   - on the domain both give the triangle count (k+1)(k+2)/2.
    # Proof: n1 = 2b-2m+3-k+3n3+2s >= 2b-2m+3-k >= 0 iff m <= (2b+3-k)/2;
    # n2: 3n3+s <= 3(n3+s) <= 3k <= 2m-3 iff m >= (3k+3)/2.
    secG = {"param_cells": 0, "reduction_checks": 0, "domain_checks": 0,
            "mismatches": []}
    for b in range(1, 13):
        for k in range(0, 9):
            for m in range(1, 3 * b + 7):
                bp = branch_points(b, m, k)
                bb = branch_brute(b, m, k)
                profs = sorted(set(branch_profile(b, m, k, n3, s) for (n3, s) in bp))
                if sorted(bb) != profs or len(bp) != len(profs):
                    secG["mismatches"].append(
                        {"b": b, "m": m, "k": k, "side": "parametrization",
                         "brute": len(bb), "param": len(profs)})
                secG["param_cells"] += 1
                lo = -((-(3 * k + 3)) // 2)  # ceil((3k+3)/2)
                hi = (2 * b + 3 - k) // 2    # floor((2b+3-k)/2)
                if b >= 2 * k:
                    if m <= hi:
                        if len(bp) != branch_below_count(k, m):
                            secG["mismatches"].append(
                                {"b": b, "m": m, "k": k, "side": "below",
                                 "got": len(bp), "Bp": branch_below_count(k, m)})
                        secG["reduction_checks"] += 1
                    if m >= lo:
                        if len(bp) != branch_above_count(k, m - b):
                            secG["mismatches"].append(
                                {"b": b, "m": m, "k": k, "side": "above",
                                 "got": len(bp),
                                 "Ap": branch_above_count(k, m - b)})
                        secG["reduction_checks"] += 1
                    if lo <= m <= hi:
                        tri = (k + 1) * (k + 2) // 2
                        if len(bp) != tri:
                            secG["mismatches"].append(
                                {"b": b, "m": m, "k": k, "side": "domain",
                                 "got": len(bp), "tri": tri})
                        secG["domain_checks"] += 1
    # domain consistency Ap = Bp = triangle for k=0..30 (via a b large enough)
    for k in range(0, 31):
        b = 2 * k + 4
        lo = -((-(3 * k + 3)) // 2)  # ceil((3k+3)/2)
        hi = (2 * b + 3 - k) // 2
        m = lo  # in-domain probe point (lo <= hi for b = 2k+4)
        if not (lo <= m <= hi):
            secG["mismatches"].append({"k": k, "side": "domain-probe",
                                       "lo": lo, "m": m, "hi": hi})
            continue
        tri = (k + 1) * (k + 2) // 2
        if not (branch_below_count(k, m) == tri
                and branch_above_count(k, m - b) == tri):
            secG["mismatches"].append(
                {"k": k, "side": "domain-consistency",
                 "Bp": branch_below_count(k, m),
                 "Ap": branch_above_count(k, m - b), "tri": tri})
    secG["verdict"] = "PASS" if not secG["mismatches"] else "FAIL"
    report["sections"]["G_branch_boundary_reduction"] = secG

    report["overall_verdict"] = ("PASS" if all(
        s.get("verdict") == "PASS" for s in report["sections"].values()
        if isinstance(s, dict) and "verdict" in s) else "FAIL")

    with open(os.path.join(out_dir, "verify_capk_profile_count.json"), "w") as f:
        json.dump(report, f, indent=1)
    with open(os.path.join(out_dir, "witness_rowdensity_check.json"), "w") as f:
        json.dump(report["sections"]["C_witness_rowdensity"], f, indent=1)

    print(json.dumps({
        "A": {kk: secA[kk] for kk in ("cells_checked", "mismatches", "generic_cells", "generic_mismatches", "verdict")},
        "B": {"files": secB["files"], "n_mismatches": len(secB["mismatches"]), "verdict": secB["verdict"]},
        "C": {"files_checked": secC["files_checked"], "n_mismatches": len(secC["mismatches"]),
              "quads_checked_total": secC["quads_checked_total"], "verdict": secC["verdict"]},
        "E": secE,
        "overall": report["overall_verdict"]}, indent=1))


if __name__ == "__main__":
    main()
