# n11 esc4725 harvest third-party xcheck (2026-12-14 long-term lane session 1505z, ~15:35Z)

Independent third-party verification of
`research/experiments/n11-4725-residue-esc-harvest-1340z-20261214`
(commits 4060b24a / 328bf514 / 3cf05342, provenance note b7b69370):
the esc4725 battery harvest (class-4725 residue rows r2348-r2354,
7 rows, mode=full @60M), published by the 1320z session under
orphan-reclaim claim 876f21f9.

## XCHECK PASS: XCHECKESC4725_1510Z_OK checks=420 BAD=0

Two runs byte-identical (`output/xcheck-run1.txt` /
`output/xcheck-run2.txt`). Negative test: a single-node mutation of
`r2348.esc.done` in a scratch copy yields BAD=2 (transport sha256 +
esc.done exactness), confirming the checks bite.

## What was independently verified (zero import from the published verifier)

- **T transport**: all 95 kit files sha256-verified against the
  MANIFEST-sha256 (91 raws fetched from main + 4 kit-top files; the
  28 empty `.err` files verified via the empty-string sha256 pin,
  MCP cannot fetch 0-byte files).
- **W worklist**: pinned worklist re-hashed (202992f5...); rows
  2348-2354 re-derived (all serving_class 4725); every esc.log
  RnnnnESC_START line agrees with the worklist key/legal.
- **G gate**: 4 fresh-cold passes per row re-parsed from the raw
  .out files; 4/4 node-exact on replay fields 4-8 at budget 60M;
  key lo/hi re-checked against the worklist in every pass;
  esc.gate markers exact.
- **P third**: A/B node-identical on fields 1-8,10- with wallS
  actually differing; result/nodes/clean re-checked; esc.done
  markers byte-exact including the "(gate r/n)" suffix.
- **V verdict agreement**: gate result == third result on 7/7 rows
  (WIN/LOSS conflict 0).
- **L log hygiene**: no INDET (result=0) smoothing, no mismatch
  lines; every esc.log third line matches the raw third file
  verbatim; the r2350 resume evidence is exactly as the README
  provenance describes (12:22:09 cached-pass validation, third A
  12:28:09, third B 12:34:06, DONE 12:34:16).
- **X lane4725 third-context cross-confirmation (new)**: the
  running lane4725 driver (1455z reclaim fleet) re-measures
  r2348-r2354 in due order. At xcheck time:
  - r2349 / r2351 / r2352: lane .done AND .third.done are
    **node-exact** with the harvest ledger (gate and third),
    completing the third independent context for these rows
    (r2312 precedent).
  - r2353: lane gate node-exact with the harvest gate
    (1 @13,439,694); lane third still in progress.
  - r2348 / r2350: lane gate+third INDEF @30M, consistent with the
    harvest's 60M resolutions (harvest gate nodes 34,048,432 /
    45,536,595 and third nodes 40,628,988 / 53,482,469 all strictly
    beyond the 30M budget).
  - r2354: not yet lane-measured.

Published verifier also re-run in this container:
`ESC4725HARVEST_OK checks=754 BAD=0`, 2x byte-identical and
byte-equal to the published verify-run1/2.txt.

## Verdict

The esc4725 harvest kit is confirmed by independent third-party
xcheck. No FINDING, no DOC-NOTE. The 7 rows' class-4725 residue
closure now stands on: (1) the esc battery raws, (2) the kit
verifier, (3) this independent xcheck, and for r2349/r2351/r2352
(+ r2353 gate so far) a fourth context: the lane4725 re-measurement,
node-exact.

## Epistemic state

Standard 11x11 empty board remains UNKNOWN. Per-row df-pn gate
results only; nodes are ledger counts, not distances; all rows
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). User's computer
unreachable (scheduled task run).
