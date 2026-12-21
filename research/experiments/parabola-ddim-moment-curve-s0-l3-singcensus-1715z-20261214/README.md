# L3 SINGCENSUS: the 26 b4 census singletons fully accounted, and the K2338 off-lattice CORNER LAW (computed) with its full edge regime

Kit: `parabola-ddim-moment-curve-s0-l3-singcensus-1715z-20261214`
Verifier: `scripts/singleton_census.py` -- prints
`SINGCENSUS_OK checks=4946`; two runs byte-identical on
stdout, stderr and output JSON; runtime < 1 s.

Dependencies (published, pinned, sha256-verified at run
time): the 0930z `q20_extract.py`
(`de8329e2...04e191`) and the 1145z `b4-log.json`
(`c32c178b...acb01d`).

## HEADLINE 1: the 26 singleton groups are fully accounted

The published b4 census decomposition (1145z kit, C1-C6)
leaves 255 canon groups; 26 of them are singleton groups
(`n = 1`, one state at one m).  This kit accounts for all
of them, three disjoint classes:

* **9 proved-theorem members** (S2).  Family-grammar replay
  at the singleton's m is byte-equal, in state AND inc, to
  the published closed forms and to the b4-log records:
  K2334 x2 (`(4,10)`@29 inc 576, `(1,15)`@36 inc 720),
  K2336 x2 (`(8,2)`@15 inc 300, `(6,5)`@16 inc 320),
  K2337 x3 (`(1,10)`@32 inc 634, `(2,6)`@27 inc 540,
  `(3,2)`@22 inc 438), K2344-OL x2 (`(3,2,1)`@17 inc 286,
  `(4,2,1)`@19 inc 374).  In all 9 cases the published canon
  IS the family grammar path.
* **4 K2338 off-lattice corners** (S4, see HEADLINE 2):
  `(4,3,2)`@15 inc 246, `(5,3,2)`@16 inc 288,
  `(6,3,2)`@17 inc 334, `(5,4,2)`@17 inc 328.
* **13 unclaimed shapes** (S6), descriptive taxonomy only:
  3 sporadic small (m <= 5: @2 inc 40, @3 inc 60, @5 inc
  100), 2 tail-(3,4) (@19 inc 366, @20 inc 376), 4
  loop-(2,3) (@20 inc 370, @21 inc 420, @22 inc 440, @26
  inc 520), 3 alt-chain (@23 inc 452, @23 inc 456, @27 inc
  534), 1 mixed (@21 inc 416).  No family membership is
  claimed for these 13; they are the natural next targets
  for template proofs.

Accounting (S7): 26 = 9 + 4 + 13.  S1 re-derives every
singleton from scratch: `bfs(m, 20m)` at the singleton's m,
canon follow, cumulative inc == recorded inc, parent-tree
canon == published canon.

## HEADLINE 2: the K2338 off-lattice CORNER LAW (computed, 220 points)

K2338 proved the on-lattice family
`(0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^d` (relation `f = d`)
and disclosed its 4 singletons as off-lattice (`f = 2 < d`).
This kit turns that disclosure into a computed law.  For
every wedge `b >= d+1 >= 2` and every `1 <= f <= d-1` (220
grid points with `m_corner <= 110`), the grammar

```
(0,0), (0,1)^b, (1,1), (1,2)^d, (2,2), (2,3)^f
```

completes at the CORNER `m_corner = b+d+f+6` with the
4-block corner state

```
((-1-b,-1-b), (-d,-d), (1-f,1-f), (4,4m)),
```

and total inc the exact quadratic form (S3, 220/220
byte-equal, no m-dependence on the corner slice):

```
QF(b,d,f) = 2(b^2+d^2+f^2+bd+bf+df) + 14b + 12d + 10f + 24.
```

The cap difference `20*m_corner - QF` is >= 0 at exactly 14
grid points (S5).  The classification is a clean f-split:

* the **4 visible corners with f = 2** are EXACTLY the
  published K2338 singletons (byte-equal state, inc, and
  canon == grammar path);
* the **10 visible corners with f = 1** are NOT singletons:
  their canon is the grammar path itself, and that canon is
  OUTSIDE the 255 leftover canon set -- i.e. these 10 states
  lie on the PROVEN side of the published b4 decomposition
  (K2310 template coverage or the six ladder families).
  The 10 points: (3,2,1)@12 gap 90, (4,2,1)@13 gap 76,
  (4,3,1)@14 gap 64, (5,2,1)@14 gap 58, (5,3,1)@15 gap 44,
  (5,4,1)@16 gap 26, (6,2,1)@15 gap 36, (6,3,1)@16 gap 20,
  (6,4,1)@17 gap 0 (inc == cap exactly), (7,2,1)@16 gap 10.

## HEADLINE 3: the corner edge regime (computed, 220 points)

The corner is the hinge of a three-layer regime (S8,
220/220 each):

* **pre-corner X'** at `m_corner - 1`: every push fires;
  final state
  `((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m-5),(4m-3,4m-3))`,
  total `QF + 6(m_corner-1)`.
* **corner** at `m_corner`: the 4-block corner state,
  total `QF`.
* **open ray** at `m_corner + k` (k = 1..5 verified): final
  state
  `((-1-b,-1-b),(-d,-d),(1-f,1-f),(3,2+k),(4+k,4m))`,
  total `QF + 2(m_corner-3)*k`: the grammar continues as a
  ray of slope `2(m_corner-3)` in m.

Below `m_corner - 1` the behavior is erratic (sporadic
stalls, e.g. `(3,2,1)` stalls at m = 10 = m_corner-2 but
completes at m = 9); no claim is made there.

## Grade and next task

COMPUTED.  S3/S5/S8 are finite census/grid facts (220
points, byte-exact replays on the pinned published
semantics); no universal statement is claimed by this kit.
The natural next step is the UNIVERSAL promotion of the
corner law (completion + corner state + QF + the X'/open
regime) with the K2344 OL1-OL3 machinery (MP ring, corner
oracle, `d_minus_s`-family links) -- the K2338-OL theorem;
S2's 9 byte-equal member checks and S5's f-split are the
finite evidence base for it.

11x11 empty board: UNKNOWN; verdicts not consumed;
check.py / build.py not run (no repo checkout, fast-lane
convention).
