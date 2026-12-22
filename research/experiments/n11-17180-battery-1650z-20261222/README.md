# n11 class-17180 battery (1650z, 2026-12-22): u61-band queue item viable_rank
130 = 17180@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane) — CLOSED (STOP_AT_WIN terminal 4/61)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an adjudicated
  verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u61 band scan (0900z kit, n11-next-bracket-r6-u61-bandscan-0900z-20261222)
extends the frozen r6 extraction to unknown_now <= 61: 138 classes. Queue
consumption in published viable_rank order (per the 16246/17004 kit
narratives): ranks 110-126 closed or staked through 16246 (closed 16:19Z),
rank 127 = 16831 in flight (1550z session), rank 128 = 17004 closed by the
1650z session (STOP_AT_WIN terminal 2/61, WIN child 561903, ck3 3350377ea9),
rank 129 = 17044 staked by the 1720z session at 17:27Z (in flight).
**This kit stakes viable_rank 130 = 17180@61 (groups_served 3)**, the next
unclaimed class needing a battery, as a from-scratch STOP_AT_WIN battery
(claim 2026-12-22-1650z-17180-battery-claim.md). Stake race disclosure:
claims listing re-fetched immediately before this push (0 matches for
17180); if a parallel stake lands within the push window, earlier ck0
timestamp wins per the 9809 precedent and the later session yields.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 87..7209, legal mean
  102.3770 (min 84, max 111), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (23rd/24th consecutive)**: the same filter
  (serves_classes CONTAINS the class token, CSV priority order, `s5_index
  key legal` lines) reproduces the published keys-16831.txt AND the
  published keys-17004.txt byte-exact from the published u61 children CSV
  (both re-verified this session against the CSV fetched fresh at 17:39Z),
  and the class-17180 rows produce this kit's keys-17180.txt.
- **Full-registry cross-check (2,062-row combined registry = 1,927-row
  0900z published-verdict-rows.csv + 66-row 1450z addendum + 57-row
  addendum-2 + 4-row 16246 closure CSV + 8-row addendum-3, all
  published)**: 1 pre-measured key among the 61 -- 561868 (LOSS(2)
  two-impl @30M battery, measured by the 17004 battery this session and
  incorporated into the registry by addendum-3). The other 60 keys are
  first cold-starts under this lineage. 561868 is skipped as pre-measured
  per the lane convention (no re-measurement; its published raws remain
  the evidence).
- **Dual-service 5 keys**: 563582 (serves 17180 + 18134, priority 87),
  564289 (serves 17180 + 18958, priority 88), 564991 (serves 17180 +
  19659, priority 90), 494939 (serves 16635 + 17180, priority 105),
  561868 (serves 17004 + 17180, priority 131, pre-measured LOSS(2)).
  Partner status at staging: 18134 closed 0650z (own WIN child 528417 +
  second witness 561903 via the 17004 closure, all adoption-pending);
  18958/19659/16635 have no registry rows for 564289/564991/494939
  (first cold-starts here).

## Kit staging (machine sed from the published 17004 kit)

- Kit staged from the published 17004 kit (1650z, same-session lineage)
  by machine sed (17004 -> 17180). The sed roundtrip (17180 -> 17004)
  reproduces all 6 derived scripts byte-exact (6/6), and the shared
  engines are byte-identical copies: jsreplay.js 845856175d3c...,
  third_impl.js 08ea958ff59c..., k18.csv ece228430fce... (all match the
  published 17004 kit MANIFEST pins; sha-pinned in-script and verified
  at the k18cal run).
- k18cal START bracket PASS 17:42:27Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 / ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792, per the 1450z lesson) /
  ttOverwrites=66,792, clean (all pins match the published lineage).

## Closure (STOP_AT_WIN terminal, 22:24:35Z)

- **Terminal 4/61: WIN child 494939** (dual-service 16635 + 17180,
  priority 105), the fourth key measured in published priority order
  (resume session 2200z; keys 1-3 = 563582/564289/564991, all LOSS(2)
  @15M).
  - gate: 4/4 fresh-cold WIN node-exact @15M — all four passes
    identical on every replay field, result=1, nodes 5,891,759.
  - third: A/B pair-identical WIN @15M — nodes 6,848,751, clean,
    memoPower=22.
  - legal: derived 84 == expected 84 (legal probe + every gate row).
  - verdict CSV row: 494939,1153343854510866433:0,84,15000000,1,
    5891759,1,6848751,15000000,identical (costchild-verdict-17180.csv,
    5 rows, 0 gate/third mismatches).
- Resume disclosure (2200z): the battery was staked 1650z (ck0
  84d1956f2f, 17:43:26Z) and stalled with 0 keys measured; this
  session resumed it from scratch on a fresh host (node v22.23.5,
  cgroup CPU quota 1.0 core — maxpar 1 used instead of the kit
  default 2 after a measured ~60% 2-worker throughput loss on this
  host; solo ~199k nodes/s). All 10 kit files sha256-verified against
  the MANIFEST pins before measurement (fail-closed engine pins also
  enforced in-script at every run). k18cal START bracket re-run PASS
  22:11:59Z (gate node-exact 2,794,769, third 3,206,199
  ttOverwrites=66,792, clean, quads=95,670, memoPower=22; re-run rows
  local-only, the published raw-k18cal files keep the stake-time
  START bracket). Pre-measured 561868 skipped per the cache-reuse
  convention (local marker only, not published, not counted; its
  evidence remains the 17004 battery raws). Two killed-slice resume
  events disclosed (bash wall timeouts at 290s/300s mid-key; partial
  gate passes kept, skip-grep resume, zero lost rows).
- Post-stop key 562780 (LOSS(2) @15M, gate 4/4 node-exact 4,791,797,
  third A/B pair-identical 5,583,613): launched in the race window
  between the terminal worker's exit and the launch loop's
  stop-marker check (the stop check precedes wait -n); disclosed per
  the 16246 post-stop convention, included in the closure CSV.
- k18cal END bracket PASS at 22:28:38Z (manual run; the STOP_AT_WIN
  exit bypasses the launch loop's END block, per the known 1650z
  lesson): gate pp1/pp2 both node-exact 2,794,769; third nodes
  3,206,199 ttOverwrites=66,792, clean, quads=95,670, memoPower=22.
  The published START bracket (1650z host, 17:42:27Z) and this host's
  END bracket both match every pin (node-exact across hosts; wall_s
  is the only environment-sensitive field).
- **56 keys unmeasured (including pre-measured 561868); completeness
  is not claimed.** 0 further stop-first-win markers.
- Dual-service effect (adoption-pending projection): 494939 serves
  16635 + 17180. 16635 has no registry rows for 494939 (first
  cold-start here), so 494939 is the first WIN witness for both
  17180 and 16635 — if adopted, a dual-closure WIN (the
  826480/26782 pattern).
- Cross-host xcheck of the terminal key: **pending** per the 1500z
  closure convention (fresh-cold reproduction by a later session).
- audit_17180.py latent path bug recorded (not fixed; scripts are
  pinned at stake time): ROOT resolves to the scripts/ directory,
  so the script cannot find input/keys-17180.txt or output/raw/ from
  any CWD; inherited unchanged through the published sed chain
  (12200 -> ... -> 17004 -> 17180). Its "0 WIN rows" invariant also
  predates STOP_AT_WIN WIN closures, so the closure audit is the
  raw-side checks above (4/4 node-exact, pair-identical thirds,
  legal match, build_verdict 0 mismatches, k18cal brackets), per the
  29828 closure convention; audit-output.txt published (4 PASS + the
  terminal's expected WIN-row FAIL). No pinned file was changed;
  closure additions are output-side only, and MANIFEST-sha256 pins
  remain the stake-time state (README/claim doc updates per the
  29828/16246 convention).


## Session log

research/log/2026-12-22-17004-battery-1650z.md (stake session log; the
17180 stake is recorded in the claim) and
research/log/2026-12-22-17180-battery-closure-2200z.md (closure
session log, 2200z resume).
Claim: research/claims/2026-12-22-1650z-17180-battery-claim.md
