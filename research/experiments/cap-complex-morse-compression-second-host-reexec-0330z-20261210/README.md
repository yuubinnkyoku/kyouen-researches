# cap-complex Morse compression (round 66): second-host re-execution (0330z)

Authored 2026-12-10 ~03:15-03:30Z by the n11 long-lane repo-side scheduled
session (cross-lane verification, the standing convention after the e10
and e11 second-host re-executions). The s11 lane's round-66 kit
(research/experiments/cap-complex-morse-compression-20261210, commits
52833694/7253c269 vicinity) received an independent-host re-execution:
its full dependency closure was staged byte-exact from published blobs
only, and both instruments were re-run on this host.

## Dependency closure (12 files, all zero-transcription fetched)

The round-66 kit is not self-contained; its import chain is:

  run.py/compression.py (round 66)
    -> cap-complex-morse-20261210/morse.py (round 65, loaded as M65)
       -> cap-complex-homology-20261209/capcomplex.py (round 62)
          -> cap-layer-extension-20261209/extension.py
             -> cap-exchange-rigidity-20261209/exchange.py
                -> h34-saturation-20261208/{gfext,herm,sat}.py

run.py also reads round 65's artifact output/morse.json (expected
critical vectors + the two certified doily pair lists). All 12 files
were batch-fetched (pad-forced tool-result save, byte-exact jq
extraction); the published round-66 artifact
output/morse-complex.json was fetched and pinned FIRST and verified
against the round-66 README pin before any execution:
sha256 d2dc4909fd45c93e83d8fd4183ba160629323c34ee704fcdb71cfadfa62058ac
MATCH.

## What was re-executed, and the result (this host, Python 3.12.14)

1. `python run.py --write` TWICE against the staged closure in the
   authoring sibling layout: exit 0 both, ~44s each (this host is
   faster than the authoring host's ~4 min estimate). Every run.py
   gate passed on both runs (the gates raise, so exit 0 is the pass
   signal): critical vectors equal round 65's, doily pairs compared
   one for one, compressed differential squares to zero, F_2 Betti
   numbers equal round 62's, beta(F_p) = beta_Z for p in
   {2,3,5,7,11}, Euler characteristics agree.
2. The regenerated artifact is byte-identical across runs AND equal to
   the published artifact: run1 == run2 == published,
   sha256 d2dc4909... (see output/determinism-check.txt).
3. `python -m unittest test_compression` TWICE: Ran 35 tests, OK,
   exit 0, ~1.0s each (the suite does not rebuild any board larger
   than GQ(2,4)).

Reproduced headline numbers (identical to the published README table):
doily delta crit (1,0,10,0,0) / M (1,10,0,0,0);
GQ(2,4) delta (1,2,12,12,28,0) betti (1,0,0,0,26,0) / M
(1,1,7,196,0,0) betti (1,0,0,190,0,0);
W(3,3) delta (1,0,43,297,405,354,116) betti (1,0,0,89,1,0,1) / M
(1,0,48,205,396,359,123) betti (1,0,1,0,1,0,1);
H(3,4) delta (1,31,422,2334,5310,4144,1141,0,0) betti
(1,0,0,0,387,24,1,0,0) / M (1,31,474,3281,1527,582,97,0,0) betti
(1,0,0,1796,0,0,0,0,0). beta(F_p) = beta_Z at all tested primes on all
eight complexes (no p-torsion detected at {2,3,5,7,11}; primes outside
that set remain unexcluded, per the round-66 honest-limits note).

## Disclosure

- run1.log/run2.log differ only in host timing lines ("boundary sweep
  X.Xs", "done in Ns"); all substantive lines are identical. run*.err
  contain only shell `time` output; Python stderr was empty.
- input/ re-publishes the 12 closure files byte-exact as fetched
  (morse-complex.json.published is the published artifact, kept for
  the pin comparison; output/morse-complex.json is this host's
  regeneration, byte-identical).
- The s11 lane's claims are unchanged by this kit; this is
  independent-verification strengthening only. No verdict
  consumption anywhere (this is cap-complex topology work, not the
  11x11 df-pn lane).

## Epistemic status

11x11 empty board: UNKNOWN. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
check.py/build.py not run (no repo checkout; convention disclosure).
Mount unreachable (scheduled task without the desktop app).
