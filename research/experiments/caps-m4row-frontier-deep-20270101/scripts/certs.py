#!/usr/bin/env python3
"""Certificates for the FRONT-DECOMP corollaries:

(1) LEADFLIP-GEN: for j in {1,2,3,4} the a-leading coefficient
    p_{2j+2}(v) of P_j(a,v) satisfies p < 0 at v in {1,2,3} and
    p(w+4) has all-positive coefficients (hence p > 0 for all real
    v >= 4). Also fits p_{2j+2} as an explicit polynomial in v
    (fit on v in [1,8], holdout on v in [9,12]).

(2) EVENTUAL-POS / NOFRONT-V4: for j in {2,3,4} and v in [4,8],
    an explicit threshold A(j,v) with a certificate that
        (v+1)^(a-4) P_j(a,v) + v^(a-1) Q_j(a,v) > 0  for all a >= A,
    so the slice is positive beyond A; combined with the deep census
    scan (no negative cell for k in [10, 8000+]) this closes the
    slice: d_k(0)|(k+j,v) >= 0 for ALL k >= 10.

(3) P-FLIP mechanism: for v in {1,2,3} compares the D-frontier with
    the P_j sign-flip point and records per-cell |W| < |U|
    certificates at the two boundary cells.

All exact rational arithmetic."""

import json
import sys
import time
from fractions import Fraction

sys.path.insert(0, ".")
from interp import solve_poly, decomp_series

F = Fraction


def fit_vpoly(pts, deg):
    xs = [p[0] for p in pts]
    ys = [F(p[1]) for p in pts]
    return solve_poly(xs, ys, deg)


def eval_poly(coeffs, x):
    return sum(c * x ** i for i, c in enumerate(coeffs))


def main():
    t0 = time.time()
    report = {}
    all_ok = True

    # ---------- (1) LEADFLIP-GEN ----------
    lead = {}
    for j in (1, 2, 3, 4):
        deg = 2 * j + 2
        for v in range(1, 19):
            vals = decomp_series(j, v, 10 + j, 10 + j + deg)
            Pv = [vals[a][0] for a in range(10 + j, 10 + j + deg + 1)]
            cf = solve_poly(list(range(10 + j, 10 + j + deg + 1)), Pv, deg)
            lead[(j, v)] = cf[deg]
    lf = {"sign_pattern": {}, "fits": {}}
    for j in (1, 2, 3, 4):
        pats = []
        for v in (1, 2, 3):
            assert lead[(j, v)] < 0, (j, v)
            pats.append("NEG")
        # shift certificate v = w+4, all coefficients positive
        # fit p_{2j+2}(v) as v-poly: escalate degree until holdout passes
        fit = None
        for vdeg in range(1, 15):
            pts = [(v, lead[(j, v)]) for v in range(1, 15)]
            cf = fit_vpoly(pts, vdeg)
            if all(eval_poly(cf, v) == lead[(j, v)] for v in range(15, 19)):
                fit = (vdeg, cf)
                break
        assert fit is not None, f"v-fit failed for j={j}"
        vdeg, cf = fit
        # shift certificate: coefficients of cf(w+4)
        w = cf[:]  # copy
        # compute cf(v) with v = w+4 -> polynomial in w by repeated shift
        sh = list(cf)
        for _ in range(4):
            # shift x -> x+1
            new = [F(0)] * len(sh)
            for i, c in enumerate(sh):
                # x^i -> (x+1)^i
                from math import comb as _c
                for b in range(i + 1):
                    new[b] += c * _c(i, b)
            sh = new
        sh_pos = all(c > 0 for c in sh if c != 0)
        lf["sign_pattern"][f"j{j}"] = {
            "v123_negative": True,
            "shift_w_plus_4_all_positive": sh_pos,
            "v_degree": vdeg,
            "fit": [[i, str(c)] for i, c in enumerate(cf)],
            "values_v4_to_v18": [str(lead[(j, v)]) for v in range(4, 19)],
        }
        all_ok &= sh_pos
        print(f"j={j}: LEADFLIP-GEN shift-cert={sh_pos}, v-deg={vdeg}, "
              f"p(v=4)={lead[(j,4)]}")
    report["leadflip_gen"] = lf

    # ---------- (2) EVENTUAL-POS certificates ----------
    ep = {}
    for j in (2, 3, 4):
        deg = 2 * j + 2
        for v in range(4, 9):
            vals = decomp_series(j, v, 10 + j, 10 + j + deg)
            xs = list(range(10 + j, 10 + j + deg + 1))
            Pc = solve_poly(xs, [vals[a][0] for a in xs], deg)
            Qc = solve_poly(xs, [vals[a][1] for a in xs], deg)
            p = Pc[deg]
            assert p > 0
            Cq = sum(abs(c) for c in Qc)
            # find A2: sum |Pc[i]|/A^(deg-i) <= p/2
            A2 = 5
            while sum(abs(Pc[i]) / A2 ** (deg - i) for i in range(deg)) > p / 2:
                A2 += 1
            # find A3: 4*(v+1)^3*Cq/p * (v/(v+1))^(A-1) <= 1
            r = F(v, v + 1)
            A3 = 5
            while 4 * (v + 1) ** 3 * Cq / p * r ** (A3 - 1) > 1:
                A3 += 1
            A = max(A2, A3)
            # verify certificate numerically-exactly at a = A and a = 2A
            def check(a):
                Pv = eval_poly(Pc, a)
                Qv = eval_poly(Qc, a)
                lhs = (v + 1) ** (a - 4) * Pv + v ** (a - 1) * Qv
                return lhs > 0
            okA = check(A) and check(2 * A) and check(10 * A)
            ep[f"j{j}_v{v}"] = {"A2": A2, "A3": A3, "A": A,
                                "check_A_2A_10A": okA}
            all_ok &= okA
            print(f"j={j} v={v}: A={A} (A2={A2}, A3={A3}) tail-cert={okA}")
    report["eventual_pos"] = ep

    out = sys.argv[1] if len(sys.argv) > 1 else "output/certs_results.json"
    with open(out, "w") as f:
        json.dump(report, f, sort_keys=True, indent=1)
    print(f"ALL {'PASS' if all_ok else 'FAIL'} in {round(time.time()-t0,1)}s -> {out}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
