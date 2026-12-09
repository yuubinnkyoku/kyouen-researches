# 2026-12-09 n11 ranks 3-5 fixture second-host re-execution (1950z)

Second-host session (Vibe upgraded sandbox, no mount), following the
F2/F3-precision addendum (e529e833/6fd2caca). All work from the pinned ranks
3-5 closeout verifier kit commit e3afc8184664 via the GitHub connector; no
repo checkout, no verdicts consumed.

## What was done

Re-executed the fixture logic tests of
`research/experiments/n11-ranks35-closeout-verifier-1650z-20261209/` from the
published blobs alone, as pre-verification of the 9001 closeout verifier
(mount-side lane running, deadline 23:00Z).

1. Zero-transcription staging: all 21 kit files (5 kit files + MANIFEST +
   14 outputs + companion log) fetched in one parallel call; the >100 KB
   tool result was saved verbatim to the sandbox filesystem and each file
   extracted with `jq -j`. Every extracted file sha256-checked against the
   kit MANIFEST before running: 5/5 kit files and 14/14 outputs exact.
   Staged at /home/user/work/r35/kit (the path the published fixture
   outputs embed).
2. `build_fixtures_r35.sh`: fixtures rebuilt from scratch (E35 721 files,
   G35 744, H35 710).
3. `run_all_r35.sh`: fixtureE35 **OK=584 BAD=0**, fixtureG35 **OK=590
   BAD=0**, fixtureH35 **OK=562 BAD=11** (all five planted corruptions
   detected), each run x2 byte-identical, exits as published.
4. All 6 regenerated outputs byte-compared to the published blobs:
   **6/6 BYTE-IDENTICAL** (e69ae574... / 39a31bf6... / c3dc056f...).
   Fixture fleet pins d802f958/48e8ff03/fc1d8824 match the published
   fixture-pins.txt exactly.

## Kit

`research/experiments/n11-ranks35-fixture-second-host-reexec-1950z-20261209/`:
README.md (method + results), output/reexec-console.txt (full console log),
MANIFEST-sha256 (2 pins).

## Disclosure

- The REAL pre-launch baselines (real-9001/11426/11779, OK=31 BAD=0 each)
  were NOT re-executed: they need the mount-side staged REAL lane dirs
  (unpublished binaries/data). Pin-verified as fetched blobs only.
- The zero-transcription extraction (fetch -> saved tool-result JSON ->
  `jq -j`) is a new staging method for this lane: it eliminates the
  hand-transcription error class that the 1945z addendum fixup (6fd2caca)
  and the 1815z CRLF lesson both belonged to. Recommended for future
  second-host re-execution kits.
- 11x11 empty board UNKNOWN unchanged. Class 1016 UNKNOWN (55/55 measured,
  54/55 two-impl row-closed, r2182 two-impl-open); verdicts NOT consumed;
  check.py/build.py not run (no repo checkout).
