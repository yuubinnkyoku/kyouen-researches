# n11 k314-end refresh worklist - FIFTY-FIFTH HOST (2026-12-02)

Read-only planning artifact. Regenerates the k314-end refresh worklist
(probe ordering for the class-16930 lane) from the canonical k314-end
chain cache. Two consecutive runs on the 55th host were BYTE-IDENTICAL
on all four outputs.

## Inputs (all pins verified before run)

- CACHE scen/chain-k314-end.cache sha256
  81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26
  (7,222 data rows; third independent logs-only rebuild, this host).
  NOT re-published as a byte blob here (304 KB); it is byte-regenerable
  from published bytes only:
  1. head = repo file
     `research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache`
     (sha256 a6dfdd15...),
  2. increment = the 294 published k21..k314 rows, exactly as captured
     in `scen/chain-k314-end-increment-rows.json` (extracted from the
     publication logs by the logs-only ladder; each row is
     [k, [lo, hi, result, gate_nodes]] with the chain hi=0 convention
     for k100..k111 as stored),
  3. serialization rule: file = header line + rows sorted by
     (len(lo), lo, len(hi), hi), '\n'-joined, trailing newline,
  4. verify sha256 == 81bd431e... (three hosts have reproduced this
     pin logs-only: 51st, 53rd, 55th).
- Dependency graph / joint plan inputs: pins 54f9c364 / b658290a /
  954d3a10 / 78655e94 / 81d23160 (see refresh-summary.json "inputs").

## Outputs (byte-identical across two runs)

- output/probe-worklist.csv sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
  63,758 rows (matches the 53rd-host published count). Not re-published
  as a blob (3.7 MB); byte-regenerable by running the script against
  the rebuilt cache.
- output/closure-classes.csv 96140035...
- output/per-root-coverage.csv b7ba6fc1...
- output/refresh-summary.json 377f7600... (census: closure classes
  789, unknown 34,037 / excluded_now 483 / free 39; probe_order
  1..7 = k315..k321, previously measured).

## Script

`reaudit/scripts/refresh-k314-end-fifty-fifth.py` (f306885e-lineage
3-area clone of the published refresh script: docstring / CACHE path /
CACHE sha). Run from the repo root:
`python3 research/experiments/n11-k314-end-refresh-worklist-fifty-fifth-host/reaudit/scripts/refresh-k314-end-fifty-fifth.py`
(creates reaudit/output/, ~60 s).

## Status

11x11 empty board: UNKNOWN. Planning artifact only; no verdict
adopted, no class flipped. probe_order 8..14 (k322..k328) measured on
this host, see the 55th-host log; all rows adoption-pending.