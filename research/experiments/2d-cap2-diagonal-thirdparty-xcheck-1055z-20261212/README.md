# 2d cap2 diagonal kit third-party xcheck (1055z, 2026-12-12) — full independent rerun of all 29 outputs (incl. (9,9)@18 UNSAT 748,423n) + independent witness verifier + byte-exact transport

## What this is

Third-party (independent 1055z session) verification of the cap2 kit
`research/experiments/2d-cap2-diagonal-20261212` (K2168 cap2 diagonal
series + K2169 two-column cap2 theorem, published 10:21-10:37Z).
Byte-exact transport in `input/cap2kit/` (35 files).

## Checks (scripts/verify_cap2_1055z.py)

- **X1** kit `MANIFEST-sha256` rehash: 34/34 (including the corrected
  `scripts/colprof5k2.js` entry 6cc4cd73...).
- **X2** EVERY published output JSON rerun with its recorded engine
  (k2_* -> `colprof4k2.js`, k5_* -> `colprof5k2.js`) at the same
  (a, b, T): status, nodes, sumPruned, checks, nCol, nCirc all equal;
  for SAT rows the witness array is byte-exact; ms excluded
  (machine-dependent). **29/29 reproduced exactly**, including:
  - the diagonal series cap2(a,a)=2a-1 evidence: (a,a)@2a-1 SAT and
    (a,a)@2a UNSAT for a=1..9, in particular **(9,9)@18 UNSAT
    748,423 nodes / 12,590,010,320 checks** (119s on this machine,
    vs 261s recorded — node count is the invariant, wall time is not);
  - the cross-engine agreement rows (7,7)@14 = 15,452n and
    (8,8)@16 = 102,907n under BOTH engines;
  - the off-diagonal sharp threshold rows cap2(a,a+1)=2a,
    a=2..6 (incl. b=a+2 confirmations).
- **X3** independent Python witness verifier, written from the README
  spec only (not reusing engine code): board a cols x b rows, index =
  x*b + y; |W| = T, in bounds, distinct, <= 2 points per column, and
  det[[x^2+y^2, x, y, 1]] != 0 over ALL 4-subsets (detects cocircular
  AND collinear simultaneously). All 18 SAT witnesses PASS.
- **X4** git blob SHA transport provenance: 35/35 vs the pinned table
  (`scripts/blobsha-pins-1055z.json`).

## Results

`XCHECKCAP2_1055Z_OK=241 BAD=0` — see `output/verify-run-1055z-{1,2}.txt`
(byte-identical, exit 0; per-run wall times in the `.wall.txt` sidecar
logs, machine-dependent by design). The rerun JSONs actually produced
by this session's runs are kept in `output/rerun/` (29 files; their `ms`
fields are this machine's, everything else equals the published bytes).

K2168/K2169 claims independently confirmed: cap2(a,a) = 2a-1 for
a=1..9 (both SAT and UNSAT sides), cap2(a,a+1) = 2a for a=2..6, hence
cap(9,9) >= 17. Zero conflicts.

## Reproduce

```
python3 scripts/verify_cap2_1055z.py     # ~2-4 min, node.js required
```

Deterministic: two consecutive runs print byte-identical stdout
(wall-clock lines go to stderr).

## Epistemic state

11x11 empty board UNKNOWN. The cap2 results are 2D-lattice capacity
results (k<=2 restricted subspace), not 11x11 verdicts; cap2 <= cap and
UNSAT here is complete only for the k<=2 subspace. check.py/build.py
not run (no repo checkout in sandbox; convention). The user's computer
was not reachable (scheduled task run).
