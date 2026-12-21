# Session log: cap-complex-equivariant second-host re-exec (0615z, 2026-12-10)

Long-term lane, 28th session continuation (post-compaction). Host: fresh
sandbox (environment reset between turns; all inputs re-staged from the
GitHub main of yuubinnkyoku/kyouen-researches, nothing reused from a previous
host's local state).

## Timeline (UTC)

- ~06:06Z  Environment probe; file_system connector transient 503 recovered
  on retry. Latest main re-fetched: HEAD 13b2c182 (cap-exchange-rigidity +
  cap-layer-extension fetch-back fill, this session's earlier commits) with
  the parallel session's b820fa37 (K2033/K2034 doc audit) on top.
- ~06:07Z  Remaining round-62..68 second-host candidates enumerated:
  cap-complex-equivariant (round 63), cap-relation-algebra (round 59),
  h34-saturation / h34-equality-class. cap-complex-equivariant chosen first
  (largest unverified published artifact of the lane; full chain already
  blob-verified twice this session by sibling kits).
- ~06:08Z  Dependency chain mapped from source (capchar.py -> extension.py +
  algebra.py + capcomplex.py; extension -> exchange.py; algebra -> unitary.py;
  exchange -> gfext/herm/sat). 15 files fetched from main and staged in
  sibling layout; git blob SHA-1 verified 15/15 exact (python hashlib
  `blob <len>\0` computation; no git binary on this host).
- ~06:09Z  Published artifact preserved: output/characters.json
  sha256 6227f022... (README pin match).
- ~06:09Z  unittest run A: 25/25 OK (1.742s).
- ~06:10Z  run.py run 1: exit 0, 26.5s, artifact sha256 6227f022... printed.
- ~06:10Z  run.py run 2: exit 0, 26.6s, same artifact hash.
  characters.json run1 == run2 == published BYTE-IDENTICAL.
  run.log run1 == run2 raw byte-identical.
- ~06:10Z  verify_trace.py x2: exit 0 both, verify.log byte-identical.
- ~06:11Z  unittest run B: 25/25 OK (1.752s); only wall-clock token differs.
- ~06:12Z  Kit assembled (README, session-log, MANIFEST, verify/, output/
  run1+run2 with both characters.json copies).
- Post-push fetch-back verification: see end of this file.

## Notes

- No repo checkout exists on this host; all fetch/push via GitHub API.
- The 32,238-byte characters.json is shipped for both runs (64.5 KB total),
  following the cap-layer-extension precedent (24.5 KB x 2); the
  pin-by-reference precedent (cap-exchange-rigidity, 533 KB) was not needed.
- read_file 60KB truncation bug not in play (largest file 32,238 bytes);
  chunk+hash gate unnecessary here but fetch-back below is byte-exact anyway.

## Post-push fetch-back (filled after push)

- Push commit: 386854d3 (14 files: kit 13 + log entry), on top of 13b2c182.
- Fetch-back: all 14 files re-fetched from main via GitHub API and compared
  string-exact against the local staging copies -> 14/14 byte-exact MATCH
  (README 3453, session-log 2569, MANIFEST 1062, staging-pins 1651,
  determinism-check 1586, run1 run.log 531 / verify.log 480 / unittest.log
  2882 / characters.json 32238, run2 same four, log entry 2502 chars).
- No repair needed on first push (unlike the cap-exchange-rigidity run.log
  transcription typo caught earlier this session; log bodies here were
  copied from the run outputs, not retyped).
- This fill commit updates session-log.md and re-pins MANIFEST-sha256.txt
  (session-log hash changes with this section; every other pin unchanged).
