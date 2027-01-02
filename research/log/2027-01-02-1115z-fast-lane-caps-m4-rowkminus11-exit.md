# 2027-01-02 1115z fast lane: caps m4 row k−11 exit law (stage-2 kit)

Continuation of the 1115z fast-lane session (row k−9 kit at
6c8b8cca, row k−10 kit at febbaae0).  This entry records the
THIRD deliverable of the same session: the row k−11
(eleventh-last en_scan row) stage-2 exit kit.

Stake-first: `research/log/2027-01-02-1115z-fast-lane-caps-m4-rowkminus11-exit-stake.md`
(stake commit 6b8124d9) was published BEFORE the census
computation, claiming row k−11 + family law j=14 + dominance
window j=14 (onset 32 OR 33).

## What was done

1. Discovery sweep (pre-kit, local): t11 closed form fitted on
   k = 12..60 at 3 bases (no mismatch; the closed form itself
   was published as K8529 by the 1000z lane), B0inc11 table
   scanned (k+2..12000 for k = 12..24 absence, exact for
   k >= 25), dominance windows j = 11..14, canonical exit
   census, count-13 census, segment [N11*, N10*) scan, family
   law j=14 fit (K8536 preregistration), j=15 preregistration,
   spike healing profiles for k = 25, 26.
2. Kit `research/experiments/caps-m4row-rowkminus11-exit-20270102/`
   built by mechanical transformation of the published row k−10
   kit (same gate structure G1..G8 + P0/X1/H9, plus the NEW
   +2-exception gate: two-step band-crossing structure with
   frozen dips at BOTH N11* and N11*+1), all frozen tables
   recorded from the discovery phase and verified
   independently, fail-closed.
3. Kit run: ALL PASS, 221,333 checks; stdout byte-identical
   across three runs (md5 159f0f12ce5b0ad15bc8fdbc6d49949f);
   ~130 s per run.

## Headline results (all machine-verified on the recorded grids)

- t11 closed form = 13(k−11)(k−1)^{k−1}/(k^{k−10}·D11(k)),
  D11 = 13k¹⁰+2(k⁹+…+1), k = 12..60, 3 bases per k (family law
  j=11 member, published as K8529; independent re-verification;
  first fit at slot boundary k = 12).
- B0inc11 table: k = 12..24 no chain base (k+2..1000 kit /
  k+2..12000 discovery); **k = 25: 11332 = ALL-TIME RECORD
  spike** (4.49x the previous record 2519 at j=10 k=23; near-AP
  healing 27, 1142, 2274, 3406, 4539, 5671, 6803, 7935, 9067,
  10200, 11332 = +1115 then +1132 x7 with two +1133 steps);
  k = 26: 534 (near-AP 28, 62, 115, ..., 534 = +34 then
  +53/+52 alternating); 5-point minimum plateau 50 at
  k = 44..48; 62 at k=60.  Spike growth series now
  1086 (j=9) -> 2519 (j=10) -> 11332 (j=11).
- Exit law: canonical exit == N11* for all k = 12..60 except
  the scattered set {15, 16, 18} (exit = N11*+1) AND
  **k = 14 (exit = N11*+2) — the FIRST +2 EXCEPTION EVER
  RECORDED** (j <= 10 had only +1 exceptions): r crosses t_11
  at N11* = 2, does NOT clear the band in one step (at
  N11*+1 = 3 only slot 0 fails, count 2), clears the row max
  t_0 only at N11*+2 = 4 (two-step band-crossing; dips
  {2: 9, 3: 2}).  +1-exception shape series: j=8 contiguous
  {11..15} -> j=9 scattered 1 hole {12,14,15,16} -> j=10
  scattered 4 holes {13,14,16,17,21} -> j=11 scattered 3 holes
  {15,16,18} + the +2 point k=14.
- Structure modes: k = 12, 13, 17, 19..28 full-band-jump
  (jmax=0), k = 29..31 t_11-max sub-chain (canon < B0inc11),
  k = 32..60 theorem instances (onset shifts 30 -> 32, +2
  from j=10).
- count-13 census: **canonical dips form the FIRST CONTIGUOUS
  4-CLUSTER {52, 53, 54, 55}** (N11*−1 = 140/144/148/152,
  counts 10/8/7/9, failing slots {2..11}/{3..11}/{4..11}/
  {5..11}, j0-late type with count == len(failslots), band map
  count c <=> r in (t_{11-c}, t_{12-c})) — j=8 {36,48}, j=9
  {38}, j=10 {45} were isolated and pairwise disjoint.
  +1 dips at N11* itself: 15:11, 16:8, 18:8; +2 dips at N11*
  AND N11*+1: 14:{2:9, 3:2}.
- Dominance window j=14 FIRST MEASUREMENT: onset 32 (reversal
  {15..31}, 17 elements) — the stake's naive +2 extrapolation
  was CORRECT.  Shift table j=3..14: 6,9,12,14,17,19,21,23,25,
  28,30,32 (steps +3,+3,+2,+3,+2,+2,+2,+2,+3,+2,+2); window
  growth stays +1/j (13/15/16/17).
- Family law j=14 CONFIRMED (K8536 preregistration):
  c_14=8, e_14=1, D14 = 8k¹³+(k¹²+…+1), full slot domain
  k = 15..60, first fit k = 15.  Δ_14 = 119k¹³+28(k¹²+…+k²)
  +44k−195 exact identity, positive k = 15..300, hand-positive
  k >= 2.  j=15 preregistered: c_15=17, e_15=2,
  D15 = 17k¹⁴+2(k¹³+…+1), first fit k = 16 (UNVERIFIED).
- Segments [N11*, N10*): exception exactly the published K8535
  row k−10 dip point k = 45 (N = 114 = N10*−1, row k−10 count
  4); NO new exceptions.  11-row staircase k = 12..60.
  N11*(12) = N10*(12) = 1 is EXACTLY the K8531 saturation point
  (j=11, k=12); N11*(13) = 1 < N10*(13) = 2 is the second
  (j=11, k=13) — both recorded by K8531 as outside the
  class-law premises, consistent with their j=11 equal table
  (all k > 60).  Segment lengths N10*−N11* = 4 at k=14,15 and
  = 3 at k=16,18 are EXACTLY the K8531 j=11 quadruple-gap set
  {14,15} and double-gap set {16,18} (machine-checked
  concordance).
- Anatomy cross-check: k = 58, 59, 60 published prelim row
  k−11 exits = N11* = 165, 169, 173 (3/3).
- no-tie D4'''''''' hand proof (k²−13k+143 > 0; K8521 general
  lemma j=11 instance (k−24)² >= 0).

## Published

- Kit: `research/experiments/caps-m4row-rowkminus11-exit-20270102/`
  (scripts/rowkminus11_exit.py, output/rowkminus11_exit_report.json,
  README.md, MANIFEST.sha256).
- Knowledge: K8538 (row k−11 exit law, proved), K8539
  (family j=14 + dominance window j=14, computed).
- This log.

## Next-lane candidates (for the next fast-lane run)

- Row k−12 + family law j=15 + dominance window j=15
  (onset 34 or 35 OPEN; +2-step naive extrapolation says 34,
  but j=12 broke +3 once — the j=14 confirmation strengthens
  the +2 default).
- +2-exception theory: why does k=14 (and only k=14 so far)
  need TWO steps to clear the band?  The +1/+2 exception shape
  series (j=8..11: {11..15} / {12,14,15,16} / {13,14,16,17,21}
  / {15,16,18}+{14:+2}) still has no pattern law; j=12 would
  add the sixth data point.
- Spike-healing arithmetic: j=9 k=21 near-AP ~134.5, j=10 k=23
  near-AP +279, j=11 k=25 near-AP +1132 — the dominant step
  grows superlinearly in k; a closed form for the near-AP step
  is open.
- Contiguous canonical-dip cluster {52..55}: is the j=12 dip
  set also clustered?  (j=8 {36,48}, j=9 {38}, j=10 {45},
  j=11 {52..55} — cluster formation theory open.)
- B11(k) count-13 domain threshold (single-crossing analysis).
- 11×11 remains UNKNOWN; verdicts not consumed; check.py /
  build.py not run (PC unreachable this session).
