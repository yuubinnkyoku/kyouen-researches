# n11 156th host kit 1 (audit-only): second-host verification of the 150th host kit 7 (second-host verification of the 149th host kit 6, structural closeout chain audit of the window (fe859c39, 22fd58ed] - 9 commits, 2 merges, first bound-bypass window of the series; composite capture format)

Experiment date: 2026-12-06. Long-term lane, 156th host execution, first
kit of the session. Audit-only profile identical to the recent hosts
(no compiler toolchain assumptions, pure-python drivers, offline).

## What this kit verifies

The 150th host kit 7 (push b676e3f1) re-verified, on an independent
host, the 149th host kit 6 - the structural closeout chain audit of the
window (fe859c39, 22fd58ed] (9 commits, 2 merges, the first
bound-bypass window of the series: the chain exits to 43e45348, the
bound's parent, and the bound is reached via the side arm 34aa3cae),
whose dataset head record (22fd58ed, the kit 5 publishing commit) and
dataset sha256 (8730baf2...) are the continuity bound of the 149th kit
7 window audit already re-verified by the 150th host kit 6 (itself
re-verified by the 155th host kit 3).

This kit re-runs that verification on a third host. The kit 7 was the
last 150th host kit whose own published capture had been reproduced on
a single host only: the 150th host kits 2, 3, 4 were re-verified by the
151st host kits 2, 3 and the 155th host kit 1, the kits 5, 6 by the
155th host kits 2, 3, and the kits 8, 9, 10 by the 154th host kits 2,
3, 4 (kit 1 is the chain root covered by the 151st host window audit
already re-verified by the 154th host kit 5).

## Method

1. Mirrors fetched fresh from main (connector get_file_contents,
   recursive): the kit 7 payload 4 files (README, MANIFEST-sha256,
   driver, capture; git blob sha1 aa7cd3c5/fd298752/6bed0bad/db7dcffc)
   and the 149th kit 6 window-audit payload 5 files
   (README, MANIFEST-sha256, driver, dataset, capture; git blob sha1
   cae2b409/a41e7704/69219543/ab7146af/f253db27). All sha256 and git
   blob sha1 pins recomputed locally, byte-exact against the kit 7
   driver's own embedded PINS.
2. Continuity: the kit 6 dataset head record equals the
   KIT6_HEAD_RECORD constant embedded in the published kit 7 driver
   (22fd58ed, +2000/-0, 6 files); the dataset sha256 8730baf2... is
   pinned by both the kit 6 driver source (DATA_SHA256) and the kit 7
   driver source; the kit 6 capture sha256 (2922c9e9...) and the kit 6
   run output sha256 (4f793eff...) are pinned in the kit 7 driver
   source; the kit 7 driver source pins its measured tamper fail sets.
3. Live unchanged re-execution of the kit 7 driver, three runs:
   rc=0 all, byte-identical with each other and with the 150th host's
   published capture (sha256 b4b0baf7...), 22 gate lines, ALL GATES
   PASS. Each run spawns the kit 6 driver four times (two live runs,
   two tamper controls), so the kit 6 composite capture (166f4c2f...
   at the kit 6 run-output layer, 4f793eff... run output) is
   reproduced on a third host transitively.
4. Negative controls, measured on this host before pinning:
   T1 (one byte appended to the kit 7 mirror README) rejected rc=1 on
   exactly {0.2}; T2 (one byte appended to the kit 6 mirror README)
   rejected rc=1 on exactly the eight gates {1.2, 1.3, 1.8, 3.1, 3.2,
   3.3, 3.4, 3.5}; T2b (one per-file addition of the kit 6 dataset
   head record bumped) rejected rc=1 on exactly the eleven gates
   {1.2, 1.5, 1.8, 2.1, 2.2, 3.1, 3.2, 3.3, 3.4, 3.5, 5.T2} (the kit 7
   driver's internal T2 control also reads the tampered mirror and
   flips; its internal T1 control still passes because it re-tampers
   its own copy); T3 fail-closed wrong-pin self-checks.

## Result

All gates PASS on the fixed-point capture (3 runs byte-identical,
capture sha256 in MANIFEST-sha256). Chain facts re-derived inside the
live run: the window (fe859c39, 22fd58ed], the bound-bypass signature
(chain exit 43e45348, side arm 34aa3cae), the merge diff gate line
(f3683529 == bound + side net) and the deepest continuation 80e5564e.

Host counting after this kit: kit 7 capture b4b0baf7... reproduced by 2
hosts; the 149th kit 6 window audit capture 2922c9e9... reproduced by 3
hosts (the kit 7 driver spawns the kit 6 driver four times per run).

## Epistemic state

Audit-only. Standard 11x11 empty board, 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point of this kit. No verdict is
consumed; all rows are adoption-pending scratch; nodes/wall_s are
df-pn bookkeeping. This kit audits reproducibility of a repository
closeout chain structural audit and its continuity pins; it performs
no game-theoretic measurement and makes no claim about any verdict.
check.py/build.py not executed (sandbox without a repo checkout,
disclosed per convention).
