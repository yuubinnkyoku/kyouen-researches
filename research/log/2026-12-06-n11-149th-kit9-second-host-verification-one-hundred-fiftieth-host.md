# n11 session log: 150th host kit 4 - second-host verification of the 149th host kit 9 (window (1ed17999, 24726982] structural audit) (2026-12-06)

Long-term lane, 150th host execution, fourth kit of the session
(kit 1: second-host verification of the 148th host kit 6, commit
63976e47; kit 2: structural audit of the window (3db2b139,
63976e47], commits 01d3d992 + repair 337bffb8; kit 3:
second-host verification of the 149th host kit 10, commit
eecc03d3). Audit-only: no game-theoretic measurement, no verdict
consumed.

## Scope

The 149th host kits 6-14 second-host verification gap, continued
from kit 3. The 149th host kit 9 (research/experiments/
n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-
host, push 24726982) is the continuity bound of the kit 10 that
the 150th kit 3 just re-verified: the kit 10 driver pins the kit
9 dataset head record (24726982, the kit 8 publishing commit) as
KIT9_HEAD_RECORD and the kit 9 dataset sha256 (f23756e2...) as
KIT9_DATASET_SHA256. Verifying the kit 9 protects the bound of
the already-verified kit 10 and walks the continuity chain one
window further back.

## What was done

1. Mirrored the kit 9 payload fresh from main (HEAD eecc03d3 at
   mirroring time): 5 files (README, MANIFEST-sha256, driver,
   dataset, capture), keeping the directory layout. Verified the
   3-entry manifest, the README/driver/dataset/capture sha256
   pins, the manifest sha256 + git blob sha1 pins, and all 5 git
   blob sha1s against the live tree pins, recomputing every blob
   sha1 locally from the written bytes (README 37926e17...,
   MANIFEST 0b0ff56c..., driver 86c6df0e..., dataset 0b974ad2...,
   capture 7bd02879...). The kit 9 dataset and driver carry
   non-ASCII UTF-8 bytes; the mirror write preserved them
   byte-exact (verified by the blob sha1 recompute).
2. Re-derived the continuity to the kit 10 inside the verification
   driver: the mirror dataset head record equals the KIT9_HEAD_RECORD
   constant embedded in the published kit 10 driver (the kit 8
   publishing commit 24726982, +2035/-0, 6 files), and the dataset
   sha256 equals the f23756e2... constant pinned by both the kit 9
   driver source (DATA_SHA256) and the kit 10 driver
   (KIT9_DATASET_SHA256).
3. Re-executed the unchanged kit 9 driver live, twice: rc=0 both
   runs, byte-identical with each other and with the 149th host's
   published capture (sha256 cb0ebcf8...), 33 gate lines ALL PASS
   (counted via the "] PASS" substring). Each run takes seconds
   (pure python, no scipy/HiGHS).
4. Re-pinned the chain facts inside the live run: the window
   (1ed17999, 24726982], the chain exit b923c724 (the merge one
   window back), the merge 3cf67123 with its create-then-modify
   second side (5ec13ec2 + 7696dafb + 1ed17999, the 148th kit 6
   repair pair plus the kit 7 push), the kit 8 continuity gate
   line, and the deepest continuation bd6c4f00.
5. Measured and pinned the negative-control fail sets before
   publishing: T1 (one per-file addition of the head record bumped
   in the shipped dataset) is rejected by the unchanged kit 9
   driver with rc=1 on exactly {0.2, 0.3, 0.4} (the same three
   intake layers as the kit 10: manifest recompute, pinned dataset
   sha256 constant, shipped-vs-embedded data equality); T2 (a byte
   appended to the mirror README) is rejected with rc=1 on exactly
   {0.2}. T3 fail-closed wrong-pin self-checks.
6. Built the offline verification driver (21 gates), fixed-point
   published its capture: three runs byte-identical (capture
   sha256 adcfc7d6b17719760ad68252d8b340e9188fc1bcafc7a8021bf06da1
   6436d170), manifest pinned after the fixed point.

## Host counting

The 149th kit 9 capture (cb0ebcf8...) is now reproduced by two
hosts independently (the 149th host and this verification).
Together with the 150th kit 3, the kit 9 -> kit 10 continuity edge
is verified on both sides on a second host.

## Hazards (recorded as experimental facts)

- The kit 9 driver resolves its kit directory from its own script
  path, so the mirror must keep the directory layout.
- The kit 9 payload carries non-ASCII UTF-8 bytes (63 multi-byte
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
