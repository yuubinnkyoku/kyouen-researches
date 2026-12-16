# n11 pin-horizon b37+b40+b41 x1mount addendum kit — 0505z session, 2026-12-16

Same 0453z session, second kit. The main-only xcheck kit
(`n11-pinhz-b37-40-41-mainonly-xcheck-0453z-20261216`, MAINONLY_OK
checks=181 BAD=0) was built and published while the knowledge mount
appeared unreachable; minutes later the mount
(`/home/user/knowledge/kyouen-research`) became reachable in this
environment. This addendum executes exactly the mount-dependent
layers that kit disclosed as NOT executable, against the live mount:

- **A1** fleet pins re-hash: 230th and 160th lane copies of host_bin
  (36542394...) and third_impl.js (08ea958f...) both == pins; pinned
  worklist sha256 202992f5... == both copies (230th and 154th lanes).
- **A2** bank vs main: all 80 bank files (b37 27 + b40 27 + b41 26)
  sha256 == the main kits' MANIFEST-sha256 entries; the 56 non-empty
  bank files' git blob SHAs == the 0453z kit's fetch evidence blobs
  (the 24 zero-byte .err files cannot be API-fetched and are covered
  by MANIFEST); live bank re-hash == recorded blobs.
- **A3** X1-style published-verifier reruns: staged bank output +
  main non-output, each published verifier run 3x: PINHZ37_OK
  checks=79 BAD=0, PINHZ40_OK checks=77 BAD=0, PINHZ41_OK checks=71
  BAD=0, rc=0, stderr empty, byte-identical triple runs, and each
  rerun log is byte-identical to the published 0419z chain-2 X1 log.
- **A4** fresh walk (captured 05:05Z, restricted to the 0419z walk's
  directory set): 6,625 lines = std 3,387 + third 3,183 + esc 13 +
  variant 42; delta vs 0419z = +49 / -0: 185th class-14102 lane +12
  (r3289.third.done, r3290-r3294 done+third, r3295.done), _n11-120th
  -lane +37 (545-581.done, variant class, absent from the 0419z
  capture, no other additions). **r3338 NOT marked: the r634 group
  far row remains the sole open-set member.**
- **A5** 185th lane observation (captured 05:05Z): LANE14102_START
  04:10:08 pins fleet prefixes and deadline 1797401407; k18cal
  calibration OK; queue 56 rows r3284..r3339 with r3338 at position
  55; r3294 third INDET at 30M recorded as "0 30000001 30000000
  indef" and the lane moved on; **stall observation: last log line
  04:45:38 (r3295 gate done), r3295.third.A written 04:45, third.B
  and third.done absent, no log advance for ~20 min at capture
  time.** The lane is in flight and NOT touched by this session.

`X1MOUNT_ADDENDUM_OK checks=38 BAD=0`, all scripts 3-run
byte-identical, stderr empty.

## Epistemic status

- Verdicts NOT consumed; result=1/2 values are per-row df-pn gate
  results at pinned caps, NOT board verdicts; WIN/LOSS adjudication
  is chain-owner-only. **The 11x11 empty board remains UNKNOWN.**
- The 185th lane is owned by the 0419z session's launch (claim
  282feb1b); this session only observed it. The r3338 gate pin
  obligation is NOT discharged: r3338 is unmarked and unmeasured.
- check.py/build.py not run (no repo checkout; customary disclosure).
- User PC unreachable (scheduled-task run); the mount is the synced
  research directory, which is exactly what A1/A2/A5 read.

## Contents

- `scripts/x1mount_addendum.py` — the verifier (run from repo root:
  `python3 research/experiments/n11-pinhz-b37-40-41-x1mount-addendum-0505z-20261216/scripts/x1mount_addendum.py <root>`)
- `output/` — x1-b37/b40/b41 rerun logs ×3 + .err ×3, addendum-run
  ×3 + .err ×3
- `evidence/bank-blobs.json` — 80 bank git blob SHAs
- `evidence/lane14102-log-0505z.txt`, `lane14102-queue.txt`,
  `lane14102-output-listing-0505z.txt` — captured lane state
- `walk-index-0505z.txt` — captured fresh walk (6,625 lines)
