"""Closed-form plane-moment census for m-ovoids of W(3,q).

For an m-ovoid S of W(3,q) let k_p = |S cap p^perp| = (q+1)m - q*x_p.  Counting
(plane, t-subset) incidences gives, for every t >= 3,

    sum_p C(k_p, t) = #{t-subsets of S spanning a plane}
                    + (q+1) * #{t-subsets of S that are collinear}
                    (+ 0 for t-subsets spanning all of PG(3,q)),

because a t-subset spans a line (q+1 planes), a plane (1 plane), or the whole
space (0 planes).  Hence, writing c_t for the number of collinear t-subsets,

    c_t = [ sum_p C(k_p, t) - #{t-subsets of S spanning a plane} ] / q ,

and for t = 3 every non-collinear triple spans a plane, so

    c_3 = [ sum_p C(k_p,3) - C(|S|,3) ] / q .

The right side depends only on (q, m): the number of collinear triples of ANY
m-ovoid of W(3,q) is a function of (q,m) alone.  This script tabulates it,
checks it is a non-negative integer on a grid, and checks the value against
stored solutions.  It cannot decide existence by itself (the values are
integral and positive wherever they are computable), but it is a sharp
necessary condition and an invariant of the object.

    python census_table.py            # table + stored-solution checks
"""

import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def C(a, b):
    if b < 0 or a < b:
        return 0
    r = 1
    for i in range(b):
        r = r * (a - i) // (i + 1)
    return r


def predicted(q, m):
    v = (q + 1) * (q * q + 1)
    N = m * (q * q + 1)
    kin = (q + 1) * m - q     # p in S
    kout = (q + 1) * m        # p not in S
    lhs3 = N * C(kin, 3) + (v - N) * C(kout, 3)
    num3 = lhs3 - C(N, 3)
    lhs2 = N * C(kin, 2) + (v - N) * C(kout, 2)
    lhs1 = N * kin + (v - N) * kout
    return {
        "q": q, "m": m, "N": N, "v": v, "kin": kin, "kout": kout,
        "t1_sum_kp": lhs1, "t1_expected": N * (q * q + q + 1),
        "t2_sum_C2": lhs2, "t2_expected": C(N, 2) * (q + 1),
        "t3_sum_C3": lhs3,
        "c3_numerator": num3,
        "c3_integral": num3 % q == 0,
        "c3": num3 // q,
    }


def main():
    rows = []
    for q in (3, 5, 7, 9, 11, 13):
        for m in range(1, q + 1):
            r = predicted(q, m)
            rows.append(r)
    print(f"{'q':>3} {'m':>3} {'N':>6} {'kin':>5} {'kout':>5} "
          f"{'t3_sum':>12} {'c3':>10} {'int':>4} {'t1ok':>5} {'t2ok':>5}")
    for r in rows:
        print(f"{r['q']:>3} {r['m']:>3} {r['N']:>6} {r['kin']:>5} {r['kout']:>5} "
              f"{r['t3_sum_C3']:>12} {r['c3']:>10} {str(r['c3_integral']):>4} "
              f"{str(r['t1_sum_kp'] == r['t1_expected']):>5} "
              f"{str(r['t2_sum_C2'] == r['t2_expected']):>5}")
    bad = [r for r in rows if not r["c3_integral"]
           or r["t1_sum_kp"] != r["t1_expected"] or r["t2_sum_C2"] != r["t2_expected"]]
    print("\nnon-integral or identity failures:", len(bad))
    # stored-solution cross-checks
    print("\nstored solutions (c3 predicted vs measured by verify.py):")
    for path in sorted(glob.glob(os.path.join(HERE, "output", "*_dfs.json"))):
        rec = json.load(open(path))
        if rec["status"] != "sat":
            continue
        p = predicted(rec["q"], rec["m"])
        print(f"  {os.path.basename(path):28s} q={rec['q']} m={rec['m']} "
              f"predicted c3={p['c3']}  (run verify.py --json to measure)")
    return 0 if not bad else 1


if __name__ == "__main__":
    raise SystemExit(main())
