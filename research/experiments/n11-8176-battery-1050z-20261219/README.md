# n11 class-8176 battery (1050z, 2026-12-19): COMPLETE - direct df-pn
measurement of all 57 unknown cost children of class 8176 (viable_rank 37
under ifadopted_r6/r6w): ALL 57 LOSS(2) two-impl, NO WIN child - class
8176 becomes a free-closure candidate under measurement adoption (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "8176 excluded_now" would be a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 8176: viable_rank 37 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-8176 rows of
`next-bracket-children-r6-u57.csv` (priorities 15..2587), **all
serves_count 1** (class-exclusive; no dual-service keys, no 1500z
winchild key). Machine cross-checked at staging: staged
`input/keys-8176.txt` matches the 57 CSV rows exactly in priority
order; 0 key-level overlap against every other u57 row (the 57 keys
serve only 8176, so no in-flight battery can touch them); 0 duplicate
keys within the class. Mean legal 96.9 (min 80, max 104).

Claim pushed before the battery:
`research/claims/2026-12-19-1050z-8176-battery-claim.md` (commit
ac0b3039).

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
  from the published 1030z 7397 kit (11abdce162) lineage, sha-verified
  in-session before any measurement (byte-exact).

## Status (COMPLETE - 57/57 measured, all LOSS(2) two-impl, no WIN child)

- k18cal brackets: START and END both PASS (gate 2 passes node-exact
  `88,0,15000000,2,2794769` each; third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792 each).
  The END bracket was run manually after the final slice (known
  2315z/2330z stop-exit gap; the last slice was host-timeout-killed
  right after the final key's third B, before the END block).
- 57/57 keys measured, ALL LOSS(2) two-impl (verdict CSV 57 rows,
  0 gate==third verdict mismatches, 0 pair mismatches, 0 legal
  mismatches). Every key resolved @15M cap - no INDET, no 30M
  escalations. Gate-node range 1,705,994 .. 8,399,842 (mean ~3.89M);
  third-node range 1,928,957 .. 9,628,356; third A/B pair-identical on
  every key (clean).
- **Outcome (projection, adoption-pending): NO WIN cost child exists in
  the class-8176 worklist. Under measurement adoption, class 8176
  becomes a free-closure candidate under ifadopted_r6 (all 57 children
  LOSS), NOT excluded_now.** This is the first all-LOSS battery of the
  u57 band (every prior u57 battery found a WIN child within 1-13
  keys). Adjudication is the chain owner's only.
- Three host-timeout slice kills mid-key (237387 between gate pp4 and
  third A; 258196 between third A and B; 295040 between gate pp3 and
  pp4) and one Koyeb remote failure between slices: no malformed raw
  lines (verified after each), resume re-used the completed passes via
  the skip check (disclosed; resume-safe design worked as intended).
- Checkpoints 1 (13/57), 2 (22/57), 3 (41/57) published during the
  run (every-checkpoint publication discipline).

## Files

- `scripts/measure_8176.sh` - driver (7397-lineage template, class id
  replaced + header updated; K8176 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-8176.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-8176.csv` - verdict CSV (57 rows, final).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_8176.sh [budget_seconds]
```
