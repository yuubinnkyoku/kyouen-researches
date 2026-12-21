# n11 155th host kit 1: second-host verification of the 151st host kit 3 (the second-host verification of the 150th host kit 4, itself the second-host verification of the 149th host kit 9, window (1ed17999, 24726982], push 91e51e23)

Experiment date: 2026-12-06. Long-term lane, 155th host execution,
first kit of the session. Audit-only profile. No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN
at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 151st host kit 3 (push 91e51e23) re-verified the 150th host
kit 4 (the second-host verification of the 149th host kit 9, the
structural closeout chain audit of the window (1ed17999,
24726982], published as push 24726982 - the continuity bound of
the kit 10) on a second host and published its capture (sha256
bda0c224...). That kit 3 capture had been reproduced by exactly
one host. This kit reproduces it on an independent host (the
155th), closing the 151st chain: the 154th host kits 5 and 6 have
already verified the 151st kits 1 and 2, so with this kit all
three kits of the 151st session are second-host verified.

## What was verified

1. **Mirrors**: all three payloads fetched fresh from main via
   the connector API and verified byte-exact against their git
   blob sha1s by independent local recomputation before any run:
   - the 151st kit 3 payload (4 files: README, MANIFEST-sha256,
     driver, capture; git blob pins 778e1736.../682c1ed4.../
     8b1c1058.../9435f91e..., plus its session log 4876e140...
     sha256),
   - the 150th kit 4 payload (4 files; git blob pins
     e45af233.../1c015c50.../21572168.../23f3b810..., plus its
     session log c3b55488... blob), which the kit 3 driver takes
     as its first input,
   - the 149th kit 9 payload (5 files; git blob pins
     0b0ff56c.../37926e17.../86c6df0e.../0b974ad2.../
     7bd02879...; the driver and dataset contain non-ASCII
     UTF-8, preserved through the mirror), which the kit 3
     driver takes as its second input.
2. **Kit 3 mirror integrity**: its 3-entry manifest matches
   recomputation; README/driver/capture/manifest sha256 pins;
   all 4 git blob sha1s equal the live main tree pins. The kit 4
   and kit 9 mirrors are pinned the same way (4 and 5 files,
   sha256 and git blob sha1).
3. **Continuity**: the kit 9 mirror dataset's head record equals
   the KIT9_HEAD_RECORD constant embedded in both the published
   kit 3 and kit 4 drivers (24726982, the kit 8 publishing
   commit, +2035/-0, 6 files); the dataset sha256 equals the
   f23756e2... constant pinned by the kit 9 driver
   (DATA_SHA256), the kit 4 driver (k149_dataset_sha256), the
   kit 3 driver (k149_dataset_sha256) and this kit's driver; the
   kit 4 capture sha256 equals the adcfc7d6... constant pinned
   in the kit 3 driver source (k3_capture_sha256) and this
   driver.
4. **Live unchanged re-execution of the kit 3 driver, twice**:
   rc=0 both runs, byte-identical with each other and with the
   kit 3 published capture (sha256 bda0c224... reproduced
   byte-exact on this second host). The live run reports ALL
   GATES PASS (24 gate lines). Each kit 3 run internally spawns
   the kit 4 driver four times (two live runs plus two tamper
   controls), and each kit 4 run spawns the kit 9 driver four
   times, re-reproducing the kit 4 published capture
   (adcfc7d6...) and the kit 9 published capture (cb0ebcf8...)
   as well - so this kit also gives the kit 4 capture a third
   independent host and the kit 9 capture a fourth.
5. **Chain facts re-derived inside the live run**: the window
   (1ed17999, 24726982], the merge b923c724, the chain exit
   3cf67123, the deepest continuation bd6c4f00, the 33 kit-9
   gates, the kit 9 published capture cb0ebcf8... and the kit 4
   published capture adcfc7d6... re-pinned in the
   byte-identical capture.
6. **Negative controls** (fail sets measured on this host before
   pinning): T1 a tampered kit 3 mirror README (one byte
   appended) is rejected by the unchanged kit 3 driver with
   rc=1 on exactly {0.2}; T2 a tampered kit 4 mirror README
   (one byte appended) is rejected by the unchanged kit 3 driver
   with rc=1 on exactly the eight measured gates {1.2, 1.3,
   1.7, 4.1, 4.2, 4.3, 4.4, 6.T2} - the tamper breaks the kit 3
   driver's kit 4 manifest recompute, README pin and blob pins,
   the four live kit 4 run gates (the kit 4 driver recomputes
   its own manifest from the tampered mirror), and the kit 3
   driver's own T2 control, whose measured ten-gate expectation
   no longer holds once the kit 4 driver's own intake layer
   fails; T2b a tampered kit 9 mirror dataset (one per-file
   addition of the head record bumped) is rejected by the
   unchanged kit 3 driver with rc=1 on exactly the ten measured
   gates {2.2, 2.3, 3.1, 3.2, 4.1, 4.2, 4.3, 4.4, 5.2, 6.T1} -
   the tamper propagates through the kit 3 driver's mirror-pin,
   continuity and live-run layers and trips its own T1 control;
   T3 fail-closed self-checks (fail-gate parser sensitivity,
   wrong-pin rejection, head-record bump sensitivity).

## Result

Driver: scripts/verify-151st-kit3-second-host-one-hundred-fifty-fifth-host.py
(offline; all pins embedded; structure follows the published 151st
kit 3 driver, extended one verification level to three mirrors,
with the kit 3 driver's own gate labels and chain-fact strings
taken from the published capture and the fail sets measured on
this host before pinning). ALL GATES PASS, negative controls
detected, runs byte-identical to a fixed point. Captured output:
output/second-host-verification.txt.

## Reproduction

```sh
python3 scripts/verify-151st-kit3-second-host-one-hundred-fifty-fifth-host.py \
    <mirror-of-151st-kit3> <mirror-of-150th-kit4> <mirror-of-149th-kit9>
```

Offline, no dependencies beyond python3. A future host re-derives
the verification by fetching all three payloads fresh from main
(connector get_file_contents, recursive), verifying each file's
git blob sha1 against the live tree pins by independent local
recomputation, and running this driver unchanged.

## Epistemic statement

This kit audits reproducibility of repository closeout chain
structural audits and their continuity pins only. It performs no
game-theoretic measurement and makes no claim about any verdict.
The standard 11x11 empty board remains UNKNOWN.
