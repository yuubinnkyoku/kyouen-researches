# claim (2130z): 3984-closure cross-host xcheck — terminal WIN key
145989 reproduced node-exact on a second host, 55/55 checks PASS
(adoption unchanged, verdicts not consumed)

- Third-party fresh-cold reproduction of the 3984 battery closure
  (2105z, STOP_AT_WIN terminal 1/62, commits d124b62afb /
  d4cdb368c1 / 32e71b866b): **145989 WIN(1)** gate 4/4 node-exact
  **4,251,242** / third A/B pair-identical **4,962,344**
  (ttHits 2,659,331, ttOverwrites 894,027, clean, quads 95,670,
  memoPower 22), legal 90 byte-exact, k18cal START+END brackets both
  PASS (gate 2,794,769 2x node-exact per bracket, third 3,206,199
  ttOverwrites=66,792 per bracket).
- Dual-service 3984+6439: this reproduction backs both roles of the
  2105z closure row (first WIN witness for 3984, second
  cross-battery WIN witness for 6439 after its own 223358).
  Resolves the "cross-host xcheck pending" item of the 2105z closure
  README (1500z closure convention).
- Protocol: gate 4 fresh-cold @15M + third A/B @15M, sha-pinned
  engines (jsreplay 845856175d3c…, third_impl 08ea958ff59c…),
  published measure_one_3984.sh / k18cal_3984.sh command lines.
- Result: **55/55 checks PASS, 0 FAIL**; published-vs-fresh field
  diff wall_s-only; compare output 2-run byte-exact; no killed-slice
  events (all runs completed inside their bash-call windows).
- Kit: research/experiments/n11-3984-closure-xcheck-2130z-20261222/
  (MANIFEST-sha256 self-pin true-empty hash; published raws included
  under input/published/ for self-contained re-run).
- Adoption stays with the chain owner (2105z); the closure row
  remains adoption-pending scratch; verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).
