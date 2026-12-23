# claim (2350z): 29004-closure cross-host xcheck — terminal WIN key
140131 reproduced node-exact on a second host, 62/62 checks PASS
(adoption unchanged, verdicts not consumed)

- Third-party fresh-cold reproduction of the 29004 battery closure
  (1750z-b stake, 2130z resume + closure, STOP_AT_WIN terminal
  38/61, closure commits d33225e8a2 / ae03a168f0 / 41548288af):
  **140131 WIN(1)** gate 4/4 node-exact **11,321,357** / third A/B
  pair-identical **13,440,605** (ttHits 7,088,873, ttOverwrites
  9,246,301, clean, quads 95,670, memoPower 22), legal 89
  byte-exact, k18cal START+END brackets both PASS (gate 2,794,769
  2x node-exact per bracket, third 3,206,199
  ttOverwrites=66,792 per bracket).
- 140131 is the priority-38 key and not dual-service, so this
  reproduction backs the first WIN witness for the class 29004
  alone. Resolves the "cross-host xcheck pending" item of the
  29004 closure README (1500z closure convention).
- Protocol: gate 4 fresh-cold @15M + third A/B @15M, sha-pinned
  engines (jsreplay 845856175d3c..., third_impl 08ea958ff59c...),
  published measure_one_29004.sh / k18cal_29004.sh command lines.
- Result: **62/62 checks PASS, 0 FAIL**; published-vs-fresh field
  diff wall_s-only; compare output 2-run byte-exact; 1
  killed-slice resume event (third B, 290s bash-call cap,
  skip-grep resume, zero data loss).
- Kit: research/experiments/n11-29004-closure-xcheck-2350z-20261222/
  (MANIFEST-sha256 self-pin true-empty hash; published raws included
  under input/published/ for self-contained re-run).
- Adoption stays with the chain owner (1750z-b/2130z); the closure
  row remains adoption-pending scratch; verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).
