"""Why m = 1 cascades and m >= 2 does not: measure propagation strength.

For every (q, m) we make exactly ONE decision at the root (the first point of
the first spread line is set IN), run counting propagation to fixpoint, and
count how many of the (q+1)(q^2+1) points end up decided.  That number is the
"cascade width" of a single decision, and it is what makes the search either
bite immediately (m = 1) or stay blind for a long time (m >= 2).

We also report, over the whole run of the (7,2) instance for a short budget, the
distribution of trail growth per decision, i.e. how much a decision is worth.
"""

import json
import sys

import geom_from_scratch as G
from spread_csp import SpreadCSP


def cascade_width(q, m):
    pts, lines = G.build_isotropic_lines(q)
    inc = G.incidence(len(pts), lines)
    spread, _ = G.build_spread(len(pts), lines, inc, q)
    sp = set(spread)
    order = list(spread) + [li for li in range(len(lines)) if li not in sp]
    s = SpreadCSP(len(pts), [lines[li] for li in order], m)
    # mirror what solve() does at the root
    s.t0 = s.deadline = 0.0
    s.nodes = 0
    s.timed_out = False
    s.max_depth = 0
    assert s._propagate(range(s.nlines))
    before = sum(1 for x in s.state if x != 0)
    p = s.lines[0][0]
    ok = s._assign(p, 1, s.trail) and s._propagate(s.inc[p])
    after = sum(1 for x in s.state if x != 0)
    affected = sum(1 for li in range(s.nlines) if s.nfree[li] < len(lines[0]))
    forced_out = sum(1 for x in s.state if x == 2)
    return dict(q=q, m=m, npoints=len(pts), assigned_before_decision=before,
                decision_ok=ok, assigned_after_one_decision=after,
                cascade=after - before, forced_out=forced_out,
                lines_touched_by_decision=affected)


def main():
    rows = []
    for q in (3, 5, 7):
        for m in range(1, q + 2):
            r = cascade_width(q, m)
            rows.append(r)
            print("q=%d m=%d: one decision decides %3d of %3d points "
                  "(%d forced OUT), %d/%d lines touched"
                  % (q, m, r["assigned_after_one_decision"], r["npoints"],
                     r["forced_out"], r["lines_touched_by_decision"],
                     r["npoints"]), flush=True)
    with open("runs/cascade_width.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
