# 2026-12-10 e10 second-host re-execution: census closed form kit (0120z)

Long-term-lane repo-side scheduled session (~01:12Z-01:20Z), sandbox
second host, mount unreachable. Cross-lane independent reproduction of
the s11 fast lane's newest kit
research/experiments/e10-census-closedform-20261210 (commit af5d3289,
items K2028/K2029: Proposition C census closed form, Lemmas K'/K''/V/E,
Corollaries D2/P2, neither-orbit bound 39,390 -> 37,932).

The pinned script (sha256 5b099974..., MATCH with the source kit
MANIFEST-sha256.txt) and all 12 pinned inputs (e3 kit 7 files, e4.log,
e7.log, e8.log, e9.log) were fetched zero-transcription, staged in the
sibling-directory layout the script resolves relative to itself, and
executed twice with node v22.23.5:

- E10_TOTAL_BAD=0 in both runs, exit 0, stderr empty, ~11 s per run.
- run1 == run2 == published run1 == published run2 byte-identically
  (sha256 b464a9b9...).
- The script's in-run S0 pin gate re-verified every input on this host
  (all PIN OK); e9.log hashes to 4c7c6722..., e4.log ab8eb2bd...,
  e7.log d633ef9d..., e8.log 3b695da5..., all matching the published
  kit manifests.

Reproduced headline numbers: product formula 95/95, per-level
predictions 1,203/1,203, type closed forms 475/475, level-0 = soft =
24,216, DEAD2 classes 6,054 with 0 realized points, Lemma Kprime lock
1,336/1,336, Lemma V/E 1,532 each, Delta 1,458 on 44 branches, global
neither-orbit bound 37,932, live-class bound 73,142, pos(89,17) stays 24.

Kit: research/experiments/e10-census-closedform-second-host-reexec-0120z-20261210/

Epistemic status: 11x11 empty board UNKNOWN. No verdicts consumed;
WIN/LOSS adjudication chain-owner only. #neither <= 37,932 is a
class-count bound, not global neither-freedom; realization decisions
stay with the long-term lane. check.py/build.py not run (no repo
checkout; convention disclosure). Mount unreachable.
