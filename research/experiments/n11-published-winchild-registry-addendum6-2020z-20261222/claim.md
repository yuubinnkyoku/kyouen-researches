# claim (2020z): registry addendum-6 — 29828 closure + 29004/34138 in-flight raws (31 rows, post-state 2,113 / 2,063 / 98 WIN)

- Session context: 2020z long-lane session. Self-label 2020z. Same
  session as the 32892/34138 stake-kit xchecks (commit 04b089fd27,
  both all PASS).
- Baseline: addendum-5 post-state 2,082 pair-unique / 2,032 kids /
  97 WIN, reconstructed in-session from the published chain (0900z
  baseline 1,927 + addendum-1450z 66 + addendum2 57 + addendum3-1650z
  8 + addendum3-1720z 2 + addendum4 10 + addendum5 18 + 16246
  costchild 4) — 4/4 numbers reproduced before building the delta.
- Delta 31 rows: 29828 closure 3 (WIN 889273 dual-service 29828+34796,
  LOSS 886604/889588, from the published closure CSV blob-SHA
  d0ca7118…) + 29004 in-flight raws-derived 21 (done markers at the
  20:0xZ snapshot minus the 4 in addendum-5; all LOSS(2) two-impl
  @15M; 1450z raws-read convention, all hard-gated in the builder) +
  34138 in-flight raws-derived 7 (all done markers at the snapshot;
  all LOSS(2) two-impl @15M). 0 dup pairs in delta, 0 overlap with
  addendum-5 rows (machine-checked). 32892 has 0 done markers at the
  snapshot (disclosed, no rows).
- Post-state: 2,113 pair-unique / 2,063 unique kids / 98 WIN (all
  adoption-pending scratch) / 105 kit names (102 with a published
  verdict CSV). New kids 31. 0 verdict conflicts across the full
  chain.
- Input copies are byte-exact (git blob-SHA verified against the
  published trees; the two CSVs are CRLF in the repo and were
  restored byte-exact, the 84 raw files are LF byte-exact).
- Builder: scripts/build_addendum6.py, stage-1 self-contained, 2-run
  byte-exact determinism (output sha256 9a245280… identical across
  runs), all assertions hard gates.
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's alone. 11x11 empty board UNKNOWN (unchanged).
