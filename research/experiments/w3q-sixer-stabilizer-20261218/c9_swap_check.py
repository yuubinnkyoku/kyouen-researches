"""Could the q=4 C9 anomaly be a V6-label / P_C swap among trace-1 classes?

The trace-level tests cannot see a swap of P_C polynomials between two classes with the same
trace.  Candidate swaps: C9 = (3, 3^9, 1) <-> (2, 2^12 1^3, 1) [bucket (1,7)] or
C9 <-> (4, 4^5 2^3 1, 1) [bucket (1,3)].

Test: the q=4 bucket-level census (f4_combined, N=831) predicts other bucket totals, so a
swap changes the fit there.  Compute chi2 of the observed 19-bucket histogram under the
current table and under the two swaps.

Writes output/c9_swap_check.json.
"""
import json
import os

import census_f3
import das_exact_prediction as D

HERE = os.path.dirname(os.path.abspath(__file__))
N = 831
C9 = (3, (3,) * 9, 1)
C2 = (2, (2,) * 12 + (1,) * 3, 1)
C4 = (4, (4,) * 5 + (2,) * 3 + (1,), 1)


def main():
    rows = D.parse_table()
    matched, _ = D.match(rows)
    obs = json.load(open(os.path.join(HERE, "output", "bucket_residuals.json")))["f4_combined"]["obs"]
    tab = census_f3.class_prefix_table()
    kb = {}
    for bk, mem in tab.items():
        for m in mem:
            kb[(m["order"], tuple(m["cycle_type"]), m["trace"])] = "%d,%d" % bk
    base = {}
    for k, v in matched.items():
        a, b, c, d = v["abcd"]
        P = 4 ** 4 + a * 4 ** 3 + b * 4 ** 2 + c * 4 + d
        base[k] = v["size"] * P

    def stats(w):
        bp = {}
        tot = sum(w.values())
        for k, x in w.items():
            bp[kb[k]] = bp.get(kb[k], 0) + x
        chi = 0.0
        tv = 0.0
        for bk, v in bp.items():
            e = N * v / tot
            o = obs.get(bk, 0)
            chi += (o - e) ** 2 / e
            tv += abs(o / N - v / tot)
        return {"chi2": round(chi, 1), "tv": round(0.5 * tv, 3),
                "bucket_17_expected": round(N * bp.get("1,7", 0) / tot, 2),
                "bucket_13_expected": round(N * bp.get("1,3", 0) / tot, 2)}

    out = {"N": N, "obs_17": obs.get("1,7"), "obs_13": obs.get("1,3"),
           "current": stats(base)}
    for name, other in (("swapC9_2_540", C2), ("swapC9_4_3240", C4)):
        w = dict(base)
        w[C9], w[other] = base[other], base[C9]
        out[name] = stats(w)
    with open(os.path.join(HERE, "output", "c9_swap_check.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
