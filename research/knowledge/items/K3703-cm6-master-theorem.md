# K3703: c=j-6 MASTER THEOREM - (m,b,1^j) family fully classified and PROVED

**Status: THEOREM (machine-verified R-induction, program complete).**
**Promotes**: K3701 (empirical law) and K3702 (2-part boundary) to theorems;
subsumes K3700 slices A8 (as the (1,1) row) and S7 (as the single-token child).
**Kit**: `research/experiments/cm6-master-2026z-20261228/` (prove_cm6.py,
NOTES-cm6thm.md, engine.py, output/prove_cm6.txt, MANIFEST-sha256).
**Log**: `research/log/2026-12-28-cm6-master.md`.

## Statement

For all m >= b >= 1, m >= 2, j >= 0, z >= 0 with R = m+b+2j+z-6 >= 0:

    H(R, sorted((m,b)+(1,)*j), z) = claim(m,b,j,z)

with d = m-b, sigma = (m+b+j)%2:

- **Case A (d>=5)**: w = d-1-2*floor(j/2) (j<=6) / d+5-2j (j>=7), the
  series' first 2-slope decay. w<0: PURE. Exceptions (d=5 j<=4 odd,
  d=6 j<=4, d=7 j<=4 even): ECHO(w,0) / PURE. Else SANDWICH@w.
- **Case B (d<=4, m+b>=8)**: PURE(sigma) for all j (the b-boundary is dead).
- **Case C (d<=4, m+b<=7)**: 10 finite-table pairs (T5/T6S/T4P'/T4P) +
  (1,1) = the A8 slice.

## Proof

R-induction: every child sits at R-1 (P1); base R=0 claim==0 verified (P2);
in-family children read off the induction hypothesis, the only out-of-family
child shapes are the PROVED K3700 slices A8/S7 (P3); the step equation
mex(children)==claim is machine-verified (P4) on 321,880 checks ALL PASS:
finite/boundary grids (Case C, Case B m+b=8, exception zone d<=8, deep
j<=45, deep z<=200), a far band d=9..64 covering every equation type
(the far equation depends only on (j-class, w-class, t=z-w, sigma, b-class,
z-variant)), shift-invariances ((d,z)->(d+2,z+2); z=0 d-shift; regime-2
(d,j)->(d+4,j+2); b-invariance for b>=2) that close all d>=9 / j>=7 / b>=2,
and symbolic closure L1-L6 (deep tails, deep-PURE, Case B/C tails, d in
[5,8] tails) with 725 direct far-instance spot checks. The child model is
verified against the raw engine on 3,560 cells (BAD=0), and the claim
function is behavior-identical to the K3701 verifier (diffcheck 250,541
cells IDENTICAL).

## Consequences

1. K3701 and K3702 are theorems. The c=j-6 line is now completely
   classified: every (m,b,1^j) cell has a closed-form value.
2. Third fully-proved master theorem of the c=j-k series (after K3693
   c=j-3 and K3699 c=j-4). New phenomena first proved here: 2-slope
   w-decay (slow 2/2j to j<=6, fast 2/j from j>=7), the ECHO exception
   band d in {5,6,7}, dead Case B (all-PURE) at the b-boundary, and the
   first moving-sandwich slice S7 (z*=m, slope +1) serving as a child
   oracle of a master theorem.
3. Suggested next (fast lane): prove_cm5.py for c=j-5 (K3698 slices +
   K3697 exploration; the (z0,P) transition there is the remaining piece),
   and a c=j-7 probe to see whether the 2-slope decay and the d in
   {5,6,7} echo band persist (series law candidates).

## Epistemic boilerplate

11x11 root status UNKNOWN, unchanged. This lane consumes no verdicts.
All rows adoption-pending scratch. WIN/LOSS judgments are the chain
owner's sole prerogative. check.py/build.py not run.
