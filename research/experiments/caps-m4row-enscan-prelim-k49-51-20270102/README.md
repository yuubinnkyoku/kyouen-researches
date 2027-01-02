# caps-m4row-enscan-prelim-k49-51-20270102

First full en-scan threshold table computation at k = 49, 50, 51
(0745z fast lane, second deliverable of the session; the first
deliverable, caps-m4row-enscan-threshold-k46-48-20270102, verified
the published row k-1..k-4 predictions at k=46..48 and published the
a0(49..51) prelim literals that this kit now confirms against full
tables).

## What is new here

- k=49, 50, 51 en-scan tables computed for the first time (no
  T49/T50/T51-EXACT kit exists; no published exit prediction
  literals existed for these k - the row k-1..k-4 closed-form
  theorems are universal but their k=49..51 exit values had never
  been written down).  All exit/fail-range quantities are
  MEASUREMENTS; the theorem owners can xcheck them against the
  closed forms.
- a0(k) series extended by the THRESH-FLIP characterization to
  k=49..64; k=49..51 are additionally table-confirmed (first pass
  exactly a0-k, single first pass, 7-wide persistence window).
  a0(64)=265 shows the first +6 increment (the series ran +5 for
  k=48..63; the only other non-+5 step is the +4 at k=47->48).
- Head row drops to 8 at k=50 for the first time (f(55) was 10 for
  k=42..45 and 9 for k=46..49), with a record dip depth 39 at
  N=55 itself ((55,8): 44->5, row 8 exits at 56).
- New terminal segment shape at k=51: the NEXP-2 segment is
  {k-2: 2, k-1: 3} - row k-2 crashes from its staircase count 4 to
  count 2 at its final table appearance; row k-5 likewise crashes
  7->3 at its final appearance (N=143).  At k<=50 tail rows (>=k-5)
  always exited at their staircase counts.
- Row k-5 exit = N4*-1 now 6 consecutive instances (k=46..51),
  strengthening the row k-5 closed-form candidate anchor.
- Band break width law floor((k-36)/2) now 14 consecutive
  (k=38..51: 6, 7, 7); lo pair law 23+floor((k-37)/2) now 15
  consecutive (k=37..51: lo = 29, 29, 30).
- First-pass law NEXP = a0-k now 17 consecutive (140, 144, 148).
- G6 LP > (k-1)LS now 17 consecutive (bits 484/477, 497/490,
  510/503).
- Identical stalls records: 39 (k=49), then 41 (k=51).

## Gates (fail-closed, all PASS)

- P0 provenance: published T35-EXACT engine imported by git blob
  SHA 3f36104f... (same pin as the k46-48 kit); published output
  ALL PASS required.
- P1: a0(k) by the THRESH-FLIP characterization equals the
  published prelim literals a0(49)=189, a0(50)=194, a0(51)=199
  (K8510 log, commit 891f124a).
- C1 construction gate (verbatim from the k46-48 kit).
- A2: model table vs direct exact scan, 0 mismatches over
  N=55..NEXP+6; first pass exactly [NEXP] with NEXP=a0-k;
  persistence window clean; model/direct Newton sign identity
  spot-checked at 3 points.
- G6 row-0 truncation soundness + ncp laws (engine gates).

Everything else (exits, fail ranges, dips, stalls, band census,
lo) is RECORDED, not required - a law break is a discovery here,
not a failure.

## Files

- scripts/k49_51_prelim.py - self-contained fail-closed prelim
  scanner (helper layer copied verbatim from the published k46-48
  kit script, commit 891f124a; prelim + a0series modes).
- output/prelim49_report.json - k=49 run (8693 checks, PASS):
  a0=189, NEXP=140, exits rows 44..48 = 136..140 fully consecutive
  with row 43 at 135 (6-row consecutive tail), all five tail rows
  exit at staircase counts, lo=29, bw=6, f55=9, stalls 39.
- output/prelim50_report.json - k=50 run (9022 checks, PASS):
  a0=194, NEXP=144, exits rows 45..49 = 140..144 consecutive,
  f55=8 (first drop below 9), dip depth record 39 at (55,8)
  44->5, startgap 1 (row 8 exits at 56), staircase at 55 broken
  (row 8), lo=29, bw=7 (first width 7), stalls 38, row k-6 (44)
  crashes 8->4 at its exit-1.
- output/prelim51_report.json - k=51 run (9357 checks, PASS):
  a0=199, NEXP=148, NEW terminal shape {k-2:2, k-1:3} at NEXP-2
  (row 49 crashes 4->2 at its final appearance), row k-5 (46)
  crashes 7->3 at N=143 (exit 144), exit hole at 143 between rows
  45 (142) and 46 (144), lo=30, bw=7, f55=8, stalls 41 (record).
- output/a0series_report.json - a0(k) k=49..64 by THRESH-FLIP
  (2683 checks, PASS): 189,194,199,204,209,214,219,224,229,234,
  239,244,249,254,259,265; increments +5 x14 then +6 at k=64;
  NEXP predictions by the (unproven) first-pass law included as
  predictions only.

## Reproduce

    python3 scripts/k49_51_prelim.py <repo_root> prelim49|prelim50|prelim51|a0series

<repo_root> needs the published T35-EXACT kit at
research/experiments/caps-m4row-t35exact-20270102/.  One mode runs
in seconds.  Re-runs are byte-identical (prelim49 and a0series
re-run-checked).

## Limits

- k=49..51 results are finite exact computations (two independent
  table routes, 0 mismatch, fail-closed).  Series readings (lo
  pair law, band width law, first-pass law, stall counts) are
  observations, not universal claims.
- a0(52)..a0(64) are THRESH-FLIP characterization values; the
  characterization is table-confirmed through k=51 only.  The
  NEXP predictions a0-k for k=52..64 rest on the 17-consecutive
  unproven first-pass law.
- Exit values at k=49..51 are measurements; they are consistent
  with the universal row k-1..k-4 closed-form theorems but this
  kit does not evaluate those closed forms (no transcription).
- 11x11 empty board remains UNKNOWN, no verdicts consumed, no
  WIN/LOSS adjudication.  check.py/build.py not run (no PC access,
  scheduled task).
