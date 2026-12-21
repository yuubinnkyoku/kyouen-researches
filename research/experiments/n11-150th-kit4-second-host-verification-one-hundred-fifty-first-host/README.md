# n11 151st host kit 3: second-host verification of the 150th host kit 4 (the second-host verification of the 149th host kit 9, window (1ed17999, 24726982], push 1a8e779e)

Experiment date: 2026-12-06. Long-term lane, 151st host execution,
third kit of the session (kit 1: the structural closeout chain
audit of the window (63976e47, 337bffb8], push 8f77a1fc; kit 2:
the second-host verification of the 150th host kit 3, push
d935c29c). Audit-only profile. No game-theoretic measurement was
made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN
at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 150th host kit 4 (push 1a8e779e) re-verified the 149th host
kit 9 (the structural closeout chain audit of the window
(1ed17999, 24726982], published as push 24726982 - the continuity
bound of the kit 10) on a second host and published its capture
(sha256 adcfc7d6...). That kit 4 capture had been reproduced by
exactly one host. This kit reproduces it on an independent host
(the 151st), continuing the verification of the verifiers opened
by this session's kit 2 (which verified the 150th kit 3).

## What was verified

1. **Mirrors**: both payloads fetched fresh from main via the
   connector API and verified byte-exact against their git blob
   sha1s by independent local recomputation before any run:
   - the 150th kit 4 payload (4 files: README, MANIFEST-sha256,
     driver, capture; git blob pins e45af233.../1c015c50.../
     21572168.../23f3b810..., plus its session log c3b55488...),
   - the 149th kit 9 payload (5 files; git blob pins
     0b0ff56c.../37926e17.../86c6df0e.../0b974ad2.../
     7bd02879...; the driver and dataset contain non-ASCII
     UTF-8, preserved through the mirror), which the kit 4
     driver takes as its input.
2. **Kit 4 mirror integrity**: its 3-entry manifest matches
   recomputation; README/driver/capture/manifest sha256 pins;
   all 4 git blob sha1s equal the live main tree pins.
3. **Continuity**: the kit 9 mirror dataset's head record equals
   the KIT9_HEAD_RECORD constant embedded in the published kit 4
   driver (24726982, the kit 8 publishing commit, +2035/-0, 6
   files); the dataset sha256 equals the f23756e2... constant
   pinned by the kit 9 driver (DATA_SHA256), the kit 4 driver
   (k149_dataset_sha256) and this kit's driver.
4. **Live unchanged re-execution of the kit 4 driver, twice**:
   rc=0 both runs, byte-identical with each other and with the
   kit 4 published capture (sha256 adcfc7d6... reproduced
   byte-exact on this second host). The live run reports ALL
   GATES PASS (21 gate lines). Each kit 4 run internally spawns
   the kit 9 driver four times (two live runs plus two tamper
   controls), re-reproducing the kit 9 published capture
   (cb0ebcf8...) as well - so this kit also gives the kit 9
   capture a third independent host.
5. **Chain facts re-derived inside the live run**: the window
   (1ed17999, 24726982], the chain exit b923c724, the merge
   3cf67123, the deepest continuation bd6c4f00, the 33 kit-9
   gates and the kit 9 published capture cb0ebcf8... re-pinned
   in the byte-identical capture.
6. **Negative controls** (fail sets measured on this host before
   pinning): T1 a tampered kit 4 mirror README (one byte appended)
   is rejected by the unchanged kit 4 driver with rc=1 on exactly
   {0.2}; T2 a tampered kit 9 mirror dataset (one per-file
   addition of the head record bumped) is rejected by the
   unchanged kit 4 driver with rc=1 on exactly the ten measured
   gates {1.2, 1.5, 1.8, 2.1, 2.2, 3.1, 3.2, 3.3, 3.4, 5.T2} -
   the tamper propagates through the kit 4 driver's mirror-pin,
   continuity and live-run layers, and the tampered kit 9 driver
   fails on its three intake layers {0.2, 0.3, 0.4}, which also
   trips the kit 4 driver's own T2 control; T3 fail-closed
   self-checks (fail-gate parser sensitivity, wrong-pin
   rejection, head-record bump sensitivity).

## Result

Driver: scripts/verify-150th-kit4-second-host-one-hundred-fifty-first-host.py
(offline; all pins embedded; generated from this session's kit 2
driver by a programmatic transform with per-substitution count
logging, then the head-record block rebuilt verbatim from the
mirror dataset and verified by ast extraction). ALL GATES PASS,
negative controls detected, runs byte-identical to a fixed
point. Captured output: output/second-host-verification.txt.

## Reproduction

```sh
python3 scripts/verify-150th-kit4-second-host-one-hundred-fifty-first-host.py \
    <mirror-of-150th-kit4> <mirror-of-149th-kit9>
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
