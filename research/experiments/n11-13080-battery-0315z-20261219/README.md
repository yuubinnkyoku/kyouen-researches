# n11 class-13080 battery (0315z, 2026-12-19): IN PROGRESS — snapshot 1

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. No class-level closure is claimed.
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

## Progress at snapshot 1 (03:12-04:10Z): 8/56 banked, no WIN child yet

- k18cal START bracket: both pins byte-exact (gate
  `88,0,15000000,2,2794769` 2 passes; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792).
- 7 keys **LOSS(2) two-impl** (gate 4/4 fresh-cold node-exact @15M; third
  A/B pair-identical, clean): 449916 (legal 104, gate @5,809,771, third
  @6,849,320/3,640,791, ttOverwrites=2,659,550), 415803 (96, @3,710,321,
  @4,302,295), 420101 (97, @3,063,689, @3,522,088), 428655 (98, @3,652,036,
  @4,218,288), 432750 (92, @6,177,240, @7,145,151), 436131 (92, @3,642,985,
  @4,235,546), 443255 (90, @4,058,768, @4,695,906). All legal probes
  matched the worklist legal (fail-closed, 0 mismatches).
- 1 key **INDET at the 30M cap** (new for the lane): 449938
  (`1152921504607010848:8`, legal 95) — gate 4/4 INDET @15M (nodes 15M
  cap) -> 30M battery 4/4 INDET (nodes 30M cap each, b1..b4), third A/B
  pair @30M INDET node-identical (30,000,001 / 15,310,226), A30/B30
  escalation rows also INDET node-identical (mechanical 0015z note; at a
  30M resolving cap the escalation re-runs the same cap and doubles as a
  reproducibility check). Key remains unknown beyond cap; recorded as
  verdict 0 (INDET) in the verdict CSV with cap 30000000. No WIN/LOSS
  claim.
- Key 9 (446681) was mid-measurement at snapshot time (gate pp1-pp4 all
  result 2 @10,027,831 visible); its done marker and third pair are in the
  next increment.
- Verdict CSV at snapshot: 8 rows, gate==third verdict mismatches or pair
  mismatches: 0 (`output/costchild-verdict-13080.csv`, machine-built by
  `scripts/build_verdict_13080.py`, deterministic).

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
passes already banked before the hardening were complete data rows
(machine-checked: every pp/b tag in raw-gate-passes.txt has a replay row,
every A/B/A30/B30 tag in raw-third.txt has a third row).

## Reproduction

- Engines: jsreplay.js sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (both staged from the published 0130z 29046 kit, a3876bc6, chain:
  0015z 17061 kit c4269903 -> 0115z 23426 kit 4d847bca -> 0130z 29046
  kit; sha-verified byte-exact before any measurement).
- `bash scripts/measure_13080.sh [budget_seconds]` is resume-safe (per-key
  done markers; per-pass grep skip on data rows; append-only raw).
- `python3 scripts/build_verdict_13080.py` rebuilds
  output/costchild-verdict-13080.csv from raw; deterministic.

## Outcome semantics (projection, adoption-pending)

Any WIN child (two-impl confirmed) -> 13080 excluded_now under measurement
adoption, stop-at-first-WIN halt (STOP_AT_WIN=1 only). All 56 LOSS ->
class 13080 becomes a free-closure candidate under ifadopted_r6
(adjudication chain-owner only). INDET-at-cap keys remain unknown and do
not serve either branch. **11x11 empty board UNKNOWN.**
