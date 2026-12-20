# n11 class-12549 battery (0100z, 2026-12-20): direct df-pn
measurement of the 57 unknown cost children of class 12549 -
viable_rank 26 under ifadopted_r6/r6w, the lowest viable_rank class
of the r6 fail-closed queue with an unclosed claim and no published
raw (long-lane restart from scratch)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "12549 excluded_now" is a PROJECTION conditional on measurement
  adoption (WIN child found), not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 12549: viable_rank 26, unknown_now 57, u57 band. The 0715z
session (2026-12-19) claimed this battery
(`research/claims/2026-12-19-0715z-12549-battery-claim.md`) but
stalled with no published raw (claim-only). The 0100z session
(2026-12-20) restarted it from scratch under
`research/claims/2026-12-20-0100z-12549-battery-claim.md` and banked
9/57 keys before ending mid-battery. The 0300z session staked a
resume (`research/claims/2026-12-20-0300z-12549-resume-claim.md`)
but published nothing (claim-only). The 0730z session took over the
resume (`research/claims/2026-12-20-0730z-12549-resume-claim.md`)
and ran the battery to its stop-at-first-WIN halt.

Keys: the 57 class-12549 rows of the published u57 worklist
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`,
`output/next-bracket-children-r6-u57.csv`; worklist priorities
37..2778). **All 57 keys are serves_count 1** (class-exclusive; no
dual-service keys, no 1500z winchild key; 0 duplicate keys within
the class, machine-checked at staging). Mean legal 97.5 (min 84,
max 105).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  END bracket run manually at a stop-at-first-WIN halt (known
  2315z/2330z stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at
  the gate's resolving cap -> A30/B30 escalation @30M (mechanized
  in-driver).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c793a..., third_impl.js 08ea958ff59c3234...),
  staged from the published 13469 kit (byte-exact, sha-verified
  in-session before any measurement).
- Resume-safe: per-key done markers, append-only raw transcripts,
  foreground slices with a wall budget; checkpoint commits pushed
  every few keys. Partial completion is publishable as-is.

## Status (HALTED at first WIN - 0730z 2026-12-20: 33/57 measured, 1 WIN, 32 LOSS)

- **HALT: WIN child 414415** (key 1188950310215745536:8193, legal
  88, serves_count 1 - class-exclusive, no dual-key propagation).
  gate 4/4 INDET @15M (node-exact 15,000,000 nodes each) -> 30M
  battery b1-b4 all WIN(1) node-exact @16,274,939; third A/B pair
  at the 30M resolving cap WIN(1) node-identical @19,193,240.
- Verdict CSV 33 rows: 32 LOSS(2) two-impl @15M + 414415 WIN(1)
  two-impl @30M; 0 gate==third verdict mismatches, 0 pair
  mismatches, 0 unresolved INDET. 0100z banked 9 keys (all LOSS(2));
  the 0730z takeover resume banked 23 LOSS keys in published
  checkpoints 3-6 and the WIN key 414415 at the halt.
- Outcome (projection, adoption-pending): class 12549 WIN-excluded
  under ifadopted_r6. NOT a class-level closure; WIN/LOSS
  adjudication is the chain owner's only. Verdicts NOT consumed.
  11x11 empty board UNKNOWN (unchanged).
- k18cal brackets (all pins node-exact): START (0100z pp1/pp2 +
  third), 0730z pre-reset re-cal (rp1/rp2 + third2), 0730z
  post-reset re-cal (rp3/rp4 + third3), END at halt (re1/re2 +
  third4).
- Disclosures: (1) `output/raw/stop-first-win.txt` is a manual
  write - the 295s tool-cap kill of the completing slice landed
  between the KEY_DONE tee and the driver's stop check (resfin=1
  verified by isolated re-run and a debug-copy reproduction; driver
  resume-safety gap: done keys are not re-checked for WIN at loop
  top - fix recommended for the next battery driver template). (2)
  427888 has 3 post-halt partial gate rows (pp1-3, all LOSS(2), no
  done marker) from the missed-stop race; inert append-only raws,
  not counted in the verdict CSV. (3) after the ~08:30Z env reset
  the local done markers were re-synthesized from the published
  verdict rows (functional copies, never re-published); the loss
  window was 414415's then-unpublished partial pp1-3 rows only
  (~4 min compute, 0 done keys lost; deterministic re-measurement
  reproduced identical rows).

## Files

- `scripts/measure_12549.sh` - driver (13469-lineage template, class
  id replaced, header rewritten for the 12549 context; K12549
  markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict_12549.py` - verdict CSV builder.
- `input/keys-12549.txt` - the 57 keys in worklist priority order
  (LF line endings; the worklist CSV is CRLF - 28604 lesson).
- `output/costchild-verdict-12549.csv` - verdict CSV (33 rows).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_12549.sh [budget_seconds]
```
