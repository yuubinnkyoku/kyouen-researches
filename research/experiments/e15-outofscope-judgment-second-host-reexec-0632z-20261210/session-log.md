# Session log: e15 out-of-scope judgment second-host re-exec (0632z, 2026-12-10)

Long-term lane, 28th session continuation (post-compaction). Host: fresh
sandbox, node v22.23.5, zero local state reused (environment reset between
turns; everything re-staged from the GitHub main).

## Timeline (UTC)

- ~06:25Z  cap-complex chain second-host verification completed (4 kits
  this continuation: equivariant 386854d3, relation-algebra 7e36b791,
  h34-saturation e94da35c, h34-equality-class 1a13f009). Next candidate:
  the s11 lane's e15 kit, published 06:18Z by a parallel session
  (01e159c0 + 954b8393).
- ~06:26Z  Kit staged (scripts 7 + data 2 + published run logs 2 +
  MANIFEST): 10/10 sha256 MATCH. Inputs staged from the e3/e10/e12 kits.
- ~06:27Z  Input verification: 7/9 against the e15 MANIFEST's input lines;
  the two failures (e3_search-3.log, e3_search-4.log) traced to MALFORMED
  MANIFEST lines (68-char and 65-char "hashes"), not to the files: against
  the canonical e13-kit MANIFEST pins the staged inputs match 9/9. Erratum
  recorded (see verify/input-pins.txt). A second erratum: README "34,216 B"
  vs actual 34,242 B.
- ~06:30Z  Provenance: make_e15.py re-verified the e11/e13 pins, asserted
  the line-382 splice boundary, regenerated
  e15_outofscope_judgment.js == published (cmp byte-identical,
  sha256 7275e961...).
- ~06:31Z  Run 1: exit 0, 65.0s. Run 2: exit 0, 63.4s.
  e15.log run1 == run2 == published run1 == published run2 BYTE-IDENTICAL
  (9a014fd6..., 34,242 bytes). E15_TOTAL_BAD=0 x2; S1 57/57; S2 wave-1
  13 branches (7560 classes, exact neither 68); S3 bound 20432 -> 18060.
- ~06:33Z  Kit assembled (both runs' 34 KB logs shipped).
- Post-push fetch-back verification: see end of this file.

## Notes

- No repo checkout exists on this host; all fetch/push via GitHub API.
- The verification path computes sha256 programmatically throughout; the
  malformed-MANIFEST finding was itself caught by refusing hand-copied
  hashes (a first pass with hand-copied pins produced two false
  mismatches, which prompted the programmatic re-check against the
  canonical e13 MANIFEST).
- read_file 60KB truncation bug not in play (largest file 34,242 bytes).

## Post-push fetch-back (filled after push)

- Push commit 746b7551 (2026-12-10T06:33:39Z, 8 files: 7 kit files + the
  research/log/ entry). Latest main taken immediately before the push;
  the parallel session's commit f2a320de (06:32:54Z, K2039 K-item for the
  published wave-1 kit) landed 45 s earlier under a distinct log filename,
  no collision.
- Fetch-back verification (this session, immediately after push): all 8
  pushed files re-fetched from main and compared byte-exact against the
  staging copies: 8/8 MATCH (README 3311, session-log 2257, MANIFEST 512,
  input-pins 4059, determinism-check 1728, run1/e15.log 34242,
  run2/e15.log 34242, log entry 1880 bytes).
- This fill commit updates session-log.md only; the MANIFEST pin for
  session-log.md is re-pinned accordingly (all other pins unchanged,
  e15.log stays 9a014fd6...).
