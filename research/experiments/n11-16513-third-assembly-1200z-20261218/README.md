# n11 16513 third-assembly 1200z: rows 660/695 third-impl evidence (133rd hardrows 60M, pair-identical) assembled into the standard schema; 8/8 audits PASS; next refresh projection two_impl 2,413 -> 2,415 (1200z long-lane, 2026-12-18)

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

The source-set exhaustiveness audit published in
`n11-ledger-1200z-independent-xcheck-20261218` (addendum) found that
the 133rd-host thirdimpl-60m WIN evidence for rows 660/695 (class
16513, segment rows 651-703) is published on public main but not
reflected in the ledger's third columns. This kit assembles that
evidence into the standard results-gate schema so the next ledger
refresh can consume it.

Sources (public main only):

- primary fields: `n11-16513-lane-completion-1000z-20261213/output/
  results-gate-16513.csv` rows 660/695 (already consumed by the
  ledger; copied node-exact).
- third fields: `n11-class16513-hardrows-660-695-thirdimpl-60m-
  one-hundred-thirty-third-host/output/results-hardrows-660-695.csv`
  (verdict column = third-impl results; assembled into third_*
  fields ONLY), cross-checked against the kit's raw A/B run records
  and batch log (pair-identical), with the 131st premeasure
  reference pins as escalation history (15M INDET -> 30M INDET ->
  60M WIN).

## Audits: 8 PASS / 0 FAIL

- **A1** 8 source sha256 pins (133rd MANIFEST + 16513 lane gate x0
  pin a56c439c...).
- **A2** raw A/B pair-identity: both runs result=1, nodes 32,196,566
  (r660) / 33,618,952 (r695), key match, clean.
- **A3** batch-log PAIR_MATCH / RESOLVED consistency.
- **A4a** hardrows CSV vs raw records node-exact.
- **A4b** primary fields node-exact vs the 16513 lane gate source
  (r660: cap 30M verdict 1 nodes 26,911,874; r695: cap 30M verdict 1
  nodes 27,830,628).
- **A5** 131st escalation history consistent with the premeasure
  CSVs (30M INDET, nodes 30,000,001, runlimit:cap, ttOverwrites
  cross-checked).
- **A6** ledger projection: third columns filled, two_impl 0 -> 1
  for both rows, verdict/class status unchanged, 0 WIN/LOSS
  conflicts.
- **A7** determinism: 3 in-process builds byte-identical.

## Preverify (published as output/preverify.txt)

The assembled CSV was staged at its publication path and the 1200z
`public_ledger_refresh.py` re-run: rows 3,224, keys 3,015,
WIN 685 / LOSS 2,513 / INDET 26 all unchanged; **two_impl 2,413 ->
2,415 (+2)**; X0 includes the new source (x0_bad=0); all conflicts
0. The staging dir was then restored and the refresh re-run
reproduced the published 1200z outputs byte-identically.

## Kit contents

- `scripts/assemble_16513_third.py` -- assembly + audit script
  (stdlib only, deterministic).
- `output/results-gate-16513.csv` -- 2 rows (660, 695), standard
  schema.
- `output/audit-log.txt` -- the 8-audit transcript.
- `output/preverify.txt` -- the preverify evidence.

## Notes

- This assembly changes NO verdict values and NO class status
  (class 16513 is already win_hit); it only completes the third-impl
  record for two rows (two_impl +2).
- Remaining unconsumed verdict evidence on public main: none known
  after this kit (see the exhaustiveness audit); remaining
  unmeasured lane rows need mount-side rows-facts publication.
