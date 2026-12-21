# 2026-12-07 n11 180th host kit 3: second-host verification of the 177th exploratory 100M battery (class-5690 r1079/r1112/r1119)

Session: 2026-12-07 long-term lane, 180th host (same session as kits
1-2: the 178th battery second-host verification and the class-31600
third-60M backlog closure).

## What was verified

The 177th host's exploratory 100M battery for the three gate-indef-30m
rows of the class-5690 segment 1075-1127 battery (r1079, r1112,
r1119), published at commit fb394c58/cff554c9.

## Method and result

- All 27 published files fetched byte-exact via
  `github_app.get_file_contents` (`resource.text`; the line-wrap-safe
  path — `open_url` is not used for byte-exact retrieval).
- G1: MANIFEST-sha256 re-hash: 27/27 exact.
- G2-G8 (`verify_177th_battery.py`, written independently for this
  kit): k18 calibration pins exact; gate 4/4 node-exact per row at
  100M with result=2 and nodes equal to the published values; third
  A/B pairs node-identical (fields 1-8,10-) with result=2 and nodes
  equal to the published values; two-implementation agreement; row
  key/legal identities match in every transcript; the lane
  EXPLORATORY lines agree with the raws; every resolving node count
  strictly exceeds the 30M budget.
- Upstream cross-check: the 175th results-gate-5690.csv records the
  same three rows as verdict=0 (INDET) at cap 30M, nodes=30M,
  third_verdict=None, with identical keys/legal — consistent with the
  100M result=2 resolutions, and the pinned 30M records are unchanged.

**ALL PASS, FAIL=0.** The three rows measure result=2 at the 100M
budget on both implementations. The rows remain adoption-pending
scratch; no verdict is consumed. The search was NOT re-run (both CPU
slots were occupied by the running 12857 and 8956 lane drivers); the
verification re-derives every verdict-relevant claim from the
published raw transcripts.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class UNKNOWN at all times.
WIN/LOSS adjudication belongs to the chain owner. nodes/wall_s are
df-pn bookkeeping. check.py/build.py not run (no repo checkout in the
sandbox; n11-lane convention).
