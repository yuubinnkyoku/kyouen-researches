# n11 pin-horizon b37+b40+b41 main-only xcheck kit (third independent verification) — 0453z session, 2026-12-16

## Context

- The 0419z session published the combined b37/b40/b41 xcheck kit
  (`research/experiments/n11-pinhz-b37-40-41-xcheck-0419z-20261216`,
  commits 3fe25cb0/3278f802/e2dbf363/380c35f1, 547 checks BAD=0) and
  launched the 185th class-14102 lane at 04:10:00Z
  (`research/log/2026-12-16-n11-lane14102-launch-claim-0415z.md`,
  claim 282feb1b). Open set at that point: r634 group (far r3338,
  gate-only) only; r2026==r30015 group CLOSED by b41.
- This session ran as a scheduled task with **no access to the user's
  PC and no access to the knowledge mount** (`file_system` connector
  unreachable). It therefore could not rerun the published kit
  verifiers against mount output, read partner lane raws, re-hash the
  fleet binary, or re-verify the pinned worklist against the mount
  copy. Instead it performed a **main-only third verification**: every
  artifact was fetched byte-exact from main via the GitHub API (git
  blob SHA recorded at fetch, 118/118 identical,
  `evidence/fetch-blobs.json`), and all facts were re-derived with an
  implementation written from scratch for this kit
  (`scripts/mainonly_xcheck.py`). Neither the published kit verifier
  code nor the 0419z xcheck script code was read or used.
- At push time main HEAD was 989fce41 (04:57:23Z, the parallel 0455z
  q=4 m=50 claim; m=46..49 deferred to parallel claims
  f07db183/17483c42/2d3c2a1e/843d615b). No overlap with this kit's
  paths.

## What was verified (`MAINONLY_OK checks=181 BAD=0`, 3-run byte-identical, stderr empty, rc=0)

- **M0** manifests of all 5 kits (b37 34 + b40 34 + b41 32 + 0419z 75
  + x5 4 entries) re-hashed locally, bad=0; zero-byte files re-created
  locally and matched against the empty-stream sha256.
- **M1** fetch integrity: 118 git blob SHAs recomputed locally ==
  fetch-time SHAs; the 0419z kit's `evidence/main-listings.json` (103
  files captured on main at 04:19Z) shows **no drift** vs this
  session's 04:53Z fetches; all 4 claim documents fetched both at
  their claim commit (API `sha`-pinned reads) and at current main:
  at-commit blob == kit `claims-atcommit` == kit `claims-main`
  (b37-original 0c9689ba, b37-reclaim 48bfce45, b40 6726bf14,
  b41 7d087550).
- **M2** independent re-derivation of every b37/b40/b41 fact from
  main-published raws: driver sha256 == pinned (29b6155a / 38b8579d /
  b2f08caf), fleet pins in every driver, gate batteries 4/4
  node-exact vs driver-pinned ledgers, third A/B pairs node-identical,
  b37 split-origin shape (wallS 28/28/65/65, node-exact), b41
  escalation ladder (r2026 third@40M result=1 nodes=34,311,625 clean,
  no 60M files; r30015 15M INDET -> 30M decisive 29,074,428; far ==
  partner escalated third; cross-impl agreement; third/host ratio
  1.180 in band), input.csv printf form, worklist line agreement,
  stderr 0 bytes, claim-before-measure for all 4 claims.
- **M3** claim documents: committer dates == pinned, scope mentions,
  worklist sha / fleet pin citations where present, UNKNOWN
  disclosure in all four.
- **M4** walks: 0419z 6,576 lines (std 3,381 + third 3,177 + esc 13 +
  variant 5, r2026.third.esc.done = variant per 0419z convention);
  0354z 6,562; delta +14 = b41 bank +3 + 185th lane +11, 0 removed;
  r3338 NOT marked (r634 group open); x5closeout verdict line.
- **M5** cross-agreement with the published 0419z chain-2: all 18
  0419z output logs byte-identical within triples, verdict lines
  match (PINHZ37 79 / PINHZ40 77 / PINHZ41 71 / X2PARTNER 166 /
  X3X4CLAIM 40 / X5CURRENT 34, all BAD=0), and **every value this kit
  re-derived in M2 appears verbatim in the 0419z X2 log**. No
  discrepancy between this third implementation and the published
  chain-2 is known.

## Not executable this session (disclosed, not claimed)

X1-style published-verifier rerun, X2-style partner lane raw reads,
fleet binary re-hash, pinned-worklist mount re-verification: all
mount-dependent, mount unreachable. The 185th lane harvest likewise
requires the mount and is left to a later session.

## Status

- Verdicts not consumed; WIN/LOSS adjudication remains chain-owner
  only. **The 11x11 empty board remains UNKNOWN.**
- r634 group (far r3338) remains the sole open set member; the 185th
  class-14102 lane is in flight (launched 04:10:00Z, not harvested
  here).
- check.py/build.py not run (no repo checkout; customary disclosure).
