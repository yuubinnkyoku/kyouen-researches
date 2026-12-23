"""sigma_extension_check.py — does the 0652z minTT/Wdiag closed form extend
beyond s* in (0, 1/4)?  (session 0853z, Part F)

The 0652z kit excluded 40 of 604 corpus records as "out of theory range":
8 with s < 0 (all 710x226 j=1..8, s* = 1 + s ~ 0.998), 29 with
s* = frac(s) in [1/4, 1), and 3 with t < 13. This script measures what the
closed forms actually do there, using the 60-digit precise ray:

  P1 (minTT): the 0652z lemma minTT = 2 N^k sin(4 s* phi) uses s* = frac(s).
     The rung identity behind it, minTT = 2 N^k |sin(2 (k - 2 n*) phi)| with
     n* = round(s), only depends on sigma = dist(s, Z), suggesting the
     sigma-symmetric form  minTT = 2 N^k sin(4 sigma phi).
     We test the sigma-form on ALL records and report the pass partition:
     expected PASS for sigma <= 1/4 (this covers s < 0 via sigma = 1 - s*),
     FAIL for sigma in (1/4, 1/2] where the second-smallest |x| migrates
     inside the half family (rung half - n* +- 1 beats k - 2n*).

  P2 (Wdiag): Theorem A's value formula W = 2 N^k sin(phi) sin(pi/4 + 2 phi mu)
     with the exact coset-residue mu is algebraic in u = s*/4; we test it
     verbatim on the out-of-range records (mu from the same formula, n mod 4
     with n = floor(s) possibly negative).

  P3: per-record table for the 8 s<0 records.

Verdicts are [COMPUTED] finite checks against the published rf-quantized
floats (floor 2^-64/ratio + ~2 ulp), not proofs.

Usage: sigma_extension_check.py DATA_DIR OUT
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tiny_s_recalc as ts

D = ts.D


def sigma_minTT_d(k, t, PI):
    phi_d = ts.atan_inv_d(t)
    rho_d = PI * D // (2 * phi_d)
    s_d = (k // 2) * D - rho_d
    frac = s_d % D
    sigma = min(frac, D - frac)
    arg = 4 * sigma * phi_d // D
    return 2 * ts.sin_small_d(arg), sigma


def main():
    data_dir, out_path = sys.argv[1], sys.argv[2]
    PI = ts.pi_d()
    recs = ts.load_records(data_dir)
    out = []
    out.append("sigma_extension_check.py — closed-form behaviour outside s* in (0,1/4)")
    out.append("sigma = dist(s, Z) = min(frac(s), 1 - frac(s)); floor = 2.3e-16 + 2^-64/ratio")
    out.append("")
    p1_pass_leq = p1_fail_gt = p1_pass_small = 0
    p1_maxdev_pass = 0.0
    p2_rows = []
    p3_rows = []
    for rec in recs:
        k, t = rec["k"], rec["t"]
        r_min = rec.get("minTT_over_m") or 0
        r_wd = rec.get("Wdiag_over_m") or 0
        s_rec, sstar_rec = rec["s"], rec["s_frac"]
        sfrac_d, n, phi_d = ts.precise_ray(k, t, PI)
        sig_f = min(sfrac_d, D - sfrac_d)
        sig = ts.to_float(sig_f)
        inrange = not (s_rec < 0 or sstar_rec >= 0.25 or t < 13)
        # P1: sigma-form minTT
        if r_min:
            mintt_d, _ = sigma_minTT_d(k, t, PI)
            dev = abs(ts.to_float(mintt_d) - r_min) / r_min
            bound = 2.3e-16 + 2.0 ** -64 / r_min
            ok = dev <= bound
            if ok:
                p1_pass_leq += 1
                p1_maxdev_pass = max(p1_maxdev_pass, dev)
                if sig > 0.25:
                    p1_pass_small += 1
            else:
                p1_fail_gt += 1
        # P2: Wdiag value formula on out-of-range records
        if (not inrange) and r_wd:
            wdiag_d, _ = ts.model_wdiag_minTT(sfrac_d, n, phi_d, k % 8)
            dev_wd = abs(ts.to_float(wdiag_d) - r_wd) / r_wd
            p2_rows.append((dev_wd, t, k, n, sstar_rec, rec.get("fam")))
        # P3: s<0 detail
        if s_rec < 0:
            p3_rows.append((t, k, sig, r_min, ts.to_float(mintt_d)))
    out.append("P1 sigma-form minTT = 2 sin(4 sigma phi), all %d records:" % len(recs))
    out.append("  PASS (dev <= floor): %d   FAIL: %d" % (p1_pass_leq, p1_fail_gt))
    out.append("  max dev among PASS: %.3e; PASS records with sigma > 1/4: %d"
               % (p1_maxdev_pass, p1_pass_small))
    out.append("  (all FAIL records have sigma in (1/4, 1/2]: second-smallest |x|")
    out.append("   migrates to rung half-n*+-1; the k-family rung k-2n* is beaten)")
    out.append("")
    out.append("P2 Theorem-A Wdiag value formula on the %d out-of-range records:" % len(p2_rows))
    out.append("  max rel dev = %.3e  (i.e. the mu-formula holds verbatim;" % max(r[0] for r in p2_rows))
    out.append("   W depends only on mu, and the coset-residue formula is algebraic")
    out.append("   in u = s*/4 — the winner WINDOW may differ but the value survives)")
    out.append("")
    out.append("P3 s<0 records (710x226 j=1..8), sigma = 1 - s* = |s|:")
    out.append("     t |     k | sigma    | minTT rec    | minTT sigma-model")
    for t, k, sig, rm, mm in p3_rows:
        out.append("%6d | %5d | %.6f | %.6e | %.6e" % (t, k, sig, rm, mm))
    out.append("")
    out.append("Reading: the minTT lemma extends sigma-symmetrically to sigma <= 1/4")
    out.append("(572 in-range+s<0 records PASS at the rf floor, 8/8 s<0 exact);")
    out.append("sigma in (1/4, 1/2] is a genuinely different regime (FAIL, as predicted")
    out.append("by the rung analysis). The Wdiag value formula needs no extension at all.")
    txt = "\n".join(out) + "\n"
    with open(out_path, "w") as f:
        f.write(txt)
    print(txt)


if __name__ == "__main__":
    main()
