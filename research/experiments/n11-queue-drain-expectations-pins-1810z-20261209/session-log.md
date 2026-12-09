# Session log: 1810Z queue-drain expectations + r2182 pin (2026-12-09)

Long-lane session continuing after the 1815Z delta-census kit (commit
c8876500). No mount access (scheduled task); all work from published
repo data + the session-persistent local copies of the sha-pinned inputs.

Chronology (UTC):

- ~18:05Z re-derived the queue-drain arithmetic from the class planner:
  1016 55 rows / 16 measured / 39 remaining / all keys distinct; 9001,
  11426, 11779 each 59 rows / 0 measured / 4 keys covered via raw
  partners / 55 remaining. Confirmed 1016's 13 forward dup pairs have
  unmeasured partners (closeout measures first sides only, closes 0
  groups), so the closed-group decomposition is 49 + 4 (9001) + 5 (11426:
  4 backward + pair B via r7788) + 6 (11779: 4 backward + pairs A and C
  via r7904/r7931) = 64.
- ~18:05Z machine-verified against the 1445Z snapshot + ledger parts:
  all 12 backward-dup partner gate+third values MATCH the pins (a16cf405)
  exactly; zero ledger rows in all four class ranges; the six cross-pair
  rows and r2182 are snapshot-absent; ranks 3-5 classes have zero snapshot
  rows; all 56 INDET third markers are byte-identical to
  `0 30000001 30000000 indef`; r5397.done == `2 20536013 30000000`
  (the escalated space-marker form the r2182 gate pin cites); 1016's
  snapshot rows are exactly r2166-r2175.
- ~18:10Z authored the r2182 re-measurement prediction (gate
  `2 26230967 30000000` node-exact 4/4 obligation, sources: published
  reclaim claim 91936205 for pp1-3 + session-recorded pp4 with lost
  raws, disclosed; third INDET form pin, weaker evidence, disclosed).
- ~18:15Z wrote scripts/partner_recheck.py (34 checks) and
  scripts/queue_drain_expectations.py (19 checks), both BAD=0, both x2
  byte-identical; generated output/queue-drain-expectations.csv,
  output/partner-recheck.txt, verify/ logs + determinism check.
- ~18:2xZ published this kit + the research/log entry to main.
- ~18:3xZ ADDENDUM: indet_third_precedent.py (11 checks BAD=0, x2
  byte-identical) machine-closed the "does r2182's INDET third block the
  1016 closeout?" question from the sha-pinned snapshot + planner alone:
  all 20 (any) / 15 (final) classes carrying INDET-third rows are fully
  row+key-secured; 32 rows share r2182's exact FINAL profile (decisive
  gate + INDET third); 19 INDET thirds were later superseded by decisive
  re-measurements. First script draft misread multi-marker rows with a
  last-occurrence-only parser (37 vs 56); the published version checks
  both readings explicitly.
- ~18:4xZ ADDENDUM 2: scripts/drain_check.py -- a per-class stage checker
  for the next census (robust to other lanes), fixture-validated on
  baseline/COMPLETE/CORRUPT/STAGE1ONLY planners (all x2 byte-identical,
  corruption detected with exit 1). Also confirmed from the published
  verify_closeout_1016_v2.sh source that r2182's pinned profile ends as
  STATE TWO-IMPL-OPEN (not FAIL) and still counts toward S4's
  third-done=55, so the closeout pipeline tolerates it end-to-end.

Three script bugs were caught and fixed during bring-up (tuple-length and
str-vs-int cap comparison in P1; CRLF line endings in the generated CSV,
which the push connector normalizes to LF -- the script now emits LF so the
local and published blobs are byte-identical, verified by git blob SHA-1
2636c59d56a213563e9efa7a8aeb23b3a79f6d70 on both sides); all fixes are in
the published script, and the published verify logs are from the fixed
version only.

11x11 empty board: UNKNOWN. Verdicts NOT consumed.
