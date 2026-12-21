# n11 pin-horizon forward side batch 6 claim (2026-12-14 long-term lane session 1620z, ~17:15Z)

## Scope (claim-before-measure)

Six more cheap future pin obligations from the 1515z dup-audit
pin-horizon decomposition (kit 454bcc55 / addendum 49d56e5a,
`output/pin-horizon.json`), selected as the next-cheapest by
partner gate node count among obligations not yet discharged
(1530z/1540z/1545z/1600z batches: 15 unique rows; 1615z batch 4:
r9629/r15030/r8024/r16683/r54091, claim 1f1f2565, kit 0b1639c8;
1620z batch 5: r24342/r32524/r44971/r40247/r13404/r12655, claim
ece93268, kit 2e592f10+dd6f50d1). Each target row is the
UNMEASURED member of a duplicate-key group of the pinned probe
worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
re-verified this session) whose partner is already measured by a
completed lane:

| row | partner | key | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|-------|----------------------|----------------------|
| r15133 | r712 | 1152921505160495104:33024 | 78 | 16795 | 31600 (150th) |
| r54009 | r956 | 1161928772849500160:16 | 101 | 23737 | 23482 (154th) |
| r17691 | r2275 | 1152923737989906432:128 | 90 | 11038 | 6203 (173rd) |
| r40571 | r963 | 1152922604185583616:33555456 | 97 | 23962 | 23482 (154th) |
| r15111 | r1030 | 1152921505143717888:1081600 | 82 | 16795 | 30565 (160th) |
| r40913 | r2175 | 1152921504749617152:0 | 95 | 1018 | 1016 (172nd) |

All six groups are exactly-2-member (worklist grep re-verified
this session, 2 hits per key, no third member); unlike batch 5
there is no 3-member group here. None of the six target rows
exists in any side bank on the knowledge mount (checked this
session, 0 hits per row).

## Expected partner ledgers (pinned verbatim, re-read this session from the lane outputs on the knowledge mount; all partners verified 4-pass gate node-exact + third A/B pair-identical)

- r15133: gate fields4-8 = `78,0,15000000,1,2362436`; third fields3-8,10- =
  `5,78,78,1,2717466,1489580,1152921505160495104,33024,clean,quads=95670,ttOverwrites=15260,memoPower=22`
- r54009: gate = `101,0,15000000,2,2372640`; third =
  `5,101,101,2,2713559,1538916,1161928772849500160,16,clean,quads=95670,ttOverwrites=18681,memoPower=22`
- r17691: gate = `90,0,15000000,2,2455385`; third =
  `5,90,90,2,2780365,1644245,1152923737989906432,128,clean,quads=95670,ttOverwrites=19598,memoPower=22`
- r40571: gate = `97,0,15000000,2,2515599`; third =
  `5,97,97,2,2868450,1646082,1152922604185583616,33555456,clean,quads=95670,ttOverwrites=28075,memoPower=22`
- r15111: gate = `82,0,15000000,1,2550656`; third =
  `5,82,82,1,2957622,1556350,1152921505143717888,1081600,clean,quads=95670,ttOverwrites=31574,memoPower=22`
- r40913: gate = `95,0,15000000,2,2578893`; third =
  `5,95,95,2,2936119,1710590,1152921504749617152,0,clean,quads=95670,ttOverwrites=36383,memoPower=22`

## Protocol (identical to the 1530z series, kit 2aa7bc5a)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
(15M/15M). HARDENED (empty/short/corrupt output = hard error, never
INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-172nd-class1016-lane` (a partner lane; both pins re-verified
byte-exact this session). Bank on the knowledge mount:
`_n11-pinhorizon6-side-1620z-20261214-bank`. Partner comparison is
IN-DRIVER against the pinned expected values above; disagreement
would be logged PINHZ_CONFLICT without aborting remaining rows.
Single-threaded, nice 19; fleet-wide briefly 5 single-threaded
processes (4 lane drivers in other containers + this batch), back
within the ~4-parallel guideline at completion.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure).


## Kit publication (this session, 17:12-17:13Z)

Published `research/experiments/n11-pinhorizon6-side-1620z-20261214/`
in two commits:

- `3bcbf3b7` (99 files): README.md, scripts/measure_pinhz6.sh,
  input/ (18: 6 input.csv, 6 worklist-lines, 6 partner third
  witnesses re-read from the bank mount), output/ (bank 79 incl.
  measure.log with the measurement + two resume re-runs).
- `34e10bc6` (4 files): MANIFEST-sha256 (102 rows, sha256sum -c
  all-OK locally), scripts/verify_pinhz6.py, output/verify-run1.txt,
  output/verify-run2.txt. 103 files total.

Self-verification before push: verify_pinhz6.py PINHZ6_OK checks=434
BAD=0, two consecutive runs byte-identical (both transcripts
published). Post-push fetch-back (git blob SHA + byte size for every
file, including the 24 zero-byte .err files): 103/103 match, 0
mismatch, 0 missing, 0 extra.

Push-side process notes (disclosed):

- The first push attempt from a hand-retyped base64 payload was
  rejected by an in-code FNV-1a chunk guard before any API call
  (transcription error caught pre-flight; nothing pushed). The
  successful pushes extracted the payload directly from the staging
  file via the sandbox shell, eliminating hand transcription. No
  push-side file drop this time (get_commit perPage=100: 99/99 files
  present in 3bcbf3b7).
- Environment anomaly (also disclosed in kit README): resume re-run 1
  lost the r54009 SKIP line to a knowledge-mount append failure
  (10-second stall; no bank file touched, no re-measurement ran);
  re-run 2 showed all six SKIP lines. The published measure.log tail
  contains both re-runs as they happened.
- Parallel-session fact (their claim, not re-derived here): 1645z
  claimed a third-party xcheck of the batch-6 bank at 17:08:43Z
  (3342f450, XCHECKPINHZ6BANK_OK 239 checks BAD=0 per that commit's
  message) before kit publication. The kit transcripts themselves
  (output/*.out, third raws) have not yet had a third-party xcheck.

Obligation ledger effect: 6 more rows fully cross-checked with the
partner lane (counting rows, 187 after batch 5 -> 181). All six
groups are exactly-2-member; no 3-member group in this batch.
