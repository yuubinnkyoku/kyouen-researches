# n11 residual-children 5-key direct measurement (1300z, 2026-12-18): all 5 coverage-gap children LOSS(2) @15M two-implementation - the 4 near-free classes' last unknown cost children measured; census-closable x viable cross published (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The 5 rows are adoption-pending
  scratch, exactly like every lane row. WIN/LOSS adjudication is
  chain-owner only.
- `verdict`/`third_verdict` (2) are per-row df-pn engine results at a
  cap for the fixed original first player, NOT board verdicts, NOT
  distances. Nodes are ledger bookkeeping.
- The class-level consequence below is a **projection conditional on
  ledger adoption** (same status as the 1230z ifadopted numbers), not
  an adjudicated fact.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task): no mount, no bank, no
  host bin.

## What this is

Resume item 1 of the 1230z ifadopted refresh: the 5 residual children
published in
`n11-19root-ifadopted-frontier-refresh-1230z-20261218/output/residual-children-nearfree.csv`
(addendum) and confirmed absent from every completed lane (addendum-2)
were **directly measured** in this sandbox with the standard two
implementation protocol. Resume item 2 (census-closable x viable
cross) is published alongside as a joins-only output.

## Engines (disclosure: primary is the published JS replica, not the host bin)

The lane primary is the pinned native host bin
(`36542394eb3f7ab0...`). This sandbox has **no C/C++ compiler**
(checked: gcc/g++/cc/clang/tcc/zig/rustc all absent; package installs
impossible), so the binary could not be rebuilt. The primary used
here is instead the **published node-exact replica** `jsreplay.js`
(sha256 `845856175d3c793a...`, byte-identical copies in the
tenthcost/twelfthcost 20261127 kits), which replicates the
`--exact-replay` code path of `cpp/solvers/kyouen_dfpn_root.cpp`
(count-asc order, fresh 2^22 PnTT per row, PROBE=32) and is the same
code path the lane gate raws show. The third implementation is the
**exact lane-pinned file** `third_impl.js`
(sha256 `08ea958ff59c3234...` = the pin in the 11779 claim/launch log
and every December lane).

**k18cal bracket (before and after the battery, both engines):**
gate `88,0,15000000,2,2794769` node-exact in 4/4 bracket passes;
third `third,k18cal,5,88,88,2,3206199,1825665` node-exact in 2/2
bracket runs including `ttOverwrites=66792` and `quads=95670`.
Both engines reproduce the published lane pins exactly in this
environment (Node v22.23.5, 1 sequential CPU-bound driver, no nice
needed inside the sandbox).

## Protocol (unchanged from the lane convention)

Per key: gate = 4 independent fresh-cold passes @15M node budget
(node-exact on legal,is_or,budget,result,nodes across passes); 4/4
INDET would escalate to a 30M battery (not needed: every key resolved
at 15M). third = pinned `third_impl.js` A/B pair at the resolving cap,
node-identical on all fields except wallS. Driver:
`scripts/measure_residual5.sh` (resume-safe markers, sequential,
13:10:23Z-13:19:11Z wall). Assembler:
`scripts/assemble_residual5.py` (deterministic, run1==run2
byte-identical, 44/44 audit PASS).

## Results: 5/5 LOSS(2) @15M, zero WIN, zero INDET, zero escalations

| s5_index | class | serves (first,third) | canonical key | legal | gate nodes @15M | third nodes @15M | verdict |
|---:|---:|---|---|---:|---:|---:|---|
| 93823 | 11779 | (16,69) | `1297036830121656320:131073` | 84 | 5,512,708 | 6,352,203 | LOSS(2) |
| 645317 | 19299 | (37,30) | `1153062242096250880:67633152` | 80 | 2,430,527 | 2,746,268 | LOSS(2) |
| 671129 | 20417 | (37,80) | `1155173373140013056:131072` | 80 | 2,928,981 | 3,322,190 | LOSS(2) |
| 550446 | 23482 | (26,40) | `1153203048571469824:16` | 74 | 1,651,408 | 1,842,650 | LOSS(2) |
| 744767 | 23482 | (26,40) | `1152921573611536384:16` | 82 | 3,005,192 | 3,394,318 | LOSS(2) |

Every gate pass is node-exact 4/4; every third A/B pair is
node-identical; gate and third agree on verdict and legal for all 5
keys; all third reasons are `clean`. Full transcripts in
`output/raw/`.

### Class-level consequence (projection, conditional on ledger adoption)

The 1230z kit established that under the ifadopted projection the 4
classes had exactly these unknown cost children left (11779: 1,
19299: 1, 20417: 1, 23482: 2) and that 1-2 further LOSS child
measurements make them free. All 5 children measured LOSS(2), so
**under ifadopted + these measurements, classes 11779, 19299, 20417
and 23482 have zero unknown cost children and join 1016/10237/10968
as free** (ifadopted free_now 35 -> 39). This is the published
analysis applied to the new rows, not a re-run of the projection:
the formal re-projection (re-running
`ifadopted_frontier_refresh.py` with this kit's CSV as an additional
fail-closed source, and the per-root/worklist/greedy deltas) is the
natural next kit. The 5 keys have no worklist rows, so the ledger
refresh script cannot consume them as-is (see naming note below).

### Output naming note (deliberate)

`output/residual-children-verdicts-1300z.csv` uses the results-gate
SCHEMA (same 10 columns) but is **not** named `results-gate-*.csv`:
its `row` values are s5_index values, not probe worklist rows (the
coverage gap IS that these children were never in any worklist).
Feeding it to `public_ledger_refresh.py` would correctly raise RANGE
conflicts. Ledger integration of worklist-external children needs an
annex decision by the chain owner; the frontier-refresh path can
consume the CSV as a pinned source directly.

## Census-closable x viable cross (resume item 2, joins only)

`output/census-viable-cross-1300z.csv` crosses the 40 census-closable
classes (`n11-plan-align-refresh-1200z-20261218`, the classes the
current frozen lane program can close) with the 638-row viable
ranking (`n11-19root-ifadopted-frontier-refresh-1230z-20261218`):

- **38 of 40** census-closable classes are still-unknown under
  ifadopted and appear in the viable ranking; 2 (8901, 16304) do not
  (already not-unknown under ifadopted; baseline-vs-ifadopted
  difference, disclosed not adjudicated).
- The measurement-priority queue after the 5 residual children:
  **8816** (viable_rank 21, 55 unknown of 56 plan-required, 1 already
  measured LOSS), then 23426 (27, 56/56), 29046 (28, 56/56), 7948
  (29, 56/57), 13080 (32, 56/56), 10056 (38), 12359 (39), 12549
  (40), 13248 (41), 13397 (42), 19659 (43), 31542 (44), 32858 (45),
  33576 (46), 5231 (49), 8176 (50)...
- The 48-unknown head of the viable ranking (16757, 23963, 20421,
  30345, 16371, 10324, 12264, 5473...) is **entirely outside** the
  census-closable set: under the frozen plan the next-cheapest real
  measurement targets are the ~55-58-unknown census-closable
  classes, confirming the 1230z cliff observation from the lane
  program's side.

## Audits (44/44 PASS, `output/audit-log.txt`, deterministic 2-run)

A0 k18cal gate bracket 4 passes node-exact vs pin; A0 k18cal third
bracket 2 runs node-exact vs pin (incl ttOverwrites); per key: A1
gate 4 passes present, A2 gate node-exact across passes, A3 gate
key/stones match the 1230z residual-children CSV, A4 third A/B pair
present at resolving cap, A5 third A/B node-identical (wallS
excluded), A6 third key/legal match gate, A7 gate-vs-third verdict
agreement, A8 third reason consistent.

own-bug (found by the first assembler run, fixed before publication):
the k18cal bracket prefix tag `third` collided with the output's own
leading `third,` token in `parse_third`, failing A0 on a parsing
artifact (measurement rows unaffected); fixed by stripping one
leading token. Final assembler runs are post-fix only.

## Files

- `scripts/measure_residual5.sh` -- driver (k18cal brackets, legal
  probes, gate 4x15M + 30M battery branch, third A/B)
- `scripts/assemble_residual5.py` -- assembler + 44 audits
  (deterministic)
- `scripts/cross_census_viable.py` -- census x viable cross
- `scripts/jsreplay.js` (sha256 `845856175d3c793a...`), pinned
  replica of the cpp exact-replay path
- `scripts/third_impl.js` (sha256 `08ea958ff59c3234...`), the lane
  third pin
- `input/` -- the 3 pinned public inputs
  (`residual-children-nearfree.csv` `30982a31...`,
  `census-closable-selections.csv` `1d4d42e3...`,
  `closure-candidates-viable-ifadopted.csv` `183db20f...`; all three
  sha256-verified byte-exact against the publishing kits' MANIFESTs)
  + the generated per-key gate input CSVs and k18.csv
- `output/residual-children-verdicts-1300z.csv` -- the 5 rows,
  results-gate schema (naming note above)
- `output/summary.json`, `output/audit-log.txt`
- `output/census-viable-cross-1300z.csv` -- 38-row priority queue
- `output/raw/` -- full transcripts: raw-gate-passes.txt (20
  passes), raw-third.txt (10 runs), raw-k18cal-gate.txt (4 bracket
  passes), raw-k18cal-third.txt (2 bracket runs), legal probes,
  driver.log

## Reproduce

```sh
# pins asserted by assembly; engines included in scripts/
bash scripts/measure_residual5.sh     # ~9 min single-CPU on the 1300z host
python3 scripts/assemble_residual5.py # 44/44 PASS, deterministic
python3 scripts/cross_census_viable.py
```

## Sources (public main only)

`n11-19root-ifadopted-frontier-refresh-1230z-20261218` (residual
children, viable ranking, X4 coverage-gap analysis),
`n11-plan-align-refresh-1200z-20261218` (census-closable selections),
`n11-11779-lane-completion-0330z-20261212` (k18cal pins, protocol),
`tenthcost/twelfthcost 20261127 kits` (jsreplay.js replica),
`n11-k07-958080-thirdimpl-20261129` (third_impl.js = lane pin).

Verdicts are NOT consumed; all rows adoption-pending scratch; the
11x11 empty board and all 19 central-reply two-stone roots remain
UNKNOWN.
