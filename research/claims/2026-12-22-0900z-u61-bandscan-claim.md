# claim (0900z): next-bracket r6 u61/u62 band scan extraction - u60 band exhaustion follow-up

- The published u60 band scan (0040z kit, 109 classes, viable_rank 1-109)
  is now fully claimed: all 109 class indices verified present in the
  published claims listing this session; the band tail 31157 (rank 109)
  was closed by the 0750z session (STOP_AT_WIN 8/60, WIN child 907132)
  and cross-host node-exact verified (0900z xcheck kit). The 0750z
  resume note's "rank 110+" refers to no row of the u60 per-class
  summary (it ends at rank 109); rank 110+ first exists in the u61 band.
- This session stakes the planning claim: extend the published r6
  extraction pipeline (extract_next_bracket_r6.py, byte-identical copy,
  sha256 0562c4e1...) to --max-unknown 61 (the u61 band), and publish a
  pre-extracted u62 band scan so the next band can be consumed without
  re-staging the 16 MB graph.
- Protocol (same as the 0040z u58 kit): graph REBUILT locally with the
  published resumable_build_graph.py + build_dependency_graph.py from
  the pinned planning sources; rebuilt summary matches the published
  dependency-summary.json byte-exact (sha b3a522dc..., counts, hashes,
  parameters, root rows, graph_bytes_gzip 16,001,318); 10 pinned inputs
  sha-verified (CRLF restored on the two CSV pins before hashing);
  end-to-end gate by reproducing the published u60 band-scan outputs
  byte-exact BEFORE extracting u61; determinism double-run
  byte-identical for both bands.
- Non-blocking observation recorded: the r6 head-annex kit MANIFEST pins
  resumable_build_graph.py at 9b97ad75... (stale); the served file is
  9e33f6b1... (matching the r5 kit pin) and reproduces the published
  summary byte-exact.
- Read-only planning computation. Verdicts NOT consumed. Every
  statement a PROJECTION conditional on the chain owner adopting the
  listed r6 sources (adoption-pending). Battery measurements
  (12-19..12-22) are NOT r6 sources, so bracket classes keep their
  published r6 unknown counts.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: CLOSED
- result: achieved in full and published as
  research/experiments/n11-next-bracket-r6-u61-bandscan-0900z-20261222/.
  (a) u61 band: 138 bracket classes (u60 109 carried + 29 new at
  exactly 61: 8825 and 13547 at groups_served 4 = viable_rank 110-111,
  then 27 classes at groups_served 3, ranks 112-138), 7,855 distinct
  keys (8,048 pairs), 193 dual-service keys (84 pairs touch a new
  class: 8 both-new, 76 cross-band with already-claimed carried
  classes), 11/11 audits PASS.
  (b) u62 band pre-extraction: 211 classes (73 new at exactly 62, all
  groups_served 3), 12,082 distinct keys (12,574 pairs), 492
  dual-service, 11/11 audits PASS.
  (c) Next unclaimed fail-closed queue item: viable_rank 110 =
  8825@61 (groups_served 4); all 29 new classes verified unclaimed
  against the published claims listing.
  (d) u60 end-to-end reproduction retained in output/u60-repro/
  (byte-exact vs the published 0040z band-scan-u60).
  Log: research/log/2026-12-22-u61-bandscan-0900z.md.
