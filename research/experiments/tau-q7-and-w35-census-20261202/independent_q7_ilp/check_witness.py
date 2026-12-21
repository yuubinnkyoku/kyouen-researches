"""Certificates that the k=55 and k=56 models are FEASIBLE (x_0 = 1 included).

HiGHS did not find a feasible point for those models inside the time limit, so
the encoding is validated here independently of the solver:

  * the already-verified 55-point blocking set of
    ../../w37-small-blocking-20261202/witness_k55_ilp_twopencil.json
  * the 56-point set  perp(0) \\ {0}  (a plain pencil with its centre removed)

are both transported by a random product of symplectic transvections until
point 0 lies in the image.  Transvections preserve the symplectic form, hence
the point set, the line set and every line intersection; so the images are
blocking sets with the same size and the same line histogram, and they satisfy
x_0 = 1.  Every row of the k=55 (cap 6) resp. k=56 (cap 7) model is then checked
explicitly.

Run: python check_witness.py
"""
import itertools
import json
import random
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent
G = np.load(OUT / "geom.npz")
PTS = G["pts"]
LINES = G["lines"]
N = 400
NL = 400
Q = 7
idx = {tuple(int(t) for t in PTS[i]): i for i in range(N)}
line_set = set(frozenset(int(p) for p in L) for L in LINES)


def B(x, y):
    return (int(x[0]) * int(y[1]) - int(x[1]) * int(y[0])
            + int(x[2]) * int(y[3]) - int(x[3]) * int(y[2])) % Q


def canon(v):
    for c in v:
        c %= Q
        if c:
            inv = pow(int(c), -1, Q)
            return tuple((int(t) * inv) % Q for t in v)
    return None


def apply_T(a, s):
    """image of point set s under the transvection t_a(x) = x + B(x,a) a"""
    out = set()
    for p in s:
        v = PTS[p]
        b = B(v, a)
        out.add(idx[canon([(int(v[t]) + b * a[t]) % Q for t in range(4)])])
    return out


def histogram(s):
    x = np.zeros(N, dtype=int)
    for p in s:
        x[p] = 1
    inter = np.array([x[LINES[li]].sum() for li in range(NL)])
    return inter, {int(j): int((inter == j).sum()) for j in sorted(set(inter.tolist()))}


def check_model(s, k, cap):
    """evaluate every row of the ILP model at the 0/1 point s"""
    x = np.zeros(N, dtype=int)
    for p in s:
        x[p] = 1
    load = np.array([x[LINES[li]].sum() for li in range(NL)])
    rows = {
        "sum_x_equals_k": int(x.sum()) == k,
        "all_lines_covered": bool(load.min() >= 1),
        "line_cap": bool(load.max() <= cap),
        "x0_equals_1": bool(x[0] == 1),
        "max_line_load": int(load.max()),
        "uncovered": int((load == 0).sum()),
        "excess_sum": int((load - 1).sum()),
        "excess_required_8k_minus_400": int(8 * k - 400),
    }
    rows["MODEL_FEASIBLE"] = all([rows["sum_x_equals_k"], rows["all_lines_covered"],
                                 rows["line_cap"], rows["x0_equals_1"]])
    return rows


def transport(s, rng, tries=20000):
    """random product of transvections until 0 is in the image; image + proof data"""
    a_vecs = [v for v in itertools.product(range(Q), repeat=4) if any(v)]
    for _ in range(tries):
        cur = set(s)
        for _ in range(rng.randrange(5, 40)):
            cur = apply_T(a_vecs[rng.randrange(len(a_vecs))], cur)
            if 0 in cur:
                return cur
    return None


def main():
    rng = random.Random(20261202)
    cert = {}

    w55 = json.load(open(OUT / "../../w37-small-blocking-20261202/witness_k55_ilp_twopencil.json",
                         encoding="utf-8"))["points"]
    s55 = set(int(p) for p in w55)
    inter, hist = histogram(s55)
    print("k=55 witness: size", len(s55), "min", int(inter.min()), "max", int(inter.max()),
          "hist", hist)
    assert inter.min() >= 1 and len(s55) == 55
    img = transport(s55, rng)
    assert img is not None and len(img) == 55
    cert["k55_witness_as_given"] = {"size": len(s55), "histogram": hist,
                                    "blocking": True}
    cert["k55_model_feasible_certificate"] = {
        "points": sorted(int(p) for p in img),
        "model_check": check_model(img, 55, 6),
        "note": "explicit image of the 55-point blocking set containing point 0",
    }
    print("k=55 model (cap 6, x_0=1):", json.dumps(cert["k55_model_feasible_certificate"]["model_check"]))

    # 56-point pencil perp(0) \ {0}
    s56 = set(p for p in range(N) if p != 0 and B(PTS[p], PTS[0]) == 0)
    inter, hist = histogram(s56)
    print("pencil perp(0)\\{0}: size", len(s56), "min", int(inter.min()), "max", int(inter.max()),
          "hist", hist)
    assert inter.min() >= 1, "pencil minus centre must be blocking"
    img56 = transport(s56, rng)
    assert img56 is not None and len(img56) == 56
    cert["k56_pencil_as_given"] = {"size": len(s56), "histogram": hist, "blocking": True}
    cert["k56_model_feasible_certificate"] = {
        "points": sorted(int(p) for p in img56),
        "model_check": check_model(img56, 56, 7),
    }
    print("k=56 model (cap 7, x_0=1):", json.dumps(cert["k56_model_feasible_certificate"]["model_check"]))

    (OUT / "witness_certificates.json").write_text(json.dumps(cert, indent=2), encoding="utf-8")
    print("wrote witness_certificates.json")


if __name__ == "__main__":
    main()
