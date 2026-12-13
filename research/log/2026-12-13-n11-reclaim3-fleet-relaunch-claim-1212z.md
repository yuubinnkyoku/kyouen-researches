# n11 lane container reclaim #3 + full fleet relaunch (2026-12-13 1100z session, 12:12Z)

## What happened

At ~12:05Z this session's execution container was reclaimed (third
wipe of the day for the 4137 lane lineage: ~07:30Z, ~09:16Z, ~12:05Z;
the bash tool returned sandbox_unavailable / "sandbox was not found").
All four processes died:

- lane7791.sh driver (pid 996, relaunched 11:06Z after the 1000z
  container reclaim) - died mid-gate of r2540 (r2539 fully done:
  result=2 @6,655,160, third pair @7,628,460).
- lane20418.sh driver (pid 997) - died mid-third of r8225 (gate done:
  result=2 @9,845,678, third pair @11,644,822 completed 12:05:23 per
  the log; r8225 fully done).
- lane4137.sh driver (pid 271) - died mid-third of r2296 (gate done:
  result=2 @3,746,032, third pair @4,329,590 completed 12:02:03).
- watcher4137.sh (pid 273) - died idle between dispatches.

/home/user/kwork was wiped (non-durable scratch). The knowledge mount
survived intact; zero completed-pass loss anywhere (per-pass
replay_done guards + per-row .done guards, by design).

## DATA LOSS DISCLOSURE: r2292 escalation raws (not yet published)

The watcher's r2292 thirdonly 60M escalation, completed ~11:40Z in the
wiped container (rc=0, result=1 @30,758,630 third pair node-identical,
gate 1 @26,006,514, ratio 1.1827 - recorded in the 1154z-era session
state), had NOT yet been published as a kit; its raws lived only under
/home/user/kwork/esc4137/r2292/ and were destroyed. Only the summary
numbers survive (this claim). Mitigation, already in motion: the
restored watcher re-dispatched r2292 thirdonly at 12:10:00Z (the lane
log's durable trigger line "r2292 third INDET at 30M" still matches).
The engine is node-deterministic, so the re-run must reproduce
result=1 @30,758,630 exactly; agreement will be a fresh-vs-fresh
determinism cross-check, and the raws will be published as a kit
immediately on completion (before any further wipe). LESSON
(recorded for all sessions): escalation raws must be pushed to the
repo as soon as an escalation completes; kwork is mortal.

## Relaunch (12:07-12:10Z, zero progress loss)

- lane7791.sh relaunched 12:07:12Z, new deadline 1797176400
  (15:00Z): r2539 SKIP (done), r2540 resumed. 40/56 done at relaunch.
- lane20418.sh relaunched 12:07:41Z, new deadline 1797179400
  (16:30Z): r8225 SKIP (done), r8226 started. 32/59 done at relaunch.
  The old 14:20Z deadline would have stopped this lane ~4-6 rows
  short (ETA ~14:45Z at ~6 min/row); the relaunch deadline fixes that.
- lane4137.sh relaunched 12:07:40Z, deadline 1797179400 (16:30Z):
  r2296 SKIP (done), r2297 started. 21/56 done at relaunch.
- watcher4137.sh restored byte-identically from the published kit
  n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213/scripts/
  (esc_one.sh 6428B, watcher4137.sh 2987B, UTF-8, verified against
  the repo blobs), marker seeds r2280/r2281/r2288/r2289 .esc.done
  re-created from the published values (r2280 "1 30786090 60000000
  esc", r2281 "1 30929258 60000000 esc", r2288 "1 51729203 60000000
  esc (gate 1/43554336)", r2289 "2 31412128 60000000 esc (gate
  2/26342630)"); relaunched 12:10:00Z pid 757, deadline 1797180900
  (16:55Z, driver deadline +25min per convention).

## Fleet state at 12:12Z

- 7791: 40/56, r2540 in progress, ETA ~13:30Z. complete_7791.sh
  one-shot ready; on completion this session runs it and publishes
  the completion kit.
- 20418: 32/59, r8226 in progress, ETA ~15:30Z at ~6 min/row (27
  rows). complete_20418.sh one-shot staged this session (see the
  1210z fleet status claim).
- 4137: 21/56, r2297 in progress. 35 rows left at ~8-12 min/row;
  will not finish by 16:30Z; later sessions continue (resume-safe).
- 4725 (1000z container): 5/56 at 12:05Z, running, not touched.
- 8522: still deferred (fleet at 4 concurrent with 4725; 2-core
  host). Launch after 7791 completes if this session survives.

Epistemics unchanged: standard 11x11 empty board UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
chain-owner only; nodes are df-pn ledger counts, not distances.
