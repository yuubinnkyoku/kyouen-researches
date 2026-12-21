session-log: w33-maxcap-homology-manifold second-host re-exec (0545z, 2026-12-10)
===============================================================================

Session: long-term lane (長期レーン), sandbox second host, 2026-12-10 ~05:36-05:55Z.
Environment: Python 3.12.14, node v22.23.5, fresh sandbox; no repo checkout
(GitHub API fetch/push only); user's computer (mount) unreachable (scheduled task).

Target: research/experiments/w33-maxcap-homology-manifold-20261210/ (Round 68,
updated by K2033 at 05:00:52Z with the 6-dimensional S^2*S^3 calibration).

Steps
-----
1. Latest main re-fetched before starting this target (HEAD 7ed44b17, the parallel
   session's e14 re-exec kit); no w33 re-exec existed.
2. Dependency chain traced by reading the kit's imports (links.py -> cohomology.py
   -> compression.py -> morse.py -> capcomplex.py -> extension.py -> exchange.py
   -> gfext/herm/sat.py, terminal at h34-saturation-20261208) and staged
   zero-transcription: 15 files, all 15/15 git blob SHA-1 MATCH; the four kit
   files and the published artifact byte-exact vs repo (see verify/staging-pins.txt).
   test_links also requires the round-66 artifact morse-complex.json (staged,
   blob-verified).
3. Two isolated staging trees with the sibling-kit layout; in each, cold:
     python3 run.py                    ~19.3 s (run1) / ~19.1 s (run2)
     python3 run.py --write            -> output/links.json
     python3 -m unittest test_links -v  60.3 s (run1) / 59.3 s (run2), 33/33 OK
   All commands exit 0; run.py writes nothing to stderr.
4. Comparisons:
   - run_main.log: run1 == run2 byte-identical (ce9f0ea5...).
   - links.json: run1 == run2 == published byte-identical (8ba562fa...).
   - unittest.log: identical except the ResourceWarning staging-path line and the
     final wall-clock line (both disclosed; all 33 test lines raw-identical).
   - Reproduced headline: M(W(3,3)) 39,964 faces / 0 failing links; Delta 1,030
     failing faces = closure of the 90 trapped 4-caps; K2033 6-dim calibration
     (S^2*S^3 = S^6, 40 facets, Betti [1,0,0,0,0,0,1], one-facet-removed control
     failing at every size 1..6) passes in both runs.
5. Push: kit 10 files + research/log entry (all <10 KB; no chunked push needed).
   Pre-push duplicate check performed against latest main (see below).

Parallel-session note
---------------------
At 05:35:31Z a parallel session (same-conversation post-reset instance, disclosed
in its commit) published the e14-primitive-criterion re-exec (0535z). This session
had independently completed the same e14 re-exec (run1==run2==published
byte-identical 99319df3..., provenance regeneration e1c9663e...) minutes earlier
and, per the non-duplication protocol, did NOT publish its own e14 kit; the two
independent re-executions agree completely (both reproduce all K2038 gates:
never-primitive 0, SKIP 6 resolved, census 1,060 = 301/301/46/412, neither-orbit
bound 20,432 unchanged, E14_TOTAL_BAD=0).

Post-push fetch-back verification (filled after push)
----------------------------------------------------
Commit 42c259dc fetched back (12 files: 11 kit files + research/log entry) and
compared byte-exact against the local staged originals:

- 12/12 MATCH, no repair needed. All output pins verified on the repo bytes:
  run_main.log ce9f0ea5... (run1 == run2), links.json 8ba562fa... (run1 == run2
  == target-kit published artifact), unittest.log 2b96fe34.../c26f1696... as
  disclosed. README/MANIFEST/session-log/verify files and the log entry all
  byte-exact. All files <10 KB, so the chunked-push protocol was not required
  here; the fetch-back gate confirms the small-file path landed complete.
