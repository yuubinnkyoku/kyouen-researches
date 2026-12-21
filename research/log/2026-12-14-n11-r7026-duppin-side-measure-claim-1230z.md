# n11 r7026 dup-pin side-measurement claim (1230z session, 2026-12-14)

Session: 2026-12-14 ~12:30Z long-term-lane session (1230z). Claim
published BEFORE any measurement start, per the 0845z claim protocol.

## Scope claimed

1. **r2328==r7026 forward dup pin closure by early side measurement of
   r7026** — the last remaining class-4137 obligation (ARMED in the
   1105z completion kit). r7026 (serving_class 5842, probe worklist
   line 7027: s5_index=153612, key 3459327463775010816:68719476736,
   legal 90) is the unmeasured partner of r2328 (class 4137, measured
   by the 174th lane: gate 1 @3,771,369 nodes 15M 4/4 node-exact,
   third pair 1 @4,391,254 pair-identical @15M). The class-5842 lane
   (rows 7014-7072, 59 rows) is not staged and is many lanes away;
   the pin obligation is discharged early by a single-row side
   measurement at the same caps (r1717 precedent; r5947==r597
   fully-verified upgrade precedent from the dup-group ledger).

Protocol (identical to the lane protocol at the same caps):
- gate: 4 independent fresh-cold passes @15M, node-exact on replay
  fields 4-8, expected exactly `90,0,15000000,1,3771369`.
- third: pinned third_impl.js A/B pair @15M, node-identical on fields
  1-8,10- (wallS excluded), expected result=1 nodes=4,391,254
  pair-identical.
Any deviation (WIN/LOSS conflict or node mismatch) is reported as a
FINDING, never smoothed.

## Pre-start checks (machine-checked this session)

- worklist `probe-worklist.csv` sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (pin match). r7026 line 7027 key/legal identical to the r2328 facts
  line (3459327463775010816:68719476736, legal 90) — dup key confirmed
  from the pinned worklist, both directions.
- bin/host_bin sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  (pin match, both lane mounts), third/third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (pin match).
- No running r7026/class-5842 process (/proc scan); no prior claim on
  main (searched r7026 / 5842 claims; HEAD 25a4632f at claim time).
- CPU budget: 1 concurrent gate/third process, nice -n 19. The
  parallel 1221z session runs lane4725 driver (1) + r2350 third (1);
  combined 3 concurrent <= the ~4 guideline.
- Input derived from the pinned worklist (no class-5842 lane staging
  exists): `r7026.input.csv` =
  `target,0,5,3459327463775010816,68719476736,90,0,0,0,0,0` — format
  identical to the 4137/4725 lane input CSVs (r2328.input.csv
  byte-compared as the format witness: same 11 fields, same key/legal).

## Epistemic state

Standard 11x11 empty board UNKNOWN. r7026/r2328 results are per-row
df-pn gate results for one specific probe position, not board
verdicts; nodes are df-pn ledger counts, not distances; all rows
remain adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). User's computer unreachable
(scheduled task run).
