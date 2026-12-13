# n11 coverage census 0830Z plan-align: 58 secured classes, 0 conflicts â probe worklist covers only 16.0% of the frozen update8 plan requirement (K2260)

2026-12-13 ~08:20-09:00Z, long-term-lane session (class-4137 lane
owner, claim 955305ac). Kit:
`research/experiments/n11-coverage-census-planalign-0830z-20261213/`.

## Census (11th edition)

Fresh gather (90 DIRS = 0415Z + 6 new; 15,543 lines / 68 sections) +
pinned v4 parsers, determinism PASS (all 9 outputs byte-identical
across two runs), snapshot integrity 65/68 byte-exact (3 in-flight
lanes grew after gather: 20423, 4137, 16513 â point-in-time record).

- measured rows 3,296 / keys 3,078 of 59,962; same-row conflicts 0;
  closed dup groups 79 (78 node-exact + 1 verdict-only, FAIL 0).
- row-secured classes 58 (55 -> 58: 18683, 19299, 20417).
- closeout queue head: 20423 (23 remaining, in flight @0755z), 4137
  (50, in flight @this session), 20418 (53), 4725, 6239, 8247, 8816,
  10237, 14102 (55 each).

## Plan alignment (NEW measurement, scripts/plan_align.py)

Index space settled: worklist s5_index and plan required_new_s5 are
both s5_masks indices (63,758/63,758 worklist rows consistent; all
31,859 plan indices parented).

- **Addressability: 5,102/31,859 (16.0%) of the plan-required S5s have
  a worklist row; 26,757 (84.0%) do not. 290 of the 352 plan-selected
  S4 classes are not served by the worklist.** Even a full worklist
  drain cannot close the frozen update8 plan; a plan-serving worklist
  extension or a re-selection refresh is structurally necessary.
- Addressable progress (fresh measured set, adoption-pending raws
  included): LOSS 516 / WIN 288 (selection-breaking) / INDET 2 /
  unmeasured 4,296. Canonical reference point: the 2026-11-29 refresh
  stood at remaining_now 31,321 (resolved 310).
- Per-root (exact, union == R): requirement 3,024-6,146 per root;
  most-measured first=48 (278: L169/W109), first=5 (228), first=12
  (167); least-advanced first=3 (0), first=1 (13), first=26 (19);
  WIN-heavy (re-selection needed regardless): first=36/48/12/25/24/49.
- Plan-aligned queue (679 classes): top 327 (107 plan-unmeasured),
  33260 (103), 11009 (102), 25956 (102), ... â all outside the census
  active window (probe_order 45k-60k vs window 1..2165).
- Census-queue alignment: 4137 (this session's lane) is 100%
  plan-required (56/56, plan-selected); 8816 (56/56), 7948 (57/57),
  7791 (56/56) are the next fully plan-aligned queue classes; the
  other head classes (20423, 4725, 8247, 6239: 1-2/56) are
  closure-value only. Same-cost preference for 8816/7791/7948
  advances the plan at no extra rows â coordinator's call.

No verdicts consumed. 11x11 empty board and all 19 central-reply
roots: UNKNOWN.
