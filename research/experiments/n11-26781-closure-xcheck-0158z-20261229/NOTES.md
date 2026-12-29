# n11-26781 closure xcheck (0158z lane, 2026-12-29 02:30-02:40Z)

Independent third-party xcheck of the published n11-26781 battery
TERMINAL CLOSURE (full-LOSS 62/62; closure commit 2a7e4dee +
corrigendum 903acbb8 + closure docs af03161a; 2136z lane
2026-12-28 22:19-22:21Z). Follows the xcheck_29762_closure.py /
xcheck_8459 precedent: a scratch parser re-parses the published
artifacts from scratch; NO kit scripts (audit_26781.py /
build_verdict_26781.py / merge_raw_26781.sh) are imported or
executed.

## Checked artifacts (fetched from main, git blob SHA verified at
fetch time, byte-exact)
- input/keys-26781.txt  blob e01c65bda4e1716f3595f5a9f7c16486bf758737
- output/costchild-verdict-26781.csv  blob 312b8e30ae71f1bf715e04409b2f32290f3ff082
- output/raw/raw-gate-passes.txt  blob b2ae772666fa7f4d09c865a6fec6aac05af5a1c8
  (post-corrigendum full file, 96,096 bytes / 264 replay rows)
- output/raw/raw-third.txt  blob baef31b790ffe1e67a1b5986eaea76db1553039a
- output/raw/gate-810161.txt  blob 82784532740b7f26acf0f0d82652497657ff8416
- output/raw/third-810161.txt  blob 14a7e973b5d29258bc0e940fcca01f8cf012b4aa
- output/raw/raw-k18cal-gate.txt  blob 9301a939fb466e057ba1b871059c6a5ed4e08a8f
- output/raw/raw-k18cal-third.txt  blob b52784022a477eabc7c0641489ca2634f714508b
- claim.md (closure addendum)  blob 8d57e04c5f4c632f9bb3255c977274ab0e70484c
- README.md  blob f79952180ebc8bd68512db6fef90c07c2d237554

## Checks (X1..X9, fail-closed, 1024 checks)
- X1 keyset integrity: 62 keys, unique kids, CSV covers exactly
  the keyset, legal agrees keys vs CSV.
- X2 gate structure: per kid exactly 4 fresh-cold pp passes @15M
  node-exact; 15M INDET -> b1-b4 @30M node-exact; 30M INDET ->
  c1-c4 @60M node-exact (810161 only); no duplicate (kid,cap,tag)
  replay rows; merged gate replay row count == 264; gate legal ==
  keyset legal on every row.
- X3 third structure: A/B pair-identical on every field except tag
  and wall_s at the resolving cap; third INDET at cap ->
  A30/B30 @30M pair-identical; 810161 ladder A/B+A30/B30 @30M
  INDET runlimit:cap -> A60/B60 @60M INDET runlimit:cap ->
  A100/B100 @100M result=2 pair-identical clean nodes=65,071,618;
  merged third row count == 134.
- X4 two-impl concordance: resolving gate result == resolving
  third result == 2 on all 62 keys.
- X5 LOSS-only invariant: zero result=1 rows in merged gate and
  third raws; all 62 CSV verdicts == 2.
- X6 CSV-raw consistency: CSV nodes == gate nodes at the resolving
  cap; third_nodes == third A nodes; third_cap matches; third_pair
  == identical on all rows.
- X7 k18cal pins: every raw-k18cal-gate replay row node-exact
  2,794,769 result=2; every raw-k18cal-third row 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 / clean.
- X8 810161 per-key file vs merged: the replay/third field tuples
  in gate-810161.txt / third-810161.txt appear identically in the
  merged raws (merge is a pure concatenation; wall_s excluded on
  the third side).
- X9 escalation bookkeeping: exactly 2 third-escalation keys
  besides 810161 (537830, 789459), both accepted records
  (A30/B30 pair-identical, A30 result == gate result).

## Result
ALL CHECKS PASSED: PASS=1024 FAIL=0 (output/xcheck.stdout.txt).
The published closure structure (62/62 full-LOSS, two-impl
concordant, 810161 gate60 c1-c4 LOSS(2) node-exact 53,357,376 +
third100 A100/B100 LOSS(2) pair-identical 65,071,618) is
independently reproduced from the published raws. The corrigendum
903acbb8 (truncated raw-gate-passes.txt in 2a7e4dee) is confirmed
fixed: the merged file on main is the full 264-row version.

Epistemic note: this xcheck verifies the published artifacts'
internal consistency and their agreement with the pinned-engine
row semantics; it does not re-run the engines. 11x11 empty board
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.
