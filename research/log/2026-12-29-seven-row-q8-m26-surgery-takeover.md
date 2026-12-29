# 2026-12-29 seven-row q8 7x26 surgery takeover — single-owner declaration (publish-then-execute)

- Task: takeover of the (7,8) 7x26 SAT-direction lane declared in
  `research/log/2026-11-28-seven-row-q8-m26-class-split-declaration.md`
  (declaration-time HEAD 1615e0a6; that session declared a kissat minpos sweep
  but published no sweep results and no experiment kit — the lane has been
  dormant since 2026-11-28, so this takeover is RELEASED-on-death style).
- Method change: this session attacks 7x26 with **witness surgery** instead of
  a raw CNF sweep: the published 7x25 witness (48 stones, rows
  [7,7,7,6,7,7,7], kit seven-row-q8-m25-class-split-20261128) is placed onto
  the 7x26 board (both non-equivalent placements, dx=0 and dx=1; all 8
  reflection images are board-symmetric to these two) and repaired by exact
  integer-arithmetic stone-move search. Any hit is a row-deficient maximal
  safe witness on 7x26 -> M_{7,8} >= 27; every hit is dual-verified
  (sat.js verifyConfig + Python Fraction) before publication.
- Pre-declaration calibration (disclosed, ran before this commit; reproduced
  bit-exact twice either side of an execution-environment reset that wiped the
  local scratch — the reset is disclosed in the kit README):
  - m=25 witness census: safe, maximal, 20 blocking curves, rows
    [7,7,7,6,7,7,7] — matches the published kit;
  - +1 shift onto 7x26: safe, exactly one unblocked cell (0,3) — matches the
    published shift1_on_m26.json;
  - negative controls remove-(2,3) (safe, not maximal, unblocked superset of
    the published three cells) and add-(0,0) (UNSAFE, 8 stones on line y=0).
- Pre-declaration completed search (disclosed, reproduced bit-exact
  post-reset): **1-move (2-edit) surgery is a complete negative on both
  placements** — 166 filtered candidates each (safety filter 680 rejects,
  t-block filter 114 rejects, 1 target curve = the deficient row line, 20
  candidate cells), 0 hits.
- Planned execution after this commit: the COMPLETE 2-move (4-edit)
  sequentially-safe search on both placements (phase2c driver: every safe
  first move over all 134 empty cells, exact uncovered-set computation,
  exact per-target help-set intersection for the second move, verifyConfig
  as final decider), plus m=24 control-witness placement censuses as
  secondary seeds. Results (hit or honest negative) will be published in
  kit seven-row-q8-m26-surgery-20261229.
- Non-claims: no absence claim at 7x26 or any width — a surgery negative is
  an edit-distance-bounded statement only, NOT width absence. M_{7,8} range
  [26,651] unchanged unless a witness is found. Standard 11x11 empty board,
  two-stone roots, third move, S2, closure classes: UNKNOWN at all times;
  verdicts not consumed; WIN/LOSS adjudication is the chain owner's
  exclusive right.
- This declaration takes single ownership of the 7x26 (7,8) lane for this
  session; parallel executions of the same cells should defer.
- Declaration-time HEAD: c8d55d59106477d31b508a299e573b808a224edd is not the
  HEAD used; the actual HEAD at declaration push time is disclosed in the kit
  README (the push sequence re-fetches main immediately before each commit).
