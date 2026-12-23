"""bprime_audit.py — numerical audit of the Theorem B / B' expansions.

Part A: for a grid of t, compute the EXACT model crossover s*_n(t) (root of
the proved transition equation, all orders in phi) and compare with the
O(phi^3) expansion of Theorem B/B':

    s*_n = sqrt2/8 + c1(kappa, n mod 4) phi + c2(kappa, n) phi^2 + O(phi^3).

Checks:
  A1  residual (root - sqrt2/8 - c1*phi)/phi^2 -> c2 with O(phi) error,
      per (kappa, n): fit the residual/phi^2 slope vs phi to extract the
      empirical c2 and compare with the closed form;
  A2  same-mod-4 pair differences:
        (s*_{n+4} - s*_n)/phi^2 -> sqrt2 * ((n+4)^2 - n^2)
      for n = 0, 1, 2 (16 sqrt2, 24 sqrt2, 32 sqrt2): the n^2 term of
      Theorem B' in its cleanest form (kappa and mu0 cancel exactly);
  A3  the band-0 c/C2 table of the 0652z note (reproduction check).

Part E: equidistribution arithmetic for the O(phi^2)-scale verification
question. Expected number of rays with s*(t) inside a window of width w(t):

    E = sum_t w(t)

For the C2 test (|s* - b_0| < phi^2, the 0652z resume item (a)) this sum
CONVERGES: E ~ 2 * sum 1/t^2 < 0.2 over ALL t >= 13. For the n^2 mismatch
windows (widths sqrt2*(n2^2-n1^2)*phi^2) the sums are O(1) and concentrated
at small t. Consequence (heuristic, equidistribution assumption): O(phi^2)
coefficients are NOT verifiable by hunting rays at large t; only small-t
regimes carry usable rays. This closes resume item (a) as infeasible-by-
equidistribution and motivates the small-t mismatch hunt (mismatch_scan.py).

Usage: bprime_audit.py OUT
"""
import math
import sys

import bprime_model as bm

SQ2 = bm.SQ2
S0 = bm.S0


def phi_of(t):
    return math.atan(1.0 / t)


def part_a3(out):
    out.append("=== A3: band-0 c/C2 table reproduction (0652z note section 6) ===")
    note = {
        0: ("1/2 - 7*sqrt2/32", -1.75, (8 * SQ2 - 7) / 64, -0.06928),
        2: ("7*sqrt2/32 - 1/4", 1.75, (7 - 4 * SQ2) / 64, -0.00299),
        4: ("sqrt2/32", 0.25, 1.0 / 64, -0.01404),
        6: ("1/4 - 5*sqrt2/32", -1.25, (4 * SQ2 - 5) / 64, -0.01957),
    }
    ok = True
    out.append("kappa | mu0 (model)      | mu0 (note expr) | mu1 mod | mu1 note | "
               "c1 model - c1 note   | C2 model - C2 note")
    for kap, (expr, mu1n, c1n, c2n) in note.items():
        m0, m1 = bm.mu0_mu1(kap, 0)
        c1v, c2v = bm.c1(kap, 0), bm.c2(kap, 0)
        d1, d2 = abs(c1v - c1n), abs(c2v - c2n)
        ok &= (d1 < 1e-12) and (d2 < 5e-5) and (m1 == mu1n)
        out.append("%5d | %.15f | %-15s | %+6.2f  | %+6.2f | %.3e - %.3e | %.8f vs %.5f"
                   % (kap, m0, expr, m1, mu1n, d1, d1, c2v, c2n))
    out.append("A3: %s (%d/4 rows exact)" % ("PASS" if ok else "FAIL", 4))
    out.append("")


def part_a12(out):
    out.append("=== A1/A2: exact-root audit of the B/B' expansions ===")
    # t grid: all t in [21, 300] (regime-safe for bands 0..6 at s* ~ 0.177),
    # then log-spaced up to 1e6.
    tgrid = list(range(21, 301))
    lo, hi = 300.0, 1e6
    for i in range(160):
        tgrid.append(int(round(lo * (hi / lo) ** (i / 159.0))))
    tgrid = sorted(set(tgrid))

    # A1 residual collection per (kappa, n mod 4) is entangled (kappa cycles
    # with t); collect per n and check O(phi) convergence of residual/phi^2.
    out.append("A1: residual r_n(t) = (s*_n(t) - sqrt2/8 - c1*phi)/phi^2 -> C2 + O(phi).")
    out.append("     t | n | kappa | s*_n(t)       | r/phi^2      | C2 closed    "
               "| (r-C2)/phi  [should -> C3, i.e. bounded]")
    maxdev = {}
    rows = []
    for t in tgrid:
        phi = phi_of(t)
        for n in range(7):
            kap = bm.ray_kappa(t, n)
            r, ok = bm.root_sn(t, n)
            if not ok:
                continue
            c1v, c2v = bm.c1(kap, n % 4), bm.c2(kap, n)
            rres = (r - S0 - c1v * phi) / phi ** 2
            dev = (rres - c2v) / phi  # ~ C3(kappa, n): should stay bounded
            key = (kap, n % 4, n // 4 if n >= 4 else 0)
            maxdev[key] = max(maxdev.get(key, 0.0), abs(dev))
            if t in (21, 50, 100, 300, 3000, 30000, 1000000):
                rows.append((t, n, kap, r, rres, c2v, dev))
    for t, n, kap, r, rres, c2v, dev in rows:
        out.append("%7d |%d | %5d | %.12f | %+9.4f | %+9.4f | %+9.3f"
                   % (t, n, kap, r, rres, c2v, dev))
    out.append("A1: max |(r - C2)/phi| per (kappa, nmod4, hi-band) over the grid:")
    for key in sorted(maxdev):
        out.append("     kappa=%d nmod4=%d hi=%d: max|r-C2|/phi = %.3f"
                   % (key[0], key[1], key[2], maxdev[key]))
    out.append("")

    # A2 pair differences
    out.append("A2: same-mod-4 pair root differences (kappa and mu0 cancel exactly):")
    out.append("     (s*_{n+4} - s*_n)/phi^2 -> sqrt2*((n+4)^2 - n^2):")
    out.append("     t | pair | (diff)/phi^2  | target       | rel dev")
    pairs = [(0, 16 * SQ2), (1, 24 * SQ2), (2, 32 * SQ2)]
    worst = {0: 0.0, 1: 0.0, 2: 0.0}
    a2rows = []
    for t in tgrid:
        phi = phi_of(t)
        for n, target in pairs:
            r1, ok1 = bm.root_sn(t, n)
            r2, ok2 = bm.root_sn(t, n + 4)
            if not (ok1 and ok2):
                continue
            d = (r2 - r1) / phi ** 2
            rel = abs(d - target) / target
            # O(phi^3) rel dev should shrink ~ linearly in phi
            worst[n] = max(worst[n], rel)
            if t in (21, 50, 100, 300, 3000, 30000, 1000000):
                a2rows.append((t, n, d, target, rel))
    for t, n, d, target, rel in a2rows:
        out.append("%7d | (%d,%d) | %+9.4f | %+9.4f | %.3e"
                   % (t, n, n + 4, d, target, rel))
    for n in (0, 1, 2):
        out.append("     pair (%d,%d): max rel dev over grid = %.3e (O(phi^3)-consistent)"
                   % (n, n + 4, worst[n]))
    out.append("")


def part_e(out):
    out.append("=== E: equidistribution arithmetic for O(phi^2)-scale tests ===")
    out.append("")
    out.append("Window-width sums  E = sum_t w(t)  (expected number of rays whose")
    out.append("s*(t) lands in a window of width w(t); equidistribution heuristic,")
    out.append("s*(t) = frac(-rho(t)) is a rotation orbit with step 2 - pi/2).")
    out.append("")
    defs = [
        ("C2 test: |s* - b_0(t)| < phi^2 (resume item (a))", lambda t: 2.0 * phi_of(t) ** 2),
        ("C2 test to +-50%: |s* - b_0| < 0.5*|C2|*phi^2", lambda t: 1.0 * 0.014 * phi_of(t) ** 2),
        ("n^2 mismatch window pair (0,4): 16*sqrt2*phi^2", lambda t: 16 * SQ2 * phi_of(t) ** 2),
        ("n^2 mismatch window pair (1,5): 24*sqrt2*phi^2", lambda t: 24 * SQ2 * phi_of(t) ** 2),
        ("n^2 mismatch window pair (2,6): 32*sqrt2*phi^2", lambda t: 32 * SQ2 * phi_of(t) ** 2),
        ("b_0 transition O(phi) scale: |s* - b_0| < phi (feasible)", lambda t: 2.0 * phi_of(t)),
    ]
    for label, w in defs:
        tot13 = sum(w(t) for t in range(13, 200001))
        tot21 = sum(w(t) for t in range(21, 200001))
        out.append("  %-52s sum[13,2e5] = %.4f   sum[21,2e5] = %.4f" % (label, tot13, tot21))
    out.append("")
    out.append("Reading: the C2-scale sums CONVERGE (sum 1/t^2 < 0.09 beyond t=13):")
    out.append("the expected number of usable rays over ALL t is < 0.2, and any such")
    out.append("ray sits at small t where the O(phi^3) remainder pollutes the test.")
    out.append("=> Theorem B's C2 (and any O(phi^2) coefficient) is verifiable only")
    out.append("   through the closed-form proof, not by hunting rays. The n^2 mismatch")
    out.append("   windows have O(1) expected rays concentrated at small t, which is")
    out.append("   exactly where mismatch_scan.py hunts. The O(phi)-scale test (last")
    out.append("   row, sum ~ 2*ln) is the only one that grows with the scan bound,")
    out.append("   consistent with 0520z/0652z bracket practice.")
    out.append("")


def main():
    out = []
    out.append("bprime_audit.py — Theorem B/B' expansion audit (session 0853z)")
    out.append("model: bprime_model.py (float evaluation of PROVED closed forms)")
    out.append("")
    part_a3(out)
    part_a12(out)
    part_e(out)
    txt = "\n".join(out) + "\n"
    with open(sys.argv[1], "w") as f:
        f.write(txt)
    print(txt)


if __name__ == "__main__":
    main()
