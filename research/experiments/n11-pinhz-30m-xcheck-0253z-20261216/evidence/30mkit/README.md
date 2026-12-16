# n11 pin-horizon 30M-side batch kit (0132z session, 2026-12-16)

Third-party session to the 2345z pin-horizon forward-side series
(batches 10-34). While the 2345z continuation session measured
batch 34 (claim d9f110ea, 6 x 15M far rows), this session
independently re-derived the open obligation set from primary
sources, cross-checked the batch-34 claim, claimed the entire
remaining 30M side (claim-before-measure,
research/log/2026-12-16-n11-pinhorizon-30m-side-claim-0132z.md,
commit 696fdf1d061d27d7ae5a183f9944a60c18b318b9, published 01:38:44Z (commit timestamp),
strictly before the first measurement invocation), and measured
all 8 far rows / 7 duplicate-key groups at partner cap 30M.

## Result

All 8 rows measured. Every row: gate 4/4 fresh-cold node-exact
passes, node-exact agreement with its partner's completed-lane
ledger (GATE_PARTNER_MATCH), third A/B pair node-identical and
fields 3-8,10- node-exact against the partner witness
(THIRD_PARTNER_MATCH). PINHZ30M_CONFLICT count: 0. The 7 groups
(including the exactly-3-member group of r1654/r41097/r57155) are
fully closed on the far side.

| row | partner | key | legal | gate (f4-8) | third nodes |
|-----|---------|-----|-------|-------------|-------------|
| r41097 | r1654 | 1162210178838560768:16384 | 90 | 90,0,30000000,2,16292851 | 19555785 |
| r57155 | r1654 | 1162210178838560768:16384 | 90 | 90,0,30000000,2,16292851 | 19555785 |
| r48689 | r824 | 1152922058657628160:288 | 88 | 88,0,30000000,1,16470187 | 19541644 |
| r57244 | r992 | 1152921504609079296:8 | 83 | 83,0,30000000,1,16698884 | 19900010 |
| r31481 | r2067 | 1152921504673955840:66592 | 89 | 89,0,30000000,2,17754847 | 20636567 |
| r37333 | r732 | 1152921505160495108:32768 | 83 | 83,0,30000000,1,20070635 | 23783743 |
| r44392 | r2025 | 1152921504875810816:16 | 95 | 95,0,30000000,1,22643388 | 26893379 |
| r59388 | r1008 | 1170935903116464128:8 | 90 | 90,0,30000000,1,24702947 | 29417344 |

## Selection basis (independent re-derivation, X5 protocol)

scripts/x5_rederive_postb33.py re-derives the post-batch-33 open
set from primary sources only (pinned probe worklist sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
whole-mount marker walk with the batch-34 bank excluded because
batch 34 was measuring at walk time, partner raws re-read from
lane dirs, lane-certified thirds only). X5POSTB33_OK checks=51
BAD=0, two runs byte-identical (output/x5-run1.log,
output/x5-run2.log). Key checks:

- walk: 3,274 standard r<N>.done + 3 r6687-variant .done files +
  3,129 third + 13 esc (the b34 claim's "3,277 done" counts the
  same marker set with the 3 variants included; disclosed).
- open groups post-b33: 26 / 30 far rows; qualifying 16 groups /
  17 far rows (15M: 9g/9r, 30M: 7g/8r); exclusions 10 (8 cross-cap,
  r634 gate-only, r2026 INDEF-third) -- unchanged from the 0135z
  X5-lite snapshot minus batch 33's six closed groups.
- batch-34 claim cross-check PASS: top-6 cheapest 15M rows ==
  the b34 selection with exact node counts; all six partner
  ledgers verbatim; all six far classes UNSTAGED.
- cost ordering: every 30M row more expensive than every 15M row
  (min 16,292,851 > max 12,486,325).
- post-b34 open set: 3 x 15M rows (r11371 partner r2234 @11,920,289,
  r37658 partner r1047 @12,465,228, r17382 partner r1511
  @12,486,325) -- left unclaimed for the sibling series -- plus the
  8 x 30M rows claimed and measured here.

## Execution shape (disclosed)

Single session, one PINHZ30M_START banner (2026-12-16 01:39:56Z),
PINHZ30M_DONE (8 rows) at 02:21:43Z, final all-SKIP re-run DONE at
02:21:52Z rc=0. Sequential foreground invocations capped at ~300s
by the execution environment; the driver is resume-safe (completed
rows/passes/sides skipped, completed gate passes re-aggregated).
Kills landed mid gate of r57155/r48689/r57244/r31481/r37333, mid
third of r44392 and r59388; one disclosed DEADLINE_STOP for r59388
(02:15:10Z, invocation deadline expired before the row started).
START/GATE/SKIP line counts per row are enforced by the verifier
(S6). Bank original: the append-only measure.log and raws under
_n11-pinhorizon-30m-side-0132z-20261216-bank on the knowledge
mount; kit raws are byte-copies (cmp-verified at staging).

## Protocol

Gate: 4 independent fresh-cold host_bin passes @30M node-exact on
replay fields 4-8. Third: pinned third_impl.js A/B pair @30M
node-identical on fields 1-8,10- (wallS excluded). Caps match the
partners' caps (30M/30M). Fleet pins (verified against the 230th
lane copies): host_bin sha256
36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
third_impl.js sha256
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
Empty/short/corrupt output is a HARD ERROR (1215z lesson). Keys are
compared as strings only (1731z awk-precision erratum 83cf1608).

## Verification

scripts/verify_30m.py <kit-dir> is self-contained (no lane mount,
no network): re-derives every claim from the kit's own files.
PINHZ30M_OK checks=609 BAD=0, two runs byte-identical.

## Epistemic state

Verdicts are NOT consumed; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
values are per-row df-pn gate results, not board verdicts. The
standard 11x11 empty board remains UNKNOWN. check.py/build.py not
run (no repo checkout; lane convention, disclosed).
