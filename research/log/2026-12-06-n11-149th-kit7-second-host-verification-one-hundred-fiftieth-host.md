# n11 session log: 150th host kit 6 - second-host verification of the 149th host kit 7 (window (22fd58ed, e8a6f2de] structural audit) (2026-12-06)

Long-term lane, 150th host execution, sixth kit of the session
(kit 1: second-host verification of the 148th host kit 6, commit
63976e47; kit 2: structural audit of the window (3db2b139,
63976e47], commits 01d3d992 + repair 337bffb8; kit 3:
second-host verification of the 149th host kit 10, commit
eecc03d3; kit 4: second-host verification of the 149th host
kit 9, commit 1a8e779e; kit 5: second-host verification of the 149th
host kit 8, commit 1abc4e0d). Audit-only: no game-theoretic measurement, no verdict
consumed.

## Scope

The 149th host kits 6-14 second-host verification gap, continued
from kits 3-5. The 149th host kit 7 (research/experiments/
n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-
host, push 1ed17999) is the continuity bound of the kit 8 that
the 150th kit 5 just re-verified: the kit 8 driver pins the kit
7 dataset head record (e8a6f2de, the kit 6 publishing commit) as
KIT7_HEAD_RECORD and the kit 7 dataset sha256 (bd8d7758...) as
KIT7_DATASET_SHA256. Verifying the kit 7 protects the bound of
the already-verified kit 8 and walks the continuity chain one
window further back. The kit 7 audits the linear 2-commit
window (22fd58ed, e8a6f2de], the smallest window of the series.

## What was done

1. Mirrored the kit 7 payload fresh from main (HEAD 1abc4e0d at
   mirroring time): 5 files (README, MANIFEST-sha256, driver,
   dataset, capture), keeping the directory layout. Verified the
   3-entry manifest, the README/driver/dataset/capture sha256
   pins, the manifest sha256 + git blob sha1 pins, and all 5 git
   blob sha1s against the live tree pins, recomputing every blob
   sha1 locally from the written bytes (README 5b6a836c...,
   MANIFEST 4a5617bb..., driver 5184d04e..., dataset 3cd415f7...,
   capture 53d82046...).
2. Re-derived the continuity to the kit 8 inside the verification
   driver: the mirror dataset head record equals the KIT7_HEAD_RECORD
   constant embedded in the published kit 8 driver (the kit 6
   publishing commit e8a6f2de, +2225/-0, 6 files), and the dataset
   sha256 equals the bd8d7758... constant pinned by both the kit 7
   driver source (DATA_SHA256) and the kit 8 driver
   (KIT7_DATASET_SHA256).
3. Re-executed the unchanged kit 7 driver live, twice: rc=0 both
   runs, byte-identical with each other, 26 gate lines ALL PASS
   (counted via the "] PASS" substring). NEW FORMAT FACT: unlike
   the kits 8-10, the kit 7 published capture is a COMPOSITE
   ("=== run 1 ===" + run 1 output + a byte-identity banner +
   run 2 output + two sha256 lines pinning the run output sha
   5b47c8f6...), not raw stdout. The verification therefore
   reconstructs the composite byte-exactly from the live run
   output and compares it with the published capture (sha256
   166f4c2f...); a raw-stdout comparison would report a false
   mismatch at byte 1. Each run takes seconds (pure python, no
   scipy/HiGHS).
4. Re-pinned the chain facts inside the live run: the window
   (22fd58ed, e8a6f2de] with its linear no-merge signature (the
   only merge-free window of the 149th series), the kit 6
   continuity gate line, and the deepest continuation 103f0df6.
5. Measured and pinned the negative-control fail sets before
   publishing: T1 (one per-file addition of the head record bumped
   in the shipped dataset) is rejected by the unchanged kit 7
   driver with rc=1 on exactly {0.2, 0.3, 0.4} (the same three
   intake layers as the kits 8-10: manifest recompute, pinned
   dataset sha256 constant, shipped-vs-embedded data equality);
   T2 (a byte appended to the mirror README) is rejected with
   rc=1 on exactly {0.2}. T3 fail-closed wrong-pin self-checks.
6. Built the offline verification driver (22 gates, including
   the composite-capture reconstruction gate 3.3), fixed-point
   published its capture: three runs byte-identical (capture
   sha256 11f1738ff2cf688b6bc8ef270f8d5b186aab106de9a0a19521a9dd9c5
   f4def76), manifest pinned after the fixed point.

## Host counting

The 149th kit 7 run output (5b47c8f6...) and composite capture
(166f4c2f...) are now reproduced by two hosts independently (the
149th host and this verification). Together with the 150th kits
3-5, the kit 7 -> kit 8 -> kit 9 -> kit 10 continuity chain is
verified on both sides on a second host. DEFECT FOUND AND REPAIRED
SEPARATELY: the published kit 5 README title line says "150th
host kit 4" instead of "kit 5" (a title-token typo carried by
the kit 5 README transform; no gate, pin or capture depends on
the title line, and the kit 5 manifest matches the published
bytes, so the kit 5 verification stands unchanged); the repair
commit fixes the title token and the kit 5 manifest README
entry only.

## Hazards (recorded as experimental facts)

- The kit 7 driver resolves its kit directory from its own script
  path, so the mirror must keep the directory layout.
- The kit 7 published capture is a composite of two runs plus
  sha lines; a verification that compares raw driver stdout with
  the capture would report a false mismatch at byte 1. The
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
