# r5853(14165) == r5964(14170) reverse dup closure: third-party verify script (PRE-COMPLETION, script-first)

Published 2026-12-09 ~13:10Z, BEFORE the 14165 driver reaches r5853
(driver position at publish time: r5848 gate decisive at 13:07:49Z; queue
r5848-r5853 remains). Fifth script of the dup cross-check kit family
(siblings: 62d8760f r5969==r2779, 8d2ca6ac r5850==r5906 + r5851==r2775).

## Why this obligation exists

The 14165 lane's preregistered dup-partner pin file
(`dup-partner-predictions.txt`, pinned 08:52:00Z) lists r5853 == r5964 as OPEN:
"partner unmeasured at pin time. Whichever lane measures first creates the
reproduction obligation for the other." The 14170 lane measured r5964 first
(15M 4/4 INDET -> 30M escalation, decisive at 11:09:08Z), so the 14165 driver
reaching r5853 discharges the reverse obligation. Owner reverse prereg
41902921 (check-r5853-dup.py f181dcc5) states the same expectation; the
owner's python verifier cannot execute in this sandbox, so this kit is an
independent bash second implementation, consistent with the r5966 battery
bash cross-check precedent (68cdae61).

## Pinned expectations (from r5964 primary raws, read byte-exact)

- worklist rows identical: `483946,1152921504606847008,68719542274,104`
- input CSV sha256 (both lanes byte-identical):
  `c2e9784c12b1445c76afb4d07146a5a3ce430276e529e2c2364f7d012a7f2473`
- third_impl.js pin (both lanes): `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
- gate: 15M 4/4 INDET (nodes==budget) -> 30M 4/4 node-exact
  `replay,0,5,104,0,30000000,2,28217209,1152921504606847008,68719542274`
  -> r5853.done = `2 28217209 30000000`
- third: INDET protocol (single A run per cap, no B, no pair claim):
  - third.A.15000000: result=0, nodes=15000001 (cap+1), visited=7536422,
    ttOverwrites=10805688
  - third.A.30000000: result=0, nodes=30000001 (cap+1), visited=14942236,
    ttOverwrites=25805688
  -> r5853.third.done = `0 30000001 30000000 indef`
- cross-lane identity excludes third-line id (field 2: 5853 vs 5964) and wall
  (field 9); replay id is 0 in both lanes so full line comparison is exact.

## What the script checks (33 checks)

K1 worklist pin sha; K2 worklist row identity; K3 input CSV sha equality +
known pin; K4 third_impl pin + cross-lane equality; K5 OPEN-section pin text;
K6 partner primary (.done/.third.done); K7/K8 14165 .done/.third.done +
cross-lane equality; K9 15M INDET replay lines both lanes + cross; K10 30M
decisive replay lines both lanes + cross; K11 third.A lines both caps
cross-lane + exact shape; K12/K13 no third.B artifacts (INDET protocol);
K14 14165 log lines (escalation, 30M node-exact, third INDET); K15 partner
log lines; K16 gate pass stderr empty (both caps, both lanes).

## Dry run at publish time (partner side only)

`output/dup5-dryrun1.txt` / `dup5-dryrun2.txt` (byte-identical, sha256 of
run1 `69f6191c9a12100a25e30ed6059c8ee7187bd8f7d43563e0f45f8224ef9419d7`):
all 18 partner-side / structural checks PASS (K1-K6, K9b, K10b, K12, K13,
K15, K16); the 15 r5853-side checks FAIL with empty values because the driver
has not reached r5853 yet, exactly as expected pre-completion
(VERIFY_DUPCLOSURE5_OK=18 BAD=15). After r5853 completes, two full runs must
yield VERIFY_DUPCLOSURE5_OK=33 BAD=0 byte-identical; result-code deviation
(1 vs 2) = WIN/LOSS conflict -> immediate report, no merge.

## Epistemic status

11x11 empty board remains UNKNOWN. All row verdicts here are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner only; nodes are
df-pn bookkeeping, not depth or distance. Script-only publication: no
check.py/build.py execution in this sandbox (repo checkout not present,
disclosed per convention).
