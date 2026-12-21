# n11 r2770 kit second-host re-parse: REPARSE_OK=24 / BAD=0 (2-run byte-identical)

Session: 2026-12-09 ~06:05Z long-term-lane session (the same session
that reclaimed the 14170/8583 lanes, claim e4795f65). Target: the
r2770 indef-100M battery closure host kit (commit 302e4d70, published
05:24:23Z by the 04:53Z owner session; kit dir
`research/experiments/n11-r2770-indef100m-battery-closed-20261209/`).
This re-parse is a from-scratch, second-host re-derivation of every
kit claim from primary on-disk raws. The kit's bundled
verify_r2770_closed.py is NOT used (neither executed nor imported);
the bundled Python verifier was already executed 12/12 by a third
session (commit 5b5cb66f, 05:38:27Z) - this re-parse is the
independent second-host pass, with bash/sha256sum available this
session (the owner session suffered the platform bash failure).

## Result

- **REPARSE_OK=24, REPARSE_BAD=0** (R1-R24), two runs
  byte-identical (`output/reparse-output{,-run2}.txt`, same sha in
  MANIFEST).
- All kit-README numeric claims re-derived identically from primary
  raws (R24): gate 4/4 node-exact LOSS(2) @32,144,573 @100M walls
  141/147/153/152; third A/B node-identical LOSS(2) @38,214,942
  (second 20,023,155, clean, quads=95670, ttOverwrites=34,020,638,
  memoPower=22, wallS 252.36/259.92 excluded); k18cal gate pair
  @2,794,769 + third @3,206,199 (tt 66,792, cross-battery k18
  identity); r2770.done / r2770.third.done markers exact;
  single-generation log sequence 05:02:03-05:21:23.
- Binary pins recomputed directly with sha256sum this session
  (R15): host_bin 36542394eb3f7ab0, third_impl 08ea958ff59c3234
  (the owner session inherited these from c2afcfe4 + the START log
  line; this re-parse recomputes them from the mount bytes).
- Input pins recomputed (R14): r2770.input.csv c24a62066627f644,
  k18.input.csv 40a6aa78aa4eb769; battery copy byte-identical to
  the 14171 lane copy (R16, 59B).
- Worklist row 2770 (R17/R18): key 1152921504606847008, hi
  70368744177682, legal 97, serving_class 14171; worklist fleet pin
  202992f5434aeeaa.
- Lane escalation history (R19): gate 30M 4/4 INDET @cap +
  third runlimit @30,000,001 = full-INDET @30M, escalation to 100M
  justified; battery script params match the worklist row and
  mount (R20).
- Prereg (R21/R22): a2e3c48c (04:33:24Z) precedes launch 05:02:03;
  the prereg condition "after r2809 completes" was met 05:00:59;
  the prereg made no prediction (WIN/LOSS/INDET all live) and the
  LOSS(2) outcome is consistent with that stance (sibling rows
  r2795/r2802 = WIN(1) were explicitly declared non-evidence).
- Kit MANIFEST pins (R23 + API fetch): all 4 kit files fetched from
  main and sha256-matched their MANIFEST pins (README.md,
  verify_r2770_closed.py, both verify-output files; the two outputs
  share one sha = owner 2-run byte-identical).

## Observations (non-verdict, disclosed)

- **Deadline observation (benign)**: the prereg launch plan cited
  deadline epoch 1796794860 (05:41Z), but the actual START log line
  records deadline=1796799360 (06:56Z) - the launching session
  extended the deadline ~1h15m. ALL_COMPLETE 05:21:23 precedes both,
  so no pass was affected; DEADLINE_STOP never fired. Cosmetic,
  disclosed for the record.
- **Checker honest disclosure**: the first run had 3 FAILs, all
  checker-side bugs (R3 log-slice offset 8 vs 9; R4 included
  wall_s in a node-exact comparison where the protocol excludes it;
  R21 string date comparison across formats + a missing format
  argument). Fixed before any publication; kit side had zero
  defects. This is the same failure mode as prior re-parse kits
  (246th/248th/249th): initial FAILs were checker-side.

## Method

reparse_r2770.py: independent parser (structure and check
organization differ from the kit verifier; adds R13-R24 checks:
two-impl agreement, decisiveness arithmetic, binary pin
recomputation, script parameter match, prereg timing, kit MANIFEST
cross-consistency). Reads only primary raws: battery mount
`_n11-r2770-indef100m-battery-20261209/`, 14171 lane mount
`_n11-218th-class14171-lane/`, pinned worklist. API-fetched repo
facts (prereg/kit/pyverify commit dates, kit MANIFEST pins) are
embedded as labeled constants. Run twice, byte-identical.

## Epistemic status

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
moves {100,108}, S2, and every closure class (incl. 14171) remain
UNKNOWN at all times. Verdicts are NOT consumed; r2770 remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner only. Nodes/wall_s are df-pn bookkeeping, not game
outcomes or distances. Kit ordinal deliberately not assigned
(249th collision pending chain-owner arbitration, per the owner
kit's own convention).

(check.py/build.py not run; no repo checkout; computer unreachable.)
