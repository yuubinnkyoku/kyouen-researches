# n11 session log: 150th host kit 3 - second-host verification of the 149th host kit 10 (window (24726982, 3db2b139] structural audit) (2026-12-06)

Long-term lane, 150th host execution, third kit of the session
(kit 1: second-host verification of the 148th host kit 6, commit
63976e47; kit 2: structural audit of the window (3db2b139,
63976e47], commits 01d3d992 + repair 337bffb8). Audit-only: no
game-theoretic measurement, no verdict consumed.

## Scope

The 149th host kits 6-14 second-host verification gap. The 149th
host kit 10 (research/experiments/n11-closeout-window-structural-
audit-9-one-hundred-forty-ninth-host, push 37154dc8) is the
continuity bound of the already-published 150th kit 2: the kit 2
driver pins the kit 10 dataset head record (3db2b139, the kit 9
publishing commit) as KIT10_HEAD_RECORD and the kit 10 dataset
sha256 (d5533a33...) as KIT10_DATASET_SHA256. Verifying the kit 10
on a second host protects the bound of the 150th kit 2 and opens
the 149th kits 6-14 gap at its root.

## What was done

1. Mirrored the kit 10 payload fresh from main (HEAD 337bffb8 at
   mirroring time): 5 files (README, MANIFEST-sha256, driver,
   dataset, capture), keeping the directory layout (the kit 10
   driver resolves its kit dir from its own script path). Verified
   the 3-entry manifest, the README/driver/dataset/capture sha256
   pins, the manifest sha256 + git blob sha1 pins, and all 5 git
   blob sha1s against the live tree pins, recomputing every blob
   sha1 locally from the downloaded bytes (README 7bcdedfb...,
   MANIFEST 2b028cca..., driver 17e5f293..., dataset 36d8368e...,
   capture fd2fc8ad...).
2. Re-derived the continuity to the 150th kit 2 inside the
   verification driver: the mirror dataset head record equals the
   KIT10_HEAD_RECORD constant embedded in the published kit 2
   driver, and the dataset sha256 equals the d5533a33... constant
   pinned by both the kit 10 driver source (DATA_SHA256) and the
   kit 2 driver (KIT10_DATASET_SHA256).
3. Re-executed the unchanged kit 10 driver live, twice: rc=0 both
   runs, byte-identical with each other and with the 149th host's
   published capture (sha256 e43c3ae8...), 33 gate lines ALL PASS
   (counted via the "] PASS" substring, the kits 11-13 lesson).
   Each run takes seconds (pure python, no scipy/HiGHS).
4. Re-pinned the chain facts inside the live run: the window
   (24726982, 3db2b139], the merge e505fa2f, the chain exit
   3cf67123, the kit 9 continuity gate line, and the deepest
   continuation 386610a2.
5. Measured and pinned the negative-control fail sets before
   publishing (the kit 11 lesson): T1 (one per-file addition of
   the head record bumped in the shipped dataset) is rejected by
   the unchanged kit 10 driver with rc=1 on exactly {0.2, 0.3,
   0.4} - the content tamper breaks the manifest recompute, the
   pinned dataset sha256 constant, and the shipped-vs-embedded
   data equality, while every later gate reads the untampered
   embedded DATA copy; T2 (a byte appended to the mirror README)
   is rejected with rc=1 on exactly {0.2}. T3 fail-closed
   wrong-pin self-checks.
6. Built the offline verification driver (21 gates), fixed-point
   published its capture: three runs byte-identical (capture
   sha256 41497b60bca63c2eb5abd5929b73b3d9a7bf84e43a6dad1eaa098b3
   e0d02489e), manifest pinned after the fixed point.

## Host counting

The 149th kit 10 capture (e43c3ae8...) is now reproduced by two
hosts independently (the 149th host and this verification), through
byte-identical outputs of the unchanged driver on the unchanged
payload.

## Hazards (recorded as experimental facts)

- The kit 10 driver resolves its kit directory from its own script
  path (Path(__file__).resolve().parent.parent), so the mirror
  must keep the directory layout; a flat mirror fails the intake
  gates before any content check.
- The T1 fail set was measured with the same load-modify-dump
  tamper the driver applies (json.dumps indent=1); the fail set is
  robust to formatting because gates 0.2/0.3 are byte-level sha
  checks and gate 0.4 compares parsed content.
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
