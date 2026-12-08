# n11 222nd-kit (class-11490 segment 1451-1505 battery) published-raws independent re-parse: ALL PASS — 2026-12-08

Second-session independent re-parse of
`research/experiments/n11-class11490-segment-1451-1505-battery-two-hundred-twenty-second-host/`
(the 222nd host kit, class-11490 closeout battery, 55 rows), performed
by the 2026-12-08 ~06:40Z long-term-lane session (the same session
that claimed and launched the class-14171 and class-15601 lanes and
published the 220th-kit re-parse). This closes the
second-session-verification gap for the 222nd battery kit (the
census-11490kit re-parse 9c461712 verified the census outputs, not
the battery kit's raws).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed here; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.**

## Method

Identical to the 220th-kit re-parse
(`../n11-class30565-battery-published-raws-reparse-20261208/`):
blobs fetched from main via the GitHub connector (fetch commit at run
time d9abdcd8), SHA-256 recomputed by a pure-JS implementation
(FIPS-180-vector validated), every verdict re-derived from the
published transcripts only, kit CSV/verify-report treated as claims to
reproduce. Verifier: `reparse_222kit_published.js` (adapted from the
220th verifier with kit-specific constants); full output:
`reparse-output.txt`.

## Results — ALL PASS

- V1 core-blob sha256 pins: 10/10 exact (README, queue, facts, both
  raw-gate-passes parts, raw-k18cal, raw-third, results CSV,
  verify-report, lane log; MANIFEST itself is not self-pinned).
  V1b sample pins (k18.input.csv, r1451/r1485/r1505 input CSVs, all 4
  scripts): 8/8 exact. Pin coverage 18/67 files (rest of the
  per-row input CSVs not re-fetched this session; same convention as
  the 220th/223rd re-parses).
- V2 gate transcript: 448+448 = 896 lines = 224 replay + 224
  replay_done; 56 distinct (row,cap) pass-groups = 55 rows x 15M +
  1 escalation x 30M, each with exactly 4 passes.
- V3 gate node-exactness: 56/56 groups node-exact (wall_s excluded).
- V4 verdicts re-derived: 4 WIN [1452, 1480, 1485, 1502] / 51 LOSS /
  0 INDET; 1 gate 30M escalation [r1485, resolving WIN(1)]; gate
  resolving node sum 301,874,962 == README claim.
- V5 third: 55/55 A/B pairs node-identical at the third resolving cap
  (side marker and wall_s excluded); 55/55 gate agreement; third node
  sum 350,321,177 == README claim; third 15M-INDET -> 30M rows =
  [1462, 1485] == README list (r1462 LOSS(2) @16,566,437, r1485 WIN(1)
  @25,139,066 at the 30M cap).
- V6 k18cal: gate 2 passes both `88,0,15000000,2,2794769`; third
  prefix `third,k18cal,5,88,88,2,3206199,1825665` exact.
- V7 results CSV: 55/55 rows field-exact vs re-derived values.
- V8 verify-report: every claim reproduced (rows_total=55 measured=55
  pending=0; win=4 loss=51 indef=0; win_rows=[1452,1480,1485,1502]
  elementwise; two_impl_measured=55 agree=55; BAD=0).
- V9 facts: 55/55 rows key+legal match the measured replay lines.
- V10 lane log: 6 LANE11490_START generations, 76 SKIP lines,
  LANE11490_DONE present — all equal to the README's operational
  history claims.

## Method notes

- The verifier's first V1 accounting included MANIFEST-sha256 itself
  in the pin-check denominator (the manifest is not self-pinned);
  cosmetic only, fixed in the published script (and the same fix was
  pushed to the 220th re-parse script, whose in-run verification had
  excluded the manifest correctly but whose published copy carried the
  cosmetic bug).
- Pre-publication defect caught in the adapted script: the mechanical
  220th-to-222nd adaptation had left two stale 30565 file references
  inside the V7/V8 code paths (`F["output/results-gate-30565.csv"]`,
  `F["output/verify-report-30565.txt"]`) and a stale run instruction;
  a standalone re-run would have failed file-not-found. The in-run
  verification that produced reparse-output.txt used the correct
  11490 paths throughout (its V7/V8 gates passed against the 11490
  blobs), so the published results are unaffected; the published
  script carries the fix and re-hashes to
  `96c172f2fa229108...` (MANIFEST-pinned).
- r1485's facts key is `1234267772876292096:0` (key_hi=0); the input
  CSV encodes key_lo and key_hi as separate fields
  (`target,0,5,1234267772876292096,0,95,...`), so a naive
  "key:hi"-substring check fails while the field-wise check passes.
- The 220th re-parse's method notes (A/B side-marker exclusion,
  third-resolving-cap independence, open_url ~32KB truncation caught
  by the sha pin check) apply verbatim here and were reused.

The 222nd kit's 4 WIN / 51 LOSS / 0 INDET closeout record and the
class-11490 secured status (31st row+key-secured class per the
coverage census) are now machine-verified end-to-end from published
blobs by a second session. Verdicts NOT consumed; 11x11 UNKNOWN.
