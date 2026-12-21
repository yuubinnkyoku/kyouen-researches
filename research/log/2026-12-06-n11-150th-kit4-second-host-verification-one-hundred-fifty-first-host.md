# n11 session log: 151st host kit 3 - second-host verification of the 150th host kit 4 (the second-host verification of the 149th host kit 9, window (1ed17999, 24726982], push 1a8e779e) (2026-12-06)

Long-term lane, 151st host execution, third kit of the session
(kit 1: the structural closeout chain audit of the window
(63976e47, 337bffb8], push 8f77a1fc; kit 2: the second-host
verification of the 150th host kit 3, push d935c29c). Audit-only:
no game-theoretic measurement, no verdict consumed.

## Scope

The 150th host kit 4 (push 1a8e779e) re-verified the 149th host
kit 9 (the structural closeout chain audit of the window
(1ed17999, 24726982], published as push 24726982 - the continuity
bound of the kit 10) on a second host and published its capture
(sha256 adcfc7d6...). That kit 4 capture had been reproduced by
exactly one host. This kit reproduces it on an independent host,
continuing the verification of the verifiers opened by this
session's kit 2.

## What was done

1. Mirrored both payloads fresh from main via the connector API
   and verified every file byte-exact against its git blob sha1
   by independent local recomputation before any run: the 150th
   kit 4 payload (4 files + its session log; git blob pins
   e45af233.../1c015c50.../21572168.../23f3b810.../c3b55488...)
   and the 149th kit 9 payload (5 files; git blob pins
   0b0ff56c.../37926e17.../86c6df0e.../0b974ad2.../7bd02879...;
   the driver and dataset contain non-ASCII UTF-8, preserved
   through the mirror), which the kit 4 driver takes as its
   input argument.
2. Verified the kit 4 mirror integrity: its 3-entry manifest
   matches recomputation; README/driver/capture/manifest sha256
   pins; all 4 git blob sha1s equal the live main tree pins.
3. Re-derived the continuity pins: the kit 9 mirror dataset's
   head record equals the KIT9_HEAD_RECORD constant embedded in
   the published kit 4 driver (24726982, the kit 8 publishing
   commit, +2035/-0, 6 files); the dataset sha256 equals the
   f23756e2... constant pinned by the kit 9 driver (DATA_SHA256),
   the kit 4 driver (k149_dataset_sha256) and this kit's driver.
4. Live unchanged re-execution of the kit 4 driver, twice: rc=0
   both runs, byte-identical with each other and with the kit 4
   published capture (sha256 adcfc7d6... reproduced byte-exact on
   this second host; 21 gate lines, ALL GATES PASS). Each kit 4
   run internally spawns the kit 9 driver four times (two live
   runs plus two tamper controls), re-reproducing the kit 9
   published capture (cb0ebcf8...) as well, so this kit also
   gives the kit 9 capture a third independent host. Chain facts
   re-pinned inside the live run: the window (1ed17999, 24726982],
   the chain exit b923c724, the merge 3cf67123, the deepest
   continuation bd6c4f00, the 33 kit-9 gates.
5. Negative controls, fail sets measured on this host before
   pinning: T1 (a tampered kit 4 mirror README, one byte appended)
   is rejected by the unchanged kit 4 driver with rc=1 on
   exactly {0.2}; T2 (a tampered kit 9 mirror dataset, one
   per-file addition of the head record bumped) is rejected with
   rc=1 on exactly the ten measured gates {1.2, 1.5, 1.8, 2.1,
   2.2, 3.1, 3.2, 3.3, 3.4, 5.T2} - the tamper propagates through
   the kit 4 driver's mirror-pin, continuity and live-run layers,
   and the tampered kit 9 driver fails on its three intake layers
   {0.2, 0.3, 0.4}, which also trips the kit 4 driver's own T2
   control; T3 fail-closed self-checks (parser sensitivity,
   wrong-pin rejection, head-record bump sensitivity).
6. Built the offline driver (24 gates) by a programmatic
   transform of this session's kit 2 driver (per-substitution
   count logging). The transform needed three post-transform
   repairs, all caught before publication by compile checks, the
   ast extraction of the embedded head record, and the driver's
   own gates: (a) the global sha-replacement had corrupted the
   chain-exit sha inside the embedded KIT9_HEAD_RECORD msg_head
   (the block was rebuilt verbatim from the mirror dataset and
   verified by ast extraction == dataset record); (b) a
   line-split filename in the payload list had escaped the
   filename substitution (gate 0.1 caught it); (c) two
   line-split label strings (the push sha in the header print,
   the window bounds in the gate 5.1 label) had escaped their
   substitutions (caught by capture review before pinning).
   Ran to a fixed point (dummy capture -> run -> re-pin manifest
   -> run byte-identical, then a third run byte-identical).
   Capture sha256
   bda0c22449e8a5c2ccc462a7b6adf12fcd61bf3b6595172645d44463cde1f014;
   MANIFEST-sha256 covers the 3 payload files.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point of this kit. This kit audits
reproducibility of repository closeout chain structural audits
and their continuity pins only; it performs no game-theoretic
measurement and makes no claim about any verdict. 11x11 substance
work (two-stone root closure, coordinator certificate candidates)
remains the chain owner's lane.

## Next

The 150th host kit 5 (the second-host verification of the
149th kit 8, push 1abc4e0d, repaired by 08a368fe for a README
title token) is the last unverified kit of that series; the same
method applies (mirror the repaired README). The 150th host kit 6
(second-host verification of the 149th kit 7, push ef2205a0) is
also unverified. The next closeout window audit starts at
(337bffb8, <next head>] (still growing with the q5 math lane and
the 150th host's kits; confirm the window head against latest
main before starting).
