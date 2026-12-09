# n11 r5950 indef-100M battery CLOSED kit (2026-12-09)

Two-impl closure of worklist row **r5950** (key
1152939096792891424:68719476738, legal 109, serving class 14170,
worklist probe_order 477369) -- the 14170 lane's only full-INDET row,
resolved decisively at 100M:

- in-lane history: gate 15M 4/4 INDET -> 30M 4/4 INDET
  (`0 30000000 30000000 indef`); third A runlimit:cap at 15M
  (@7,411,646 nodes) and 30M (@14,638,695 nodes)
- battery gate: **LOSS(2) @36,145,025 @100M**, 4/4 pp node-exact
  (re-derived from kit raws by this kit's V5)
- battery third: **LOSS(2) @42,860,613 @100M**, A/B pair
  node-identical on fields 1-8,10- (walls excluded), status clean,
  row label r5950x100m
- third/gate node ratio 1.186 (family-consistent: r5796 1.193,
  r5931 1.197, r5952 1.213, r1016 1.19, r2774 1.179)

The prereg (`818ab425`, pushed 2026-12-09T09:16:46Z, BEFORE launch)
expected "gate decisive at 100M, then third A/B pair at 100M
node-identical agreeing with the gate"; this held exactly. Because
the gate resolved decisively at 100M, no indef-100m record is
created (the prereg's fallback for a 4/4 INDET gate). Precedents:
r2770 (full-INDET resolved LOSS(2) @100M, kit 302e4d70), r2809,
r2795/r2802/r3024. No dupkey partner exists for the key in the
pinned probe-worklist (202992f5434aeeaa...), so no other row's
measurement could have resolved it.

## Provenance

- Prereg (BEFORE launch): `818ab425`, pushed 2026-12-09T09:16:46Z
  (research/log/2026-12-09-n11-r5950-indef100m-prereg-0935z.md).
  The commit timestamp is the primary record and precedes the
  gen-1 BATTERY_START (09:16:57Z) by 11 seconds. Deadline
  deviation disclosed: the prereg said 11:45Z; the gen-2/gen-3
  relaunches used 13:45Z for resume headroom (the deadline is a
  start-gate only and never bit).
- Battery: THREE generations, fully disclosed. Gen-1
  (09:16:57Z) completed the k18 calibration (09:19:09Z, outputs
  surviving byte-exact) and was killed by the ~09:27Z execution-
  environment reset mid gate-pp1. Gen-2 (09:28:40Z) completed gate
  pp1-pp2 and was killed by the ~09:44Z reset mid-pp3. Gen-3
  (09:45:07Z) SKIPped pp1-pp2 (replay_done markers), ran pp3-pp4
  fresh, closed the gate 4/4 (09:54:14Z) and ran the third pair
  to completion. The kit's battery100m_r5950.log carries an
  explicit RECONSTRUCTED banner: the gen-1 lines are reproduced
  from the session record (timestamps exact, pid not recoverable),
  the gen-2/gen-3 lines are live. Engine pins: third_impl.js
  fleet pin 08ea958ff59c3234 (sha-verified at every start);
  host_bin fleet pin 36542394eb3f7ab0 (14.5 MB, not shipped
  in-kit; sha-verified against the knowledge-mount battery copy
  by V1). Driver script sha 2b8652293864f9d9 (prereg-pinned).
  All outputs on the knowledge mount
  (`_n11-r5950-indef100m-battery-20261209/`). The lane driver's
  own r5950 outputs were NOT modified.
- Kit: assembled ~10:1xZ by the same session from the
  knowledge-mount primary files; `verify-r5950-100m.py` (V1-V7)
  run twice with byte-identical output (output/verify-output.txt,
  output/verify-output-run2.txt, unpinned per the 250th-kit
  convention). MANIFEST-sha256 pins the primary files.

## Verification (verify-r5950-100m.py, exit 0 iff BAD == 0)

V1 engine pins (third in-kit, host_bin via knowledge mount); V2 A/B
pair node-identity (fields 1-8,10-); V3 verdict semantics (LOSS(2),
nodes < 100M cap, clean, pinned key/legal/quads/row-label,
third.done marker); V4 worklist facts (serving class 14170, key
unique, kit input csv rows incl. k18 calibration); V5 gate 4/4
node-exact re-derived from kit pp raws + k18 calibration
re-derivation + in-lane escalation history (gate 15M/30M INDET,
third runlimit:cap) + two-impl agreement; V6 battery log
three-generation history with reconstruction disclosure and
prereg-before-launch ordering (09:16:46Z < 09:16:57Z, gen-1
timestamp from the session record); V7 MANIFEST pins byte-exact.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (14170 included)
remain UNKNOWN at all times; verdicts not consumed; this row
remains adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes/wall_s are df-pn bookkeeping, not game
outcomes or distances; check.py / build.py not run (no repo
checkout, customary disclosure); computer unreachable
(scheduled-task run).
