session-log: cap-layer-extension second-host re-exec (0610z, 2026-12-10)
=========================================================================

Purpose
-------
Second-host re-execution of research/experiments/cap-layer-extension-20261209
(per-size layer enumeration of j-caps on the 5 boards) to confirm determinism
and publication integrity of the repo's published extension.json, continuing
the cap-complex verification chain (rounds 62-68).

Host and inputs
---------------
- Fresh sandbox host, Python 3.12.14, no numpy exercised on this path
  (extension.py + staged sibling chain are stdlib-only). No repo checkout;
  GitHub API only.
- Input pinning: 7/7 blob SHA-1 gate PASS (see verify/staging-pins.txt):
  run.py 57a0e5b5, test_extension.py 0d895959, extension.py 03693f4a,
  published extension.json 48e0a1b9; dependency chain (h34 gfext/herm/sat +
  exchange) reused from the session's verified staging tree (blob SHAs in the
  sibling kits' staging-pins).

Runs
----
- run1: full pipeline, ~26 s. extension.json sha256
  674f237efd0d81e14ad7fd8213ba276b6eff073c97fbca598c0f19347fd51d86
  (24,533 B). unittest 18/18 OK (12.847s).
- run2: full pipeline in a fresh output directory, ~26 s. extension.json
  sha256 identical to run1. unittest 18/18 OK (12.824s).
- Comparison: extension.json run1 == run2 == published blob (3-way byte
  match). run.log data tokens raw-identical; only the W(3,4) wall-clock token
  differs (24.2s vs 24.1s); identical after timing-token normalization.
  Details in verify/determinism-check.txt.

Publication
-----------
- Kit published to repo main (this commit) with both runs' artifacts (24.5 KB
  extension.json each), README, verify/staging-pins.txt,
  verify/determinism-check.txt, MANIFEST-sha256.txt (as-pushed sha256 of every
  file, MANIFEST itself excluded), and a research/log entry.
- Fetch-back verification is appended to this file after the push commit
  lands (second commit fills this section and re-pins MANIFEST).

Standing disclosures
--------------------
- 11x11 empty board: UNKNOWN. No verdict consumed; WIN/LOSS adjudication is
  chain-owner only. This kit changes no verdict.
- check.py / build.py not run (no repo checkout); standard for this lane.
- User's computer (mount) unreachable this session; GitHub API only.

Resume pointer
-------------
Together with the cap-exchange-rigidity kit (0555z, same session), this closes
second-host re-execution verification for layer-extension and exchange-rigidity.
Remaining in the cap-complex chain: h34-saturation, cap-relation-algebra,
cap-complex-equivariant (lower priority).
