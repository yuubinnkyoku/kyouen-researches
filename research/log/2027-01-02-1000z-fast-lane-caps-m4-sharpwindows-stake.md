# 2027-01-02 1000z fast lane stake 4: sharp exit windows (hand proofs)

Claim-first stake (fourth deliverable of this session, published
BEFORE kit construction): sharp closed forms for the last
gap-possible and last double-gap-possible points of the caps m4
adjacent-exit threshold model, as unconditional algebra on the
pattern-defined polynomials (same status as published F1-F3 of
K8530), game interpretation conditional on the class law /
family forms / no-tie premises as in K8530's corollary.

Scope claimed by this lane:
1. THEOREM A (sharp gap window, j>=4): last k with Q_j(k)>=0 is
   exactly L(j) = A_j+B_j = (j-1)(j^2+3j+4)/2 = j(j+1)^2/2 - 2;
   j=3 anomaly (last = 26 = L(3)+4, direct finite check).
   Quadratic-core method: f(k) = -k^2 + S k - A with
   S = A+B+1 satisfies f(S-1) = B > 0, f(S) = -A < 0, f
   decreasing on [S, inf), remainder dominance for j>=4.
   This sharpens published F2's cubic completion bound
   C(j) to L(j)+1 (e.g. j=7: 495 -> 223) and fills K8530's
   explicitly-not-claimed closed-form prediction gap.
2. THEOREM B (sharp double-gap window, j>=6 hand proof,
   j=3,4,5 direct finite): Q2_j(k) < 0 for all k >= 2j-1,
   Q2_j(2j-2) >= 0, so the last Q2>=0 point is exactly 2j-2
   for every j >= 3; the positive set is {1..2j-2}.
   Bracket method: bracket(2j-1) = -(j^3+6j^2-3j+2)/2 < 0,
   bracket(2j-2) = (j^3-2j^2+9j-8)/2 > 0, vertex <= 2j-1,
   margin chain. Explains K8531's machine-observed candidate
   window {12..(2j-2)} as a theorem (all multi-gap points
   confined to k <= 2j-2 for every j, not just j=7..11).
3. Kit: exact-integer verifier (closed-form == definition
   echoes, bracket/f/vertex identities as exact rationals,
   scans reproducing published K8530 data 26,48,88,145,222,
   322,448,603,790,1012 (j=3..12) and 10..22 (j=6..12)
   exactly, margin checks, tamper battery, 3 byte-identical
   runs) + K-item (next free K number at push time) + log.

Pre-stake discovery (frozen, workspace-only, never published
as claims): the L(j) fit found via third-difference = 3 on the
published last-gap-possible table; Q2 window scan j=3..25;
bracket identities verified as exact rationals j=3..25; Q2
closed form == direct j=4..39.

main checked at 2b57b47a (own third deliverable, just
pushed). 11x11 UNKNOWN, verdicts NOT consumed.
