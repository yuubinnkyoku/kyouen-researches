# n11 151st host kit 2: second-host verification of the 150th host kit 3 (the second-host verification of the 149th host kit 10, window (24726982, 3db2b139], push eecc03d3)

Experiment date: 2026-12-06. Long-term lane, 151st host execution,
second kit of the session. Audit-only profile. No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN
at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 150th host kit 3 (push eecc03d3) re-verified the 149th host
kit 10 (the structural closeout chain audit of the window
(24726982, 3db2b139], published as push 37154dc8) on a second host
and published its capture (sha256 41497b60...). That kit 3 capture
had been reproduced by exactly one host. This kit reproduces it on
an independent host (the 151st), starting the next layer of the
verification chain: the second-host verification kits themselves.
With the 150th kits 3-5 having opened the 149th kits 6-14 gap at
its root (kit 10 first), this kit 2 begins closing the
verification of the verifiers.

## What was verified

1. **Mirrors**: both payloads fetched fresh from main via the
   connector API and verified byte-exact against their git blob
   sha1s by independent local recomputation before any run:
   - the 150th kit 3 payload (4 files: README, MANIFEST-sha256,
     driver, capture; git blob pins 7c567e72.../fc3d5e4a.../
     961353fa.../71686c49..., plus its session log
     b3069571...),
   - the 149th kit 10 payload (5 files; git blob pins
     2b028cca.../7bcdedfb.../17e5f293.../36d8368e.../
     fd2fc8ad...), which the kit 3 driver takes as its input.
2. **Kit 3 mirror integrity**: its 3-entry manifest matches
   recomputation; README/driver/capture/manifest sha256 pins;
   all 4 git blob sha1s equal the live main tree pins.
3. **Continuity**: the kit 10 mirror dataset's head record equals
   the KIT10_HEAD_RECORD constant embedded in the published kit 3
   driver (3db2b139, the kit 9 publishing commit, +1987/-0, 6
   files); the dataset sha256 equals the d5533a33... constant
   pinned by the kit 10 driver (DATA_SHA256), the kit 3 driver
   (k149_dataset_sha256) and this kit's driver.
4. **Live unchanged re-execution of the kit 3 driver, twice**:
   rc=0 both runs, byte-identical with each other and with the
   kit 3 published capture (sha256 41497b60... reproduced
   byte-exact on this second host). The live run reports ALL
   GATES PASS (21 gate lines). Each kit 3 run internally spawns
   the kit 10 driver four times (two live runs plus two tamper
   controls), re-reproducing the kit 10 published capture
   (e43c3ae8...) as well - so this kit also gives the kit 10
   capture a third independent host.
5. **Chain facts re-derived inside the live run**: the window
   (24726982, 3db2b139], the merge e505fa2f, the chain exit
   3cf67123, the deepest continuation 386610a2, the 33 kit-10
   gates and the kit 10 published capture e43c3ae8... re-pinned
   in the byte-identical capture.
6. **Negative controls** (fail sets measured on this host before
   pinning): T1 a tampered kit 3 mirror README (one byte appended)
   is rejected by the unchanged kit 3 driver with rc=1 on exactly
   {0.2}; T2 a tampered kit 10 mirror dataset (one per-file
   addition of the head record bumped) is rejected by the
   unchanged kit 3 driver with rc=1 on exactly the ten measured
   gates {1.2, 1.5, 1.8, 2.1, 2.2, 3.1, 3.2, 3.3, 3.4, 5.T2} - the
   tamper propagates through the kit 3 driver's mirror-pin,
   continuity and live-run layers, and the tampered kit 10 driver
   fails on its three intake layers {0.2, 0.3, 0.4}, which also
   trips the kit 3 driver's own T2 control; T3 fail-closed
   self-checks (fail-gate parser sensitivity, wrong-pin
   rejection, head-record bump sensitivity).

## Result

Driver: scripts/verify-150th-kit3-second-host-one-hundred-fifty-first-host.py
(offline; all pins embedded). ALL GATES PASS, negative controls
detected, 2 runs byte-identical. Captured output:
output/second-host-verification.txt.

## Reproduction

```sh
python3 scripts/verify-150th-kit3-second-host-one-hundred-fifty-first-host.py \
    <mirror-of-150th-kit3> <mirror-of-149th-kit10>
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
