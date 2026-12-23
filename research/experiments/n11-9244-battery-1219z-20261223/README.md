# n11 class-9244 battery (1219z, 2026-12-23): u62-band queue item viable_rank
151 = 9244@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — CLOSED (STOP_AT_WIN terminal 2/62, WIN
child 321506 dual-service 9244+13811, first WIN witness for 9244,
second cross-battery WIN witness row for 13811)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u62 band (0900z bandscan kit, band-scan-u62) has 211 classes (73 new
at exactly 62, all groups_served 3), 12,082 distinct keys, queue in
published viable_rank order. Ranks 139-150 are all claimed or closed at
the 12:40Z re-check: 139 = 3984 closed (2105z lineage, STOP_AT_WIN
terminal 1/62, WIN child 145989, adoption-pending projection); 140 =
4508 (2115z lineage, 1131z takeover active, 11 done at ck3 12:07:45Z);
141 = 4933 (parallel host, 18 done); 142 = 6126 (0907z host, 8 done at
ck8 10:35:26Z); 143 = 6536 (0100z, 36 done at ck21 11:10:39Z); 144 =
6538 (1045z host, 7 done at ck6 11:43:22Z); 145 = 6653 CLOSED 62/62
(1050z takeover lineage, all LOSS(2), no WIN child; registry addendum-8
published); 146 = 7118 (1050z lineage takeover, 21 done at ck20
12:13:39Z); 147 = 7626 (0510z, 19 done at ck20 10:34:37Z); 148 = 7710
(1041z host, 6 done at ck5 11:43:13Z); 149 = 7869 (1117z host, 15 done
at ck7 12:36:52Z); 150 = 8910 **CLOSED by this session (1219z),
STOP_AT_WIN terminal 2/62, WIN child 198915 dual-service 5947+8910,
first WIN witness for both classes** (stake 5e3bc645d6, closure raws
9dae3cf25d, closure docs b9cf192032). **This kit is the from-scratch
class-9244 battery (viable_rank 151, groups_served 3), the eleventh
u62-band queue item** (claim 2026-12-23-1219z-9244-battery-claim.md).

The 4 citation-closable u62 classes (12253 rank 166 / 26779 rank 193 /
29201 rank 195 / 31765 rank 203) sit behind 9244 in the published
viable_rank order and remain adjudication-pending.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  663,972 B / 12,083 data lines); the extraction filter (rows whose
  serves_classes contains the class, in published priority order,
  output s5_index key legal) re-reproduces keys-7869 and keys-8910
  byte-exact against the same CSV on this host (sha256 4ea2e2bd304a...
  / fee37f1c5144... both matching the published pins) —
  keys-9244.txt is the **25th consecutive extraction**. legal mean
  104.129 (min 86, max 113), 0 dup s5_index, 0 dup key, 0 winchild
  keys. sha256 37ab0817090c5673b32cfdec8195371e29f75dd41cd95425e2ed0b
  eb5934efd6 (pinned in MANIFEST-sha256).
- **Serves-classes closure: {9244, 14568, 13811, 11172, 1924, 8316,
  5231, 6271}** (serves-driven pre-stake sweep, per the 0100z part-2
  lesson): 7 dual-service keys, one per partner class: 252057 (14568),
  321506 (13811), 321521 (11172), 83421 (1924), 299497 (8316),
  195970 (5231), 199257 (6271).
- Registry cross-check (addendum-8 post-state rebuilt on this host
  from the published 11 chain files — published-verdict-rows.csv +
  addendum new-verdict-rows 1450z/1500z/1650z/1720z/1750z-b/1720z-add5/
  2020z-add6/addendum7 + costchild-verdict-16246.csv +
  costchild-verdict-6653.csv — = 2,244 pair-unique rows / 2,194
  unique kids / 101 WIN rows / 111 kits, 0 verdict conflicts, all
  matching the published addendum-8 post-state pins; plus the
  published 8910 closure delta costchild-verdict-8910.csv 2 rows):
  **0 registry pre-measured keys among the 62, 0 WIN rows among the
  62 -> 9244 is not citation-closable**; a from-scratch battery is
  required.
- In-flight raws-derived pre-measured keys (serves-driven sweep at
  12:4xZ over the partner batteries: 14568 battery 1550z 2 done /
  13811 battery 2250z 5 done / 11172 battery 0550z 6 done / 8316
  battery 0600z 3 done / 5231 battery 1000z 22 done / 6271 battery
  0600z 2 done — none contains its dual-service key; no battery
  exists for 1924): **0 additional pre-measured keys. Total
  pre-measured = 0 -> 62 first cold-starts.**
- Dual-service 7 keys: all first cold-starts; **a WIN on any of them
  would close a second class (dual-closure WIN pattern)**. Partners
  14568/13811/11172 are closed batteries (STOP_AT_WIN or complete),
  8316/5231/6271 are in-flight, 1924 has no battery.

## Kit staging (disclosed sed lineage)

- 8 scripts staged from the published 8910 kit (1219z) by machine sed
  (8910 -> 9244) with **0 non-sed tokens** (the done counter already
  reads /62; 0 natural 9244 tokens in the source scripts); the
  inverse transform (9244 -> 8910) reproduces the published 8910
  scripts byte-exact **8/8**.
- **audit_9244.py carries the fixed-audit lineage** (published fixed
  audit_6126.py, 0057z closure-side third-escalation fix ->
  audit_6538.py -> audit_7710.py -> audit_7869.py -> audit_8910.py ->
  audit_9244.py by sed; inverse roundtrip byte-exact) — sixth
  u62-band stake with the fixed audit from stake time. The latent
  ROOT-resolves-to-scripts/ path bug is inherited unchanged (worked
  around with local symlinks at audit time; no pinned file changed).
- Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 12:43:03Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
memoPower=22. Seventh independent host reproduction of the bracket
(0247z, 1045z, 1041z stake, 1041z rebuild, 1117z stake, 1219z 8910
stake, this run). Host: 2 cores, gate pass ~14-15 s @15M for the
calibration row (host-local wall_s field; node counts deterministic);
battery keys run ~57-78 s per gate pass on this host.

## Fixed audit at stake time

0 pre-measured done keys at stake time (62 first cold-starts), so the
stake-time fixed audit is trivially over the empty done set; the
fixed-audit lineage script (audit_9244.py) ships from stake time and
audits every done key from ck1 onward.

## Kit

research/experiments/n11-9244-battery-1219z-20261223/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).

## Closure (STOP_AT_WIN terminal, 13:01:51Z)

- **Terminal 2/62: WIN child 321506** (dual-service 9244 + 13811),
  measured 2nd in published priority order.
  - gate: 4/4 fresh-cold WIN node-exact @15M — all four passes
    identical on every replay field, result=1, nodes 13,556,779
    (pp1 12:47:30Z .. pp4 12:58:06Z).
  - third: A/B pair-identical INDET runlimit:cap @15M (nodes
    15,000,001, ttOverwrites 10,805,686) -> escalated A30/B30 @30M
    pair-identical WIN, nodes 16,032,224 (ttHits 8,608,611,
    ttOverwrites 11,837,920, clean, memoPower=22) — the
    third-escalation WIN type, matching the 2200z ck2 escalation
    check.
  - legal: derived 90 == expected 90 (legal probe + every gate row).
  - verdict CSV row: 321506,5800777057541554176:32,90,15000000,1,
    13556779,1,16032224,30000000,identical (costchild-verdict-9244.csv,
    2 rows, 0 gate/third mismatches).
- 252057 (priority 1, measured first) complete **LOSS(2)** @15M:
  gate 4/4 node-exact 8,902,390, third A/B pair-identical
  10,368,686 (ttHits 5,462,051, ttOverwrites 6,174,483, clean),
  legal 100 == 100.
- k18cal END bracket PASS at 13:03:35Z (manual run; the STOP_AT_WIN
  exit bypasses the launch loop's END block, per the known 1650z
  lesson): gate pp1/pp2 both node-exact
  `replay,0,5,88,0,15000000,2,2794769`; third nodes 3,206,199
  ttOverwrites=66,792, clean, quads=95,670, memoPower=22. START
  (12:43:03Z) and END brackets both match every pin.
- Slice-cap resume disclosure: the host 300s bash cap required the
  runner to be driven in resume-safe slices (skip-grep on the
  per-key files; slice boundaries 12:44:33Z / 12:49:29Z /
  12:54:07Z / 12:58:46Z); every stage completed within its slice
  and every per-key file was verified complete-line single-append
  (no partial rows, no double appends; done markers and
  stop-first-win.txt are single-line) before publication.
- Fixed audit at closure: 252057 PASS; 321506 flags
  WIN-gate-row/WIN-third-row only. The fixed-audit lineage's
  "0 WIN rows" invariant predates STOP_AT_WIN WIN closures, so the
  closure audit for this kit is the raw-side checks above (gate 4/4
  node-exact, third A/B pair-identical with result == gate result
  after escalation, legal match, done-marker parse) + build_verdict
  (2 rows, 0 mismatches) + k18cal brackets, per the 29828/3984
  closure convention. audit_9244.py latent path bug (ROOT resolves
  to the scripts/ directory) inherited unchanged through the
  published sed chain — worked around with local symlinks
  (scripts/input -> ../input, scripts/output -> ../output), no
  pinned file changed.
- **60 keys unmeasured; completeness is not claimed.** 0 further
  stop-first-win markers.
- Dual-service effect (adoption-pending projection): 321506 serves
  9244 + 13811. The registry (addendum-8 post-state rebuilt on
  this host) holds 5 rows for kit_class 13811 — 29727(2),
  144007(2), 221274(1), 251002(2), 474845(2) — where 221274 (2250z
  13811 battery) was the first WIN witness for 13811, and 0 rows
  for kit_class 9244, so 321506 is the **first WIN witness for
  9244 AND the second cross-battery WIN witness row for 13811** —
  under adoption (ifadopted_r6) it closes 9244 and independently
  re-witnesses 13811 (the chain owner's adjudication is still
  pending).
- Cross-host xcheck of the terminal key: **pending** per the 1500z
  closure convention (fresh-cold reproduction by a later session).
- Epistemic state: **11x11 empty board UNKNOWN** (unchanged).
  Verdicts NOT consumed; all rows adoption-pending scratch.
