# n11 class-29828 battery (1830z, 2026-12-22): u61-band queue item viable_rank
135 = 29828@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane) — COMPLETE (STOP_AT_WIN terminal 3/61, same-session
closure)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u61 band scan (0900z kit, n11-next-bracket-r6-u61-bandscan-0900z-20261222)
extends the frozen r6 extraction to unknown_now <= 61: 138 classes, 29 new
at exactly 61. Queue consumption in published viable_rank order: ranks
110-124 as published (8825/6503 closed; 13547/3610/3822/4596/6860/6961/
9176/9378/9710/9809/12200 staked, in flight; 7486/9435 skipped as
citation-closable), rank 125 = 14568 closed (1550z, STOP_AT_WIN 2/61,
WIN child 392668), rank 126 = 16246 closed (1550z, STOP_AT_WIN 4/61,
WIN children 547560/528105/547566), rank 127 = 16831 staked (1550z, in
flight, 4 keys all LOSS(2)), rank 128 = 17004 closed (1650z, STOP_AT_WIN
2/61, WIN child 561903), rank 129 = 17044 closed (1720z, STOP_AT_WIN
2/61, WIN child 556350), rank 130 = 17180 staked (1650z, in flight;
independently xchecked by the 1750z-b session, all PASS), rank 131 =
23763 closed (1750z, STOP_AT_WIN 9/61, WIN child 753380 dual-service
23426+23763), rank 132 = 26782 skipped as citation-closable
(adjudication pending), rank 133 = 28750 closed (1720z, STOP_AT_WIN 3/61,
WIN child 873840 dual-service 28750+29231), rank 134 = 29004 staked
(1750z-b, in flight; independently xchecked by the 1830z session, all
PASS, fresh-host k18cal reproduction). **This kit is the from-scratch
class-29828 battery (viable_rank 135, groups_served 3)**, the next
unclaimed class needing a battery
(claim 2026-12-22-1830z-29828-battery-claim.md).

Session-context disclosure (1830z): this session published the 29004
stake kit xcheck (c6693617a6 -- keys byte-exact re-extraction 10th
consecutive class, MANIFEST 12/12, staging-source sed equivalence 6/6,
k18cal START bracket fully reproduced on a fresh third host, addendum-4
post-state union independently reconstructed 2,064/2,019/94/100 all
PASS), then stakes this queue item.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), machine-extracted from the
  published children CSV (blob-sha-verified bd0c99a16a01...); the
  extraction filter reproduces keys-29004.txt byte-exact (10th
  consecutive repro, re-verified this session in the 29004 xcheck) and
  keys-29828.txt is the 11th consecutive byte-exact extraction. legal
  mean 103.1311 (min 86, max 111), 0 dup s5_index, 0 dup key,
  0 winchild.
- Full-registry cross-check (addendum-4 post-state union, 2,064
  pair-unique rows / 2,019 unique kids, independently reconstructed
  from the published files this session): **0 pre-measured keys -- all
  61 keys are first cold-starts.**
- Dual-service 3 keys (priorities 42/43/45): 886604 (+34700), 889273
  (+34796), 889588 (+34106); partners are earlier-band classes with no
  WIN row on these dual keys (none of the three kids is in the registry
  at all), so 29828 is not citation-closable.
- Kit staged from the published 29004 kit (1750z-b) by machine sed
  (29004 -> 29828); the staging source pins were re-verified 12/12
  against its published MANIFEST this session (the 29004 xcheck) before
  sed, and the sed roundtrip (29828 -> 29004) was verified byte-exact
  6/6 on the staged scripts. Engines sha-pinned byte-exact (jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv ece228430fce...).
  Protocol unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery,
  third A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 18:34:38Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 (host value; environment-sensitive field --
pin judgment is nodes 3,206,199 + ttOverwrites=66,792, per the 1450z
lesson) ttOverwrites=66792, clean, quads=95670, memoPower=22.

## Closure (1830z, same session) — COMPLETE

STOP_AT_WIN terminal 3/61 (18:42:38Z), measured in published priority
order (first 3 keys), 58 keys unmeasured, completeness not claimed:

- **889273 = WIN(1)** @15M two-impl: gate 4/4 fresh-cold node-exact
  5,755,173, third A/B pair-identical 6,789,250, both implementations
  result=1. **Dual-service 29828+34796** (priority 43): this is a WIN
  witness for both classes under ifadopted_r6. Adoption-pending
  scratch, verdict NOT consumed, WIN/LOSS adjudication is the chain
  owner's alone.
- 886604 = LOSS(2) @15M two-impl (priority 42): gate 4/4 node-exact
  2,916,921, third A/B pair-identical 3,330,528.
- 889588 = LOSS(2) @15M two-impl (priority 45): gate 4/4 node-exact
  3,794,437, third A/B pair-identical 4,368,389. Post-stop in-flight
  completion: launched 18:39:01Z before the 18:42:38Z STOP_FIRST_WIN
  marker, completed 18:43:08Z, disclosed per the 16246 convention.

k18cal END bracket PASS 18:44:42Z (gate 4/4 passes START+END
node-exact 2,794,769; third 2/2 rows nodes 3,206,199
ttOverwrites=66,792 clean). WIN-aware closure audit 45/45 PASS
(2-run byte-exact); **the WIN-aware closure audit script is published
alongside its output** (output/audit_29828_closure.py +
output/audit-29828-closure.txt), closing the reproducibility gap
left by the 28750/23763 closures whose WIN-aware audit scripts stayed
session-local. Verdict CSV 3 rows (CRLF) 0 mismatches. Killed-slice
resume events disclosed in output/completion-console-1830z.txt
(300s bash timeout mid-third/mid-gate, skip-grep resume, zero data
loss, zero re-runs of completed passes).

## Kit

research/experiments/n11-29828-battery-1830z-20261222/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).
