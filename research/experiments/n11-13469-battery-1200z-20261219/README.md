# n11 class-13469 battery (1200z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 13469 - viable_rank 39 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after
8176 (1050z, in flight) and 12249 (1140z, in flight) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "13469 excluded_now" would be a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 13469: viable_rank 39 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-13469 rows of
`next-bracket-children-r6-u57.csv` (priorities 2..2781), **55 of 57
serves_count 1** (class-exclusive) + **2 dual-service keys
(disclosed)**: priority 2 kid 348824 (`1152921504942456864:0`, legal
82, serves 10814+13469) and priority 3 kid 250635
(`1152921779820298272:0`, legal 82, serves 7948+13469). 0 duplicate
keys within the class; no 1500z winchild key. Mean legal 96.9 (min 82,
max 105).

Claim pushed before the battery:
`research/claims/2026-12-19-1200z-13469-battery-claim.md` (commit
0cbc564b).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  START and END brackets: END run manually at halt (known 2315z/2330z
  stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at the
  gate's resolving cap -> A30/B30 escalation @30M (mechanized).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...), staged
  from the published 1030z 7397 kit (6c49e0dd) lineage, sha-verified
  in-session before any measurement (byte-exact).

## Status (IN PROGRESS - checkpoint 5: 25/57 banked, all LOSS(2) two-impl)

- k18cal START bracket (1200z): PASS (gate 2 passes node-exact
  `88,0,15000000,2,2794769`; third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- **Dual-key cross-checks (1200z): 2/2 node-exact PASS.** 348824
  (`1152921504942456864:0`) reproduces the 10814 battery (0230z kit)
  row (gate 4/4 LOSS(2) @2,918,095; third A/B pair-identical LOSS(2)
  @3,319,858); 250635 (`1152921779820298272:0`) reproduces the 7948
  battery (0215z kit) row (gate 4/4 LOSS(2) @4,631,100; third
  pair-identical LOSS(2) @5,370,169).
- **Resume (0000z, 2026-12-20)**: claim
  `research/claims/2026-12-20-0000z-13469-resume-claim.md`. Audit-first
  re-parse of the published raw before the claim (20 gate rows / 5
  keys, 0 WIN, third pairs identical, verdict CSV match, k18cal START
  pins byte-exact). Resume k18cal bracket PASS in the fresh
  environment (`output/raw/raw-k18cal-resume-0000z.txt`: gate 2
  passes node-exact `88,0,15000000,2,2794769`; third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
  Engines staged verbatim from this kit, sha pins re-verified
  fail-closed.
- 11/57 keys measured, all LOSS(2) two-impl (verdict CSV 11 rows,
  0 gate==third mismatches, 0 pair mismatches). New since checkpoint 1:
  433351 gate 4/4 @4,063,458 / third pair-identical @4,707,177;
  437138 gate 4/4 @4,992,172 / third pair-identical
  @5,858,600;
  440709 gate 4/4 @12,990,280 / third A/B INDET at 15M cap
  -> mechanized A30/B30 escalation @30M pair-identical LOSS(2)
  @15,211,885 (third_cap=30000000, the battery's first
  third-INDET-at-gate-cap escalation); 444113 gate 4/4
  @4,858,387 / third pair-identical
  @5,587,746.
- 8 more keys since checkpoint 2, all LOSS(2) two-impl @15M cap:
  447465 gate 4/4 @8,139,393 / third pair-identical @9,473,703;
  450578 gate 4/4 @2,822,069 / third pair-identical @3,175,750;
  453289 gate 4/4 @5,990,388 / third pair-identical @7,026,639;
  456240 gate 4/4 @2,896,949 / third pair-identical @3,309,306;
  459032 gate 4/4 @2,905,045 / third pair-identical @3,292,132;
  461517 gate 4/4 @3,736,572 / third pair-identical @4,264,151;
  464030 gate 4/4 @5,465,986 / third pair-identical @6,380,295;
  464031 gate 4/4 @4,158,128 / third pair-identical @4,753,302.
- 6 more keys since checkpoint 3, all LOSS(2) two-impl @15M cap:
  464032 gate 4/4 @6,720,949 / third pair-identical @7,822,563;
  464033 gate 4/4 @3,575,681 / third pair-identical @4,121,321;
  464034 gate 4/4 @5,256,618 / third pair-identical @6,042,910;
  464037 gate 4/4 @4,335,355 / third pair-identical @5,052,494;
  464038 gate 4/4 @2,560,853 / third pair-identical @2,893,719;
  464039 gate 4/4 @3,654,076 / third pair-identical @4,249,143.
- 464040 mid-key at slice kill (gate 4/4 + third A published;
  resume-safe, no done marker yet). Next after it: 143633 onward per
  input/keys-13469.txt.
- Battery continues in foreground slices (resume-safe: per-key done
  markers + append-only raw transcripts; every-checkpoint
  publication).

## Files

- `scripts/measure_13469.sh` - driver (7397-lineage template, class id
  replaced + header updated; K13469 markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder.
- `input/keys-13469.txt` - the 57 keys in worklist priority order.
- `input/k18.csv`, `input/gate-*.csv` - driver-written inputs.
- `output/costchild-verdict-13469.csv` - verdict CSV (5 rows).
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_13469.sh [budget_seconds]
```
