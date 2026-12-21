# n11 11426 gather-extract: results-gate-11426.csv assembly (0550z long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All 59 rows are adoption-pending scratch.
  WIN/LOSS adjudication is chain-owner only.
- `verdict` values (1/2/0) are **per-row df-pn engine results at a cap**,
  NOT board verdicts. 1 = WIN, 2 = LOSS, 0 = INDET at cap.
- **No new measurements.** Pure extraction from the published byte-exact
  lane gather blob + consistency audits.
- check.py / build.py NOT run (no repo checkout; convention disclosure).
- PC unreachable (scheduled task): no mount, no bank, no measurement runs.

## What this is

The completed class-11426 lane (LANE11426_DONE 2026-12-12T00:17:46Z)
published its full raw state ONLY as a byte-exact gather blob
(`n11-11426-final-census-0030z-20261212/input/lane-output-gather-11426.txt`,
sha256 pin 8bcee315...). No `results-gate-11426.csv` in the standard
ledger schema exists on main, so the 0520z public ledger refresh could not
consolidate the class: **class 11426 (59 rows) sat fully `unmeasured` in
the refreshed class-health despite being completely measured**.

This kit closes that assembly gap. `scripts/extract_11426_from_gather.py`
extracts the 59 per-row final results from the gather raws into the
standard `results-gate-*.csv` schema, with 492 machine audits (all PASS,
exit 0, byte-deterministic). The next ledger refresh can now consume
`output/results-gate-11426.csv` like any other source.

Positioning vs `n11-11426-final-census-0030z-20261212`: that kit verified
the lane's internal consistency (59/59, dup obligations). This kit does
not re-run that verification; it performs the schema assembly plus its
own independent audit battery (A1-A10) and cross-checks the extraction
against the pre-launch dup-partner pin and the refreshed public ledger.

## Extracted results (59 rows, class 11426 tile 7781..7839)

- **WIN (result=1): rows 7782, 7784, 7810, 7819 (4)**
- **LOSS (result=2): 55 rows**
- INDET: 0 (all rows resolved; 5 rows required 15M->30M escalation:
  7783, 7784, 7808, 7811, 7820)
- two_impl agreement: 58/59 (r7784's third stayed INDET at 30M, flag
  `indef`; main result=1 at 30M stands alone for that row)
- class-health impact: **11426 unmeasured -> win_hit** on the next refresh
  (4 wins / 59 rows).

## Audit battery (492 PASS / 0 FAIL, exit 0)

- A1 gather sha256 == published pin 8bcee315...
- A2 760 `==> name len` blocks, byte-exact tiling (sum == file size)
- A3 rows == 7781..7839; per row pp1..pp4 replays 4/4 node-exact, single
  key/legal/budget
- A4 `.done` == final result: non-escalated rows match the pp replays;
  escalated rows match the log's 30M node-exact line (pp files preserve
  the 15M INDET rung, nodes==budget)
- A5 third A==B at 15M for decisive rows; escalated rows have only
  third.A with `runlimit:cap` INDET (final third at 30M lives in
  third.done + log)
- A6 third.done == final third (matches A/B files for non-escalated
  rows, log third line for escalated rows; r7784 `indef` disclosed)
- A7 lane log cross-read: 59 STARTs (key/legal match raws), 59 final
  result lines, 59 third lines, escalation set consistent
- A8 class tile: 160th class-health pins class 11426 = rows 7781..7839
  (59 rows); extraction covers it gaplessly
- A9 key overlap vs the 0520z refreshed ledger: **5 keys already
  measured, all 5 verdicts agree, 0 conflicts** (consistent with the
  12-12 census "new measured keys 54" = 59 rows - 5 dups)
- A10 dup-partner pin (pre-launch, inside the gather): 4 backward-dup
  rows reproduce the pinned gate/third values exactly; 2 cross-pair keys
  match the pin and reproduce their ledger partners **node-exactly**:
  r7788 == r7721 (class 9001), r7822 == r7931 (class 11779)

## Kit contents

- `scripts/extract_11426_from_gather.py` - extractor + audit battery
  (stdlib only, deterministic; exits nonzero on any audit failure).
- `output/results-gate-11426.csv` - 59 rows, standard schema
  `row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair`.
- `output/audit-log.txt` - full 492-PASS audit transcript.

## Reproduction

Fetch the gather blob (and strip the GitHub transport's leading newline),
the 160th class-health, and the 0520z ledger, then:

```
python3 scripts/extract_11426_from_gather.py <gather> <class-health> <ledger> <out.csv>
```

Two runs are byte-identical (verified).
