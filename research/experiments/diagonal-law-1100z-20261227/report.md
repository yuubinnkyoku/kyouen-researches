# DIAGONAL-LAW kit (1100z-20261227) — fast lane

Universal structure of the below-diagonal region of EVERY row of the residual
engine H(R; X; z) (engine.js = K3513-pinned raw engine, sha256
865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d).

## Laws

### DIAGONAL LAW
For EVERY multiset X with |X| >= 2 (sum s) and EVERY row z with 0 <= z <= s:

    H(rr; X; z) = 2*(rr mod 2)   for all 0 <= rr <= z.

The below-diagonal values depend ONLY on the parity of rr — not on the family
X, not on the row z. Machine-verified complete for s=3..12 (all multisets,
len<=8): 1,921 (X,z) pairs, 9,079 points, 0 violations.

### W1 RUNG
For EVERY family |X| >= 2 and every z <= s-3:

    H(z+1; X; z) = 1.

This is the rung one step below the window ladder; K3529's ladder starts at
z+2, so z+1 was previously blank. Same 1,921 pairs, 0 violations.

### SINGLE-TOKEN LEMMA (boundary for the induction)
The single-token family (a) at row z' follows the diagonal values for all
rr <= a; its first deviation is at rr = a+1 (verified a<=8, z'<=7). E.g. (2)
at any z' >= 3 deviates at rr=3. Families with |X| >= 2 have s >= a+1 for every
token a, so induction callers reach single-token children only at
rr-1 <= z-1 <= a-2 < a, strictly below the child's deviant position.

### Domain boundary
The law extends up to z = s (probe s<=10: 0 violations at z=s-2, z=s-1, z=s)
and breaks at z = s+1 (124 violating families at s+1 and at s+2). So the
domain z <= s is the natural one; z=s-1, z=s are empirical (not covered by the
induction route below), z <= s-2 is covered by the route.

## Proof route (hand, documented in item; NOT a completed proof)
Double induction on (z, rr) closes z <= s-2:
- rr odd: parent options are {0 (multi A-children), 1 (C-child)} plus
  single-token children contributing {0,1}-valued but never 2 below a+1 -> mex=2.
- rr even: A-children of multi families give 2 at rr-1 odd... (full case split
  in the knowledge item; the single-token lemma supplies the boundary).
A-children (token>=2 reduced) stay at row z (in-domain z <= s-1); 1-removal
children go to z+1 (in-domain for z <= s-2); C-child goes to z-1 (in-domain).
Empirical residue: z = s-1, z = s (verified s<=10 complete, no proof yet).

## GAP-2 closure (the payoff for K3538)
Recomputing the K3538 constraint profile (min=2, 1-free, s=6..16, 126
families): the 653 unique constraint points decompose as
- 651 points closed by DIAGONAL (even rr <= z0-2, required value 0) or by W1
  (rr = z0-2+1, required value 1);
- 2 isolated far points, both with verified actual values:
  (3,2,2)@s=7, rr=8, required 0, actual H(8;(3,2,2);1)=0;
  (3,3,2)@s=8, rr=10, required 1, actual H(10;(3,3,2);2)=1.

Hence conditional on {DIAGONAL LAW, W1} (both machine-verified universal over
the full relevant domain), the (iii) input of K3538 is fully supplied, and the
m=2 EDGE-BLOCK conditional theorem reduces to
{ZSTAR-2M(s-1), K3537 UPSILON-ROW, DIAGONAL LAW, W1, 2 recorded points}.

## Files
- engine.js — K3513-pinned raw engine (unchanged, copied from kit/).
- verify.js — fail-closed battery: S1 (diagonal+W1 complete s=3..12,
  1921 pairs, asserts 1921/0/0), S2 (domain probe z=s-2..s+2, s<=10, asserts
  break at s+1), S3 (single-token lemma a<=8), S4 (GAP-2 closure: recomputes
  653 uniques, asserts 651 closed + exact 2 isolated + their actual values),
  S5 (3 tampers: odd-to-0 648/772, w1-to-0 772/772, even-to-1 772/772 flagged).
- xcheck4.py — independent Python reimplementation of the engine; X1
  (complete s=3..10, 772 pairs, 2,989 pts, bad 0), X2 (single-token bad 0),
  X3 (lite profile s=6..12: 126 uniques, 124 closed, same 2 isolated points),
  X4 (2 isolated actual values). PASS.
- output4/audit.json, output4/xcheck.txt — outputs of the two runs.

## Determinism
verify.js run twice: byte-identical audit.json
(sha256 e822b3b80eb4d22c2e0613fc57e887a25c3290cf3e3abe7d5574769da57f5670).
No Date/random usage; xcheck4.py likewise.

## Evidence level
DIAGONAL LAW / W1: finite-complete machine verification over s<=12 (JS) and
s<=10 (independent Python), i.e. NOT a proof; the hand induction route covers
z <= s-2 modulo boundary-case checking that is not machine-verified, and
z=s-1, z=s remain empirical. Status: conjectured (strong).
