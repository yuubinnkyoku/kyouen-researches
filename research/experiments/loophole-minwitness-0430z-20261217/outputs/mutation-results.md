# Mutation test results (minwitness_scan.js, 2026-12-17 0430z)

Baseline: full run (8 scans + mincheck), 3x byte-identical
(all outputs sha256 aggregate b7dd6251e4ae55a36dd503bbfcde89e78f7f0c063e24174513ea47fc52193120).
minwitness-table.json sha256 29f82eaa55913e45... (先頭16).

| mut | single-line diff | result |
|-----|-----------------|--------|
| A | `primitive = pr === 1` -> `pr !== 1` (primitivity check inverted) | KILL: assert crash at bruteMinM(q0=1) — inverted primitivity leaves no primitive class for q0=1 |
| B | `minSpan5(pts) + 1` -> `+ 2` (off-by-one on board side) | KILL: Mstar=null for all 8 q0, witnesses=0, minM_ncut5_is_nfullStar=false (ncut5 values shifted; no M matches first) |
| C | minSpan5 window `k+4` -> `k+3` (5-subset -> 4-subset span) | KILL: minSpan5 self-test (200 synthetic cases vs combinations reference) catches mismatch 14 vs 27 before any output |
| D | `z + w0` -> `z - w0` (class shift sign flip) | KILL: non-integer point assert fires (z - w0 not divisible by q0) |

All 4 mutations KILL. Baseline restored and re-verified against the Python vantage
(compare_vantages.py 361 checks 0 fails) after the mutation runs.
