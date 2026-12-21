# 2026-11-28 n11 twenty-second ladder-top k02 WIN pillars declaration

Single-owner declaration (publish-then-execute) for the two
remaining pillars of the twenty-second ladder-top k02 WIN row
(`1152921504624705536:68719476736`, class 34269, s5 index 809575,
legal 90, resolved WIN(1) at nodes 9,765,071 @15M in the
twenty-second escalation, kit `5191706f`, completion log
`research/log/2026-11-28-n11-twentysecond-ladder-top-escalation.md`,
single-implementation jsreplay replica `84585617` cold pair
node-identical).  Declaration published at main HEAD (recorded in
the kit's gate-rows.json `declaration` field) after the
pre-declaration scratch (gate build + anchors, disclosed below);
the declared targets (k02 gate pair, tamper battery, third_impl
corroboration) run only after this declaration is on main.  This
lane is the declared owner of this Part.

## Pre-registered plan and expectations

- C++ second-implementation scrutiny gate (source
  `kyouen_dfpn_root.cpp` sha256 `9193f5b6...` 189,384 B at commit
  154f3b7a + headers `kyouen_residual_micro.hpp` `5976935d...` /
  `n11_s5_quarantine.hpp` `2e36d694...`, built with zig 0.13.0
  `c++ -std=c++20 -O2`, tarball pin `d45312e6...`, all sha-verified
  on this host): **expected gate row
  `90,15000000,1,9765071`** @15M cap, fresh cold pair (two
  independent processes), acceptance p1 == p2 == expected,
  FAIL-closed.  Runner: the published twenty-first k02 kit's
  `gate_runner.sh` byte-identical apart from the identifying
  comment block (kit `51dbc130`).
- Anchors (pre-declaration scratch, disclosed): at2m
  `98,2000000,0,2000000`, aj001 `84,30000000,2,5156075`, af039
  `89,30000000,2,19234232` - all three GATE-PASS on this host
  BEFORE this declaration, node-exact vs the published twenty-first
  k02 cppgate kit raws (cross-host determinism; wall_s host-differs
  3/10/39 vs published 4/10/40).
- Tamper battery (after the target PASS): 4 external fail-closed
  tests against copies (T1 gate-rows.json expected tamper -> G2;
  T2 raw output node tamper -> G2 pair/expected mismatch; T3 input
  pin tamper -> G0; T4 status-log GATE-PASS line removal -> G1);
  each must fail make_summary; clean control must re-PASS
  byte-identical; all tampered copies restored (in-script asserts).
- third-implementation corroboration: third_impl `08ea958f`
  (`--row=k02 --legal=90 --lo=1152921504624705536
  --hi=68719476736 --cap=400000000 --wallcap=260`-equivalent), two
  independent runs; acceptance: both result WIN(1), x2 identical
  (result + expansions + nodes + ttOverwrites; wall_s
  host-differs), CORROBORATION-PASS.
- Outputs: cppgate kit (`input/`, `scripts/`, `output/` incl. raw
  pairs + gate-status.log + cppgate-summary.json schema
  `n11-twentysecond-ladder-top-k02-cppgate-summary-v1`) + thirdimpl
  kit (`output/ti/k02.p1.txt`, `k02.p2.txt` + pillars-summary.json
  schema `n11-twentysecond-ladder-top-k02-pillars-summary-v1` +
  MANIFEST), published with fetch-back, then a completion log.
- Owner-union precheck (inherited from the twenty-second escalation
  declaration `795cc7fd`, recomputed locally from graph
  `54f9c364`): k02 [25815, 25867, 26064, 34269]; serving class
  34269 ladder rank 1 (unknown_now 9, closure ladder `6f185058`).
  Head basis `b6defe10...` (6,907 rows WIN 225 / LOSS 6,682; k02
  absent from head, verified by grep on this host).

## Claim status

Pillar bookkeeping only: NO verdict is claimed or consumed.  Even
with the C++ gate and third-implementation corroborations passing,
the k02 row is NOT adopted into the canonical head by this Part; a
separate adoption Part with its own declaration is required.  The
standard 11x11 empty board, all 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (including 34269) stay UNKNOWN.  Nodes, expansions
and wall_s are bookkeeping, never verdicts.
