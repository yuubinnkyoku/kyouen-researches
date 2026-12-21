# n11 session log: 151st host kit 2 - second-host verification of the 150th host kit 3 (the second-host verification of the 149th host kit 10, window (24726982, 3db2b139], push eecc03d3) (2026-12-06)

Long-term lane, 151st host execution, second kit of the session
(kit 1: the structural closeout chain audit of the window
(63976e47, 337bffb8], push 8f77a1fc). Audit-only: no
game-theoretic measurement, no verdict consumed.

## Scope

The 150th host kit 3 (push eecc03d3) re-verified the 149th host
kit 10 on a second host and published its capture (sha256
41497b60...). That capture had been reproduced by exactly one
host. This kit reproduces it on an independent host, starting the
next layer of the verification chain: the second-host
verification kits themselves. With the 150th kits 3-5 having
opened the 149th kits 6-14 gap at its root (kit 10 first), this
kit begins closing the verification of the verifiers.

## What was done

1. Mirrored both payloads fresh from main via the connector API
   and verified every file byte-exact against its git blob sha1
   by independent local recomputation before any run: the 150th
   kit 3 payload (4 files + its session log; git blob pins
   7c567e72.../fc3d5e4a.../961353fa.../71686c49.../b3069571...)
   and the 149th kit 10 payload (5 files; git blob pins
   2b028cca.../7bcdedfb.../17e5f293.../36d8368e.../fd2fc8ad...),
   which the kit 3 driver takes as its input argument.
2. Verified the kit 3 mirror integrity: its 3-entry manifest
   matches recomputation; README/driver/capture/manifest sha256
   pins; all 4 git blob sha1s equal the live main tree pins.
3. Re-derived the continuity pins: the kit 10 mirror dataset's
   head record equals the KIT10_HEAD_RECORD constant embedded in
   the published kit 3 driver (3db2b139, the kit 9 publishing
   commit, +1987/-0, 6 files); the dataset sha256 equals the
   d5533a33... constant pinned by the kit 10 driver
   (DATA_SHA256), the kit 3 driver (k149_dataset_sha256) and
   this kit's driver.
4. Live unchanged re-execution of the kit 3 driver, twice: rc=0
   both runs, byte-identical with each other and with the kit 3
   published capture (sha256 41497b60... reproduced byte-exact on
   this second host; 21 gate lines, ALL GATES PASS). Each kit 3
   run internally spawns the kit 10 driver four times (two live
   runs plus two tamper controls), re-reproducing the kit 10
   published capture (e43c3ae8...) as well, so this kit also
   gives the kit 10 capture a third independent host. Chain
   facts re-pinned inside the live run: the window (24726982,
   3db2b139], the merge e505fa2f, the chain exit 3cf67123, the
   deepest continuation 386610a2, the 33 kit-10 gates.
5. Negative controls, fail sets measured on this host before
   pinning: T1 (a tampered kit 3 mirror README, one byte appended)
   is rejected by the unchanged kit 3 driver with rc=1 on exactly
   {0.2}; T2 (a tampered kit 10 mirror dataset, one per-file
   addition of the head record bumped) is rejected with rc=1 on
   exactly the ten measured gates {1.2, 1.5, 1.8, 2.1, 2.2, 3.1,
   3.2, 3.3, 3.4, 5.T2} - the tamper propagates through the kit 3
   driver's mirror-pin, continuity and live-run layers, and the
   tampered kit 10 driver fails on its three intake layers
   {0.2, 0.3, 0.4}, which also trips the kit 3 driver's own T2
   control; T3 fail-closed self-checks (parser sensitivity,
   wrong-pin rejection, head-record bump sensitivity).
6. Built the offline driver (24 gates), ran it to a fixed point
   (dummy capture -> run -> re-pin manifest -> run byte-identical,
   then a third run byte-identical). Capture sha256
   ecc3d6a58e81d9de86b7514cdb4eff556e30462da93da256f520d7a5b0f9bc8b;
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

The 150th host kits 4-5 (the second-host verifications of the
149th kits 9 and 8, pushes 1a8e779e and 1abc4e0d) are now the
next unverified second-host verification kits of that series; the
same method applies. The 149th kits 6-7 window audits remain
without second-host verification, and the next closeout window
audit starts at (337bffb8, <next head>] (at this kit's collection
time the main HEAD was f9c0ab2d with a q5 math lane pushing
4 commits 10:38:44Z-10:39:49Z; confirm the window head against
latest main before starting).
