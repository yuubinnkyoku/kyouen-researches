#!/usr/bin/env python3
"""form_equivalence_audit.py -- audit the 1020z single-band mu form vs the
1015z parity-free mu form (K3046), with the raw-scan geometric mu as arbiter.

1020z form (crossover_shift_verify.py):
    beta_m = kappa/8 - n/4 - SIG[m]*u (mod 1),  SIG = (1,-3,5,-7), u = s*/4
    mu = min_m |frac_bar(beta_m + 1/2)|

1015z parity-free form (K3046):
    rho_m = frac((-1)^m (A_m - (2m+1) u)), A_m = frac((2m+1) w / 4),
    w = (kappa - n) mod 4, u = s*/4
    mu = min_m dist(rho_m, Z + 1/2) = min_m |frac_bar(rho_m - 1/2)|
      (|frac_bar(x-1/2)| == |frac_bar(x+1/2)| as multiset over the 4 m)

Checks:
  A. corpus: per record, both mu forms vs geometric mu (P0 arbiter),
     cross-tabulated by w parity.
  B. grid: k-even (kappa in 0,2,4,6; n in 0..3; s* grid), where do the two
     closed forms differ at all?
"""
import json
import math
import os
import glob
import sys

SIG = (1.0, -3.0, 5.0, -7.0)


def frac_bar(x):
    y = x - math.floor(x + 0.5)
    if y <= -0.5:
        y += 1.0
    return y


def mu_1020(kappa, n, u):
    kp = (kappa % 8) / 8.0
    best = 1.0
    for m in range(4):
        beta = frac_bar(kp - n / 4.0 - SIG[m] * u)
        best = min(best, abs(frac_bar(beta + 0.5)))
    return best


def frac(x):
    return x - math.floor(x)


def mu_1015(kmod8, n, u):
    """Exact transcription of K3046 diag_hi_verify.py:
    w = (kmod8//2 - n%4) % 4, A_m = frac((2m+1)*w/4),
    dev_m = |frac_bar(A_m - (2m+1)*u + 1/2)|, mu = min_m dev_m.
    """
    w = (kmod8 // 2 - (n % 4)) % 4
    best = 1.0
    for m in range(4):
        Am = frac((2 * m + 1) * w / 4.0)
        best = min(best, abs(frac_bar(Am - (2 * m + 1) * u + 0.5)))
    return best


def load_corpus(data_dir):
    recs = {}
    for p in sorted(glob.glob(data_dir.rstrip("/") + "/*.jsonl")):
        for line in open(p):
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            key = (r["k"], r["t"], r.get("band_n"))
            if key not in recs:
                recs[key] = r
    return list(recs.values())


def main():
    data_dir = sys.argv[1] if len(sys.argv) > 1 else "/home/user/kr"
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    out = []
    P = out.append
    recs = load_corpus(data_dir)
    P("== corpus: %d dedup records" % len(recs))
    tab = {}
    fails1020 = fails1015 = 0
    disagree = 0
    for r in recs:
        k, t = r["k"], r["t"]
        n = r.get("band_n", int(math.floor(r["s"])))
        sf = r["s_frac"] - math.floor(r["s_frac"])
        kap = k % 8
        u = sf / 4.0
        w = (kap - n) % 4
        m1 = mu_1020(kap, n, u)
        m2 = mu_1015(kap, n, u)
        # geometric arbiter from the recorded Wdiag (exact scan value)
        phi = r["phi"]
        wd = r["Wdiag_over_m"]
        mg = None
        if wd > 0:
            x = wd / (2.0 * math.sin(phi))
            if 0.0 < x <= 1.0:
                mg = (math.asin(x) - math.pi / 4.0) / (2.0 * phi)
        ent = tab.setdefault(w % 2, [0, 0, 0, 0.0, 0.0])
        ent[0] += 1
        if mg is not None:
            d1 = abs(m1 - mg)
            d2 = abs(m2 - mg)
            ent[1] += 1
            if d1 > 5e-10:
                fails1020 += 1
            if d2 > 5e-10:
                fails1015 += 1
            ent[3] = max(ent[3], d1)
            ent[4] = max(ent[4], d2)
        if abs(m1 - m2) > 1e-12:
            disagree += 1
    P("== A. corpus audit by w parity (w=(kappa-n) mod 4):")
    for par in sorted(tab):
        cnt, ngeo, _, d1max, d2max = tab[par]
        P("   w %s: %4d records (%d with geometric arbiter), "
          "mu_1020 max dev %.2e, mu_1015 max dev %.2e"
          % ("odd" if par else "even", cnt, ngeo, d1max, d2max))
    P("   1020z-form failures (>5e-10): %d ; 1015z-form failures: %d"
      % (fails1020, fails1015))
    P("   closed-form disagreements (m1 != m2): %d" % disagree)

    # B. grid scan, k-even kappa, n in 0..3, s* grid
    P("== B. grid: kappa in {0,2,4,6}, n in 0..3, 1001 s* points")
    ndis = 0
    disexample = None
    for kap in (0, 2, 4, 6):
        for n in range(4):
            for i in range(1001):
                sf = i / 1000.0 * 0.99998 + 1e-5
                u = sf / 4.0
                m1 = mu_1020(kap, n, u)
                m2 = mu_1015(kap, n, u)
                if abs(m1 - m2) > 1e-12:
                    ndis += 1
                    if disexample is None:
                        disexample = (kap, n, sf, m1, m2)
    P("   disagreements on k-even grid: %d / 16016" % ndis)
    if disexample:
        P("   example: kappa=%d n=%d s*=%.5f mu_1020=%.6f mu_1015=%.6f"
          % disexample)

    # C. w-odd specific: are corpus w-odd records actually present?
    wodd = [r for r in recs if ((r["k"] % 8) - r.get("band_n", 0)) % 4 % 2 == 1]
    P("== C. corpus w-odd records: %d (e.g. %s)"
      % (len(wodd), [(r["k"], r["t"], r.get("band_n")) for r in wodd[:5]]))

    # D. crossover-shift law equivalence: 1020z Theorem W d1/d2 vs the
    #    K3046 first/second-order laws (d_i*mu and delta_2), term by term.
    P("== D. shift-law formula equivalence: 8 families x 4 kmod8 x 4 n")
    import crossover_shift_verify as V  # same directory
    maxd1 = maxd2 = 0.0
    for name in ("b_0", "c_1", "c_2", "c_3", "c_4", "c_5", "c_6", "c_7"):
        for kmod8 in (0, 2, 4, 6):
            for n in range(4):
                c0, d1m, d2m, mu_k, _ = V.coeffs(name, kmod8, n)
                mu, mstar, slope, fb = V.mu_of(kmod8, n, c0 / 4.0)
                sig, cB, sp = V.fam_params(name, c0, n)
                # K3046: d1 = sqrt2 * mu / a', a' = sigma'
                d1t = math.sqrt(2.0) * mu_k / sp
                # K3046: delta2 = [2 d_i mu mu' - 2 mu^2 - 1/6 + A^2/6
                #                   + B^2/2] / (sqrt2 a'),  A = 1/sqrt2, B = c(s*)
                d_i = math.sqrt(2.0) / sp
                d2t = (2 * d_i * mu_k * slope - 2 * mu_k * mu_k - 1.0 / 6.0
                       + 0.5 / 6.0 + cB * cB / 2.0) / (math.sqrt(2.0) * sp)
                maxd1 = max(maxd1, abs(d1m - d1t))
                maxd2 = max(maxd2, abs(d2m - d2t) /
                            max(1e-12, abs(d2m), abs(d2t)))
    P("   max |d1_1020 - d1_K3046| = %.3e" % maxd1)
    P("   max rel |d2_1020 - delta2_K3046| = %.3e" % maxd2)
    print("\n".join(out))


if __name__ == "__main__":
    main()
