# n11 155th host kit 3: second-host verification of the 150th host kit 6 (the second-host verification of the 149th host kit 7, structural closeout chain audit of the window (22fd58ed, e8a6f2de], smallest window of the series, composite capture format; original push ef2205a0 repaired by 2efba8d1)

Experiment date: 2026-12-06. Long-term lane, 155th host execution,
third kit of the session. Audit-only profile. No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN
at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 150th host kit 6 (original push ef2205a0, repaired by 2efba8d1
- stale kit references in the driver docstrings, prose only, with
the manifest updated to the repaired driver sha256) re-verified
the 149th host kit 7 (the structural closeout chain audit of the
window (22fd58ed, e8a6f2de], 2 commits, linear, the smallest
window of the series, whose dataset head record and dataset sha256
are the continuity bound of the kit 8 re-verified by the 150th
kit 4... and the kit 5) and published its capture (sha256
11f1738f...). That kit 6 capture had been reproduced by exactly
one host. This kit reproduces it on an independent host (the
155th), mirroring the post-repair main state. With this kit all
six kits of the 150th session are second-host verified (kits 1-4
by the 151st chain, kits 5-6 by this host's kits 2-3).

## What was verified

1. **Mirrors**: both payloads fetched fresh from main via the
   connector API and verified byte-exact against their git blob
   sha1s by independent local recomputation before any run:
   - the 150th kit 6 payload, post-repair state (4 files: README,
     MANIFEST-sha256, driver, capture; git blob pins
     dedd37d9.../a0482505.../71e9055a.../e9d75b95...; sha256
     pins e7683503.../2ec18a7c.../469efa97.../11f1738f...),
   - the 149th kit 7 payload (5 files: README, MANIFEST-sha256,
     driver, dataset JSON, capture; git blob pins
     5b6a836c.../4a5617bb.../5184d04e.../3cd415f7.../
     53d82046...), which the kit 6 driver takes as its input.
2. **Mirror integrity**: the kit 6 mirror's 3-entry manifest
   matches recomputation; README/driver/capture/manifest sha256
   pins; all 4 git blob sha1s equal the live main tree pins. The
   kit 7 mirror is pinned the same way (5 files, sha256 and git
   blob sha1, 3-entry manifest).
3. **Continuity**: the kit 7 mirror dataset's head record equals
   the KIT7_HEAD_RECORD constant embedded in the published kit 6
   driver (e8a6f2de, the kit 6 publishing commit, +2225/-0, 6
   files); the dataset sha256 equals the bd8d7758... constant
   pinned by the kit 7 driver (DATA_SHA256), the kit 6 driver
   (k149_dataset_sha256) and this kit's driver; the kit 7
   composite capture sha256 (166f4c2f...) and the kit 7 run
   output sha256 (5b47c8f6...) pinned in the kit 6 driver source;
   the kit 6 driver source pins its own measured tamper fail
   sets (T1 {0.2,0.3,0.4} / T2 {0.2}).
4. **Live unchanged re-execution of the kit 6 driver, three
   runs**: rc=0 all runs, byte-identical with each other and
   with the kit 6 published capture (sha256 11f1738f...
   reproduced byte-exact on this second host). The live run
   reports ALL GATES PASS (22 gate lines). Each kit 6 run
   internally spawns the kit 7 driver four times (two live runs
   plus two tamper controls), re-reproducing the kit 7 published
   composite capture (166f4c2f...) as well - so this kit also
   gives the kit 7 capture a third independent host.
5. **Chain facts re-derived inside the live run**: the window
   (22fd58ed, e8a6f2de], the deepest continuation 103f0df6, the
   composite capture reconstruction and the run output sha256
   5b47c8f6... re-pinned in the byte-identical capture.
6. **Negative controls** (fail sets measured on this host before
   pinning): T1 a tampered kit 6 mirror README (one byte
   appended) is rejected by the unchanged kit 6 driver with
   rc=1 on exactly {0.2} (its own manifest recompute); T2 a
   tampered kit 7 mirror README (one byte appended) is rejected
   by the unchanged kit 6 driver with rc=1 on exactly the eight
   measured gates {1.2, 1.3, 1.8, 3.1, 3.2, 3.3, 3.4, 3.5} -
   the tamper breaks the kit 6 driver's kit 7 manifest recompute,
   README pin and blob pins, and the five live kit 7 run gates
   (the kit 7 driver recomputes its own manifest from the
   tampered mirror, so its intake fails and the rc=0 / run
   output sha / composite reconstruction / ALL GATES PASS
   expectations no longer hold); T2b a tampered kit 7 mirror
   dataset (one per-file addition of the head record bumped) is
   rejected with rc=1 on exactly the eleven measured gates
   {1.2, 1.5, 1.8, 2.1, 2.2, 3.1, 3.2, 3.3, 3.4, 3.5, 5.T2} -
   the tamper propagates through the kit 6 driver's mirror-pin,
   continuity and live-run layers and trips its own internal T2
   control; T3 fail-closed self-checks (fail-gate parser
   sensitivity, wrong-pin rejection, head-record bump
   sensitivity).

## Result

Driver: scripts/verify-150th-kit6-second-host-one-hundred-fifty-fifth-host.py
(offline; all pins embedded; structure follows the published 150th
kit 6 driver, extended one verification level to two mirrors,
with the kit 6 driver's own gate labels and chain-fact strings
taken from the published capture and the fail sets measured on
this host before pinning). ALL GATES PASS (33 gates), negative
controls detected, runs byte-identical to a fixed point.
Captured output: output/second-host-verification.txt.

## Reproduction

```sh
python3 scripts/verify-150th-kit6-second-host-one-hundred-fifty-fifth-host.py \
    <mirror-of-150th-kit6> <mirror-of-149th-kit7>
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
