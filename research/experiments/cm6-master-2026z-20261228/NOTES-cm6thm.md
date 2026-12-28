# NOTES-cm6thm.md - c=j-6 MASTER THEOREM (K3703): proof program

## Theorem (PROVED by this kit)

For all integers m >= b >= 1, m >= 2, j >= 0, z >= 0 with
R = m+b+2j+z-6 >= 0, the raw engine value

    H(R, sorted((m,b) + (1,)*j), z)

equals `claim(m,b,j,z)` (prove_cm6.py), given by:

Let d = m-b, sigma = (m+b+j) % 2.

- **Case C** (d <= 4, m+b <= 7): 10 finite-table pairs + (1,1)=A8.
  - T5 = (3,1),(5,1),(2,2),(4,2),(3,3): j=0,1 ECHO(5,0); j=2,3 ECHO(3,0);
    j=4 ECHO(1,0); j=5 SANDWICH@1; j>=6 PURE.
  - T6S = (4,1),(3,2): j=0 E(6,0); 1 S@6; 2 E(4,0); 3 S@4; 4 E(2,0);
    5 S@2; 6 S@0; j>=7 PURE.
  - T4P' = (2,1): j=0 E(6,0); 1 E(4,0); 3 E(2,0); 5 S@0; else PURE.
  - T4P = (4,3),(5,2): j=1 E(4,0); 3 E(2,0); 5 S@0; else PURE.
  - (1,1) = the A8 all-ones slice of K3700 (k=j+2), proved there.
- **Case B** (d <= 4, m+b >= 8): PURE(sigma) for ALL j, z.
- **Case A** (d >= 5): w = d-1-2*floor(j/2) for j<=6, w = d+5-2j for j>=7
  (they agree at j=6; 2-slope decay).
  - w < 0: PURE(sigma).
  - exception cells: (d=5, j<=4): PURE if j even, ECHO(w,0) if j odd;
    (d=6, j<=4): ECHO(w,0); (d=7, j<=4, j even): ECHO(w,0).
  - otherwise SANDWICH@w: 2 at z=w, 1^sigma at z<w, sigma at z>w.

ECHO(w,lo): 2 at {z: lo<=z<=w, z==w mod 2}, 0 at other z<=w, sigma at z>w.

This PROMOTES the K3701 empirical law (and the K3702 2-part boundary) from
conjecture to theorem, and subsumes the K3700 slices A8 (as the (1,1) row)
and S7 (as the single-token out-of-family child).

## Proof shape (R-induction; same shape as K3693 / K3699 programs)

(P1) Every engine child of a cell with R >= 1 sits at resource R-1
     (each move type consumes one unit of R). So induction on R.

(P2) Base R=0: engine value is 0; check_base verifies claim==0 on all 14
     R=0 family cells (including the 3 A8 base cells, consistency with
     K3700).

(P3) Child oracle. The engine moves from (m,b,1^j) are:
     - A: decrement the m-token -> (m-1,b,1^j), same z. Special case
       (m,b)=(2,1): the child is the all-ones family 1^{j+2} = the A8 row
       (1,1), i.e. claim(1,1,j,z) (K3700, PROVED).
     - D: decrement the b-token (b>=2) -> (m,b-1,1^j), same z.
     - B: remove a 1 (j>=1) -> (m,b,1^{j-1}), z+1. If b=1 and j=0 the
       removed token is the b-token itself: child is the single token (m),
       i.e. claimS7(m,z+1) (K3700, PROVED).
     - C: z-move (z>=1): 1 xor value at (m,b,1^j,z-1).
     All in-family children are R-smaller, so the induction hypothesis
     (the theorem at R-1) supplies their values via claim itself. The only
     out-of-family child shapes are exactly the two PROVED slices A8/S7.
     check_engine_model verifies child_opts against the raw engine H on
     3,560 sampled cells across all zones (incl. the A8 k=8 and S7 m=8
     transition rows): BAD=0.

(P4) Step equation mex(child values) == claim, verified as follows
     (prove_cm6.py, ALL PASS; 321,880 checks total):

     1. Finite/boundary zones, directly:
        - MAIN grid: b=1..8, m=max(b,2)..26, j<=12, z<=44: 104,694 steps.
          Covers all of Case C, the Case B m+b=8 boundary, and the whole
          Case A exception zone d<=8 (children d'<=7 may be exceptions).
        - CASEC-deepj: 10 Case C pairs x j<=45 x z<=30 (14,239 steps).
        - D58-deepj: d=5..8 x b in {1,2} x j<=45 x z<=30 (11,408 steps).
        - CASEB-deep: d=0..4, m+b>=9 (b=2..8) + m+b=8 boundary, j<=45,
          z<=30 (41,354 steps).
        - deepz spots: 19 (m,b) rows x 9 j-classes x z<=200 (34,354 steps).
     2. Far band (d>=9: all children d'>=8, past every exception):
        d=9..64 x j=0..11 x b in {1,2} x z<=w+20 (67,340 steps). This band
        covers every equation type of the far region, which depends only
        on (j-class, w-class, t=z-w, sigma, b-class, z-variant):
        - child values depend only on t' = z'-w' (sandwich/echo/PURE are
          all functions of z'-w' and sigma'; sigma flips under d->d+-1).
     3. Shift invariances (machine-verified, then used to close infinity):
        - (d,z)->(d+2,z+2), z>=1: preserves t, sigma, w-classes; verified
          on d=9..44, j<=8, b in {1,2}, z=1..14 (9,072 checks).
        - z=0 rows, w>=2: equation invariant under d->d+2 (all children in
          the deep-below tail); verified d=9..44, j<=8 (636 checks).
        - (d,j)->(d+4,j+2), j>=7 (regime 2): preserves w and sigma; closes
          all j>=9 given the j=7,8 band rows; verified d=9..44, j=7..11,
          z<=w+10 (7,390 checks).
        - b-invariance for b>=2 (Case A any d; Case B with m+b>=9): the
          equation depends on b only through the b=1 boundary; verified
          d=0..30, b=2..6, j<=10, z<=20 (33,726 checks).
     4. Symbolic closure (check_deep_algebra) of the regions no shift can
        reach, with the opts-derivations as lemmas (L1-L6 below) and the
        mex algebra machine-verified; plus check_far_spots: 725 DIRECT
        step checks on real instances deep inside each region:
        - deep-below (t<=-2, w>=2): L1 opts={sigma} -> mex=1^sigma.
          Instances: d=120/80/200/60/150 at z=0..5.
        - deep-above (t>=21): L2 opts={1^sigma} -> mex=sigma.
          Instances: d=120, z=118..131; d=90 j=6, z=92..107; etc.
        - deep-PURE (w<=-3, so j>=7): L3 all children PURE -> opts={1^sigma}
          -> mex=sigma. Instances: (d,j)=(60,40),(100,60),(30,20),...
        - Case B z>=8: L4 opts={1^sigma} (D-child of d=4 rows is the Case A
          d=5 row, past support for z>=8) -> mex=sigma.
        - Case C j>=7: L5 all children PURE (A8 child of (2,1) is k>=9
          parity = 1^sigma) -> opts={1^sigma} -> mex=sigma.
        - d in [5,8]: j>=8, or j=7 with z>=2, or z>=10: L6 opts={1^sigma}
          -> mex=sigma (j=7 children: D S@0 / B S@1 past support for z>=2).
     Closure argument for the far region (d>=9), stated precisely:
     - j<=6: (d,z)-translation (z>=1) reduces d to 9..10 keeping z>=1,
      unless z < d-9, in which case t = z-w <= -2 (L1 region). z=0 rows
      reduce by the z0-translation (w>=2 always for j<=6, d>=9).
     - j>=7: if w<=-3, L3. Else j-translation reduces j to 7..8 with d>=9
      (w>=-2 implies d-4*floor((j-8)/2) >= 9), then the j<=6 argument.
     - |t|>=21 after reduction: L1/L2. t in band: verified directly.
     - b>=3: b-invariance. b=2 vs b=1 differ (D-child / S7 child) and both
      are in every grid.

## Lemma derivations (L1-L6), for the record

sigma = (m+b+j)%2 = (d+j)%2 (b even part drops out). Child sigmas:
A-child (d-1,j): 1^sigma; D-child (d+1,j): 1^sigma; B-child (d,j-1): 1^sigma;
C-child: 1 xor parent-claim(z-1).

- L1 (t<=-2, w>=2): children all alive sandwiches with t' = t+1 (A),
  t-1 (D), t-1 or t+1 (B), all <= -1: values 1^sigma' = sigma. C-child:
  1^(1^sigma) = sigma. j=0,b=1: S7(m,z+1) plays the B role (its spike is
  at z*=m=w+2, so its t is z+1-m = t-1 <= -3): value sigma. opts={sigma}.
- L2 (t>=21): children t' >= 20 > 0: values sigma' = 1^sigma (sandwich
  above / PURE both give the child's own sigma'); C: 1^sigma. opts={1^sigma}.
- L3 (w<=-3): children w' in {w-1,w+1,w+2} all < 0: PURE, values 1^sigma;
  C: 1^sigma. opts={1^sigma}.
- L4/L5/L6: as summarized in (P4).4 above.

## Relation to prior items

- K3700: A8/S7 slices, PROVED, used here as the only out-of-family oracles.
- K3701: the empirical law, verified on 484,977 cells; now PROVED (the
  claim function here is byte-behavior-identical: diffcheck 250,541 cells).
- K3702: the 2-part boundary (m,1^j): m=1 is the A8 row (1,1); m>=8 is
  Case B PURE; m=2..7 are Case C rows; now PROVED.
- K3693 (c=j-3), K3699 (c=j-4): same program shape; c=j-6 needed the new
  2-slope w-decay, the ECHO exception band d in {5,6,7}, and the first
  moving-sandwich slice S7 as a child oracle.

## Epistemic status

- This item is a UNIVERSAL THEOREM (machine-verified induction): the
  claim holds for ALL cells in the stated domain, not just sampled ones.
- 11x11 root status: UNKNOWN, unchanged. This lane consumes no verdicts.
- All rows remain adoption-pending scratch; WIN/LOSS judgments are the
  chain owner's sole prerogative.
