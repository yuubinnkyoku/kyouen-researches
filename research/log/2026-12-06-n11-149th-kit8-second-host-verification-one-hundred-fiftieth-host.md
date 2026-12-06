# n11 session log: 150th host kit 5 - second-host verification of the 149th host kit 8 (window (e8a6f2de, 1ed17999] structural audit) (2026-12-06)

Long-term lane, 150th host execution, fifth kit of the session
(kit 1: second-host verification of the 148th host kit 6, commit
63976e47; kit 2: structural audit of the window (3db2b139,
63976e47], commits 01d3d992 + repair 337bffb8; kit 3:
second-host verification of the 149th host kit 10, commit
eecc03d3; kit 4: second-host verification of the 149th host
kit 9, commit 1a8e779e). Audit-only: no game-theoretic measurement, no verdict
consumed.

## Scope

The 149th host kits 6-14 second-host verification gap, continued
from kits 3-4. The 149th host kit 8 (research/experiments/
n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-
host, push 1ed17999) is the continuity bound of the kit 9 that
the 150th kit 4 just re-verified: the kit 9 driver pins the kit
8 dataset head record (1ed17999, the kit 7 publishing commit) as
KIT8_HEAD_RECORD and the kit 8 dataset sha256 (fc3a7233...) as
KIT8_DATASET_SHA256. Verifying the kit 8 protects the bound of
the already-verified kit 9 and walks the continuity chain one
window further back.

## What was done

1. Mirrored the kit 8 payload fresh from main (HEAD 1a8e779e at
   mirroring time): 5 files (README, MANIFEST-sha256, driver,
   dataset, capture), keeping the directory layout. Verified the
   3-entry manifest, the README/driver/dataset/capture sha256
   pins, the manifest sha256 + git blob sha1 pins, and all 5 git
   blob sha1s against the live tree pins, recomputing every blob
   sha1 locally from the written bytes (README f01423d7...,
   MANIFEST eb97f347..., driver b6156559..., dataset 7924dc63...,
   capture 8a7cd085...). The kit 8 dataset and driver carry
   non-ASCII UTF-8 bytes (36 multi-byte bytes each); the mirror
   write preserved them byte-exact (verified by the blob sha1
   recompute).
2. Re-derived the continuity to the kit 9 inside the verification
   driver: the mirror dataset head record equals the KIT8_HEAD_RECORD
   constant embedded in the published kit 9 driver (the kit 7
   publishing commit 1ed17999, +1162/-0, 6 files), and the dataset
   sha256 equals the fc3a7233... constant pinned by both the kit 8
   driver source (DATA_SHA256) and the kit 9 driver
   (KIT8_DATASET_SHA256).
3. Re-executed the unchanged kit 8 driver live, twice: rc=0 both
   runs, byte-identical with each other and with the 149th host's
   published capture (sha256 87f5a7fb...), 32 gate lines ALL PASS
   (counted via the "] PASS" substring). Each run takes seconds
   (pure python, no scipy/HiGHS).
4. Re-pinned the chain facts inside the live run: the window
   (e8a6f2de, 1ed17999], the chain exit 386610a2 (a merge two
   windows back), the merge b923c724 with its DEEP 4-commit
   second side (2db7c4d6 + 22fd58ed + 71ce8c48 + e8a6f2de,
   spanning the previous two windows), the kit 7 continuity gate
   line, and the deepest continuation 0f4e1c30.
5. Measured and pinned the negative-control fail sets before
   publishing: T1 (one per-file addition of the head record bumped
   in the shipped dataset) is rejected by the unchanged kit 8
   driver with rc=1 on exactly {0.2, 0.3, 0.4} (the same three
   intake layers as the kits 9-10: manifest recompute, pinned
   dataset sha256 constant, shipped-vs-embedded data equality);
   T2 (a byte appended to the mirror README) is rejected with
   rc=1 on exactly {0.2}. T3 fail-closed wrong-pin self-checks.
6. Built the offline verification driver (21 gates), fixed-point
   published its capture: three runs byte-identical (capture
   sha256 8b578c0e36d792c7c980ad3f4cd7471ce6b9549e3a1e51cf0537b9bd
   edd10aa6), manifest pinned after the fixed point.

## Host counting

The 149th kit 8 capture (87f5a7fb...) is now reproduced by two
hosts independently (the 149th host and this verification).
Together with the 150th kits 3-4, the kit 8 -> kit 9 -> kit 10
continuity chain is verified on both sides on a second host.

## Hazards (recorded as experimental facts)

- The kit 8 driver resolves its kit directory from its own script
  path, so the mirror must keep the directory layout.
- The kit 8 payload carries non-ASCII UTF-8 bytes (36 multi-byte
  bytes each in the driver and dataset); a mirror write that
  mangles the encoding would be caught by the git blob sha1
  recompute, which is why every pin check recomputes from bytes.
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
