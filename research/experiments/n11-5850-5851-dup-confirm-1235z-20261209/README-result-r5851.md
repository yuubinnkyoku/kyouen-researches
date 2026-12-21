# r5851(14165) == r2775(14171) dup closure CONFIRMED (result edition)

Appended 2026-12-09 ~13:23Z to the script-first kit (8d2ca6ac). The 14165
driver reached r5851 at 13:20:41Z, closed it at 13:22:05Z, and the published
verifier was run twice immediately after r5851.third.done appeared.

## Driver primary (14165 lane, r5851, key 1152921504606847008:70368744243202, legal 98)

- gate: 15M 4/4 node-exact **WIN(1) @ 5,114,744** (13:21:23Z), no escalation
- third: A/B pair node-identical **WIN(1) @ 5,988,723 @ 15M**
  (13:22:05Z, `1 5988723 15000000 pair-identical`)

Both values byte-match the kit's pinned predictions (preregistered
08:52:00Z, BEFORE the driver reached the row) and the 14171-side r2775
primary raws (gate `1 5114744 15000000`, third `1 5988723 15000000
pair-identical`). This is the second WIN(1) dup closure in the 14165 tail
(after r5844==r5791), i.e. an independent two-implementation reproduction
of a WIN verdict at 15M cap with no escalation.

## Verification

`verify_dup_closure4.sh` (24 checks, J1-J12): two runs, byte-identical
(sha256 of run1 see MANIFEST-r5851-result.txt):

```
SUMMARY WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0
VERIFY_DUPCLOSURE4_OK=24 BAD=0
```

Checks cover: worklist pin sha + row identity; input CSV sha equality
across lanes (b639412e...); third_impl.js pin equality across lanes
(08ea958f...); pinned prediction text; r5851/r2775 .done equality; 15M
replay-line equality cross-lane; r5851/r2775 .third.done equality; third A/B
pair identity within each lane; third A and B cross-lane identity (fields
1-8,10-, wall excluded); lane log line pins; gate pass stderr empty.

## Census effect

closed dup-key groups +1 (r5851==r2775) at the next census gather (stacks
with r5850==r5906 confirmed minutes earlier, 9b7ae4d2).

## Epistemic status

11x11 empty board remains UNKNOWN. Row verdicts are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner; nodes are df-pn
bookkeeping. check.py/build.py not executed in this sandbox (repo checkout
not present, disclosed per convention).
