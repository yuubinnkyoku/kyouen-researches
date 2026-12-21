# Session log: cap-relation-algebra second-host re-exec (0620z, 2026-12-10)

Long-term lane, 28th session continuation (post-compaction). Host: fresh
sandbox (environment reset between turns; all inputs re-staged from the
GitHub main of yuubinnkyoku/kyouen-researches).

## Timeline (UTC)

- ~06:14Z  cap-complex-equivariant kit published (386854d3 + fetch-back fill
  d0834f3c, 16/16 byte-exact). Next candidate selected: cap-relation-algebra
  (round 59; algebra.py already blob-verified twice this session as a
  library dependency).
- ~06:14Z  run.py / test_algebra.py / published algebra.json fetched and
  staged; 6/6 input blob SHA-1 exact (python hashlib; no git binary).
  (A staging-path slip wrote the three files one level too high at first;
  moved into the kit dir and blob-verified AFTER the move — pins checked on
  the final paths.)
- ~06:15Z  run.py run 1: exit 0, 19.5s, 9 records.
- ~06:16Z  run.py run 2: exit 0, 19.3s. algebra.json run1 == run2 ==
  published BYTE-IDENTICAL (4f822d96...). run.log differs only in the
  H(3,4):5 wall-clock token (8.7s vs 8.5s).
- ~06:16Z  unittest first pass: 17 tests, 1 ERROR — FileNotFoundError for
  round-58 exchange.json (staging gap, not a code failure). exchange.json
  fetched and staged pin-verified (sha256 4a3527c3..., 533,156 bytes,
  byte-exact).
- ~06:17Z  unittest x2 with complete staging: 17/17 OK both (20.862s /
  20.614s; wall-clock line only difference).
- ~06:18Z  Kit assembled. algebra.json NOT duplicated (pin by reference,
  58,130 bytes; exchange-rigidity precedent).
- Post-push fetch-back verification: see end of this file.

## Notes

- No repo checkout exists on this host; all fetch/push via GitHub API.
- read_file 60KB truncation bug: no file shipped here exceeds 2.3 KB, and
  the 58 KB artifact is pinned by reference rather than pushed, so the
  chunk+hash gate is not needed for the push; fetch-back below is byte-exact.

## Post-push fetch-back (filled after push)

- Push commit: 7e36b791 (10 files: kit 9 + log entry), on top of d0834f3c.
- Fetch-back: all 10 files re-fetched from main and compared string-exact
  against the local staging copies -> 10/10 byte-exact MATCH (README 3099,
  session-log 1979, MANIFEST 696, staging-pins 1306, determinism-check 1627,
  run1 run.log 504 / unittest.log 2203, run2 same two, log entry 2091 chars).
- No repair needed on first push.
- This fill commit updates session-log.md and re-pins MANIFEST-sha256.txt.
