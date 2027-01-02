# 2027-01-02 1115z fast lane: caps m4 row k−12 stake (claim-first)

Fourth deliverable claim of the 1115z fast-lane session (after the
row k−9 kit at 6c8b8cca, the row k−10 kit at febbaae0, and the
row k−11 kit at fed663e8).

## Claim (stake-first, before any census computation)

This lane claims the TWELFTH-LAST en_scan row (family row k−12)
stage-2 exit kit and its two companions, mirroring the published
row k−9/k−10/k−11 kits:

1. **Row k−12 exit law kit**
   `research/experiments/caps-m4row-rowkminus12-exit-20270102/`
   (scripts + output + README + MANIFEST): t12 closed form
   (published as K8534 by this session's first deliverable;
   independent re-verification here), B0inc12 chain table, no-tie
   D4 (K8521 general lemma j=12 instance), exit law N12*,
   canonical census (count-14), segments [N12*, N11*), 12-row
   staircase, anatomy cross-check, tamper battery.
2. **Family law j=15 verification** (K8539 preregistration:
   c_15 = 17, e_15 = 2, D15 = 17k^14 + 2(k^13 + ... + 1), first
   fit k = 16, currently UNVERIFIED) + Delta_15 staircase
   identity + j=16 preregistration (c_16 = 9, e_16 = 1 predicted
   by the even-j pattern).
3. **Dominance window j=15 FIRST MEASUREMENT** (onset OPEN:
   naive +2 extrapolation of the shift table
   6,9,12,14,17,19,21,23,25,28,30,32 predicts 34; the j=14
   confirmation of the +2 extrapolation strengthens the +2
   default; this stake records the prediction 34 OR 35).

Open questions this measurement will also probe: the size of the
k=27 B0inc12 spike (spike growth series 1086 -> 2519 -> 11332 at
j=9/10/11; a ~4.5x continuation would put the j=12 spike near
50000), whether the +2 exception generalizes (j=11 had the first
+2 at k=14), and whether the canonical-dip cluster structure
(j=11 had the first contiguous 4-cluster {52..55}) persists.

Frozen tables will be recorded from a discovery phase and then
verified independently by the fail-closed kit (P0 blob-pinned
engine + X1 bridge), three-run byte-identical, fetch-back
checked, published to main directly (no branch/PR).

K-item numbers will be re-checked for availability immediately
before push (K8540/K8541 anticipated).
