# n11 closed-groups stragglers assembly: results-gate-14171.csv (1 row) + results-gate-34197.csv (1 row) + results-gate-18683.csv (4 rows) (1100z long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All 6 assembled rows are
  adoption-pending scratch. WIN/LOSS adjudication is chain-owner only.
- `verdict` values (1/2) are **per-row df-pn engine results at a cap**,
  NOT board verdicts. 1 = WIN, 2 = LOSS. `nodes` are df-pn bookkeeping,
  not depth or distance.
- **No new measurements.** Assembly + audits only, from data already
  published on public main. check.py / build.py NOT run (no repo
  checkout; convention disclosure). PC unreachable (scheduled task):
  no mount, no bank, no measurement runs.

## What this is

A systematic assemblability survey of **ALL 158 rows / 79 closed
dup-key groups** of the 0830Z census closed-groups registry
(`closed-groups-0830z.csv`, sha256 b05ecb55..., published in the 0830z
closed-groups kit) against the 0700z refreshed public ledger (3197
rows) and every `results-gate-*.csv` published on public main at
survey time (0900z kit-4 14165/14170, 1000z kit-5
14161/14171/34197). Machine-checked result (audit A5):

- 132 rows already in the ledger
- 20 rows already in published kit CSVs (consumed by the next refresh)
- **6 rows in neither -> assembled by this kit (the stragglers):**
  - 14171 r2777 (218th lane tile r2724-r2779, 56/56)
  - 34197 r3058 (217th lane tile r3004-r3059, 56/56)
  - 18683 r6675 / r6701 / r6717 / r6723 (180th lane tile r6666-r6723,
    58/58)

After this kit the closed-groups assembly lane is **EXHAUSTED**: every
row of the 0830Z registry is accounted for (132 + 20 + 6 = 158,
machine-checked, disjoint partition). Remaining unmeasured lane rows
have keys only in the mount-side probe-worklist (202992f5...), which
is not public.

## Evidence chain (51 audits, 0 FAIL, exit 0)

Every assembled value is cross-checked node-exact against **TWO
independently published records**:

1. the 0830Z closed-groups registry row itself (owner mount `.done`
   pair verification, status `PASS node-exact (gate+third)`), and
2. the ledger partner row sharing the same key (verdict /
   decisive_nodes / decisive_cap / third_verdict / third_nodes /
   third_cap / third_pair all identical).

| row | class lane | key | legal | ledger partner (class) | verdict | nodes | third |
|-----|-----------|-----|-------|------------------------|---------|-------|-------|
| r2777 | 14171 | 1152921504606847008:70368811286530 | 100 | r5911 (14168) | 2 LOSS | 10287374 | 2/12166790/15M identical |
| r3058 | 34197 | 1152921504623625216:73014444032 | 82 | r1175 (34263) | 2 LOSS | 2875877 | 2/3298421/15M identical |
| r6675 | 18683 | 1153203529339375616:32 | 94 | r1964 (16686) | 2 LOSS | 4808485 | 2/5578960/15M identical |
| r6701 | 18683 | 1152922054379442176:32 | 100 | r6810 (19299) | 2 LOSS | 4223674 | 2/4901213/15M identical |
| r6717 | 18683 | 1152921642046849024:67109376 | 100 | r6927 (20423) | 2 LOSS | 12132825 | 2/14301147/15M identical |
| r6723 | 18683 | 1152921642046849024:66048 | 98 | r6869 (20417) | 2 LOSS | 4719242 | 2/5449443/15M identical |

Zero WIN/LOSS conflicts. All 6 rows: two_impl=1 (decisive + third agree).
Census `.done` markers cross-checked a third time in audit A1 (lane
section, tile range, full-lane row count).

## Audits

- A0: sha256 of all 14 inputs (6 census parts, ledger,
  closed-groups, class-health, 5 published kit CSVs) == pins
- A1: census `.done` evidence per row (value, lane section, tile
  containment, lane row count 56/56, 56/56, 58/58)
- A2: closed-groups registry row present, status node-exact
  (gate+third), values match, partner row same key
- A3: ledger partner node-exact (key/legal/verdict/nodes/cap/third),
  partner serving_class as recorded, exactly 1 ledger row per key,
  candidate row NOT in ledger (double-count guard)
- A4: candidate rows not in any of the 5 published kit CSVs
  (double-count guard); all 5 CSVs parse with expected classes
- A5: full 158-row survey accounting from pinned inputs alone
  (132/20/6 disjoint partition, 79 keys x 2 rows)
- A6: class-health base agreement + post-kit projection

## Projections (after the next ledger refresh consumes all
unconsumed CSVs: 5160 + 0900z + 1000z + this kit)

- 14171: 2/56 -> 7/56 measured (4W/3L), win_hit unchanged
- 34197: 2/56 -> 4/56 measured (2W/2L), win_hit unchanged
- 18683: 2/58 -> 6/58 measured (1W/5L), win_hit unchanged
- ledger total: 3197 -> 3224 rows (5160: +1, 0900z: +10, 1000z: +10,
  this kit: +6)

## Files

- `assemble_closedgroups_stragglers.py` -- the assembly + audit script
  (deterministic; 3 runs byte-identical; `python3
  assemble_closedgroups_stragglers.py <input_dir> <output_dir>`,
  exits nonzero on any audit failure)
- `output/results-gate-14171.csv` (1 row: r2777)
- `output/results-gate-34197.csv` (1 row: r3058)
- `output/results-gate-18683.csv` (4 rows: r6675/r6701/r6717/r6723)
- `output/row-evidence.txt` -- per-row three-way evidence chain
- `output/survey-summary.txt` -- the 158-row survey + exhaustion
  conclusion
- `output/audit-log.txt` -- 51 AUDIT_OK lines, 0 AUDIT_BAD

Inputs are all on public main; the script pins each by sha256 (A0):
census parts 1-6 and ledger-measured-rows.csv + class-health-refresh.csv
(0700z refresh kit), closed-groups-0830z.csv (0830z kit), kit-4/kit-5
output CSVs (0900z / 1000z kits). No input-extracts needed: every
input is already public.
