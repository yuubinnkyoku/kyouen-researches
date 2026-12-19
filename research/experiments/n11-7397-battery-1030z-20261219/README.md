# n11 class-7397 battery (1030z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 7397 - viable_rank 36 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 5231
(1000z, in flight) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "7397 excluded_now" would be a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 7397: viable_rank 36 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-7397 rows of
`next-bracket-children-r6-u57.csv` (priorities 886..2783), **all
serves_count 1** (class-exclusive; no dual-service keys, no 1500z
winchild key). Machine cross-checked at staging: staged
`input/keys-7397.txt` matches the 57 CSV rows exactly in priority
order; 0 key-level overlap against every other u57 row (the 57 keys
serve only 7397, so no in-flight battery can touch them); 0 duplicate
keys within the class. Mean legal 98.3 (min 84, max 106).

Claim pushed before the battery:
`research/claims/2026-12-19-1030z-7397-battery-claim.md` (commit
1d046e7b).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  START bracket: PASS (both pins byte-exact). END bracket: run
  manually at halt (known 2315z/2330z stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at the
  gate's resolving cap -> A30/B30 escalation @30M (mechanized).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...), staged
  from the published 0900z 34545 kit (5d79b6a4) lineage, sha-verified
  in-session before any measurement (byte-exact).

## Status (IN PROGRESS - checkpoint 2: 11/57 banked, all LOSS(2) two-impl)

- k18cal START bracket: PASS (gate 2 passes node-exact
  `88,0,15000000,2,2794769`; third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- 11/57 keys measured, all LOSS(2) two-impl (verdict CSV 11 rows,
  0 gate==third mismatches, 0 pair mismatches; all resolved @15M cap,
  no INDET escalations so far). Node counts (gate @15M): 265110
  3,944,428 / 265123 2,420,574 / 265092 2,265,955 / 265093 7,245,379 /
  265097 4,276,007 / 221610 2,537,911 / 265129 3,586,465 / 225331
  3,627,554 / 230628 4,817,756 / 235892 2,948,291 / 240864 4,253,135.
  Third A/B pair-identical on every key (clean, ttOverwrites up to
  4,223,741 on 265093).
- One slice was killed by the host timeout mid-key 265097 (between gate
  pp4 and third A): no malformed raw lines (verified), gate rows
  complete, resume re-used them via the skip check (disclosed;
  resume-safe design worked as intended).
- Next key in flight: 245731. Battery continues in foreground slices
  (resume-safe: per-key done markers + append-only raw transcripts;
  every-checkpoint publication).

## Files

- `scripts/measure_7397.sh` - driver (34545-lineage template, class id
  replaced + header updated; K7397 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-7397.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-7397.csv` - verdict CSV (11 rows).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_7397.sh [budget_seconds]
```
