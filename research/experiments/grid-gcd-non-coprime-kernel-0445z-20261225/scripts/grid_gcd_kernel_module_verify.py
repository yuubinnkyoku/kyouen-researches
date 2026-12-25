#!/usr/bin/env python3
"""
grid_gcd_kernel_module_verify.py — full F_2[x]-module classification of the
kernel of the grid-sum map mu (any k >= 2, any factor lengths, any parity).

**Theorem (K3239 candidate)**: per irreducible phi, with
v_r := val_phi(cof_r) = val_phi((x^{n_r}+1)/g_r) and W := max_r v_r,

    K^phi  ~=  ⊕_{r != r*} F_2[x]/(phi^{v_r})      (r* any argmax of v)

i.e. the invariant factors of the phi-primary part of K are the multiset
{v_r} with ONE maximum entry removed — for ARBITRARY unit weights h'_r.
Globally:  K ~= ⊕_phi ⊕_{r != r*(phi)} F_2[x]/(phi^{v_{phi,r}}).

Proof (kit README, section "Module classification"): only unit-ness of the
weights is used, so the isomorphism class depends on the weights only
through the valuations v_r.

Checks (all exact, no sampling):
  M0  kernel basis is contained in ker(mu) and dim K = Σ dim C_r − deg L
      (completeness via rank-nullity + K3238 T2).
  M1  per-phi invariant factors from the empirical order spectrum
      dim{c ∈ K : phi^j c = 0} == predicted multiset {v_r : r != argmax}
      (one max removed).
  M2  ann(K) = prod_phi phi^{u_phi}, u_phi = max of the multiset {v_r}
      with one max removed (the second-largest value).
  M3  ord(tau|_K) = lcm_phi ord(x mod phi^{u_phi}), both computed exactly.
  M4  K cyclic <=> dim K == deg ann(K) (structure theorem), and the
      prediction: cyclic <=> every phi divides cof_r with v>0 for at most
      two factors r.  (k=2 always cyclic -> K3238 T3; k>=3 identical
      factors never cyclic when cof != 1.)

Deterministic, stdlib only. Reuses grid_gcd_kernel_verify.py (sibling).
"""

import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grid_gcd_kernel_verify as B  # noqa: E402
from grid_gcd_kernel_verify import (  # noqa: E402
    Case, factor_xn_plus_1, gf2_rref, gf2_nullspace, pmod, pmul, pdeg,
    plcm, ann_of_element, ord_x_mod, pval, ppow)


def kernel_basis(case):
    # dependency vectors c with sum c_i row_i = 0 (orthogonal complement of
    # the column space in F_2^{dim_domain})
    cols = []
    for j in range(case.N):
        c = 0
        for i, row in enumerate(case.rows):
            if (row >> j) & 1:
                c |= 1 << i
        if c:
            cols.append(c)
    return gf2_nullspace(cols, case.dim_domain)


def ambient_vector(case, comps):
    # concatenated ambient bitvector: component r occupies bits
    # [off_r, off_r + n_r)
    v = 0
    off = 0
    for c, n in zip(comps, case.n_tuple):
        v |= (c << off)
        off += n
    return v


def mult_by(comps, f, case):
    return [pmod(pmul(c, f), xn) for c, xn in zip(comps, case.xn1)]


def order_spectrum(case, null):
    # empirical invariant factors per phi via dim{c in K : phi^j c = 0}
    dimK = len(null)
    basis_comps = [case.comps_from_domvec(dv) for dv in null]
    phis = {}
    for n in case.n_tuple:
        for p, e in factor_xn_plus_1(n):
            phis[p] = max(phis.get(p, 0), e)
    out = {}
    for phi in sorted(phis):
        dphi = pdeg(phi)
        m = phis[phi]
        vs = [pval(case.cof[r], phi) for r in range(case.k)]
        if sum(1 for v in vs if v > 0) < 2:
            out[phi] = {"v": vs, "emp": [], "pred": [], "m": m}
            continue
        jmax = m
        ds = []
        for j in range(0, jmax + 1):
            fj = 1
            for _ in range(j):
                fj = pmul(fj, phi)
            # rank of alpha -> sum alpha_i * ambient(mult(basis_i, phi^j))
            imgs = [ambient_vector(case, mult_by(bc, fj, case))
                    for bc in basis_comps]
            rref, _ = gf2_rref(imgs, sum(case.n_tuple))
            rank = len(rref)
            ds.append(dimK - rank)
        # ds[j] = deg * sum_i min(j, c_i)  (NOT #{c_i <= j}: an element of
        # F_2[x]/(phi^{c_i}) is killed by phi^j iff its valuation is
        # >= c_i - j, i.e. it lies in the ideal (phi^{c_i-j}), dim min(j,c_i))
        # => #{c_i >= j} = (ds[j]-ds[j-1])/deg, and multiplicity of the
        # invariant factor value j is g[j] - g[j+1].
        g = [0] * (jmax + 2)
        for j in range(1, jmax + 1):
            g[j] = (ds[j] - ds[j - 1]) // dphi
        emp = [g[j] - g[j + 1] for j in range(1, jmax + 1)]
        pred_vs = sorted(vs, reverse=True)[1:]  # remove one max
        pred_hist = [0] * jmax
        for v in pred_vs:
            if 1 <= v <= jmax:
                pred_hist[v - 1] += 1
        out[phi] = {"v": vs, "emp": emp, "pred": pred_hist, "m": m}
    return out


def predicted_ann(case):
    # ann(K) = prod_phi phi^{u_phi}, u = multiset v minus one max
    phis = set()
    for n in case.n_tuple:
        for p, _ in factor_xn_plus_1(n):
            phis.add(p)
    A = 1
    u_by_phi = {}
    for phi in sorted(phis):
        vs = [pval(case.cof[r], phi) for r in range(case.k)]
        u = sorted(vs, reverse=True)[1] if len(vs) >= 2 else 0
        u_by_phi[phi] = u
        if u > 0:
            A = pmul(A, ppow(phi, u))
    return A, u_by_phi


def check_module(n_tuple, g_tuple):
    case = Case(n_tuple, g_tuple)
    null = kernel_basis(case)
    dimK = len(null)
    ck = {}
    ok = True

    def rec(name, cond):
        nonlocal ok
        ck[name] = bool(cond)
        ok = ok and bool(cond)

    # M0: basis in kernel + dim formula (completeness)
    pred = B.predicted(case)
    good = all(case.mu(case.comps_from_domvec(dv)) == 0 for dv in null)
    rec("M0_kernel_basis", good and dimK == pred["dimK"])

    spec = order_spectrum(case, null)
    rec("M1_invariant_factors",
        all(d["emp"] == d["pred"] for d in spec.values()))

    A_pred, u_by_phi = predicted_ann(case)
    annK = 1
    for dv in null:
        annK = plcm(annK, ann_of_element(case.comps_from_domvec(dv), case))
    rec("M2_annK", annK == A_pred or (dimK == 0 and A_pred == 1))

    # M3: order of tau on K = lcm of ord(x mod ann(b_i)); predicted from u
    emp_ord = 1
    for dv in null:
        comps = case.comps_from_domvec(dv)
        if all(c == 0 for c in comps):
            continue
        o = ord_x_mod(ann_of_element(comps, case), case.N)
        if o is None:
            emp_ord = None
            break
        emp_ord = emp_ord * o // math.gcd(emp_ord, o)
    if dimK == 0:
        emp_ord = 1
    pred_ord = 1
    for phi, u in u_by_phi.items():
        if u > 0:
            o = ord_x_mod(ppow(phi, u), case.N)
            if o is None:
                pred_ord = None
                break
            pred_ord = pred_ord * o // math.gcd(pred_ord, o)
    rec("M3_tau_order", emp_ord is not None and pred_ord is not None
        and emp_ord == pred_ord)

    # M4: cyclic <=> dim K == deg ann(K); prediction per-phi
    cyclic_emp = (dimK == 0) or (dimK == pdeg(annK))
    pred_cyclic = (dimK == 0) or all(
        sum(1 for v in d["v"] if v > 0) <= 2 for d in spec.values())
    rec("M4_cyclic", cyclic_emp == pred_cyclic)

    return {"n": list(n_tuple), "g": [hex(g) for g in g_tuple],
            "dimK": dimK, "annK_deg": pdeg(annK),
            "tau_order": emp_ord, "cyclic": cyclic_emp,
            "checks": ck, "ok": ok}


# ------------------------------------------------------------------- census

K2_SAMPLE = [
    (3, 3), (3, 6), (4, 4), (6, 6), (3, 9), (4, 8), (2, 4), (12, 12),
    (3, 4),  # coprime control
    (16, 16), (16, 8), (16, 4), (2, 16), (8, 8), (9, 9), (10, 10), (7, 7),
]

KGE3_TUPLES = [
    (3, 3, 3), (3, 3, 5), (3, 3, 6), (3, 3, 9), (3, 3, 15),
    (3, 6, 6), (6, 6, 6), (4, 4, 3), (4, 4, 4), (4, 4, 8),
    (2, 2, 2), (2, 2, 4), (2, 4, 4), (2, 4, 8),
    (5, 5, 5), (5, 5, 10), (3, 5, 15), (4, 6, 9), (6, 9, 10),
    (3, 4, 5), (8, 9, 5),  # coprime controls
    (12, 12, 3), (12, 4, 6), (8, 8, 3), (16, 8, 4), (9, 9, 9),
    (10, 10, 10), (7, 7, 7), (6, 6, 12), (4, 4, 12), (5, 10, 10),
    (2, 6, 6), (2, 3, 6), (2, 2, 6), (3, 6, 12), (4, 6, 6), (2, 8, 8),
    (4, 4, 16), (8, 8, 8),
    (3, 3, 3, 3), (2, 2, 2, 2), (3, 3, 3, 5), (2, 4, 4, 3),  # k=4
    (4, 4, 4, 4), (6, 6, 3, 3), (2, 2, 2, 6), (4, 4, 3, 3), (12, 3, 3, 3),
    (3, 3, 3, 3, 3), (2, 2, 2, 2, 2), (4, 4, 4, 4, 4),  # k=5
    (2, 2, 2, 2, 2, 2), (3, 3, 3, 3, 3, 3),  # k=6
]


def census():
    import itertools
    tuples = []
    for pr in K2_SAMPLE:
        d1, d2 = B.all_divisors(pr[0]), B.all_divisors(pr[1])
        for g1 in d1:
            for g2 in d2:
                tuples.append(((pr[0], pr[1]), (g1, g2)))
    for tup in KGE3_TUPLES:
        dl = [B.all_divisors(n) for n in tup]
        for gs in itertools.product(*dl):
            tuples.append((tup, gs))
    return tuples


def main():
    t0 = time.time()
    tuples = census()
    ncombos = 0
    nfail = 0
    fails = []
    counter = {}
    cyclic_stats = {"cyclic": 0, "noncyclic": 0, "k2_noncyclic": 0}
    per_tuple = {}
    for tup, gs in tuples:
        r = check_module(tup, gs)
        ncombos += 1
        for c, v in r["checks"].items():
            counter[c] = counter.get(c, 0) + (1 if v else 0)
            if not v:
                counter["FAIL_" + c] = counter.get("FAIL_" + c, 0) + 1
                fails.append({"n": list(tup), "g": [hex(g) for g in gs],
                              "checks": r["checks"]})
        if not r["ok"]:
            nfail += 1
        if r["dimK"] > 0:
            key = "cyclic" if r["cyclic"] else "noncyclic"
            cyclic_stats[key] += 1
            if len(tup) == 2 and not r["cyclic"]:
                cyclic_stats["k2_noncyclic"] += 1
        agg = per_tuple.setdefault(tup, {"n": list(tup), "combos": 0,
                                         "fails": 0})
        agg["combos"] += 1
        agg["fails"] += 0 if r["ok"] else 1
    elapsed = time.time() - t0
    out = {
        "meta": {
            "script": "grid_gcd_kernel_module_verify.py",
            "session": "2026-12-25 0445z fastlane (addendum)",
            "theorem": "K ≅ ⊕_phi ⊕_{r != r*(phi)} F_2[x]/(phi^{v_{phi,r}})",
            "claims": ["M0 kernel basis + dim formula",
                       "M1 invariant factors (sum-minus-max, module level)",
                       "M2 ann(K) = prod phi^{second-max v}",
                       "M3 tau-order closed form",
                       "M4 cyclic <=> per-phi at most 2 nonzero v"],
            "combos": ncombos,
            "fail": nfail,
            "elapsed_sec": round(elapsed, 3),
            "result": "ALL PASS" if nfail == 0 else f"FAIL {nfail}",
        },
        "check_counter": dict(sorted(counter.items())),
        "cyclic_stats": cyclic_stats,
        "per_tuple": [per_tuple[k] for k in sorted(per_tuple.keys())],
        "fails": fails[:100],
    }
    path = sys.argv[1] if len(sys.argv) > 1 else \
        "outputs/grid_gcd_kernel_module_verify.json"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(f"combos={ncombos} fail={nfail} elapsed={elapsed:.1f}s")
    for c in sorted(counter):
        if c.startswith("FAIL"):
            print(" ", c, counter[c])
    print("RESULT:", out["meta"]["result"])


if __name__ == "__main__":
    main()
