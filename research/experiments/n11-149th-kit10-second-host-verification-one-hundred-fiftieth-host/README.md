# n11 150th host kit 3 (audit-only): second-host verification of the 149th host kit 10 (structural closeout chain audit of the window (24726982, 3db2b139], the continuity bound of the 150th kit 2)

Experiment date: 2026-12-06. Long-term lane, 150th host execution, third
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

The carried-over item "149th kits 6-14 second-host verification gap"
(the 149th host published its window-audit and second-host-verification
kits 6-14 without a second host re-verifying them). The 150th host kit 2
(the structural audit of the next window (3db2b139, 63976e47]) pins this
kit 10's dataset head record (3db2b139, the kit 9 publishing commit) and
dataset sha256 (d5533a33...) as its own continuity bound, so the kit 10
payload (research/experiments/n11-closeout-window-structural-audit-9-
one-hundred-forty-ninth-host, published as push 37154dc8) is the most
integrity-relevant open gap of that series: verifying it protects the
bound of the already-published 150th kit 2. With the 150th kits 1-2
having closed the 148th kits 6-10 gap, this kit opens the 149th kits
6-14 gap at its root.

## What was verified

1. **Mirror + pins**: the 149th kit 10 payload (5 files: README,
   MANIFEST-sha256, driver, dataset, capture) was mirrored fresh from
   main (HEAD 337bffb8 at mirroring time); its 3-entry MANIFEST-sha256
   matched, the README/driver/dataset/capture sha256 pins and the
   manifest sha256 + git blob sha1 pins all matched, and all 5 git blob
   sha1s equal the live main tree pins (README 7bcdedfb..., MANIFEST
   2b028cca..., driver 17e5f293..., dataset 36d8368e..., capture
   fd2fc8ad...). Every blob sha1 was recomputed locally from the
   downloaded bytes, not taken from the API envelope.
2. **Continuity to the 150th kit 2**: the mirror dataset's head record
   equals the KIT10_HEAD_RECORD constant embedded in the published kit 2
   driver (the kit 9 publishing commit 3db2b139, +1987/-0, 6 files), and
   the dataset sha256 equals the d5533a33... constant pinned by both the
   kit 10 driver source (its DATA_SHA256) and the kit 2 driver (its
   KIT10_DATASET_SHA256). The kit this kit verifies is exactly the kit
   the already-published kit 2 depends on.
3. **Live unchanged re-execution** of the 149th kit 10 driver, twice:
   rc=0 both runs, byte-identical with each other and with the 149th
   host's published capture (sha256
   e43c3ae8295e7fda4653c49733cb9c933d9ef232026907714e1d8148eb122cf4),
   ALL GATES PASS (33 gate lines). The kit 10 driver is pure python
   (no scipy/HiGHS), so each run takes seconds.
4. **Chain facts re-derived inside the live run**: the window
   (24726982, 3db2b139], the merge e505fa2f (the merge of the previous
   window, reached only via the 5-commit second side), the chain exit
   3cf67123, the kit 9 continuity gate line and the deepest continuation
   386610a2 are all re-pinned in the byte-identical capture.

## Negative controls

T1: a mirror copy of the kit 10 with one per-file addition of the head
record bumped in the shipped dataset (+1 on the first file of
commit_records[0]) is rejected by the unchanged kit 10 driver with rc=1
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

The 149th kit 10 capture (e43c3ae8...) is now reproduced by two hosts
independently (the 149th host and this verification), through
byte-identical outputs of the unchanged driver on the unchanged
payload.

## Hazards (recorded as experimental facts)

- The kit 10 driver resolves its kit directory from its own script
  path (Path(__file__).resolve().parent.parent), so the mirror must
  keep the scripts/ + output/ + MANIFEST-sha256 + README.md layout;
  a flat mirror would break its gates 0.1-0.4 before any content
  check.
- py_compile inside the kit scripts directory creates __pycache__,
  which the kit_payloads() manifest-coverage check would count as a
  payload file (gate 0.1). Compile checks must run outside the kit
  dir or clean up (the kit 1 lesson, re-applied here: the syntax
  check of this driver used compile() on the read source, which
  writes nothing).
- The kit 10 driver's gate 0.4 compares the shipped dataset against
  the DATA embedded in the driver source, so a content tamper of the
  shipped dataset is detected as a data inequality (not merely a
  sha mismatch); the T1 fail set was measured with the same
  load-modify-dump tamper this driver applies.

## Files

| Path | Role |
|---|---|
| `scripts/verify-149th-kit10-second-host-one-hundred-fiftieth-host.py` | offline verification driver (checks [0]-[6], negative controls T1-T3; embeds the sha256/git-blob-sha1 pins of the mirrored kit 10 and the KIT10_HEAD_RECORD continuity constant) |
| `output/second-host-verification.txt` | the driver's output (three runs, byte-identical; sha256 pinned in MANIFEST-sha256) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
# 1. mirror the 149th kit 10 from main with the connector
#    (get_file_contents, recursive; keep the directory layout)
# 2. run this kit's driver against the mirror
. /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-149th-kit10-second-host-one-hundred-fiftieth-host.py \
      <mirror-of-149th-kit10>
```

The driver re-verifies the mirror against its own manifest and the
embedded pins, re-executes the unchanged 149th kit 10 driver twice
live, demands byte-identity with the 149th host's published capture,
and re-checks the negative controls (four kit-10-driver spawns
total; seconds per spawn).

## Epistemic statement

This kit audits reproducibility of a repository closeout chain
structural audit and the continuity pins that bind it to the next
window's audit. It performs no game-theoretic measurement and makes no
claim about any verdict. The standard 11x11 empty board, 19 roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point.
