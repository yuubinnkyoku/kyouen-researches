# class-4725 lane: automated 60M side-escalation watcher, 2026-12-13 ~13:25Z

Side-escalation watcher for the 175th-lane class-4725 segment (probe
worklist rows 2332-2387; lane claim 6a4d3cc6, takeover+resume history in
the 1200z session log `research/log/2026-12-13-n11-7791-completion-1200z.md`
and the takeover-resume xcheck kit
`n11-takeover-resume-xcheck3-1200z-20261213`). Adapted byte-for-byte in
logic from the published class-4137 watcher
(`n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213`); only paths, the
row range (2332-2387) and the facts file differ.

## What the watcher does

A detached watcher (`scripts/watcher4725.sh` + `scripts/esc_one4725.sh`,
started 13:24:50Z, pid 3532, deadline ~15:54Z) polls the lane log with
full `cat` reads (stale-cache lesson) and dispatches 60M side
escalations for exactly the two row shapes the lane protocol leaves
open at its 30M cap:

- `gate-indef-30m` rows -> full escalation (gate 60M 4-pass battery,
  then third A/B pair at 60M if the gate resolves; auto-extends to 90M
  if 60M is still INDET);
- gate-resolved rows with "third INDET at 30M" -> third-only A/B pair
  at 60M (same 90M auto-extension).

The watcher never writes into the lane directory and is resume-safe
(per-row `.esc.done` / `.esc.indef60` / `.esc.CONFLICT` / `.esc.busy`
markers; per-pass `.out` content validation). It processes one row at a
time (sequential, 1 core on top of the lane driver; total 2 processes
on the 2-core container). Escalation raws are published to this kit as
each row completes (kwork-is-mortal lesson from the 1100z container
loss).

## Lane driver death #5 of the day (partial, files survived)

At ~13:16Z the 4725 lane driver (pid 380, launched 12:18:35Z) died
mid-third of r2342: `r2342.third.A.15000000` was written 13:16 but
third.B never appeared, the log stalled at 13:15:08, and a /proc scan
at 13:24Z showed no lane processes. Unlike the earlier full-container
wipes, this killed only the processes: the knowledge-mounted lane
directory (all raws r2332-r2342-partial) survived intact.

Recovery (13:24:24Z, zero progress loss, resume-safe by design):
LANE4725_START pid=3375, deadline 1797179062 (16:24:22Z), pins
re-verified before relaunch (bin 36542394eb3f..., third
08ea958ff59c...); r2340/r2341 SKIP (done), r2342 resumed at the third
stage (third.A cached by content validation, third.B fresh).

## Rows escalated by this watcher (lane 30M evidence)

Both rows below are the first gate-indef-30m rows of the class-4725
segment. Lane raws live in the lane output dir (knowledge mount);
copies are added to this kit per row on escalation completion.

- r2340 (key 1729945206860469000:0, legal 101): 15M 4/4 INDET; 30M 4/4
  node-exact INDET, all four passes `101,0,30000000,0,30000000`; third
  A 15M and 30M both runlimit:cap (`third,2340,5,101,101,0,30000001,...`).
  Lane line 12:54:14Z. Dispatched mode=full 13:24:50Z.
- r2341 (key 1729945206860469120:0, legal 102): 15M 4/4 INDET; 30M 4/4
  node-exact INDET, all four passes `102,0,30000000,0,30000000`; third
  A 15M and 30M both runlimit:cap (`third,2341,5,102,102,0,30000001,...`).
  Lane line 13:11:54Z. Queued behind r2340 (sequential).

## r2340 (key 1729945206860469000:0, legal 101) - WIN-form, RESOLVED side-60M

Lane protocol evidence (in `r2340/lane30m/`): 15M 4/4 INDET; 30M 4/4
node-exact INDET, all four passes `101,0,30000000,0,30000000`
(gate-indef-30m); third A 15M and 30M both `runlimit:cap`
(`third,2340,5,101,101,0,30000001,...`). Lane line 12:54:14Z.

Watcher full escalation (`r2340/esc/`, dispatched 13:24:50Z, finished
13:50:57Z rc=0):
- gate 60M 4/4 node-exact, all four passes identical:
  `101,0,60000000,1,46548012` -> **result=1 (WIN-form) @ 46,548,012
  nodes** (passes at 13:28:36 / 13:31:58 / 13:35:38 / 13:39:27).
- third A/B 60M pair node-identical (fields 1-8,10-, wallS excluded):
  `third,2340,5,101,101,1,56176276,28324899,...` -> **result=1 @
  56,176,276 nodes** (wallS 333.02 / 354.87).
- two-impl agreement (gate=1, third=1); node ratio 56,176,276/46,548,012
  = 1.2069, at the upper edge of the historical band (~1.185, prior
  upper bound 1.206 from the 4137 r2288 kit); recorded as observed, no
  band adjudication here.

## r2341 (key 1729945206860469120:0, legal 102) - RESOLVED side-60M/90M (re-execution addendum below)

Lane protocol evidence (in `r2341/lane30m/`): 15M 4/4 INDET; 30M 4/4
node-exact INDET, all four passes `102,0,30000000,0,30000000`; third
A 15M and 30M both `runlimit:cap` (`third,2341,5,102,102,0,30000001,...`).
Lane line 13:11:54Z. Dispatched mode=full 13:50:57Z (sequential after
r2340); the watcher/container died after dispatch (watcher.log has no
finish line for r2341), so the original escalation raws were lost with
the container. Completed by the third-host re-execution below.

## r2341 addendum (21:20Z, 2026-12-13): third-host re-execution - RESOLVED

The published `scripts/esc_one4725.sh` (sha256
`a817a5b04bc4d4b5540c2961093bea14943ee0d5c538691fd5d903ba0cb0db62`,
byte-exact) was re-run as `esc_one4725.sh 2341 full` on a third host
(this lane's verification sandbox; no lane-container state), from the
same pinned assets re-verified before the run: `host_bin` sha256
`36542394eb3f7ab0...` (full pin in Pins below), `third_impl.js`
`08ea958ff59c3234...`, input csv `0a818aa5f092c0b8...`, facts row
`2341,1729945206860469120:0,102` from the lane mount. The host imposes
a per-call time limit, so the run was executed as several foreground
invocations of the same resume-safe script; the published `esc.log`
shows the interrupted invocations and the `cached:` lines that prove
content-validated resume with zero partial-file contamination.

Results (`r2341/esc/`):

- gate 60M 4/4 node-exact, all four passes identical on fields 4-8:
  `102,0,60000000,2,54764901` -> **result=2 (LOSS-form) @ 54,764,901
  nodes** (pass walls ~114 s each on this host, ~2.3x lane speed;
  pp1/pp2 byte-identical by equal integer wall_s, pp3/pp4 differ only
  in wall_s).
- third A/B 60M pair node-identical (fields 1-8,10-; wallS excluded):
  `third,2341,5,102,102,0,60000001,29830835,...,runlimit:cap` ->
  **INDET at 60M** -> protocol auto-extension to 90M.
- third A/B 90M pair node-identical:
  `third,2341,5,102,102,2,65723878,32622836,...,clean` ->
  **result=2 @ 65,723,878 nodes** (wallS 187.86 / 186.87).
- two-impl agreement (gate=2, third=2); node ratio
  65,723,878/54,764,901 = 1.2002, inside the historical band
  (~1.185, prior upper bound 1.206 from the 4137 r2288 kit / r2340's
  1.2069); recorded as observed, no band adjudication here.
- markers: `r2341.esc.gate` = `2 54764901 60000000 esc`;
  `r2341.esc.done` = `2 65723878 90000000 esc (gate 2/54764901)`;
  exit 0, `R2341ESC_DONE result=2 agrees with gate 2`.

With this addendum both gate-indef-30m rows of the class-4725 segment
are side-resolved (r2340 WIN-form @60M, r2341 LOSS-form @60M gate /
90M third). r2341's FINAL profile is two-impl row-closed
(gate-decided, third-agreeing), consistent with the 33 precedent
two-impl rows of the 175th lane. All rows remain adoption-pending
scratch; no verdict is consumed.

## r2347 addendum (23:05Z, 2026-12-13): third-host full battery - RESOLVED

The 4725 lane froze at 14:17Z mid-gate on r2347 (only pp1 of the 15M
gate battery completed: `96,0,15000000,0,15000000`, INDET runlimit) and
the lane deadline (16:24:22Z) passed unpublished; the 2135z frozen-state
audit documented the partial. This addendum closes the row with a
complete side battery on a third host, using `scripts/esc_one4725.sh`
byte-exact (mode=full: gate 60M 4-pass + third A/B 60M pair):

- gate 60M 4/4 node-exact `96,0,60000000,1,24922518` -> result=1
  (WIN-form) @ 24,922,518 nodes;
- third 60M A/B pair node-identical (wallS excluded) result=1
  @ 29,721,211 nodes, clean; two-impl agreement gate=1 / third=1;
- `.esc.done` = `1 29721211 60000000 esc (gate 1/24922518)`;
- node ratio third/gate 1.1925 (inside the historical band).

Protocol note: the esc ladder measures the gate directly at 60M, so
the lane's 15M/30M intermediate rungs were skipped; a 60M-resolving
4/4 battery is a complete, strictly-more-informative measurement than
the partial 15M state. Assets re-verified before the run: host_bin
36542394..., third_impl.js 08ea958f..., r2347.input.csv
f815a7f6... == lane-mount pin, key/legal == the pinned worklist facts
(row 2347: 1729945206880485376:0, legal 96). A first execution of this
battery (22:4xZ) was lost to a sandbox environment reset before
publication; the re-run reproduced every node count exactly
(deterministic engine) and the published raws are from the re-run.
Machine verification of the published raws: gate 4/4 node-exactness,
esc.gate/esc.done marker consistency, third pair identity, two-impl
agreement, esc.log conflict-marker absence, lane-side partial raw
INDET form - 13 checks, 0 BAD.

r2347 is two-impl row-closed (gate-decided, third-agreeing), the same
FINAL profile as r2340/r2341. All rows remain adoption-pending scratch.

## Files

- `scripts/watcher4725.sh`, `scripts/esc_one4725.sh` - the exact
  scripts as run.
- `watcher.log` - dispatch/finish log as of this commit (13:24:50Z
  start, r2340 full 13:24:50->13:50:57 rc=0, r2341 full dispatched
  13:50:57); updated in follow-up commits.
- `r2340/` - per-row: `input/` (lane input csv, sha-pinned worklist
  derivative), `lane30m/` (the lane's own 15M/30M raws proving the INDET
  state), `esc/` (60M escalation raws + esc.log + markers).
- `r2341/` - same structure; `esc/` holds the third-host re-execution
  raws of the 21:20Z addendum (gate 60M 4-pass, third 60M + 90M pairs,
  esc.log, `.esc.gate` / `.esc.done` markers).
- `r2347/` - same structure; `lane15m/` holds the lane's partial 15M
  pp1 raw (INDET runlimit, the frozen state); `esc/` holds the
  third-host full-battery raws of the 23:05Z addendum (gate 60M
  4-pass, third 60M pair, esc.log, `.esc.gate` / `.esc.done`).

## Pins

- gate engine `bin/host_bin` sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  (same as all prior lanes and escalation kits; cmp-verified copy in the
  lane dir, re-verified after the driver death).
- third impl `third/third_impl.js` sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (k07 kit pin).
- per-row input csvs (pinned probe worklist derivatives):
  r2340 0e39f7f47537149c015d205e59877cd9ad98d1210c41cc098f70b2fb48f05c22,
  r2341 0a818aa5f092c0b82308ea75136011530f4b4179bca9bf00909bc00153a9e4d7,
  r2347 f815a7f621a6c023cd42c4459d37d5534a0b7852fa9595b2a66a78af2f98c6d9.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending scratch;
verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only. Nodes
are df-pn ledger counts, not wall time. check.py/build.py not run (no
repo checkout in sandbox; n11-lane convention). The lane itself
continues (r2343+ in progress at publication time; deadline 16:24:22Z,
resume-safe by design; the watcher keeps servicing escalation triggers
until ~15:54Z).
