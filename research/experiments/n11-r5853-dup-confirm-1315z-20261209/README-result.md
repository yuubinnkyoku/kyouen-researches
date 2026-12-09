# r5853(14165) == r5964(14170) reverse dup closure CONFIRMED (result edition)

Appended 2026-12-09 ~13:36Z to the script-first kit (7f30a005). The 14165
driver reached r5853 at 13:26:51Z as the FINAL row of the lane, closed its
gate at 13:33:15Z and its third at 13:35:31Z (LANE14165_DONE immediately
after), and the published verifier was run twice right after
r5853.third.done appeared.

## Driver primary (14165 lane, r5853, key 1152921504606847008:68719542274, legal 104)

- gate: 15M 4/4 INDET (nodes==budget) -> 30M escalation -> 30M 4/4
  node-exact **LOSS(2) @ 28,217,209** (13:33:15Z)
- third: INDET protocol (single A run per cap, no B, no pair claim):
  - third.A.15000000: result=0, nodes=15,000,001 (cap+1), visited=7,536,422,
    ttOverwrites=10,805,688, runlimit:cap
  - third.A.30000000: result=0, nodes=30,000,001 (cap+1), visited=14,942,236,
    ttOverwrites=25,805,688, runlimit:cap
  - r5853.third.done = `0 30000001 30000000 indef` (13:35:31Z)

Every value byte-matches the 14170-side r5964 primary raws (gate
`2 28217209 30000000`, third `0 30000001 30000000 indef`, same visited and
ttOverwrites on both third.A caps) and the owner's reverse prereg 41902921.
The 15M INDET replay lines are field-identical cross-lane (wall excluded by
design). r5853 is TWO-IMPL-OPEN: gate decisive LOSS(2) @30M, third indef
@30M -> external 60M battery obligation transferred to the lane owner
(same family as r5840/r5849/r5964/r5965/r5966).

## Verification

`verify_dup_closure5.sh` (33 checks, K1-K16): two runs, byte-identical
(sha256 see MANIFEST-r5853-result.txt):

```
SUMMARY WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0
VERIFY_DUPCLOSURE5_OK=33 BAD=0
```

This is the bash second implementation of the owner's python verifier
(f181dcc5, not executable in this sandbox); checks cover worklist pin +
row identity, input CSV sha equality (c2e9784c...), third_impl.js pin
equality across lanes, OPEN-section pin text, both .done and .third.done
cross-lane equality, 15M INDET and 30M decisive replay-line cross-lane
equality, third.A line cross-lane identity at both caps (id/wall excluded),
absence of third.B artifacts (INDET protocol), lane log pins on both lanes,
and empty gate-pass stderr on both lanes.

## Census effect

closed dup-key groups +1 (r5853==r5964) at the next census gather (stacks
with r5850==r5906 and r5851==r2775 confirmed this session, 9b7ae4d2 /
726461f4). All three pending dup obligations of class 14165 are now
discharged; the class's dup surface is fully closed (see the string-key
audit, f477d058).

## Epistemic status

11x11 empty board remains UNKNOWN. Row verdicts are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner; nodes are df-pn
bookkeeping. check.py/build.py not executed in this sandbox (repo checkout
not present, disclosed per convention).
