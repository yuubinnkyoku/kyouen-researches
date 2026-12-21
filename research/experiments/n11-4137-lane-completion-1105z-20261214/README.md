# class-4137 lane COMPLETION (probe worklist rows 2276-2331, 56/56 measured) — 2026-12-14 1105z

The 174th class-4137 lane (full class: probe worklist rows 2276-2331, 56
rows) reached `LANE4137_DONE (queue complete)` at 2026-12-14 10:39:07Z.
This kit is the completion harvest: the consolidated per-row results, the
full raw-output gather, the completion-flow verification, and a
self-contained kit verifier.

## Lane history (compressed)

- 2026-12-13: nine driver starts (08:05/08:23/08:29/09:17/11:06/12:07/
  12:40/13:08/13:31Z, container wipes between), freeze at 14:28Z
  mid-r2312-third with 36 rows done. Side kits resolved r2280 (0840z),
  r2281 (0900z), r2288+r2289 (1002z watcher), r2292/r2301/r2302/r2312
  (2155z third-host esc). The 2120z kit audited the frozen state.
- 2026-12-14 08:48:40Z: relaunch by the 0845z session (claim bc10a31f;
  pins re-verified, host_bin full pin now verified). r2312's third was
  re-run at the 30M cap and resolved — see cross-confirmation below.
  r2313-r2323 measured 08:50-09:36Z.
- ~09:46Z: container wipe (2nd of the day for that session), driver
  killed mid-r2324 (gate batteries already on disk). Second resume
  claim 65bd833d (09:48:21Z): pins re-verified, driver relaunched
  09:48:40Z; content-validated resume consumed r2324's completed gate
  passes, then r2325-r2331 measured fresh.
- 10:39:07Z: `LANE4137_DONE (queue complete)`. 56 `.done` + 56
  `.third.done`.

## Results (lane protocol: gate 15M 4-pass -> 30M escalation on INDET -> third A/B pair at 15M/30M)

- 56/56 rows measured. Gate-decided: **win=16, loss=32**; gate-indef at
  the 30M protocol cap: **8** (r2281, r2288, r2301, r2302, r2319, r2321,
  r2324, r2325).
- two-implementation rows (gate resolved + third resolved): **44/44
  agree, zero WIN/LOSS conflicts**.
- WIN-form node ratios (third/gate, resolved rows): 1.1504-1.2202
  (r2285 1.1812, r2287 1.1929, r2308 1.1846, r2312 1.1895, ...),
  consistent with the historical band (~1.185, upper 1.21).
- Full per-row table: `output/results-gate-4137.csv` (10 fields/row).

## Pincheck obligations (machine-enforced at completion)

- **r2317 == r350 (class 5830) backward cache-agreement pin:
  CORROBORATED.** Fresh lane battery gate result=1 @9,505,485 nodes,
  third pair result=1 @11,092,888 nodes pair-identical — exactly the
  ledger values (r544end.cache s5verdict gate @9,505,485, cache third
  pair 11,092,888/11,092,888). No WIN/LOSS conflict.
- **r2328 == r7026 forward dup pin: ARMED.** r2328 measured here: gate
  result=1 @3,771,369 (15M 4/4 node-exact), third pair result=1
  @4,391,254 pair-identical. Partner r7026 must reproduce these
  node-exact values at the same caps (r1717 precedent).

## r2312 cross-confirmation (lane re-run vs 2155z side kit, node-exact)

The lane's 12-13 third for r2312 was INDET at 15M when the container
froze; the 2155z kit resolved it on a third host as a 60M pair:
result=1 @16,337,165 nodes. Today's relaunch re-ran the r2312 third at
the lane's 30M cap: **result=1 @16,337,165 nodes, pair-identical** —
the same node count on a different host at a different cap. The row is
now closed inside the lane protocol itself, with the side-kit value
independently reproduced node-for-node.

## Residue accounting (12 indef-marker rows at the lane 30M cap)

Dynamic scan (every row with an indef marker in `.done`/`.third.done`):

| row | lane state | resolution |
|-----|------------|-------------|
| r2280 | gate WIN(1) @25,791,918, third INDET | side-resolved (0840z kit: third 60M pair 1 @30,786,090) |
| r2281 | gate-indef-30m, third INDET | side-resolved (0900z kit: gate 60M 1 @30,929,258, third 1 @36,424,190) |
| r2288 | gate-indef-30m, third INDET | side-resolved (1002z kit: gate 60M 1 @43,554,336, third 1 @51,729,203) |
| r2289 | gate LOSS(2) @26,342,630, third INDET | side-resolved (1002z kit: third 60M pair 2 @31,412,128) |
| r2292 | gate WIN(1) @26,006,514, third INDET | side-resolved (2155z kit: third 60M pair 1 @30,758,630) |
| r2301 | gate-indef-30m, third INDET | side-resolved (2155z kit: gate 60M 2 @51,649,725, third 90M pair 2 @62,108,435) |
| r2302 | gate-indef-30m, third INDET | side-resolved (2155z kit: gate 60M 2 @40,008,003, third pair 2 @48,402,489) |
| r2312 | third re-run resolved | lane-closed (this run) + 2155z node-exact agreement |
| **r2319** | gate-indef-30m, third INDET | **OPEN: 60M gate escalation needed** |
| **r2321** | gate-indef-30m, third INDET | **OPEN: 60M gate escalation needed** |
| **r2324** | gate-indef-30m, third INDET | **OPEN: 60M gate escalation needed** |
| **r2325** | gate-indef-30m, third INDET | **OPEN: 60M gate escalation needed** |
| **r2331** | gate LOSS(2) @26,347,125, third INDET | **OPEN: third-only 60M battery needed** |

Every side-kit resolution sits above the lane's 30M cap (30.8M-62.1M
nodes), consistent with the lane-side INDET forms; the lane raws and
the side-kit values are cross-checked mechanically by the kit verifier
(V8). The five OPEN rows are the class-4137 residue for the chain
owner: r2319/r2321/r2324/r2325 follow the r2281/r2288 full-escalation
precedent (gate 60M 4-pass -> third pair), r2331 follows the r2289
third-only precedent.

## Verification

- `scripts/complete_4137.sh` (adapted from the 7791/20423 completion
  toolchain, staged by the 1230z prestage kit): assembler (56/56, BAD=0)
  -> consolidate -> gather (840 files, 269,591 bytes) -> parse-exact
  verify (PARSE_EXACT_OK 840, every gather body byte-matches the lane
  output dir) -> pincheck (obligations above, dynamic residue scan) ->
  kit staging. Data outputs byte-identical across two full flow runs
  (`output/build.log` is the second run; sha256 of the CSV/verify
  report/gather identical between runs).
- `scripts/verify_completion_4137.py <kit-dir>`: self-contained
  re-derivation from the kit's own files (no lane mount): gather
  parse-exact, per-row 4-pass node-exactness at the final cap plus the
  15M battery whenever the cap is 30M, replay key/legal == facts file,
  third pair identity (wallS-excluded) and clean/runlimit markers,
  two-impl agreement, CSV agreement on all 10 fields, summary tallies,
  r2317/r2328 pincheck values, WIN node-ratio band, side-kit
  cross-references (V8), residue accounting, lane-log DONE marker and
  conflict-marker absence, and MANIFEST-sha256 pins.
  **COMPLETION4137_OK checks=635 BAD=0**, two runs byte-identical
  (`output/verify-run1.txt`, `output/verify-run2.txt`).

## Files

- `input/lane-output-gather-4137.txt` — all 840 lane output files
  verbatim (`==> <name> <size>` + raw bytes, sorted), parse-exact
  verified against the lane dir.
- `input/rows2276-2331-facts.txt`, `input/queue.txt` — the pinned
  worklist facts (row,key,legal) and the lane queue, for self-contained
  key/legal verification.
- `output/results-gate-4137.csv` — per-row consolidated results.
- `output/verify-report-4137.txt` — assembler/consolidate report.
- `output/lane4137.log` — full lane driver log (2026-12-13 08:05 ->
  2026-12-14 10:39:07Z DONE).
- `output/build.log` — completion-flow run log (2nd run).
- `output/verify-run1.txt`, `output/verify-run2.txt` — kit verifier
  twins.
- `scripts/` — the flow scripts (assembler, consolidate, gather, 
  parse-exact verify, pincheck, gen_manifest, lane driver for
  provenance) + `verify_completion_4137.py`.

## Pins

- gate engine `bin/host_bin` sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
- third impl `third/third_impl.js` sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
- probe worklist sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
- facts file sha256
  51f7804aa331a130aad59a0c662f71ff6b9cd1c64530ff0baebee9952c569d4f
- queue.txt sha256
  7b4179a1d69fb98c0f969ccce68817e569b831c9bac7d929b0ddc7f9641f9572

All five re-verified against the lane mount immediately before the
completion flow (11:01Z).

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). No verdict consumed,
no WIN/LOSS adjudication (chain-owner only); "win/loss" above are
per-row df-pn gate results for specific probe positions, not board
verdicts; nodes are df-pn ledger counts, not distances. All rows
remain adoption-pending scratch. INDET rows are unresolved, not draws.
check.py/build.py not run (no repo checkout, scheduled-task
convention). The lane dir on the knowledge mount was read-only for
this harvest (no lane writes).
