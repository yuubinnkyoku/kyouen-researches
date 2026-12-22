# claim (1830z): winchildren cross-host xcheck CLOSED — 23763/28750 closure WIN children reproduced node-exact on a second host (adoption unchanged)

- Session context: 1830z long-lane session (same session as the 29004
  kit xcheck c6693617a6 and the 29828 battery stake + same-session
  STOP_AT_WIN closure a51fa0193 / 2ff855bc0 / 524446495).
- Scope: third-party fresh-cold reproduction of the three same-day
  closure WIN children — 753380 (23763 closure, dual-service
  23426+23763), 873840 (28750 closure, dual-service 28750+29231),
  873751 (28750 closure post-stop completion, dual-service
  28750+29046). Engines sha-pinned (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c...), protocol per the 1620z winchildren
  xcheck convention (gate 4 fresh-cold @15M + third A/B @15M,
  STOP_AT_WIN disabled).
- Result: **24/24 checks PASS, 0 FAIL** — all three WIN children
  reproduce node-exact on both implementations with full field-level
  match against the published closure raws (gate nodes 11,628,652 /
  5,852,387 / 12,109,804; third nodes 13,713,509 / 6,727,698 /
  14,368,816; ttHits and ttOverwrites also match on this host).
  Compare output deterministic (2-run byte-exact).
- **Adoption stays with the chain owners** (1750z for 23763, 1720z for
  28750). All three WIN rows remain adoption-pending scratch;
  verdicts NOT consumed. This xcheck strengthens the reproduction
  evidence only; it does not adjudicate.
- 11x11 empty board UNKNOWN (unchanged).
