# n11 class-13080 battery (0315z, 2026-12-19): COMPLETE — WIN child 449941 at
# the 25th key, two-impl confirmed; class 13080 excluded_now under
# measurement adoption (projection, adoption-pending)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. "13080 excluded_now" is a measurement-
  adoption projection, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 13080 (viable_rank
18 under ifadopted_r6/r6w, unknown_now 56, groups_served 3) — the
highest-priority UNCLAIMED item of the r6 fail-closed queue after the
WIN-excluded 5343/13342/15601/5473/16957/11566/11602/23426/29046 and 8816
(r6w-excluded), with the in-flight 3392 (2050z+2335z) / 6547 (1915z+2230z) /
9211 (2130z+0050z) / 25487+26776 (2010z) / 17061 (0015z) / 7948 (0150z) /
10814 (0230z) / 12914 (0300z). Claim pushed before the battery
(`research/claims/2026-12-19-0315z-13080-battery-claim.md`, commit 6567d5a4).

Targets: the 56 class-13080 rows of the published r6 worklist
(`n11-next-bracket-r6-worklist-1700z-20261218`,
next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38,
re-downloaded and sha-verified CRLF-exact in this session). All 56 keys are
serves_count 1 (no dual-service keys); machine cross-checked at staging
against the published key files of the in-flight batteries
3392/6547/9211/25487/26776/17061/10814 and against all 1,147 non-13080 rows
of the same worklist (including every 7948/12914 row): key-level overlap 0,
kid-level overlap 0. Worklist priorities 84..1198, mean legal 96.5
(min 86, max 104).

## Result: 24 non-WIN keys then a WIN child at the 25th key (03:15-05:08Z)

- k18cal START bracket: both pins byte-exact (gate
  `88,0,15000000,2,2794769` 2 passes; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792).
- 23 keys **LOSS(2) two-impl** (gate 4/4 fresh-cold node-exact @15M; third
  A/B pair-identical, clean): 449916 (legal 104, gate @5,809,771, third
  @6,849,320/3,640,791), 415803 (96, @3,710,321, @4,302,295), 420101 (97,
  @3,063,689, @3,522,088), 428655 (98, @3,652,036, @4,218,288), 432750 (92,
  @6,177,240, @7,145,151), 436131 (92, @3,642,985, @4,235,546), 443255 (90,
  @4,058,768, @4,695,906), 446681 (91, @10,027,831, @11,603,249), 449910
  (100, @5,672,723, @6,720,814), 449911 (102, @7,441,535, @8,704,840),
  449912 (94, @4,084,389, @4,741,513), 449913 (88, @5,123,711, @5,939,775),
  449914 (92, @10,325,790, @12,230,459), 449925 (102, @10,207,277,
  @11,921,621), 449926 (102, @9,250,795, @10,873,971), 449927 (90,
  @6,024,680, @7,044,224), 449928 (92, @2,923,474, @3,327,440), 449929 (88,
  @5,626,424, @6,532,540), 449930 (100, @6,714,027, @7,846,352), 449931
  (102, @4,019,358, @4,758,866), 449932 (89, @2,140,455, @2,451,139),
  250245 (86, @4,449,653, @5,264,081), 348385 (88, @2,849,134,
  @3,263,932). All 25 legal probes matched the worklist legal (fail-closed,
  0 mismatches).
- 1 key **INDET at the 30M cap** (first in the lane): 449938
  (`1152921504607010848:8`, legal 95) — gate 4/4 INDET @15M (nodes 15M cap)
  -> 30M battery 4/4 INDET (b1..b4, nodes 30M cap each), third A/B pair
  @30M INDET node-identical (30,000,001 / 15,310,226), A30/B30 escalation
  rows also INDET node-identical (mechanical 0015z note; at a 30M resolving
  cap the escalation re-runs the same cap and doubles as a reproducibility
  check). Key remains unknown beyond cap; verdict 0 (INDET), cap 30000000 in
  the verdict CSV. No WIN/LOSS claim.
- Key 25 (priority 396): **449941 `1188950301625974816:0` legal 88 —
  WIN(1) two-impl confirmed.** Legal probe matched the worklist legal
  (fail-closed). Gate 4/4 fresh-cold passes @15M node-exact, all result 1
  @10,140,143 nodes. Third A/B pair @15M node-identical, both result 1
  @12,020,743 nodes / 6,379,111 expansions (ttOverwrites=7,826,439 both,
  clean).
- Stop-at-first-WIN halt as claimed (STOP_AT_WIN=1 only), 25/56. The
  remaining 31 keys are 13080-exclusive (serves_count 1): no stranded
  value.
- k18cal END bracket run manually after the halt (2315z/2330z/0115z/0130z
  lesson: the stop-at-first-WIN exit bypasses the driver's END block): both
  pins byte-exact again. 104 gate runs + 53 third runs total, all
  pin-exact (2 k18cal gate pairs x2 brackets + 25 key gate quads + 1
  30M-battery quad; 2 k18cal thirds x2 brackets + 25 key third pairs + 1
  A30/B30 escalation quad + 25 legal probes).
- Structural observation (no guarantee): the WIN child 449941 has
  lo=1188950301625974816, outside the class's dominant lo cohort
  (1152921504607010848: 9 of the 25 measured keys incl. the INDET key);
  the keys at priorities 26+ open a further lo cohort
  (1188985485997899776...). Unlike 23426 (WIN/LOSS siblings sharing hi) and
  29046 (all 4 measured keys sharing lo), the 13080 WIN child is the only
  measured key of its lo cohort — cohort-specific observation, no
  lane-wide lift.
- Environment reset mid-battery (04:10-04:15Z, after snapshot 1 was
  published): local scratch lost; kit re-staged from the published GitHub
  snapshot (engines sha-verified byte-exact again) and the battery resumed
  from done markers. The only lost increment (446681 third pair, 449910
  full) was re-measured node-exact (449910 gate @5,672,723 identical to the
  pre-reset local run) — a fresh-cold cross-reset reproducibility check by
  accident, disclosed.

## Projection (adoption-pending)

Class 13080: **excluded_now under measurement adoption** (1 WIN cost child,
two-impl). Not a class-level closure; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only. **11x11 empty board UNKNOWN.**

r6 fail-closed queue after this session: WIN-excluded
5343/13342/15601/5473/16957/11566/11602/23426/29046/13080 + 8816 (r6w);
in-flight 3392 / 6547 / 9211 / 25487+26776 / 17061 / 7948 / 10814 / 12914;
next unclaimed = the next viable_rank item below 13080 (1924@56, rank 21,
per the published viable queue CSV — rank 19/20 are the in-flight
25487/26776).

## Driver note (disclosed deviation from the 29046 template)

`scripts/measure_13080.sh` is the published 0130z 29046 driver with the
class id and header replaced, PLUS one resume-safety hardening: the
per-pass skip grep now anchors on the data row
(`^kid,cap,tag,replay,` / `^kid,cap,tag,third,`) instead of the bare
`^kid,cap,tag,` prefix. Rationale: this host kills foreground slices on
the tool timeout, and a pass killed after the engine's comment lines are
flushed would leave comment rows matching the old prefix, causing a
wrong skip of a pass whose data row never landed. The hardened grep
requires the data row itself. No measurement semantics changed; all
passes banked before the hardening were complete data rows
(machine-checked: every pp/b tag in raw-gate-passes.txt has a replay row,
every A/B/A30/B30 tag in raw-third.txt has a third row).

## Reproduction

- Engines: jsreplay.js sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (both staged from the published 0130z 29046 kit, a3876bc6, chain:
  0015z 17061 kit c4269903 -> 0115z 23426 kit 4d847bca -> 0130z 29046
  kit; sha-verified byte-exact before any measurement, and again after
  the mid-battery environment reset).
- `bash scripts/measure_13080.sh [budget_seconds]` is resume-safe (per-key
  done markers; per-pass grep skip on data rows; append-only raw).
  Re-running it after the halt would RESUME the remaining 31 keys (the
  stop marker halts only the run that produces it); it was NOT re-run
  after the WIN halt in this battery.
- `python3 scripts/build_verdict_13080.py` rebuilds
  output/costchild-verdict-13080.csv from raw; deterministic (2 re-runs
  byte-identical during the session).
- Verdict CSV (gate/third nodes): 25 rows — 23 LOSS + 1 INDET@30M
  (449938) + 1 WIN (449941 @10,140,143 / 12,020,743); gate==third verdict
  mismatches or pair mismatches: 0.
