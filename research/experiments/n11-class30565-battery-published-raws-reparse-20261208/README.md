# n11 220th-kit (class-30565 segment 1022-1074 battery) published-raws independent re-parse: ALL PASS — 2026-12-08

Second-session independent re-parse of
`research/experiments/n11-class30565-segment-1022-1074-battery-two-hundred-twentieth-host/`
(the 220th host kit, class-30565 closeout battery, 53 rows), performed
by the 2026-12-08 ~06:40Z long-term-lane session (the session that
claimed and launched the class-14171 and class-15601 lanes; see the
claim log `research/log/2026-12-08-n11-lane-claim-14171-15601.md`).
This closes the second-session-verification gap for the 220th kit
(it was the only closed-class closeout battery kit among the
213th/216th/217th/218th/219th/222nd/223rd generation without a
published-raws re-parse).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed here; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.**

## Method

- All blobs fetched from main via the GitHub connector at the kit
  paths (fetch commit at run time: 3c2961d7, i.e. after this session's
  claim commit; kit files unchanged since publication f077d036 /
  05186f40 / b7f95b0a).
- SHA-256 recomputed in-verification by a pure-JS implementation
  (no crypto library available in the verifying sandbox); validated
  against FIPS-180 vectors "abc", the 56-byte two-block vector, and a
  1000-byte vector cross-checked against Python hashlib before use.
- Every verdict re-derived from the published transcripts only
  (raw-gate-passes parts, raw-third, raw-k18cal); the kit's own
  results CSV and verify-report treated as claims to be reproduced,
  never trusted.
- Verifier: `reparse_220kit_published.js` (this directory); full
  output: `reparse-output.txt`.

## Results — ALL PASS

- V1 core-blob sha256 pins: 10/10 exact (README, queue, facts,
  both raw-gate-passes parts, raw-k18cal, raw-third, results CSV,
  verify-report, lane log) — deterministic re-fetch re-verified 6/6.
  V1b sample pins (k18.input.csv, r1022/r1024/r1074 input CSVs, all 4
  scripts): 8/8 exact. (The remaining 49 per-row input CSV pins were
  not re-fetched this session; disclosure: pin coverage 18/65 files,
  same convention as the 223rd-kit re-parse which verified 8.)
- V2 gate transcript: part1=520 lines, part2=520 lines, both
  newline-terminated (line-aligned, safe concatenation); 1040 total
  lines = 260 replay + 260 replay_done; 65 distinct (row,cap)
  pass-groups = 53 rows x 15M + 12 escalations x 30M, each with
  exactly 4 passes.
- V3 gate node-exactness: 65/65 groups node-exact on published
  fields 7-11 (legal,is_or,budget,result,nodes; wall_s excluded).
- V4 verdicts re-derived from transcripts: 47 WIN / 6 LOSS / 0 INDET;
  loss rows [1024, 1029, 1032, 1041, 1065, 1067]; 12 gate 30M
  escalations [1026, 1027, 1042, 1045, 1049, 1051, 1053, 1056, 1063,
  1064, 1068, 1071], all resolving WIN(1); gate resolving node sum
  572,021,099 == README claim.
- V5 third: 53/53 A/B pairs node-identical at the third resolving cap
  (side marker field excluded from the identity comparison; wall_s
  excluded); 53/53 gate agreement; third node sum 674,105,991 ==
  README claim; 17 third 15M-INDET -> 30M escalations [1022, 1026,
  1027, 1033, 1036, 1042, 1043, 1045, 1049, 1051, 1053, 1056, 1063,
  1064, 1068, 1071, 1073] == README list.
- V6 k18cal: gate 2 passes both `88,0,15000000,2,2794769`; third
  prefix `third,k18cal,5,88,88,2,3206199,1825665` exact.
- V7 results CSV: 53/53 rows field-exact vs the re-derived values
  (key, legal, gate cap/verdict/nodes, third verdict/nodes/cap,
  third_pair=identical).
- V8 verify-report: every claim reproduced (rows_total=53
  measured=53 pending=0; win=47 loss=6 indef=0; win_rows array
  elementwise match; two_impl_measured=53 agree=53; BAD=0).
- V9 facts: 53/53 rows key+legal match the measured replay lines
  (key_lo:key_hi and legal inside every gate transcript pass).
- V10 lane log: 16 LANE30565_START generations, 437 SKIP lines,
  LANE30565_DONE present — all equal to the README's operational
  history claims.

## Method notes (verifier iterations, honest record)

1. First verifier run compared the A/B side-marker field inside the
   third pair identity check (53 spurious "not node-identical"
   fails). The published third line is
   `r{row},{cap},{A|B},third,...`; the side marker must be excluded
   exactly like wall_s. Fixed; clean re-run.
2. First verifier run assumed the third pair runs at the GATE
   resolving cap. Actually the third runs its own 15M pass first and
   only escalates to 30M when its own 15M pass is INDET
   (runlimit:cap), so 5 rows whose gate resolved at 15M still have
   third_cap=30000000 in the CSV, and rows whose third 15M is INDET
   have NO B-side 15M line at all (the driver only runs B once A
   resolves). Both are protocol-consistent; the verifier was fixed to
   derive the third resolving cap from the transcripts themselves.
   The 17-row escalation list this produces matches the README
   exactly.
3. open_url-based fetching truncates large text at ~32KB (found on
   raw-gate-passes parts); the GitHub connector get_file_contents
   path delivers full content and was used for all blobs. The
   truncation was caught by the sha256 pin check, not by eye.

The 220th kit's 47 WIN / 6 LOSS / 0 INDET closeout record and the
class-30565 secured status (30th row+key-secured class per the
coverage census) are now machine-verified end-to-end from published
blobs by a second session. Verdicts NOT consumed; 11x11 UNKNOWN.
