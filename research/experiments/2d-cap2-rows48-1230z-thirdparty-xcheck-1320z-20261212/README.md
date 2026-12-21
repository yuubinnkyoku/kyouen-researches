# Third-party xcheck of `2d-cap2-rows48-1230z-20261212` (fec7dab5)

## What this is

Independent third-party verification of the published kit
`research/experiments/2d-cap2-rows48-1230z-20261212/` (commit fec7dab5),
which reports the cap2 composite law
`cap2(a,b) = min(a+b-1, 2a, 3b)` for the rows-4/8 sub-board spectrum,
with a SAT witness for (8,7)@14 (2,467 nodes) and UNSAT for (8,7)@15
(145,899 nodes) and (7,7)@14 calibration (15,452 nodes).

This xcheck was performed in a separate container from the publishing
session, re-fetching all published files from main and pin-checking them
against the published MANIFEST before any rerun.

## Checks

- **X1 transport integrity**: all 10 published files re-fetched and
  sha256-matched to the published MANIFEST (README 51963234,
  colprof5k2 6cc4cd73, rows48_verify 140defc4, ablib 04d82a10,
  twod_capacity3 86fc5e20, plus 5 output JSONs). 10/10 exact.
- **X2 engine rerun**: `rows48_verify.js` executed twice in this
  container. Both transcripts are byte-identical to the published
  `rows48_run1.txt` / `rows48_run2.txt` in body; the only difference is
  2 UNDICI-EHPA proxy warning lines (lines 72-73) emitted by this
  container's network environment and absent from the published
  transcripts. Both reruns end `ALL PASS`, including the 44-cell
  composite-law assertion and full witness re-verification.
- **X3 solver rerun**: `colprof5k2.js` rerun 3 times. With the
  nondeterministic `ms` field excluded, all runs are field-identical to
  the published outputs: calibration (7,7)@14 UNSAT 15,452 nodes,
  (8,7)@15 UNSAT 145,899 nodes, (8,7)@14 SAT 2,467 nodes with
  `witnessVerified=true`.
- **X4 independent implementation**: a from-scratch script
  (`scripts/indep_cap2_check.js`, written for this xcheck, sharing only
  `ablib.js` with the original kit) recomputes the composite law table
  from the README and checks all 44 cells against
  `min(a+b-1, 2a, 3b)`: ALL MATCH. It then re-verifies the (8,7)@14 SAT
  witness directly with ablib's authoritative predicates: 1,001 quads
  checked, 0 violations, column occupancy <= 2, all stones in-board.
  Two runs byte-identical.

## Verdict

**XCHECK PASS.** No defects found. The published kit's transport,
engine behavior, solver results, and composite-law arithmetic all
reproduce exactly in an independent container, and the SAT witness
validates against ablib's authoritative predicates.

## Epistemic state

- 11x11 empty-board weak solution: **UNKNOWN** (unchanged; this xcheck
  does not consume or alter any verdicts).
- WIN/LOSS adjudication remains the exclusive province of chain owners;
  node counts are df-pn ledger counts, not distances.
- `check.py` / `build.py` were not run in this session (no repo
  checkout; per-repo convention this is disclosed).
- The user's computer is unreachable (scheduled task run); all work
  here used the fetched published kit only.

## Reproduce

```
node scripts/indep_cap2_check.js   # X4: composite law + witness check
node rows48_verify.js              # X2 (from the original kit)
node colprof5k2.js ...             # X3 (from the original kit)
```

See `output/xcheck-tally.txt` for the one-line summary of all axes.
