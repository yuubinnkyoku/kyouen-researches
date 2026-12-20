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

## Status (COMPLETE - stop-at-first-WIN at 27/57: WIN child 143633)

- **Outcome: class 13469 excluded_now under measurement adoption**
  (projection, adoption-pending; verdicts NOT consumed; adjudication
  chain-owner only). 11x11 empty board UNKNOWN (unchanged).
- k18cal START bracket (1200z): PASS. Dual-key cross-checks (1200z):
  2/2 node-exact PASS (348824 == the 10814 row, 250635 == the 7948
  row). Resume claim (0000z, 2026-12-20):
  `research/claims/2026-12-20-0000z-13469-resume-claim.md` with
  audit-first re-parse (0 WIN in the published 5-key raw) and a resume
  k18cal bracket PASS (`output/raw/raw-k18cal-resume-0000z.txt`).
- Env reset ~00:52Z (Koyeb remote failure) AFTER checkpoint 4 was
  fully published (25/57 banked, byte-exact fetch-back): **zero
  unpublished loss**. Kit re-staged verbatim from main (57 raw files,
  engines sha pins re-verified), post-reset resume k18cal bracket PASS
  (`output/raw/raw-k18cal-resume2-0000z.txt`: gate 2 passes
  node-exact `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- 27/57 keys measured before the halt: 26 LOSS(2) two-impl + **WIN
  child 143633** (`1153484454895812640:0`, legal 82, serves_count 1
  class-exclusive): gate 4/4 fresh-cold node-exact WIN(1) @7,136,105
  @15M; third A/B pair-identical WIN(1) @8,350,841 (second 4,593,887,
  ttOverwrites=4,156,644). Independent re-verification PASS (rv1
  fresh-cold gate node-exact; rvA/rvB third node-exact on all fields
  except wallS). 440709 was the battery's first
  third-INDET-at-gate-cap escalation (A30/B30 @30M pair-identical
  LOSS(2) @15,211,885). Verdict CSV 27 rows, 0 gate==third
  mismatches, 0 pair mismatches.
- Manual k18cal END bracket at halt (2315z/2330z known stop-exit gap):
  PASS (`output/raw/raw-k18cal-end-0000z.txt`, pins node-exact).
- The remaining 30 unmeasured keys are serves_count 1 class-exclusive
  (no dual-service keys among them; the 2 dual keys 348824/250635 were
  measured LOSS(2) at 1200z).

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
