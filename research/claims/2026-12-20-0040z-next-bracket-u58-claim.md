# claim (0040z): next-bracket r6 u58 worklist extraction - claim-before-heavy-planning

- The u57 band (published 0530z worklist kit, 50 bracket classes,
  2,787 keys) is now fully measured or in flight: 24 WIN-excluded
  projections (incl. 12249 00:11Z, 4763 00:35Z), 2 free-closure
  candidates (3392, 13248), in-flight batteries 13469 (0000z, ck3),
  33576 (0015z), 25487+26776 (0030z), and stalled claim-only
  11598/12549/13397/34217/22886/28604. The 1900z and 2030z sessions
  both flagged the --max-unknown>57 new bracket extraction as the
  required next step before any new class beyond the stalled set.
- This session stakes the planning claim: extend the published r6
  extraction pipeline (extract_next_bracket_r6.py, byte-identical
  copy, sha256 0562c4e1...) to --max-unknown 58 (the u58 band), and
  report band sizes at 59/60 as planning info.
- Protocol (same as the 0530z u57 kit): the 16 MB published
  dependency-graph.json.gz is not connector-fetchable, so the graph
  is REBUILT locally with the published resumable_build_graph.py +
  build_dependency_graph.py from the 5 pinned planning sources
  (opening-analysis b4a4c18e..., cached-second-reply-ranking
  38a196d6..., current-exact-s5.cache c469eff0...,
  central-reply-frontier e3ac27cc..., independent.py 954d3a10...);
  all 10 pinned inputs sha-verified byte-exact; end-to-end
  verification by reproducing the published u57 outputs byte-exact
  BEFORE extracting u58; determinism double-run byte-identical.
- Read-only planning computation. Verdicts NOT consumed. Every
  statement a PROJECTION conditional on the chain owner adopting the
  listed r6 sources (adoption-pending). Battery measurements in flight
  are NOT r6 sources, so bracket classes keep their published r6
  unknown counts.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: CLOSED
- result: achieved in full and published as
  research/experiments/n11-next-bracket-r6-u58-worklist-0040z-20261220/
  (commits 9d86cbe8/d50beae1/1be471b6/88d88709, 4-part push).
  (a) Graph rebuilt from the 5 pinned planning sources in a single
  52 s slice; rebuilt summary matches the published
  dependency-summary.json exactly (all counts, all 5 source_hashes,
  parameters, all 20 root rows, graph_bytes_gzip 16,001,318).
  (b) End-to-end gate: the staged stack reproduced the published u57
  outputs byte-exact (4/4 files) before extracting u58.
  (c) u58 worklist extracted: 66 bracket classes (u57 50 + 16 new at
  exactly 58, ranks 51-66, head 9274@58), 3,695 distinct keys
  (3,727 pairs), 32 dual-service keys (12 known + 20 new; 5 both-u58
  pairs, 15 cross-band; dual-hubs 6271/8316/13811 with 4 dual keys
  each), 923 genuinely new measurement targets (legal mean 97.5),
  11/11 audits PASS, triple-run byte-identical.
  (d) Band scans pre-extracted and published under the same frozen r6
  projection: u59 (94 classes, 28 new, 5,307 keys, 72 dual) and u60
  (109 classes, 15 new, 6,170 keys, 109 dual), each with its own
  11/11 audit log, so the u59 band can be consumed without
  re-staging the graph.
  Log: research/log/2026-12-20-n11-next-bracket-u58-0040z.md.
