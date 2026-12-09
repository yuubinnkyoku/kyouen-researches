# 2026-12-09 n11 dup-group supplement (0707Z, third session)

Fresh re-run of the pinned verify_dup_groups.py (dup-group kit
_dup-verify-8583-14170-20261209) at 07:07Z detected two state transitions
versus the 06:55Z re-parse publication. This supplement
(supplement-dupgroups-0707z.py, 2 runs byte-identical, 16/16 PASS,
SUPPLEMENT_BAD=0) verifies both from primary raws, read-only.

## S1: r5947(14170)==r597(13758) — upgraded to FULLY-VERIFIED dup pair

The pinned PRED line flipped from obligation-open to prediction-now-verified
(the 14170 lane measured r5947 since the 06:55Z re-parse). Full pair check
at the r6409==r1898 standard:

- worklist key 1152922604118474784:68719476738 identical (legal 94)
- gate 4/4 node-exact on BOTH lanes, independent drivers: LOSS(2)
  @12,769,284 @15M ('2 12769284 15000000' both sides)
- 14170 third: LOSS(2) @15,109,428 @30M, A/B pair-identical on fields
  1-8,10- (wall 106.12/104.41 excluded), clean
- 13758 is a gate-only pin (no third raws, no third obligation)

New closed dup group candidate for the next census (with
r6378==r1694, r6379==r1780, r5929==r1278, r6409==r1898).

## S2: r5969(14170)==r2779(14171) — obligation FLIPPED to the 14170 side

The pinned script's no-obligation line for this pair now FAILs: the 14171
lane has measured r2779 (gate LOSS(2) @7,147,849 @15M, 4/4 pp raws
re-derived node-exact from primary raws; third not yet done). r5969 on
the 14170 side is still unmeasured, so the node-exact reproduction
obligation is now OPEN for the 14170 lane: r5969 must reproduce gate
'2 7147849 15000000' node-exactly (r1717 precedent). Census/kit text
should record this flip; the pinned script's no-obligation line is
obsolete.

## Unchanged remaining open obligations (re-stated)

- r5960(14170): partner 14161 r5794 '2 11227634 15000000' (+third '2
  13241289 15000000 pair-identical')
- r5967(14170): partner 14168 r5910 '2 14766033 15000000' (+third '2
  17614366 30000000 pair-identical')
- r5954(14170): partner 14103 r649 '1 4207891 15000000' (gate-only pin)

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (14170, 14171, 13758,
14161, 14168, 14103 included) are UNKNOWN at all times. No verdict
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
chain-owner only; nodes are df-pn bookkeeping, not win/loss distance.
check.py / build.py not run (no repo checkout; customary disclosure).
User's computer unreachable (scheduled task run).
