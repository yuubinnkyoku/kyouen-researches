"""mismatch_scan.py — hunt rays whose s*(t) falls inside a same-mod-4
winner-mismatch window (s*_n(t), s*_{n+4}(t)) of the exact model.

For a ray (t, band n) the winner is D_n for s* < s*_n(t) and the min-mu
diagonal window for s* > s*_n(t) (Theorem B'). For the pairs
(n, n+4) with n = 0, 1, 2 the two bands share kappa (k_{n+4} = k_n + 8) and
n mod 4, so ALL O(phi) and O(phi^2)-except-n^2 terms cancel and

    s*_{n+4}(t) - s*_n(t) = sqrt2 * ((n+4)^2 - n^2) * phi^2 + O(phi^3)
                           = (16, 24, 32) * sqrt2 * phi^2 + O(phi^3)  > 0.

A ray with s*(t) inside this window therefore has DIFFERENT winner types in
the two bands — the directly observable consequence of the n^2 term. The
expected number of such rays is sum_t window(t) ~ O(1), concentrated at
small t (Part E of bprime_audit.py); this script scans t in [TLO, THI]
with the exact model roots and reports every candidate plus the near-miss
controls on both sides of each window.

Stage 1 (float prefilter): |s*(t) - sqrt2/8| < 0.0007 + 50*phi^2.
Stage 2 (exact model): bisection roots s*_n(t), s*_{n+4}(t); classify.

Usage: mismatch_scan.py TLO THI OUT
"""
import math
import sys

import bprime_model as bm

SQ2 = bm.SQ2
S0 = bm.S0
PAIRS = (0, 1, 2)


def classify(t, s, roots):
    """Return list of (pair, inside, margin_in_window_widths) per pair."""
    res = []
    for n in PAIRS:
        rlo, oklo = roots[n]
        rhi, okhi = roots[n + 4]
        if not (oklo and okhi):
            continue
        w = rhi - rlo
        if w <= 0:
            res.append((n, "INVERTED", 0.0, rlo, rhi))
            continue
        m = (s - rlo) / w
        if 0.0 < m < 1.0:
            res.append((n, "INSIDE", m, rlo, rhi))
        elif m <= 0.0:
            res.append((n, "below", m, rlo, rhi))
        else:
            res.append((n, "above", m - 1.0, rlo, rhi))
    return res


def main():
    tlo, thi = int(sys.argv[1]), int(sys.argv[2])
    out_path = sys.argv[3]
    out = []
    out.append("mismatch_scan.py — same-mod-4 winner-mismatch window hunt")
    out.append("scan t in [%d, %d]; window = (s*_n(t), s*_{n+4}(t)) for pairs (0,4),(1,5),(2,6)"
               % (tlo, thi))
    out.append("")
    n_cand = n_inside = 0
    inside_rows = []
    near_rows = []
    for t in range(tlo, thi + 1):
        phi = math.atan(1.0 / t)
        s = bm.sstar_of_t(t)
        if abs(s - S0) > 0.0007 + 50.0 * phi * phi:
            continue
        n_cand += 1
        roots = {}
        for n in range(7):
            roots[n] = bm.root_sn(t, n)
        for n, tag, m, rlo, rhi in classify(t, s, roots):
            if tag == "INSIDE":
                n_inside += 1
                inside_rows.append((t, n, m, s, rlo, rhi))
            elif tag in ("below", "above") and abs(m) < 0.5:
                near_rows.append((t, n, tag, m, s, rlo, rhi))
    out.append("stage-1 candidates: %d" % n_cand)
    out.append("INSIDE rays: %d" % n_inside)
    out.append("")
    out.append("=== INSIDE (mismatch predicted: band n -> diag, band n+4 -> D_n) ===")
    out.append("     t | pair | m (pos in window) | s*(t)       | s*_n(t)     "
               "| s*_{n+4}(t)  | width/phi^2 vs target")
    for t, n, m, s, rlo, rhi in sorted(inside_rows):
        phi = math.atan(1.0 / t)
        tgt = {0: 16 * SQ2, 1: 24 * SQ2, 2: 32 * SQ2}[n]
        out.append("%7d | (%d,%d) | %+9.4f | %.12f | %.12f | %.12f | %.4f vs %.4f"
                   % (t, n, n + 4, m, s, rlo, rhi, (rhi - rlo) / phi ** 2, tgt))
    out.append("")
    out.append("=== near-miss controls (|margin| < 0.5 window widths) ===")
    out.append("     t | pair | side  | margin      | s*(t)       | s*_n(t)     | s*_{n+4}(t)")
    for t, n, tag, m, s, rlo, rhi in sorted(near_rows):
        out.append("%7d | (%d,%d) | %-5s | %+9.4f | %.12f | %.12f | %.12f"
                   % (t, n, n + 4, tag, m, s, rlo, rhi))
    txt = "\n".join(out) + "\n"
    with open(out_path, "w") as f:
        f.write(txt)
    print(txt)


if __name__ == "__main__":
    main()
