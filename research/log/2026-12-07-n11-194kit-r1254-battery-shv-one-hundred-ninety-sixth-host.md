# 2026-12-07 n11 196th host: second-host verification of the 194th kit (r1254 indef-100m battery)

Long-term lane session (~14:55-15:0xZ). Latest main re-checked at
session start (HEAD `09dc387e`, K1809 planar) and again immediately
before push (unchanged; 195th was the last used n11 host ordinal, so
this kit takes 196th).

## Work item: 194th host kit SHV (unclaimed in the resume notes)

The 191st-host resume list named the 194th kit (r1254 exploratory
100M battery, push `40730291`) as published-but-unverified. This
session verified it on an independent host without re-running any
search:

- Mirror fetch from live main via the github_app connector, written
  straight to the sandbox FS (no model-context transcription):
  18/18 git blob sha1 exact, MANIFEST-sha256 17/17, MANIFEST
  self-hash pinned.
- Full re-derivation from the raw transcripts: k18cal (pp1==pp2,
  fields 4-8 `88,0,15000000,2,2794769`, third prefix exact), gate
  (4/4 node-exact `95,0,100000000,1,40839599`, wallS 197/181/188/186
  excluded, resolution below budget), third (A/B node-identical on
  fields 1-8,10-, result=1 @ 48,950,725, wallS 317.18/323.87
  excluded, clean + quads/ttOverwrites/memoPower pins), two-impl
  agreement on the result, row-key consistency.
- Upstream live re-fetch from the 193rd host kit: lane-log INDET lines
  (12:09:23/12:11:31/12:15:55/12:18:12Z) exact; results CSV row
  `1254,...,30000000,0,30000000,None,...` (gate-indef-30m, the
  segment's only indef row per verify-report `indef_rows=[1254]`);
  30M raw replays (`replay,0,5,95,0,30000000,0,30000000` and
  `third,1254,5,95,95,0,30000001,...runlimit:cap`) confirm the
  battery's premise and that the pinned 30M lane records are
  unchanged.
- 32-gate driver, 3 runs byte-identical, ALL PASS, rc=0; capture
  convention stdout + `rc=0` line. Tamper controls live-measured then
  pinned: T1 {0.2,1.1}, T2 {0.2,1.1,3.2,3.5}, T3 {0.2,1.1,4.1,4.2},
  T4 {0.2,1.1,3.4}, T5 {3.2} (fail-closed wrong-pin; the /tmp copy's
  10.1 miss is a path artifact of the copy, disclosed).
- Driver bug caught before pinning: gate 6.2 first indexed the
  truncated replay-field slice for the key check (keys live at full
  split indices 9-10); fixed and re-run.

## Parallel-session state (not interfered with)

- 8956 lane completed 14:58:12Z (LANE8956_DONE, 54/54); 5535 lane in
  progress (r1687 at 15:02:49Z); the 189th battery (r818/r847,
  class-16901) completed 14:57:23Z (BATTERY100M_ALL_COMPLETE:
  r818 result=2 @31,239,701 gate / 36,984,239 third; r847 result=1 @
  33,154,651 gate / 38,788,872 third). All three are driven by the
  live parallel 194th-host session (5535 writes ongoing), which owns
  their collection/publication; this session did not relaunch or
  duplicate them.

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes (12857 included)
UNKNOWN at all times. Verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes/wall_s are
df-pn bookkeeping. This kit is a reproducibility verification only; no
search was run. check.py/build.py not run (sandbox has no repo clone;
customary disclosure).
