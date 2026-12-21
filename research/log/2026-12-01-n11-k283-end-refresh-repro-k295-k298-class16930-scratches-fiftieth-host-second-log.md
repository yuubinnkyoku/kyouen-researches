# n11: k283-end refresh reproduced from published bytes (worklist unlocked) + k295..k298 class-16930 scratches — fiftieth host, second log

## Overview

- The 48th host's k283-end refresh (whose probe-worklist.csv e06a1366 was
  local-only) is now REPRODUCED from published bytes on this host: all
  three data outputs byte-exact, unlocking the class-16930 frontier for
  any future host without local state.
- Four new rows measured down the unlocked worklist: **k295 LOSS(2)**,
  **k296 WIN(1)**, **k297 LOSS(2)**, **k298 LOSS(2)** — each four
  fresh-cold gate passes node-identical inside the 15M budget, each
  corroborated by an identical third_impl.js (08ea958f) pair with
  independently derived legal counts matching the worklist.
- Chain extension pins through k298-end computed and published below.

## Refresh reproduction (recipe + verification)

- Script: byte-clone of the published k22 415110 refresh script
  (f306885e, kit n11-k22-415110-15m-adoption-premeasure-20261129/
  reaudit/scripts/refresh-premeasure-k22-415110.py) with exactly the
  three regions changed (docstring note, CACHE path, expected cache
  sha), mirroring the 48th host's own clone procedure.
- CACHE: the reconstructed k283-end chain cache, 7,191 rows, sha256
  8f558d2e5e155f4a8335c2c5ed490ca6fd037fcea8867d77dcb5d3040183fd31
  (rebuilt on this host from the published k20 head a6dfdd15... plus
  published rows; the k292-end pin 1df75202... and k283-end pin were
  both reproduced byte-exactly first).
- Five planning inputs fetched and sha-verified: dependency-graph
  54f9c364..., update8 b658290a..., Board independent.py 954d3a10...,
  evidence policy 78655e94..., quarantine 81d23160... (all exact).
- Run: python3 refresh.py, ~60 s wall on this host.
- Outputs vs the 48th host's published pins:
  - closure-classes.csv **66d252b6... byte-exact**
  - per-root-coverage.csv **35dcfc4a... byte-exact**
  - probe-worklist.csv (63,906 rows) **e06a1366... byte-exact**
  - refresh-summary.json 28fcc8b1... — differs from the 48th host's
    acdc0939 ONLY in the pins/merged_cache/path field (each host's
    kit directory name); every computation field matches (unknown
    34,061; class 16957 unknown_now 6; class 16930 unknown_now 51;
    worklist_total 63,906; closure_classes_count 791).
- Worklist probe rows 1..11 reproduce the k284..k294 keys/legals
  exactly (including the k293 88 / k294 83 measured in this host's
  first log). Any future host can regenerate the worklist in ~60 s
  from the published k22 script + the five pinned inputs + the
  reconstructed cache; the pin e06a1366... is the acceptance check.

## Measurements k295..k298 (adoption-pending scratch, 15M)

Same protocol as the first log (gate 154f3b7a trio, four fresh-cold
passes, third_impl.js pair at cap 15000000, memo-power 22, legal
re-derived). Worklist probe_order 12..15, all serving class 16930.

| row | probe | target | key | legal | verdict | gate nodes | third pair nodes | third tt | csv sha |
|-----|-------|--------|-----|-------|---------|-----------|------------------|----------|---------|
| k295 | 12 | s5 479896 | 1152921504875282432:274 | 92 | LOSS(2) | 2,050,478 | 2,338,640 | 1,351,737 | a46781b3 |
| k296 | 13 | s5 495193 | 1157706579210928129:268435456 | 88 | WIN(1) | 8,892,529 | 10,651,576 | 5,921,233 | e70ef3bf |
| k297 | 14 | s5 499324 | 1157706579210928130:268435456 | 98 | LOSS(2) | 7,503,288 | 8,704,119 | 4,687,825 | 88ecc4e7 |
| k298 | 15 | s5 503517 | 1152921504673955840:16778304 | 95 | LOSS(2) | 2,619,867 | 3,007,059 | 1,688,531 | 5fd4b89d |

- All four gate passes per row identical on (legal,budget,result,nodes);
  all solved strictly inside 15M (no cutoffs). third_impl pairs
  identical within each row; legal derived 92/88/98/95 matches the
  worklist values.
- k296 is the first WIN row of this host; a WIN label is a win-hit on
  its serving class only after owner adoption. Nothing here is a
  class or root claim.

## Chain extension pins (scratch, owner-pending)

From the k294-end pin (c84d751a..., 7,202 rows, first log):

- +k295 s5verdict,1152921504875282432,274,5,2,2050478 ->
  k295-end **7c67b9eea8275ccebcaf16e97f5a58e77bbef2054793cccd9d0833892783b5c2**
  (7,203 rows)
- +k296 s5verdict,1157706579210928129,268435456,5,1,8892529 ->
  k296-end **37eb577e1361aac9ed8f4e78956eafbe2bad13c843bc61568309199fd7664d4d**
  (7,204 rows)
- +k297 s5verdict,1157706579210928130,268435456,5,2,7503288 ->
  k297-end **448adc0e454ab1ce4c5c5d0b165db2e7a71e38ff0a99e0fa3f79899703bbe2e1**
  (7,205 rows)
- +k298 s5verdict,1152921504673955840,16778304,5,2,2619867 ->
  k298-end **7a7cbc919a12a72eff174ec1678ff521036bb04a44df22c90102c3f6c28494d0**
  (7,206 rows)

## Next candidates (from the unlocked worklist, pre-validated legal)

class 16930 rows probe_order 16..25 (k299..k308):

- 16: s5 507510 1152921504673955840:9280 legal 97
- 17: s5 511150 1152921504673955840:1092 legal 87
- 18: s5 513950 1170935903384764416:272 legal 95
- 19: s5 517400 1152930300968304640:272 legal 97
- 20: s5 520499 1152921509170249728:272 legal 93
- 21: s5 523708 1152921504877379584:272 legal 98
- 22: s5 526648 1152921504875283456:272 legal 90
- 23: s5 528664 1157706579210932224:268435456 legal 94
- 24: s5 531239 1152921504673955840:33555520 legal 90
- 25: s5 533828 1152921504673955840:17472 legal 94

## Status guards

- Standard 11x11 empty board: **UNKNOWN**.
- All rows in both of this host's logs are adoption-pending scratch;
  row rulings belong to the chain owner. Class 16930 and class 16957
  stay UNKNOWN. Nodes are bookkeeping, not verdicts or distances.
