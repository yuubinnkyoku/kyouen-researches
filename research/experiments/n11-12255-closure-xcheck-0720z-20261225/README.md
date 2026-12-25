# n11 12255 closure artifact xcheck (0720z, 2026-12-25): independent
re-parse and verdict-CSV re-derivation of the full-LOSS 62/62 closure

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All 62 rows are adoption-pending
  scratch costchild measurements for class 12255; adjudication is the
  chain owner's alone. This xcheck confirms the *closure artifacts*
  (measurement records), not a verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Independent data audit of the n11-12255 battery closure published by
the 0600z session (e29a7694 / 64b65980: full-LOSS 62/62, no STOP_AT_WIN
terminal, no WIN rows). The original kit
(research/experiments/n11-12255-battery-2201z-20261223/) was not
modified; the six closure artifacts used here were fetched byte-exact
from main and verified against their git blob sha1
(raw-gate-passes.txt 1955ddcc..., raw-third.txt 0f904693...,
raw-k18cal-gate.txt 8bed0979..., raw-k18cal-third.txt 737bda89...,
costchild-verdict-12255.csv a57b0bfc..., keys-12255.txt fc719ce3...),
then re-fetched immediately before publication and confirmed
byte-identical (6/6, `cmp` clean).

This is a from-scratch re-parse (closure_audit.py, independent of the
0600z audit implementation), in the 7626 xcheck_closure_audit pattern.
No new measurements; no engine runs in this kit. Cross-host engine
determinism for this host is separately on record: the same session's
10502 takeover k18cal START (07:39:16Z, 5eed5962) matched every pin
(gate 2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
ttOv 66,792 clean) with the same engine sha256 pins.

## Checks and results (closure_audit.py, 1673 checks, ALL PASS)

1. **keys-12255.txt**: 62 keys, unique kids, 3-field format.
2. **raw-gate-passes.txt (87,683 B)**: 248 replay rows = 62 keys x
   pp1-pp4, block order identical to the keys priority order; every
   row cap=15M, budget==cap, pinned flags (id=0, stones=5, is_or=0),
   result=2 (LOSS); every key 4/4 node-exact (single distinct
   (legal,result,nodes,lo,hi) tuple across pp1-pp4); legal and key_lo
   agree with keys-12255.txt for all 62.
3. **raw-third.txt (17,851 B)**: 62 keys, 124 A/B rows @15M + 4
   A30/B30 escalation rows (385583, 328647); every A/B pair-identical
   on the deterministic payload (wall excluded); 60 keys resolve
   LOSS(2) clean @15M with no escalation rows; the 2 escalation keys
   are INDET runlimit:cap @15M (nodes==cap+1) and resolve LOSS(2)
   clean @30M with A30/B30 pair-identical; third legal == gate legal
   for all 62.
4. **costchild-verdict-12255.csv re-derivation**: the published 62-row
   CSV was re-derived from the raws with an independent extraction
   rule set and compared field-by-field: 62/62 rows identical on all
   10 columns (row, key, legal, cap, verdict=2, gate nodes,
   third_verdict=2, third nodes [A30 nodes for the 2 escalation keys:
   385583 15,211,712 / 328647 17,395,782], third_cap [30M for those
   2], third_pair=identical). 0 mismatches. CSV is in numeric
   ascending row order.
5. **k18cal brackets**: raw-k18cal-gate.txt 26 replay rows, every row
   pin-exact (id=0, stones=5, legal=88, is_or=0, budget=15M, result=2,
   nodes=2,794,769); raw-k18cal-third.txt 13 rows, every row
   pin-exact (k18cal, 5, 88, 88, result=2, nodes=3,206,199, ttHits
   1,825,665, clean, ttOverwrites=66,792).
6. **WIN rows: 0** across all artifacts (all verdicts LOSS(2); no
   STOP_AT_WIN terminal in this battery, consistent with the 0600z
   closure claim).

## Audit-code bug disclosure (fail-closed)

Three bugs in the audit script itself were caught and fixed before the
PASS was accepted (initial run 27 fails, then 63 fails, all traced to
the audit code, not the data): (a) CSV order check compared strings
not integers; (b) k18cal gate row pinned fields read at off-by-one
indices; (c) `check()` returned None so the CSV re-derivation loop
skipped every comparison vacuously, and the expected `key` column was
built from the kid instead of the board key. After (c) the comparison
actually executed and passed 62/62. The published closure_audit.py is
the fixed version; the transcript is from the fixed version.

## Files

- `scripts/closure_audit.py` - the audit script (fixed version)
- `output/audit-transcript.txt` - run transcript (1673 checks, 0 fails)
- `MANIFEST-sha256` - sha256 of every file in this kit

## Reproduce

Fetch the six artifacts from
research/experiments/n11-12255-battery-2201z-20261223/ (input/keys-12255.txt,
output/costchild-verdict-12255.csv, output/raw/{raw-gate-passes,raw-third,raw-k18cal-gate,raw-k18cal-third}.txt)
into the working directory, then `python3 scripts/closure_audit.py`.
