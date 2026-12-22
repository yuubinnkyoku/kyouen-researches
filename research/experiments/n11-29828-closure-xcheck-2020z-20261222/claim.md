# claim (2020z): 29828-closure cross-host xcheck CLOSED â closure keys 886604/889273/889588 reproduced node-exact on a second host (adoption unchanged)

- Session context: 2020z long-lane session (same session as the
  32892/34138 kit xchecks 04b089fd27 and the registry addendum-6
  publication c29bb89ec8 / dde930c3d5 / 30537f7ee7 / ef375df96d).
- Scope: third-party fresh-cold reproduction of the three 29828
  battery closure keys â 886604 LOSS(2), 889273 WIN(1) (dual-service
  29828+34796), 889588 LOSS(2) (post-stop in-flight completion).
  Engines sha-pinned (jsreplay 845856175d3c..., third_impl
  08ea958ff59c...), protocol per the 1830z winchildren xcheck
  convention (gate 4 fresh-cold @15M + third A/B @15M, STOP_AT_WIN
  disabled), measurement script = published measure_one_29828.sh.
- Result: **67/67 checks PASS, 0 FAIL** â all three keys reproduce
  node-exact on both implementations (gate nodes 2,916,921 /
  5,755,517 / 3,794,437; third nodes 3,330,528 / 6,789,250 /
  4,368,389) with a wall_s-only published-vs-fresh field diff
  (ttOverwrites / quads / memoPower all match). Compare output
  deterministic (2-run byte-exact). 889273 is the second independent
  host reproduction of a WIN child in this lane.
- **Adoption stays with the chain owner** (1830z for 29828). All
  closure rows remain adoption-pending scratch; verdicts NOT
  consumed. This xcheck strengthens the reproduction evidence only;
  it does not adjudicate.
- 11x11 empty board UNKNOWN (unchanged).
