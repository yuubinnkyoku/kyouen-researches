# n11 136th host kit 7: second-host re-execution of the five largest q6 subwall census artifacts

Experiment date: 2026-12-05. Long-term lane, 136th host execution,
seventh kit of the session, extending kit 6 (second-host content
verification of four-row-q6-subwall-census-20261205). Audit-only
profile (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API; cgroup 1-core
CPU quota and ~1 GB memory limit). No measurement is claimed
beyond re-running the experiment's own published deterministic
counter on this host.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Target and motivation

Kit 6 re-executed the experiment's engine only on the small cells
(m=6,7) and verified the large cells at data level. This kit
re-runs the engine on the five largest published census
artifacts, whose solution counts dominate the new K1711 cells:

- census_m8_s19.json: 538,512 solutions (full cell, m=8 column)
- census_m9_s19_perm0.json: 1,439,113 (perm split 0/4 of N(9,19))
- census_m10_s19_perm0.json: 2,554,680 (perm split 0/4 of N(10,19))
- census_m12_s19_perm0.json: 253,718 (perm split 0/4 of N(12,19))
- census_m13_s19_perm0.json: 20,096 (perm split 0/4 of N(13,19))

The m=10 s19 perm0 rerun matters most: the lane disclosed that
the pairverify for that cell could not run (DUMP_WITNESS OOM on
the 2.55M-solution in-memory accumulation), so its census JSON
had no second-host re-execution until now. This kit does NOT
close the pairverify gap (no dump is generated); it gives the
census count itself a second host.

## Work and findings

- [0] checksums.txt sha256 pin (trust root, same pin as kit 6)
  exact; the 5 published census JSONs are sha256-exact.
- [1] Engine re-execution on this host: `node
  scripts/search_mu6_census.js census <m> <sigma>` (with
  PERM_FROM=0 PERM_TO=1 for the perm splits), each stdout
  compared ms-excluded deep-equal with the published JSON. All
  5 deep-equal, unknown==0 everywhere, solutions exactly
  538,512 / 1,439,113 / 2,554,680 / 253,718 / 20,096. Wall time
  ~67 s per full kit run on the 1-core quota (6.7 + 8.7 + 13.8 +
  22.3 + 13.9 s per cell, consistent with the lane's published ms
  fields 6466 / 8999 / 13999 / 14596 / 22646 up to load noise).
- [2] Negative controls: tampered published census (in-memory)
  detected by deep-equal; tampered expected value; no-op guard.

Kit script run twice: both rc=0, FAILURES: 0, stdout
byte-identical (md5 `61f1e56df6fd85cf32a24fde82215cd6`, 14
lines, ~67 s per run).

## Scope and limits

- Only perm0 of each perm-split cell is re-run (the other three
  perm files of each cell remain data-level-verified via the
  4-perm sums checked in kit 6).
- The pairverify gap for m=10 s19 remains open, as disclosed by
  the lane; no DUMP_WITNESS is generated here.
- The rerun covers the census statistics JSONs; the
  non-published full-solution dumps (md5s in checksums.txt) are
  not regenerated.

## Reproduce

```
python3 research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/scripts/verify-q6-large-cell-rerun-one-hundred-thirty-sixth-host.py <repo-root>
```

Requires node in PATH. Expected: rc=0, `FAILURES: 0`, stdout
byte-identical to `output/large-cell-rerun.txt` (md5
`61f1e56df6fd85cf32a24fde82215cd6`, 14 lines; engine ms fields
are excluded from all comparisons).
