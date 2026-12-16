# n11 backward-side dup inventory (0840z long-lane session, 2026-12-16)

Machine-verified factual inventory of the BACKWARD-side dup groups of the
pinned probe worklist — the structural leftovers observed by the 0910z
session after the post-b33 forward-side obligation set became EMPTY
(185th lane harvest + r26286 battery, both third-party-xchecked by the
0840z session this hour).

Kit: `research/experiments/n11-backward-dup-inventory-0840z-20261216/`
(scripts 1 + output 4 + evidence 1 + README + MANIFEST-sha256).

**This is a factual inventory only. Whether the 18 early rows carry
reproduction obligations (the mirror of the forward same-cap qualifying
criterion), and whether/how to measure them, is the chain-owner's call.
No adjudication is made here.**

## Method

`scripts/backward_inventory.py` (primary sources only: pinned worklist
sha256 202992f5..., whole-mount marker walk, .done/.third.done raws via
walk paths) partitions the 3,597 dup-key groups of the worklist:

- forward leftovers (unmeasured member with id > min(measured ids)):
  **0 groups / 0 rows** — consistent with x5_empty_closeout (post-b33
  forward-side obligation set EMPTY)
- closed groups (all members measured): **309**
- groups with no measured member at all: **3,270**
- backward leftovers (unmeasured member with id < max(measured ids)):
  **18 groups / 18 unmeasured early rows**

BACKWARD_INVENTORY_OK checks=25 BAD=0, 3 runs byte-identical
(sha256 2cbd9327...).

## The 18 backward groups (output/backward-inventory.tsv)

Every group has exactly 1 measured partner and exactly 1 unmeasured
early row; every partner has BOTH gate (4-pass node-exact by lane
assembly) and third (pair-identical) measured:

| early row (class) | partner | key | gate pin | third pin |
|---|---|---|---|---|
| r6 (16930) | r2065 | 1152921504673955840:66624 | 1@6,965,914@15M | 1@8,082,110@15M |
| r24 (16930) | r2010 | 1152921504875286528:272 | 1@4,030,154@15M | 1@4,624,143@15M |
| r26 (16930) | r924 | 1152921573594759168:272 | 2@2,989,035@15M | 2@3,365,088@15M |
| r55 (23964) | r2050 | 1152991873351025664:69793218560 | 1@16,040,073@30M | 1@19,094,532@30M |
| r66 (23964) | r960 | 1157425104234217473:269484032 | 2@4,035,626@15M | 2@4,662,861@15M |
| r73 (23964) | r2107 | 1157425172953694209:268435456 | 2@5,491,948@15M | 2@6,311,624@15M |
| r77 (23964) | r2164 | 1157425104234221569:268435456 | 2@5,830,083@15M | 2@6,901,850@15M |
| r140 (2634) | r5390 | 4035225266258247680:0 | 2@2,237,400@15M | 2@2,535,639@15M |
| r178 (2634) | r5391 | 10448914085452972032:128 | 1@8,120,312@15M | 1@9,415,663@15M |
| r299 (8106) | r762 | 1152926194711199744:0 | 2@4,864,344@15M | 2@5,635,248@15M |
| r350 (5830) | r2317 | 4035788216077389824:0 | 1@9,505,485@15M | 1@11,092,888@15M |
| r351 (5830) | r7027 | 1729945206864740352:128 | 1@10,602,098@15M | 1@12,400,367@15M |
| r360 (5830) | r5412 | 4035788216077451264:0 | 1@4,696,491@15M | 1@5,381,814@15M |
| r384 (5830) | r5445 | 3531385057811890176:128 | 1@4,195,689@15M | 1@4,837,724@15M |
| r408 (16131) | r2810 | 1154047404513693697:64 | 2@4,792,945@15M | 2@5,579,896@15M |
| r409 (16131) | r2834 | 1153202979583558656:68719476992 | 2@7,268,155@15M | 2@8,357,488@15M |
| r487 (5687) | r5442 | 4035225266124029984:0 | 2@4,064,038@15M | 2@4,710,499@15M |
| r491 (5687) | r5443 | 1189513251579232256:129 | 1@6,661,476@15M | 1@7,765,865@15M |

Observations (factual, no adjudication):
- The 18 early rows fall in only 7 classes: 16930 (r6/r24/r26), 23964
  (r55/r66/r73/r77), 2634 (r140/r178), 5830 (r350/r351/r360/r384),
  16131 (r408/r409), 5687 (r487/r491), 8106 (r299) — all early classes.
- Every partner's third is pair-identical at its cap, so a hypothetical
  backward reproduction pin would be fully specified for all 18 rows
  (gate + third, same-cap for 17 of 18; r2050's group is 30M both).
- The 0910z observation ("~18 dup groups, early rows
  r6/r24/r26/r55/r66/r73/r77/r140/r178/r299...") is confirmed and
  completed: exactly 18, all named rows present, 8 additional
  (r350/r351/r360/r384/r408/r409/r487/r491).

## Epistemic status

- **11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed; all
  rows adoption-pending scratch; result=1/2 are per-row df-pn gate
  results, NOT board verdicts; WIN/LOSS adjudication chain-owner only.
- The forward-side criterion and its EMPTY state are unchanged; this kit
  adds no new obligations and adjudicates nothing.
- check.py/build.py not run (no repo checkout; n11-lane convention). PC
  unreachable (scheduled task); mount used read-only.
