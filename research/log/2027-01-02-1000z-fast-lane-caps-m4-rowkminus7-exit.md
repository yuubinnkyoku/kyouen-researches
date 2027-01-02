# 2027-01-02 1000z fast lane: row k−7 exit law + family law j=10

Stake-first session: main checked at b82f045e (10:03:01Z), no
rowkminus7 kit / K8522 item / j=10 verification existed; stake
published at 10:06Z
(`2027-01-02-1000z-fast-lane-caps-m4-rowkminus7-stake.md`) BEFORE
any computation, per the 0930z candidate list (items 2 + 1).

## Deliverable (1 commit, 7 files)

kit `research/experiments/caps-m4row-rowkminus7-exit-20270102/`
(scripts/rowkminus7_exit.py + output/rowkminus7_exit_report.json +
README.md + MANIFEST.sha256) + K8522 (row k-7 exit law,
provisional number) + K8523 (family law j=10 + dominance window
j=10, provisional number) + this log.

## What was measured / proved (all fail-closed, 203,837 checks)

1. t7 closed form (K8519 j=7 member) independently re-verified
   k=8..60 at 3 bases per k; k=8 (row 1) is a RECORDED slot-
   domain extension (first fit at the slot boundary).
2. B0inc7 chain table: onset k=17 with SPIKE 289 — the healing
   is an exact arithmetic progression: top-2 subchain at B=19,
   then each further step costs exactly +47 (19, 54, 101, 148,
   195, 242, 289). Much cleaner than the j=6 spike (k=14, 738).
   Single minimum 31 at k=29; k+2 for EVERY k=30..60.
   Reversal window k=9..16: no chain base on k+2..1000, t_7<t_6
   at every base k+2..200 (discovery sweep went to 3000).
3. Dominance window j=10 FIRST MEASUREMENT: reversal {11..22},
   onset 23. Shift-law table now 6,9,12,14,17,19,21,23
   (steps +3,+3,+2,+3,+2,+2,+2). j=7/8/9 windows re-measured
   consistently with K8520.
4. D4'''' no-tie hand proof for j=7, a sharpening of the K8521
   general lemma: per-prime valuations give k^{N+k-7} | 9(k-7),
   but k^{N+k-7} >= k^3 > 9(k-7) since k^3-9k+63>0 for k>=9.
   The valuation form avoids absorbing D_j into the coprime
   split and works verbatim for every family row with
   c_j(k-j) < k^3.
5. Exit law: N7*(k) base-free; canonical exit == N7* at 49 of
   k=9..60, EXCEPTIONS {10, 11, 15} with exit = N7*+1. New
   structure discovery: at k=10,11,15 the canonical thresholds
   are fully REVERSED (decreasing, t_0 max, t_7 min) — r crosses
   the row MINIMUM t_7 at N7* inside the band and clears the row
   max one step later (frozen failing-slot sets {0,1}/{0}/{0,1}).
   Theorem instances k=22..60; model-fact modes: k=9..19
   full-band jump (row max t_0), k=20,21 t_7-max sub-chain
   (canonical < B0inc7 yet exit still N7*).
6. count-9 census: canonical dips ONLY at k=43 (110, count 5),
   49 (133, 3), 60 (177, 1) — three different depths; 8-slot
   band map count c <=> r in (t_{7-c}, t_{8-c}) verified.
   Cross-row comparison: the j=6 dip set {37,40,50,59,60} and
   the j=7 dip set {43,49,60} intersect ONLY at k=60 — dip
   locations are row-specific; k=60 is so far the only k that
   dips in both rows. The +1-group dips sit at N7* itself.
7. Segments [N7*,N6*) = {k-1:3,...,k-6:8} at k=12..60 with
   exceptions EXACTLY the published K8520 row k-6 dip points
   (k=37,40,50,59,60 at N6*-1, counts 5/2/4/1/6, bands
   re-verified). NO new exceptions; the new row k-7 dips
   (k=43,49,60) sit below the segment at N7*-1.
   7-row staircase N7*<=N6*<=N5*<=N4*<=N3<=N2<=NEXP at k=9..60.
   Delta_7 = 35k^6+14(k^5+...+k^2)+23k-48 staircase identity.
8. Family law j=10 (K8521's preregistered prediction c_10=6,
   e_10=1) CONFIRMED out-of-sample on the full slot domain
   k=11..60 at 3 bases per k; Delta_10 =
   65k^9+20(k^8+...+k^2)+32k-99 exact staircase identity,
   positive k=11..300, hand-positive k>=2. PREREGISTERED next:
   j=11 with c_11=13, e_11=2, D11=13k^10+2(k^9+...+1),
   first fit k=12 (UNVERIFIED).
9. H9 anatomy cross-check: published k58/59/60 prelim row k-7
   exits = N7* (169, 173, 178), 3/3, independent path.

## Verification discipline

- P0: published T35-EXACT engine blob-SHA-pinned
  (3f36104fef5db16957c966242804072d8c0546fe), published output
  ALL PASS required.
- X1 extended-Newton bridge: 96 points, both directions.
- G8 tamper battery: 6/6 fail-closed (D7+1, N7* exponent,
  c_10, dip table, segment set, dominance window).
- Two consecutive runs byte-identical (md5
  12551ac37c67d3c377b06cb41da3c7c7), fresh-cold re-run from the
  final tree byte-identical, ~52 s per run.
- Discovery (unfrozen) sweeps: B0inc7 search to B=3000 before
  freezing the table; k=17 healing profile measured separately.

## Cross-lane concordance (0945z lane, commit 3b0f9372 10:24Z)

The 0945z fast lane honored this lane's stake (2754319e): it
removed the family law j=10 + dominance window j=10 from its
gendelta/fullrev kit and left K8522/K8523 free. Its disclosed
concordant values all match this kit's frozen measurements:
c_10=6, e_10=1, first fit k=11, dominance onset w_10=23,
reversal set {11..22}, Delta_10=65k^9+20(k^8+...+k^2)+32k-99
(6/6 concordant). Its K8524 (general Delta identity, hand proof
all j>=3) supersedes the "general identity unproven" limitation
this lane's K8523 originally carried (K8523 updated to cite it);
its K8525 full-reversal window law (j=7: k=8..16) is consistent
with this kit's j=7 reversal window (k=9..16 measured here;
k=8 is outside this kit's 9..60 frame but recorded in K8522's
relation note).

## Not claimed / next candidates

- B0inc7 closed form beyond the table; dominance-window hand
  proofs (all j); count-9 domain threshold B7(k); canonical
  exits at k<=21 are model facts; family law beyond k=60 or
  j>=11.
- Next fast-lane candidates: (1) j=11 family verification
  (c_11=13, e_11=2, slot domain k=12..60, degree 11) + row k-8
  exit law kit (same template, j=8; t8 closed form already
  known from the family, B0inc8/count-10 census/segments
  unmeasured); (2) k=17 spike constant-step healing derivation
  (+47 = ?) and the spike-position rule (chain onset k =
  2j+3? j=6:14, j=7:17 — check j=8: predicted onset 20?);
  (3) xcheck of K8501/K8503/K8505/K8506/K8507/K8510..K8515
  (check main for existing xchecks first); (4) K8516
  cross-order dichotomy hand proof.
- 11x11 empty board remains UNKNOWN; verdicts NOT consumed.
  check.py / build.py not run (PC unreachable, scheduled task).
