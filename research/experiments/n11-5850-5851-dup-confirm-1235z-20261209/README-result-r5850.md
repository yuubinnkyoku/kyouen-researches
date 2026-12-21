# r5850(14165) == r5906(14168) dup closure CONFIRMED (result edition)

Appended 2026-12-09 ~13:21Z to the script-first kit (8d2ca6ac). The 14165
driver reached r5850 at 13:17:32Z, closed it at 13:20:41Z, and the published
verifier was run twice immediately after r5850.third.done appeared.

## Driver primary (14165 lane, r5850, key 1152921504606847008:67174402, legal 104)

- gate: 15M 4/4 node-exact **LOSS(2) @ 11,864,790** (13:19:15Z), no escalation
- third: A/B pair node-identical **LOSS(2) @ 13,945,250 @ 15M**
  (13:20:41Z, `2 13945250 15000000 pair-identical`)

Both values byte-match the kit's pinned predictions (preregistered
08:52:00Z, BEFORE the driver reached the row) and the 14168-side r5906
primary raws (gate `2 11864790 15000000`, third `2 13945250 15000000
pair-identical`).

## Verification

`verify_dup_closure3.sh` (24 checks, H1-H12): two runs, byte-identical
(sha256 of run1 see MANIFEST-sha256):

```
SUMMARY WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0
VERIFY_DUPCLOSURE3_OK=24 BAD=0
```

Checks cover: worklist pin sha + row identity; input CSV sha equality
across lanes (66bf7d55...); third_impl.js pin equality across lanes
(08ea958f...); pinned prediction text; r5850/r5906 .done equality;
15M replay-line equality cross-lane; r5850/r5906 .third.done equality;
third A/B pair identity within each lane; third A and B cross-lane
identity (fields 1-8,10-, wall excluded); lane log line pins; gate pass
stderr empty. Result-code deviation would be a WIN/LOSS conflict (none);
node-count deviation would be a node-exact violation (none).

## Census effect

closed dup-key groups +1 (r5850==r5906) at the next census gather.

## Epistemic status

11x11 empty board remains UNKNOWN. Row verdicts are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner; nodes are df-pn
bookkeeping. check.py/build.py not executed in this sandbox (repo checkout
not present, disclosed per convention).
