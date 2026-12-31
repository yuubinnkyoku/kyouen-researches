# MANIFEST — three-row-q4-cofactor-filter-20261231

All sha256 over the published bytes. Produced by the 2026-12-31 1135z fast
lane; see README.md for scope, results, and the 1132z collision deferral.

Publication policy: scripts are published in full; small outputs in full;
the two large run logs (out_main, out_c3) are published as extracts that
contain every header/GROUP/RESULT/STATS line and the leading HIT lines, with
the full file's sha256 recorded. The engine is deterministic (byte-identical
re-runs), so every full output is exactly reproducible from scripts/engine.js
with the command lines below.

## scripts/ (full)

| file | bytes | sha256 |
|------|------:|--------|
| engine.js | 25755 | 3f4183c32b551711e03dba1f3b6639669bc215e156df000aaae25a738ab218cc |
| verify_fo.js | 5066 | 63cad6257bdeef4d7b76dca7f2858216fdc22081c0a191e9f2838f57d9c8b557 |

verify_fo.js is the driver used for output/verify_fo_output.txt with its two
require lines pointed at the sibling kit
three-row-q4-mult-first-occurrence-20261231/scripts/ (combo_verify.js,
first_occurrence.js; used at their published state, not republished here).
Logic is otherwise identical to the executed copy.

## output/ (full unless marked extract)

| file | bytes | sha256 |
|------|------:|--------|
| out_neg.txt | 10790 | c5267c83be4a0ad19179fba01a4b3ff805c871704d4085b90d8dd4e3e284d5ef |
| out_c1.txt | 5644 | 59c90ab41dcba9c0f6bda6ad8268963bce2716cef47a46f0189cecd65e9108ba |
| out_c2.txt | 12458 | 54ed4dd85c54c79544a2fdaefe11811e9a1378729c6da14790bd087e3ab444ce |
| out_c3_extract.txt | 910 | 95547c9ce22b5951571cc760844c23d04d75bf10843a84141b7c8efa85d81d3a |
| out_main_extract.txt | 12951 | a4f6335f0f13818e637cdd6fc72b9da601aa144d2ff9d6fec8c0645e222e685d |
| verify_fo_output.txt | 936 | 48ed6c158144173c0a57fce138c06254637ca2aa7bea726028b675d03c7b291c |

Full (unpublished) run logs, hashes for reproducibility checks:

| full file | bytes | sha256 |
|-----------|------:|--------|
| out_main.txt | 101774 | 70f96b109fc57dd277491509f585b874a1f886933c39c7b784141a880dcaaceb |
| out_c3.txt | 42457 | 38c873720680edd4fb80a59610f9d73d5ff33c2a0689f285a36bdcb84e103860 |

## Reproducibility

- Production run (twice, byte-identical):
  `node --max-old-space-size=2048 engine.js run "105:1e18,140:1e18,147:1e20,189:1e17,99:1e18" out.txt`
  sha256 = 70f96b109fc57dd277491509f585b874a1f886933c39c7b784141a880dcaaceb
  (both executions; the duplicate out_main_repro.txt is not republished).
- Negative control: `node engine.js run "105:1e15,140:1e15,147:1e15,189:1e15,99:1e14" out_neg.txt` (s0only off).
- Positive controls (s0only on): `14:1e9,15:1e8,21:1e11,22:1e14,26:1e16,30:1e9` → out_c1.txt;
  `33:1e17,35:1e15,42:1e12,56:1e10,60:1e11` → out_c2.txt;
  `63:1e13,70:1e15,84:1e11,120:1e11,126:1e14,168:1e13` → out_c3.txt.
- Engine selftest: `node engine.js selftest` → 35 checks PASS.
- Constructive winner verification: `node scripts/verify_fo.js` →
  output/verify_fo_output.txt (ends with the combo_verify.js 9-span selftest
  ALL VERIFIED line run in the same session).

## Provenance

- Declaration: research/log/2026-12-31-1135z-fast-lane-cofactor-filter-declaration.md (commit 6879d649).
- Results log: research/log/2026-12-31-1300z-fast-lane-cofactor-filter-results.md.
