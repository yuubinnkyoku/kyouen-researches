# n11 class-34217 battery (0040z, 2026-12-20): direct df-pn measurement of
the 56 unknown cost children of class 34217 - viable_rank 22 under
ifadopted_r6/r6w, groups_served 1, the stalled 0515z claim-only item
restarted from scratch (no published raw existed) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "34217 excluded_now" would be a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 34217: viable_rank 22 under ifadopted_r6/r6w, unknown_now 56,
groups_served 1. The 0515z claim
(`research/claims/2026-12-19-0515z-34217-battery-claim.md`) stalled
claim-only: no raw, no kit, no measurement was ever published (search_code
0 hits). This 0040z session restarted the battery from scratch under the
same claim semantics; resume claim pushed before the battery:
`research/claims/2026-12-20-0040z-34217-resume-claim.md` (commit
2a7283ac).

Keys: the 56 class-34217 rows of
`n11-next-bracket-r6-worklist-1700z-20261218/output/next-bracket-children-r6-u56.csv`
(sha256 a32ab854c826..., re-fetched and sha-verified in-session before
extraction), **all 56 serves_count 1** (no dual-service keys), worklist
priorities 17..1014, legal mean 96.1 (min 84, max 104). 0 duplicate keys
(machine-checked at staging).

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
  from the published 13469 kit (1200z, 2026-12-19) lineage, sha-verified
  in-session before any measurement (byte-exact: 845856175d3c793a...,
  08ea958ff59c3234... confirmed by sha256sum).

## Status (COMPLETE - 0900z takeover closure: 56/56 measured, ALL 56 LOSS(2) two-impl, 0 WIN)

- k18cal START bracket (0040z): PASS (gate 2 passes node-exact
  `88,0,15000000,2,2794769`; third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- Env reset ~01:44Z (Kyb remote failure) AFTER checkpoint 1 was fully
  published (12/56 banked, 38/38 byte-exact fetch-back): 8 unpublished
  keys lost locally, kit re-staged from main (30 raw files,
  engine sha pins re-verified 8458.../08ea...), post-reset resume k18cal
  bracket PASS (`output/raw/raw-k18cal-resume-0040z.txt`: gate 2 passes
  node-exact `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792). The 8
  lost keys were re-measured deterministically with identical results
  (fresh-cold reproducibility cross-check, disclosed).
- 0040z session banked 31/56 at checkpoint 3 (02:37:06Z) and stalled;
  the 0900z long-lane session took the battery over (claim
  `research/claims/2026-12-20-0900z-34217-resume-claim.md`, audit-first
  re-parse of the published raw state: 31 verdict rows all LOSS(2)
  two-impl, 124 gate replay rows all result=2 with node counts matching
  the verdict CSV, 64 third rows, 1 disclosed third-INDET-at-gate-cap
  escalation 957806 A30/B30 @30M pair-identical LOSS(2), 0 legal
  mismatches, 0 WIN).
- 0900z resume k18cal bracket (fresh environment, post-reset
  convention): PASS (`output/raw/raw-k18cal-resume-0900z.txt`: gate
  rp1/rp2 node-exact `88,0,15000000,2,2794769`, third2
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- 0900z measured the remaining 25 keys (checkpoints 1-3 published at
  37/43/48 banked; all fetch-back byte-exact). Final state: **56/56
  keys measured, ALL 56 LOSS(2) two-impl** (gate 4/4 fresh-cold
  node-exact @15M + third A/B pair-identical LOSS(2); the single
  third-INDET-at-gate-cap escalation 957806 resolved A30/B30 @30M
  pair-identical LOSS(2) @15,705,440). 0 WIN, 0 unresolved INDET,
  0 legal mismatches, 0 gate==third verdict mismatches, 0 pair
  mismatches. Gate node range 1,856,201 (491938) .. 13,305,256
  (957806); third node range 2,104,701 (491938) .. 15,705,440
  (957806). Total gate nodes 266,621,081.
- k18cal END bracket (0900z): PASS (gate 2 passes node-exact
  `88,0,15000000,2,2794769`; third node-exact
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- Verdict CSV: 56 rows (`output/costchild-verdict-34217.csv`), builder
  deterministic (md5 0e2355aa two runs identical).
- **Projection (adjudication-pending, chain-owner only)**: 0 WIN
  children -> class 34217 becomes a free-closure candidate under
  ifadopted_r6 once the measurement rows are adopted. NOT a class-level
  closure by itself; verdicts are NOT consumed by this kit.

## Files

- `scripts/measure_34217.sh` - driver (13469-lineage template, class id
  + NKEYS 57->56 + keys filename + header replaced; K34217 markers).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict.py` - verdict CSV builder (13469 builder with
  class id/filenames replaced).
- `input/keys-34217.txt` - the 56 keys in worklist priority order.
- `input/k18.csv` - driver-written calibration input.
- `output/costchild-verdict-34217.csv` - verdict CSV (31 rows,
  checkpoint 3).
- `output/raw/` - append-only raw transcripts (k18cal START, gate
  passes, third runs, legal probes, per-key done markers).

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_34217.sh [budget_seconds]
```
