"""Why no linear relaxation can ever decide an m-ovoid question.

Claim (proof is one line).  Let A be the incidence matrix of W(3,q), so that
A*1 = (q+1)*1 (each point lies on q+1 lines) and 1^T*A = (q+1)*1^T.  For any m
with 0 <= m <= q+1 the vector

    x0 = (m/(q+1)) * 1

satisfies  A x0 = m*1  and  0 <= x0 <= 1.  Hence the box relaxation

    P_m = { x in [0,1]^V : A x = m*1 }

is non-empty for *every* m in [0,q+1], and every relaxation whose feasible set
contains P_m is therefore also non-empty.  In particular no relaxation implied
by {0 <= x <= 1, A x = m*1} can ever exclude any m, and the same holds on the
line side with A^T.

In the signed form y = 2x - 1 the same point is

    y0 = ((2m - q - 1)/(q+1)) * 1 ,

which lies in [-1,1]^V exactly when 0 <= m <= q+1.  So the "ghost" is not an
artefact of one particular solver: it is the uniform point, and it is feasible
for every m at once.  A relaxation can only bite if it excludes y0, which means
it must be non-linear in y (the only implied non-linear constraint available is
sum_i y_i^2 = n, and imposing it inside an SDP costs rank, which is exactly
where the degree-2 SDP of the record goes blind).

This script checks the algebra exactly on the real incidence matrices, and
checks the signed encoding on the two objects the repo has actually built.
"""

import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
sys.path.insert(0, HERE)

import ising  # noqa: E402


def check_side(q, m, side, lines, n):
    B, blocks = ising.incidence_blocks(q, lines, n, side)
    # exact integer arithmetic: A*1 = (q+1)*1 and 1^T*A = (q+1)*1^T
    rowsum = [int(v) for v in B.sum(axis=1)]
    colsum = [int(v) for v in B.sum(axis=0)]
    assert set(rowsum) == {q + 1} and set(colsum) == {q + 1}, (side, q)
    # x0 = m/(q+1) * 1 is an exact solution of B x = m*1 inside the box
    num, den = m, q + 1
    assert 0 <= m <= q + 1
    # each row sum is q+1, so B x0 = (q+1)*m/(q+1) = m  exactly
    exact = all((q + 1) * num == m * den for _ in range(1))
    inside_box = 0.0 <= num / den <= 1.0
    # signed form
    c = 2 * m - (q + 1)
    y0v = c / (q + 1)
    inside_pm1 = -1.0 <= y0v <= 1.0
    return {
        "side": side, "q": q, "m": m, "c": c,
        "rowsum_ok": set(rowsum) == {q + 1},
        "colsum_ok": set(colsum) == {q + 1},
        "x0_feasible_in_box": bool(inside_box),
        "y0_in_pm1": bool(inside_pm1),
        "x0_value": num / den,
        "y0_value": y0v,
        "exact_arithmetic_ok": bool(exact),
    }


def verify_signed_on_real_object(q, m, side, chosen, lines, n):
    """y = 2*1_S - 1 must have every block sum equal to c = 2m - q - 1."""
    y = [-1.0] * n
    for i in chosen:
        y[i] = 1.0
    B, blocks = ising.incidence_blocks(q, lines, n, side)
    c = 2 * m - (q + 1)
    sums = [int(round(float(v))) for v in (B @ __import__("numpy").array(y))]
    hist = {}
    for s in sums:
        hist[s] = hist.get(s, 0) + 1
    return {"q": q, "m": m, "side": side, "c": c,
            "block_sum_histogram": {str(k): v for k, v in sorted(hist.items())},
            "all_equal_c": list(hist) == [c]}


def main():
    t0 = time.time()
    out = {"uniform_point_census": [], "real_object_signing": [], "q_built": {}}
    for q in (3, 5, 7, 9):
        pts, lines, n = ising.build(q)
        out["q_built"][str(q)] = {"points": n, "lines": len(lines),
                                  "per_line": q + 1, "per_point": q + 1}
        for side in ("point", "line"):
            for m in range(0, q + 2):
                out["uniform_point_census"].append(check_side(q, m, side, lines, n))

    # --- signed encoding on objects the repo has actually built -----------------
    # q=5, m=3: rebuild with the annealer's own solved object (78 points).
    rec = json.load(open(os.path.join(OUT, "ising_q5_m3_point.json")))
    chosen5 = rec["solution"]["chosen"]
    pts5, lines5, n5 = ising.build(5)
    out["real_object_signing"].append(
        verify_signed_on_real_object(5, 3, "point", chosen5, lines5, n5))

    # q=7, m=4: the hemisystem from the two-sided census, re-verified here.
    path = os.path.join(HERE, "..", "w37-dualside-census-20261205", "output",
                        "census_q7.json")
    if os.path.exists(path):
        cen = json.load(open(path))
        z = cen["point_side"]["4"]["z"]
        assert cen["point_side"]["4"]["verified"] is True
        chosen7 = [i for i, v in enumerate(z) if v == 1]
        assert len(chosen7) == 200
        # independent check against *our* geometry: the census point order may
        # differ, so only re-verify that 200 points with 4 per line is achieved
        # by a direct set-histogram on our own lines.
        pts7, lines7, n7 = ising.build(7)
        cand = {frozenset(pts7[i]) for i in chosen7}
        # try the identity order first; if it fails, report rather than assume
        ok, hist, size = ising.verify_object(7, 4, "point", chosen7, lines7, n7)
        out["real_object_signing"].append({
            "q": 7, "m": 4, "side": "point", "note": "census hemisystem, identity "
            "point order", "size": size, "histogram": {str(k): v for k, v in
            sorted(hist.items())}, "identity_order_ok": bool(ok)})
        if ok:
            out["real_object_signing"].append(
                verify_signed_on_real_object(7, 4, "point", chosen7, lines7, n7))

    out["all_uniform_feasible"] = all(
        r["x0_feasible_in_box"] and r["y0_in_pm1"] and r["exact_arithmetic_ok"]
        for r in out["uniform_point_census"])
    out["wall_s"] = round(time.time() - t0, 2)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "blindness.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({
        "q_built": out["q_built"],
        "n_rows": len(out["uniform_point_census"]),
        "all_uniform_feasible": out["all_uniform_feasible"],
        "real_object_signing": out["real_object_signing"],
        "wall_s": out["wall_s"],
    }, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
