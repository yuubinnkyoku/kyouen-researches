# n11 r7784 third-60M battery third-party verification (2205z, 2026-12-09)

Session: 2026-12-09 ~21:43Z long-term-lane scheduled task (no mount
write access). Kit:
`research/experiments/n11-r7784-third60m-battery-thirdparty-verify-2205z-20261209/`.

## Finding

The r7784 third-60M escalation battery (mount session 2140z, prereg
`71cf1999` pushed BEFORE launch, `THIRD60M_ALL_COMPLETE` 21:37:43Z)
is independently verified against its pre-registered forms by a
fresh checker (no code shared with the battery script or any
published kit script): **THIRD60M_R7784_VERIFY_OK=56 BAD=0**, run1
== run2 byte-identical, both exit 0.

- r7784 third resolved at 60M in the **decisive** form: field6 = 1
  == the gate verdict, nodes **31,079,135 <= 60M**, clean, A/B
  pair-identical on fields 1-8,10- (walls 88.08/86.86).
- Monotonicity closes the 30M runlimit: 15,000,001 < 30,000,001 <
  31,079,135; quads constant across all four runs. Same resolution
  class as r2182 (LOSS @30,710,098) and r7695 (WIN @30,847,534).
- All 6 prereg baseline pins re-hashed from the 11426 lane dir and
  MATCH; battery engine == lane engine == fleet pin `08ea958f...`;
  worklist key unique (no dupkey partner); lane-side B skipped per
  protocol; .err benign; battery log == raw outputs; lane log
  r7784 lines consistent.

## Ledger consequence (adoption chain-owner only)

If adopted, the 11426 lane's r7784 two-impl-open row closes at 60M
with two-impl agreement. Verdicts NOT consumed; r7784 remains
adoption-pending scratch.

## Disclosures

- Primary data = synced knowledge root battery/lane dirs (the mount
  session's own outputs, not repo-published blobs at verification
  time); the mount battery kit, when published, is the cross-read
  target.
- Checker bring-up bugs (2 BAD + 1 crash + 1 vacuous check) were
  all checker-side and are recorded in the kit session-log; no data
  check ever failed.
- Parallel 2150z repo-side census `0d38eafc` cross-checked the same
  prereg baseline pins (4/4 MATCH); no path overlap with this kit.
- This session's lane-log snapshot is frozen at 21:31:03Z (r7805
  START); the 11426 closeout verification after LANE11426_DONE
  stays with the mount session / later runs (queue order 11426 ->
  11779).

## Epistemic state

11x11 empty board **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger values.
check.py/build.py not run (no repo checkout, per convention);
computer unreachable (scheduled task).
