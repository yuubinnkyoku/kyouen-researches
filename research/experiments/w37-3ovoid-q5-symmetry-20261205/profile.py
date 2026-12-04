"""Which m is the known odd-m example, and what is its line profile?

At q=5, m=3 and (q+1)/2 = 3 coincide: the stored 3-ovoid of W(3,5) is exactly
the HEMISYSTEM case.  That is why it is odd there -- q = 5 is 1 mod 4, so
(q+1)/2 is odd.  At q=7 the hemisystem value is (q+1)/2 = 4, so m=3 is NOT the
hemisystem case and the q=5 witness is no evidence for it.

We record the profile on non-isotropic lines and check the two identities that
any m-ovoid must satisfy, as a calibration of the same checks in derive.py.
"""
import json
import os
from itertools import product

from recon import geometry, Q, canon

q = Q


def main():
    pts, idx, lines, B = geometry()
    n_lines_total = (q*q + 1) * (q*q + q + 1)
    iso = {frozenset(L) for L in lines}
    all_lines = set()
    for i, p in enumerate(pts):
        for r in pts[i+1:]:
            coset = frozenset(canon(tuple((r[k] + lam*p[k]) % q for k in range(4)), q) for lam in range(q))
            all_lines.add(coset | {p})
    noniso = [L for L in all_lines if L not in iso]
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
    with open(os.path.join(root, "research/experiments/w35-movoid-class-20261201/independent_intersect/result.json")) as f:
        S3 = json.load(f)["S3_source"]["S3_points"]
    order = sorted({canon(v, q) for v in _vecs(q)})
    S = frozenset(order[i] for i in S3)

    iso_hist = {}
    for L in lines:
        k = len(S & L); iso_hist[k] = iso_hist.get(k, 0) + 1
    hist = {}
    for L in noniso:
        k = len(S & L); hist[k] = hist.get(k, 0) + 1
    m = max(iso_hist)
    nS = len(S)
    s_n = sum(k*v for k, v in hist.items())
    s_c2 = sum(k*(k-1)//2*v for k, v in hist.items())
    pred_n = nS * q*q
    pred_c2 = nS*(nS-1)//2 - len(lines)*m*(m-1)//2
    out = {
        "q": q, "m": m, "hemisystem_value_(q+1)/2": (q+1)//2,
        "is_hemisystem_case": m == (q+1)//2,
        "q_mod_4": q % 4, "hemisystem_value_is_odd": ((q+1)//2) % 2 == 1,
        "|S|": nS, "n_isotropic_lines": len(lines),
        "iso_histogram": iso_hist,
        "n_nonisotropic_lines": len(noniso),
        "expected_nonisotropic_lines": q*q*(q*q+1),
        "noniso_histogram": hist,
        "sum_n": s_n, "predicted_sum_n": pred_n, "sum_n_ok": s_n == pred_n,
        "sum_C2": s_c2, "predicted_sum_C2": pred_c2, "sum_C2_ok": s_c2 == pred_c2,
        "a": hist.get(0, 0), "b": hist.get(1, 0), "c": hist.get(2, 0), "d": hist.get(3, 0),
        "a_eq_n6": hist.get(0, 0) == hist.get(2*m, 0),
        "b_eq_n5": hist.get(1, 0) == hist.get(2*m-1, 0),
        "c_eq_n4": hist.get(2, 0) == hist.get(2*m-2, 0),
        "count_check": 2*hist.get(0,0) + 2*hist.get(1,0) + 2*hist.get(2,0) + hist.get(3,0) == len(noniso),
    }
    print(json.dumps(out, indent=1))
    os.makedirs("output", exist_ok=True)
    with open("output/profile.json", "w") as f:
        json.dump(out, f, indent=1)


def _vecs(q):
    return [v for v in product(range(q), repeat=4) if any(v)]


if __name__ == "__main__":
    main()
