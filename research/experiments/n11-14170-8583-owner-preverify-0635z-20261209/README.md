# n11 14170+8583 owner in-flight preverify (06:35Z snapshot): 71/71 PASS, PREVERIFY_BAD=0

Session: 2026-12-09 ~06:05Z long-term-lane session, owner of both
lanes per reclaim claim e4795f65 (claim pushed BEFORE relaunch
06:02-06:03Z, commit lineage f7e87ad9/e4795f65). This is the owner
preverify of the reclaimed lanes: a from-scratch re-derivation of
EVERY closed row on both lane mounts from primary raws, plus full
file-hash manifests and lane-log snapshots. Read-only with respect
to the lane mounts; the drivers keep running (deadline 08:45Z).

## Result (2 runs byte-identical)

- **PREVERIFY_OK=71, PREVERIFY_BAD=0** (V0/V1/V2/V3 per lane + 61
  row re-derivations; output/preverify-output{,-run2}.txt).
- **14170: 33 closed rows PASS=33 FAIL=0** - verdicts 6 WIN(1) /
  25 LOSS(2) two-impl + 2 "gate-decided, third-INDET" rows
  (r5919 gate WIN(1) @24,981,947 @30M + r5931 gate WIN(1)
  @26,656,768 @30M; both third-INDET @30M, both externally
  resolved by the third-60M batteries, 237th kit 59b7128c /
  239th kit 69f265d7; lane raws correctly keep the 30M INDET
  state and this preverify re-derives that state as consistent).
- **8583: 28 closed rows PASS=28 FAIL=0** - verdicts 2 WIN(1) /
  26 LOSS(2), all two-impl. Includes r6403 WIN(1) two-impl @15M
  (gate 4/4 node-exact @12,057,128 + third pair node-identical
  @14,009,283, closed 06:07-06:1xZ under this session's
  ownership) - the first WIN(1) in the r6376+ stretch.
- Per-row checks re-derived from raws: gate 4/4 node-exact on
  replay fields (legal/is_or/budget/result/nodes/key_lo/key_hi,
  wall_s excluded) matching .done; escalation rows additionally
  re-derive the 15M 4/4 INDET passes; third A/B node-identical on
  fields 0-7+9+ matching .third.done; two-impl agreement gate ==
  third; escalated rows' third.A.15000000 runlimit @15,000,001;
  keys/legal match the pinned worklist.
- V0 pins 4/4 on both mounts (host_bin 36542394eb3f7ab0,
  third_impl 08ea958ff59c3234, probe-worklist 202992f5434aeeaa,
  k18.input 40a6aa78aa4eb769); V1 queue-vs-worklist 58+58 rows;
  V2 intra-segment dup scan 0 (14170 has 7 known backward
  cross-lane dup keys incl. the r5929=r1278 / r5947=r597 /
  r5954=r649 pin obligations - not re-measured here, they are
  worklist facts from the lane README); V3 k18cal gate 2-pass
  node-exact @2,794,769 + third @3,206,199 (fleet k18 identity).

## In-flight at snapshot (disclosed, not verdicts)

- 14170: r5945 (15M gate 4/4 INDET -> 30M escalation in progress
  at 06:07:29; third not started).
- 8583: r6404 (gate in progress; r6403 closed moments before the
  snapshot - its raws are included and PASS).

## Coverage vs prior publications

- The 03:10Z owner audit f23b70bc covered 14170 through r5940
  (29 PASS) and 8583 through r6396-gate (20 PASS). This preverify
  adds: 14170 r5941-r5944 (4 rows, all LOSS(2) two-impl,
  disclosed in the reclaim claim e4795f65) and re-verifies all
  33; 8583 r6396-third-r6402 (7 rows, all LOSS(2) two-impl,
  disclosed in the reclaim claim) + r6403 (new WIN(1) two-impl)
  and re-verifies all 28.
- Full sha256 manifests: output/hashes-14170-manifest.txt (501
  files), output/hashes-8583-manifest.txt (348 files); lane-log
  snapshots at 06:35Z included.

## Checker honest disclosure

The first draft had a systematic FAIL (61 rows) caused by a
checker-side index bug in the third-row field extraction (legal
compared against the `second` field). Diagnosed against the two
rows that passed (r5919/r5931, whose third-INDET branch bypassed
the buggy code), fixed, re-run: 71/71. Lane-side defects: zero.

## Epistemic status

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third moves {100,108}, S2, and every closure class (incl. 14170
and 8583) remain UNKNOWN at all times. Verdicts are NOT consumed;
all rows remain adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner only. Nodes/wall_s are df-pn
bookkeeping, not game outcomes or distances.

(check.py/build.py not run; no repo checkout; computer unreachable.)
