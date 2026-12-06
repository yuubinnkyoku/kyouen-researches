# n11 150th host kit 6 (audit-only): second-host verification of the 149th host kit 7 (structural closeout chain audit of the window (22fd58ed, e8a6f2de], the continuity bound of the kit 8 re-verified by the 150th kit 5; composite capture format)

Experiment date: 2026-12-06. Long-term lane, 150th host execution, sixth
kit of the session. Audit-only profile identical to the recent hosts
(no compiler toolchain, no git binary, direct network 403, python3 +
node only, GitHub via the connector API; python 3.12.14, the same class
as the 147th/148th/149th hosts). No game-theoretic measurement was made
in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The carried-over item "149th kits 6-14 second-host verification gap".
The 150th host kit 5 just re-verified the 149th kit 8 (the audit of the
next window (e8a6f2de, 1ed17999]); the kit 8 driver pins this kit 7's
dataset head record (e8a6f2de, the kit 6 publishing commit) and dataset
sha256 (bd8d7758...) as its own continuity bound. Verifying the kit 7
(research/experiments/n11-closeout-window-structural-audit-6-
one-hundred-forty-ninth-host, published as push 1ed17999; the audit of
the linear 2-commit window (22fd58ed, e8a6f2de], the smallest window of
the series) protects the bound of the already-verified kit 8 and walks
the continuity chain one window further back (kit 7 -> kit 6's
publishing commit).

## What was verified

1. **Mirror + pins**: the 149th kit 7 payload (5 files: README,
   MANIFEST-sha256, driver, dataset, capture) was mirrored fresh from
   main (HEAD 1abc4e0d at mirroring time); its 3-entry MANIFEST-sha256
   matched, the README/driver/dataset/capture sha256 pins and the
   manifest sha256 + git blob sha1 pins all matched, and all 5 git blob
   sha1s equal the live main tree pins (README 5b6a836c..., MANIFEST
   4a5617bb..., driver 5184d04e..., dataset 3cd415f7..., capture
   53d82046...). Every blob sha1 was recomputed locally from the
   downloaded bytes, not taken from the API envelope.
2. **Continuity to the kit 8 (verified by the 150th kit 5)**: the
   mirror dataset's head record equals the KIT7_HEAD_RECORD constant
   embedded in the published kit 8 driver (the kit 6 publishing commit
   e8a6f2de, +2225/-0, 6 files), and the dataset sha256 equals the
   bd8d7758... constant pinned by both the kit 7 driver source (its
   DATA_SHA256) and the kit 8 driver (its KIT7_DATASET_SHA256). The
   kit this kit verifies is exactly the kit the already-verified kit 8
   depends on.
3. **Live unchanged re-execution** of the 149th kit 7 driver, twice:
   rc=0 both runs, byte-identical with each other, and the run output
   sha256 equals the 5b47c8f6... constant pinned twice inside the
   published capture. NEW FORMAT FACT: unlike kits 8-10, the kit 7
   published capture is a COMPOSITE (run 1 output, run 2 output under a
   byte-identity banner, then two sha256 lines pinning the run output
   sha), so this kit reconstructs the composite byte-exactly from the
   live run output instead of comparing raw stdout with the capture;
   the reconstruction is byte-identical with the published capture
   (sha256 166f4c2f...). ALL GATES PASS (26 gate lines). The kit 7
   driver is pure python (no scipy/HiGHS), so each run takes seconds.
4. **Chain facts re-derived inside the live run**: the window
   (22fd58ed, e8a6f2de] with its linear no-merge signature (the only
   merge-free window of the 149th series), the kit 6 continuity gate
   line and the deepest continuation 103f0df6 are all re-pinned in
   the byte-exactly reconstructed composite capture.

## Negative controls

T1: a mirror copy of the kit 7 with one per-file addition of the head
record bumped in the shipped dataset (+1 on the first file of
commit_records[0]) is rejected by the unchanged kit 7 driver with rc=1
on exactly the three measured intake gates (0.2 manifest recompute,
0.3 pinned dataset sha256 constant, 0.4 shipped-vs-embedded data
equality); every later gate reads the embedded DATA copy, which is
untampered, so the failure stays confined to the intake layers. T2: a
mirror copy with a byte appended to its README is rejected with rc=1 on
exactly the one measured gate (0.2). Both fail sets were measured on
this host before being pinned (the kit 11 lesson). T3: fail-closed
self-checks - each wrong-pin variant fails the same check expression
that produces the PASS results.

## Host counting

The 149th kit 7 run output (5b47c8f6...) and composite capture
(166f4c2f...) are now reproduced by two hosts independently (the 149th
host and this verification), through byte-exact reconstruction from
the unchanged driver on the unchanged payload. Together with the
150th kits 3-5, the kit 7 -> kit 8 -> kit 9 -> kit 10 continuity chain
is now verified on both sides on a second host.

## Hazards (recorded as experimental facts)

- The kit 7 driver resolves its kit directory from its own script
  path (Path(__file__).resolve().parent.parent), so the mirror must
  keep the scripts/ + output/ + MANIFEST-sha256 + README.md layout;
  a flat mirror would break its gates 0.1-0.4 before any content
  check.
- The kit 7 published capture is a composite of two runs plus sha
  lines (the 149th host's format for this kit); a verification that
  compares raw driver stdout with the capture would report a false
  mismatch at byte 1. The reconstruction check handles this, and the
  run output sha is pinned independently of the capture sha.
- py_compile inside the kit scripts directory creates __pycache__,
  which the kit_payloads() manifest-coverage check would count as a
  payload file (gate 0.1). Compile checks must run outside the kit
  dir or clean up (the kit 1 lesson; the syntax check of this driver
  used compile() on the read source, which writes nothing).
- The kit 7 driver's gate 0.4 compares the shipped dataset against
  the DATA embedded in the driver source, so a content tamper of the
  shipped dataset is detected as a data inequality (not merely a
  sha mismatch); the T1 fail set was measured with the same
  load-modify-dump tamper this driver applies.

## Files

| Path | Role |
|---|---|
| `scripts/verify-149th-kit7-second-host-one-hundred-fiftieth-host.py` | offline verification driver (checks [0]-[6], negative controls T1-T3; embeds the sha256/git-blob-sha1 pins of the mirrored kit 7, the KIT7_HEAD_RECORD continuity constant and the composite-capture reconstruction) |
| `output/second-host-verification.txt` | the driver's output (three runs, byte-identical; sha256 pinned in MANIFEST-sha256) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
# 1. mirror the 149th kit 7 from main with the connector
#    (get_file_contents, recursive; keep the directory layout)
# 2. run this kit's driver against the mirror
. /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-149th-kit7-second-host-one-hundred-fiftieth-host.py \
      <mirror-of-149th-kit7>
```

The driver re-verifies the mirror against its own manifest and the
embedded pins, re-executes the unchanged 149th kit 7 driver twice
live, demands byte-exact reconstruction of the 149th host's published
composite capture from the live output, and re-checks the negative
controls (four kit-7-driver spawns total; seconds per spawn).

## Epistemic statement

This kit audits reproducibility of a repository closeout chain
structural audit and the continuity pins that bind it to the next
window's audit. It performs no game-theoretic measurement and makes no
claim about any verdict. The standard 11x11 empty board, 19 roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point.
