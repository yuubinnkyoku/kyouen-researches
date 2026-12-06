# n11 session log: 155th host kit 2 - second-host verification of the 150th host kit 5 (the second-host verification of the 149th host kit 8, structural closeout chain audit of the window (e8a6f2de, 1ed17999], original push 1abc4e0d repaired by 08a368fe and 2efba8d1) (2026-12-06)

Long-term lane, 155th host execution, second kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Scope

The 150th host kit 5 (original push 1abc4e0d; repaired twice on
the 150th host: 08a368fe fixed a README title token, 2efba8d1
fixed stale kit references in the driver docstrings, prose only,
with the manifests updated to the repaired driver sha256s)
re-verified the 149th host kit 8 (the structural closeout chain
audit of the window (e8a6f2de, 1ed17999], the continuity bound of
the kit 9 re-verified by the 150th kit 4) and published its
capture (sha256 8b578c0e...). That kit 5 capture had been
reproduced by exactly one host. This kit reproduces it on an
independent host (the 155th), mirroring the post-repair main
state (README 515afb44..., driver faa8ed3e..., manifest
aba0cb26...).

## What was done

1. Mirrored both payloads fresh from main via the connector API
   and verified every file byte-exact against its git blob sha1
   by independent local recomputation before any run: the 150th
   kit 5 payload, post-repair state (4 files; git blob pins
   7293e28f.../d7db4185.../885dbfbe.../31b40d4f...) and the
   149th kit 8 payload (5 files; git blob pins f01423d7.../
   eb97f347.../b6156559.../7924dc63.../8a7cd085...), the latter
   being the kit 5 driver's single input argument.
2. Verified the mirror integrity: the kit 5 mirror's 3-entry
   manifest matches recomputation; README/driver/capture/
   manifest sha256 pins; all 4 git blob sha1s equal the live
   main tree pins. The kit 8 mirror is pinned the same way (5
   files, sha256 and git blob sha1, 3-entry manifest).
3. Re-derived the continuity pins: the kit 8 mirror dataset's
   head record equals the KIT8_HEAD_RECORD constant embedded in
   the published kit 5 driver (1ed17999, the kit 7 publishing
   commit, +1162/-0, 6 files); the dataset sha256 equals the
   fc3a7233... constant pinned by the kit 8 driver
   (DATA_SHA256), the kit 5 driver (k149_dataset_sha256) and
   this kit's driver; the kit 8 capture sha256 equals the
   87f5a7fb... constant pinned in the kit 5 driver source; the
   kit 5 driver source pins its own measured tamper fail sets
   (T1 {0.2,0.3,0.4} / T2 {0.2}).
4. Live unchanged re-execution of the kit 5 driver, three runs:
   rc=0 all runs, byte-identical with each other and with the
   kit 5 published capture (sha256 8b578c0e... reproduced
   byte-exact on this second host; 21 gate lines, ALL GATES
   PASS). Each kit 5 run internally spawns the kit 8 driver
   four times (two live runs plus two tamper controls),
   re-reproducing the kit 8 published capture (87f5a7fb...) as
   well, so this kit also gives the kit 8 capture a third
   independent host. Chain facts re-pinned inside the live run:
   the window (e8a6f2de, 1ed17999], the chain exit 386610a2,
   the merge b923c724, the kit 7 continuity gate, the deepest
   continuation 0f4e1c30.
5. Negative controls, fail sets measured on this host before
   pinning: T1 (a tampered kit 5 mirror README, one byte
   appended) is rejected by the unchanged kit 5 driver with
   rc=1 on exactly {0.2}; T2 (a tampered kit 8 mirror README,
   one byte appended) is rejected with rc=1 on exactly the
   seven measured gates {1.2, 1.3, 1.8, 3.1, 3.2, 3.3, 3.4} -
   the tamper breaks the kit 5 driver's kit 8 manifest
   recompute, README pin and blob pins, and the four live kit 8
   run gates (the kit 8 driver recomputes its own manifest from
   the tampered mirror, so its intake fails); T2b (a tampered
   kit 8 mirror dataset, one per-file addition of the head
   record bumped) is rejected with rc=1 on exactly the ten
   measured gates {1.2, 1.5, 1.8, 2.1, 2.2, 3.1, 3.2, 3.3,
   3.4, 5.T2} - the tamper propagates through the kit 5 driver's
   mirror-pin, continuity and live-run layers and trips its own
   internal T2 control; T3 fail-closed self-checks (parser
   sensitivity, wrong-pin rejection, head-record bump
   sensitivity).
6. Built the offline driver (32 gates) following the published
   150th kit 5 driver structure, extended one verification
   level to two mirrors; the kit 5 driver's own gate labels and
   chain-fact strings were taken from the published capture and
   the fail sets were measured on this host before pinning. Ran
   to a fixed point (empty-capture manifest -> all-pass run ->
   re-pin manifest to the run output -> run byte-identical,
   then a third run byte-identical). Capture sha256
   d26f4a659e9d20bc4c705c417814f44396886c99d7bf51e8969003e0b574085d;
   MANIFEST-sha256 covers the 3 payload files.

## Host counting

After this kit: the 150th kit 5 capture (8b578c0e...) is
reproduced by 2 hosts (150th, 155th); the 149th kit 8 capture
(87f5a7fb...) by 3 hosts (149th, 150th, 155th).

## Parallel-lane status

Main moved during this session: before this kit's push the HEAD
was 241afa82 (dimcirc round6), with the class-19749 segment
863-915 battery (41a44db9/1a845381/1c3b10b0, 53/53 measured
rows, two-impl agree) and this host's own kit 1 (ea60afb6) in
between; no namespace collision with this kit was found at push
time (re-checked against latest main immediately before
pushing).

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

The 150th host kit 6 (second-host verification of the 149th kit 7,
push ef2205a0, driver repaired by 2efba8d1 to 469efa97...) remains
unverified; the same method applies (mirror the post-repair main
state). The next closeout window audit starts at (337bffb8, <next
head>] (still growing with the parallel lanes; confirm the window
head against latest main before starting).
