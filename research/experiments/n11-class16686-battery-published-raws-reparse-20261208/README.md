# n11 class-16686 battery (217th host kit) independent re-parse verification from published raw transcripts

Experiment date: 2026-12-08 (~01:2xZ UTC, long-term-lane session).
Point-in-time verification record; **no host ordinal** (same convention
as the class-14295 published-raws re-parse, commit `c136eb20`).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## What was verified

The 217th host kit (`research/experiments/n11-class16686-segment-1946-2000-battery-two-hundred-seventeenth-host/`,
published 2026-12-08 00:28-00:29Z, commits `4a0f1541`/`b009080b`/`3304b1c6`)
claims: 55/55 rows measured (queue rows 1946-2000), 4 WIN / 51 LOSS /
0 INDET at 15M/30M, two-implementation agreement 55/55, BAD=0, and
dup cross-check anchors r1980=r870 (gate 2 @2,790,916, third 2
@3,151,299) and r1998=r845 (gate 1 @2,933,699, third 1 @3,309,259).

This experiment re-derives every per-row verdict **from the kit's
published raw transcripts only**, with a verifier written from
scratch for this purpose (`reparse_217kit.py`; it does not import or
re-run the kit's own assemble/consolidate/verify scripts), and
cross-checks the re-derivation against the kit's published results
CSV and verify report.

## Method

1. Fetch the kit's `MANIFEST-sha256`, `README.md`, `queue.txt` and
   all 7 `output/` files from main at `349c9430` (repo blob shas of
   the fetched files: MANIFEST `d277454b...`, README/queue/log/raws
   `f6aa4f7f...`). Re-compute sha256 of every fetched file and
   compare against the kit's own MANIFEST pins.
2. Re-assemble `raw-gate-passes.txt` from its two published parts
   (byte split, not line-aligned; direct concatenation) and parse all
   gate passes independently.
3. Per row: exactly one resolving cap with a 4-pass set; all 4 passes
   node-exact on every replay field except `wall_s`; lower-cap pass
   sets (escalation ladders) must be INDET (result=0).
4. Parse `raw-third.txt` independently: exactly one A/B pair at the
   resolving third cap, node-identical on all fields except
   `wall_s`; lower-cap third records must be single-side INDET
   (`runlimit:cap`); third result must agree with the gate result.
5. Re-derive the k18 calibration records (gate 2 passes
   `88,0,15000000,2,2794769` node-exact; third prefix
   `third,k18cal,5,88,88,2,3206199,1825665`).
6. Cross-check all 55 rows field-by-field against the published
   `results-gate-16686.csv` (key, legal, cap, verdict, nodes,
   third_verdict, third_nodes, third_cap, third_pair=identical).
7. Re-tally WIN/LOSS/INDET and compare with the published
   verify-report claims.

## Result: ALL PASS (rc=0)

- [1] MANIFEST pins: **9/9** fetched files sha256-exact.
- [2] queue: 55 rows, contiguous 1946..2000.
- [3] gate re-parse: **55/55** rows resolved with 4/4 node-exact
  passes (wall_s excluded); BAD=0. Escalation ladder rule held
  (lower caps INDET).
- [4] k18cal: gate 2 passes OK, third prefix OK.
- [5] third re-parse: **55/55** rows A/B node-identical at the
  resolving cap, result agrees with gate; BAD=0.
- [6] results CSV cross-check: **55/55** rows agree with the
  independent re-derivation; BAD=0.
- [7] tally: win=4 loss=51 indef=0; win_rows=[1948, 1949, 1982,
  1998]; all five verify-report claims PASS.
- Dup cross-check anchors re-derived independently: r1980 gate
  result=2 @2,790,916 / third result=2 @3,151,299 and r1998 gate
  result=1 @2,933,699 / third result=1 @3,309,259, matching the
  r870 (class-19749 lane) and r845 (class-16901 lane) pins recorded
  in the kit's verify report.

Full machine output: `reparse-output.txt`. Verifier:
`reparse_217kit.py` (sha256 prefix `6ee42fe4017a1c7b`).

## Scope and honest disclosures

- This is a re-parse of published bytes, not a re-run of the
  searches: it verifies internal consistency, cross-implementation
  agreement and publish-integrity of the record, not the df-pn
  implementations themselves (those are covered by the pinned
  k18cal calibration inside the kit and by prior SHV kits).
- Files were fetched from main at `349c9430` (2026-12-08 00:50:31Z);
  the kit itself was published at `3304b1c6` (00:29:10Z). No
  republishing or modification of the kit was done.
- check.py / build.py were not run in this session (the repo was not
  fully fetched; convention disclosure as in prior kits). No
  knowledge item was created or changed; the session log records
  the operational facts.
