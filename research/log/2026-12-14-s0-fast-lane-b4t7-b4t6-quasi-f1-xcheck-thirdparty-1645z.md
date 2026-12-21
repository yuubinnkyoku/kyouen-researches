Session start: main at 3431f9ca (the 1645z orphan-reclaim claim,
after the parabola n=43/45/46 partial-record commit).  Scope: s0
fast lane, THIRD-PARTY xcheck of the four newest published kits
(no branch/PR, direct main; 11x11 lane untouched; user's computer
unreachable, scheduled task):

1. parabola-ddim-moment-curve-s0-l3-b4t7-universal-1515z-20261214
   (K2340, B4T7PROOF_OK checks=5,139)
2. parabola-ddim-moment-curve-s0-l3-b4t6-universal-1550z-20261214
   (K2341, B4T6PROOF_OK checks=3,668)
3. parabola-ddim-moment-curve-s0-l3-quasi-uniform-1605z-20261214
   (K2342, QUASIUNIFORM_OK checks=79)
4. parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-1611z-20261214
   (K2343, F1PROOF_OK checks=79)

Claim (before any measurement/verification work): this session
will independently re-verify the four kits with the 1455z X0-X4
protocol: X0 transport sha256 vs the four MANIFESTs, published
verifier re-run x2 byte-identical (upgraded sandbox), and an
INDEPENDENT re-implementation (zero import of the published kit
code: own sym_apply / norm / census BFS / grammar replay from the
README propositions) checking states, per-step incs, closed forms,
cap algebra, immortality/death law, window classification, edge
structure, census biconditional, and the b4-log.json footprint
tie-ins for all four kits.  Results will be published as one xcheck
kit + this log + an Addendum to the s0 cross-walk log.  If any
FINDING (pin mismatch, stale doc, claim discrepancy) surfaces it
will be disclosed and, when doc-level, repaired in a separate
commit before the xcheck kit is published (1455z precedent).

## Outcome (2026-12-14 ~1715Z)

X0-X4 all PASS, zero findings. Kit published:
`research/experiments/parabola-ddim-moment-curve-s0-b4t7-b4t6-quasi-f1-xcheck-thirdparty-1645z-20261214/`
(verifier `scripts/xcheck_1645z.py`, **XCHECK1645Z_OK checks=83232 failures=0**,
two runs byte-identical on stdout/stderr/JSON, < 1 s).

- X0 transport: 21/21 sha256 pins byte-exact (4 kits x 4 files,
  0930z scripts x 4, b4-log.json).
- X5 census reproduction: the independent BFS (zero import; protocol
  core re-implemented from the README description) over m in [1,110]
  at cap 20m gives 26,954 states == b4-log census_total; parent-tree
  canon of family states byte-equal to the grammar words at every
  census-visible point.
- X1 B4T7 (K2340): replay grid 2,244 points (66 wedge pairs x 34 m)
  with G/per-step/total/norm/validity/inc>=6/cap-algebra all OK; edges
  m0-1 (3-block, last inc 2d+4) and m0-2 (X, last inc 8m+2d-4);
  immortal exactly {(2,1),(3,1)}; death law + windows exactly
  {(4,1):39,(5,1):14,(6,1):5,(3,2):10,(4,2):4}, no 1-point window;
  census biconditional 265 visible / 7 pairs, BFS inc == closed form
  and canon == word at every visible point; footprint exactly 7
  schema-matching ray groups (mlo==m0, mhi==110 or death-1, holes [],
  inc law), 0 off-wedge matches.
- X2 B4T6 (K2341): same grid + E1c (hole inc-on-law) and E1c2 (X total
  == INC+6m+4b+2e+6); windows exactly {(3,2):36,(4,1):12,(4,2):6,
  (4,3):2}, no 1-point window; 252 visible / 6 pairs; quasi (2,1)
  prefix@10 / hole@11 / ray[12,110] byte-equal to groups[27] (inc
  180/120, n_ray 99); r2b analog: E1 3-block in census for exactly 7
  pairs (BFS inc on-law), X in census only for (2,1); f(b,e) identity +
  strict monotonicity; footprint 6 groups (5 rays + 1 quasi), 0
  off-wedge.
- X3 quasi-uniform (K2342): F1 (e in [1,6]) and F3 (b in [2,8]) replay
  + closed forms + merge-every-step + hole inc-on-law + prefix law+2e /
  law+16b+66 + the m0-3 skip (the (2,2) push, x==y==3, word idx 2b+4);
  groups[1]/[55]/[124]/[200] byte-equal; T'(b) b in [5,8] and T''(e)
  e in [2,12] canon absent; uniformity C2 over the 3 quasi groups
  (mlo==m0-2, holes==[m0-1], n_ray==110-m0+1, prefix byte-equal, hole
  on-law); quasi ⟺ prefix visible via the g/h/f margins.
- X4 F1 (K2343): replay grid 272 points; e=1 immortal oracle to
  m=1000; e>=2 empty swept to m=1000; E2 sub-prefix escape (6m^2+4m >
  20m at the E1 push for m>=3; 46>40 at m=2; 24>20 at m=1 with the e=1
  prefix state mid-path at cum 18); R2: e=1 kept at every m in
  [1,110], e>=2 never; R3 groups[1] byte-equal, T''(e) absent.

FINDINGS: none. All published r1/r2/r3/r2b field values reproduced
exactly. Epistemic note: independent finite-oracle verification (grids
+ census m in [1,110] + b4-log tie-ins), not a new proof; K2340-K2343
remain universal by their own proof machines, now cross-checked.
