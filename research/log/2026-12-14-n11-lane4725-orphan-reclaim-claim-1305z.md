# n11 lane4725 orphan-reclaim claim (2026-12-14 1230z long-term lane session, ~13:06Z)

## What happened: the 1221z relaunch driver died with its container

The 1221z session's lane4725 relaunch (claim d905d6a6, log
`2026-12-14-n11-4725-esc-battery-resume-claim-1221z.md` family)
stopped mid-row: the last lane4725.log entry is
`12:34:22 r2347 30M 4/4 node-exact result=1 nodes=24922518`, and no
file in the lane output dir has been modified since 12:34Z
(observation at ~13:04Z, 30+ min silent; a 30M third pass at the
fleet-normal rate would have produced r2347.third.A.30000000 within
minutes — this is far beyond one full pass-cycle of log lag, the
death-diagnosis threshold in the lane READMEs). The 1221z session
has published nothing since 12:21Z; its container ended and took
the driver with it (known mortality pattern).

Zero completed-work loss: per-pass `# replay_done` guards + per-row
`.done` / `.third.done` guards are intact; the SKIP scan on relaunch
re-verifies them.

## Lane state at reclaim (machine-read this session)

- gate done: r2332-r2347 (16/56 rows; r2340/r2341 gate-indef-30m,
  r2343 indef at 15M per results CSV rows — esc-battery
  jurisdiction, unchanged).
- third done: r2332-r2346 (15 rows pair-identical or indef-marked).
- r2347: gate done @30M (result=1 @24,922,518); third.A @15M exists
  with result=0 (runlimit:cap) — the driver's cap loop moves to 30M;
  third A/B @30M pending. 40 rows fresh (r2348-r2387).

## Takeover scope

This session (1230z long-term lane, owner of this hour's r7026 /
r7027 / census publications) reclaims the class-4725 lane ONLY.
Pins re-verified byte-exact just before this push:
probe-worklist.csv 202992f5..., bin/host_bin 36542394...,
third/third_impl.js 08ea958f..., input/k18.input.csv 40a6aa78...
(k18cal gate OK already recorded in-lane; the driver re-checks on
launch). No other lane is touched.

## Launch

- Same pinned script `scripts/lane4725.sh`, launched with
  `setsid nohup nice -n 19 bash scripts/lane4725.sh <now+7200>`
  from the lane directory. Deadline +7200s is a safety stop only;
  the driver is resume-safe on any mortality (environment lesson
  updated this session: plain `nohup &` dies at the bash-call
  boundary in this container class, but a `setsid`-detached child
  survives across bash calls — verified empirically with a 25s
  probe process before this launch; per-pass guards make any
  residual mortality lossless).
- CPU budget: 1 single-threaded driver, nice 19. No other compute
  owned by this session. Within the ~4-parallel guideline.
- Resume behavior: r2332-r2346 SKIP (done), r2347 resumes at third
  A/B @30M (15M third.A result=0 is a valid cap-loop step, not
  stale), r2348-r2387 fresh.

## Obligations carried (unchanged)

- r2377 == r363 (class 5830, backward cache-sourced) and
  r2380 == r7038 (class 5842, forward): both documented in
  pincheck_4725_completion.sh; the r2380 measurement here ARMS the
  r7038 pin (r7038 must reproduce r2380's values when the
  class-5842 lane runs; two of class-5842's three pins are already
  side-pre-verified — r7026 kit fd621400, r7027 kit 2384c995,
  census kit e50c0849).
- Completion path: complete_4725.sh one-shot (assembler ->
  consolidate -> gather -> parse-exact verify -> pincheck -> kit
  staging) on LANE4725_DONE; harvest belongs to the lane-owning
  session per start-time rule.

Epistemics unchanged: standard 11x11 empty board UNKNOWN; all rows
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts,
not distances. check.py/build.py not run (no repo checkout in
sandbox; n11-lane convention). User's computer unreachable
(scheduled task run).
