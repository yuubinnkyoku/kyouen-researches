# 2027-01-02 0830z fast lane: caps m4 k=58..60 en-scan prelim + K8508 E2 crosscheck k=46..60 (15/15) + a0 series to k=170 — two-step exit dips are a recurring phenomenon (6 instances at k=56/59/60), dip depth record 49, row k-5 exit N4*-2 second exception at k=58; second deliverable: threshold CROSS-ORDER dichotomy census (k=9..60) + dip block structure (154/154 contiguous j-blocks)

Two deliverables of the 0830z session, published as kits
`caps-m4row-enscan-prelim-k58-60-20270102` (+ provisional K8515)
and `caps-m4row-crossorder-20270102` (+ provisional K8516).
Session lineage: 891f124a, 19d9664a, 8d656ec6, 82f9be18 (0745z).

## 1. First deliverable: k=58..60 prelim (11870 / 12253 / 12642 checks, all PASS, rerun byte-identical)

- a0(58)=234, a0(59)=239, a0(60)=244 — the K8511 characterization
  values are TABLE-CONFIRMED (single first pass at NEXP = 176/180/184,
  persistence clean).  The a0-k first-pass law is now **26
  consecutive k** (k=35..60); THRESH-FLIP table-confirmed through
  k=60.
- **K8508 E2 exit law crosschecked at k=46..60, 15/15** (n4star
  mode, 63 checks): row k-4 table exit == N4*(k) closed form at
  every k (..., 168, 173, 177, 181).  Inputs are the byte-verified
  published outputs of the four earlier kits plus this kit.
- **Two-step exit dips recur**: k=59 rows 7 and 8, k=60 rows 7, 8
  and 10 all show the exit-2 pre-dip + exit-1 deep-dip shape, after
  the single k=56 row 9 instance of K8513.  The all-anomalies-at-
  exit-1 reading now reads: holds at k=46..55, 58; broken at k=56,
  59, 60.  Dip depth record **49** (k=59 row 8, N=65, count 4 vs
  staircase 53), then 48 (k=60 row 10).
- **Row k-5 exit = N4*-2 at k=58** (171 vs 173): second exception
  after k=52.  Machine census over the 15 published tables: N4*-1
  at 13/15 (exceptions k=52, k=58, both N4*-2); k=59/60 return to
  N4*-1.
- **Staircase law at N=55 breaks at k=58 via the head row**: row 7
  is already mid-dip at the window start (count 48 vs staircase 53),
  dips to 17 at N=56, exits at 57.  f(55) stays 7 at k=58..60 (no
  drop to 6 in this range).
- Tail crash drift: k=58 rows k-4/k-3, k=59 rows k-6/k-5/k-3/k-2,
  k=60 rows k-7/k-6 dip at exit-1; no row k-1 crash in k=58..60.
- Series laws continue: lo = 33/34/34 (pair law **24 consecutive**,
  k=37..60), band width 11/11/12 (**23 consecutive**, k=38..60;
  width 11 first at k=58, 12 first at k=60), G6 **26 consecutive**,
  NEXP-N2* gap 2/1/1, identical stalls 59/61/60, deviant 16 (k=60).
- a0 series extended to k=170 (characterization, exact integer
  arithmetic, 56034 checks): increment-6 events at k =
  64, 69, 73, 77, 80, 82, 85, ... with shrinking gaps
  (5, 4, 4, 3, 2, 3, 2, 2, ...); **first increment-7 at k=166**
  (a0(166)=847).  a0(61..64)=249/254/259/265 confirms the K8511
  first-+6 reading at k=64.

## 2. Second deliverable: cross-order census + dip block structure (159174 + 87309 checks, all PASS, rerun byte-identical)

The 0745z session left open: "can the k=56 two-step exit dip be
explained as a near-tie configuration of the t-thresholds?"  This
session answers structurally (kit `caps-m4row-crossorder-20270102`,
provisional K8516):

- **Cross-order dichotomy (k=11..60, all 50 k)**: at the canonical
  base a0(k)-2, head rows 0..desc_end cross thresholds in EXACTLY
  j-descending order, tail rows asc_start..k-1 in EXACTLY
  j-ascending order, with a single mixed transition band (width
  1..4) between.  k=9, 10 are an INVERTED regime (head ascending,
  tail descending).
- **Closed-form band boundaries exact on k=35..60 (26/26)**:
  desc_end = ceil(k/2)+1, asc_start = floor((k+12)/2), band width
  4 (even k) / 3 (odd k).  Below k=35 shifts of at most 1 at a few
  even k (recorded per-k).
- **lo lives in the transition band**: the first jmax-violation
  row lo is inside the band at every k=20..60 (41/41).  This gives
  the K8496 lo pair law a structural home (a width-3/4 mixed-order
  band whose position grows as k/2).
- **All 154 count anomalies in the k=46..60 published tables have
  contiguous crossed j-blocks** (154/154, machine-verified; the
  rebuilt model tables equal all 15 published tables, an
  independent model-route re-verification gate).  Dips are block
  crashes, not scattered crossings.
- **The 6 two-step exit-dip instances all sit in the j-descending
  region** with a common shape: small block (2..15) at exit-2,
  large block (30..46) at exit-1.  The k=56 unique-instance
  reading of K8513 is superseded by "recurring head-region block
  crash".

## 3. Method

Same provenance chain as the earlier prelim kits (T35-EXACT engine
blob SHA 3f36104f..., fail-closed; a0 literals from K8511
characterization with the first-pass gate as the table-confirmation
test; n4star REQUIRES the 15/15 equality; dipblocks REQUIRES the
15 table equalities).  All re-runs byte-identical (prelim58,
a0series, n4star15, census, dipblocks).

## 4. Watch items for the next prelim (k=61..63)

- a0(61)=249, a0(62)=254, a0(63)=259 (characterization); NEXP
  predictions by the first-pass law: 188 / 192 / 196.  a0(64)=265
  is the first +6 increment k - its table test is the highest-value
  next target.
- f(55): 7 continues or drops to 6?  (9->8 at k=50, 8->7 at k=57;
  if the ~7k rhythm holds, 7->6 near k=64.)
- Two-step dips: does the head-row cluster keep growing (k=59 had
  2 rows, k=60 had 3)?
- Row k-5 exit: N4*-1 streak vs another N4*-2 (currently 13/15)?
- Cross-order: does the dichotomy closed form survive past k=60,
  and does lo stay in the band?

## 5. Concurrency note

Latest main at session start: b0fff588 (long-term lane batch 9,
07:59-08:18Z), then 274638d6 / fc0871d9 (Dot Phase 72, K8514) /
7b604fbe (n11-12166 ck36) landed during this session's compute
phase (08:20-08:37Z).  No overlaps with this session's paths;
K8515/K8516 chosen as the next free numbers after K8514 (fc0871d9).
