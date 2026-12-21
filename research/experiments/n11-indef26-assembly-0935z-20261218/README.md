# n11 INDET-26 closure assembly 0935z: all 26 public-ledger INDET rows re-derived from published raws into the standard schema; 6 third-upgrade bonus rows; 8/8 audit classes PASS; next-refresh projection INDET 26 -> 0, two_impl 2,415 -> 2,447 (long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch.
  WIN/LOSS adjudication is chain-owner only.
- `verdict`/`third_verdict` values (1/2/0) are **per-row df-pn engine
  results at a cap**, NOT board verdicts.
- **No new measurements.** Assembly + audits only. check.py / build.py
  NOT run (no repo checkout; convention disclosure). PC unreachable
  (scheduled task): no mount, no bank.

## What this is

The 1300z public verdict ledger (4th refresh, commit 7690c34d,
`d763020d...`, 3,224 rows) still carries 26 INDET rows. For every one of
those 26 rows, decisive evidence is ALREADY PUBLISHED on public main
(100M/60M/40M gate 4-pass batteries, third-impl A/B pairs, escalation
kits), but in raw form that the refresh's results-gate CSV join never
consumed. This kit re-derives all 26 decisions (plus 6 bonus
third-only upgrades) from the raws, audits them, and assembles them into
the standard `results-gate` schema so the next ledger refresh can
consume them as the 69th source.

Bonus rows (gate already decisive in the ledger, third side missing):
r2280, r2289, r2292, r2331 (class 4137) and r3294, r3333 (class 14102).
For these the gate columns are a JOIN of the already-consumed published
ledger values (no new gate measurement); only the third side is
re-derived from raws.

## Method

- Evidence fetch: every file of the 30 evidence kits (639 manifest
  entries) fetched fresh from main via the GitHub contents API
  (byte-exact; see evidence/fetch-notes.txt for why open_url was
  rejected) and sha256-verified against each kit's own MANIFEST-sha256:
  **637/639 byte-exact**. 2 documented non-blocking exceptions:
  1. `n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213/README.md`:
     manifest pin `b9b5c7ed...` vs actual `8abf7195...` — pre-existing
     Finding B of the 1050z third-party xcheck (README edited after
     MANIFEST generation), reproduced independently here. Raws
     unaffected.
  2. `n11-indef-rows-100m-exploratory-battery-one-hundred-seventieth-host/session-log.md`:
     listed in the kit manifest (pin `8714acfc...`) but never committed
     to the repo (no commit history); stale manifest entry. Raw
     outputs unaffected.
  Full listing: output/pin-verification.txt.
- Audit (scripts/audit_indef26.py, self-contained): per row
  - G1 gate: >=4 pass files at one cap, node-exact on
    (legal,is_or,budget,result,nodes), result in {1,2}, key(lo:hi)
    equal to the ledger row;
  - T1 third: A/B pair at one cap, identical on fields 1-8,10-
    (wallS excluded), result in {1,2}, key and legal equal to the
    ledger row;
  - X1 two-impl agreement gate == third;
  - X2 cross-kit node-exact agreement where multiple kits hold the
    same raw (r985: 170th vs 235th, identical; r3294/r3310/r3326/r3333:
    1155z kit vs 1230z remeasure, identical);
  - X3 done-file corroboration (gate .done / third .done / esc.done);
  - L1 ledger join: key and legal match the public ledger row.
  **32/32 rows: 0 problems.** Details: output/audit-report.txt,
  output/summary.json.
- Transcript corroboration (output/corroboration.txt): the decisive
  node signatures also appear in the published second-host / reparse /
  third-party xcheck transcripts: 201st SHV (r818/r847), 196th SHV
  (r1254), 225th/221st reparses (r1764/r1816/r2023), 1050z xcheck
  (r2288/r2289), 2253z xcheck (r2292/r2301/r2302), 5rows-1230z xcheck
  (r2319/r2321/r2324/r2325/r2331), in-kit verify runs (r2280/r2281
  battery-check, 1250z verify-run1-3 for the r3310/r3326 gate side),
  1230z xcheck remeasure (r3294/r3310/r3326/r3333 third side).
  r2280/r2281 have no third-party xcheck transcript; their raws are
  pin-verified and re-derived here (disclosure).

## Results (all two-impl agreed; verdicts adoption-pending)

| rows | class | gate | third |
|------|-------|------|-------|
| r735 r750 | 31600 | WIN@100M (32.9M/40.4M nodes) | WIN@100M |
| r818 r847 | 16901 | LOSS/WIN@100M | agree@100M |
| r985 r1009 r1019 | 25835 | WIN@100M | WIN@100M |
| r1079 r1112 r1119 | 5690 | LOSS@100M | LOSS@100M |
| r1254 | 12857 | WIN@100M | WIN@100M |
| r1572 | 15453 | WIN@100M | WIN@100M |
| r1690 | 5535 | LOSS@100M | LOSS@100M |
| r1764 | 6040 | LOSS@100M | LOSS@100M |
| r1816 | 11641 | WIN@100M | WIN@100M |
| r2023 | 22637 | LOSS@100M | LOSS@100M |
| r2281 r2288 | 4137 | WIN@60M | WIN@60M |
| r2301 | 4137 | LOSS@60M | LOSS@90M (60M runlimit, auto-extend) |
| r2302 r2319 r2324 r2325 | 4137 | LOSS@60M | LOSS@60M |
| r2321 | 4137 | WIN@60M | WIN@60M |
| r3310 | 14102 | WIN@40M | WIN@60M |
| r3326 | 14102 | LOSS@40M | LOSS@40M |
| bonus r2280 r2289 r2292 r2331 | 4137 | ledger join @30M | WIN/LOSS@60M pair |
| bonus r3294 r3333 | 14102 | ledger join @30M | LOSS/WIN@40M pair |

## Next-refresh projection (output/projection-*.csv, machine-checked)

Reproduced the current main ledger byte-identically first
(output/projection-repro-check.txt): 67 sources -> 1200z ledger
`4b242a73...` byte-identical; +16513 CSV (68th source) -> 1300z ledger
`d763020d...` byte-identical. Then added this kit's CSV (69th source):

- rows=3,224; **INDET 26 -> 0**; win 685 -> 698; loss 2,513 -> 2,526;
  **two_impl 2,415 -> 2,447** (+26 closures, +6 upgrades, +2 from the
  16513 kit already in the 1300z base);
- key_conflicts=0; ROW_KEY/ROW_LEGAL/ROW_VERDICT/ROW_NODE/ROW_THIRD/
  BASELINE/KEY/RANGE/BASE_CLASS all 0; x0_bad=0;
- delta vs the current main ledger: exactly 32 rows
  (output/projection-delta-32rows.txt);
- class health: classes 4137, 5535, 5690, 6040, 11641, 12857, 14102,
  15453, 16901, 22637, 25835, 31600 all reach indef=0 (4137: all 56
  rows decisive, 19 WIN / 37 LOSS).

The projection files are PROJECTIONS for the next refresh session; the
authoritative ledger remains the 1300z refresh output until that
session consumes this CSV.

## Sources (public main only)

Evidence kits (raws): 170th, 177th, 194th, 197th, 211th, 221st-11641,
221st-22637, 225th, 235th, 240th, 242nd indef100m batteries; 0840z,
0900z, 1002z, 2155z, 1215z class-4137 escalation kits; 1155z indefesc +
1250z gateesc class-14102 kits; 1230z xcheck remeasure. Corroboration
transcripts: 196th/201st SHV, 225th/221st reparses, 1050z/2253z/
5rows-1230z/1155z-kits-1250z xchecks. Ledger baseline: 1300z refresh
output (`d763020d...`; the 26 target rows are byte-identical in the
1200z output `4b242a73...`).
