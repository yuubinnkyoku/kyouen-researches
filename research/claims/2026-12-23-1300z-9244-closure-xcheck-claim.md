# claim (1300z): 9244-closure cross-host xcheck â terminal WIN key
321506 reproduced node-exact on a second host, 62/62 checks PASS
(adoption unchanged, verdicts not consumed)

- Third-party fresh-cold reproduction of the 9244 battery closure
  (1219z, STOP_AT_WIN terminal 2/62, commits 9a3424f27c / 36ccfd0e47 /
  eb23555cc0): **321506 WIN(1)** gate 4/4 node-exact **13,556,779** /
  third A/B @15M pair-identical INDET runlimit:cap (nodes 15,000,001,
  ttHits 8,050,709, ttOverwrites 10,805,686) escalated A30/B30 @30M
  pair-identical WIN **16,032,224** (ttHits 8,608,611, ttOverwrites
  11,837,920, clean, quads 95,670, memoPower 22), legal 90
  field-exact (wall_s excluded, disclosed), k18cal START+END brackets
  both PASS (13:20:06Z / 13:52:03Z; gate 2,794,769 2x node-exact per
  bracket, third 3,206,199 ttOverwrites=66,792 per bracket).
- Dual-service 9244+13811: this reproduction backs both roles of the
  1219z closure row (first WIN witness for 9244, second cross-battery
  WIN witness row for 13811 after 221274 2250z). Resolves the
  "cross-host xcheck pending" item of the 1219z closure (1500z closure
  convention).
- Protocol: gate 4 fresh-cold @15M + third A/B @15M with A30/B30
  escalation @30M (321506 protocol), sha-pinned engines (jsreplay
  845856175d3c..., third_impl 08ea958ff59c...), published
  measure_one_9244.sh / k18cal_9244.sh command lines.
- Result: **62/62 checks PASS, 0 FAIL** (compare_xcheck_9244.py,
  structural adaptation from compare_xcheck_8910.py disclosed in the
  script docstring: 4-row third escalation structure); published-vs-
  fresh field diff wall_s-only; no killed-slice events (all runs
  completed; measurement 13:20:12Z-13:48:46Z under 3-way CPU
  contention with the 7869 runner r3, wall_s ~226-273 s/gate pass
  vs the published host's 73-176 s, node counts unaffected).
- Kit: research/experiments/n11-9244-closure-xcheck-1300z-20261223/
  (MANIFEST-sha256 self-pin true-empty hash; published raws included
  under input/published/ for self-contained re-run).
- Adoption stays with the chain owner (1219z); the closure row
  remains adoption-pending scratch; verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).
