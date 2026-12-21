# n11 150th host kit 7 (audit-only): second-host verification of the 149th host kit 6 (structural closeout chain audit of the window (fe859c39, 22fd58ed], the continuity bound of the kit 7 re-verified by the 150th kit 6; composite capture format)

Experiment date: 2026-12-06. Long-term lane, 150th host execution, seventh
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
The 150th host kit 6 just re-verified the 149th kit 7 (the audit of the
next window (22fd58ed, e8a6f2de]); the kit 7 driver pins this kit 6's
dataset head record (22fd58ed, the kit 5 publishing commit) and dataset
sha256 (8730baf2...) as its own continuity bound. Verifying the kit 6
(research/experiments/n11-closeout-window-structural-audit-5-
one-hundred-forty-ninth-host, published as push e8a6f2de; the audit of
the 9-commit window (fe859c39, 22fd58ed], the first bound-bypass
window of the series: the chain exits to 43e45348, the bound's parent,
and the bound is reached via side arm 34aa3cae) protects the bound of
the already-verified kit 7 and walks the continuity chain one window
further back (kit 6 -> kit 5's publishing commit).

## What was verified

1. **Mirror + pins**: the 149th kit 6 payload (5 files: README,
   MANIFEST-sha256, driver, dataset, capture) was mirrored fresh from
   main (all 5 payload git blob sha1s verified equal to the live tree
   pins at mirroring time; main HEAD 371b5de9 observed in the same
   session, with parallel q5-lane and 151st-host pushes outside the
   audited window); its 3-entry MANIFEST-sha256 matched, the
   README/driver/dataset/capture sha256 pins and the manifest sha256 +
   git blob sha1 pins all matched (README cae2b409..., MANIFEST
   a41e7704..., driver 69219543..., dataset ab7146af..., capture
   f253db27...). Every blob sha1 was recomputed locally from the
   downloaded bytes, not taken from the API envelope.
2. **Continuity to the kit 7 (verified by the 150th kit 6)**: the
   mirror dataset's head record equals the KIT6_HEAD_RECORD constant
   embedded in the published kit 7 driver (the kit 5 publishing commit
   22fd58ed, +2000/-0, 6 files), and the dataset sha256 equals the
   8730baf2... constant pinned by both the kit 6 driver source (its
   DATA_SHA256) and the kit 7 driver (its kit6_dataset_sha256_at_head
   DATA field). The kit this kit verifies is exactly the kit the
   already-verified kit 7 depends on.
3. **Live unchanged re-execution** of the 149th kit 6 driver, twice:
   rc=0 both runs, byte-identical with each other, and the run output
   sha256 equals the 4f793eff... constant pinned twice inside the
   published capture. FORMAT FACT (established by the kit 6): the kit 6
   published capture is a COMPOSITE (run 1 output, run 2 output under a
   byte-identity banner, then two sha256 lines pinning the run output
   sha), so this kit reconstructs the composite byte-exactly from the
   live run output instead of comparing raw stdout with the capture;
   the reconstruction is byte-identical with the published capture
   (sha256 2922c9e9...). ALL GATES PASS (29 gate lines). The kit 6
   driver is pure python (no scipy/HiGHS), so each run takes seconds.
4. **Chain facts re-derived inside the live run**: the window
   (fe859c39, 22fd58ed] with its bound-bypass signature (chain exit
   43e45348, the bound's parent; side arm 34aa3cae), the merge diff
   gate lines (merge f3683529 diff == bound + side net) and the deepest
   continuation 80e5564e are all re-pinned in the byte-exactly
   reconstructed composite capture.

## Negative controls

T1: a mirror copy of the kit 6 with one per-file addition of the head
record bumped in the shipped dataset (+1 on the first file of
commit_records[0]) is rejected by the unchanged kit 6 driver with rc=1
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

The 149th kit 6 run output (4f793eff...) and composite capture
(2922c9e9...) are now reproduced by two hosts independently (the 149th
host and this verification), through byte-exact reconstruction from
the unchanged driver on the unchanged payload. Together with the
150th kits 3-6, the kit 6 -> kit 7 -> kit 8 -> kit 9 -> kit 10
continuity chain is now verified on both sides on a second host.

## Hazards (recorded as experimental facts)

- The kit 6 driver resolves its kit directory from its own script
  path (Path(__file__).resolve().parent.parent), so the mirror must
  keep the scripts/ + output/ + MANIFEST-sha256 + README.md layout;
  a flat mirror would break its gates 0.1-0.4 before any content
  check.
- The kit 6 published capture is a composite of two runs plus sha
  lines (the 149th host's format for this kit); a verification that
  compares raw driver stdout with the capture would report a false
  mismatch at byte 1. The reconstruction check handles this, and the
  run output sha is pinned independently of the capture sha.
- py_compile inside the kit scripts directory creates __pycache__,
  which the kit_payloads() manifest-coverage check would count as a
  payload file (gate 0.1). Compile checks must run outside the kit
  dir or clean up (the kit 1 lesson; the syntax check of this driver
  used compile() on the read source, which writes nothing).
- The kit 6 driver's gate 0.4 compares the shipped dataset against
  the DATA embedded in the driver source, so a content tamper of the
  shipped dataset is detected as a data inequality (not merely a
  sha mismatch); the T1 fail set was measured with the same
  load-modify-dump tamper this driver applies.

## Files

| Path | Role |
|---|---|
| `scripts/verify-149th-kit6-second-host-one-hundred-fiftieth-host.py` | offline verification driver (checks [0]-[6], negative controls T1-T3; embeds the sha256/git-blob-sha1 pins of the mirrored kit 6, the KIT6_HEAD_RECORD continuity constant and the composite-capture reconstruction) |
| `output/second-host-verification.txt` | the driver's output (three runs, byte-identical; sha256 pinned in MANIFEST-sha256) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
# 1. mirror the 149th kit 6 from main with the connector
#    (get_file_contents, recursive; keep the directory layout)
# 2. run this kit's driver against the mirror
. /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-149th-kit6-second-host-one-hundred-fiftieth-host.py \
      <mirror-of-149th-kit6>
```

The driver re-verifies the mirror against its own manifest and the
embedded pins, re-executes the unchanged 149th kit 6 driver twice
live, demands byte-exact reconstruction of the 149th host's published
composite capture from the live output, and re-checks the negative
controls (four kit-6-driver spawns total; seconds per spawn).

## Epistemic statement

This kit audits reproducibility of a repository closeout chain
structural audit and the continuity pins that bind it to the next
window's audit. It performs no game-theoretic measurement and makes no
claim about any verdict. The standard 11x11 empty board, 19 roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point.
