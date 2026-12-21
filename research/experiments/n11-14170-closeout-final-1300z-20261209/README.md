# n11 14170 FULL-CLASS closeout FINAL edition (LANE14170_DONE 12:55:58Z)

The 14170 lane (178th host, class 14170, probe worklist rows
r5912-r5969, 58 rows) completed its queue at 2026-12-09 12:55:58Z
under the 12:43Z reclaim relaunch (claim: research/log/
2026-12-09-n11-lane-reclaim-14165-14170-r5966battery-1245z.md).
This kit re-runs the published generic structural cross-check
(verify_closeout_14170.sh, byte-identical copy of the 1245Z
PRE-COMPLETION edition script, git blob 66910e0560ca3b0c9a087a08bda64e4ffe32ffb5)
over the COMPLETE lane output.

RESULT: **CLOSEOUT14170_OK=570 BAD=0, 2 runs byte-identical**
(sha256 run1 == run2). Final row states, machine-derived from
primary raws:

- 50 CLOSED (gate 4/4 node-exact + third pair node-identical, two-impl
  agreement; 9 WIN(1) / 41 LOSS(2) by gate verdict)
- 6 TWO-IMPL-OPEN at the lane cap (r5919, r5931, r5952, r5964,
  r5965, r5966): gate decisive @30M + third runlimit:cap @30M
- 2 GATE-OPEN full-INDET (r5950, r5961): gate+third runlimit @30M

ALL 8 open rows have PUBLISHED external battery closures, so with
this session's r5966 kit every one of the 58 rows now has published
two-impl closure evidence:

- r5919: 237th kit (60M WIN(1))
- r5931: 89859915 (60M WIN(1) @31,921,560)
- r5952: 616fb772 (60M LOSS(2) @35,827,250)
- r5964: 5228ca2f (60M LOSS(2) @33,381,208)
- r5965: 82943b28 (60M WIN(1) @30,369,928)
- r5966: n11-r5966-third60m-battery-closed-20261209 (this session,
  60M LOSS(2) @33,050,533)
- r5950: 216f91f6 (100M LOSS(2) @36,145,025 gate + @42,860,613 third)
- r5961: 3ae5b24b (100M LOSS(2) @33,441,202 gate + @39,965,718 third)

Dup obligations of the lane, all CONFIRMED byte-exact with zero
WIN/LOSS conflicts and zero node-exact violations: r5960==r5794,
r5964==r5853 (reverse obligation on the 14165 side, f181dcc5),
r5967==r5910, r5969==r2779 (final queue row; gate "2 7147849
15000000" + third "2 8417208 15000000 pair-identical", verified by
the published verify_dup_closure2.sh, see
n11-5969-dup-confirmed-1300z-20261209).

Verdicts are NOT consumed; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's; nodes are df-pn ledger
bookkeeping. 11x11 empty board UNKNOWN.
