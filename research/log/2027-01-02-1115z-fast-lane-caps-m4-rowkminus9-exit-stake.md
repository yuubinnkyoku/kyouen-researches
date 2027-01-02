# 2027-01-02 1115z fast lane stake: row k-9 exit law + family law j=12 + dominance window j=12

Claim (before any computation): the stage-2 exit-law kit for the
NINTH-LAST en_scan row (family row k-9) of the caps m4 threshold
program, following the published row k-8 kit (K8528, 4690d915):

- t9 closed form (family law j=9 component, c_9=11, e_9=2 already
  published in K8521; here re-verified as the row certificate):
  t_{k-9,9} = 11(k-9)(k-1)^{k-1} / (k^{k-8} * D9(k)),
  D9(k) = 11k^8 + 2(k^7 + ... + 1), first fit at slot boundary k=10.
- B0inc9 chain table (t_0 < ... < t_9 minimal base per k) with the
  small-k reversal-window record.
- no-tie D4'''''' hand proof (general K8521 lemma route:
  (j+2)(k-j) <= (k+2)^2/4 < k^2 for j=9) + machine echo.
- exit law N9*(k) = min{N: k^{N+k-9} D9(k) > 11(k-9)(k-1)^{N+k-1}},
  canonical census k = 10..60, count-11 census, band-crossing /
  structure-mode classification, segments [N9*, N8*) and the
  9-row staircase N9* <= N8* <= ... <= NEXP.
- FAMILY LAW j=12 OUT-OF-SAMPLE VERIFICATION (the K8529
  preregistration, currently UNVERIFIED): c_12 = 7, e_12 = 1,
  t_{k-12,12} = 7(k-12)(k-1)^{k-1} / (k^{k-11} D12(k)),
  D12(k) = 7k^11 + (k^10 + ... + 1), full slot domain k = 13..60,
  first fit k = 13; Delta_12 = 13(k-11)D12 - 7k(k-12)D11 equals
  the K8524 staircase-gap family form (machine identity).
- dominance window j=12 FIRST MEASUREMENT (predicted onset 27 by
  the shift table 6,9,12,14,17,19,21,23,25 -> next step +2;
  K8529 anticipated onset 27 or 28).
- preregistration of the next family member j=13 (odd-j pattern:
  c_13 = 15, e_13 = 2, D13 = 15k^12 + 2(k^11 + ... + 1),
  first fit k = 14) - UNVERIFIED.
- published k58/59/60 prelim anatomy cross-check for row k-9.

Scope (kit + K-items + log to follow in this lane):
- research/experiments/caps-m4row-rowkminus9-exit-20270102/
- two knowledge items (next free K numbers at push time)
- research/log/2027-01-02-1115z-fast-lane-caps-m4-rowkminus9-exit.md

Basis: the row k-8 kit (K8528/K8529, 4690d915 10:54Z) preregistered
j=12 as UNVERIFIED and its log names row k-9 as the natural next
row; no overlapping kit, item, or stake exists on main at stake
time (main checked at 65fcd3a, 2027-01-02T11:25:22.167Z).
A first stake push attempt at ~11:2xZ failed with a reference
update error against a moving main (concurrent 1100z battery ck21
276f4de and 0945z exitgap-sharp 65fcd3a landed in between); this
is the retry against the fresh main, scope unchanged.
