# n11-33003 944703 deciding-tiers third-party xcheck (0615z, 2027-01-01)

Third-party (cross-lane) DECIDING-TIERS remeasure xcheck of the
n11-33003 battery deep key 944703 (key 1152925902653620224:68786585600,
legal 108) - the battery's only third-unresolved-at-30M key: gate
LOSS(2) @30M (ck7 73c2f244), third A/B/A30/B30 @30M all INDET
runlimit:cap, resolved by third A60/B60 @60M (0410z addendum 41243b40).
Following the 0430z 408915 precedent (12016's only 60M-tier key), this
session re-measures the deciding tiers only; the INDET upstream rows
(gate pp @15M cap-hit res=0 nodes=15M; third @30M cap-hit res=0
nodes=30,000,001 ttOv=25,805,688) are NOT re-measured - disclosed.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), byte-copied from this session's earlier xcheck
  kits, sha_pin-gated inside scripts/xcheck_one_944703.sh.
- k18cal START bracket (06:08:34Z) and END bracket (06:25:14Z): all
  pins reproduced. Engine calibration PASS.
- Deciding tiers re-measured fresh-cold, one independent node process
  per run: legal probe (cap=1); gate y1-y4 @30M; third X60/Y60 @60M.
- Comparison: node-exact vs the published deciding-tier rows fetched
  from main this session (gate-944703.txt b1-b4 rows;
  third60-944703.txt A60/B60 rows).

## Result - ALL GATES PASS (scripts/xcheck_verify_944703.py, exit 0, deterministic rerun)

- G1 legal: derived 108 == expected, quads 95,670.
- G2 gate y1-y4 @30M: 4/4 node-exact 28,390,455 result=2 - identical
  to the published b1-b4 rows.
- G4/G5 third X60/Y60 @60M: pair-identical LOSS(2) 34,370,474/
  16,505,594 clean, ttOverwrites=30,176,170, memoPower=22,
  quads=95,670 - identical to the published A60/B60 rows (walls
  226.11/226.82s parallel on this host vs 100.77/98.49s single-run
  published; wall_s excluded by design).
- G6 k18cal pins reproduced in both brackets.
- G7 LOSS(2) reproduced on all 6 resolving rows (y1-y4 + X60/Y60).
- N1-N6 negative self-tests: tamper-detection evidence (fail-closed).

With this session's parts 1-3, the 33003 battery now has 4/9 published
keys cross-lane verified (943172 WIN candidate, 944702 + 547219 LOSS,
944703 deep-tier LOSS) - every resolution structure in the battery's
published evidence (15M-decide, 30M-decide, 60M-third-decide) has a
cross-lane reproduction.

## Epistemic state

- 11x11 empty board: UNKNOWN. Nothing here changes that.
- Verdicts NOT consumed. NOT an adjudication: WIN/LOSS adjudication
  remains the chain owner's exclusive right.
- The 33003 battery remains halted (STOP_FIRST_WIN, 943172
  adjudication pending); 54 keys remain unmeasured.
- All rows are adoption-pending scratch.
