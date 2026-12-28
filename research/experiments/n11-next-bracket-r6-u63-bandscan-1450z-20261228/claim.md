claim (1450z, 2026-12-28): next-bracket r6 u63 band scan pre-extraction - u62 band exhaustion follow-up (long-term lane).

- Queue snapshot at fetch (main tip 9a4d5386, 2026-12-28 14:50:37Z): every
  u62-band class (viable_rank 1-211) is closed, citation-closable-skipped
  (193/195/199/202/203 with published WIN-child evidence), or actively
  owned by a long-term-lane battery with a publish inside the 120-minute
  takeover bar (26781 54/62 @14:50:37Z, 29762 17/62 @14:30:23Z, 33069
  41/62 @14:20:52Z, 34070 20/62 @14:01:21Z, 34848 12/62 @14:44:40Z, 34849
  24/62 @14:21:01Z). No takeover was attempted this session (all owners
  alive inside the bar).
- This session stakes the planning claim: extend the published r6 extraction
  pipeline (extract_next_bracket_r6.py, byte-identical copy, sha256
  0562c4e14dbb53d7f3aac9a93071a07d6b3d2c48ebe17bf656d0acdb42cb97a4) to
  --max-unknown 63, and publish the u63 band scan so the next band can be
  consumed without re-staging the 16 MB graph (same protocol as the 0900z
  u61/u62 pre-extraction).
- Protocol: graph REBUILT locally with the published resumable_build_graph.py
  (served sha256 9e33f6b1..., r5-kit pin; head-annex MANIFEST pin 9b97ad75...
  stale as already recorded by the 0900z kit) + build_dependency_graph.py
  from the pinned planning sources; single ~200 s foreground slice, 20
  roots, checkpoint 48 MB; rebuilt summary matches the published
  dependency-summary.json byte-exact (sha b3a522dc...), graph file exactly
  16,001,318 bytes; 10 extract A0 pins + 5 graph source_hashes sha-verified
  byte-exact after CRLF restoration of the two normalized CSV pins.
- End-to-end gate: the same staged stack reproduced the published 0900z
  band-scan-u62 outputs byte-exact (4/4 files) BEFORE extracting u63;
  copies in output/u62-repro/. The u63 extraction was run twice, all 4
  outputs byte-identical both times.
- Result (all PROJECTIONS, adoption-pending): u63 band = 281 bracket
  classes (211 carried + 70 new at exactly 63, all groups_served 3,
  viable_rank 212-281), 16,029 distinct keys, 16,984 class-key pairs,
  955 dual-service keys, 463 dual pairs involving a new class (118 new-new,
  345 new-carried), 3,947 keys serve only new classes, new-class key legal
  mean 108.0 min 76 max 115. Next unclaimed fail-closed queue item:
  viable_rank 212 = 6526@63 (gs 3). The 70 new classes first appear in this
  kit (u56-u62 worklists end at rank 211); no prior claim exists.
- Registry WIN-key spot check: none of the 6 published win-kid-evidence WIN
  keys serves any of the 70 new classes (no citation-closable candidate
  from the baseline registry). Post-addendum-8 battery WIN children were
  not cross-referenced this session - flagged as the follow-up consume-the-
  registry step for the u63 band.
- Read-only planning computation. No verdict is asserted or consumed. Every
  statement a PROJECTION conditional on the chain owner adopting the
  listed r6 sources (adoption-pending). Battery measurements are NOT r6
  sources, so bracket classes keep their published r6 unknown counts.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: CLOSED
- result: achieved in full and published as
  research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-20261228/.
  Log: research/log/2026-12-28-u63-bandscan-1450z.md.
