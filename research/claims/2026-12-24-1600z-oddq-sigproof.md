# Claim (1600z fastlane, 2026-12-24): SIG-PROOF / XI-INV — the complete case analysis of SIG; PAIR-UW and XI-INV promoted to proved(-in-framework)

Kit: research/experiments/oddq-sigproof-1600z-20261224/
Items: K3194 (new), K3193 (update: PAIR-UW/XI-INV/SIG status + K3194 relation)

## Claims

1. **SIG is PROVED (elementary)**. The finite sign identity left
   open by K3193,

   m(Q)+m(d-Q)+flip(Q)+flip(d-Q) = 1 + [q=3 mod 4] + P + Q (mod 2),
   Q = sP,

   decomposes into five elementary lemmas (ncls = q+1 = 2h,
   y = (d-P) mod ncls, q1 = (P+h) mod ncls, q2 = (y+h) mod ncls,
   m(c) = [c >= h], Q = min(q1,q2)):

   - L1 FLIP-CANCEL: flip(Q) = flip(d-Q) always. The i-indices
     biject {Q,d-Q} -> {1,2} (case B: K3181 tangent classes =
     anchor classes, proved + rho's definition), the j-indices
     biject the h-images {P,d-P} -> {1,2} (ANCHOR-SUM, proved
     corollary), sigma_a is a permutation of {1,2} (ANCHOR-SWAP,
     K3187 proved); the involution c -> 3-c makes the two flips
     equal whether sigma_a is even or odd. The crossed/parallel
     distinction never enters the sum — contrary to the K3193
     expectation that xi(P), beta and crossed/parallel cases
     would be needed.
   - L2 WRAP-SUM: m(q1)+m(q2) = [P>=h]+[y>=h] (mod 2).
   - L3 ANTIPODE-LEMMA (mod 2): [P>=h]+[y>=h] = [Q=q2] (mod 2),
     by the 4-case half-analysis of the class circle; the
     pair-rep order P < y kills case 3 and forces Q = q1 in the
     same-half cases (1, 4) and Q = q2 in the split case (2).
     (Exact equality holds only in cases 1, 2; in case 4 the
     left side is 2 vs 0 — the mod-2 lemma is all SIG needs.
     Numerically, exact-equality failures = case-4 count = 12.)
   - L4 PARITY: P+Q = h+[Q=q2] (mod 2).
   - L5 HALF-PARITY: 1+[q=3 mod 4] = h (mod 2), h = (q+1)/2.

   Both sides of SIG reduce to [Q=q2] (mod 2). All ingredients
   are proved framework facts (case B, ANCHOR-SUM, C2b, the
   K3181 closed form of xi, ANCHOR-SWAP) plus elementary
   arithmetic on the class circle.

2. **SAME-HALF: a new (equivalent) closed form of xi**:
   xi(P) = [the two classes of pair P lie in the same half of
   the class circle] (both < h or both >= h). Equivalent to the
   proved K3181 form xi(P) = [q1 < q2] via the L3 case analysis.
   Verified 51/51 (X5).

3. **XI-INV is PROVED**: xi(sP) = xi(P). The antipodal shift
   c -> c+h swaps the halves, so "same half" is antipode-invariant,
   and the s-map is exactly the antipodal shift on pairs. Direct
   image-order check: Q=q1 -> images (P,y), xi(Q) = [P<y] = 1;
   Q=q2 -> images (y,P), xi(Q) = [y<P] = 0 (P < y by pair rep).

4. **PAIR-UW is proved-in-framework** (C2-EXIST frame):
   BRIDGE (elementary, 102/102) + case B (proved) + C2b (proved,
   K3189) + SIG (now proved). Consequently, in the UW implication
   T3-CF + PAIR-UW + XI-INV => C5 + C8, two of the three
   ingredients are now proved, and **the remaining open content of
   the UW (K3179) route is T3-CF (CPP) alone** (modulo the
   RHO-TRANSFER write-up itself, whose sign content is now fully
   proved components).

## Status discipline

- proved (elementary): L1-L5, SIG, SAME-HALF, XI-INV.
- proved-in-framework: PAIR-UW (BRIDGE is an elementary derivation
  from proved framework facts; its write-up is part of the
  RHO-TRANSFER write-up).
- computed (no universal claim): T3-CF / CPP, 435/435, q<=23.
- Verification is an independent cross-check (verify_sigproof.py
  recomputes everything from the census/model via the vendored
  1500z verifier) and is not part of any proof.

## Verification

- scripts/verify_sigproof.py, q = 5,7,11,13,17,19,23 (~24 s):
  structural invariants (pair-rep order P<y, pair structure,
  h-shift pair-to-pair) 0/51 failures each; L1 0/51, L2 0/51,
  L3 0/51 (exact-equality failures 12 = case-4 count, as the
  lemma predicts), L4 0/51, L5 7/7 primes; SIG decomposition form
  0/51 and original C14 product form 0/51; X1 (K3181 closed form
  at P and Q) 0/51, X2 (XI-INV) 0/51, X3 (xi = [Q=q1]) 0/51,
  X4 (image order) 0/51, X5 (SAME-HALF) 0/51. Case census
  12/27/0/12 (case 3 never occurs, as proved).
- Vendored dependencies are byte-identical to the published 1500z
  kit blobs (sha256 in MANIFEST-dependencies.txt).
