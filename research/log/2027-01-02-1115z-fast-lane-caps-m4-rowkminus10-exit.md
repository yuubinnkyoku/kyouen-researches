# 2027-01-02 1115z fast lane: caps m4 row k−10 exit law (stage-2 kit)

Continuation of the 1115z fast-lane session (row k−9 kit published
earlier today at 6c8b8cca).  This entry records the SECOND
deliverable of the same session: the row k−10 (tenth-last en_scan
row) stage-2 exit kit.

Stake-first: `research/log/2027-01-02-1115z-fast-lane-caps-m4-rowkminus10-exit-stake.md`
(stake commit cb43d2b6) was published BEFORE the census
computation, claiming row k−10 + family law j=13 + dominance
window j=13.

## What was done

1. Discovery sweep (pre-kit, local): t10 closed form fitted on
   k = 11..60 at 3 bases (no mismatch), B0inc10 table scanned
   (k+2..3000), dominance windows j = 10..13, canonical exit
   census, count-12 census, segment [N10*, N9*) scan, family
   law j=13 fit (K8534 preregistration), j=14 preregistration.
2. Kit `research/experiments/caps-m4row-rowkminus10-exit-20270102/`
   built by mechanical transformation of the published row k−9
   kit (same gate structure G1..G8 + P0/X1/H9), all frozen
   tables recorded from the discovery phase and verified
   independently, fail-closed.
3. Kit run: ALL PASS, 210,674 checks; stdout byte-identical
   across three runs (md5 f2d3101c7221abe075d9613c638137d7);
   ~90 s per run.

## Headline results (all machine-verified on the recorded grids)

- t10 closed form = 6(k−10)(k−1)^{k−1}/(k^{k−9}·D10(k)),
  D10 = 6k⁹+(k⁸+…+1), k = 11..60, 3 bases per k (family law
  j=10 member; first fit at slot boundary k = 11).
- B0inc10 table: k = 11..22 no chain base (k+2..1000);
  **k = 23: 2519 = ALL-TIME RECORD spike** (near-AP healing
  25, 288, 567, 846, 1125, 1404, 1682, 1961, 2240, 2519 =
  +263, +279×4, +278, +279×3); k = 24: 404 (near-AP
  26, 53, 97, 141, 185, 228, 272, 316, 360, 404 = +27,
  +44×3, +43, +44×4 — unlike j=9 k=22, NO exact-AP chain at
  j=10); 4-point minimum plateau 62 at k = 37..40; 86 at k=60.
- Exit law: canonical exit == N10* for all k = 11..60 except
  the SCATTERED set {13, 14, 16, 17, 21} (exit = N10*+1,
  band-crossing, frozen failing-slot sets).  +1-exception
  shape series now: j=8 contiguous {11..15} → j=9 scattered
  1 hole {12,14,15,16} → j=10 scattered 4 holes
  {13,14,16,17,21} (k = 15, 18, 19, 20, 22 clean).
- Structure modes: k = 11..26 full-band-jump (jmax=0),
  k = 27..29 t_10-max sub-chain (canon < B0inc10:
  86<131, 90<111, 94<97), k = 30..60 theorem instances
  (onset shifts 27 → 30, i.e. +3 from j=9).
- count-12 census: single canonical dip k = 45 (N10*−1 = 114,
  count 4, failing slots {7..10}, band (t_6, t_7), j0-late
  type).  +1 dips at N10* itself: 13:7, 14:6, 16:3, 17:9, 21:8.
- Dominance window j=13 FIRST MEASUREMENT: onset 30 (reversal
  {14..29}, 16 elements).  Shift table j=3..13:
  6,9,12,14,17,19,21,23,25,28,30 (steps +3,+3,+2,+3,+2,+2,+2,
  +2,+3,+2): the +2 step RETURNS after the j=12 break; window
  growth +1/j restored (12/13/15/16).
- Family law j=13 CONFIRMED (K8534 preregistration):
  c_13=15, e_13=2, D13 = 15k¹²+2(k¹¹+…+1), full slot domain
  k = 14..60, first fit k = 14.  Δ_13 = 104k¹²+26(k¹¹+…+k²)
  +41k−168 exact identity, positive k = 14..300, hand-positive
  k ≥ 2.  j=14 preregistered: c_14=8, e_14=1,
  D14 = 8k¹³+(k¹²+…+1), first fit k = 15 (UNVERIFIED).
- Segments [N10*, N9*): exception exactly the published K8533
  row k−9 dip point k = 38 (N = 89 = N9*−1, row k−9 count 9);
  NO new exceptions.  10-row staircase k = 11..60.
  N10*(11) = N9*(11) = 1 (below the K8531 census band).
  Segment lengths N9*−N10* = 4 at k=13, 3 at k=14,17 are
  EXACTLY the K8531 j=10 quadruple-gap set {13} and double-gap
  set {14,17} (independent concordance).
- Anatomy cross-check: k = 58, 59, 60 published prelim row
  k−10 exits = N10* = 166, 170, 174 (3/3).
- no-tie D4''''''' hand proof (k²−6k+60 > 0; K8521 general
  lemma j=10 instance (k−22)² ≥ 0).

## Published

- Kit: `research/experiments/caps-m4row-rowkminus10-exit-20270102/`
  (scripts/rowkminus10_exit.py, output/rowkminus10_exit_report.json,
  README.md, MANIFEST.sha256).
- Knowledge: K8535 (row k−10 exit law, proved), K8536
  (family j=13 + dominance window j=13, computed).
- This log.

## Next-lane candidates (for the next fast-lane run)

- Row k−11 + family law j=14 + dominance window j=14
  (onset 32 or 33, OPEN; +2-step naive extrapolation says 32).
- +1-exception shape series: j=7 {10,11,15} / j=8 {11..15} /
  j=9 {12,14,15,16} / j=10 {13,14,16,17,21} — no pattern law
  yet; j=11 measurement would add the fifth data point.
- Spike-healing arithmetic: j=9 k=22 exact +36, j=10 k=23/24
  near-AP +279/+44 with a single −1 step each; a theory of the
  near-AP defect (why exactly one step drops by 1) is open.
- B10(k) count-12 domain threshold (single-crossing analysis).
- 11×11 remains UNKNOWN; verdicts not consumed; check.py /
  build.py not run (PC unreachable this session).
