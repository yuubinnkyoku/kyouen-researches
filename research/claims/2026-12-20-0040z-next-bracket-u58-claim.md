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
- status: OPEN
