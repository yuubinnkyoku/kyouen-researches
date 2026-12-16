# n11 pin-horizon b37+b40+b41 x1mount addendum — 0505z, 2026-12-16 (same 0453z session)

## Context

The 0453z main-only xcheck kit
(`research/experiments/n11-pinhz-b37-40-41-mainonly-xcheck-0453z-20261216`,
MAINONLY_OK checks=181 BAD=0, commits fc8c1895/534177ed/5f9d1463) was
built while the knowledge mount appeared unreachable in this
environment, and explicitly disclosed as NOT executable: X1-style
published-verifier reruns, fleet binary re-hash, pinned-worklist
mount re-verification, and bank-vs-main comparison. Minutes after
that publication, the mount
(`/home/user/knowledge/kyouen-research`) proved reachable in this
same session. This addendum kit
(`research/experiments/n11-pinhz-b37-40-41-x1mount-addendum-0505z-20261216`)
executes exactly those disclosed layers. No new adjudication.

## What was executed (`X1MOUNT_ADDENDUM_OK checks=38 BAD=0`, 3-run byte-identical, stderr empty)

- **A1** fleet pins: host_bin 36542394... and third_impl.js
  08ea958f... re-hashed from BOTH the 230th and 160th lane copies ==
  pins; pinned worklist sha256 202992f5... == both copies (230th,
  154th).
- **A2** bank vs main: 80/80 bank files sha256 == main kit
  MANIFEST-sha256 entries; 56 non-empty bank git blobs == the 0453z
  fetch evidence (24 zero-byte .err covered by MANIFEST only, since
  API fetch cannot return 0-byte files); live bank re-hash ==
  recorded blobs. Banks are a strict subset of main output (main has
  8 extra 0-byte rr*.err reclaim-stderr files per b37/b40 kit, not
  in the banks; zero content differences).
- **A3** X1 reruns: bank output + main non-output staged fresh;
  published verifiers 3x each: PINHZ37_OK checks=79 BAD=0, PINHZ40_OK
  checks=77 BAD=0, PINHZ41_OK checks=71 BAD=0, rc=0, stderr empty,
  byte-identical triples, and every rerun log byte-identical to the
  published 0419z chain-2 X1 log.
- **A4** fresh walk (05:05Z, restricted to the 0419z walk dir set):
  6,625 = std 3,387 + third 3,183 + esc 13 + variant 42; delta vs
  0419z = +49/-0 = 185th lane +12 (r3289.third.done, r3290-r3294
  done+third, r3295.done) + _n11-120th-lane +37 (545-581.done,
  variant class, absent from the 0419z capture; no other additions).
  **r3338 NOT marked: the r634 group far row remains the sole
  open-set member.**
- **A5** 185th lane observation (captured 05:05Z, not touched):
  LANE14102_START 04:10:08 pins fleet prefixes + deadline 1797401407;
  k18cal OK; queue 56 rows with r3338 at position 55; r3294 third
  INDET at 30M recorded "0 30000001 30000000 indef", lane moved on;
  **stall observation: last log line 04:45:38 (r3295 gate done
  result=2 @6,253,287), r3295.third.A written 04:45, third.B and
  third.done absent, no log advance for ~20 min at capture.** The
  lane may have stalled or be under sync lag; the next session
  should re-poll before harvesting. r3338 is unmeasured and its gate
  pin obligation is NOT discharged.

## Status

- Verdicts not consumed; result=1/2 are per-row df-pn gate results,
  not board verdicts; WIN/LOSS adjudication is chain-owner-only.
- **The 11x11 empty board remains UNKNOWN.**
- check.py/build.py not run (no repo checkout; customary
  disclosure). User PC unreachable (scheduled-task run); the mount is
  the synced research directory that A1/A2/A5 read.
