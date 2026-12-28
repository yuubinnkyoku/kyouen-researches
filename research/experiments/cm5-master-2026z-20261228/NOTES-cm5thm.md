# NOTES-cm5thm.md - c=j-5 MASTER THEOREM (K3704): proof program

## Theorem (PROVED by this kit)

For all integers m >= b >= 1, m >= 2, j >= 0, z >= 0 with
R = m+b+2j+z-5 >= 0, the raw engine value

    H(R, sorted((m,b) + (1,)*j), z)

equals `claim(m,b,j,z)` (prove_cm5.py), the K3697 empirical law:

Let sigma = (m+b+j) % 2, z0 = (b+5)-|m-5|, P = (b+1)-|m-5|
[corner overrides: (b,m)=(1,2)->(5,3), (1,3)->P=2, (2,2)->P=2],
w(j) = max(P, z0 - 2*floor((j+1)/2)).

- **P < 0** (i.e. m > b+6, outside the corner): **PURE(sigma)** - the line
  COLLAPSES: the alive band is m in [max(b,2), b+6] plus the corner (1,2).
  This is the second collapse line of the series (after c=j-3, K3693).
- **Alive band**, behavior depends only on (z0, P, j) - the (z0,P)-table:
  - (10,6),(9,5),(8,4),(7,3): FIT@w(j) for all j.
  - (6,2): FIT, but ECHO for j in {1,3}.
  - (5,3) [corner]: ECHO for j<=2, FIT for j>=3.
  - (5,1): ECHO for j<=3, FIT for j>=4.
  - (4,2): j=0 ECHO, j=1 PURE, j=2,3 ECHO, j>=4 FIT.
  - (4,0): j=0 ECHO, j=1 PURE, j=2 ECHO, j=3 PURE, j>=4 FIT@0.
  - FIT(w): 2@w, 1^sigma below, sigma above.
  - ECHO(w): FULL PARITY CHAIN - 2 at every p <= w with p == w (mod 2),
    0 at other p < w, sigma above (K3693's double spike generalized).
  - **j-plateau**: for j >= 4, w(j) = P for every type - the sandwich
    position stops moving (new phenomenon, first seen on this line).

This PROMOTES the K3697 exploration from empirical law to theorem. The
boundary slices A7 (all-ones, c=k-7) and S6 (single, c=-6) were already
proved in K3698 and are used as child oracles.

## Proof shape (R-induction; same shape as K3693/K3699/K3703)

(P1) Every engine child of a cell with R >= 1 sits at R-1.

(P2) Base R=0: claim == 0 verified on all 6 family base cells + A7/S6
     base consistency cells (17 checks).

(P3) Child oracle: in-family children read off claim (IH); the only
     out-of-family shapes are the PROVED K3698 slices: A7 via the (2,1)
     A-child (X = 1^{j+2}, R-1 = 2(j+2)+z-7), S6 via the (m,1,0) B-child
     (R-1 = m+(z+1)-6). check_engine_model: child_opts vs raw engine on
     3,422 sampled cells across all zones (corners, apex, left edge,
     band, dead, m=b rows, j=0/1, A7 k-transition, S6 m=7 transition):
     BAD=0.

(P4) Step equation mex(children) == claim (250,915 checks, ALL PASS):

     1. Finite zones directly:
        - SPECIAL: the 14 finite rows (9 left-edge rows m<5 incl. the 3
          corners, 5 apex rows m=5) x j<=45 x z<=30: 19,954 steps.
        - BAND: the standard band d=m-b in [0,6] (non-apex m>=6), 9-10
          b-values per d, j<=45, z<=30: 88,412 steps. The b=1 rows are
          finite (m <= 7) and are covered here + SPECIAL.
        - DEAD: d in [7,12] x b<=6 x j<=45 x z<=30: 51,336 steps.
        - deepz spots: 34 representative rows x 9 j-classes x z<=200:
          59,680 steps.
     2. Shift invariances (machine-verified bands + structural lemmas):
        - b-translation equation(b,m) == equation(b+1,m+1) on the
          non-apex band (b>=2; verified b=2..12, m=6..b+6, j<=10, z<15:
          16,335 checks). STRUCTURAL LEMMA: for non-apex rows (m>=6,
          m<=b+6) every child's (z0',P') is a function of (z0,P):
          A-child (m-1>=5): (z0+1,P+1); D-child: (z0-1,P-1); B/C: same
          row; and sigma is (b,m)-invariant - so the equation depends
          only on (z0,P,j,z,sigma). The b=1 rows lack the D-child (and
          have the S6 B-child at j=0) but are finite (m<=7), fully
          gridded. On dead rows d>=7 the b-translation ALSO holds across
          b=1 (verified): the S6 child S6(m>=8) = m%2 = 1^sigma plays
          exactly the missing D-child's PURE value.
        - j-translation equation(j) == equation(j+2) for j>=5 (step 2
          preserves sigma; verified on 34 rows x j=5..12 x z<15: 4,800
          checks). STRUCTURAL LEMMA: for j>=4 every alive behavior is
          FIT@P (the j-plateau) and every child j'>=3 has w(j')=P, so
          the equation depends only on (z0,P,z,sigma) for j>=5.
     3. Symbolic closure (check_deep_algebra) + direct far spots
        (5,953 step checks on real instances):
        - alive rows z >= 11: every child value is 1^sigma (all supports
          <= z0 <= 10; A7 child support {4}; S6 child supports <= 6 or
          parity) -> opts {1^sigma} -> mex = sigma = claim (suffix).
          Instances: z in [11,60] on 7 rows x 5 j-classes.
        - dead rows d >= 8: children A (d-1>=7 dead), D (d+1 dead), B
          (dead; j=0,b=1: S6(m>=9) = m%2 = 1^sigma), C: opts {1^sigma}
          -> mex = sigma. Instances: d in {13,20,30,40} x b in
          {1,2,5,20} x j in {0,1,3,5,20,40}.
        - dead rows d=7: the A-child is the (4,0) row (support <= 4):
          for (j>=4 & z>=1) or j in {1,3} or (j in {0,2} & z>=5) all
          children give 1^sigma -> mex = sigma; the remaining finite
          (j,z) cells are in the DEAD grid.
        - large-j plateau instances: j in {30,60,100} on 8 rows.
        - large-b band instances: b in {15,25,40}, d in [0,6].

## Closure sketch (stated precisely)

Any cell (m,b,j,z), R>=1: if m > b+6 and not the corner: dead row.
- d >= 8: symbolic (uniform opts {1^sigma}); d=7: DEAD grid unless the
  tail case (symbolic). d in [7,12] gridded for b<=6; b>6 by the
  b-translation chain (structural lemma + verified pairs + direct
  b in {15,25,40} spots).
Alive band m in [max(b,2), b+6]:
- The 14 special rows (left edge m<5 + apex m=5) are finite: gridded
  j<=45 x z<=30; j>=5 by j-translation (lemma + spots j<=100); z>=11
  symbolic (supports <= 10, spots z<=200/z<=60).
- Non-apex rows m>=6: (z0,P) = (10-d, 6-d), d in [0,6]: BAND grid for
  b <= 14-d; all b >= 2 by b-translation; b=1 rows are finite (m<=7).
- j <= 45 gridded everywhere; j >= 5 by j-translation; z <= 30 gridded,
  z <= 200 spot-checked, z >= 11 symbolic.

## Relation to prior items

- K3697: the empirical law (655k engine cells) - now PROVED. The claim
  here is behavior-identical (diffcheck5: 392,024 cells IDENTICAL).
- K3698: A7/S6 slices, PROVED - the only out-of-family oracles.
- K3703 (c=j-6), K3699 (c=j-4), K3693 (c=j-3): same program shape.
  c=j-5 needed the (z0,P) parametrization, the m=5 apex / left-edge
  decomposition (the series' first b-dependent small-m core), the
  full parity-chain echo, and the j-plateau.
- Series picture after K3704: c=j-3 collapse (proved), c=j-4 alive
  (proved), c=j-5 collapse (proved), c=j-6 alive 2-slope (proved).
  The m-slope of z* alternates -1/+1 with s: -1, +1, -1, +1 for
  s=3,4,5,6. Next test of the pattern: c=j-7 (predict slope -1,
  collapse, zstar <= ~14?).

## Epistemic status

- This item is a UNIVERSAL THEOREM (machine-verified induction).
- 11x11 root status: UNKNOWN, unchanged. This lane consumes no verdicts.
- All rows remain adoption-pending scratch; WIN/LOSS judgments are the
  chain owner's sole prerogative.
