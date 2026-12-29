# n11-34849 closure xcheck (1418z lane, 2026-12-29 14:20-14:55Z)

Independent third-party xcheck of the published n11-34849 battery
BATTERY COMPLETE closure (full-LOSS 62/62, WIN 0; ck35 closure
commit 5a159fcb, 0909z lane 2026-12-29 09:31Z; kit
research/experiments/n11-34849-battery-0020z-20261228). Follows the
xcheck_26781_closure.py precedent (0158z lane): a scratch parser
re-parses the published artifacts from scratch; NO kit scripts
(merge_raw_34849.sh / build_verdict_34849.py / audit_34849.py)
are imported or executed.

## Difference from the 26781 closure xcheck
No merged raw-gate-passes.txt / raw-third.txt was published on
main for 34849 (the closure message cites "merge_raw 252g/126t"
as a pipeline step). merge_raw_34849.sh concatenates the per-key
gate/third files in keys-34849.txt order, so this xcheck bridges
ALL 62x4 per-key raw files and re-derives the merge itself (X11
reconstruction cross-checks the claimed 252g/126t row counts).
This is a strictly stronger check than merged-file parsing: the
per-key artifacts are the primary evidence.

## Checked artifacts (fetched from main, git blob SHA verified at
fetch time, byte-exact; 250/250 raw files blob-SHA-1-exact)
- input/keys-34849.txt  blob 0d9cb6ff4bdcfbb4438a4c4e6e369fe82ca93465
- output/costchild-verdict-34849.csv  blob 863a653233a03b45053142a87c739d84353d1806
  (5,985 bytes, CRLF; the get_file_contents text path returns an
  LF-normalized copy, 63 \r bytes restored and sha1-verified before
  the run)
- output/raw/gate-{kid}.txt / third-{kid}.txt / legal-{kid}.txt /
  done-{kid}.txt for all 62 kids (248 files, each blob-exact vs the
  main listing)
- output/raw/raw-k18cal-gate.txt (30 replay rows) /
  raw-k18cal-third.txt (15 third rows), blob-exact

## Checks (X1..X11, fail-closed, 2949 checks)
- X1 keyset integrity: 62 keys, unique kids, CSV covers exactly
  the keyset, legal and key string agree keys vs CSV.
- X2 gate structure: per kid exactly 4 fresh-cold pp passes @15M
  node-exact; 15M INDET -> b1-b4 @30M node-exact (894313 only);
  no duplicate (kid,cap,tag); every row id=0, stones=5,
  legal==keyset, is_or=0, budget==cap, lo/hi==key; total 252 rows.
- X3 third structure: A/B pair-identical on every field except
  wall_s at the gate resolving cap; third INDET at cap ->
  A30/B30 @30M pair-identical clean (117154 only); resolving
  status clean; total 126 rows.
- X4 two-impl concordance: resolving gate result == resolving
  third result == 2 on all 62 keys.
- X5 LOSS-only invariant: zero result=1 rows in all per-key raws;
  all 62 CSV verdicts and third_verdicts == 2.
- X6 CSV-raw consistency: CSV cap == gate resolving cap (== done
  capres); verdict/nodes == gate resolving pass; third_verdict /
  third_nodes / third_cap == third resolving rows; third_pair ==
  identical on all rows.
- X7 k18cal pins: every raw-k18cal-gate replay row node-exact
  2,794,769 result=2 (30 rows); every raw-k18cal-third row
  3,206,199 / ttHits 1,825,665 / ttOverwrites=66792 / clean
  (15 rows).
- X8 done markers: 62 present; capres == gate resolving cap;
  res15 == the 15M pp result (2 standard, 0 for the 894313 gate
  battery).
- X9 legal probes: 62 present; probe legal count == keyset legal;
  probe lo/hi == key.
- X10 escalation bookkeeping: exactly 1 gate-battery key (894313:
  15M pp1-pp4 INDET budget-exact -> b1-b4 @30M node-exact LOSS(2)
  16,189,357, third A/B @30M pair-identical LOSS(2) 19,550,296
  concordant) and exactly 1 third-escalation key (117154: gate
  resolves @15M LOSS(2) 12,602,932, third A/B @15M INDET
  runlimit:cap pair-identical -> A30/B30 @30M LOSS(2) 15,062,953
  pair-identical clean, third_cap=30000000).
- X11 merge reconstruction: concatenating the per-key files in
  keys order yields 252 gate rows / 126 third rows, matching the
  closure message claim; CSV rowcount == 62.

## Result
ALL CHECKS PASSED: PASS=2949 FAIL=0
(output/xcheck-34849-closure.log). The published closure
structure (62/62 full-LOSS, two-impl concordant on every key,
894313 gate-battery + 117154 third-escalation accepted records,
k18cal pins intact) is independently reproduced from the
published per-key raws.

Epistemic note: this xcheck verifies the published artifacts'
internal consistency and their agreement with the pinned-engine
row semantics; it does not re-run the engines. 11x11 empty board
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.
