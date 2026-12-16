# n11 pin-horizon batch 40 (cross-cap) kit — 0329z session, 2026-12-16

Fifth and final cross-cap closure batch of the pin-horizon forward
side. Claim (claim-before-measure):
`research/log/2026-12-16-n11-pinhorizon40-crosscap-claim-0338z.md`
(commit 07a523ff, 2026-12-16T03:37:23Z; driver START 03:37:52Z).

## Scope

The last remaining cross-cap group after batches 36-39: the r1768
group (3-member: partner r1768 + far rows r27534, r39955), key
1155314076268625920:128, legal 83. Both far rows UNSTAGED (serving
classes 6004 / 6037; zero markers anywhere on the mount per the
03:36:41Z whole-mount walk, 6,552 marker lines).

With this batch and the parallel batch 39 (r1749 group, published by
the 0315z continuation), the cross-cap exclusion set of the post-b33
pin-horizon open set is fully discharged. The only remaining open
pin-horizon obligations are r634 (gate-only; class 14102 staged lane)
and r2026 (INDEF-third).

## Results (both rows partner-matched, zero conflicts)

| far row | partner | gate @15M (fields 4-8) | third @30M (fields 3-8,10-) |
|---|---|---|---|
| r27534 | r1768 | 83,0,15000000,1,14993767 (result=1) GATE_PARTNER_MATCH | 5,83,83,1,17828670,9942182,...,clean (nodes 17,828,670) THIRD_PARTNER_MATCH |
| r39955 | r1768 | 83,0,15000000,1,14993767 (result=1) GATE_PARTNER_MATCH | 5,83,83,1,17828670,9942182,...,clean (nodes 17,828,670) THIRD_PARTNER_MATCH |

Far-row gate: 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8, == the partner r1768 gate ledger verbatim.
Far-row third: pinned third_impl.js A/B pair @30M node-identical on
fields 1-8,10- (wallS excluded), == the partner r1768 third ledger
(fields 3-8,10-). Partner lane raws re-read this session from
`_n11-173rd-class6040-lane/output/r1768.*` on the knowledge mount;
4-pass agreement and third A/B pair identity re-verified per partner
before pinning.

## Protocol

Cross-cap extension of the dup-pin standard (unchanged from b36-b39):
gate 4-pass @15M node-exact vs partner gate ledger; third A/B pair
@30M node-identical vs partner third ledger. Empty/short/corrupt
output is a HARD ERROR, never an INDET. Resume-safe. Keys compared
as strings only (1731z erratum 83cf1608). Fleet pins: host_bin
36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
third_impl.js
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

## Verification

`scripts/verify_pinhz40.py` run 3 times against the staged kit and
primary sources only (bank copy, partner lane raws re-read
independently, pinned probe worklist sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
driver sha256 pin): PINHZ40_OK checks=77 BAD=0, three runs
byte-identical, stderr empty. Driver
`scripts/measure_pinhz40.sh` sha256
38b8579d2eb9d89eff4475215fccadbf678b550cadf4fb2c94ba1a52b8aa6670,
reconstructed from the published batch-36 cross-cap driver with the
batch-40 row table (b34 reclaim precedent).

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed here; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
No win/loss claims are made. The 11x11 empty board remains UNKNOWN.

## Contents

- `output/` — bank copy (2 rows x 13 files + measure.log, 27 files)
- `input/` — r27534.input.csv, r39955.input.csv (printf form),
  worklist-lines-for-r27534.txt, worklist-lines-for-r39955.txt
  (verbatim from the pinned probe worklist)
- `scripts/` — measure_pinhz40.sh (driver), verify_pinhz40.py
- `MANIFEST-sha256` — sha256 of every kit file (MANIFEST excluded)
