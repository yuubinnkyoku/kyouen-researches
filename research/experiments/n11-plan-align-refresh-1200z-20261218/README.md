# n11 plan-alignment refresh 1200z: 1015z ledger edition -- progress L607/W311/I0 on the addressable 5,102; selection status free 122 / closed 0 / win_broken 107 / pending 2,032; 40 census-closable pending selections (2,864 addressable children); all_loss_full 7 -> plan-selected 0 (long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch.
  WIN/LOSS adjudication is chain-owner only.
- `verdict` values (1/2/0) are **per-row df-pn engine results at a
  cap**, NOT board verdicts.
- **No new measurements.** Joins/re-derivation only. check.py / build.py
  NOT run (no repo checkout; convention disclosure). PC unreachable
  (scheduled task): no mount, no bank.

## What this is

The 2026-12-13 0830Z plan-alignment measurement (K2260) froze the
plan-progress numbers at the 11th coverage census (measured keys
3,078). Since then the public verdict ledger was refreshed four times
(1200z/1300z/1015z) and now stands at 3,224 rows with **INDET 0**
(ledger sha256 `47ae3ad9...`). This kit re-runs the K2260 join with the
new ledger and adds a **per-selection status measurement** of the
frozen update8 joint plan (K0417: 31,859 required S5s, 2,261 third-move
groups, 352 selected S4 classes) that the 0830Z edition did not
separate cleanly.

## Method

`scripts/plan_align_refresh.py` (deterministic; run twice,
byte-identical; all input sha256 pins asserted in-script) joins the
same three K2260-pinned artifacts plus the new ledger:

- probe-worklist.csv (63,758 rows; sha256 `202992f5...`)
- repaired-joint-plan-update8.json (frozen update8 plan; `b658290a...`)
- dependency-graph.json.gz (s5_masks 962,525 / s4_cost 34,949;
  `54f9c364...`)
- the 12-13 raw-done-snapshot parts 1-6 + results-170th-kit.md +
  results-180th-shv.md + 0830Z census ledger parts 1-2 (reproduction
  basis; same pins as the 0830Z planalign kit MANIFEST)
- the 1015z public ledger outputs: ledger-measured-rows.csv
  (`47ae3ad9...`), class-health-refresh.csv (`b006b196...`),
  per-root-refresh.csv (`3293c539...`)

Three measured bases:

- **BASE-0830Z** = raw snapshot + 170th/180th + 0830Z census ledger
  (== the 12-13 census measured set; reproduction check).
- **BASE-1015Z-L** = the 1015z public ledger alone.
- **BASE-1015Z-C** = raw snapshot + 170th/180th + 1015z ledger
  (the most complete measured set reachable from public main + the
  pinned 12-13 raw snapshot; headline basis).

## Cross-checks (all PASS)

- **X-C1** BASE-0830Z rows 3,296 / keys 3,078 / key conflicts 0 ==
  the published 12-13 census measured set.
- **X-C2** BASE-0830Z plan progress LOSS 516 / WIN 288 / INDET 2 /
  unmeasured 4,296 == the published 0830Z numbers.
- **X-C3** BASE-0830Z serving-class cut 747 with-plan-rows / 32
  plan-secured / 74 win-hit == the published 0830Z numbers.
- **X-C4** BASE-0830Z non-free selections closed 0 == the ext-scope
  "LOSS-complete selections: 0" (K2261).
- **X-A** the 1015z ledger's per-class rows_measured/win/loss/indef
  reproduces class-health-refresh.csv exactly (789 classes).
- **X-B** the 1015z ledger's per-root rows_measured reproduces
  per-root-refresh.csv exactly (19 roots).
- **X-D** key-level WIN/LOSS conflicts 0 in all three bases.
- Index space re-verified: all 63,758 worklist rows'
  s5_index -> s5_masks -> "lo:hi" == row key; all 31,859 plan indices
  have s4_cost parents (orphans 0); free groups 122 == plan
  free_thirds.

## Results

### 1. Progress on the addressable plan-required subset (5,102 keys)

| base | rows | keys | LOSS | WIN | INDET | unmeasured |
|---|---:|---:|---:|---:|---:|---:|
| BASE-0830Z (12-13) | 3,296 | 3,078 | 516 | 288 | 2 | 4,296 |
| BASE-1015Z-L | 3,224 | 3,015 | 589 | 268 | 0 | 4,245 |
| BASE-1015Z-C | 3,690 | 3,480 | **607** | **311** | **0** | **4,184** |

Structural facts unchanged (K2260/K2261): 26,757 plan-required S5s
(84.0%) have no worklist row; 290 of 352 selected classes are not
worklist serving classes.

### 2. Selection status of the frozen plan (NEW measurement)

Selection status is a property of the selected class (all groups of a
class share the same plan-required child set). Under BASE-1015Z-C:

| status | classes | groups (of 2,261) |
|---|---:|---:|
| free (empty plan-required set == free_thirds) | 32 | 122 |
| closed (all plan-required children measured LOSS) | **0** | **0** |
| win_broken (>=1 plan-required child measured WIN) | 24 | **107** |
| pending | 296 | 2,032 |

- **No frozen-plan selection has closed yet** (0 of 320 non-free
  classes). The 12-13 reading (97 broken groups) has degraded to
  **107 broken groups** (+10): root 24 +4, roots 38/48/49 +2 each.
  Per-root breakage: root 48: 15, root 12: 13, root 5: 11, root 38:
  10, roots 24/49: 9, root 16: 7 (see output/selection-per-root-*).
- The 24 win_broken classes include all 16 served plan-selected
  classes that are win_hit anywhere in the ledger
  (2634, 4137, 5160, 7791, 8106, 11490, 12643, 12857, 14338, 14743,
  15453, 16008, 16131, 16513, 25835, 30565): class-level breakage adds
  no dead selection beyond the plan-required breakage (16 <= 24).
- Pending classes split 45 served / 251 unserved.

### 3. Census-closable pending selections (coordinator input)

**40 classes / 188 groups** are pending with **all** their unmeasured
plan-required children worklist-addressable: **2,864 unique unmeasured
children** (output/census-closable-selections.csv, ranked; head:
327: 107, 33260: 103, 11009: 102, 25956: 102, 25218: 100, 34117: 100,
28978: 99, 16881: 96, 4460: 94, 8901: 94, 16304: 94). These are the only selections the current
census lane program can advance toward closure without the K2261
worklist extension; every other pending selection (256 classes) has
structurally unaddressable plan-required children.

### 4. Class-health cross (re-selection currency vs the frozen plan)

The 7 all_loss_full classes (1016, 10237, 10968, 11779, 19299, 20417,
23482) are **0/7 plan-selected**: the census closeout program's
secured classes are all outside the frozen plan's 352 selections.
Conversely 16 of the 62 served plan-selected classes are win_hit.
The lane program's closures therefore build re-selection currency,
not frozen-plan progress (output/classhealth-vs-plan.csv,
output/served-selected-class-breakage.csv).

### 5. Raw-vs-ledger residue (basis limit, disclosed)

466 raw rows of the pinned 12-13 snapshot are absent from the 1015z
ledger (L355 / W102 / I9); 465 keys are measured only in raw. On
plan-required keys the residue is 61 keys (L18 / W43 beyond the ledger
basis) -- 8 of the 10 newly-broken selections come from raw-only WINs.
Post-12-13 mount-side raws that never reached a results-gate CSV are
invisible to both bases (the ledger absorbs the published ones only).

## Coordinator reading (measurement, not a verdict)

- To advance the FROZEN plan, the only actionable targets are the 40
  census-closable pending selections (2,864 addressable children);
  closing all of them still leaves 2,032-188 = 1,844 pending groups
  blocked on the K2261 extension (26,757 rows).
- The frozen plan is degrading, not closing: +10 broken selections
  since 12-13, 0 closed. The all-loss currency (7 classes) sits
  entirely outside the plan's selections, which strengthens the
  re-selection-vs-extension decision point recorded in K2261 (the
  2026-11-29 greedy re-selection reference 43,163 predates these 7
  free classes and the 107 broken selections; a re-run of the
  re-selection costing with current data is the natural next
  measurement, but needs the group->candidate choice sets, which are
  not derivable from the three pinned artifacts alone).

## Reproduce

```sh
# stage the pinned inputs into input/ (sha256s in the script header;
# the raw snapshot parts, 170th/180th results and the 0830Z census
# ledger parts are the same pins as the 0830Z planalign kit; the
# 1015z ledger/class-health/per-root are the 1015z refresh kit outputs)
python3 scripts/plan_align_refresh.py   # writes output/, asserts all pins
# run twice; outputs must be byte-identical (verified in this kit)
```

Verdicts are NOT consumed; every number is a coverage/structure
measurement. The 11x11 empty board and all 19 central-reply roots
remain UNKNOWN.
