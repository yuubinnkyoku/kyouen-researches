# Kit: parabola-ddim-moment-curve-s0-b4t7-b4t6-quasi-f1-xcheck-thirdparty-1645z-20261214

Third-party xcheck (1645z fast-lane session, X0-X4 protocol per the 1455z
precedent) of the four kits published by the parallel sessions:

- K2340 B4T7 universal (`...-l3-b4t7-universal-1515z-20261214`)
- K2341 B4T6 universal (`...-l3-b4t6-universal-1550z-20261214`)
- K2342 quasi-uniform (`...-l3-quasi-uniform-1605z-20261214`)
- K2343 F1 T''(e) universal (`...-l3-f1-tpp-universal-1611z-20261214`)

Verifier: `scripts/xcheck_1645z.py`  (**XCHECK1645Z_OK checks=83232**,
two runs byte-identical on stdout and stderr, < 1 s).

## Protocol

ZERO import of published kit code.  The protocol core (push/sym_apply,
census BFS with parent-tree canon, replay, norm via the sum-of-squares
polynomial, valid-state check) is re-implemented from scratch in the
verifier from the README protocol description.  Only DATA files are read
(published output JSONs, `b4-log.json`), and only after sha256 pin
verification of all 21 dependency files (X0 transport).

## What was verified (all PASS, 83,232 atomic checks)

- **X0 transport**: 21/21 sha256 pins (4 kits x 4 files, 0930z scripts x 4,
  b4-log.json) byte-exact.
- **X5 census reproduction**: the independent BFS over m in [1,110] at
  cap 20m gives **26,954 states total == b4-log census_total** (global
  reproduction from scratch), and the parent-tree canon of family states
  is byte-equal to the grammar words.
- **X1 B4T7**: replay grid 66 wedge pairs x 34 m (2,244 points): status,
  final state G, per-step incs, total closed form, norm identity, state
  validity, inc>=6, cap algebra; edges m0-1 (3-block, last inc 2d+4) and
  m0-2 (X, last inc 8m+2d-4); immortality exactly {(2,1),(3,1)};
  death law death=floor(Q/D)+1 with Q=3(d+1)(b+d+4), D=b+3d-6 on all
  windowed pairs; window classification exactly
  {(4,1):39,(5,1):14,(6,1):5,(3,2):10,(4,2):4}, no 1-point window;
  G monotonicity/corner-kill identities on a box; census biconditional
  G in census ⟺ inc <= 20m with **265 visible points over exactly 7
  pairs**, BFS inc == closed form and canon == grammar word at every
  visible point; b4-log footprint: exactly 7 schema-matching groups
  (all ray, canon == word, mlo == m0, mhi == 110 / death-1, holes [],
  inc law), 0 off-wedge schema matches.
- **X2 B4T6**: same grid (2,244 points) + edges with E1c (hole total
  inc-on-law) and E1c2 (X total == INC+6m+4b+2e+6); immortality
  {(2,1),(3,1)}; death law Q=(b+2)(b+2e+3), D=2b+e-7; windows exactly
  {(3,2):36,(4,1):12,(4,2):6,(4,3):2}, no 1-point window (closest
  (4,3): G=6=1.5D); census biconditional **252 visible / 6 pairs**;
  quasi (2,1): prefix@10 byte-equal to groups[27] anomalous_prefix
  (state AND inc 180), hole@11 3-block inc-on-law 120 and in census,
  ray [12,110] with n_ray 99; r2b analog: E1 3-block in census for
  exactly 7 pairs with BFS inc == closed form, X in census for exactly
  1 pair ((2,1)); prefix visibility f(b,e) identity + monotonicity;
  footprint: exactly 6 groups (5 rays + the quasi (2,1) with mlo=m0-2,
  holes=[m0-1], n_ray=99, anomalous_prefix byte-equal), 0 off-wedge.
- **X3 quasi-uniform**: F1 family (e in [1,6]) replay + per-step
  [8m+2]+[8m-4t+2] + merge-every-step (4 blocks throughout) + cap
  algebra; hole D(m) inc-on-law, prefix law+2e (e=1 the 4-block 18);
  F3 family (b in [2,8]) replay + per-step head + hole inc-on-law +
  prefix law+16b+66 + skip at m0-3 (the (2,2) push, x==y==3, word idx
  2b+4); F3 footprint: b=2 cap-diff constant 100, b=3 window [17,33],
  b=4 [19,21], b in [5,8] empty, groups[55]/[124]/[200] byte-equal
  records, T'(b) canon absent for b in [5,8]; F1 footprint: e=1 cap-diff
  4m, e in [2,12] empty over m in [m0,1000], groups[1] byte-equal,
  T''(e) canon absent for e in [2,12]; uniformity C2: all 3 quasi
  groups satisfy mlo==m0-2, holes==[m0-1], n_ray==110-m0+1, prefix
  byte-equal, hole inc-on-law; quasi ⟺ prefix visible via margins
  g(e), h(e), f(b,e), f(b) identities + strict monotonicity.
- **X4 F1**: replay grid e in [1,8] x 34 m (**272 points**, published
  r1.points) with per-step/total/norm/validity/inc>=6; hole/prefix
  identities for e in [1,8]; e=1 immortality oracle m in [3,1000];
  margins g/h identities + monotonicity (g(1)=2, g(2)=-6, h(1)=8,
  h(2)=-6); E2 sub-prefix: for e in [2,12], m in [1,e-1] the path
  escapes the cap at the E1/E1b push (cumulative 6m^2+4m > 20m for
  m>=3; 46 > 40 at m=2; 24 > 20 at m=1 where the e=1 prefix state
  appears mid-path with cum 18), later steps add >= 6; R2 footprint:
  e=1 kept at EVERY m in [1,110] (prefix@1, hole@2, ray [3,110], canon
  == word), e>=2 never kept (ray/hole/prefix all outside the census);
  R3: groups[1] byte-equal tie-in, T''(e) canon absent e in [2,12];
  published r1/r2/r3 field values all reproduced.

## Epistemic status

This run is an INDEPENDENT finite-oracle cross-check of the published
claims (exhaustive over each stated grid, exact integer arithmetic, and
exhaustive census biconditionals over m in [1,110]), plus byte-level
tie-ins against the published `b4-log.json`.  The kits' universal
claims remain universal by THEIR proofs; this kit adds independent
verification evidence, not new proofs.  No mismatch was found:
**XCHECK1645Z_OK checks=83232 failures=0**.

## Output

- `output/xcheck_output.json`: machine-readable summary (check counts,
  visible pair sets, window tables, footprint group counts).
- `output/xcheck_stdout.txt` / `xcheck_stderr.txt`: the canonical run
  (two runs byte-identical).
