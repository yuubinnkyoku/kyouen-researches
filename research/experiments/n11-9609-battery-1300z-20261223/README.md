successfully downloaded text file (SHA: 8d009ed0b132b2296c22ed5ec20ffae096642d7c)# n11 class-9609 battery (1300z, 2026-12-23): u62-band queue item viable_rank
158 = 9609@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — STAKED

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u62 band (0900z bandscan kit, band-scan-u62), queue in published
viable_rank order. Ranks 139-157 are all claimed or closed at the
14:5xZ re-check: 139 = 3984 closed; 140 = 4508 (2115z); 141 = 4933
(2350z); 142 = 6126 (0907z); 143 = 6536 (0100z); 144 = 6538
(0247z/1045z); 145 = 6653 closed (1050z); 146 = 7118 (0900z);
147 = 7626 (0510z); 148 = 7710 (1041z); 149 = 7869 (1117z lineage,
now the 1400z host); 150 = 8910 CLOSED (1219z); 151 = 9244 CLOSED
(1219z); 152 = 9303 (1243z); 153 = 9355 (1259z); 154 = 9463 CLOSED
(1330z); 155 = 9492 CLOSED (1300z, STOP_AT_WIN terminal 4/62, WIN
child 199163, closure f57bd59aee); 156 = 9496 (1423z); 157 = 9498
(1400z stake, 87c7cf5cab). **This kit is the from-scratch class-9609
battery (viable_rank 158, groups_served 3), the twelfth u62-band
queue item** (claim 2026-12-23-1300z-9609-battery-claim.md).

Session-context disclosure (1300z): this session earlier yielded
7869 to the 1400z host (yield log 3871657f85), closed the 9492
battery (closure f57bd59aee), prepared a 9498 stake and detected
the 1400z host's 9498 stake (87c7cf5cab) at the pre-push tip
re-check -> **yielded 9498 with 0 files published and no runner
launched** (nothing to retract), and stakes this next unclaimed
queue item. Pre-stake re-checks (14:5xZ): search_code 0 matches for
n11-9609 and for 9609-battery anywhere; no 9609 claim or experiment
directory existed.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_r6 = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched
  full, 12,083 data lines); the extraction filter re-reproduces
  keys-9492.txt byte-exact against the same CSV on this host ->
  **keys-9609.txt is the 26th consecutive extraction**. legal mean
  107.129 (min 90, max 113), 0 dup s5_index, 0 dup key, 0 winchild
  keys. sha256 56720a70ca1d0af34752077b64b6c061dffe8e8826ae4222e66
  acbcf25318758 (pinned in MANIFEST-sha256).
- **Serves-classes closure: {9609, 3502, 12359, 6653}** (6653 is
  closed at 62/62, 1050z); 3 dual-service keys: 329359 (12359),
  230021 (6653), 121641 (3502).

## Registry cross-check (pre-measurement)

- Post-state rebuilt on this host from the published 12 chain
  files (base + addendum 1450z/1500z/add3/add4/add5/add6/add7/add8 +
  costchild-verdict 16246/8910/9244) = 2,248 pair-unique rows /
  2,198 unique kids / 103 WIN rows, 0 verdict conflicts (same
  post-state as the 9492 stake re-check).
- Intersection with the 62 keys: **1 pre-measured key: 230021**
  (dual-service 9609+6653; LOSS(2) @15M, gate 5,443,630 / third
  6,377,008, from the closed n11-6653-battery-0310z-20261223 kit,
  addendum-8 row, row_raw match), **0 WIN rows** -> **9609 is not
  citation-closable**; a from-scratch battery is required.
- 230021 is re-measured by this battery as a cross-host
  reproduction (deterministic engines; the registry row remains
  the 6653 lineage's). **61 first cold-starts + 1 cross-host
  re-measurement.**
- In-flight sweep of partner kits was time-boxed out at stake
  time; the per-key pre-push done-marker re-fetch before every
  publish prevents any clobber.

## Kit provenance

- Scripts sed 9492 -> 9609 from the published 9492 kit (6 files,
  inverse roundtrip byte-exact 6/6, 0 natural 9492 tokens); engine
  pins unchanged (jsreplay.js 845856175d3c..., third_impl.js
  08ea958ff59c...). audit_9609.py is the fixed-audit lineage 7th
  (6126 -> 6538 -> 7710 -> 7869 -> 9492 -> 9498(yielded, not
  published) -> 9609).
- k18cal START PASS 14:54:40Z on this host: gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 ttHits 1,825,665
  ttOverwrites=66,792, clean, quads=95,670, memoPower=22 - all pins
  match (raws shipped in output/raw/).
- Fixed audit on the done set at stake time: **0 done keys,
  trivially 0/0**.
- Runner: parallel_slice_9609.sh, maxpar 2 (host has 2 cores),
  STOP_AT_WIN, no done-marker skips. Per-key raws publish as keys
  complete; pre-push per-key done-marker re-fetch before every
  publish.

## Epistemic state (repeated)

- **11x11 empty board UNKNOWN** (unchanged). **Verdicts are NOT
  consumed.** All rows are adoption-pending scratch.

Kit root: research/experiments/n11-9609-battery-1300z-20261223/
(MANIFEST-sha256 pins the stake-time state; per-key raws and closure
additions are output-side, disclosed per the lane convention).

## Closure (0750z) - CLOSED

- Complete 62/62 sweep, 0 WIN children; all 62 costchild verdicts
  LOSS(2) adoption-pending @15M. costchild-verdict-9609.csv 62
  rows 0 mismatches; merged raws 248 gate / 124 third rows;
  fixed audit 62/62 PASS 0 FAIL; k18cal START (14:54:40Z stake +
  08:26:48Z / 09:05:39Z resumes) and END (09:34:09Z) all pins
  matched.
- 11x11 empty board UNKNOWN; verdicts NOT consumed.
