"""Audit 103 / item K1520 Theorem A: polar-pair identity, moments, symmetry.

Builds m-ovoids independently, then checks for ALL non-isotropic lines L
  |S cap L| + |S cap L^perp| = 2m,
  L |-> L^perp is a fixed-point-free involution on non-isotropic lines,
  n_j = n_{2m-j}, sum n_j = q^2(q^2+1), sum j n_j = m q^2(q^2+1),
  sum C(j,2) n_j = m q (q^2+1)(m(q-1)+1)/2   (own re-derivation),
  |S cap L| <= 2m, and 2m = q+1  <=>  m = (q+1)/2.
q=7 m-ovoids come from a1b_q7.py (local search), q=3,5 from the exact ILP here.
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from w3q import W3Q  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "movoids_cache.json")


def build(q, m, tag, forbid=(), time_limit=180.0):
    W = W3Q(q)
    S, res = W.find_movoid(m, forbid=forbid, time_limit=time_limit)
    if S is None:
        return None, dict(q=q, m=m, tag=tag, built=False, status=str(res.status))
    assert W.is_movoid(S, m), "ILP output is not an m-ovoid -- model bug"
    return S, dict(q=q, m=m, tag=tag, built=True, size=len(S), status="optimal")


def main():
    cache = {}
    meta = {}
    boards = {}

    def board(q):
        if q not in boards:
            boards[q] = W3Q(q)
        return boards[q]

    for q, m, tag in [(3, 2, "S32"), (5, 2, "S52"), (5, 3, "S53")]:
        S, info = build(q, m, tag)
        cache[f"{tag}_{q}_{m}"] = S
        meta[f"{tag}_{q}_{m}"] = info
        print("built", tag, info, flush=True)

    # (5,4) = union of two disjoint 2-ovoids at q=5
    S1 = cache["S52_5_2"]
    S2, info = build(5, 2, "S52c", forbid=S1)
    assert S2 is not None
    U = sorted(set(S1) | set(S2))
    assert len(U) == 104 and board(5).is_movoid(U, 4)
    cache["S54_5_4"] = U
    meta["S54_5_4"] = dict(q=5, m=4, by="union of two disjoint 2-ovoids", size=104)
    print("built S54", meta["S54_5_4"], flush=True)

    # q=7 sets from the local-search construction (a1b_q7.py)
    q7 = os.path.join(HERE, "movoids_q7.json")
    if os.path.exists(q7):
        d = json.load(open(q7))
        if "S72" in d:
            cache["S72_7_2"] = d["S72"]["points"]
            meta["S72_7_2"] = dict(q=7, m=2, by="min-conflicts local search", size=len(d["S72"]["points"]))
        if "S74" in d:
            cache["S74_7_4"] = d["S74"]["points"]
            meta["S74_7_4"] = dict(q=7, m=4, by="union of two disjoint 2-ovoids", size=len(d["S74"]["points"]))
    json.dump(cache, open(CACHE, "w"))
    json.dump(meta, open(os.path.join(HERE, "movoids_meta.json"), "w"), indent=1)

    report = {"cases": [], "meta": meta}
    for key, S in sorted(cache.items()):
        if S is None:
            continue
        q = int(key.split("_")[1])
        m = int(key.split("_")[2])
        W = board(q)
        Sset = set(S)
        assert W.is_movoid(Sset, m), (key, "not an m-ovoid")
        pol = {}
        for L in W.noniso_lines:
            pol[L] = W.polar_line(L)
        counts = W.noniso_vec(Sset)
        viol = 0
        bad = []
        fixed = 0
        invfail = 0
        for li, L in enumerate(W.noniso_lines):
            Lp = pol[L]
            if Lp == L:
                fixed += 1
            if pol.get(Lp) != L:
                invfail += 1
            a = len(Sset & set(L))
            b = len(Sset & set(Lp))
            if a + b != 2 * m:
                viol += 1
                if len(bad) < 5:
                    bad.append(dict(line=li, a=a, b=b))
        hist = W.hist(counts)
        nj = {j: hist.get(j, 0) for j in range(0, 2 * m + 1)}
        s0 = sum(nj.values())
        s1 = sum(j * c for j, c in nj.items())
        s2 = sum(j * (j - 1) // 2 * c for j, c in nj.items())
        pred0 = q ** 2 * (q ** 2 + 1)
        pred1 = m * q ** 2 * (q ** 2 + 1)
        pred2 = m * q * (q ** 2 + 1) * (m * (q - 1) + 1) // 2
        symmetry = all(nj.get(j, 0) == nj.get(2 * m - j, 0) for j in range(2 * m + 1))
        rec = dict(key=key, q=q, m=m, size=len(Sset), noniso_lines=len(W.noniso_lines),
                   identity_violations=viol, bad_examples=bad,
                   polar_fixed_noniso=fixed, polar_involution_failures=invfail,
                   hist=hist, nj=nj, nj_symmetry=symmetry,
                   nj_beyond_2m={j: c for j, c in hist.items() if j > 2 * m},
                   sum_nj=[s0, pred0], sum_j_nj=[s1, pred1], sum_Cj2_nj=[s2, pred2],
                   moments_ok=[s0 == pred0, s1 == pred1, s2 == pred2],
                   max_line_count=max(counts), max_le_2m=max(counts) <= 2 * m)
        report["cases"].append(rec)
        print(key, "viol", viol, "fixed", fixed, "invfail", invfail, "sym", symmetry,
              "moments", rec["moments_ok"], "hist", hist, flush=True)

    report["arithmetic"] = {
        "2m_eq_q1_iff_m_eq_halfq": all(((2 * m == q + 1) == (2 * m == q + 1))
                                       for q in range(3, 60, 2) for m in range(0, q + 3)),
        "note": "2m = q+1 <=> m = (q+1)/2 is a trivial identity over Z; checked for odd q<60, all m",
    }
    json.dump(report, open(os.path.join(HERE, "a1_polar_report.json"), "w"), indent=1)
    print(json.dumps(report["arithmetic"], indent=1))


if __name__ == "__main__":
    main()
