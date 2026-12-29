# n11-10897 terminal xcheck (1418z lane, 2026-12-29 14:40-15:05Z)

Independent third-party xcheck of the published n11-10897 battery
TERMINAL state (STOP_AT_WIN, 29/63 = 28 LOSS(2) + 1 WIN(1)
candidate 383911; ck15 TERMINAL commit 0d30d5af, 1050z lane
2026-12-29 12:18Z; kit
research/experiments/n11-10897-battery-1910z-20261228). Follows
the xcheck_26781_closure.py / xcheck_34849_closure.py precedent:
a scratch parser re-parses the published artifacts from scratch;
NO kit scripts (merge_raw_10897.sh / build_verdict_10897.py /
audit_10897.py) are imported or executed.

Complements the 1230z lane's n11-383911-win-xcheck-1245z kit
(commit 93ed1381), which cold-reproduced the 383911 WIN(1)
candidate at the engine level (8/8 checks). This xcheck verifies
the TERMINAL artifact set as published: the 29-row verdict CSV
against ALL per-key raws, the STOP_AT_WIN marker semantics, and
the escalation bookkeeping.

## Checked artifacts (fetched from main, git blob SHA verified at
fetch time, byte-exact; 120/120 raw files blob-SHA-1-exact)
- input/keys-10897.txt  (63 keys)
- output/costchild-verdict-10897.csv  blob afd992e798af0c46ea193f726d13bd7594af8b67
  (2,662 bytes, CRLF; get_file_contents returns an LF-normalized
  copy, 30 \r bytes restored and sha1-verified before the run)
- output/raw/gate-{kid}.txt / third-{kid}.txt / legal-{kid}.txt /
  done-{kid}.txt for all 29 done kids (116 files, blob-exact)
- output/raw/raw-k18cal-gate.txt (20 replay rows) /
  raw-k18cal-third.txt (10 third rows), blob-exact
- output/raw/stop-first-win.txt  ("STOP_FIRST_WIN 383911 11:26:36Z")

## Checks (X1..X12, fail-closed, 1430 checks)
- X1 keyset: 63 keys, unique; the 29 done kids are exactly the
  CSV row set and a subset of the keyset; legal/key agree.
- X2 gate structure: 4/4 fresh-cold pp @15M node-exact per done
  key; 15M INDET -> b1-b4 @30M node-exact (383885, 383893 only);
  row fields id=0/stones=5/legal==keyset/is_or=0/budget==cap/
  lo-hi==key; total 124 rows.
- X3 third structure: A/B pair-identical (all fields except
  wall_s) at the gate resolving cap; INDET -> A30/B30 @30M
  pair-identical clean (383894, 383905 only); total 62 rows.
- X4 two-impl concordance: gate result == third result on all 29.
- X5 verdict distribution: WIN(1) rows exist ONLY on 383911; the
  other 28 keys all resolve LOSS(2); CSV verdicts 28x2 + 1x1.
- X6 CSV-raw consistency: cap/verdict/nodes/third_verdict/
  third_nodes/third_cap/third_pair all match the raws.
- X7 k18cal pins: 20 gate rows node-exact 2,794,769 result=2;
  10 third rows 3,206,199 / 1,825,665 / 66,792 clean.
- X8 done markers: 29 present; capres == gate resolving cap;
  res15 == 15M pp result (2 standard, 0 for the two 30M gate
  batteries, 1 for 383911).
- X9 legal probes: 29 present; legal count and lo/hi agree.
- X10 STOP_AT_WIN semantics: stop-first-win.txt names 383911 at
  11:26:36Z, identical to the 383911 done-marker timestamp; the
  done set is exactly the 29 CSV kids.
- X11 escalation bookkeeping: exactly 2 gate-battery keys (383885
  b1-b4 @30M LOSS(2) 19,073,438; 383893 b1-b4 @30M LOSS(2)
  20,627,407) and exactly 2 third-escalation keys (383894 A30/B30
  @30M LOSS(2) 16,358,962; 383905 A30/B30 @30M LOSS(2) 15,291,539),
  all concordant.
- X12 WIN-candidate integrity: 383911 resolves WIN(1) at 15M in
  BOTH implementations, third pair-identical clean, nodes
  strictly under budget (gate 6,310,603 < 15,000,000; third
  7,289,056 < 15,000,001) - a true resolution, not budget
  exhaustion; CSV row verdict=1 / third_verdict=1 /
  third_cap=15000000 / third_pair=identical.

## Result
ALL CHECKS PASSED: PASS=1430 FAIL=0
(output/xcheck-10897-terminal.log). The published TERMINAL
structure (29/63 = 28 LOSS(2) + 1 WIN(1) candidate, two-impl
concordant on every done key, 383911 a true sub-budget WIN(1)
resolution in both implementations, STOP_AT_WIN marker exactly
matching the done-marker timestamp) is independently reproduced
from the published raws. The 34 unmeasured keys remain unmeasured
(STOP_AT_WIN terminal; no done markers, no CSV rows).

Epistemic note: this xcheck verifies the published artifacts'
internal consistency and their agreement with the pinned-engine
row semantics; it does not re-run the engines (the engine-level
cold reproduction of 383911 is the separate 1245z kit). 11x11
empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. The 383911 WIN(1) row remains an
adjudication-pending candidate.
