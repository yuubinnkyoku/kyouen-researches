# n11-33003 WIN-candidate xcheck remeasure (0245z long-term lane, 2027-01-01)

Independent re-measurement of the published n11-33003 battery WIN(1)
candidate, key 943172 (dual {32858, 33003} p485, legal 86, the class
minimum), published as ck5 (42102977). Chain-owner adjudication of
the WIN candidate is pending; the battery is HALTED at 7/63
(STOP_FIRST_WIN 03:39:26Z). This xcheck does NOT consume the
verdict: it independently re-runs the pinned engines so the
adjudication decision can rest on a reproduced measurement, not
only on parse-level checks.

## Method (remeasure, not parse-only)

- Precedents: the 16081 wincand xcheck (6e537b88) was parse-only
  re-verification from published raws; this xcheck follows the
  23769 760030 remeasure pattern instead - the engines are re-run
  in a fresh process and compared node-exact against the
  published ck5 raws.
- Fresh working dir (not the battery kit dir), fresh processes,
  no battery state, no TT/cache reuse across runs.
- Engines byte-identical to the kit pins on main
  (research/experiments/n11-33003-battery-0245z-20270101/scripts/):
  jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
  third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
- Input: input/gate-943172.csv, single res-probe row
  (943172,res,5,1152925903727362048,67108864,86,0,0,0,0,0),
  key fields pinned on every output row.
- Gate: 4 independent exact replays x1-x4 @15M budget 15,000,000,
  order=0, share_tt=0 (output/xcheck-gate.txt).
- Third: 2 independent runs X/Y @15M (output/xcheck-third.txt).

## Result: 6/6 node-exact IDENTICAL to published ck5, ALL PASS

- gate x1-x4: result=1 (WIN at 15M), nodes=5,158,881, legal=86,
  budget-exact 15,000,000, every row - identical to ck5 gate
  pp1-pp4 (gate-943172.txt, commit 42102977).
- third X/Y: result=1, nodes 5,975,324 / 3,220,477, ttOverwrites
  1,800,697, clean, pair-identical - identical to ck5 third A/B
  (third-943172.txt).
- Gate-third WIN concordance at the resolving cap 15M; no
  escalation rows, consistent with res15=1.

## Epistemic state

- NOT an adjudication. WIN/LOSS adjudication of 943172 is the
  chain owner's exclusive right; verdicts are not consumed.
- This is the 14th WIN candidate of the u63 band (13 in the
  12016 census 46381129 + 943172 here), pending adjudication.
- 11x11 empty board remains UNKNOWN. No verdict is inferred from
  this candidate or from any battery result.
