# n11 219th kit independent second-host re-parse: ALL PASS

Kit under test:
`research/experiments/n11-class23960-segment-2056-2110-battery-two-hundred-nineteenth-host/`
(class-23960 closeout, 55 rows, published earlier on 2026-12-08).
No 219th re-parse existed on main (checked before push). Re-parser:
from-scratch, this session (~17:15Z post-compaction continuation,
the same session as the 235th kit, the 5160/5746 preverify, and the
224th re-parse). Kit assemble/consolidate scripts NOT used. Full
transcript: `output/reparse-output.txt` (REPARSE_BAD=0).

## What was re-derived (all PASS)

- **11/11 load-bearing sha256 pins byte-exact** vs the kit
  MANIFEST (README, facts, k18 input, lane log, raw-gate-passes
  both parts, raw-k18cal, raw-third, results CSV, verify report).
  The 55 row-input csvs / 4 scripts / queue.txt were not fetched
  (227th-kit load-bearing precedent, disclosed).
- **55/55 verdicts re-derived from the raws** and matching the
  published results CSV exactly (0 mismatches): **2 WIN [2065,
  2102] / 53 LOSS / 0 INDET**; the single 30M gate escalation
  r2067 (15M INDET -> 30M result=2 @17,754,847) reproduced;
  two-impl pairs 55/55, all agreeing; gate node sum 190,111,187
  (max 17,754,847 r2067), third node sum 217,281,046 (max
  20,636,567 r2067); k18cal fleet pins reproduced (gate 2/2
  88,0,15000000,2,2794769 + third prefix 2 @3,206,199/1,825,665).
- **r2099 = r968 dupkey anchor independently verified node-exact
  (NEW, beyond the kit's own confirmation)**: r968's raws in the
  154th class-23482 lane (gate 15M result=2 @4,978,251 + third
  result=2 @5,656,829, second 3,316,355) reproduce r2099's
  re-derived values exactly on gate AND third.
- The re-parser's own prefix-offset bug (raw lines carry a
  row,cap,pass prefix; fields shift by 4) was caught and fixed
  BEFORE publication - the 231st re-parse lesson repeated; the
  first buggy run produced 274 false BADs, the fixed run 0.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All closure classes UNKNOWN.
Verdicts NOT consumed; all 55 rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only. nodes/wall_s
are df-pn bookkeeping. check.py/build.py not run (no repo checkout
in sandbox; n11-lane convention).
