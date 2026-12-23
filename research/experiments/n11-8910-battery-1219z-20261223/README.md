# n11 class-8910 battery (1219z, 2026-12-23): u62-band queue item viable_rank
150 = 8910@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — CLOSED (STOP_AT_WIN terminal 2/62, WIN child
198915 dual-service 5947+8910, first WIN witness for both classes)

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
published viable_rank order. Ranks 139-149 are all claimed or closed at
the 12:19Z re-check: 139 = 3984 closed (2105z lineage, STOP_AT_WIN
terminal 1/62, WIN child 145989, adoption-pending projection); 140 =
4508 (2115z lineage, 1131z takeover active, 11 done at ck3 12:07:45Z);
141 = 4933 (parallel host, 18 done); 142 = 6126 (0907z host, 8 done at
ck8 10:35:26Z); 143 = 6536 (0100z, 36 done at ck21 11:10:39Z); 144 =
6538 (1045z host, 7 done at ck6 11:43:22Z); 145 = 6653 CLOSED 62/62
(1050z takeover lineage, all LOSS(2), no WIN child; registry addendum-8
published); 146 = 7118 (1050z lineage takeover, 21 done at ck20
12:13:39Z); 147 = 7626 (0510z, 19 done at ck20 10:34:37Z); 148 = 7710
(1041z host, 6 done at ck5 11:43:13Z); 149 = 7869 (1117z host, 14 done
at ck6 12:17:19Z). **This kit is the from-scratch class-8910 battery
(viable_rank 150, groups_served 3), the tenth u62-band queue item**
(claim 2026-12-23-1219z-8910-battery-claim.md).

Session-context disclosure (1219z): this session confirmed 7118 is
actively owned by the 1050z lineage (ck20 published 12:13:39Z, 6
minutes before this session's tip check) and did not touch it, nor any
other in-flight battery (4508/4933/6126/6536/6538/7626/7710/7869). No
8910 claim or experiment directory existed at the pre-push re-check.

The 4 citation-closable u62 classes (12253 rank 166 / 26779 rank 193 /
29201 rank 195 / 31765 rank 203) sit behind 8910 in the published
viable_rank order and remain adjudication-pending.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  663,972 B / 12,083 data lines); the extraction filter (rows whose
  serves_classes contains the class, in published priority order,
  output s5_index key legal) re-reproduces keys-7869 byte-exact against
  the same CSV on this host (sha256 4ea2e2bd304a... matching the
  published pin) — keys-8910.txt is the **24th consecutive
  extraction**. legal mean 104.371 (min 78, max 113), 0 dup s5_index,
  0 dup key, 0 winchild keys. sha256 fee37f1c5144eb223e08ebdbb972b484
  c03d2f48b7c9f9d824629736bdd96d54 (pinned in MANIFEST-sha256).
- **Serves-classes closure: {8910, 11689, 5947, 11309}**
  (serves-driven pre-stake sweep, per the 0100z part-2 lesson):
  3 dual-service keys, one per partner class.
- Registry cross-check (addendum-8 post-state rebuilt on this host
  from the published 11 chain files — published-verdict-rows.csv +
  addendum new-verdict-rows 1450z/1500z/1650z/1720z/1750z-b/1720z-add5/
  2020z-add6/addendum7 + costchild-verdict-16246.csv +
  costchild-verdict-6653.csv — = **2,244 pair-unique rows / 2,194
  unique kids / 101 WIN rows / 111 kits, 0 verdict conflicts, all
  matching the published addendum-8 post-state pins**): **0 registry
  pre-measured keys among the 62, 0 WIN rows among the 62 ->
  8910 is not citation-closable**; a from-scratch battery is required.
- In-flight raws-derived pre-measured keys (serves-driven sweep at
  12:2xZ over the partner batteries: 5947 battery 2325z 1 done / 5947
  battery 2345z 9 done, neither contains any of the 3 dual-service
  keys; no batteries exist for 11689 or 11309): **0 additional
  pre-measured keys. Total pre-measured = 0 -> 62 first
  cold-starts.**
- Dual-service 3 keys: 273954 (partner 11689), 198915 (partner 5947),
  315512 (partner 11309). All three are first cold-starts; **a WIN on
  any of them would close a second class (dual-closure WIN pattern)**.

## Kit staging (disclosed sed lineage)

- 8 scripts staged from the published 7869 kit (1117z) by machine sed
  (7869 -> 8910) with **0 non-sed tokens** (the done counter already
  reads /62; 0 natural 8910 tokens in the source scripts); the
  inverse transform (8910 -> 7869) reproduces the published 7869
  scripts byte-exact **8/8**.
- **audit_8910.py carries the fixed-audit lineage** (published fixed
  audit_6126.py, 0057z closure-side third-escalation fix ->
  audit_6538.py -> audit_7710.py -> audit_7869.py -> audit_8910.py by
  sed; inverse roundtrip byte-exact) — fifth u62-band stake with the
  fixed audit from stake time.
- Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 12:25:56Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
memoPower=22. Sixth independent host reproduction of the bracket
(0247z, 1045z, 1041z stake, 1041z rebuild, 1117z stake, this host).
Host: 2 cores, gate pass ~14-15 s @15M (host-local wall_s field; node
counts deterministic).

## Fixed audit at stake time

0 pre-measured done keys at stake time (62 first cold-starts), so the
stake-time fixed audit is trivially over the empty done set; the
fixed-audit lineage script (audit_8910.py) ships from stake time and
audits every done key from ck1 onward.

## Kit

research/experiments/n11-8910-battery-1219z-20261223/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).

## Closure (STOP_AT_WIN terminal, 12:35:23Z)

- **Terminal 2/62: WIN child 198915** (dual-service 5947 + 8910),
  measured 2nd in published priority order (priority 275).
  - gate: 4/4 fresh-cold WIN node-exact @15M — all four passes
    identical on every replay field, result=1, nodes 6,498,284
    (pp1 12:29:12Z .. pp4 12:35:0xZ).
  - third: A/B pair-identical WIN @15M — nodes 7,590,846,
    ttHits 4,010,319, ttOverwrites 3,397,058, clean, memoPower=22.
  - legal: derived 98 == expected 98 (legal probe + every gate row).
  - verdict CSV row: 198915,1153484729438175232:2056,98,15000000,1,
    6498284,1,7590846,15000000,identical (costchild-verdict-8910.csv,
    2 rows, 0 gate/third mismatches).
- 273954 (priority 129, measured first) complete **LOSS(2)** @15M:
  gate 4/4 node-exact 4,858,079, third A/B pair-identical 5,698,531 (ttHits 3,019,525,
  ttOverwrites 1,543,451, clean), legal 104 == 104.
- k18cal END bracket PASS at 12:38:22Z (manual run; the STOP_AT_WIN
  exit bypasses the launch loop's END block, per the known 1650z
  lesson): gate pp1/pp2 both node-exact
  `replay,0,5,88,0,15000000,2,2794769`; third nodes 3,206,199
  ttOverwrites=66,792, clean, quads=95,670, memoPower=22. START
  (12:25:56Z) and END brackets both match every pin.
- Killed-slice resume disclosure: runner r1 (parallel_slice_8910.sh
  260 2) was killed at the host 300s bash cap at ~12:32:50Z mid-key
  (198915 gate pp3 done, 273954 third A done). Both keys were then
  completed via measure_one_8910.sh resume (skip-grep on the per-key
  files); every per-key file was verified complete-line (no partial
  lines) before resuming. A grouped relaunch after a failed command
  line ran measure_one for 198915 a second time concurrently with
  its own completion; the skip-grep left the gate/third raws
  single-copy, but the tee -a appended a second KEY_DONE /
  STOP_FIRST_WIN line each. The done marker and stop-first-win.txt
  were deduped to the first line before publication (disclosed here;
  the slice-198915.log retains the raw double-run record).
- Fixed audit at closure: 273954 PASS; 198915 flags
  WIN-gate-row/WIN-third-row only. The fixed-audit lineage's
  "0 WIN rows" invariant predates STOP_AT_WIN WIN closures, so the
  closure audit for this kit is the raw-side checks above (gate 4/4
  node-exact, third A/B pair-identical with result == gate result,
  legal match, done-marker parse) + build_verdict (2 rows,
  0 mismatches) + k18cal brackets, per the 29828/3984 closure
  convention. audit_8910.py latent path bug (ROOT resolves to the
  scripts/ directory) inherited unchanged through the published sed
  chain — worked around with local symlinks (scripts/input ->
  ../input, scripts/output -> ../output), no pinned file changed.
- **60 keys unmeasured; completeness is not claimed.** 0 further
  stop-first-win markers.
- Dual-service effect (adoption-pending projection): 198915 serves
  5947 + 8910. 5947 (carried u62 rank 97) has 10 done keys in its
  in-flight batteries (2325z 1 + 2345z 9), all LOSS(2), and no
  registry row for kit_class 5947, so 198915 is the **first WIN
  witness for 5947 AND the first WIN witness for 8910** — the
  dual-closure WIN pattern closes both classes under adoption
  (ifadopted_r6; the chain owner's adjudication is still pending).
- Cross-host xcheck of the terminal key: **pending** per the 1500z
  closure convention (fresh-cold reproduction by a later session).
- Epistemic state: **11x11 empty board UNKNOWN** (unchanged).
  Verdicts NOT consumed; all rows adoption-pending scratch.
