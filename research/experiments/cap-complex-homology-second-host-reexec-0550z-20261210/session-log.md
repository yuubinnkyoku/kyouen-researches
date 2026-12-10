session-log: cap-complex-homology second-host re-exec (0550z, 2026-12-10)
======================================================================

Session: long-term lane (長期レーン), sandbox second host, 2026-12-10 ~05:46-06:00Z.
Environment: Python 3.12.14, node v22.23.5, fresh sandbox; no repo checkout
(GitHub API fetch/push only); user's computer (mount) unreachable (scheduled task).

Target: research/experiments/cap-complex-homology-20261209/ (Round 62, K1899/K1900,
the foundational cap-complex kit; last touched by the audit-fix commit b4403fdd of
2026-12-08T20:25Z).

Steps
-----
1. Latest main re-fetched before starting this target (HEAD 0ddbbe05, this
   session's w33 fill); no cap-complex-homology re-exec existed.
2. Inputs fetched zero-transcription: 4 kit files + 5 published artifacts +
   4 dependency-chain library files = 13 files, all 13/13 git blob SHA-1 MATCH
   (see verify/staging-pins.txt). The chain (extension -> exchange -> h34
   gfext/herm/sat) was already staged and blob-verified for the w33 re-exec
   earlier this session; the same bytes are reused.
3. Two isolated staging trees; in each, cold:
     python3 run.py doily "GQ(2,4)" "W(3,3)" "H(3,4)"   ~9.7/9.4 s
     python3 run.py assemble
     python3 -m unittest test_capcomplex -v              ~2.6 s, 36/36 OK
   All exit 0; no stderr. `uv run --locked` replaced by plain python3
   (stdlib-only scripts; disclosed in verify/staging-pins.txt).
4. Comparisons:
   - run_boards.log: run1 == run2 byte-identical (589728ad...).
   - boards/*.json: 4/4 run1 == run2 == published byte-identical.
   - run_assemble.log: identical after staging-path token normalization
     (single "wrote <path>" line).
   - complexes.json: run1 == run2 == published byte-identical (253eb5cc...,
     == README pin).
   - unittest.log: identical except the final wall-clock line; 36/36 OK both
     runs. Count disclosure: README says 35 tests, current file has 36 (the
     K1899/K1900 audit fixes added one; README count stale).
5. Push: kit 19 files + research/log entry (all <10 KB; no chunked push needed).
   Pre-push duplicate check performed against latest main (see below).

Parallel-session note
---------------------
This session earlier published the w33-maxcap-homology-manifold re-exec (0545z,
42c259dc + fill 0ddbbe05) and, per the non-duplication protocol, did not publish
its own e14 re-exec (the parallel same-conversation post-reset instance published
0535z first; both re-executions agree completely).

Post-push fetch-back verification (filled after push)
----------------------------------------------------
Commit 5e4d2eab fetched back (21 files: 20 kit files + research/log entry) and
compared byte-exact against the local staged originals:

- 21/21 MATCH, no repair needed. All output pins verified on the repo bytes:
  run_boards.log 589728ad... (run1 == run2), complexes.json 253eb5cc... (run1 ==
  run2 == target README pin), boards 4/4 byte-exact, unittest logs as
  disclosed. README/MANIFEST/session-log/verify files and the log entry all
  byte-exact. All files <10 KB; the fetch-back gate confirms the small-file
  path landed complete.
