session-log: cap-exchange-rigidity second-host re-exec (0555z, 2026-12-10)
=========================================================================

Purpose
-------
Second-host re-execution of research/experiments/cap-exchange-rigidity-20261209
(exchange rigidity of maximal caps in W(3,q), q=2..5) to confirm determinism and
publication integrity of the repo's published exchange.json, continuing the
cap-complex verification chain (rounds 62-68).

Host and inputs
---------------
- Fresh sandbox host, Python 3.12.14, no numpy (exchange.py avoids gfext.build
  by rebuilding boards from gfext's field tables; plain python3 replaces
  `uv run --locked`). No repo checkout; GitHub API only.
- Input pinning: 7/7 blob SHA-1 gate PASS (see verify/staging-pins.txt):
  README 3470a367, exchange.py 6bdf149b, run.py 1ae039bb, test_exchange.py
  b8e55d7e, published exchange.json 978bba0a, dependency chain h34 gfext 91d2df0e
  / herm 5b1e844d / sat b3ee1cfe staged as sibling library per exchange.py's
  EXP = dirname(HERE) layout.

Runs
----
- run1: full pipeline, ~21 s. exchange.json sha256
  4a3527c349d5fa4aafbc4c58a6f408df22195d0640a498fb2c8ed4c15ce9b81f (533,156 B).
  unittest 18/18 OK (0.187s).
- run2: full pipeline in a fresh output directory, ~21 s. exchange.json sha256
  identical to run1. unittest 18/18 OK (0.184s).
- Comparison: exchange.json run1 == run2 == published blob (3-way byte match).
  run.log data lines identical; only the trailing "wrote <path>" line differs
  (output directory name). Details in verify/determinism-check.txt.

Publication
-----------
- Kit published to repo main with run logs (both runs), README,
  verify/staging-pins.txt, verify/determinism-check.txt, MANIFEST-sha256.txt
  (as-pushed sha256 of every file, MANIFEST itself excluded), and a research/log
  entry. Neither run's exchange.json is shipped: both are byte-identical to the
  already-published target-kit artifact (blob 978bba0a), so the kit pins them by
  sha256 (see determinism-check.txt) instead of duplicating 533 KB x2. The
  published bytes at the target kit ARE the artifact these runs reproduced.
Post-push fetch-back verification (filled after push)
----------------------------------------------------
Commits: bff9542a (kit docs+logs part 1), 7889aeb6 (run1/run.log typo repair:
the part-1 push had a transcription typo in the W(3,4) k=5 layer token,
'd1:27272/1' instead of 'd1:272/1'; repaired from the staged original, sha256
a32d1ef6...), 63493ec3 (amendment: exchange.json pinned by reference instead
of duplicating 533 KB; docs repinned).
Fetch-back: 9/9 kit files + 1 research/log entry fetched back from main and
compared against the staged originals: all lengths and spot markers MATCH,
including the repaired run.log (1,286 B, correct 'd1:272/1' token present,
'27272' absent). The research/log entry matches char-for-char (1,967 chars;
its byte length 2,793 B reflects UTF-8 multibyte Japanese text).
No repair needed beyond 7889aeb6.

Standing disclosures
--------------------
- 11x11 empty board: UNKNOWN. No verdict consumed; WIN/LOSS adjudication is
  chain-owner only. This kit changes no verdict.
- check.py / build.py not run (no repo checkout); standard for this lane.
- User's computer (mount) unreachable this session; GitHub API only.

Resume pointer
-------------
Next: same treatment for cap-layer-extension (extension.json 24,533 B, already
re-run 2x on this host with byte match), then h34-saturation / cap-relation-
algebra / cap-complex-equivariant if lane time permits.
