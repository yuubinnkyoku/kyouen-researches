# n11 155th host kit 2: second-host verification of the 150th host kit 5 (the second-host verification of the 149th host kit 8, structural closeout chain audit of the window (e8a6f2de, 1ed17999], original push 1abc4e0d repaired by 08a368fe and 2efba8d1)

Experiment date: 2026-12-06. Long-term lane, 155th host execution,
second kit of the session. Audit-only profile. No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN
at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 150th host kit 5 (original push 1abc4e0d, repaired by 08a368fe
- a README title token - and 2efba8d1 - stale kit references in
the driver docstrings, prose only, manifests updated to the
repaired driver sha256s) re-verified the 149th host kit 8 (the
structural closeout chain audit of the window (e8a6f2de,
1ed17999], the continuity bound of the kit 9 re-verified by the
150th kit 4) and published its capture (sha256 8b578c0e...). That
kit 5 capture had been reproduced by exactly one host. This kit
reproduces it on an independent host (the 155th), mirroring the
post-repair main state.

## What was verified

1. **Mirrors**: both payloads fetched fresh from main via the
   connector API and verified byte-exact against their git blob
   sha1s by independent local recomputation before any run:
   - the 150th kit 5 payload, post-repair state (4 files: README,
     MANIFEST-sha256, driver, capture; git blob pins
     7293e28f.../d7db4185.../885dbfbe.../31b40d4f...; sha256
     pins 515afb44.../aba0cb26.../faa8ed3e.../8b578c0e...),
   - the 149th kit 8 payload (5 files: README, MANIFEST-sha256,
     driver, dataset JSON, capture; git blob pins
     f01423d7.../eb97f347.../b6156559.../7924dc63.../
     8a7cd085...), which the kit 5 driver takes as its input.
2. **Mirror integrity**: the kit 5 mirror's 3-entry manifest
   matches recomputation; README/driver/capture/manifest sha256
   pins; all 4 git blob sha1s equal the live main tree pins. The
   kit 8 mirror is pinned the same way (5 files, sha256 and git
   blob sha1, 3-entry manifest).
3. **Continuity**: the kit 8 mirror dataset's head record equals
   the KIT8_HEAD_RECORD constant embedded in the published kit 5
   driver (1ed17999, the kit 7 publishing commit, +1162/-0, 6
   files); the dataset sha256 equals the fc3a7233... constant
   pinned by the kit 8 driver (DATA_SHA256), the kit 5 driver
   (k149_dataset_sha256) and this kit's driver; the kit 8
   capture sha256 equals the 87f5a7fb... constant pinned in the
   kit 5 driver source; the kit 5 driver source pins its own
   measured tamper fail sets (T1 {0.2,0.3,0.4} / T2 {0.2}).
4. **Live unchanged re-execution of the kit 5 driver, three
   runs**: rc=0 all runs, byte-identical with each other and
   with the kit 5 published capture (sha256 8b578c0e...
   reproduced byte-exact on this second host). The live run
   reports ALL GATES PASS (21 gate lines). Each kit 5 run
   internally spawns the kit 8 driver four times (two live runs
   plus two tamper controls), re-reproducing the kit 8 published
   capture (87f5a7fb...) as well - so this kit also gives the
   kit 8 capture a third independent host.
5. **Chain facts re-derived inside the live run**: the window
   (e8a6f2de, 1ed17999], the chain exit 386610a2, the merge
   b923c724, the kit 7 continuity gate and the deepest
   continuation 0f4e1c30 re-pinned in the byte-identical
   capture.
6. **Negative controls** (fail sets measured on this host before
   pinning): T1 a tampered kit 5 mirror README (one byte
   appended) is rejected by the unchanged kit 5 driver with
   rc=1 on exactly {0.2} (its own manifest recompute); T2 a
   tampered kit 8 mirror README (one byte appended) is rejected
   by the unchanged kit 5 driver with rc=1 on exactly the seven
   measured gates {1.2, 1.3, 1.8, 3.1, 3.2, 3.3, 3.4} - the
   tamper breaks the kit 5 driver's kit 8 manifest recompute,
   README pin and blob pins, and the four live kit 8 run gates
   (the kit 8 driver recomputes its own manifest from the
   tampered mirror, so its intake fails and the rc=0 /
   byte-identical / ALL GATES PASS expectations no longer hold);
   T2b a tampered kit 8 mirror dataset (one per-file addition of
   the head record bumped) is rejected with rc=1 on exactly the
   ten measured gates {1.2, 1.5, 1.8, 2.1, 2.2, 3.1, 3.2, 3.3,
   3.4, 5.T2} - the tamper propagates through the kit 5 driver's
   mirror-pin, continuity and live-run layers and trips its own
   internal T2 control (whose one-gate expectation no longer
   holds once the kit 8 driver's intake layer fails on the
   dataset too); T3 fail-closed self-checks (fail-gate parser
   sensitivity, wrong-pin rejection, head-record bump
   sensitivity).

## Result

Driver: scripts/verify-150th-kit5-second-host-one-hundred-fifty-fifth-host.py
(offline; all pins embedded; structure follows the published 150th
kit 5 driver, extended one verification level to two mirrors,
with the kit 5 driver's own gate labels and chain-fact strings
taken from the published capture and the fail sets measured on
this host before pinning). ALL GATES PASS (32 gates), negative
controls detected, runs byte-identical to a fixed point.
Captured output: output/second-host-verification.txt.

## Reproduction

```sh
python3 scripts/verify-150th-kit5-second-host-one-hundred-fifty-fifth-host.py \
    <mirror-of-150th-kit5> <mirror-of-149th-kit8>
```

Offline, no dependencies beyond python3. A future host re-derives
the verification by fetching both payloads fresh from main
(connector get_file_contents, recursive), verifying each file's
git blob sha1 against the live tree pins by independent local
recomputation, and running this driver unchanged.

## Epistemic statement

This kit audits reproducibility of repository closeout chain
structural audits and their continuity pins only. It performs no
game-theoretic measurement and makes no claim about any verdict.
The standard 11x11 empty board remains UNKNOWN.
