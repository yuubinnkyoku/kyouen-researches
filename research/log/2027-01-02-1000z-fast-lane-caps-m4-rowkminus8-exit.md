# 2027-01-02 1000z fast lane: row k−8 exit law + family law j=11

Stake-first session (second deliverable): main checked at 83f9e59b
(10:29:11Z, own first deliverable just landed; no rowkminus8 kit
/ K-item existed in scope — highest item K8526 from the 0945z
lane commit 3b0f9372); stake published 10:30:25Z (b1265220,
`2027-01-02-1000z-fast-lane-caps-m4-rowkminus8-stake.md`) BEFORE
any computation. Pre-stake discovery phase (frozen in the
session workspace, never published as claims): t8/c_8/e_8 fit,
B0inc8 sweep to B=3000, j=11 family fit, dominance j=8..11
measurement — all later re-derived independently by the kit.

## K-number renumbering (pre-push, 10:49Z)

The 0945z fast lane minted K8527 (exit class law + gap
finiteness, commit 0f4a1fcf 10:49:17Z) while this kit was being
finalized. No content overlap with this scope (no rowkminus8
kit, no family j=11, no dominance j=11 in their files — they
honored this lane's stake b1265220), so the two items here were
renumbered K8527->K8528 (row k-8 exit law) and K8528->K8529
(family law j=11 + dominance window j=11) before the push, and
relation notes to their K8527 were added (their adjacent-exit
gap law N_{j-1}*-N_j* in {1,2} is consistent with — and
complemented by — this kit's within-segment structure; their
law extends to j=11 once the j=11 closed form verified here is
available).

## Deliverable (1 commit, 7 files)

kit `research/experiments/caps-m4row-rowkminus8-exit-20270102/`
(scripts/rowkminus8_exit.py + output/rowkminus8_exit_report.json
+ README.md + MANIFEST.sha256) + K8528 (row k-8 exit law) +
K8529 (family law j=11 + dominance window j=11) + this log.
Pushed against main re-checked at 373f6391 (10:38:35Z, long-term
n11 batch, no overlap with this scope).

## What was measured / proved (all fail-closed, 206,406 checks)

1. t8 closed form (K8519 j=8 member) independently re-verified
   k=9..60 at 3 bases per k; k=9 (row 1) is the slot boundary
   j+1=9 (first fit exactly there, no domain extension needed).
2. B0inc8 chain table: onset k=19. The chain-ONSET TRIPLE
   k=19,20,21 is entirely SPIKE-shaped, each with arithmetic
   healing: k=19 (546): top-2 subchain at B=21, then exactly
   +77 per step (21, 84, 161, 238, 315, 392, 469, 546);
   k=20 (210): top-2 at 22, ~+29 per step; k=21 (137): top-2
   at 23, alternating +19/+18. Second recorded instance of
   constant-step healing (j=7: k=17 at +47). Minimum PLATEAU
   55 at k=29..32 (a 4-point minimum vs j=7's single minimum
   31 at k=29); monotone rise to 93 at k=60. Reversal window
   k=9..18: no chain base on k+2..1000, t_8<t_7 at every base
   k+2..200.
3. CHAIN-ONSET / DOMINANCE-ONSET COINCIDENCE (recorded
   observation): B0inc_j chain onset equals the dominance-window
   onset so far (j=6: 14, j=7: 17, j=8: 19). The 0930z log's
   guess "chain onset k = 2j+3 (predict 20 for j=8)" is
   DISPROVED: onset is 19, matching the dominance shift table
   6,9,12,14,17,19,21,23 instead. Chain onset at dominance
   onset is expected heuristically (t_j>t_{j-1} is the top edge
   of the chain) but the converse (the whole chain flips at the
   same k) is not derivable from dominance alone — recorded as
   a conjecture-level pattern, not claimed as proved.
4. Dominance window j=11 FIRST MEASUREMENT: reversal {12..24},
   onset 25 (K8523's "25 or 26" resolved to 25). Shift-law
   table now 6,9,12,14,17,19,21,23,25 (steps +3,+3,+2,+3,+2,+2,
   +2,+2). j=8/9/10 windows re-measured consistently with
   K8520/K8522.
5. D4''''' no-tie hand proof for j=8: per-prime valuations give
   k^{N+k-8} | 5(k-8), but k^{N+k-8} >= k^2 > 5(k-8) since
   k^2-5k+40 > 0 for every k (discriminant 25-160 < 0).
   Sharpest of the series: the quadratic bound suffices here
   (j=7 needed k^3), i.e. the no-tie margins get EASIER as j
   grows.
6. Exit law: N8*(k) base-free; canonical exit == N8* at 49 of
   k=9..60, EXCEPTIONS = the CONTIGUOUS block {11,12,13,14,15}
   with exit = N8*+1 — a NEW qualitative structure vs j=7's
   scattered {10,11,15}: the +1 exceptions form one interval
   with monotonically growing frozen failing-slot sets
   [0..2],[0..4],[0..5],[0..6],[0..7] and dip counts 4,6,7,8,9.
   At k=11..15 the canonical thresholds are fully REVERSED
   (decreasing, t_0 max, t_8 min); r crosses t_8 at N8* inside
   the band and clears the row max one step later.
   Theorem instances k=25..60; model-fact modes: k=9,10,16..21
   full-band jump, k=22,23,24 t_8-max sub-chain.
7. count-10 census: canonical dips ONLY at k=36 (83, count 8)
   and 48 (128, count 1) — two depths; 9-slot band map
   count c <=> r in (t_{8-c}, t_{9-c}) verified. The k=36 dip
   (depth 8, r in (t_0,t_1)) is the DEEPEST canonical dip in
   any row so far (j=6 max 6, j=7 max 5). The j=7 dip set
   {43,49,60} and the j=8 set {36,48} are DISJOINT — dip
   locations remain row-specific. The +1-block dips sit at
   N8* itself.
8. Segments [N8*,N7*) = {k-1:3,...,k-7:9} at k=12..60 with
   exceptions EXACTLY the published K8522 row k-7 dip points
   (k=43,49,60 at N7*-1, counts 5/3/1, bands re-verified).
   NO new exceptions; the new row k-8 dips (k=36,48) sit below
   the segment at N8*-1. 8-row staircase N8*<=N7*<=N6*<=N5*<=
   N4*<=N3<=N2<=NEXP at k=9..60. Delta_8 = 44k^7+16(k^6+...+
   k^2)+26k-63 staircase identity (K8524 family form, machine
   echo).
9. Family law j=11 (K8523's preregistered prediction c_11=13,
   e_11=2) CONFIRMED out-of-sample on the full slot domain
   k=12..60 at 3 bases per k (first fit k=12); Delta_11 =
   77k^10+22(k^9+...+k^2)+35k-120 exact staircase identity,
   positive k=12..300, hand-positive k>=2 (leading term
   77k^10 >= 78848 > 120). Delta_7..Delta_10 identities
   re-verified. PREREGISTERED next: j=12 with c_12=7, e_12=1,
   D12=7k^11+(k^10+...+1), first fit k=13 (UNVERIFIED).
10. H9 anatomy cross-check: published k58/59/60 prelim row k-8
    exits = N8* (168, 172, 176), 3/3, independent path.

## Verification discipline

- P0: published T35-EXACT engine blob-SHA-pinned
  (3f36104fef5db16957c966242804072d8c0546fe), published output
  ALL PASS required.
- X1 extended-Newton bridge: 96 points, both directions.
- G8 tamper battery: 6/6 fail-closed (D8+1, N8* exponent, c_11,
  dip table, segment set, dominance window).
- Three runs byte-identical (md5
  594670907fd828a43658727ae20f1579), one fresh-cold from the
  final tree, ~56 s per run.
- Discovery (unfrozen) sweeps: B0inc8 search to B=3000 before
  freezing the table; k=19/20/21 healing profiles measured
  separately and recorded as discovery facts (not re-verified
  by the kit).
- Kit-written-twice discipline: the j=7 kit's known typo class
  (th[j+]) appeared exactly as predicted in the first j=8
  draft; caught by py_compile before any run, fixed, then
  first run PASS.

## Not claimed / next candidates

- B0inc8 closed form beyond the table; dominance-window hand
  proofs (all j); count-10 domain threshold B8(k); canonical
  exits at k<=24 are model facts; family law beyond k=60 or
  j>=12.
- Next fast-lane candidates: (1) j=12 family verification
  (c_12=7, e_12=1, slot domain k=13..60, degree 12) + row k-9
  exit law kit (stake first; count-11 census, 9-row staircase,
  +1-exception structure — does the contiguous block persist
  or scatter?); (2) constant-step healing derivation
  (+47/+77/+29/+18-19 spikes — a general rule via the h_j
  geometry); (3) the chain-onset = dominance-onset conjecture
  (check j=9: predicted chain onset 21 vs B0inc9 table);
  (4) xcheck of K8501/K8503/K8505/K8506/K8507/K8510..K8515
  (check main for existing xchecks first); (5) K8516
  cross-order dichotomy hand proof.
- 11x11 empty board remains UNKNOWN; verdicts NOT consumed.
  check.py / build.py not run (PC unreachable, scheduled task).
