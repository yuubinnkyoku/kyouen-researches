# n11-34848 closure third-party xcheck (0147z lane, 2026-12-31)

Independent third-party xcheck of the published n11-34848 battery
CLOSURE (full-LOSS 62/62; 1803z lane 2026-12-30; closure commits
6ecedeb9 part 1 + 721444a8 part 2).

## Method

Scratch parser `xcheck_34848_closure.py` re-parses the published
artifacts from scratch (keys-34848.txt, costchild-verdict-34848.csv,
per-key gate/third/legal/done raws for all 62 keys, merged
raw-gate-passes.txt / raw-third.txt, raw-k18cal-gate.txt /
raw-k18cal-third.txt). NO kit scripts (audit_34848.py,
build_verdict_34848.py, merge_raw_34848.sh) are imported or executed;
every value is re-derived from the raw lines under the pinned-engine
row semantics.

All 257 fetched artifacts were verified git-blob-SHA-1-exact at fetch
time (0 mismatch, 0 missing).

## Checks

- X1 keyset: 62 keys; CSV keyset == keys keyset == per-key file sets
  (gate/third/legal/done each exactly 62, no dups).
- X2 gate structure: pp1-pp4 at 15M node-exact and result-uniform per
  key; INDET pp rows are budget-exact (nodes == budget); battery keys
  (150622, 623813) carry b1-b4 at 30M node-exact; gate legal == keys
  legal; lo/hi == keys lo/hi; stones == 5.
- X3 third structure: at every ladder rung the A-family and B-family
  rows are pair-identical (nodes, result, ttHits, ttOverwrites);
  non-final rungs are INDET runlimit:cap with budget-exact nodes
  (cap+1); the final rung is clean and resolved; legal fields match
  keys; quads == 95670 everywhere.
- X4 two-impl concordance: gate resolving result == third final result
  == 2 on all 62 keys.
- X5 LOSS-only: zero WIN (result=1) rows anywhere in gate/third/CSV/
  done; all verdicts LOSS(2).
- X6 CSV-raw consistency: per key, CSV key (lo:hi), legal, cap,
  verdict, nodes, third_verdict, third_nodes, third_cap, third_pair all
  re-derived from raws and equal.
- X7 k18cal pins: every gate replay row in raw-k18cal-gate.txt is
  result=2 nodes=2,794,769; every third row in raw-k18cal-third.txt is
  result=2 nodes=3,206,199 ttHits=1,825,665 ttOverwrites=66,792 clean.
- X8 per-key vs merged identity: the 256 gate replay tuples and 134
  third tuples (wall dropped) are exactly the union of the per-key
  files, order-independent, no extra or missing rows.
- X9 escalation bookkeeping: 3 third-escalation keys at 15M->30M
  (920694, 962184, 962220), 2 gate-battery keys at 30M (150622,
  623813), 1 deep third-escalation 30M->60M (623813, A60/B60 @60M
  clean LOSS(2) 31,482,003); CSV third_cap values agree (57 @15M,
  4 @30M, 1 @60M).
- X10 done markers and legal probes: capres == resolving cap, res15 ==
  15M gate result, legal probe value == keys legal, lo/hi match.

## Mutation tests (verifier has teeth)

- Flipping one gate node count in a per-key file (7193279 -> 7193280)
  fails X2 (pp node-exact), X6 (csv nodes), X8 (merged identity).
- Flipping the CSV verdict of row 1 (2 -> 1) fails X6 (csv verdict).

## Result

ALL CHECKS PASSED: PASS=3580 FAIL=0.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). This xcheck verifies
published-artifact consistency under the pinned-engine row semantics;
it does not re-run the engines. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right. Class-34848 closure remains adoption-pending
chain-owner adjudication.
