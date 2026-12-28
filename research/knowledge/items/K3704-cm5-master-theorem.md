# K3704: c=j-5 MASTER THEOREM - (m,b,1^j) family fully classified and PROVED

**Status: THEOREM (machine-verified R-induction, program complete).**
**Promotes**: K3697 (empirical exploration, 655k engine cells) to theorem.
**Uses**: K3698 slices A7/S6 (proved) as the only out-of-family child oracles.
**Kit**: `research/experiments/cm5-master-2026z-20261228/` (prove_cm5.py,
NOTES-cm5thm.md, engine.py, output/{prove_cm5.txt, diffcheck5.txt},
MANIFEST-sha256).
**Log**: `research/log/2026-12-28-cm5-master.md`.

## Statement

For all m >= b >= 1, m >= 2, j >= 0, z >= 0 with R = m+b+2j+z-5 >= 0:

    H(R, sorted((m,b)+(1,)*j), z) = claim(m,b,j,z)

sigma = (m+b+j)%2, z0 = (b+5)-|m-5|, P = (b+1)-|m-5| (3 corner overrides),
w(j) = max(P, z0-2*floor((j+1)/2)):

- **P < 0: PURE(sigma)** - the line COLLAPSES (alive band m <= b+6 plus
  the corner (1,2); second collapse line of the series after c=j-3).
- **Alive band**: behavior depends only on (z0,P,j): 7 standard types
  (10,6)..(4,0) + corner types (5,3),(4,2): FIT@w(j) with ECHO
  substitutions at small j per the (z0,P,j) table; ECHO = full parity
  chain (2 at every p <= w with p == w mod 2); **j-plateau: w(j) = P for
  all j >= 4** (the sandwich position stops moving - new phenomenon).

## Proof

R-induction: base R=0 (17 checks); children at R-1, in-family children
via the IH, out-of-family children are exactly the PROVED K3698 slices
A7 (the (2,1) A-child) and S6 (the (m,1,0) B-child); step equation
mex(children)==claim machine-verified, 250,915 checks ALL PASS: child
model vs raw engine 3,422 cells BAD=0; finite zones (14 special rows:
left-edge + apex; standard band d in [0,6]; dead d in [7,12]; j<=45,
z<=30; deepz z<=200); shift invariances (b-translation on the non-apex
band and dead rows - with S6(m>=8)=m%2=1^sigma playing the missing
D-child on b=1 dead rows; j-translation (j,j+2) for j>=5 via the
j-plateau) with structural lemmas; symbolic closure (alive z>=11, dead
d>=8, d=7 tails) + 5,953 direct far-instance spot checks (d up to 40,
b up to 40, j up to 100, z up to 60). Claim behavior-identical to the
K3697 verifier (diffcheck5: 392,024 cells IDENTICAL).

## Consequences

1. K3697 is a theorem. The c=j-5 line is completely classified.
2. Fourth fully-proved master theorem of the c=j-k series (K3693 c=j-3,
   K3699 c=j-4, K3703 c=j-6, this). Series picture: collapse at s=3,
   alive at s=4, collapse at s=5, alive 2-slope at s=6; the z* m-slope
   alternates -1/+1 with the parity of s.
3. New proved phenomena first seen on this line: the j-plateau (w(j)
   constant for j>=4), the full parity-chain echo, the first b-dependent
   small-m core (left edge + 3 corners), and the apex/left-edge/band
   decomposition of the alive region.
4. Suggested next (fast lane): c=j-7 probe (pattern predicts slope -1,
   collapse, alive band m <= b+8-ish, echo band?); or the series-level
   conjecture "z* m-slope = (-1)^s" as a target for c=j-7.

## Epistemic boilerplate

11x11 root status UNKNOWN, unchanged. This lane consumes no verdicts.
All rows adoption-pending scratch. WIN/LOSS judgments are the chain
owner's sole prerogative. check.py/build.py not run.
