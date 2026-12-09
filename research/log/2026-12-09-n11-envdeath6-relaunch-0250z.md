# 2026-12-09 n11 env-death wave 6 + same-session relaunch (~02:50Z)

## Event

The hosting env of this session (owner of 34197/15601/5160/14171 per
claims bf55f70a/e6d64e85/6552ebd5, and the r2795 indef-100M battery per
prereg dc4b7a33) died ~02:37-02:40Z (6th wave of the day), killing all
5 background streams. Diagnosis: lane logs silent from 02:33:38Z, load
average 0.07 at 02:50Z with no host_bin/node/battery processes, two
"Koyeb remote command" bash failures, and /home/user/publish +
/home/user/kwork wiped (non-mount paths). The knowledge mount survived
intact (all primary raws preserved).

## Preserved state at death (primary raws on the mount)

- r2795 battery: k18cal OK (02:32:50Z) and **gate pp1 complete:
  WIN(1) @52,449,892 @100M, wall 257s** (r2795.100000000.pp1.out,
  written 02:37:08Z). pp2-4 + third pair not run. The 30M gate was 4/4
  INDET, so pp1's decisive WIN(1) at 100M is the row's first decisive
  gate signal (pending 4/4 node-exact confirmation from pp2-4).
- 34197: r3051 closed, r3052 gate in flight (lost, resume-safe).
- 15601: r2816 closed, r2817 gate in flight (lost, resume-safe).
- 5160: r1424 gate 30M 4/4 node-exact WIN(1) @15,504,428 (02:37:09Z),
  third pair not started.
- 14171: r2770 closed full-INDET (staged 100M battery, kit log 309c70c2),
  r2771 gate in flight (lost, resume-safe).

## Relaunch (same session, 02:50:38-43Z, no new claim needed — claims unchanged)

All 5 streams relaunched with the same deadline epoch 1796794860
(05:41Z): 4 lane drivers (nice 19) + the r2795 battery (un-niced,
resumes at gate pp2 via the "# replay_done" skip guard; k18cal and pp1
byte-preserved). Drivers SKIP through done rows to their in-flight
positions. No verdict consumed; all rows adoption-pending scratch.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 34197, 15601,
14171, 5160) UNKNOWN at all times. WIN/LOSS adjudication chain-owner
only. nodes/wall_s are df-pn bookkeeping, not win/loss distance.
check.py/build.py not run (no repo checkout; customary disclosure).
Computer unreachable (scheduled task).
