# n11 session log: 155th host kit 1 - second-host verification of the 151st host kit 3 (the second-host verification of the 150th host kit 4, itself the second-host verification of the 149th host kit 9, window (1ed17999, 24726982], push 91e51e23) (2026-12-06)

Long-term lane, 155th host execution, first kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Scope

The 151st host kit 3 (push 91e51e23) re-verified the 150th host
kit 4 (the second-host verification of the 149th host kit 9, the
structural closeout chain audit of the window (1ed17999,
24726982], published as push 24726982 - the continuity bound of
the kit 10) on a second host and published its capture (sha256
bda0c224...). That kit 3 capture had been reproduced by exactly
one host. This kit reproduces it on an independent host (the
155th), closing the 151st chain: the 154th host kits 5 and 6
have already verified the 151st kits 1 and 2, so with this kit
all three kits of the 151st session are second-host verified.

## What was done

1. Mirrored all three payloads fresh from main via the connector
   API and verified every file byte-exact against its git blob
   sha1 by independent local recomputation before any run: the
   151st kit 3 payload (4 files + its session log; git blob pins
   778e1736.../682c1ed4.../8b1c1058.../9435f91e...; session log
   sha256 4876e140...), the 150th kit 4 payload (4 files + its
   session log; git blob pins e45af233.../1c015c50.../
   21572168.../23f3b810.../c3b55488...) and the 149th kit 9
   payload (5 files; git blob pins 0b0ff56c.../37926e17.../
   86c6df0e.../0b974ad2.../7bd02879...; the driver and dataset
   contain non-ASCII UTF-8, preserved through the mirror), the
   latter two being the kit 3 driver's input arguments.
2. Verified the kit 3 mirror integrity: its 3-entry manifest
   matches recomputation; README/driver/capture/manifest sha256
   pins; all 4 git blob sha1s equal the live main tree pins. The
   kit 4 and kit 9 mirrors are pinned the same way (4 and 5
   files, sha256 and git blob sha1).
3. Re-derived the continuity pins: the kit 9 mirror dataset's
   head record equals the KIT9_HEAD_RECORD constant embedded in
   both the published kit 3 and kit 4 drivers (24726982, the kit
   8 publishing commit, +2035/-0, 6 files); the dataset sha256
   equals the f23756e2... constant pinned by the kit 9 driver
   (DATA_SHA256), the kit 4 driver (k149_dataset_sha256), the
   kit 3 driver (k149_dataset_sha256) and this kit's driver; the
   kit 4 capture sha256 equals the adcfc7d6... constant pinned
   in the kit 3 driver source (k3_capture_sha256) and this
   driver.
4. Live unchanged re-execution of the kit 3 driver, twice: rc=0
   both runs, byte-identical with each other and with the kit 3
   published capture (sha256 bda0c224... reproduced byte-exact on
   this second host; 24 gate lines, ALL GATES PASS). Each kit 3
   run internally spawns the kit 4 driver four times (two live
   runs plus two tamper controls), and each kit 4 run spawns the
   kit 9 driver four times, re-reproducing the kit 4 published
   capture (adcfc7d6...) and the kit 9 published capture
   (cb0ebcf8...) as well, so this kit also gives the kit 4
   capture a third independent host and the kit 9 capture a
   fourth. Chain facts re-pinned inside the live run: the window
   (1ed17999, 24726982], the merge b923c724, the chain exit
   3cf67123, the deepest continuation bd6c4f00, the 33 kit-9
   gates.
5. Negative controls, fail sets measured on this host before
   pinning: T1 (a tampered kit 3 mirror README, one byte
   appended) is rejected by the unchanged kit 3 driver with
   rc=1 on exactly {0.2}; T2 (a tampered kit 4 mirror README,
   one byte appended) is rejected with rc=1 on exactly the eight
   measured gates {1.2, 1.3, 1.7, 4.1, 4.2, 4.3, 4.4, 6.T2} -
   the tamper breaks the kit 3 driver's kit 4 manifest
   recompute, README pin and blob pins, the four live kit 4 run
   gates (the kit 4 driver recomputes its own manifest from the
   tampered mirror), and the kit 3 driver's own T2 control,
   whose measured ten-gate expectation no longer holds once the
   kit 4 driver's own intake layer fails; T2b (a tampered kit 9
   mirror dataset, one per-file addition of the head record
   bumped) is rejected with rc=1 on exactly the ten measured
   gates {2.2, 2.3, 3.1, 3.2, 4.1, 4.2, 4.3, 4.4, 5.2, 6.T1} -
   the tamper propagates through the kit 3 driver's mirror-pin,
   continuity and live-run layers and trips its own T1 control;
   T3 fail-closed self-checks (parser sensitivity, wrong-pin
   rejection, head-record bump sensitivity).
6. Built the offline driver (28 gates) following the published
   151st kit 3 driver structure, extended one verification
   level to three mirrors; the kit 3 driver's own gate labels
   and chain-fact strings were taken from the published capture
   (note: the kit 3 driver's output contains "33 kit-9 gates",
   not "33 gates", and only the abbreviated "cb0ebcf8..." form
   of the kit 9 capture sha). Ran to a fixed point (draft
   capture -> run -> re-pin manifest -> run byte-identical,
   then a third run byte-identical). Capture sha256
   de9b776e57b0192da145030d4d1963df448fa75bb12fb4af7589d5f486a4515a;
   MANIFEST-sha256 covers the 3 payload files.

## Host counting

After this kit: the 151st kit 3 capture (bda0c224...) is
reproduced by 2 hosts (151st, 155th); the 150th kit 4 capture
(adcfc7d6...) by 3 hosts (150th, 151st, 155th); the 149th kit 9
capture (cb0ebcf8...) by 4 hosts (149th, 150th, 151st, 155th).

## Parallel-lane status

The q5 math lane and other substance lanes were active during
this session (main HEAD moved past 0c50c876 before this push);
no namespace collision with this kit was found at push time
(re-checked against latest main immediately before pushing).

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point of this kit. This kit audits
reproducibility of repository closeout chain structural audits
and their continuity pins only; it performs no game-theoretic
measurement and makes no claim about any verdict. 11x11 substance
work (two-stone root closure, coordinator certificate candidates)
remains the chain owner's lane. check.py/build.py were not run in
this session (no repo checkout on this host; the kit is
self-contained and offline).

## Next

The 150th host kit 5 (the second-host verification of the
149th kit 8, push 1abc4e0d, repaired by 08a368fe for a README
title token) and the 150th host kit 6 (second-host verification
of the 149th kit 7, push ef2205a0) remain unverified; the same
method applies (mirror the repaired README for kit 5). The next
closeout window audit starts at (337bffb8, <next head>] (still
growing with the parallel lanes; confirm the window head
against latest main before starting).
