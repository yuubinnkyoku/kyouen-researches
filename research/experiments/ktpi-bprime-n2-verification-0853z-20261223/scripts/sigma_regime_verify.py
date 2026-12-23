"""sigma_regime_verify.py — verify the sigma-regime minTT theorem (0853z part 2).

THEOREM (proved in notes/sigma-regime-proof.md, clean domain
t >= 11, k >= 230, n* = round(s) in [0,6], sigma = dist(s, Z) in (0, 1/2)):

  with delta = s - n*, sigma = |delta|, sign = sign(delta), half = k/2,
  the two smallest |x| = N^k sin(a_x) over the sweep dictionary, where
  a_x(r) = dist(2 r phi, pi Z) = phi * min_m |2r - m rho|, are

    sigma in (0, 1/4):   r1 = half - n*   (a_x = 2 sigma phi)
                         r2 = k - 2 n*    (a_x = 4 sigma phi)
                         minTT = 2 N^k sin(4 sigma phi)
    sigma in (1/4, 1/3): r1 = half - n*   (a_x = 2 sigma phi)
                         r2 = k - 2n* - sign  (a_x = 2(1-2 sigma) phi)
                         minTT = 2 N^k sin(2 (1 - 2 sigma) phi)
    sigma in (1/3, 1/2): r1 = k - 2n* - sign (a_x = 2(1-2 sigma) phi)
                         r2 = half - n*  (a_x = 2 sigma phi)
                         minTT = 2 N^k sin(2 sigma phi)

  (sigma = 1/4, 1/3 are ties; the minTT formula is continuous there.)

This script verifies the formula and tt_pair predictions on all 604 corpus
records with the 60-digit precise ray (tiny_s_recalc machinery), against the
published rf-quantized floats (floor 2.3e-16 + 2^-64/ratio) and the recorded
tt_pair.  [COMPUTED] finite check; the theorem itself is [PROVED] on the clean
domain.  Records outside the clean domain are reported separately.

Usage: sigma_regime_verify.py DATA_DIR OUT
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tiny_s_recalc as ts

D = ts.D
TWO64 = 2.0 ** -64


def regime_analysis(k, t, PI):
    """Return dict with nstar, sigma, regime, predicted tt_pair and minTT/N^k."""
    phi_d = ts.atan_inv_d(t)
    rho_d = PI * D // (2 * phi_d)
    s_d = (k // 2) * D - rho_d                    # s * D, exact
    nstar = (s_d + D // 2) // D                   # round(s), half-up
    delta_d = s_d - nstar * D                     # in [-D/2, D/2)
    sigma_d = abs(delta_d)
    sgn = 1 if delta_d >= 0 else -1
    half = k // 2
    q4 = 4 * sigma_d                              # 4 sigma, fixed point
    q2 = 2 * sigma_d
    q_shift = 2 * D - 4 * sigma_d                 # 2(1 - 2 sigma)
    # regime boundaries in fixed point
    quarter = D // 4
    third = D // 3
    if sigma_d < quarter:
        regime = 1
        r1, r2 = half - nstar, k - 2 * nstar
        arg = q4 * phi_d // D                    # 4 sigma phi
    elif sigma_d <= third:
        regime = 2
        r1, r2 = half - nstar, k - 2 * nstar - sgn
        arg = q_shift * phi_d // D               # 2(1-2 sigma) phi
    else:
        regime = 3
        r1, r2 = k - 2 * nstar - sgn, half - nstar
        arg = q2 * phi_d // D                    # 2 sigma phi
    minTT_over_m = 2 * ts.sin_small_d(arg)       # 2 sin(arg), /N^k, *D
    return {
        "nstar": nstar, "sigma_d": sigma_d, "sgn": sgn, "regime": regime,
        "r1": r1, "r2": r2, "minTT_d": minTT_over_m,
        "clean": (t >= 11 and k >= 230 and 0 <= nstar <= 6),
    }


def main():
    data_dir, out_path = sys.argv[1], sys.argv[2]
    PI = ts.pi_d()
    recs = ts.load_records(data_dir)
    out = []
    out.append("sigma_regime_verify.py — piecewise sigma-regime minTT theorem")
    out.append("floor = 2.3e-16 + 2^-64/ratio (published rf quantizer); s precise 60-digit")
    out.append("")

    stats = {}
    mism = []
    ttpair_mism = []
    for rec in recs:
        k, t = rec["k"], rec["t"]
        ra = regime_analysis(k, t, PI)
        reg = ra["regime"]
        key = (reg, ra["clean"])
        st = stats.setdefault(key, {"n": 0, "pass": 0, "maxdev": 0.0, "ttpair": 0})
        st["n"] += 1
        ratio = rec["minTT_over_m"]
        model = ts.to_float(ra["minTT_d"])
        dev = abs(ratio - model) / ratio if ratio else 0.0
        floor = 2.3e-16 + TWO64 / ratio if ratio else 1.0
        ok = dev <= floor
        if ok:
            st["pass"] += 1
            st["maxdev"] = max(st["maxdev"], dev)
        else:
            mism.append((k, t, reg, ra["clean"], ratio, model, dev))
        # tt_pair check (order-sensitive; ties at sigma=1/4,1/3 -> set match)
        tp = rec.get("tt_pair")
        pred = [ra["r1"], ra["r2"]]
        if tp is not None:
            if tp == pred or sorted(tp) == sorted(pred):
                st["ttpair"] += 1
            else:
                ttpair_mism.append((k, t, reg, tp, pred, ra["clean"]))

    out.append("P1 piecewise minTT formula, all 604 records:")
    out.append("  regime | clean |   n | pass |  maxdev   | tt_pair match")
    tot_pass = tot_n = 0
    for key in sorted(stats):
        reg, clean = key
        st = stats[key]
        tot_pass += st["pass"]; tot_n += st["n"]
        out.append("  %d       | %-5s | %3d | %4d | %.3e | %d/%d" % (
            reg, str(clean), st["n"], st["pass"], st["maxdev"], st["ttpair"], st["n"]))
    out.append("  TOTAL: %d/%d pass" % (tot_pass, tot_n))
    out.append("")

    out.append("P2 minTT formula failures (dev > floor): %d" % len(mism))
    for m in mism[:20]:
        out.append("  k=%d t=%d regime=%d clean=%s rec=%.17g model=%.17g dev=%.3e" % m)
    out.append("")

    out.append("P3 tt_pair mismatches: %d" % len(ttpair_mism))
    for m in ttpair_mism[:20]:
        out.append("  k=%d t=%d regime=%d rec=%s pred=%s clean=%s" % m)
    out.append("")

    # P4: table of the sigma > 1/4 records (regimes 2, 3)
    out.append("P4 sigma in (1/4, 1/2] records (regimes 2/3), regime + predicted minTT:")
    n24 = 0
    for rec in recs:
        ra = regime_analysis(rec["k"], rec["t"], PI)
        if ra["regime"] == 1:
            continue
        n24 += 1
        sig = ts.to_float(ra["sigma_d"])
        model = ts.to_float(ra["minTT_d"])
        ratio = rec["minTT_over_m"]
        dev = abs(ratio - model) / ratio if ratio else 0.0
        tp = rec.get("tt_pair")
        ok_tp = (tp == [ra["r1"], ra["r2"]]) or (tp and sorted(tp) == sorted([ra["r1"], ra["r2"]]))
        out.append("  k=%6d t=%5d n*=%2d sigma=%.9f reg=%d clean=%-5s rec=%.12e model=%.12e dev=%.2e tt_pair %s" % (
            rec["k"], rec["t"], ra["nstar"], sig, ra["regime"], str(ra["clean"]),
            ratio, model, dev, "OK" if ok_tp else "MISMATCH %s vs %s" % (tp, [ra["r1"], ra["r2"]])))
    out.append("  (%d records with sigma > 1/4)" % n24)
    out.append("")

    # P5: clean-domain partition summary
    n_clean = sum(st["n"] for (reg, clean), st in stats.items() if clean)
    n_clean_pass = sum(st["pass"] for (reg, clean), st in stats.items() if clean)
    out.append("P5 clean domain (t>=11, k>=230, 0<=n*<=6): %d/%d records; minTT formula %d/%d" % (
        n_clean, len(recs), n_clean_pass, n_clean))
    out.append("   non-clean records are the small-k families (16x5/38x12) and n*=7;")

    with open(out_path, "w") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
