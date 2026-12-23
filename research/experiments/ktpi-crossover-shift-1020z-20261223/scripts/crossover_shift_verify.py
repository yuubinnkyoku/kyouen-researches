#!/usr/bin/env python3
r"""crossover_shift_verify.py -- the O(phi) crossover-shift theorem for all
eight winner-map constants (b_0, c_1..c_7), 1020z session.

THEORY (proved in notes/crossover-shift-proof.md):

For a ray (k, t), k even, s* = frac(s), band n, kappa = k mod 8,
phi = atan(1/t), u = s*/4, kappa' = kappa/8:

  (A') K3039 Theorem A extends to ALL s* in (0,1) \ {1/3, 1/2} (hi range too):
       W_best_diag = 2 N^k sin(phi) sin(pi/4 + 2 phi |mu|),
       mu = min_m |frac_bar(beta_m + 1/2)|,
       beta_m = kappa' - n/4 - sigma_m(2m+1) u (mod 1),
       sigma_m(2m+1) = (1, -3, 5, -7).
       This closes K3044's "hi range is data-verified only" gap.
  (F)  Every family winner window is W = 2 N^k sin(sigma phi) cos(c phi):
       W/(N^k phi) = 2 sigma (1 + e phi^2 + O(phi^4)) with
       e = -(sigma^2/6 + c^2/2): there is NO O(phi) term (P2).
  (W)  The crossover s*_x between the diag window and the family adjacent at
       constant c_k satisfies, for fixed (kappa, n) as phi -> 0:
         s*_x = c_k + d1 phi + d2 phi^2 + O(phi^3),
         d1 = sqrt(2) mu_k / sigma'_k,
         d2 = [ sqrt(2) (2 mu'_k d1 - 2 mu_k^2 - 1/6)
                + sigma_k (sigma_k^2/3 + c_k^2) ] / (2 sigma'_k),
       where (sigma_k, c_k, sigma'_k) is the family table at s* = c_k and
       (mu_k, mu'_k) are the active-residue value and slope there
       (both depend only on kappa and n mod 4). mu'' = 0 (piecewise linear).
       The b_0 row (ZS: sigma = 4 s*, c = 4n) reproduces K3039 Theorem B
       (n=0) AND Theorem B' (n>=1) in closed form (P6):
         d1 = (sqrt2/4) mu0,
         d2 = (sqrt2/8) (8 n^2 - 1/12 - 2 mu0^2 + (sqrt2/2) mu0 mu1).
  (U)  Uniform corollary: mu >= 0 and the family side is phi^2-clean, so d1
       always shifts the crossover AGAINST the diag region (the family
       window's territory extends past the nominal constant by
       sqrt(2) mu_k phi / |sigma'_k|). This explains every observed
       winner-map O(phi) shift sign at once, including all five K3044
       observations.

Family table (sigma(s*), c(s*)) and constants (K3045 windows):
  ZS (ph0, b_0): sigma = 4 s*,       c = 4n            (sigma' = 4)
  F  (ph1, c_1): sigma = 1 - s*,     c = 4n+1+s*       (sigma' = -1)
  E  (ph2, c_2): sigma = 2 s*,       c = 4n+2          (sigma' = 2)
  G  (ph2, c_3): sigma = 2 - 3 s*,   c = 4n+2+s*       (sigma' = -3)
  J  (ph3, c_4): sigma = 3 s* - 1,   c = 4n+3-s*       (sigma' = 3)
  H  (ph3, c_5): sigma = 2 - 2 s*,   c = 4n+2+2 s*    (sigma' = -2)
  H' (ph4, c_6): sigma = s*,         c = 4n+4-s*      (sigma' = 1)
  I  (ph5, c_7): sigma = 4 - 4 s*,   c = 4n+4         (sigma' = -4)
  b_0 = sqrt2/8, c_1 = 1-sqrt2/2, c_2 = sqrt2/4, c_3 = (4-sqrt2)/6,
  c_4 = (2+sqrt2)/6, c_5 = 1-sqrt2/4, c_6 = sqrt2/2, c_7 = 1-sqrt2/8.
  diag wins BELOW c_k for k in {c_1, c_3, c_5, c_7}, ABOVE for the rest.

Verification phases:
  P0  residue formula vs geometric mu (actual rung angles), every record
  P1  Theorem A' value formula vs recorded Wdiag, every record
  P2  family phi^2 coefficient e: Richardson vs closed form (valid grid)
  PN  d1, d2 vs Richardson-extracted numeric coefficients from exact
      root-finding on the two closed forms, 8 families x 4 kappa x 4 n
  P6  b_0 row vs K3039 Theorem B / B' published closed forms (16 cases)
  P3  expansion vs numerically solved exact crossover, per near-record
      (stratified: asymptotic regime c*phi <= 0.15 vs all)
  P4  winner-side classification: leading vs 1st vs 2nd order
  P5  bracket ordering/containment for corpus crossover brackets

Usage: crossover_shift_verify.py DATA_DIR OUT
"""
import json, math, os, sys, glob

SQ2 = math.sqrt(2.0)
SIG = (1.0, -3.0, 5.0, -7.0)   # sigma_m(2m+1)
CONSTS = {
    "b_0": SQ2 / 8.0,
    "c_1": 1.0 - SQ2 / 2.0,
    "c_2": SQ2 / 4.0,
    "c_3": (4.0 - SQ2) / 6.0,
    "c_4": (2.0 + SQ2) / 6.0,
    "c_5": 1.0 - SQ2 / 4.0,
    "c_6": SQ2 / 2.0,
    "c_7": 1.0 - SQ2 / 8.0,
}
DIAG_BELOW = ("c_1", "c_3", "c_5", "c_7")   # diag wins below the constant
# phase (window) validity of each family form in s*
PHASE = {
    "b_0": (0.0, 0.25),
    "c_1": (0.25, 1.0 / 3.0),
    "c_2": (1.0 / 3.0, 0.5),
    "c_3": (1.0 / 3.0, 0.5),
    "c_4": (0.5, 2.0 / 3.0),
    "c_5": (0.5, 2.0 / 3.0),
    "c_6": (2.0 / 3.0, 0.75),
    "c_7": (0.75, 1.0),
}


def frac_bar(x):
    y = x - math.floor(x + 0.5)
    if y <= -0.5:
        y += 1.0
    return y


def mu_of(kappa, n, u):
    """min_m |frac_bar(beta_m + 1/2)|; returns (mu, m*, slope, fb)."""
    kp = (kappa % 8) / 8.0
    best = None
    for m in range(4):
        beta = frac_bar(kp - n / 4.0 - SIG[m] * u)
        fb = frac_bar(beta + 0.5)
        mu_m = abs(fb)
        slope = -SIG[m] * (1.0 if fb >= 0 else -1.0) / 4.0  # dmu/ds*
        if best is None or mu_m < best[0] - 1e-15:
            best = (mu_m, m, slope, fb)
    return best


def mu_geometric(k, t, s, wide=4):
    phi = math.atan(1.0 / t)
    rungs = set()
    for m in range(4):
        c = (2 * m + 1) * k / 8.0 - (2 * m + 1) * s / 4.0
        r0 = int(round(c))
        for r in range(r0 - wide, r0 + wide + 1):
            if 1 <= r <= k:
                rungs.add(r)
    resset = set()
    for r in rungs:
        off = abs(math.sin(2.0 * r * phi))
        ha = abs(math.cos(2.0 * r * phi))
        th = math.atan2(ha, off)
        for a in (th, math.pi / 2 - th):
            dev = a - math.pi / 4
            if abs(dev) < (wide + 1.5) * 2 * phi:
                resset.add(round((dev / (2 * phi)) % 1.0, 9))
    mu = 1.0
    for x in resset:
        mu = min(mu, abs(frac_bar(x + 0.5)))
    return mu


def fam_params(name, sf, n):
    """(sigma, c, sigma') of the family window at s* = sf, band n."""
    if name == "b_0":
        return 4.0 * sf, 4.0 * n, 4.0
    if name == "c_1":
        return 1.0 - sf, 4 * n + 1 + sf, -1.0
    if name == "c_2":
        return 2.0 * sf, 4 * n + 2.0, 2.0
    if name == "c_3":
        return 2.0 - 3.0 * sf, 4 * n + 2 + sf, -3.0
    if name == "c_4":
        return 3.0 * sf - 1.0, 4 * n + 3 - sf, 3.0
    if name == "c_5":
        return 2.0 - 2.0 * sf, 4 * n + 2 + 2 * sf, -2.0
    if name == "c_6":
        return sf, 4 * n + 4 - sf, 1.0
    if name == "c_7":
        return 4.0 - 4.0 * sf, 4 * n + 4.0, -4.0
    raise ValueError(name)


def W_fam(name, sf, n, phi):
    sig, c, _ = fam_params(name, sf, n)
    return 2.0 * math.sin(sig * phi) * math.cos(c * phi)


def W_diag(kappa, n, sf, phi):
    mu, _, _, _ = mu_of(kappa, n, sf / 4.0)
    return 2.0 * math.sin(phi) * math.sin(math.pi / 4 + 2 * phi * mu)


def minTT_formula(sf, phi):
    sig = min(sf, 1.0 - sf)
    if sig < 0.25:
        return 2.0 * math.sin(4 * sig * phi)
    if sig < 1.0 / 3.0:
        return 2.0 * math.sin(2 * (1 - 2 * sig) * phi)
    return 2.0 * math.sin(2 * sig * phi)


def clean_domain(t, n):
    phi = math.atan(1.0 / t)
    rho = math.pi / (2.0 * phi)
    return t >= 18 and rho / 4.0 - 3.0 > 2 * n + 2.5


def coeffs(name, kappa, n):
    """(c0, d1, d2, mu_k, slope_k) of Theorem W for this structure."""
    c0 = CONSTS[name]
    mu_k, m_k, slope_k, fb_k = mu_of(kappa, n, c0 / 4.0)
    sig, c, sigp = fam_params(name, c0, n)
    d1 = SQ2 * mu_k / sigp
    d2 = (SQ2 * (2 * slope_k * d1 - 2 * mu_k * mu_k - 1.0 / 6.0)
           + sig * (sig * sig / 3.0 + c * c)) / (2.0 * sigp)
    return c0, d1, d2, mu_k, slope_k


def shift(name, kappa, n, phi):
    """(d1, d2, mu_k, s1, s2) for the record's structure."""
    c0, d1, d2, mu_k, _ = coeffs(name, kappa, n)
    return (d1, d2, mu_k, c0 + d1 * phi,
            c0 + d1 * phi + d2 * phi * phi)


def solve_crossover(name, kappa, n, phi, halfw=0.02):
    """Exact root of W_diag = W_fam near c_k (closed forms only)."""
    c0 = CONSTS[name]

    def f(sf):
        return W_diag(kappa, n, sf, phi) - W_fam(name, sf, n, phi)

    a, b = c0 - halfw, c0 + halfw
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        return None
    for _ in range(200):
        mid = 0.5 * (a + b)
        fm = f(mid)
        if fa * fm <= 0:
            b, fb = mid, fm
        else:
            a, fa = mid, fm
    return 0.5 * (a + b)


def load(dirpath):
    recs = []
    for fn in sorted(glob.glob(os.path.join(dirpath, "*.jsonl"))):
        if "ediag" in os.path.basename(fn):
            continue
        with open(fn) as f:
            for line in f:
                line = line.strip()
                if line:
                    recs.append(json.loads(line))
    # dedup by (k, t, band_n): hi-rays overlaps earlier tscan batches
    seen = set()
    out = []
    for r in recs:
        key = (r["k"], r["t"], r.get("band_n"))
        if key in seen:
            continue
        seen.add(key)
        out.append(r)
    return out


def recorded_winner(rec):
    """'fam' if the recorded best tp window beats the recorded diag window."""
    diag_ratio = rec["Wdiag_over_m"] / rec["minTT_over_m"]
    return "fam" if rec["shadow_ratio"] < diag_ratio * (1 - 1e-12) else "diag"


def main():
    data_dir, out = sys.argv[1], sys.argv[2]
    L = []

    def P(s=""):
        L.append(s)
        print(s, flush=True)

    recs = load(data_dir)
    P("== corpus: %d records, deduplicated by (k,t,band_n) "
      "(0920z tscan A/B/C + 0952z hi-rays) ==" % len(recs))

    # ---------- P0 ----------
    P("")
    P("== P0: closed-form mu vs geometric mu (per record) ==")
    n_ok = n_tot = 0
    max_dev = 0.0
    for rec in recs:
        k, t, s = rec["k"], rec["t"], rec["s"]
        sf = rec["s_frac"]
        n = rec.get("band_n", int(math.floor(rec["s"])))
        mu_cf, _, _, _ = mu_of(k % 8, n, sf / 4.0)
        mu_g = mu_geometric(k, t, s)
        n_tot += 1
        dev = abs(mu_cf - mu_g)
        max_dev = max(max_dev, dev)
        if dev < 1e-9:
            n_ok += 1
        elif len(L) < 4000:
            P("  P0 MISS k=%d t=%d n=%d sf=%.8f mu_cf=%.8f mu_geo=%.8f" %
              (k, t, n, sf, mu_cf, mu_g))
    P("P0: %d/%d match, max |mu_cf - mu_geo| = %.3e" % (n_ok, n_tot, max_dev))

    # ---------- P1 ----------
    P("")
    P("== P1: Theorem A' (all-s* extension): W_best_diag formula ==")
    n_ok = n_tot = 0
    max_rel = 0.0
    worst = None
    for rec in recs:
        k, t, s = rec["k"], rec["t"], rec["s"]
        sf = rec["s_frac"]
        n = rec.get("band_n", int(math.floor(rec["s"])))
        if not clean_domain(t, n):
            continue
        if min(sf, 1 - sf) < 1e-4 or abs(sf - 1 / 3) < 1e-6 or abs(sf - 0.5) < 1e-6:
            continue
        phi = math.atan(1.0 / t)
        mu, _, _, _ = mu_of(k % 8, n, sf / 4.0)
        w_pred = 2.0 * math.sin(phi) * math.sin(math.pi / 4 + 2 * phi * mu)
        w_rec = rec["Wdiag_over_m"]
        rel = abs(w_pred - w_rec) / w_rec
        n_tot += 1
        if rel < 3e-9:
            n_ok += 1
        if rel > max_rel:
            max_rel, worst = rel, (k, t, n, sf)
    P("P1: %d/%d within 3e-9, max rel dev %.3e (worst k=%s t=%s n=%s sf=%s)" %
      (n_ok, n_tot, max_rel, worst[0], worst[1], worst[2],
       ("%.6f" % worst[3]) if worst else "-"))

    # ---------- P2 ----------
    P("")
    P("== P2: family phi^2 coefficient e (Richardson vs closed form) ==")
    P("   grid: t in {400, 1000, 2500} x n in {0,3,6} x 8 families")
    P("   (validity c*phi <= 0.07 everywhere on this grid)")
    n_check = 0
    max_rel = 0.0
    for name in CONSTS:
        for n in (0, 3, 6):
            for t in (400, 1000, 2500):
                phi = math.atan(1.0 / t)
                sf0 = CONSTS[name]
                sig, c, _ = fam_params(name, sf0, n)
                e_cf = -(sig * sig / 6.0 + c * c / 2.0)
                a0 = 2.0 * sig
                r1 = W_fam(name, sf0, n, phi) / (a0 * phi)
                r2 = W_fam(name, sf0, n, phi / 2.0) / (a0 * phi / 2.0)
                e_num = (r1 - 1.0) / (phi * phi)
                e_num2 = (r2 - 1.0) / (phi * phi / 4.0)
                e_rich = (4.0 * e_num2 - e_num) / 3.0
                rel = abs(e_rich - e_cf) / abs(e_cf)
                max_rel = max(max_rel, rel)
                n_check += 1
    P("P2: %d grid checks, max REL |e_Richardson - e_closed| = %.3e" %
      (n_check, max_rel))

    # ---------- PN ----------
    P("")
    P("== PN: d1, d2 vs numeric Richardson extraction (exact root-find) ==")
    P("   per case: solve s_x(phi) from the two closed forms; the fit window")
    P("   is 0.7 x the distance to the nearest mu-piece boundary (the active")
    P("   residue zero-crossings / ties: exact-diagonal resonances at s* =")
    P("   (kappa/2 - n + 2 + 4z)/sigma_m(2m+1), e.g. j/7 near c_1..c_6);")
    P("   extract d1_num (Richardson on delta/phi) and")
    P("   d2_num (double Richardson on (delta/phi - d1)/phi) at phi_e with")
    P("   c*phi_e ~ 6e-4 (deep asymptotic regime). 8 fams x 4 kappa x 4 n.")
    def tie_dist(name, kap, n):
        """distance from c_k to the nearest residue tie, each side."""
        c0 = CONSTS[name]
        mu0, m0, sl0, _ = mu_of(kap, n, c0 / 4.0)
        out = []
        for sign in (-1.0, 1.0):
            step = 1e-6
            d = 0.0
            prev_ok = True
            while d < 0.03:
                d2_ = d + step
                s = c0 + sign * d2_
                mu_i, m_i, _, _ = mu_of(kap, n, s / 4.0)
                ok = (m_i == m0 and
                      abs(mu_i - (mu0 + sl0 * (s - c0))) < 1e-12)
                if not ok:
                    lo_d, hi_d = d, d2_
                    for _ in range(40):
                        mid_d = 0.5 * (lo_d + hi_d)
                        s = c0 + sign * mid_d
                        mu_i, m_i, _, _ = mu_of(kap, n, s / 4.0)
                        if m_i == m0 and abs(mu_i - (mu0 + sl0 * (s - c0))) < 1e-12:
                            lo_d = mid_d
                        else:
                            hi_d = mid_d
                    d = hi_d
                    break
                d = d2_
                step *= 1.6
            out.append(d if d < 0.03 else 0.03)
        return min(out)

    pn_cases = 0
    pn_skip = 0
    max_e1 = max_e2 = max_e2n = 0.0
    worst1 = worst2 = worst2n = None
    for name in CONSTS:
        for kap in (0, 2, 4, 6):
            for n in (0, 1, 2, 3):
                c0 = CONSTS[name]
                _, d1f, d2f, _, _ = coeffs(name, kap, n)
                halfw = 0.7 * min(tie_dist(name, kap, n), 0.025)
                if halfw < 1e-4:
                    pn_skip += 1
                    continue
                # keep the largest-phi root inside the window
                pmax = min(0.15 / (4 * n + 5.0), 0.03,
                           0.35 * halfw / max(abs(d1f), 1e-9),
                           math.sqrt(0.35 * halfw / max(abs(d2f), 1e-9)))
                phis = [pmax * (0.5 ** i) for i in range(14)]
                phi_e = phis[8]
                g1 = {}
                for i in range(8, 14):
                    ph = phis[i]
                    sx = solve_crossover(name, kap, n, ph, halfw=halfw)
                    if sx is None:
                        break
                    g1[i] = (sx - c0) / ph
                if len(g1) < 6:
                    pn_skip += 1
                    continue
                # d1_num: A(i) = 2 g1(i+1) - g1(i) = d1 - (d3/2) phi_i^2 ...
                #         d1_num = (4 A(9) - A(8)) / 3 = d1 + O(phi^3)
                A = lambda i: 2 * g1[i + 1] - g1[i]
                d1_num = (4 * A(9) - A(8)) / 3.0
                # d2_num: B(i) = (g1(i) - d1)/phi_i = d2 + d3 phi + d4 phi^2
                #         D(i) = 2 B(i+1) - B(i) = d2 - (d4/2) phi^2 ...
                #         d2_num = (4 D(9) - D(8)) / 3 = d2 + O(phi^4)
                B = lambda i: (g1[i] - d1f) / phis[i]
                D = lambda i: 2 * B(i + 1) - B(i)
                d2_num = (4 * D(9) - D(8)) / 3.0
                e1 = abs(d1_num - d1f) / max(abs(d1f), 1e-4)
                e2 = abs(d2_num - d2f) / max(abs(d2f), 1e-3)
                e2n = abs(d2_num - d2f) / max(abs(d2f), 5e-2)
                if e2n > max_e2n:
                    max_e2n, worst2n = e2n, (name, kap, n)
                pn_cases += 1
                if e1 > max_e1:
                    max_e1, worst1 = e1, (name, kap, n)
                if e2 > max_e2:
                    max_e2, worst2 = e2, (name, kap, n)
    P("PN: %d cases (%d skipped: window or root unavailable), "
      "max rel dev d1 = %.3e (worst %s), d2 = %.3e (worst %s)" %
      (pn_cases, pn_skip, max_e1, worst1, max_e2, worst2))
    P("PN: d2 dev normalized by max(|d2|, 0.05) (de-amplified for small-|d2|"
      " cases): max = %.3e (worst %s)" % (max_e2n, worst2n))

    # ---------- P6 ----------
    P("")
    P("== P6: b_0/ZS row vs K3039 Theorem B (n=0) and B' (n>=1) closed forms ==")
    P("   published: d1_pub = (sqrt2/4) mu0")
    P("             d2_pub = (sqrt2/8)(8n^2 - 1/12 - 2mu0^2 + (sqrt2/2)mu0 mu1)")
    n_ok = 0
    max_dev = 0.0
    for kap in (0, 2, 4, 6):
        for n in (0, 1, 2, 3):
            c0, d1f, d2f, mu0, mu1 = coeffs("b_0", kap, n)
            d1_pub = SQ2 * mu0 / 4.0
            d2_pub = (SQ2 / 8.0) * (8.0 * n * n - 1.0 / 12.0 - 2 * mu0 * mu0
                                    + (SQ2 / 2.0) * mu0 * mu1)
            dev = max(abs(d1f - d1_pub), abs(d2f - d2_pub))
            max_dev = max(max_dev, dev)
            if dev < 5e-15:
                n_ok += 1
            else:
                P("  P6 MISS kap=%d n=%d d1 %.12f vs %.12f, d2 %.12f vs %.12f" %
                  (kap, n, d1f, d1_pub, d2f, d2_pub))
    P("P6: %d/16 kappa-band cases match the published closed forms, "
      "max dev %.3e" % (n_ok, max_dev))
    P("   (b_0 c-table spot check: kappa=0 d1 = %.12f, published "
      "(8sqrt2-7)/64 = %.12f)" %
      (coeffs("b_0", 0, 0)[1], (8 * SQ2 - 7) / 64.0))

    # ---------- P3 + P4 ----------
    P("")
    P("== P3/P4: crossover expansion vs exact; winner classification ==")
    P("   near-record window |sf - c_k| <= 0.03, restricted to the family's")
    P("   phase; stratified by c*phi (asymptotic regime c*phi <= 0.15).")
    tot = {"lead": 0, "w1": 0, "w2": 0, "n": 0}
    tot_a = {"lead": 0, "w1": 0, "w2": 0, "n": 0}
    for name in CONSTS:
        c0 = CONSTS[name]
        plo, phi_hi = PHASE[name]
        rows = []
        for rec in recs:
            k, t = rec["k"], rec["t"]
            sf = rec["s_frac"]
            n = rec.get("band_n", int(math.floor(rec["s"])))
            if n > 6 or not clean_domain(t, n):
                continue
            if name == "b_0" and n != 0:
                continue
            if abs(sf - c0) > 0.03:
                continue
            if not (plo < sf < phi_hi):
                continue
            phi = math.atan(1.0 / t)
            d1, d2, mu_k, s1, s2 = shift(name, k % 8, n, phi)
            sx = solve_crossover(name, k % 8, n, phi)
            win = recorded_winner(rec)
            fam_ratio = W_fam(name, sf, n, phi) / minTT_formula(sf, phi)
            adj_ok = (win == "diag") or abs(fam_ratio - rec["shadow_ratio"]) < 1e-9
            diag_below = name in DIAG_BELOW
            lead = "diag" if ((sf < c0) == diag_below) else "fam"
            w1 = "diag" if ((sf < s1) == diag_below) else "fam"
            w2 = "diag" if ((sf < s2) == diag_below) else "fam"
            _, cfam, _ = fam_params(name, c0, n)
            asympt = cfam * phi <= 0.15
            rows.append(dict(k=k, t=t, n=n, sf=sf, kappa=k % 8, phi=phi,
                             mu=mu_k, d1=d1, d2=d2, s1=s1, s2=s2, sx=sx,
                             win=win, lead=lead, w1=w1, w2=w2, adj=adj_ok,
                             asym=asympt))
        if not rows:
            P("%s = %.6f: no near-records in phase" % (name, c0))
            continue
        lead_miss = [r for r in rows if r["lead"] != r["win"]]
        w1_miss = [r for r in rows if r["w1"] != r["win"] and r["adj"]]
        w2_miss = [r for r in rows if r["w2"] != r["win"] and r["adj"]]
        nadj = [r for r in rows if not r["adj"]]
        arows = [r for r in rows if r["asym"]]
        tot["n"] += len(rows)
        tot["lead"] += len(lead_miss)
        tot["w1"] += len([r for r in w1_miss])
        tot["w2"] += len([r for r in w2_miss])
        tot_a["n"] += len(arows)
        tot_a["lead"] += len([r for r in lead_miss if r["asym"]])
        tot_a["w1"] += len([r for r in w1_miss if r["asym"]])
        tot_a["w2"] += len([r for r in w2_miss if r["asym"]])
        res0 = [abs(r["sx"] - c0) for r in rows if r["sx"] is not None]
        res1 = [abs(r["sx"] - r["s1"]) for r in rows if r["sx"] is not None]
        res2 = [abs(r["sx"] - r["s2"]) for r in rows if r["sx"] is not None]
        imp1 = [abs(r["sx"] - r["s1"]) / max(abs(r["sx"] - c0), 1e-300)
                for r in rows if r["sx"] is not None]
        P("%s = %.6f: %d near-records in phase (adjacency fails %d) | "
          "leading misses %d -> 1st-order %d -> 2nd-order %d" %
          (name, c0, len(rows), len(nadj), len(lead_miss), len(w1_miss),
           len(w2_miss)))
        if res1:
            P("   exact vs leading: max %.3e | vs d1*phi: max %.3e | "
              "vs d1*phi+d2*phi^2: max %.3e | 1st-order shrinks the gap "
              "by up to %.1fx" %
              (max(res0), max(res1), max(res2),
               (1.0 / min(imp1)) if imp1 else float("nan")))
        # shift-ratio table: (sx - c0)/(d1*phi) should -> 1 for small phi
        big = sorted([r for r in rows if r["sx"] is not None and r["adj"]],
                     key=lambda r: r["phi"])[:3]
        for r in big:
            ratio = (r["sx"] - c0) / (r["d1"] * r["phi"]) if r["d1"] else float("nan")
            P("   small-phi: k=%d t=%d n=%d kap=%d phi=%.2e c*phi=%.3f "
              "(sx-c0)/(d1 phi) = %.6f" %
              (r["k"], r["t"], r["n"], r["kappa"], r["phi"],
               4 * r["n"] * r["phi"] + 5 * r["phi"], ratio))
        for r in lead_miss:
            P("   LEADING MISS: k=%d t=%d n=%d kappa=%d sf=%.8f "
              "(delta=%.2e) win=%s mu=%.6f s1=%.8f s2=%.8f sx=%s" %
              (r["k"], r["t"], r["n"], r["kappa"], r["sf"], r["sf"] - c0,
               r["win"], r["mu"], r["s1"], r["s2"],
               ("%.8f" % r["sx"]) if r["sx"] else "none"))
        for r in w1_miss:
            P("   1st-ORDER MISS: k=%d t=%d n=%d sf=%.8f win=%s s1=%.8f "
              "s2=%.8f sx=%s c*phi=%.3f" %
              (r["k"], r["t"], r["n"], r["sf"], r["win"], r["s1"], r["s2"],
               ("%.8f" % r["sx"]) if r["sx"] else "none",
               4 * r["n"] * r["phi"] + 5 * r["phi"]))
        for r in w2_miss:
            P("   2nd-ORDER MISS: k=%d t=%d n=%d sf=%.8f win=%s s2=%.8f "
              "c*phi=%.3f" %
              (r["k"], r["t"], r["n"], r["sf"], r["win"], r["s2"],
               4 * r["n"] * r["phi"] + 5 * r["phi"]))
        for r in nadj:
            P("   ADJACENCY: k=%d t=%d n=%d sf=%.6f win=%s shadow=%.8f "
              "(phase: family form invalid here)" %
              (r["k"], r["t"], r["n"], r["sf"], r["win"], r["sf"] and
               rec["shadow_ratio"] if False else 0.0))
    P("TOTAL near-records %d: leading misses %d -> 1st-order %d -> "
      "2nd-order %d" % (tot["n"], tot["lead"], tot["w1"], tot["w2"]))
    P("  asymptotic subset (c*phi<=0.15): %d records: leading %d -> "
      "1st %d -> 2nd %d" %
      (tot_a["n"], tot_a["lead"], tot_a["w1"], tot_a["w2"]))

    # ---------- P5 ----------
    P("")
    P("== P5: winner-flip brackets (per band, adjacent records) ==")
    P("   tight (width<=0.05): attributed to the nearest constant; both")
    P("   endpoints must sit on the correct side of their own predicted")
    P("   crossover s2, and the exact solved crossovers must stay within")
    P("   4*(|d1|*phi + |d2|*phi^2) + 1e-5 of the constant.")
    P("   wide: report the constants whose flip direction matches.")
    n_tight = n_ok = 0
    n_wide = 0
    for band in sorted(set(r.get("band_n", 0) for r in recs)):
        br = sorted(((r["s_frac"], r) for r in recs
                     if r.get("band_n", 0) == band), key=lambda x: x[0])
        seen = set()
        for i in range(len(br) - 1):
            sf_a, ra = br[i]
            sf_b, rb = br[i + 1]
            wa, wb = recorded_winner(ra), recorded_winner(rb)
            if wa == wb:
                continue
            key = (round(sf_a, 4), round(sf_b, 4))
            if key in seen:
                continue
            seen.add(key)
            mid = 0.5 * (sf_a + sf_b)
            tight = (sf_b - sf_a) <= 0.05
            cands = [nm for nm in CONSTS
                     if abs(mid - CONSTS[nm]) <= 0.045
                     and (nm != "b_0" or band == 0)]
            if tight:
                # nearest constant only
                cands = [min(CONSTS, key=lambda nm: abs(mid - CONSTS[nm]))
                         ] if cands else []
            for name in cands:
                c0 = CONSTS[name]
                if tight:
                    n_tight += 1
                    ok = True
                    msgs = []
                    for (sf_x, rec, wt) in ((sf_a, ra, wa), (sf_b, rb, wb)):
                        phi = math.atan(1.0 / rec["t"])
                        d1, d2, mu_k, s1, s2 = shift(name, rec["k"] % 8,
                                                     band, phi)
                        want = "diag" if ((sf_x < s2) == (name in DIAG_BELOW)) \
                            else "fam"
                        sx = solve_crossover(name, rec["k"] % 8, band, phi,
                                             halfw=0.05)
                        near = (sx is None and abs(s2 - c0) <=
                                4 * (abs(d1) * phi + abs(d2) * phi * phi) + 1e-5
                                ) or (sx is not None and abs(sx - c0) <=
                                      4 * (abs(d1) * phi + abs(d2) * phi * phi) + 1e-5)
                        if wt != want or not near:
                            ok = False
                        msgs.append("k=%d t=%d sf=%.5f %s: s2=%.6f sx=%s" %
                                    (rec["k"], rec["t"], sf_x, wt, s2,
                                     ("%.6f" % sx) if sx else "-"))
                    if ok:
                        n_ok += 1
                    P("band %d %s|%s bracket (%.5f, %.5f) @ %s=%.5f "
                      "[TIGHT %s]: %s | %s" %
                      (band, wa, wb, sf_a, sf_b, name, c0,
                       "OK" if ok else "VIOLATION", msgs[0], msgs[1]))
                else:
                    n_wide += 1
                    # direction: upward flip (fam->diag) matches diag-above
                    upward = (wa == "fam" and wb == "diag")
                    dmatch = (name not in DIAG_BELOW) == upward
                    P("band %d %s|%s bracket (%.5f, %.5f) @ %s=%.5f "
                      "[WIDE]: contained, direction %s" %
                      (band, wa, wb, sf_a, sf_b, name, c0,
                       "MATCH" if dmatch else "mismatch"))
    P("P5: %d tight flip brackets (%d OK, %d VIOLATION), %d wide reports" %
      (n_tight, n_ok, n_tight - n_ok, n_wide))

    with open(out, "w") as f:
        f.write("\n".join(L) + "\n")
    print("written -> %s" % out)


if __name__ == "__main__":
    main()
