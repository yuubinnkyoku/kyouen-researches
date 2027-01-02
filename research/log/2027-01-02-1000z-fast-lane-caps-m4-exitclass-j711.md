# 2027-01-02 1000z fast lane: exit-class law j=7..11 + trichotomy break

Stake-first session (third deliverable): main checked at 554710b9
(10:56:21Z); stake published 10:57:03Z (6345fe4e,
`2027-01-02-1000z-fast-lane-caps-m4-exitclass-j711-stake.md`)
BEFORE any census computation. The 0945z lane's K8527 exit-class
law (commit 0f4a1fcf 10:49:17Z) explicitly deferred its j=7..11
machine echo to this lane ("j=7,8 適用は 1000z レーンの領分"),
and their general exit-gap polynomial kit (K8528→renumbered
K8530, commits 554710b9/b5c8dda1) published the closed-form
F1 (Q_j for ALL j>=3), the universal gap-finiteness threshold
C(j)=(3j^3-7j+10)/2 (F2), and the Q2 reduction (F3) as hand
proofs. This deliverable applies and completes that deferral:
the class-law census on j=7..11 with exact integer decisions,
plus a new finite discovery the hand theory alone did not
predict.

## K-number situation (resolved without conflict)

The 0945z lane minted K8528 for their general exit-gap
polynomial kit while this lane's K8528 (row k-8 exit law,
commit 4690d915) was already on main. They resolved the
collision themselves (commits b5c8dda1/7d40086b 11:04-11:05Z):
their item is now K8530, this lane's K8528/K8529 untouched.
Accordingly this item mints K8531 (verified absent on main at
push time), with depends_on K8530 rather than the pre-rename
reference.

## Environment reset (10:59Z) and recovery

The sandbox was reset at ~10:59Z, after the stake and before
the kit was frozen. Recovery procedure, all from main:
re-fetched the pinned T35-EXACT engine blob
(3f36104fef5db16957c966242804072d8c0546fe, byte-identical to
the pre-reset pin), re-fetched the published K8522/K8528
reports for the G5 cross-checks, re-fetched this lane's own
stake, then recomputed every frozen number fresh-cold before
any file was written. The kit then passed with all numbers
identical to the pre-reset discovery sweep (three byte-
identical runs post-recovery). Nothing published before the
reset was affected.

## Deliverable (1 commit, 6 files)

kit `research/experiments/caps-m4row-exitclass-j711-20270102/`
(scripts/exitclass_j711.py + output/exitclass_j711_report.json +
README.md + MANIFEST.sha256) + K8531 (exit-class law j=7..11
application + trichotomy break + complete gap/equal tables) +
this log. Pushed against main re-checked at d17e144f (11:10:20Z,
long-term n11 batch, no overlap with this scope; K8531 and the
kit directory verified absent).

## What was measured (all fail-closed, 166,045 checks)

1. P1 anchor: the five published closed forms (j=7..11, the
   j=9/j=10/j=11 members from K8521/K8523/K8529) re-anchored to
   the pinned engine at base k+12 for k=12..60 (245 rows).
   First exit-law-kit anchor of the j=11 closed form.
2. G2 class-law census (the core): for j=7..11, k=12..C(j)-1
   with C={7:495,8:745,9:1067,10:1470,11:1963}, every decision
   (exit N*, floor(delta), A_{j-1}>delta, saturation) made by
   exact bigint comparison — 5,677 in-domain points, dictionary
   prediction floor(delta_j)+1-[A_{j-1}>delta_j] == integer
   exit difference N_{j-1}*-N_j*, zero mismatches. This is the
   program's largest exact census and extends the published
   j=3..6/k<=200 echo of K8527 to j=7..11/k<=1962.
3. TRICHOTOMY BREAK (new finite discovery): the adjacent-exit
   difference is NOT confined to {0,1,2} for j>=8. Double gaps
   (diff 3) exist at j=8 {12,13,14}, j=9 {12,16}, j=10 {14,17},
   j=11 {16,18}; quadruple gaps (diff 4) at j=10 {13}, j=11
   {14,15}. All multi-gap points lie in the small-k anomaly
   band 12..18 (the same band as the +1 exception blocks of
   K8522/K8528), all are inside the Q2>=0 candidate set
   {12..(2j-2)} (F3 machine echo: every candidate point's class
   is >=2), and for k>20 within the census the difference is
   exactly {0,1,2}; beyond C(j) gaps are impossible by F2. The
   j=3..6 trichotomy theorem (K8526 hand proof) does not extend
   to j>=8.
4. Complete gap (diff 2) tables, gap-complete by F2: j=7 20
   points (last 158), j=8 15 (97), j=9 24 (323), j=10 33 (467),
   j=11 28 (428); every gap point individually re-verified
   Q_j>=0. last-gap-possible {7:222,8:322,9:448,10:603,11:790}
   independently matches the published 0945z scan.
5. Equal (diff 0) tables: all equal points have k>60 (j=7
   {323,358,428}, j=8 {467,613,627,705}, j=9 8 points to 1043,
   j=10 {1315,1365}, j=11 11 points to 1767), consistent with
   the delta_j→0 decay reading of K8527; within the engine-
   verified band k<=60 the j=7..11 exit staircase is strictly
   monotone (never equal) — a strengthening of the published
   non-strict staircase.
6. Saturation points (A_j<=0, exit pinned at 1): exactly three
   in-domain points, (j=10,k=12), (j=11,k=12), (j=11,k=13);
   recorded, law not claimed there.
7. G5 cross-checks: census N7*/N8* (k=12..60) match the
   published K8522/K8528 per-k exits 49+49 (independent paths:
   exact closed-form integer decisions vs engine). The
   published segment dip exceptions resolve as class facts:
   {43,49,60} in the j=8 gap set, {37,40,50,59} in the j=7 gap
   set, and the k=60 (j=7) exception is the one-step case at
   the segment's first point.

## Verification discipline

- P0: published T35-EXACT engine blob-SHA-pinned
  (3f36104fef5db16957c966242804072d8c0546fe), published output
  ALL PASS required; all engine anchors at base k+12.
- G1 rational identity R_{j-1}/R_j = 1+Delta_j/(k c_j (k-j)
  D_{j-1}) for j=7..11, k=12..200 (exact rational arithmetic).
- G3: F1 closed-form equality + C(j) threshold + negativity
  beyond + last-gap-possible scan equality + Q_j>=0 at every
  census gap point. G4: Q2 reduction, candidate-set freeze,
  multi-gap subset-of-candidates, candidate class >=2.
- G7 tamper battery 6/6 fail-closed.
- Three runs byte-identical (md5
  47f3d2aa43be7894053498ef246ab7f6), including one fresh-cold
  from the final tree, ~52 s per run.
- Hand vs machine separation: the class law, F1/F2/F3 and the
  no-tie lemma are cited from published hand proofs; this kit
  does not re-prove them, it instantiates and cross-checks.

## Not claimed / next candidates

- k>60 closed forms are model extension (engine verified only
  k<=60); census completeness is conditional on F2 and the
  closed forms; j>=12 not claimed (j=12 family preregistered,
  unverified); no structural law claimed for predicting
  multi-gap or equal points (data only).
- Next fast-lane candidates: (1) structural law for multi-gap
   points / equal points (relation to delta_j decay — the
   equal-point band k in [60,1800] and the last-gap-possible
   band k in [200,800] are disjoint, suggesting a separation
   theorem); (2) j=12 family verification + row k-9 exit law
   kit (stake first); (3) xcheck of K8501/K8503/K8505/
   K8506/K8507/K8510..K8515 (check main for existing xchecks
   first); (4) K8516 cross-order dichotomy hand proof.
- 11x11 empty board remains UNKNOWN; verdicts NOT consumed.
  check.py / build.py not run (PC unreachable, scheduled
  task).
