# L3 K2338-CORNER-FULLWEDGE: the corner visibility classification on the COMPLETE (infinite) wedge, PROVED; the corner law + edge regime computed beyond the census window

Kit: `parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-1745z-20261214`
Verifier: `scripts/k2338corner_fullwedge.py` -- prints
`K2338FW_OK checks=451 failures=0`; two runs byte-identical on
stdout, stderr (empty) and the output JSON; runtime ~77 s per run.

Continuation of the 1740z singcensus xcheck (its FINDING 1 positive
residue).  The singcensus kit (K2345) computed the K2338 off-lattice
corner law and its f-split on a 220-point box; the 1740z xcheck
extended the computed checks to the complete m_corner <= 110 wedge
domain (29,036 points).  This kit upgrades the VISIBILITY HALF to a
universal statement (PROVED) and extends the computed half past the
census window.

Setting: the K2338 off-lattice grammar
`(0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^f` on the wedge
`W = {(b,d,f) : b >= d+1, d >= 2, 1 <= f <= d-1}`, corner
`m_corner = b+d+f+6`, corner state
`((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m))`, total inc the quadratic
form `QF(b,d,f) = 2(b^2+d^2+f^2+bd+bf+df)+14b+12d+10f+24`, and the
visibility gap `g(b,d,f) = 20*m_corner - QF` (visible iff `g >= 0`,
by the VIS theorem K2310: visible members are exactly
`{inc <= 20m}`).

## THEOREM (PROVED, W1+W2): the 14-point visibility classification on the infinite wedge

`g` is strictly decreasing in each coordinate on `W`, and `g >= 0`
on exactly the 14 points

```
(3,2,1)g90  (4,2,1)g76  (4,3,1)g64  (4,3,2)g54  (5,2,1)g58
(5,3,1)g44  (5,3,2)g32  (5,4,1)g26  (5,4,2)g12  (6,2,1)g36
(6,3,1)g20  (6,3,2)g6   (6,4,1)g0   (7,2,1)g10
```

The 4 with `f = 2` are exactly the published K2338 off-lattice
singletons and the 10 with `f = 1` are exactly the published
proven-side (non-singleton) points.  On the INFINITE wedge there are
no others.

Proof skeleton (each step machine-checked, exact integer/symbolic
arithmetic):

- **W1 (symbolic)**: the coordinate shifts are the exact polynomial
  identities `g(b+1,d,f)-g(b,d,f) = 4-4b-2d-2f`,
  `g(b,d+1,f)-g(b,d,f) = 6-4d-2b-2f`,
  `g(b,d,f+1)-g(b,d,f) = 8-4f-2b-2d` (verified with an exact
  monomial-dict polynomial engine; numeric spot-confirmation on a
  9x7x6 box).  Each shift is affine with ALL variable coefficients
  negative, so its maximum on `W` is at the `W`-minimum `(3,2,1)`:
  `-14`, `-10`, `-6 < 0`.  Hence `g` is strictly decreasing in each
  coordinate on `W`.
- **W2 (finite box)**: `g(b,d,f) <= g(b,2,1) = 108-2b^2` on `W`
  (monotonicity in `d,f`; the `g(b,2,1)` form is verified
  symbolically), and `108-2b^2 >= 0` iff `b <= 7`, so visible
  implies `b <= 7`.  The complete candidate box
  `b in [3,7], d in [2,b-1], f in [1,d-1]` (35 points) is
  enumerated: `g >= 0` exactly on the 14 points, byte-equal to the
  published singcensus S5 sets (the 4 f=2 singletons against the
  b4-log records incl. canon == grammar path; the 10 f=1 points
  verbatim with gaps).

Interpretation note (epistemic precision): the theorem is a pure
arithmetic statement about the gap function.  Reading `g >= 0` as
"census-visible corner" uses the VIS theorem plus the existence of
the corner state at `m_corner` (grammar completion), which is
COMPUTED here (W3-W5) and remains the owner session's universal
promotion target (K2338-OL).  With K2344's OL1-OL2 machinery the
visibility kill needed for K2338-OL is now in place (the direct
analog of K2344's OL3 V-monotonicity).

## COMPUTED (W3-W5): the corner law + edge regime beyond the census window

- **W3**: corner law (completion + corner state + QF) on the
  COMPLETE wedge domain with `m_corner <= 150`: **78,684 points,
  0 failures** (49,648 of them beyond the census window `m <= 110`).
- **W4**: edge regime on the same domain: pre-corner `X'` at
  `m_corner-1` (state + total `QF+6(m_corner-1)`) and open ray at
  `m_corner+k`, `k=1..5` (state + total `QF+2(m_corner-3)k`):
  0 failures.
- **W5**: far-beyond sparse slices up to `m_corner = 1000`
  (1,324 points: the `(d,f)=(2,1)` slice `b <= 991`; the diagonal
  `(k,k-1,k-2)`, `k <= 332`; five extreme structured points), each
  checked for corner + X' + open ray: 0 failures.

## Self-disclosure

One verifier bug was caught by its own machine check before
publication: the `g(b,2,1)` substitution first passed the POLYNOMIALS
`2d` / `f` instead of the CONSTANTS `2` / `1` (a no-op substitution);
the W1 identity check failed, the bug was fixed, and no wrong result
was ever printed.  The protocol core is the same independent
re-implementation as the 1740z xcheck kit (zero import from any
published verifier or dependency).

## Grade and next task

The visibility classification: PROVED (universal, on the infinite
wedge).  The corner law completion/state/QF and the edge regime:
COMPUTED (complete domain `m_corner <= 150` + sparse to 1,000);
their universal promotion (K2338-OL, K2344 OL1-OL3 machinery) is the
owner session's posed next task, for which the visibility half is
now available as a theorem.

## Reproduction

```
cd scripts && python3 k2338corner_fullwedge.py   # ~77 s, prints K2338FW_OK
```

Dependencies (published, pinned, sha256-verified at run time): the
singcensus kit output `singcensus_output.json` (66c5e64f...) and the
1145z `b4-log.json` (c32c178b...).  The verifier reads them from the
local checkout of main (sibling experiment directories).

11x11 empty board: UNKNOWN; verdicts not consumed; check.py /
build.py not run (no repo checkout, fast-lane convention); user's
computer unreachable (scheduled task).
