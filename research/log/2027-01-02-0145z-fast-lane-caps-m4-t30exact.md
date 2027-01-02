# 0145z fast lane: Theorem T30-EXACT kit + K8485 + log (third deliverable of the session)

Session continuation (after context compaction): the 0130z run of this
fast lane published Theorem T29-EXACT (commit 0ec5836a) and the T30
band-2 slice erratum (commit 78b6f481); both are logged in
2027-01-02-0130z-fast-lane-caps-m4-t29exact.md.  This entry records
the third deliverable: Theorem T30-EXACT, closing the t=0 column at
k = 30.

## Deliverable

Theorem T30-EXACT (universal, hand proof + deterministic kit):

    d_30(0)|(a,v) = 0  <=>  0 <= v <= (a-31)//30   (a >= 31, v >= 0)

strictly positive outside the band for a >= 37, with exactly six
exception rows a=31..36 (w(30)=6, FOURTH consecutive six-row band,
K8481 k=30 peek forecast confirmed universally): a=31,32,33
two-negative (v in {1,2}), a=34,35,36 single-negative (v=1), a=37
(k+7) clean.  depth2(30)=3 (wave law) and w(30)=6 (bandwidth law)
both hold.  With K8409..K8484, the t=0 column is now exactly resolved
for ALL k <= 30.

## Key facts (all machine-confirmed by the kit)

- a0(30) = 101, THRESH-FLIP 23rd predictive consumption; bases
  8/10/.../96/101 = a0(5..30), 26 consecutive hits; A=100 fails
  cond2.
- N = 71 = a0(30)-30 is the FIRST all-nonneg pass of the E_N
  G-certificate scan (base 99, N=55..71, all 30 rows): the
  N=a0(k)-k minimality pattern CONTINUES at k=30.  NEW: the failure
  table has an exact staircase structure, per-row negative count
  count(i) = 32-i on the failing band (N=55: rows 18..29 carry
  14,13,...,3 negatives, 102 total over 12 rows).
- B30 (BRACKET-DECOMP 24th consumption) is the FIRST bracket
  containing d_28; d_28 re-tie domain a >= 35 per K8483's a=29..34
  exception rows (skip structure keeps moving up with k).  The B29
  list published in K8484 is reproduced from the closed formula
  b_j = (k-j-1)C(k,k-j).
- S-side general convention (established at k=29 after the
  deg-based draft failed 87/87): R_{k-1}'(s) = (k-1)^(k-1)(s+1)
  Q_{k-1}((a-(k-1)+s)/(k-1)), subst power = divisor k-1 = 29.
  Consumed as-is at k=30: the 31x30 bivariate grid passed with ZERO
  mismatches on the first run - the convention reproduces cleanly.
- Shift certs: off=3 a=31..33, off=2 a=34..36, off=1 a=37..60,
  off=2 a=61..90, off=3 a=91..100 (scan-confirmed); band-2 slices
  below base 101: a=91..100, TEN (the erratum-corrected T29 forecast,
  now proven); 70 slices total.
- regime (ii) first nonempty at a=59.

## M30 qualitative findings (finite observation, new)

- The top slice a=100 opens at v=542: **the M-opening SHRINK trend
  REVERSES at k=30** (1986, 452, 251, 173, 542 for k=26..30; a 3.1x
  jump over k=29) while a0 keeps growing (84, 88, 92, 96, 101).
  The k=26..29 monotone shrink is broken for the first time.
- The [200,700] probe window is fully dirty (501/501 negatives) on
  a=31..99 - 69 rows, nearly DOUBLE k=29's 36 - and a=100 is
  partial with 159/501, the negatives starting exactly at the
  drift opening v=542 (cross-consistent).
- M30 first-negative drift over a in [31,100]: 1 (x18), 2 (x12),
  3 (x7), 4 (x6), 5 (x3), 6 (x3), 7 (x2), 8 (x2), 9 (x2), then
  10, 11, 12, 13, 15, 17, 19, 22, 26, 31, 38, 51, 74, 131, 542.

## T31 outlook (exact integer checks run in this session)

- a0(31) = 105 (A=104 fails cond2, A=105 holds both; T31 kit to
  machine-confirm).
- band-2 slices below base 105: a=94..104, ELEVEN (band_31 =
  (a-32)//31).
- If the M-opening reversal persists at k=31, the window probe
  becomes the primary qualitative watch item.

## Method / environment notes

- This session started from a context compaction AND an execution
  environment reset: the local T29 working tree was gone.  The T29
  kit, README, and K8484 item were restored from the published repo
  (commit 0ec5836a) via the GitHub connector, with fetch-back blob
  SHA match (a813577b for the verifier), and used as template /
  pin source / B29 published-list source.  Publishing kits to the
  repo made the reset a non-event - worth remembering.
- Transcription-slip lesson APPLIED: the PEEK_PINS table, the
  docstring exception values, the README exception values, and the
  K-item title values were ALL machine-spliced from the published
  T29 kit pin map; zero hand transcription anywhere; first G5 run
  passed with zero slips (vs 4 slips at k=28 and 4 at k=29).
- Builder precheck: all structural facts (T-FACTOR, family degrees,
  certificates, bivariate grid, E_N first pass, exception shape,
  regime (ii), NumL census) were verified BEFORE kit assembly;
  then the kit re-verifies everything from first principles.

## Verification

Kit: research/experiments/caps-m4row-t30exact-20270102/
(scripts/verify_t30exact.py, output/t30_verification.json,
README.md, MANIFEST.sha256).  stdlib only, deterministic,
fail-closed; 8 gates ALL PASS: 58,767 checks in ~45 s; rerun
byte-identical, output md5 5bea502df769e9868fc7496a04d15c59.
Tamper battery 10/10 detected (band, q30lead, engine, a0, nexp,
excpin1, excpin2, r29p, bcoeff, pair - single-line patterns only,
per the k=29 harness lesson).

K-item: research/knowledge/items/K8485-caps-m4row-t30exact.md
(K8485 provisional per AGENTS.md; renumber at merge if collided).

11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
adjudication is the chain owner's prerogative. check.py/build.py
not run (PC unreachable, scheduled task).
