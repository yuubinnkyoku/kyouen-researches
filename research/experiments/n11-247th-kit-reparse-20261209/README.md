# n11 247th kit second-host re-parse (from-scratch): r5778 third-60M battery re-derived REPARSE_BAD=0 + cosmetic erratum E3

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 14161) are UNKNOWN
at all times. No verdict is consumed by this re-parse; the row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## What this is

Read-only second-host re-parse of the 247th host kit
`research/experiments/n11-r5778-third60m-battery-two-hundred-forty-seventh-host/`
(commit 19b8aa3d, 2026-12-09T02:13:13Z; r5778 class-14161 third-60M
battery, prereg e34920cf 00:30:23Z BEFORE gen-1 launch 00:31:14Z). This
kit closed the 14161 lane's first third-INDET row and carries the
starvation-lesson history (4 battery generations). This session is NOT the
publisher and owns no lane; nothing was re-run on the engine; the kit's own
verify-third60m-247th.py was never executed.

## Result

`reparse_247th.py` (Q1-Q12): **REPARSE_OK=69, REPARSE_BAD=0, 2 runs
byte-identical** (`output/reparse-output.txt`). Re-derived from primary
sources only:

- **12/12 MANIFEST pins verified** against the byte-exact API-fetched kit
  copies; output pins additionally verified against the knowledge-mount
  battery primaries (two-transport byte-exact).
- **r5778 third = WIN(1) two-impl re-derived**: A/B node-identical WIN(1)
  @34,961,532 @60M cap (decisively resolved, nodes < cap), second
  17,595,518, clean, quads=95670, ttOverwrites=30,767,228 (walls
  607.39/220.18 excluded); key 1153062242095202336:66, legal 105.
- **4-generation history re-derived and confirmed**: gen-1 00:31:14 pid
  1143 (env-death, no output); gen-2 00:41:49 pid 308 (A-side attempt-1
  starved under nice 19: runlimit:wall @6,029,312 nodes in 2706.98s,
  preserved as an INDET raw with no verdict value; B DEADLINE-STOP; pair
  incomplete); gen-3 01:27:57 pid 2091 (A done WIN(1) 607.39s; env died
  before B); gen-4 02:06:40 pid 2329 (A SKIP guard byte-preserved, B fresh
  WIN(1) 220.18s, pair node-identical, END 02:10:21). All 4 START lines
  pin the fleet engine and the e34920cf prereg.
- **Lane two-impl context re-derived (read-only)**: gate 30M 4/4
  node-exact WIN(1) @29,379,147 (r5778.done "1 29379147 30000000"); third
  escalation raws 15M runlimit:cap @15,000,001 (second 7,586,234) and 30M
  runlimit:cap @30,000,001 (second 15,105,256, wall 447.12 == prereg
  quote); r5778.third.done "0 30000001 30000000 indef". Two-impl
  agreement: gate WIN(1) == third WIN(1).
- **Engine pin**: kit third_impl.js == fleet pin 08ea958ff59c3234... ==
  byte-identical to the r3029 battery's pinned engine (fleet-wide
  identity).
- **Worklist**: pin 202992f5434a... verified; row 5778 (key
  1153062242095202336:66, legal 105, class 14161) matches.
- **Prereg e34920cf** (00:30:23Z) BEFORE gen-1 launch (00:31:14Z); all
  numeric claims match the raws (the prereg cites r5778.done by timestamp,
  not marker content; the marker is verified in Q9).
- **Ordinal claim was CORRECT at push time** (246th was the last at
  00:24-25Z; the 247th collision-free).

## Erratum E3 (cosmetic, machine-established)

The kit README's V7 line says "all 11 MANIFEST-sha256 pins verified
byte-exact" but the MANIFEST has **12** pins (all 12 verify here).
Non-verdict-affecting (a display/count typo in the README text only).

## Checker development note (honesty)

One initial FAIL was checker-side (the prereg cites r5778.done by
timestamp rather than quoting the marker content). Fixed in the checker,
not the kit.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 14161) UNKNOWN at
all times. No verdict consumed; r5778 remains adoption-pending scratch;
WIN/LOSS adjudication chain-owner only. nodes/wall_s are df-pn
bookkeeping, not win/loss distance. check.py / build.py not run (no repo
checkout; customary disclosure). Computer unreachable (scheduled task
run).
