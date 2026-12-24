# oddq-sigproof-1600z (2026-12-24): SIG-PROOF / XI-INV — the complete case analysis of SIG and the geometric characterization of xi; PAIR-UW and XI-INV promoted to proved-in-framework

1600z fastlane session, second kit (follows K3193 T3-CF/PAIR-UW,
same day). Completes the case analysis left open by K3193 ("SIG no
baai-bunke no kaki-oroshi") and closes two of the three open pieces
of the UW (K3179) route.

## Results

1. **SIG is proved** (elementary, no model computation beyond the
   framework definitions). The sign identity
   chi(kappa_1 kappa_2)*(-1)^(m(Q)+m(d-Q)+flip(Q)+flip(d-Q))
   = chN*(-1)^(P+Q) decomposes into five elementary lemmas:

   - L1 FLIP-CANCEL: flip(Q) = flip(d-Q) always. The i-indices are
     a bijection {Q,d-Q} -> {1,2} (case B: K3181 tangent classes =
     anchor classes + rho's definition), the j-indices likewise on
     the h-shifted images {P,d-P} (ANCHOR-SUM, proved corollary),
     and sigma_a is a permutation of {1,2}; the involution
     c -> 3-c makes the two flips equal regardless of whether
     sigma_a is even or odd. The crossed/parallel distinction never
     enters the sum.
   - L2 WRAP-SUM: m(q1)+m(q2) = [P>=h]+[y>=h] (mod 2), where
     q1 = (P+h) mod ncls (antipode of P), q2 = (y+h) mod ncls
     (antipode of y = (d-P) mod ncls), m(c) = [c >= h].
   - L3 ANTIPODE-LEMMA (mod 2): [P>=h]+[y>=h] = [Q=q2] (mod 2),
     by a 4-case analysis on which halves of the class circle
     Z_ncls the pair classes occupy; the pair-rep order P < y
     kills case 3 and forces Q = q1 in cases 1/4 (same half),
     Q = q2 in case 2 (split).
   - L4 PARITY: P+Q = h+[Q=q2] (mod 2) (q1 = P+h, q2 = d+P+h mod 2,
     d odd).
   - L5 HALF-PARITY: 1+[q=3 mod 4] = h (mod 2), h = (q+1)/2.

   Both sides of SIG reduce to [Q=q2]. Verified per pair: the
   decomposition form and the original C14 product form both 0
   failures, 51/51 pairs.

2. **SAME-HALF: a new (equivalent) closed form of xi**:
   xi(P) = [the two classes of pair P lie in the same half of the
   class circle] (both < h or both >= h). Equivalent to the proved
   K3181 closed form xi(P) = [q1 < q2] via the L3 case analysis.
   Verified 51/51 (X5).

3. **XI-INV is proved**: xi(sP) = xi(P). The antipodal shift
   c -> c+h swaps the two halves, so "same half" is antipode-
   invariant, and the s-map is exactly the antipodal shift on
   pairs. (Direct check via the image order: Q=q1 -> images
   (P,y), xi(Q) = [P<y] = 1 = xi(P); Q=q2 -> images (y,P),
   xi(Q) = [y<P] = 0 = xi(P).) Verified X1-X4 51/51.

4. **Consequence: PAIR-UW is proved-in-framework** (within the
   C2-EXIST frame): BRIDGE (elementary, 102/102) + case B (proved,
   K3181) + C2b (proved, K3189) + SIG (now proved). Together with
   XI-INV (now proved), the UW implication
   T3-CF + PAIR-UW + XI-INV => C5 + C8
   leaves **T3-CF (CPP) as the single remaining open ingredient**
   of the UW route (modulo the RHO-TRANSFER write-up itself).

## Kit layout

- scripts/verify_sigproof.py — the lemma-by-lemma verifier.
  Imports extract() from the vendored verify_t3cf.py (the 1500z
  verifier, byte-identical to the published kit blob), which
  itself re-runs all 1100z C1-C8 checks. Checks, per pair:
  structural invariants (pair-rep order P<y, pair structure
  {Q,d-Q} = {q1,q2}, h-shift maps pair to pair), L1-L4, the SIG
  decomposition, the original C14 product form, X1 (K3181 closed
  form at P and Q), X2 (XI-INV), X3 (xi = [Q=q1]), X4 (image
  order), X5 (SAME-HALF), plus the case census (case 3 must never
  occur; exact-equality failures must equal the case-4 count).
- scripts/verify_t3cf.py, oddq_norm_model.py, oddq_norm_model_fast.py,
  oddq_census_q19.py, probe_t3proof.py — vendored dependencies
  (byte-identical to the published 1500z/1100z/0400z kit blobs).
- outputs/sigproof_q5_23.json — per-prime dumps (per-pair lemma
  data, case census, check counters).
- notes/notes-1600z-sigproof.md — full statements and proofs.

Run: python3 scripts/verify_sigproof.py 5 7 11 13 17 19 23
     [--json outputs/sigproof_q5_23.json]   (~24 s total)

## Verification summary (all 0 failures, 51 pairs over q=5..23)

| q | pairs | case 1/2/3/4 | L1-L4 | SIG decomp | SIG orig | X1-X5 |
|---|-------|--------------|-------|------------|----------|-------|
| 5 | 3 | 0/3/0/0 | 0 | 0 | 0 | 0 |
| 7 | 4 | 1/2/0/1 | 0 | 0 | 0 | 0 |
| 11 | 6 | 3/0/0/3 | 0 | 0 | 0 | 0 |
| 13 | 7 | 2/3/0/2 | 0 | 0 | 0 | 0 |
| 17 | 9 | 2/5/0/2 | 0 | 0 | 0 | 0 |
| 19 | 10 | 1/8/0/1 | 0 | 0 | 0 | 0 |
| 23 | 12 | 3/6/0/3 | 0 | 0 | 0 | 0 |

Case totals: 12/27/0/12. Case 3 never occurs (proved impossible);
the exact-equality version of L3 fails exactly on the 12 case-4
pairs (2 vs 0), consistent with the mod-2 lemma.

## Status discipline

- proved (elementary): L1-L5, SIG, SAME-HALF, XI-INV.
- proved-in-framework (C2-EXIST frame): PAIR-UW (BRIDGE is an
  elementary derivation from proved framework facts; its write-up
  is part of the RHO-TRANSFER write-up).
- computed (no universal claim): T3-CF / CPP, 435/435, q<=23 —
  the single remaining open ingredient of the UW route.
- proved-as-implication: T3-CF + PAIR-UW + XI-INV => C5 + C8.
