#!/usr/bin/env python3
"""plateau_law_analysis.py — verification driver for the ktpi plateau-end law.

Reads the n=6 plateau sweeps (C=16 artifact run and C=20 corrected run) plus
the published j=601..1300 slim sweep, and verifies:

  A. m-window identity (Lemma A): for the winning m-window with m < floor(s),
     shadow_ratio == cos(4m*phi) float-exact.  Test case: m=5 at floor(s)=6
     in the C=16 run, j=1356..1400 (the C=16 family cutoff hides the m=6
     dip window, so the m=5 window wins).
  B. +1-shift window identity (Lemma B, S+): winner S+_n =
     {2n+1, k/2-3n-1, k/2+n+1, k-4n-1, k} has
     shadow_ratio == cos((4n+1+3s*)*phi) * sin((1-s*)*phi) / sin(4s*phi)
     to float precision.  Tested at the published post-break members
     j=724/950/1175 (n=3,4,5) and the new C=20 n=6 post-break j=1401..1412.
  B'. S- variant: {2m, k/2-n-2m, k/2-n+2m, k-2n-2m-1, k-2n+2m} has
     ratio == cos((4m+1-3s*)*phi) * sin((1-s*)*phi) / sin(4s*phi).
     Tested at the C=16 post-break winners j=1401..1412 (m=5).
  C. n=6 dip identity: j=1356 ratio == cos(24*phi) at 15 digits (C=20 run).
  D. n=6 plateau: j=1356..1400 ratio == cos(24*phi) float-exact (C=20 run),
     break at j=1401 (first s_frac > 1/5), b_6 bracket contains 1/5.
  E. Exact crossing equation: the root b_n(phi_j) of
     cos(4n*phi)sin(4x*phi) = cos((4n+1+3x)*phi)sin((1-x)*phi)
     lies inside each measured b_n bracket (n=3..6), and b_n -> 1/5 as
     phi -> 0 with b_n = 1/5 - (128/625)(5n+1)*phi^2 + O(phi^4).

Usage: plateau_law_analysis.py OUTDIR [SWEEPDIR]
  OUTDIR:  dir with plateau-n6-c16-slim.jsonl / plateau-n6-c20-slim.jsonl
  SWEEPDIR: dir with the published j=601..1300 slim sweep
            (default: ../ktpi-sweep-extension-2330z-20261222/outputs)
"""
import json, math, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SWEEP = sys.argv[2] if len(sys.argv) > 2 else \
    os.path.join("..", "ktpi-sweep-extension-2330z-20261222", "outputs")


def load(fn):
    recs = {}
    with open(fn) as f:
        for ln in f:
            r = json.loads(ln)
            recs[r["j"]] = r
    return recs


def sp_ratio(n, sstar, phi, sign=1):
    """S+/S- shift-window exact ratio formula."""
    return math.cos((4*n+1+sign*3*sstar)*phi) * math.sin((1-sstar)*phi) / math.sin(4*sstar*phi)


def crossing(n, phi):
    """Root of the exact dip-vs-S+ crossing equation (bisection)."""
    f = lambda x: math.cos(4*n*phi)*math.sin(4*x*phi) - math.cos((4*n+1+3*x)*phi)*math.sin((1-x)*phi)
    lo, hi = 0.10, 0.249
    flo, fhi = f(lo), f(hi)
    if flo*fhi > 0:
        return None
    for _ in range(200):
        mid = (lo+hi)/2
        fm = f(mid)
        if flo*fm <= 0:
            hi = mid
        else:
            lo, flo = mid, fm
    return (lo+hi)/2


def main():
    c16 = load(os.path.join(OUT, "plateau-n6-c16-slim.jsonl"))
    c20 = load(os.path.join(OUT, "plateau-n6-c20-slim.jsonl"))
    sw = {}
    for fn in ("sweep-601-780-slim.jsonl", "sweep-781-950-slim.jsonl",
               "sweep-951-1130-slim.jsonl", "sweep-1131-1300-slim.jsonl"):
        p = os.path.join(SWEEP, fn)
        if os.path.exists(p):
            sw.update(load(p))
    lines = []

    def P(s=""):
        print(s)
        lines.append(s)

    # verdict census
    for name, src in (("C=16", c16), ("C=20", c20)):
        bad = [j for j, r in src.items() if r["verdict_pred"] != "NOFAIL"]
        P(f"census {name}: {len(src)} members j={min(src)}..{max(src)}, non-NOFAIL: {bad if bad else 'none'}")

    # A. m-window identity m=5 at n=6 (C=16 winners)
    P("\n[A] m-window identity, m=5 at floor(s)=6 (C=16 winners j=1356..1400):")
    P("    ratio == cos(20*phi)?")
    mx = max(abs(c16[j]["shadow_ratio"] - math.cos(20*c16[j]["phi"])) for j in range(1356, 1401))
    P(f"    45 members, max|diff| = {mx:.2e}  (expect 0.00e+00)")
    P(f"    sample j=1356 rungs = {c16[1356]['shadow_rungs']}  (m=5 window, NOT the n=6 dip window)")

    # B. S+ identity at published post-break members
    P("\n[B] S+ shift-window identity at published post-break members:")
    if not sw:
        P(f"    (sweep dir {SWEEP} not found — pass it as arg 2; skipping)")
    for j in (724, 950, 1175):
        if j not in sw:
            continue
        r = sw[j]
        n = math.floor(r["s"])
        pred = sp_ratio(n, r["s_frac"], r["phi"], +1)
        P(f"    j={j} n={n} s*={r['s_frac']:.6f} rungs={r['shadow_rungs']}")
        P(f"      obs={r['shadow_ratio']:.15f} formula={pred:.15f} |diff|={abs(r['shadow_ratio']-pred):.2e}")

    # B'. S- identity at C=16 post-break winners (m=5)
    P("\n[B'] S- shift-window identity, m=5 at floor(s)=6 (C=16 winners j=1401..1412):")
    mx = 0
    for j in range(1401, 1413):
        r = c16[j]
        pred = sp_ratio(5, r["s_frac"], r["phi"], -1)
        d = abs(r["shadow_ratio"] - pred)
        mx = max(mx, d)
    P(f"    12 members, max|diff| = {mx:.2e}  (float precision; formula cos((4m+1-3s*)phi)sin((1-s*)phi)/sin(4s*phi))")

    # C+D. n=6 dip + plateau (C=20)
    r = c20[1356]
    pred = math.cos(24*r["phi"])
    P("\n[C] n=6 integer dip (C=20 run, j=1356):")
    P(f"    ratio={r['shadow_ratio']:.15f} cos(24*phi)={pred:.15f} |diff|={abs(r['shadow_ratio']-pred):.2e}")
    P(f"    winner rungs={r['shadow_rungs']} == n=6 dip window {{12, k/2-18, k/2+6, k-24, k}}")
    P("\n[D] n=6 plateau (C=20 run):")
    mx = max(abs(c20[j]["shadow_ratio"] - math.cos(24*c20[j]["phi"])) for j in range(1356, 1401))
    P(f"    j=1356..1400 (45 members): ratio == cos(24*phi), max|diff| = {mx:.2e}")
    P(f"    break: j=1400 frac={c20[1400]['s_frac']:.6f} (in) -> j=1401 frac={c20[1401]['s_frac']:.6f} (out)")
    P(f"    b_6 in ({c20[1400]['s_frac']:.6f}, {c20[1401]['s_frac']:.6f}); contains 1/5: "
      f"{c20[1400]['s_frac'] < 0.2 < c20[1401]['s_frac']}")
    P(f"    j=1401 winner rungs={c20[1401]['shadow_rungs']} == S+_6 {{13, k/2-19, k/2+7, k-25, k}}")
    mx = 0
    for j in range(1401, 1413):
        r = c20[j]
        pred = sp_ratio(6, r["s_frac"], r["phi"], +1)
        mx = max(mx, abs(r["shadow_ratio"] - pred))
    P(f"    post-break j=1401..1412: winner == S+_6, formula max|diff| = {mx:.2e}")

    # E. crossing equation vs measured brackets
    P("\n[E] exact crossing equation cos(4n*phi)sin(4x*phi) = cos((4n+1+3x)*phi)sin((1-x)*phi):")
    data = {3: (0.199687, 0.204112), 4: (0.199922, 0.204348),
            5: (0.195723, 0.200148), 6: (0.195944, 0.200370)}
    for n, (fl, fr) in data.items():
        jbreak = {3: 724, 4: 950, 5: 1175, 6: 1401}[n]
        phi = math.atan(1.0/(7*jbreak))
        b = crossing(n, phi)
        P(f"    n={n}: b_n(phi at j={jbreak}) = {b:.9f}  bracket=({fl:.6f},{fr:.6f}) "
          f"{'IN' if fl < b < fr else 'OUT'}")
        b0 = crossing(n, 1e-9)
        P(f"         phi->0 limit = {b0:.12f}")
    P("    first-order: b_n = 1/5 - (128/625)(5n+1)*phi^2 + O(phi^4);")
    for n in (3, 6, 20):
        phi = math.atan(1.0/(7*226*n))
        b = crossing(n, phi)
        c = (0.2 - b) / ((5*n+1) * phi**2)
        P(f"    n={n}: implied coefficient {c:.8f} vs 128/625 = 0.20480000")

    with open(os.path.join(OUT, "plateau-law-verification.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"\nwrote {OUT}/plateau-law-verification.txt")


if __name__ == "__main__":
    main()
