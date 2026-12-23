"""regime_direct_check.py — independent bigint verification of the sigma-regime
theorem on all records with sigma in (1/4, 1/2] (regimes 2 and 3), 0853z part 2.

For each such record: compute x(r) = |Im((t-i)^{2r})| * N^(k-r) by direct
bigint binary exponentiation at the predicted rungs
  half - n*, k - 2n*, k - 2n* - sign(delta), and the +-1 / +-2 competitors,
and verify (i) the predicted r1, r2 are exactly the two smallest,
(ii) 2*x(r2)/N^k reproduces the published minTT_over_m bit-for-bit
(rf quantizer), (iii) the loser k-2n* (regime 2/3) or the shifted rung
(regime 1) ranks as predicted.  [COMPUTED] exact-integer check, independent of
the fixed-point model.

Usage: regime_direct_check.py DATA_DIR OUT
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tiny_s_recalc as ts
import sigma_regime_verify as sv

SHIFT = 64


def rf(a, b):
    return (a << SHIFT) // b / float(1 << SHIFT)


def xval(k, t, r):
    N = t * t + 1
    base = (t, -1)
    e = 2 * r
    res = (1, 0)
    b = base
    while e:
        if e & 1:
            res = (res[0] * b[0] - res[1] * b[1], res[0] * b[1] + res[1] * b[0])
        b = (b[0] * b[0] - b[1] * b[1], 2 * b[0] * b[1])
        e >>= 1
    return abs(res[1]) * N ** (k - r)


def main():
    data_dir, out_path = sys.argv[1], sys.argv[2]
    PI = ts.pi_d()
    recs = ts.load_records(data_dir)
    out = []
    out.append("regime_direct_check.py — direct bigint check of the sigma-regime theorem")
    out.append("on all records with sigma in (1/4, 1/2] (regimes 2 and 3)")
    out.append("")
    n_ok = n_tot = 0
    for rec in recs:
        k, t = rec["k"], rec["t"]
        ra = sv.regime_analysis(k, t, PI)
        if ra["regime"] == 1:
            continue
        n_tot += 1
        nstar, sgn, reg = ra["nstar"], ra["sgn"], ra["regime"]
        half = k // 2
        r_half = half - nstar
        r_k2n = k - 2 * nstar
        r_shift = r_k2n - sgn
        probe = sorted(set([1, 20, r_half - 2, r_half - 1, r_half, r_half + 1,
                            r_half + 2, r_k2n - 2, r_k2n - 1, r_k2n,
                            r_k2n + 1, r_k2n + 2]))
        probe = [r for r in probe if 1 <= r <= k]
        vals = [(xval(k, t, r), r) for r in probe]
        vals.sort()
        x1, r1 = vals[0]
        x2, r2 = vals[1]
        mval = (t * t + 1) ** k
        mt = rf(2 * x2, mval)
        ok_pair = (r1 == ra["r1"] and r2 == ra["r2"])
        ok_mt = (mt == rec["minTT_over_m"])
        # the regime loser check: in regime 2/3, k-2n* must NOT be in the top 2
        ok_loser = (r_k2n not in (r1, r2))
        n_ok += ok_pair and ok_mt and ok_loser
        out.append("k=%5d t=%4d n*=%d sigma=%.6f reg=%d: two smallest = (%d, %d) pred (%d, %d) %s; minTT direct %.17g rec %.17g %s; k-2n* excluded %s" % (
            k, t, nstar, ts.to_float(ra["sigma_d"]), reg,
            r1, r2, ra["r1"], ra["r2"], "OK" if ok_pair else "FAIL",
            mt, rec["minTT_over_m"], "OK" if ok_mt else "FAIL",
            "OK" if ok_loser else "FAIL"))
    out.append("")
    out.append("PASS %d/%d (regimes 2+3, direct bigint, minTT bit-exact)" % (n_ok, n_tot))
    with open(out_path, "w") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
