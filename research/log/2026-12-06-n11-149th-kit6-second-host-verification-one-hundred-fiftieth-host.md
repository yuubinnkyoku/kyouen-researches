# n11 session log: 150th host kit 7 - second-host verification of the 149th host kit 6 (window (fe859c39, 22fd58ed] structural audit) (2026-12-06)

Long-term lane, 150th host execution, seventh kit of the session
(kit 1: second-host verification of the 148th host kit 6, commit
63976e47; kit 2: structural audit of the window (3db2b139,
63976e47], commits 01d3d992 + repair 337bffb8; kit 3:
second-host verification of the 149th host kit 10, commit
eecc03d3; kit 4: second-host verification of the 149th host
kit 9, commit 1a8e779e; kit 5: second-host verification of the 149th
host kit 8, commit 1abc4e0d; kit 6: second-host verification of the 149th
host kit 7, commit ef2205a0). Audit-only: no game-theoretic measurement, no verdict
consumed.

## Scope

The 149th host kits 6-14 second-host verification gap, continued
from kits 3-6. The 149th host kit 6 (research/experiments/
n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-
host, push e8a6f2de) is the continuity bound of the kit 7 that
the 150th kit 6 just re-verified: the kit 7 driver pins the kit
6 dataset head record (22fd58ed, the kit 5 publishing commit) as
KIT6_HEAD_RECORD and the kit 6 dataset sha256 (8730baf2...) as
its kit6_dataset_sha256_at_head DATA field. Verifying the kit 6
protects the bound of the already-verified kit 7 and walks the
continuity chain one window further back. The kit 6 audits the
9-commit window (fe859c39, 22fd58ed], the first bound-bypass
window of the series (chain exits to 43e45348, the bound's
parent; bound reached via side arm 34aa3cae).

## What was done

1. Mirrored the kit 6 payload fresh from main: 5 files (README,
   MANIFEST-sha256, driver, dataset, capture), keeping the
   directory layout. Verified the 3-entry manifest, the
   README/driver/dataset/capture sha256 pins, the manifest sha256
   + git blob sha1 pins, and all 5 git blob sha1s against the
   live tree pins, recomputing every blob sha1 locally from the
   written bytes (README cae2b409..., MANIFEST a41e7704...,
   driver 69219543..., dataset ab7146af..., capture f253db27...).
   INFRA FACT: the execution environment was reset mid-session
   (working directory wiped); the mirror, the transform sources
   and every pin were re-fetched from main and re-verified
   byte-exact against the published git blob sha1s before this
   kit was regenerated, so the kit is rebuilt deterministically
   from published bytes only.
2. Re-derived the continuity to the kit 7 inside the verification
   driver: the mirror dataset head record equals the KIT6_HEAD_RECORD
   constant embedded in the published kit 7 driver (the kit 5
   publishing commit 22fd58ed, +2000/-0, 6 files), and the dataset
   sha256 equals the 8730baf2... constant pinned by both the kit 6
   driver source (DATA_SHA256) and the kit 7 driver
   (kit6_dataset_sha256_at_head DATA field).
3. Re-executed the unchanged kit 6 driver live, twice: rc=0 both
   runs, byte-identical with each other, 29 gate lines ALL PASS
   (counted via the "] PASS" substring). FORMAT FACT (confirmed on
   a second kit): the kit 6 published capture is also a COMPOSITE
   ("=== run 1 ===" + run 1 output + a byte-identity banner +
   run 2 output + two sha256 lines pinning the run output sha
   4f793eff...), like the kit 7 and unlike the kits 8-10. The
   verification therefore reconstructs the composite byte-exactly
   from the live run output and compares it with the published
   capture (sha256 2922c9e9...); a raw-stdout comparison would
   report a false mismatch at byte 1. Each run takes seconds
   (pure python, no scipy/HiGHS).
4. Re-pinned the chain facts inside the live run: the window
   (fe859c39, 22fd58ed] with its bound-bypass signature (chain
   exit 43e45348, the bound's parent; side arm 34aa3cae), the
   merge diff gate lines (merge f3683529 diff == bound + side
   net), and the deepest continuation 80e5564e.
5. Measured and pinned the negative-control fail sets before
   publishing: T1 (one per-file addition of the head record bumped
   in the shipped dataset) is rejected by the unchanged kit 6
   driver with rc=1 on exactly {0.2, 0.3, 0.4} (the same three
   intake layers as the kits 7-10: manifest recompute, pinned
   dataset sha256 constant, shipped-vs-embedded data equality);
   T2 (a byte appended to the mirror README) is rejected with
   rc=1 on exactly {0.2}. T3 fail-closed wrong-pin self-checks.
6. Built the offline verification driver (22 gates, including
   the composite-capture reconstruction gate 3.3), fixed-point
   published its capture: three runs byte-identical, manifest
   pinned after the fixed point.

## Host counting

The 149th kit 6 run output (4f793eff...) and composite capture
(2922c9e9...) are now reproduced by two hosts independently (the
149th host and this verification). Together with the 150th kits
3-6, the kit 6 -> kit 7 -> kit 8 -> kit 9 -> kit 10 continuity
chain is verified on both sides on a second host.

## Hazards (recorded as experimental facts)

- The kit 6 driver resolves its kit directory from its own script
  path, so the mirror must keep the directory layout.
- The kit 6 published capture is a composite of two runs plus
  sha lines (the kits 6-7 format; the kits 8-10 are raw stdout);
  a verification that compares raw driver stdout with the
  capture would report a false mismatch at byte 1. The
  reconstruction gate handles this, and the run output sha is
  pinned independently of the capture sha.
- The T1 fail set was measured with the same load-modify-dump
  tamper the driver applies; the fail set is robust to formatting
  because gates 0.2/0.3 are byte-level sha checks and gate 0.4
  compares parsed content.
- py_compile inside the kit scripts directory would create
  __pycache__ and break gate 0.1 (the kit 1 lesson); the syntax
  check used compile() on the read source, which writes nothing.

## Epistemic statement

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes remain UNKNOWN at
every point. This kit audits reproducibility of a repository
closeout chain structural audit and its continuity pins; it
performs no game-theoretic measurement and makes no claim about
any verdict.
