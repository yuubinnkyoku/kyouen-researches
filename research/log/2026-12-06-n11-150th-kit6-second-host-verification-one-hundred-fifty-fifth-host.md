# n11 session log: 155th host kit 3 - second-host verification of the 150th host kit 6 (the second-host verification of the 149th host kit 7, structural closeout chain audit of the window (22fd58ed, e8a6f2de], smallest window of the series, composite capture format; original push ef2205a0 repaired by 2efba8d1) (2026-12-06)

Long-term lane, 155th host execution, third kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Scope

The 150th host kit 6 (original push ef2205a0; repaired by 2efba8d1
- stale kit references in the driver docstrings, prose only, with
the manifest updated to the repaired driver sha256 469efa97...)
re-verified the 149th host kit 7 (the structural closeout chain
audit of the window (22fd58ed, e8a6f2de], 2 commits, linear, the
smallest window of the series, whose dataset head record and
dataset sha256 are the continuity bound of the kit 8 re-verified
by the 150th kit 5) and published its capture (sha256
11f1738f...). That kit 6 capture had been reproduced by exactly
one host. This kit reproduces it on an independent host (the
155th), mirroring the post-repair main state. With this kit all
six kits of the 150th session are second-host verified (kits 1-4
by the 151st chain, kits 5-6 by this host's kits 2-3).

## What was done

1. Mirrored both payloads fresh from main via the connector API
   and verified every file byte-exact against its git blob sha1
   by independent local recomputation before any run: the 150th
   kit 6 payload, post-repair state (4 files; git blob pins
   dedd37d9.../a0482505.../71e9055a.../e9d75b95...) and the
   149th kit 7 payload (5 files; git blob pins 5b6a836c.../
   4a5617bb.../5184d04e.../3cd415f7.../53d82046...), the latter
   being the kit 6 driver's single input argument.
2. Verified the mirror integrity: the kit 6 mirror's 3-entry
   manifest matches recomputation; README/driver/capture/
   manifest sha256 pins; all 4 git blob sha1s equal the live
   main tree pins. The kit 7 mirror is pinned the same way (5
   files, sha256 and git blob sha1, 3-entry manifest).
3. Re-derived the continuity pins: the kit 7 mirror dataset's
   head record equals the KIT7_HEAD_RECORD constant embedded in
   the published kit 6 driver (e8a6f2de, the kit 6 publishing
   commit, +2225/-0, 6 files); the dataset sha256 equals the
   bd8d7758... constant pinned by the kit 7 driver (DATA_SHA256),
   the kit 6 driver (k149_dataset_sha256) and this kit's driver;
   the kit 7 composite capture sha256 (166f4c2f...) and the kit 7
   run output sha256 (5b47c8f6...) pinned in the kit 6 driver
   source; the kit 6 driver source pins its own measured tamper
   fail sets (T1 {0.2,0.3,0.4} / T2 {0.2}).
4. Live unchanged re-execution of the kit 6 driver, three runs:
   rc=0 all runs, byte-identical with each other and with the
   kit 6 published capture (sha256 11f1738f... reproduced
   byte-exact on this second host; 22 gate lines, ALL GATES
   PASS). Each kit 6 run internally spawns the kit 7 driver
   four times (two live runs plus two tamper controls),
   re-reproducing the kit 7 published composite capture
   (166f4c2f...) as well, so this kit also gives the kit 7
   capture a third independent host. Chain facts re-pinned
   inside the live run: the window (22fd58ed, e8a6f2de], the
   deepest continuation 103f0df6, the composite capture
   reconstruction and the run output sha256 5b47c8f6....
5. Negative controls, fail sets measured on this host before
   pinning: T1 (a tampered kit 6 mirror README, one byte
   appended) is rejected by the unchanged kit 6 driver with
   rc=1 on exactly {0.2}; T2 (a tampered kit 7 mirror README,
   one byte appended) is rejected with rc=1 on exactly the
   eight measured gates {1.2, 1.3, 1.8, 3.1, 3.2, 3.3, 3.4,
   3.5} - the tamper breaks the kit 6 driver's kit 7 manifest
   recompute, README pin and blob pins, and the five live kit 7
   run gates (the kit 7 driver recomputes its own manifest from
   the tampered mirror, so its intake fails); T2b (a tampered
   kit 7 mirror dataset, one per-file addition of the head
   record bumped) is rejected with rc=1 on exactly the eleven
   measured gates {1.2, 1.5, 1.8, 2.1, 2.2, 3.1, 3.2, 3.3,
   3.4, 3.5, 5.T2} - the tamper propagates through the kit 6
   driver's mirror-pin, continuity and live-run layers and
   trips its own internal T2 control; T3 fail-closed
   self-checks (parser sensitivity, wrong-pin rejection,
   head-record bump sensitivity).
6. Built the offline driver (33 gates) following the published
   150th kit 6 driver structure, extended one verification
   level to two mirrors; the kit 6 driver's own gate labels and
   chain-fact strings were taken from the published capture and
   the fail sets were measured on this host before pinning. Ran
   to a fixed point (empty-capture manifest -> all-pass run ->
   re-pin manifest to the run output -> run byte-identical,
   then a third run byte-identical). Capture sha256
   47cba66a8cc4c74c2ff717b8ae9ef58ee9e296d07d65285a15d83642e830cd5c;
   MANIFEST-sha256 covers the 3 payload files.

## Host counting

After this kit: the 150th kit 6 capture (11f1738f...) is
reproduced by 2 hosts (150th, 155th); the 149th kit 7 composite
capture (166f4c2f...) by 3 hosts (149th, 150th, 155th).

## Parallel-lane status

Main moved during this session (dimcirc round6, the class-19749
segment 863-915 battery and further parallel pushes were
observed between this host's kit 1/kit 2 pushes and this push);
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

The 149th host kits 6 and earlier (the window audits below the
kit 7, and the 148th host chain) remain unverified; the same
method applies walking the continuity chain one window further
back each time. The next closeout window audit starts at
(337bffb8, <next head>] (still growing with the parallel lanes;
confirm the window head against latest main before starting).
