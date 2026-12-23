# claim (1243z): 8910-closure cross-host xcheck — terminal WIN key
198915 reproduced node-exact on a second host, 56/56 checks PASS
(adoption unchanged, verdicts not consumed)

- Third-party fresh-cold reproduction of the 8910 battery closure
  (1219z, STOP_AT_WIN terminal 2/62, commits 5e3bc645d6 /
  9dae3cf25d / b9cf192032): **198915 WIN(1)** gate 4/4 node-exact
  **6,498,284** / third A/B pair-identical **7,590,846**
  (ttHits 4,010,319, ttOverwrites 3,397,058, clean, quads 95,670,
  memoPower 22), legal 98 field-exact (wall_s excluded, disclosed),
  k18cal START+END brackets both PASS (gate 2,794,769 2x node-exact
  per bracket, third 3,206,199 ttOverwrites=66,792 per bracket).
- Dual-service 5947+8910: this reproduction backs both roles of the
  1219z closure row (first WIN witness for 8910, first WIN witness
  for 5947). Resolves the "cross-host xcheck pending" item of the
  1219z closure README (1500z closure convention).
- Protocol: gate 4 fresh-cold @15M + third A/B @15M, sha-pinned
  engines (jsreplay 845856175d3c…, third_impl 08ea958ff59c…),
  published measure_one_8910.sh / k18cal_8910.sh command lines.
- Result: **56/56 checks PASS, 0 FAIL**; published-vs-fresh field
  diff wall_s-only; compare output 2-run byte-exact; no killed-slice
  events (all runs completed inside their bash-call windows).
- Kit: research/experiments/n11-8910-closure-xcheck-1243z-20261223/
  (MANIFEST-sha256 self-pin true-empty hash; published raws included
  under input/published/ for self-contained re-run).
- Adoption stays with the chain owner (1219z); the closure row
  remains adoption-pending scratch; verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).
