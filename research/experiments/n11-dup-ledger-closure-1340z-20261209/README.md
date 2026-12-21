# dup-obligation ledger CLOSURE: PENDING 4 -> 0 (bash second-implementation re-check)

2026-12-09 ~13:40Z third-party session. The 1235Z consolidated ledger
(bdeabaff, dup_ledger_check.py, LEDGER_CONFIRMED=7 PENDING=0... at the time
PENDING=4) listed four pending dup obligations: r5969, r5850, r5851, r5853.
All four have since been closed and machine-verified by dedicated kits.
The owner's ledger script is python (not executable in this sandbox), so
this kit re-derives the four closures from primary raws in one bash pass,
giving a single artifact that pins the ledger's terminal state.

## Result

`verify_ledger_closure.sh` (20 checks, Z1-Z6), two runs byte-identical
(run1 sha256 de871c50fb471852d9a70d2a37234add30b3db1b09687df3c5d2a2597c73a607):

```
LEDGER_CONFIRMED=11 PENDING=0 (7 at 1235Z + r5969 47aaaa06 + r5850 9b7ae4d2 + r5851 726461f4 + r5853 e05420c4)
SUMMARY WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0
VERIFY_LEDGERCLOSURE_OK=20 BAD=0
```

## The four closures (all cross-lane byte-exact, both directions)

| obligation | 14165/14170 side | partner side | confirmation kit |
|---|---|---|---|
| r5969 == r2779 | gate `2 7147849 15000000` + third `2 8417208 15000000 pair-identical` | r2779 (14171) identical | 62d8760f script + 47aaaa06 result (VERIFY_DUPCLOSURE2_OK=24) |
| r5850 == r5906 | gate `2 11864790 15000000` + third `2 13945250 15000000 pair-identical` | r5906 (14168) identical | 8d2ca6ac script + 9b7ae4d2 result (VERIFY_DUPCLOSURE3_OK=24) |
| r5851 == r2775 | gate `1 5114744 15000000` + third `1 5988723 15000000 pair-identical` | r2775 (14171) identical | 8d2ca6ac script + 726461f4 result (VERIFY_DUPCLOSURE4_OK=24) |
| r5853 == r5964 | gate `2 28217209 30000000` + third `0 30000001 30000000 indef` | r5964 (14170) identical | 7f30a005 script + e05420c4 result (VERIFY_DUPCLOSURE5_OK=33) |

Two-impl agreement checks (Z6) confirm gate and third result codes match on
the three decisive-gate obligations; r5853's third is indef by protocol
(single A run, no pair claim), matching its partner exactly.

## Scope note

This covers the 11 OBLIGATIONS PINNED IN THE 1235Z LEDGER (the 14165/14170
dup surface). The full class-14165 dup-key surface (7 keys) was separately
audited string-key-exact with zero undeclared obligations (f477d058); the
14170 side's backfield pins (r5929/r5947/r5954) were re-verified in the
12:2xZ session (see KNOWLEDGE.md). Closed dup-key groups at the next
census: 46 -> 49 expected (r5850, r5851, r5853).

## Epistemic status

11x11 empty board remains UNKNOWN. Row verdicts are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner; nodes are df-pn
bookkeeping. check.py/build.py not executed in this sandbox (repo checkout
not present, disclosed per convention).
