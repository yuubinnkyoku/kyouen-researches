# DIAGONAL-PROOF kit (1108z-20261227) — fast lane

Full inductive proof of the DIAGONAL LAW in its sharp MASTER form, plus the
extended W rung. Hand proof (below) + machine-checked induction steps
(option sets computed from the induction hypotheses ONLY; zero holes).
Engine: K3513-pinned engine.js (sha256
865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d, fetched
back from the published kit4 and SHA-verified after a sandbox reset).

## MASTER THEOREM (kind: theorem, status: proved)

For EVERY family X (any size; single-token included; empty trivial), sum s,
EVERY row rho >= 0 (including rows BEYOND the sum), every position
pi <= min(rho, s):

    H(pi; X; rho) = 2*(pi mod 2).

The law's true boundary is POSITIONAL (pi <= s), not the row: at row rho = s+1
the raw engine violates 2(pi%2) exactly at the diagonal position pi = s+1 and
nowhere below (verified s<=9: every violating family's violation set is
exactly {s+1}; 92/92). K3539's empirical residue (z = s-1, z = s) is
subsumed: rows are unconstrained.

### Proof (induction on position pi; family and row universally quantified)

Base pi = 0: no moves, H = 0 = 2(0%2), for every family and row.

Step pi >= 1, assume the claim at pi-1 for ALL families and ALL rows.
The moves at (pi; X; rho) with pi <= min(rho, s):
- A (token x>=2 -> x-1, row rho): child (pi-1; X_A; rho), sum(X_A) = s-1.
  Since pi-1 <= min(rho, s)-1 <= min(rho, s-1), the IH applies:
  value 2((pi-1)%2). ALL A-children share this single value.
- B (token 1 -> remove, row rho+1): child (pi-1; X_B; rho+1), sum s-1.
  pi-1 <= min(rho+1, s-1): IH applies: value 2((pi-1)%2).
  (X=(1): child empty at position 0: value 0 = 2(0%2), consistent; the empty
  child is never queried at pi-1 >= 1 because then s=1 < pi is out of domain.)
- C (rho>=1 -> rho-1, xor 1): child (pi-1; X; rho-1). pi-1 <= min(rho-1, s):
  IH applies: value 1 XOR 2((pi-1)%2).

pi odd: option set = {0, 1}: 1 present because C exists (rho >= pi >= 1);
0 present because X is nonempty (s >= pi >= 1) so an A- or B-move exists.
mex = 2 = 2(pi%2).
pi even (>=2): option set = {2, 3}: 2 present (A or B, X nonempty), 3 present
(C, rho >= pi >= 2). mex = 0 = 2(pi%2).

Well-foundedness: every child sits at position pi-1; the IH quantifies over
all families and rows, so no secondary ordering is needed. NO constraint on
rho is ever used beyond pi <= rho. QED.

### Why the naive z <= s domain was wrong
The kit4 S2 probe (z = s+1 breaks) measured positions up to the DIAGONAL
of row s+1, i.e. up to position s+1 > s. MASTER predicts exactly this:
positions <= s are clean at every row; the first uncovered position is the
diagonal of row s+1. The break is real but purely positional.

## W THEOREM (extended rung; proved)

For EVERY multi family X (|X| >= 2), sum s, EVERY row rho with 0 <= rho <= s-1:

    H(rho+1; X; rho) = 1.

Proof (induction on rho; X multi fixed): moves at (rho+1; X; rho):
- A: child (rho; X_A; rho): MASTER needs rho <= s-1: value 2(rho%2).
- B: child (rho; X_B; rho+1): MASTER needs rho <= min(rho+1, s-1): value
  2(rho%2). (X_B single (a=s-1) allowed: MASTER covers singles, rho <= a.)
- C (rho>=1): child (rho; X; rho-1) is the W-position of row rho-1
  (IH): value 1 XOR 1 = 0.
rho even: options {0} -> mex 1. rho odd: options {2, 0} -> mex 1.
Base rho=0: options {0, 0} -> mex 1. QED.

This extends K3539's W1 (verified only to rho <= s-3) by two rows, to the
sharp boundary rho <= s-1.

### Domain sharpness (empirical, recorded)
At rho = s the A-child would need MASTER at position rho = s with child sum
s-1 (outside), and indeed W=1 at rho = s fails for some families for EVEN s
(144 failing (X,s) instances s<=12, e.g. (1,1)@2, (3,1),(2,2)@4, (5,1),(4,2)@6)
and holds for ALL families for ODD s at rho = s, s+1, s+2 (s<=11; NOT proved,
recorded as observation - likely the even/odd structure of the diagonal values
of row-(sum+1) families).

## Machine verification (P1-P6, all PASS, deterministic byte-identical)

- P1 MASTER direct (raw engine): s=2..12, len<=8, rows 0..s+3:
  24,995 points, bad 0. Includes the beyond-sum rows (new content).
- P2 W extended (raw engine): 2,411 points, bad 0.
- P3 MASTER induction STEP as a rewrite: for every claimed instance the
  option values are computed from the IH alone; any IH lookup outside the
  proved domain counts as a HOLE. 21,483 steps, holes 0, mismatches 0.
  The mex of the IH-derived option set equals the claim everywhere.
- P4 W induction STEP as a rewrite: 2,411 steps, holes 0, mismatches 0.
- P5 sharpness: at row s+1, all 92 violating families violate exactly at
  the diagonal position s+1, 0 violations below.
- P6 TAMPER: odd-to-0 1478/1612 pairs flagged; even-to-1 1612/1612;
  row-capped (denies beyond-sum rows) flags 402/402 beyond-sum pairs - the
  beyond-sum content is fully load-bearing.
- xcheck5.py (independent Python engine): X1 MASTER 9,967 pts bad 0;
  X2 W 1,022 bad 0; X3 step rewrite 4,955 steps holes 0 mism 0;
  X4 W-step 632 steps holes 0 mism 0; X5 sharpness 0. PASS.
- Determinism: audit.json byte-identical across runs, including across a
  full sandbox environment reset (sha256 e158347c... reproduced twice).

The hand proof above is the proof; P3/P4 machine-check every step's case
analysis (existence conditions of A/B/C are the only case split) over a
large slice, guarding against arithmetic slips. The induction itself is
finite: position strictly decreases.

## Consequences

1. K3539 (DIAGONAL LAW + W1, conjectured) is superseded by this theorem:
   the empirical residue (z=s-1, z=s) is covered, the domain is larger
   (all rows), and W extends to rho <= s-1.
2. GAP-2 closure of K3538 is now unconditional at the low region: the 651
   low points (even rr <= z0-2 -> 0, rr = z0-2+1 -> 1) are supplied by a
   PROVED theorem. m=2 EDGE-BLOCK remains conditional only on
   {ZSTAR-2M(s-1), K3537 UPSILON-ROW} plus the 2 recorded far points.
3. The K3538 log's failed naive low-region law now has its exact repair:
   odd rr <= z carry 2 (not 0/1), and the rung z+1 carries 1.

## Files
- engine.js - K3513-pinned raw engine (unchanged, blob SHA 563e361f...).
- verify.js - fail-closed battery P1-P6.
- xcheck5.py - independent Python reimplementation (X1-X5).
- output5/audit.json, output5/xcheck.txt - outputs of the two runs.
- MANIFEST-sha256 - sha256 of all artifacts.
