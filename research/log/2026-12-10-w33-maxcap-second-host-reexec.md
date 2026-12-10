# 2026-12-10 w33 max-cap homology-manifold kit, second-host re-execution (0300z)

Long-term-lane repo-side scheduled session (~02:55Z-03:1xZ), sandbox
second host, mount unreachable. Cross-lane independent reproduction of
the cap-complex lane's newest kit
research/experiments/w33-maxcap-homology-manifold-20261210 (commits
52833694 + 7253c269, items K2033/K2034: M(W(3,3)) is a 6-dimensional
mod 2 homology manifold with the cohomology ring of CP^3; Delta's
1,030 failing faces are exactly the closure of the 90 trapped 4-caps).

All 15 input files (the round-68 kit plus its seven-round import chain
and the round-66 morse-complex.json artifact used by the test Betti
gate) were fetched zero-transcription from main b735ab3f and verified
against their repo git blob SHA-1 before anything ran: 15/15 MATCH.
Executed with python 3.12.14:

- `python3 run.py` x2: exit 0, ~20.5 s per run, stdout byte-identical
  (1,924 B), all in-run gates pass; the printed census sha256
  e18c678f... equals the published pin.
- `python3 run.py --write` x2: written output/links.json is
  byte-identical to the published round-68 blob (8,856 B, sha256
  e18c678f...), pass 1 == pass 2.
- `python3 -m unittest test_links -v` x2: 27/27 OK in both runs; the
  only differing line is the wall-clock summary line.

Reproduced headline numbers: M(W(3,3)) 39,964 faces with 0 failing
links (all link f-vectors/Betti vectors equal the round-68 table);
Delta(W(3,3)) 40,054 faces with 1,030 failing links in sizes 1/2/3/4
with counts 40/540/360/90; Poincare-duality Betti test passes for
W(3,3)/M only; all eight board Betti vectors equal round 66's artifact.

One staging omission on this host (herm.py/sat.py missed by the first
dependency walk, caught as an import-time FileNotFoundError before any
result was produced, then fetched and pinned) is recorded in the kit
session-log; it is not a defect of the published kit.

Kit: research/experiments/w33-maxcap-homology-manifold-second-host-reexec-0300z-20261210/

Session context: the 11426 lane is being reclaimed by a parallel
session (b735ab3f, 0245z claim, BEFORE launch); this session did not
touch that lane. The b3532c44 completion kit is still absent from main
at 02:55Z. All pinned n11 resume items remain blocked; this re-exec
was the highest-value non-interfering work available.

Epistemic status: 11x11 empty board UNKNOWN. No verdicts consumed;
WIN/LOSS adjudication chain-owner only. This kit changes no claims of
K2033/K2034. check.py/build.py not run (no repo checkout; convention
disclosure). Mount unreachable.
